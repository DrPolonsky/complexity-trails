# A-08. Novelty search for the result of A-04

Scout note, 7 Dec 2026. Third run. It follows the failed first audit
(`ledger/2026-12-07-A-08-auditor-1.md`) and the passed second audit
(`ledger/2026-12-07-A-08-auditor-2.md`). A fourth run (§10) adds the dissertations of
Schalthöfer and Pakusa and the journal version of PSS. Its third audit
(`ledger/2026-12-07-A-08-auditor-3.md`) failed on D21 to D25. A fifth run corrected them
(§11, §12, §13). The fourth audit (`ledger/2026-12-07-A-08-auditor-4.md`) passed it with
seven minor defects, E1 to E7. A sixth run corrects those and rewrites §6 (§14); it is
not yet audited.

**Status.** **Sourced** for what the opened sources say, with the read depth given for
each. The arguments marked "derived" are mine and are not audited. The search is a
search, not a proof of absence. Rule 6 applies: no sentence below says that anything is
new.

**Scope of the repository's result, by the chair's ruling.**
- **Convention.** The result of A-04 is claimed for one convention of the CFI graph
  only: the convention of `STATE.md` E1. The input is uncoloured, it is the bare graph,
  there is **no edge between the two atoms $e^0,e^1$ of a pair**, and $n\ge3$. This is
  the scope given in `notes/a/A-04-hypercube-dp.md` (working tree, lines 32–33).
- **The literature uses several presentations** (corrected in the fifth run, D23; table
  in §12).
  - Two works of Pago fix the presentation with the edge $\{e_0,e_1\}$ for every base edge
    and pose the hypercube question for it:
    - the dissertation, §5.1, p. 90: "we connect $e_0$ and $e_1$ to ensure that no
      automorphism of $G^S$ can tear apart the edge-gadgets". Its conjecture (p. 97) and
      open question (p. 113) are for these structures $(H^S_n)$.
    - 2302.05426, p. 8: the same sentence.
  - The withdrawn 2107.03778v1 fixes the same presentation (PDF p. 6). Its open question
    (1), p. 32, asks for orbit lower bounds on circuits "(e.g. hypercubes?)". It does not
    ask about the CPT status of the query (sixth run, E6).
  - Three works pose the hypercube question without fixing a presentation of their own:
    - Pago 2401.07147 defines no CFI graph. It refers to the construction of Cai, Fürer,
      Immerman 1992 (p. 33:5).
    - Dawar and Pago, SIGLOG 2024, define $\mathrm{CFI}[G,m,\lambda]$ only for ordered base
      graphs (printed pp. 42–43). For unordered ones they say only that "the coding into
      relations N and C is more intricate" (printed p. 43). Printed p. 52: the construction
      of Cai, Fürer, Immerman "also works with preorders or no order at all".
    - Pago, ESSLLI 2025. The sentence of lecture 5 fixes none. The gadget defined in
      lecture 3 (slide 17) has no edge inside a pair (fourth audit, rendered at 150 dpi).
  - **The construction of Cai, Fürer, Immerman 1992 is a fourth presentation** (author
    copy, pp. 16–17; sixth run, E6).
    - Each edge *end* gets a pair $\{a,b\}$. The pair is coloured; "if necessary", a
      chartreuse vertex is joined to $a$ and $b$.
    - Coloured middle vertices are joined to one vertex of each pair, with an even number
      of $a$'s.
    - Across each base edge, $a$ is joined to $a$ and $b$ to $b$; one edge is twisted.
    - Its uncoloured form over unordered base graphs is not given in the sources read.
  - PSS (TOCL 2018, §3) and Schalthöfer (dissertation, §5.1) use the convention of E1,
    without the edge. They do not mention hypercubes. Their theorem for unordered base
    graphs and their statements that the general case is open are for that convention.
- **Consequence.**
  - The repository's result (convention of E1) does not yet cover statement (s1) in the
    presentation that the dissertation and 2302.05426 fix.
  - 2401.07147 and SIGLOG point to the construction of 1992. For unordered base graphs
    they do not say how its colours are to be coded.
  - Which presentation they mean for unordered hypercubes is therefore not settled by
    their text.
- **A-10.** A separate issue treats Pago's convention.

**Method.** Local text was extracted page by page with Ghostscript (`txtwrite`). Pages
are PDF pages unless "printed" is said. For the dissertation, the 2023 arXiv paper and
the 2016 LIPIcs paper, printed and PDF numbers coincide. For the SIGLOG issue,
printed = PDF − 3.

## 1. The statements searched for

- **(s1)** The CFI query over hypercubes, as unordered structures, is definable in
  choiceless polynomial time (with or without counting).
  - This is the literature's statement. Pago's dissertation and 2302.05426 pose it for
    the structures $(H^S_n)$, which have the $e_0e_1$ edge. 2401.07147, the SIGLOG survey
    and ESSLLI 2025 pose it without fixing a presentation. The first two point to the
    construction of Cai, Fürer, Immerman 1992 (§12).
  - The repository's result (A-04, convention E1, no $e^0e^1$ edge) does not yet cover
    it in the presentation with the edge (see the scope paragraph above).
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
  - **Its input is the hypercube $H_n$, not a CFI graph** (fifth run, D21; §11.1).
  - The extension to CFI graphs is a remark on p. 33:5, given without proof: "It can be
    checked that Theorem 2 not only holds for hypercubes but also for the CFI graphs
    obtained from them". Nothing in this note proves or checks that remark.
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
- **Presentation (fifth run, D23; printed pp. 42–43 and 52 read in full text).**
  - Printed pp. 42–43 define $\mathrm{CFI}[G,m,\lambda]$ for an *ordered* base graph:
    vector gadgets $B_v$, relations $N,C,I,\preceq$, a twist $\lambda$ on the edges, and
    no edge vertices.
  - For unordered base graphs, printed p. 43 says only: "The coding into relations N and C
    is more intricate as a result, but the details are not needed here."
  - Printed p. 52: "the construction from [Cai et al. 1992] also works with preorders or no
    order at all."
  - So the hypercube statement of printed p. 54 fixes no presentation.

### 2.6 Pago, ESSLLI 2025 slides

**Read.** Lectures 1–5 in full text. Lectures 1 and 5 are saved in `sources/pdf/`.
Lectures 1–4 do not mention hypercubes.

Lecture 5, "Choiceless Polynomial Time":
- **Slide 19 (PDF p. 48).** A table of the cases for which the CFI query is definable:
  ordered (DRR 2008); preordered with log classes and linear degree (PSS 2018). The last
  row reads "General unordered base graphs ?".
- **Slide 25 (PDF pp. 70–74).** "But: It seems plausible that CPT cannot distinguish
  unordered CFI graphs, e.g. over n-dimensional hypercubes."
- **Presentation (fifth run, D23).** Lecture 3, slide 17 (PDF p. 42) defines the gadget.
  Each inner vertex is labelled by a set $S$ of incident edges, and it is joined to $e_1$
  for $e\in S$ and to $e_0$ otherwise. The text says nothing about an edge $e_0e_1$. In
  the figure, rendered at low resolution, I saw none, but I did not check this at full
  resolution. Lecture 5 fixes no presentation for the hypercube sentence.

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
    5.12, 6.13) need a preorder in the input whose classes are small. On the unordered
    input only the trivial preorder is invariant, and its one class $V$ is too large (§10.5
    item 2, corrected in the fifth run, D24). This answer does not use Pago's Corollary 3.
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
    only. It does not yet cover (s1) for Pago's structures with the $e_0e_1$ edge, the
    presentation fixed by the dissertation and 2302.05426. 2401.07147, the SIGLOG survey
    and ESSLLI 2025 fix no presentation for the question; the first two point to the
    construction of Cai, Fürer, Immerman 1992 (§12; the scope paragraph at the head;
    A-10).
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
- **(s3), the block points and the split step (two perfect matchings).** Found in (fifth
  run, D22; comparison in §11.2):
  - Abu Zaid, Grädel, Grohe, Pakusa, MFCS 2014, doi 10.1007/978-3-662-44522-8_5
    (copies held: an undated authors' copy; not the LNCS pages). Definition 8 (p. 8 of
    the copy) defines hyperterms and their addition
    $Q\oplus R=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=0\}$, with shifted forms
    $(Q\oplus R)^{+y}$. Lemma 10 (p. 8) states their behaviour under shifts.
  - Over $\mathbb Z_2$, the two forms $Q\oplus R$ and $(Q\oplus R)^{+1}$ are the two perfect
    matchings between $\{Q,Q^{+1}\}$ and $\{R,R^{+1}\}$. That is A-04's split step (A-04
    §3.2), with ordered pairs in place of unordered ones.
  - **This is the nearest published source for A-04's block points.** A block point is a
    hyperterm over $\mathbb Z_2$ for the sum of the atoms of a block, except that A-04
    takes the union over all halving bracketings, where AGGP fixes one bracketing by a
    preorder.
  - Pakusa's dissertation, §5.2 (printed pp. 118–125), is the thesis version of the same
    device. Printed p. 114: "The whole chapter is strongly based on [1]", which is AGGP.
  - What A-04 has and these sources lack: the union over all halving splits of a subcube
    by direction, unordered pairs, the gluing step, the table over subcubes and the
    equality join (§11.2). (A union over one-vertex splits is in PSS; see the entry
    above and §11.2 item 2.)
- **(s3), the rest of the construction.** For the subcube index family; blocks of
  parallel edges as the sets whose sums are formed; the two point objects of a block taken
  as a union over all halving splits of the subcube by direction (all halving
  bracketings), with shifts not named by the input, and with the gluing step; and the
  equality join on the shared block: no source found after a search under: subcube(s), sub-cube,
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

### 1. Pakusa, Schalthöfer, Selman 2016: the nearest source for the union over all decompositions

**Read:** pp. 19:6–19:11, full text.

**Fifth run (D22).** For the block points and the split step, the nearer source is Abu
Zaid, Grädel, Grohe, Pakusa 2014 (item 10 below, §11.2). PSS is the nearest source for
the union over all decompositions and for the entry as a set of combinations.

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
    - **Fifth run (D22).** This difference separates PSS from A-04. It does not separate
      the hyperterms of AGGP 2014 from A-04's block points. There the two shifts $T$,
      $T^{+1}$ of a hyperterm are not named by the input either, and the split step is
      their addition (§11.2). The gluing step does separate A-04 from AGGP too, because
      AGGP fixes one bracketing.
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
- PSS Theorem 1 needs a preorder in the input with classes of size at most $\log|V|$.
  The unordered input has none. The only preorder of $V(Q_n)$ invariant under
  $\mathrm{Aut}(Q_n)$ is the trivial one, since $Q_n$ is vertex-transitive. Its class $V$
  has $2^n>n$ elements. (Derived. Corrected in the fifth run, D21: the earlier sentence
  cited Pago 2401.07147, Corollary 3, whose input is the hypercube, not the CFI graph.
  Whether a CPT program can build from the CFI graph a h.f. set that encodes a suitable
  preorder is settled only by Pago's unproved remark on p. 33:5; §11.1.)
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

The thesis version of item 10 (printed p. 114: the chapter "is strongly based on [1]",
that is AGGP 2014). Details: §10.6 item 3 and §11.2.

### 10. Abu Zaid, Grädel, Grohe, Pakusa 2014: the nearest source for the block points (fifth run, D22)

The published source of hyperterms (Definition 8, Lemma 10). For $\mathbb Z_2$, their
addition is A-04's split step, and a hyperterm with one fixed bracketing is a block point
of A-04 with ordered pairs. A-04 differs by unordered pairs, the union over all halving
bracketings, the gluing step, the table over subcubes and the equality join. The full
comparison is in §11.2.

## 6. What an expert should be asked, if the owner decides to ask one

Rewritten in the sixth run, so that it is current. The questions are asked in this order.
Each one states what the repository has, with its status, and the sources it is compared
with.

1. **The relation of the scheme to two published devices.**
   - **What the repository has** (A-04 §3.2; derived, two audits pass as A-04 records).
     - For a subcube $S$ and a direction $j$ outside it, the block of parallel edges
       $E_j(S)$ gets two objects. Each is a set, over all directions $i$ free in $S$, of
       an unordered pair of pairs built from the objects of the two halves.
     - A gluing step through the quarter blocks decides which elements for different $i$
       belong together.
     - There is a table over all $3^n$ subcubes. Each entry is the set of all tuples of
       block points, one per outside direction, of the right total value.
     - Two halves are joined by an equality test on their shared block.
   - **Abu Zaid, Grädel, Grohe, Pakusa 2014**, Definition 8 and Lemma 10 (§11.2).
     - Over $\mathbb Z_2$, their addition of hyperterms is the step that pairs the two
       halves (the two perfect matchings), with ordered pairs.
     - A hyperterm has one bracketing, fixed by a preorder.
   - **Pakusa, Schalthöfer, Selman 2016/2018** (§5 item 1).
     - A set over all one-vertex decompositions, and a result that does not depend on the
       decomposition (Definition 4, p. 19:11; TOCL p. 7:12).
     - The entry as the set of all combinations of the right parity (their §6).
   - **Questions.**
     - Does the expert read A-04's block points as hyperterms over $\mathbb Z_2$ formed over
       all halving bracketings at once? Is that a known variant?
     - Is the gluing through quarter blocks known, or implied by a known lemma?
     - Does the scheme follow from AGGP's Theorem 14, Theorem 18 or Corollary 19, or from
       the theorems of PSS, by an argument the expert knows?
       - The fourth audit found none on the natural routes (§11.2, "Can the scheme be
         obtained …"; §5 item 1).
       - That is not a proof that none exists.
2. **Correctness and resources.**
   - Is the program of A-04 part 3.2, written out in `notes/a/A-07-choiceless-program.md`,
     correct in the convention of E1 for $n\ge3$?
   - Does it stay within the step and object bounds of CPT without counting, including
     the preprocessing of A-04 part 5 on the uncoloured CFI graph?
3. **Presentation of the CFI graph.**
   - **The repository.** A-04 uses the convention of E1: uncoloured, no edge inside a
     pair, $n\ge3$. A-10 treats Pago's convention, which has the edge.
   - **The literature** (§12).
     - The dissertation (p. 90) and 2302.05426 (p. 8) pose the question with the edge
       $e_0e_1$.
     - 2401.07147 and SIGLOG point to the construction of Cai, Fürer, Immerman 1992, a
       fourth presentation; its uncoloured coding over unordered bases is not given.
     - PSS and Schalthöfer use the convention of E1.
   - **Questions.**
     - Which presentation does the expert mean when stating the question open?
     - Are the presentations equivalent for CPT over unordered hypercubes, without
       counting? By what reduction?
4. **Consistency with lower bounds.** Would the scheme contradict a known lower bound?
   - 2302.05426, Theorems 67 and 68 (super-symmetric, CFI-symmetric programs).
   - The support lower bound of DRR 2008, as used in dissertation Theorem 6.2.7.
   - Pago 2401.07147, Corollary 3, whose input is the hypercube, and its remark for CFI
     graphs (p. 33:5, unproved there). The scheme builds no preorder. Is any object in it
     a preorder with small classes in another form?
5. **Known or not.** Is this program, or another CPT algorithm for the CFI query over
   unordered hypercubes in any presentation, known to the expert, in print or not?
   - A Zenodo deposit of November 2026 (Liston, doi 10.5281/zenodo.24048226, p. 33 and
     its check script) refers to "a different result of the program (the CFI query over
     hypercubes)". A "Hypercube referee" report on it existed by 7 Nov 2026 (2.8(a)). The
     result is not public, and its direction is not stated.
6. **Class membership.**
   - Is the A-04 program CFI-symmetric in the sense of dissertation Definition 8.2.4,
     given its "necessary" clause?
   - If it is not, does it bear on the speculation of dissertation p. 149?
   - Does it have the symmetric basis property of 2302.05426, Theorems 32 and 33?
7. **CPT+WSC.** Do hypercubes satisfy the hypothesis of Lichter, Schweitzer, Corollary 64?
   Does it carry over to the presentation used (2.9)? If both hold, CPT+WSC defines the
   query.
8. **The withdrawn preprint.** arXiv 2107.03778 was withdrawn on 8 Feb 2023, with the
   comment "replaced with a substantially improved and augmented version". Is its
   tree-circuit upper bound (v1, Theorem 5.4) still held to be correct? Where, if
   anywhere, is it stated now?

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
  - Faried Abu Zaid, Erich Grädel, Martin Grohe, Wied Pakusa: AGGP 2014, the hyperterms
    (§11.2). No "cube" in the copy held.
  - Anuj Dawar, David Richerby, Benjamin Rossman: DRR 2008.
  - Moritz Lichter, Pascal Schweitzer: CPT+WSC, Corollary 64.

Any contact is the owner's decision.

## 7. Not opened, or not verified

**Opened in the fourth run (§10).** Pakusa's thesis (RWTH 2015; no DOI found);
Schalthöfer's thesis (doi 10.18154/rwth-2020-00549), whose Chapter 5 does contain the PSS
results and the device of 5.1; PSS, TOCL 2018 (doi 10.1145/3154456). All three were
supplied by the owner.

**Opened in the fifth run.** Abu Zaid, Grädel, Grohe, Pakusa 2014, both copies held
(authors' copy and the owner's copy; their extracted texts are identical page for page),
in full text (§11.2).

**Opened by the third audit, not by me** (`ledger/2026-12-07-A-08-auditor-3.md`, item 6).
Liston, Zenodo, doi 10.5281/zenodo.24024480, "Choiceless polynomial time with counting
and finite-field linear algebra does not capture polynomial time". The auditor reports
nothing on the CFI query over hypercubes or over unordered base graphs. The record it
cites, 10.5281/zenodo.23996260, was not opened.

**Not opened.**
- **For the owner: not openable by script.** Dahan, dissertation, "The role of
  permutation groups in the search for a logic for polynomial time", Université Paris
  Cité, 2025, doi 10.70675/6580621fzc058z4510z92bfz47a9c1acb1bd (theses.fr 2025UNIP7106;
  HAL tel-05549143, tel-05413898). Every file link returned a bot check (third audit,
  item 6). By its abstract (read by the auditor) it concerns a fixed-point logic with a
  group-order operator, not CPT. Low priority.
- Lichter's thesis, TU Darmstadt 2023, doi 10.26083/tuprints-00024244: not attempted.
- Laubner's thesis, doi 10.18452/16335: not attempted.
- The LNCS pages of AGGP 2014 (doi 10.1007/978-3-662-44522-8_5): only the undated copies
  are held. Their tie to the DOI rests on title and authors (`notes/a/A-02-preorders.md`).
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
- (Fourth run.) The answer of §10.5 and the comparisons of §10.6 are derived. That the
  RWTH records 780280 and RWTH-2016-00839 serve the copies used.
- (Fifth run.) Pago's remark on p. 33:5 of 2401.07147, that Theorem 2 also holds for the
  CFI graphs over hypercubes: unproved in the source, not checked here. No argument of
  the note now depends on it (§11.1). The comparison of §11.2 is derived. AGGP Lemmas 10
  and 13 have no proof in the copies held.
- (Sixth run.) The paragraph "Can the scheme be obtained from AGGP's theorems …" in §11.2
  restates the fourth audit's derived argument. It covers the natural routes only and is
  not a proof that no reduction exists. Its passage from $\mathrm{Aut}(Q_n)$ to the CFI
  input uses the derived surjectivity of A-04 §1. The ESSLLI lecture 3 figure was checked
  by the fourth audit at 150 dpi, not by me.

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
  - **P. 97** (fifth run, D24): definability over graphs with a vertex of large degree
    also follows from Theorem 5.1, "as the special case of a single colour class of
    logarithmic size". So the trivial preorder, with the one class $V$, is allowed. The
    hypothesis that matters is the size of the classes.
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
2. **Preorder with small classes** (PSS Theorem 5.1; Schalthöfer Theorem 5.1). Rewritten
   in the fifth run (D21, D24).
   - Both need a total preorder in the input, with classes of size at most $\log|V|=n$
     (PSS), or at most $c\log_2|\mathbf G|\le 2cn$ for a fixed $c$ (Schalthöfer).
   - The trivial preorder, with the one class $V$, is always available, and Schalthöfer
     p. 97 allows it (10.4(b)). It fails by size:
     - $2^n>n$ for every $n$;
     - $2^n\le c\log_2|\mathbf G|$ holds only for $n\le2$ ($c=1$), $n\le7$ ($c=10$) and
       $n\le11$ ($c=100$), and for each fixed $c$ fails from some $n$ on. Computed in
       `checks/audit3_A-08_calc.py`, log `checks/audit3_A-08_calc.log`, part 3 (the third
       audit's script; sixth run, E7).
   - No other preorder is invariant. $Q_n$ is vertex-transitive, so the only total
     preorder of $V$ invariant under $\mathrm{Aut}(Q_n)$ is the trivial one. The
     automorphisms of the uncoloured CFI graph map onto $\mathrm{Aut}(Q_n)$ (A-04 §1,
     derived). So the unordered input determines no other preorder of the base vertices.
   - Given a preorder with classes of size $O(n)$ as part of the input, Theorem 5.1 would
     apply; that is a different input.
   - **What Pago's Corollary 3 adds, and what it does not** (§11.1).
     - Corollary 3 (2401.07147, p. 33:4) concerns CPT programs whose input is the
       hypercube $H_n$. No such program computes a h.f. set that represents a total
       preorder of $\{0,1\}^n$ with classes of size $O(n)=O(\log|H_n|)$.
     - For the CFI graph over $Q_n$ as input, the same is stated only in a remark without
       proof, on p. 33:5. Dawar and Pago (SIGLOG, printed p. 54) say it informally.
     - So it is not proved in these sources that no CPT preprocessing of the CFI graph
       yields a suitable preorder, or a polynomial set of them. The answer of this item
       does not depend on that question: the theorems need the preorder in the input.
3. **Abelian and bounded colours, CES** (Pakusa Theorems 5.12, 6.8, 6.13, Corollary 6.14).
   All need a linear preorder in the input, and their CFI structures are over ordered base
   graphs. Unordered hypercube CFI graphs are not in these classes. The size of the
   classes depends on the presentation (corrected in the fifth run, D25).
   - **The E1 graph, gadget vertices as elements.** With a preorder induced by an order of
     the base graph, each gadget of $2^{n-1}$ vertices is a class. So Corollary 6.14
     (2-bounded) and Theorem 6.8 ($f(n)!\in O(n^c)$) fail, since $(2^{n-1})!$ is not
     polynomial in the size.
   - **Pakusa's own encoding over an ordered base** (printed pp. 138–139: the universe is
     the edge nodes, and the equation nodes are tuples in $X$). There the classes have
     size 2, and Theorem 6.13 applies.
   - Neither point bears on the unordered case.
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
3. **Pakusa, hyperterms** (§5.2, printed pp. 118–125). *Fifth run (D22):* this is the
   thesis version of Abu Zaid, Grädel, Grohe, Pakusa 2014, Definition 8 and Lemma 10. That
   paper is the published source, and it is nearer to A-04 than this item said. The full
   comparison, which replaces this item, is §11.2. In particular, "named by the input" is
   not a difference between hyperterms and A-04's block points.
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
   10.3. (Fifth run: two unlabelled point objects per sum, built with one bracketing, are
   AGGP's hyperterms; §11.2.)

### 10.7 Bearing on the scope paragraph (for the chair)

- PSS (journal §3, p. 7:6) and Schalthöfer (§5.1, p. 85) use the convention of E1: no
  $e^0e^1$ edge, uncoloured over unordered bases. Their theorem for unordered base graphs
  (6.1; 5.15) and their open-problem statements (p. 7:1, p. 7:3; p. 83) are for this
  convention.
- Pakusa's open-problem statement (printed p. 160) fixes no presentation. His own CFI
  structures are a third presentation (10.4(c)).
- **Corrected in the fifth run (D23).** The earlier bullet said that the hypercube
  question is posed only by Pago and by Dawar and Pago, for Pago's convention. That was
  wrong for two works. The question is posed by Pago and by Dawar and Pago, but not all
  of them fix a presentation:
  - with the $e_0e_1$ edge: the dissertation (p. 90), 2302.05426 (p. 8), and the
    withdrawn 2107.03778v1 (PDF p. 6);
  - none fixed: 2401.07147 (p. 33:5 refers to Cai, Fürer, Immerman 1992); SIGLOG (the
    unordered coding is left unspecified, printed p. 43); ESSLLI 2025 lecture 5.
  - Table: §12.
- So the head sentence of the third run, "The literature's convention is the other one",
  was too strong. The head of the note now states the presentations work by work.

### 10.8 Seen in a search result, not opened

Both turned up in an OpenAlex title search for Pakusa's thesis. Neither identifier was
resolved, and neither was opened in the fourth run. *Fifth run:* both were resolved by the
third audit (item 6). Liston's record was opened by the auditor, who found nothing on the
query. Dahan's dissertation is behind a bot check; it is listed for the owner in §7.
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

## 11. Fifth run, 7 Dec 2026: corrections after the third audit

**Status.** §11.1 is sourced (read in full text, pages given). §11.2 states the sources
exactly, which is sourced; its comparison with A-04 is **derived**.

### 11.1 Pago's Corollary 3: what it says, and what leaned on it (D21)

**Read.** 2401.07147, pp. 33:4–33:6 in full text in this run. Pago's dissertation,
pp. 113–114, in full text. SIGLOG, printed p. 54.

- **Theorem 2 (p. 33:4).**
  - For each $n$, fix an ordered partition $P_n$ of $\{0,1\}^n$, the vertex set of the
    hypercube $H_n$, whose parts have size at most $O(n)=O(\log|H_n|)$.
  - Let $x_n$ be a h.f. set over $H_n$ that is symmetric with respect to $H_n$ and encodes
    $P_n$. Then no polynomial $p$ makes $x_n$ $p$-bounded with respect to $H_n$.
- **Corollary 3 (p. 33:4), exactly:** "There is no CPT-program that computes in every
  hypercube $H_n$ a (h.f. set representation of a) total preorder with colour classes of
  size $O(n)=O(\log|H_n|)$."
  - The input of the program is the hypercube $H_n$ itself. It is not a CFI graph.
- **The extension to CFI graphs is a remark without proof (p. 33:5).** "It can be checked
  that Theorem 2 not only holds for hypercubes but also for the CFI graphs obtained from
  them; this is true because Aut(G) embeds into Aut(G_i) for any graph G and
  corresponding CFI graph G_i."
  - The paper gives no proof of it.
  - It is not proved or checked in this note.
- **Other places that state the CFI version.**
  - Dissertation, Corollary 7.0.3 (p. 114): the preorder-based algorithm "cannot decide
    the CFI-query over the family of unordered n-dimensional hypercubes, not even with any
    CPT-definable preprocessing".
    - It is introduced by "we can immediately conclude" from Theorem 7.0.2 (p. 114).
      Theorem 7.0.2 again has $H_n$ as input.
    - The step from $H_n$ to the CFI graphs is not argued on pp. 113–114. I did not search
      the rest of the dissertation for it.
  - SIGLOG, printed p. 54, informally: "There is no CPT-definable preprocessing that could
    be applied to these instances to make them suitable for the preorder-based
    CPT-algorithm."
- **The bounds.** $O(n)$ covers both class bounds of §10.5 item 2: $\log_2|V|=n$, and
  $c\log_2|\mathbf G|\le2cn$.
- **Arguments of this note that leaned on Corollary 3 as if it covered the CFI input, and
  how each now reads.**
  - §5 item 1, "Can (s3) be obtained from the PSS theorems …". It now rests on the input
    and on the class size: the trivial preorder is the only invariant one, and it is too
    large. Corollary 3 is cited only for the hypercube input, with the remark of p. 33:5
    marked as unproved.
  - §10.5 item 2. Rewritten the same way.
  - §4 (s1), the fourth-run bullet. Rewritten. It says that the answer does not use
    Corollary 3.
  - §2.1. The input of Corollary 3 and the remark of p. 33:5 are now stated there.
  - Not changed: the quotations of §2 that state the CFI version (for example 2.1,
    abstract; 2.4, p. 113; 2.5, printed p. 54). They are the sources' own words.

### 11.2 The hyperterms of Abu Zaid, Grädel, Grohe, Pakusa 2014, and the block points of A-04 (D22)

**Source.** F. Abu Zaid, E. Grädel, M. Grohe, W. Pakusa, "Choiceless Polynomial Time on
structures with small Abelian colour classes", MFCS 2014, LNCS 8634, pp. 50–62, doi
10.1007/978-3-662-44522-8_5.
- The identifier was resolved through Crossref in `notes/a/A-02-preorders.md`: title,
  authors and year match.
- **Copies held:** `sources/pdf/AbuZaid-Graedel-Grohe-Pakusa-2014-CPT-small-abelian-colour-classes-MFCS-authorcopy-RWTH.pdf`
  and `...-owner-copy-abugragropak14.pdf`. Both have 12 pages. Their extracted texts are
  identical page for page (checked in this run).
- Neither copy is the LNCS version. Their tie to the DOI rests on title and authors only,
  so page numbers below are pages of the copy. Lemmas 3, 7, 10–13 and 17 and Theorems 14
  and 16 are stated without proof (as A-02 records).
- **Read:** pp. 1–12 in full text. No occurrence of "cube".

**What the source says** (my words; pages of the copy).
- **Definition 6 (p. 7).** A cyclic linear equation system (CES) over $\mathbb Z_d$ is a
  set $V$ of variables with a linear preorder $V=V_1\preceq\dots\preceq V_n$, and a linear
  system $S$ that contains, for each block $V_i$, a cyclic constraint: equations
  $v-w=z$ for all $v,w\in V_i$.
  - By Lemma 7 one may assume $|V_i|=d$.
  - $v^{+z}$ is the variable of $V_i$ with $v^{+z}-v=z$ in the constraint.
- **Definition 8 (p. 8), hyperterms.** Defined by induction, each hyperterm $T$ with its
  shifts $T^{+z}$ ($z\in\mathbb Z_d$, $T^{+d}=T$), a value $T[\alpha]$ for each assignment
  $\alpha$ that satisfies the cyclic constraints, with $T^{+z}[\alpha]=T[\alpha]+z$, and a
  coefficient $c(V_i,T)$ for each block.
  - **Constants:** a constant $z$ is a hyperterm.
  - **Atoms:** a variable $v\in V_i$ is a hyperterm, with $v^{+y}$ as its shifts.
  - **Addition:**
    $Q\oplus R=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=0\}$, with shifts
    $(Q\oplus R)^{+y}=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=y\}$; values and
    coefficients add.
  - **Scalar multiples:** $zQ$ is $Q\oplus\dots\oplus Q$, "where we implicitly agree on
    an application from left to right".
- **Lemma 10 (p. 8).** Shifting block $V_i$ by $z$ maps $T$ to $T^{+c\cdot z}$, where
  $c=c(V_i,T)$. In particular $T$ is fixed when $c=0$. The value transforms accordingly.
- **P. 8.** "Using the preorder ⪯", the equations are split into a linearly ordered
  partition, and each part gets one hyperterm. This gives an ordered system $S^*$ of
  hyperequations $(T_i,z_i)$.
- **Lemma 11 and p. 9.** Replacing $(T,z),(T',z')$ by $(T\oplus T',z+z')$ keeps the
  solutions. Gaussian elimination brings the coefficient matrix to Hermite normal form.
  Solvability reduces to hyperequations whose hyperterm has every coefficient $0$.
- **Lemmas 12–13.** Such a hyperterm is turned into an equivalent one over
  $\mathbb Z_d$ and evaluated. No proof in the copy. Pakusa's thesis, printed p. 125,
  does it by substituting block by block along the preorder.
- **Theorem 14 (p. 9).** CPT defines the solvability of CESs.
- **Pakusa's thesis, Chapter 5, is the thesis version.** Printed p. 114: "The whole
  chapter is strongly based on [1]", which is this paper (bibliography, PDF p. 175).
  Printed p. 120 adds that $\oplus$ is not associative.

**A-04 in this language** (derived; the A-04 objects are those of A-04 §3.2). Take
$d=2$. Each base edge $e$ gives one block $\{e^0,e^1\}$, and $(e^0)^{+1}=e^1$.
- **Atoms.** A-04's block point for $d=0$ is an atom $\ell(e)$. In AGGP that is a
  variable, which is a hyperterm (Definition 8), and the other point is its shift.
  (Sixth run, E4. AGGP p. 9 uses "atomic" for a hyperterm whose coefficients are all
  $0$, the opposite case. Pakusa's thesis, printed p. 120, calls constants and variables
  "atomic hyperterms" and calls the all-zero case "constant", Definition 5.10. The two
  texts use the word differently.)
- **The split step is AGGP's addition.** Let $\{a,\bar a\}$ and $\{b,\bar b\}$ be the
  two points of the two half-blocks.
  - In AGGP, with $Q=a$, $Q^{+1}=\bar a$, $R=b$, $R^{+1}=\bar b$:
    $Q\oplus R=\{\langle a,b\rangle,\langle\bar a,\bar b\rangle\}$ and
    $(Q\oplus R)^{+1}=\{\langle a,\bar b\rangle,\langle\bar a,b\rangle\}$.
  - These are the two perfect matchings between the 2-sets.
  - A-04 §3.2: "the split-$i$ elements are the two perfect matchings between them: no
    choice". Its $x_i=\{\{a,b\},\{\bar a,\bar b\}\}$ and the element of the other parity
    $\{\{a,\bar b\},\{\bar a,b\}\}$ are these, with unordered pairs.
- **Values add.** AGGP: $(Q\oplus R)[\alpha]=Q[\alpha]+R[\alpha]$. A-04, proof of Lemma
  B: $\mathrm{val}(a\cdot_ib)=\mathrm{val}(a)+\mathrm{val}(b)$.
- **Two objects, neither named by the input.**
  - AGGP builds a hyperterm together with its shifts. For $d=2$ these are the two
    objects $T,T^{+1}$. Lemma 10 says that shifting the blocks moves $T$ to
    $T^{+c\cdot z}$, with $c$ the coefficient of each block.
  - A-04 Lemma A: a flip $\rho_F$ maps $\mathrm{pt}(\ell)$ to $\mathrm{pt}(\ell+F)$. So it
    swaps the two points iff $|F\cap E_j(S)|$ is odd. With coefficient $1$ on each edge of
    the block, this is the same statement.
  - In neither construction does the input say which of the two objects is which.
  - Contrast PSS and DRR, where $\tau_v$ and $\tilde\tau_v$, and so $\mu$ and
    $\tilde\mu$, are told apart by the input (5.1). That difference therefore separates
    PSS from A-04, **not** AGGP from A-04. The fourth run's 10.6 item 3 missed this.
- **One bracketing.** Fix, for each subcube, one split direction (for example the
  smallest free one), and build a block point along that sequence only. The result is
  an AGGP hyperterm for $\sum_{e\in E_j(S)}x_e$, bracketed by the halving tree, with
  unordered pairs in place of ordered ones. That is, it is A-04's $x_i$-recursion,
  $a\oplus b$ with unordered pairs. The fourth audit confirms this (item 2a; sixth run,
  E5).

**Plainly: AGGP 2014 is the nearest published source found for A-04's block points and
for its split step.** The fourth run cited the device only from Pakusa's thesis and
understated how near it is.

**What differs** (derived).
1. **Unordered pairs.**
   - AGGP pairs ordered: $\langle Q^{+z_1},R^{+z_2}\rangle$.
   - A-04 pairs unordered. This works because the two half-block points lie over
     disjoint sets of atoms (A-04 §3.1: "the two halves are objects over different
     atoms").
   - So A-04's split element is unchanged by the reflection of the cube that swaps the
     two halves. An ordered pair would need an order of the halves; AGGP takes the order
     of its summands from the preorder.
2. **All bracketings at once.**
   - In AGGP a hyperterm is one bracketing. The bracketing of the equations' hyperterms
     is fixed "using the preorder" (p. 8), and scalar multiples are bracketed "from left
     to right". Pakusa's thesis says that $\oplus$ is not associative (printed p. 120).
   - A-04's block point is $\mathrm{pt}_{S,j}=\{x_i:i\in D(S)\}$, a set over **all** split
     directions. Each $x_i$ is built from half-block points that are themselves such sets.
     A-04 Lemma A shows that all bracketings give the same two objects.
   - Without an order, a single bracketing needs one split direction per subcube. Such a
     choice has orbit $n!$ under $\mathrm{Sym}_n$, which is super-polynomial in $N$.
     - The fourth audit checks this (item 2c.4; `checks/audit4_A-08_orbit_check.py`, log
       part (b), $n\le7$) and proves it for every choice function. A permutation that
       fixes the choice fixes the first chosen direction, then the subcube through $0$
       without it, then the next chosen direction, and so on until every direction is
       fixed. (Derived in the audit; this confirms the first audit's sketch, 5.3.)
     - The union removes the choice.
   - **A union over bracketings is in print, over one-vertex splits** (sixth run, E1).
     - In AGGP's notation over $\mathbb Z_2$, with $\tilde\mu=\mu^{+1}$, PSS's
       $\mu_M=\{\mu_{N,w}\}$, $\mu_{N,w}=\{\langle\mu_N,\tau_w\rangle,\langle\tilde\mu_N,\tilde\tau_w\rangle\}$,
       is a nested union over all one-vertex ("caterpillar") bracketings of
       $\bigoplus_{w\in M}\tau_w$.
     - Its two shifts are named by the input: $\tau_w$ against $\tilde\tau_w$ (5.1; fourth
       audit, item 2b).
     - `notes/a/A-02-preorders.md` part 4 (derived, marked unverified) reads $\mu_M$ the
       same way: "no bracketing fixed inside a class", a union over the last summand.
   - **What is not found** is the union of A-04's kind. It is a union over all halving
     splits of a subcube by direction (all halving bracketings), of shift pairs not named
     by the input, with the gluing step of item 3. No source found for it after a search
     under the terms of §4 (s3) and 3.1 (P9), in the places listed there and in the full
     text of AGGP 2014.
3. **The gluing step.**
   - AGGP's recursion produces $T$ and $T^{+1}$ together, along one bracketing.
     Nothing is compared across bracketings.
   - A-04 produces, for each direction $i$, the 2-set of split-$i$ elements. It must then
     decide which split-$i$ element and which split-$i'$ element belong to the same block
     point. It does this through the quarter blocks: the set of the 8 transversals of the
     four quarter blocks with the parity of $x_i$ (A-04 §3.2).
   - Neither AGGP nor Pakusa's thesis has such a step. It is needed only because of
     item 2.
4. **The table over subcubes, and its entries.**
   - AGGP's index structure is the linear preorder of the blocks and the ordered
     partition of the equations. The equations come from the input.
   - **AGGP also has a table indexed by sets of colour classes** (sixth run, E2; fourth
     audit, item 2b).
     - §2, Definition 4 and the procedure (p. 6): the family $P=P(n,r)$ of sets $I$ of
       at most $r$ colour classes, linearly ordered.
     - The substructures $H_I$, and the partial canonisations
       $H[1\cdots s]=H_{I_1}\cup\dots\cup H_{I_s}$.
     - It is processed in order, with one accumulated set $C_s$. No entry is formed from
       two smaller entries, and the family is not closed under the automorphisms. So it
       is a near device, not a counterpart of A-04's table.
   - A-04 has a table over the $3^n$ subcubes, a family closed under
     $\mathrm{Aut}(Q_n)$. Its entry $\nu_C$ is the set of all tuples, one block point per
     outside direction, whose values add to $\sum_{v\in C}t(v)$.
   - The entry uses the PSS §6 device: the set of all combinations of the right parity
     (5.1). It does not use an ordered sum of hyperterms. AGGP has no counterpart.
5. **The equality join against elimination.**
   - Algebraically, joining two halves eliminates their shared block $L$. Both halves'
     constraints contain the sum over $L$ with coefficient 1, and over $\mathbb Z_2$ adding
     them cancels it. (This is my reading.)
   - In AGGP the matching step is Lemma 11: $(T\oplus T',z+z')$. Then $L$ has coefficient
     $0$, but its atoms stay inside the object. They leave only at the end, when an
     all-zero hyperterm is turned into a constant (Lemma 13; Pakusa's thesis does this
     along the preorder).
   - A-04 requires the same point $p$ of $L$ on both sides and drops it. An entry contains
     only atoms of the boundary $\delta(C)$, and the read-out is $\nu_V\neq\emptyset$, with
     no substitution.
   - **AGGP also has a join of constraint sets** (sixth run, E2).
     - Definition 5(ii) (p. 7) and p. 11(ii): the intersection of two represented sets is
       represented by uniting their equation systems, $S_p\cup T_p$.
     - That join has no projection. Variables leave only through Gaussian elimination
       and Lemma 13.
     - A-04 joins on equality of the shared block point and projects it out ($\exists p$).
5a. **Canonical objects over several choices ("for some (all)")** (sixth run, E2).
   - These devices occur in AGGP and in Pakusa's thesis:
     - AGGP p. 6: $\tau'(H_I)$ "for some (all)" $\tau'\in\tau\Delta$;
     - AGGP p. 9: $c_T=T[\alpha]$ "for some (all)" $\alpha$;
     - Pakusa printed p. 125: substitution in parallel over $L(C_{i+1})$;
     - Pakusa printed p. 129: $(z_i\odot w)^{+y_i}$ "for some (any)" $w$ (with
       Lemma 5.16).
   - None is over decompositions. So PSS (p. 19:11; TOCL p. 7:12; Schalthöfer p. 99)
     remains the nearest source for A-04's TheUnique over splits.
6. **Input.**
   - AGGP: a CES with a linear preorder, or a $q$-bounded structure with Abelian colours,
     given with its preorder.
   - A-04: the bare CFI graph over $Q_n$. Pairs, gadgets and directions are recovered by
     the preprocessing of A-04 part 5.

**Can the scheme be obtained from AGGP's theorems by a short argument?** (Sixth run, E3.)
**No such argument was found; the natural routes fail.** This paragraph is derived. It
restates the fourth audit's argument (`ledger/2026-12-07-A-08-auditor-4.md`, item 2c),
with orbit counts in `checks/audit4_A-08_orbit_check.py` and its log. It is not audited
as part of this note.

The orbits below are under $\mathrm{Aut}(Q_n)$. They pass to the CFI input through the
derived surjectivity $\mathrm{Aut}(\mathfrak G^t)\to\mathrm{Aut}(Q_n)$ of A-04 §1.
$N=2^{2n-1}+n2^n$ is the size of the input.

1. **What a black-box use needs.**
   - Theorem 14 (p. 9) needs a CES: a linear preorder whose every class is one cyclic
     torsor (Definition 6).
   - Theorem 18 and Corollary 19 (pp. 11–12) need a preorder of fixed width $q$ with
     Abelian colours (Definitions 2, 15).
   - To use either, CPT must build such a structure from the bare CFI graph. So the
     preorder, or the CPT-built family that contains it, must have an orbit polynomial
     in $N$.
2. **One class per edge pair** (the standard encodings: Pakusa printed p. 113; AGGP
   pp. 2–3).
   - This needs a linear order of $E(Q_n)$.
   - Only the identity of $\mathrm{Aut}(Q_n)$ fixes every edge setwise. This is log part
     (a), $n=2..5$; proof: each vertex is the intersection of two of its edges.
   - So the orbit is $2^nn!$. Log part (d) shows $\log_2n!/\log_2N\to\infty$, so the orbit
     is not polynomial in $N$.
3. **Directions or subcubes as the preordered set.**
   - A preorder of the $n$ directions with classes of size at most $q$ has
     $\mathrm{Sym}_n$-stabiliser of order at most $\prod|C_i|!\le q^n$ (log part (c)). Its
     orbit is at least $n!/q^n$, which is not polynomial in $N$.
   - A preorder of the $3^n$ subcubes restricts to the 1-subcubes, so the same bound
     holds.
   - A CES with one class per $d$-subcube, for a fixed $1\le d\le n-1$, forces a trivial
     stabiliser when $n\ge3$.
   - The only invariant preorder of the directions is the trivial one. Its one class has
     group $\mathrm{Sym}_n$, which is neither of bounded width nor Abelian.
4. **Hyperterms alone** (Definition 8, Lemma 10).
   - One bracketing per block needs one split direction per subcube, with orbit $n!$
     ("What differs", item 2).
   - Lemma 10 concerns one hyperterm under block shifts. It does not relate two
     bracketings.
   - Matching two bracketings through AGGP would need Lemma 11 and the evaluation of an
     all-zero hyperterm (Lemma 13). Lemma 13 has no proof in the copy; the only proof
     seen (Pakusa printed p. 125) substitutes along the preorder.
   - A-04 does this matching by the quarter-block test, without evaluating. That is
     A-04's gluing step.
5. **Read-out.** AGGP decides by Gaussian elimination on a linearly ordered system of
   hyperequations (pp. 8–9). An order of equations indexed by gadgets or subcubes has the
   orbits above.

**Caveat, as the audit states it.** This covers the natural routes: edges, directions,
subcubes, block torsors, one bracketing per subcube. It is not a proof that no reduction
from A-04's scheme to AGGP's theorems exists.

**Summary of the nearest sources for each part of (s3).**

| Part of A-04 | Nearest source found | Same | Differs |
| --- | --- | --- | --- |
| Two point objects per block; the split step (two perfect matchings) | AGGP 2014, Def. 8, Lemma 10 (thesis: Pakusa §5.2) | the addition over $\mathbb Z_2$; values add; shifts unnamed | unordered pairs; AGGP has one bracketing fixed by a preorder |
| Union over all decompositions; TheUnique | PSS 2016/2018, Def. 4, p. 19:11 / p. 7:12; Schalthöfer p. 99 | a result independent of the decomposition, taken over all of them; over $\mathbb Z_2$, a union over bracketings | PSS unions over one-vertex (caterpillar) bracketings, with shifts named by the input; A-04 over all halving splits of a subcube by direction, with unnamed shifts |
| "For some (all)" choices | AGGP pp. 6, 9; Pakusa printed pp. 125, 129 | one object taken over several equivalent choices | over coset elements, assignments or variables, not over decompositions |
| Entry as the set of all combinations of the right parity | PSS §6 (Def. 6.2/6.4) | the same device | combinations of block points, not of vertex objects |
| Gluing through quarter blocks | none found | — | — |
| Table over subcubes | none found; near: AGGP's ordered family $P$ of sets of colour classes (Def. 4, p. 6) | a table indexed by sets of classes | AGGP's is processed in order, one accumulated set, not symmetric, no entry from two smaller ones |
| Equality join on the shared block | none found; near: AGGP's join by union of equation systems (Def. 5(ii), p. 11) | joining two constraint sets | AGGP's join has no projection; A-04 projects the shared block out ($\exists p$) |

"None found" means: no source found after a search under the terms and places of §4
(s3), the P9 terms, and the full text of AGGP 2014.

## 12. Which work poses the hypercube question, for which presentation (D23)

Read in full text for this purpose: the pages cited in each row. "Edge $e_0e_1$" means an
edge joining the two atoms of each base edge.

| Work | Hypercube question | Presentation of the CFI graph |
| --- | --- | --- |
| Pago, dissertation (doi 10.18154/RWTH-2023-08153) | open (p. 113); conjecture (p. 97) | unordered graph with the edge $e_0e_1$ (§5.1, p. 90) |
| Pago, 2302.05426 / MFCS 2023 | "come close" (p. 2), Theorem 67 | unordered graph with the edge $e_0e_1$; "the only relation of the structure is the edge relation" (p. 8) |
| Pago, 2107.03778v1 (withdrawn) | not the CPT status of the query: open question (1), p. 32, asks for orbit lower bounds on circuits "(e.g. hypercubes?)" | with the edge $e_0e_1$ (PDF p. 6) |
| Pago, 2401.07147 / CSL 2021 | "hard (and maybe even unsolvable)" (p. 33:6) | none defined; refers to Cai, Fürer, Immerman 1992 (p. 33:5) |
| Dawar, Pago, SIGLOG 2024 | "unknown so far" (printed p. 54) | $\mathrm{CFI}[G,m,\lambda]$ only for ordered $G$ (printed pp. 42–43); unordered coding "more intricate", not given (p. 43); the construction of 1992 "also works with preorders or no order at all" (p. 52) |
| Pago, ESSLLI 2025 | "It seems plausible …" (lecture 5, slide 25) | none fixed for the question; lecture 3, slide 17 defines a gadget with no edge inside a pair (fourth audit, rendered at 150 dpi) |
| Cai, Fürer, Immerman 1992 (author copy) | not posed | the fourth presentation: one coloured pair $\{a,b\}$ per edge *end*, optional chartreuse vertex per pair, coloured middle vertices, $a$–$a$ and $b$–$b$ across each edge, one twist (pp. 16–17); its uncoloured form over unordered bases is not given |
| PSS 2016/2018; Schalthöfer 2019 | not posed (no "cube") | the E1 convention, no $e^0e^1$ edge (p. 7:6; p. 85) |
| Pakusa 2015 | not posed (no "cube") | $\mathrm{CFI}_q(G,\vec d)$ over ordered $G$ (printed p. 99) |

**Consequence for the scope** (for the chair; ruling D18 is the chair's).
- Two works fix the presentation with the edge and pose the question for it: the
  dissertation and 2302.05426. The withdrawn preprint fixes the same presentation; its
  open question concerns circuits (sixth run, E6).
- Three pose it with no presentation fixed for the question: 2401.07147, SIGLOG and
  ESSLLI 2025.
  - 2401.07147 and SIGLOG point to the construction of 1992, a fourth presentation.
  - Its coding for unordered base graphs is not given in the sources read.
- The head of the note and §6 now say this.
- A-10 treats Pago's convention. A-10 §1.5 describes the presentation of 1992 and says it
  "is not treated in this note". It also says that no translation of it to E1 is in the
  repository (`notes/a/A-10-literature-convention.md`, as read in this run).

## 13. Changes after the third audit

- **D21** (Corollary 3).
  - §2.1 now states that the input of Corollary 3 is the hypercube, and quotes the
    unproved remark of p. 33:5.
  - §11.1 states Theorem 2 and Corollary 3 exactly, with the dissertation's Corollary
    7.0.3 and the SIGLOG sentence.
  - §5 item 1 and §10.5 item 2 no longer rest on Corollary 3. They rest on the input and
    on the class size.
  - §4 (s1) says that the answer does not use Corollary 3.
  - §7 lists the remark as not verified.
- **D22** (hyperterms).
  - AGGP 2014 was read in full text (both copies). §11.2 gives a detailed comparison and
    says plainly that AGGP is the nearest published source for the block points and the
    split step.
  - §4 (s3) has an added "found in" entry. §5 item 1 is retitled; its "named by the input"
    difference is marked as separating PSS, not AGGP, from A-04. §5 items 9 and 10, §10.6
    item 3 and §6 Q5 point to §11.2. The author list now names AGGP.
- **D23** (presentations).
  - The head scope paragraph (from D18), (s1) in §1, §4 (s1), §6 Q1 and §10.7 are
    corrected. 2401.07147 and SIGLOG fix no presentation; the dissertation, 2302.05426
    and the withdrawn preprint fix the edge $e_0e_1$.
  - A table is added in §12. 2.5 and 2.6 record the presentations of SIGLOG and ESSLLI.
- **D24** (trivial preorder).
  - §10.4(b) records Schalthöfer p. 97.
  - §10.5 item 2 gives the reason: class size. The trivial preorder is the only invariant
    one, and its one class has $2^n$ elements, more than $n$ and more than
    $c\log_2|\mathbf G|$ from some $n$ on.
- **D25** (presentation of the class sizes). §10.5 item 3 names the presentation. For the
  E1 graph the gadgets are classes of $2^{n-1}$ elements; in Pakusa's own encoding over an
  ordered base the classes have size 2 and Theorem 6.13 applies.
- **Unopened items.** §7 and §10.8: Liston 10.5281/zenodo.24024480 was opened by the
  third audit (nothing on the query); 10.5281/zenodo.23996260 not opened. Dahan's
  dissertation is not openable by script and is listed for the owner.

## 14. Changes after the fourth audit (sixth run)

- **E1.** The sentence "No source found for a hyperterm formed as a union over
  bracketings" in §11.2 item 2 is narrowed.
  - A union over one-vertex (caterpillar) bracketings, with shifts named by the input, is
    in print in PSS. This is now stated there, in §4 (s3) and in the §11.2 table.
  - What is not found is a union over all halving splits of a subcube by direction, of
    unnamed shift pairs, with the gluing step.
- **E2.** §11.2 names the three further near devices: AGGP's ordered family $P$ of sets of
  colour classes (Definition 4, p. 6); AGGP's join by union of equation systems
  (Definition 5(ii), p. 11); the "for some (all)" devices (AGGP pp. 6, 9; Pakusa printed
  pp. 125, 129). Each says how it differs. Rows added to the table.
- **E3.** §11.2 has the paragraph "Can the scheme be obtained from AGGP's theorems by a
  short argument?". It restates the fourth audit's orbit argument (item 2c;
  `checks/audit4_A-08_orbit_check.py` and log), marked derived, with the audit's caveat.
- **E4.** "atomic hyperterm" for a variable is replaced by "a variable (Definition 8)",
  with a note on the two usages of "atomic".
- **E5.** The one-bracketing statement is marked as confirmed by the fourth audit. The
  orbit claim for one split direction per subcube cites the audit's check (orbit $n!$)
  instead of "not checked".
- **E6.**
  - The head, §1 (s1), §4 (s1), §12 (table and consequence) and §6 now list three works
    that pose the question without fixing a presentation (2401.07147, SIGLOG, ESSLLI
    2025).
  - They state that the first two point to the construction of Cai, Fürer, Immerman
    1992, a fourth presentation (author copy pp. 16–17, read in this run). Its
    uncoloured coding over unordered bases is not given.
  - The 2107.03778v1 row now says that its open question concerns circuits, not the CPT
    status of the query.
- **E7.** §10.5 item 2 cites `checks/audit3_A-08_calc.py` and its log, part 3, for the
  class-size numbers, instead of "computed here".
- **§6** is rewritten. The relation of the scheme to the hyperterms of AGGP and to the
  union of PSS comes first. Presentation, correctness, lower bounds, known or not, class
  membership, CPT+WSC and the withdrawn preprint follow.
