# A-08. Novelty search for the result of A-04

Scout note, 7 Dec 2026. Status: **sourced** for what the opened sources say, with the
read depth given for each. Nothing here is audited. The search is a search, not a proof
of absence. Rule 6 applies throughout: no sentence below says that anything is new.

Local text was extracted page by page with Ghostscript (`txtwrite`). Page numbers are
PDF pages unless "printed" is said. For the dissertation and the 2023 arXiv paper the
printed and PDF page numbers coincide (checked on the table of contents and footers).

## 1. The statements searched for

- **(s1)** The CFI query over hypercubes, as unordered structures, is definable in
  choiceless polynomial time (with or without counting).
- **(s2)** Its negation; or a conjecture or belief that it fails; or its statement as an
  open problem.
- **(s3)** The construction: dynamic programming over subcubes; the boundary of a subcube
  split into blocks of parallel edges; for each block two objects that stand for its two
  parities, built without an order as unions over all split directions; halves joined by
  an equality test on the shared block.
- **(s4)** More generally: a symmetric polynomial-size representation of the parity of
  unlabelled bits indexed by the vertices of a cube, or by another structure with a
  symmetric recursive decomposition; algorithms for the CFI query that lie outside the
  classes for which lower bounds are known.

## 2. What the literature says about hypercubes and this query

Short attributed quotations are given where the wording matters. "Quoted" means copied
from the extracted text, with spacing restored.

### 2.1 Pago, CSL 2021: arXiv 2401.07147 (doi 10.4230/LIPIcs.CSL.2021.33)

*Identifier.* arXiv API: title "Choiceless Computation and Symmetry: Limitations of
Definability", sole author Benedikt Pago, posted 2024-01-13, comment "Appeared at CSL
2021". Matches the citation. *Read:* abstract, pp. 1 to 6 (introduction, Section 3),
p. 26 (references), in full text. Proofs (Sections 4 to 6) not read.

- **Theorem 2 and Corollary 3 (p. 4).** For every family of ordered partitions of
  $\{0,1\}^n$ into parts of size $O(n)$, the orbit under $\mathrm{Aut}(H_n)$ grows
  super-polynomially in $2^n$. Hence no CPT program computes, in every hypercube, a
  total preorder with colour classes of size $O(\log|H_n|)$.
- **On the CFI query (abstract, p. 1).** "CFI on unordered hypercubes is a PTIME-problem
  which provably cannot be tackled with the state-of-the-art choiceless algorithmic
  techniques."
- **p. 2.** "if CFI on unordered structures is solvable in CPT, entirely new choiceless
  algorithmic techniques are needed to show this."
- **p. 6.** "Our lower bound is a first piece of evidence that the CFI problem on
  hypercubes is hard (and maybe even unsolvable) for CPT and we believe that it deserves
  further investigation." Also p. 5 to 6: complete graphs are not hard, because the CFI
  query over base graphs of linear degree is CPT-definable by [15] (Pakusa, Schalthöfer,
  Selman, TOCL).

*Classification.* Open; a belief that it may be hard; the proved part excludes one
technique (preorders with logarithmic classes).

### 2.2 Pago 2021: arXiv 2107.03778v1

*Identifier.* arXiv API: "Choiceless Polynomial Time, Symmetric Circuits and
Cai-Fürer-Immerman Graphs", Benedikt Pago, v1 posted 2021-07-08; v2 posted 2023-02-08
with the comment "replaced with a substantially improved and augmented version".
(A-04 part 6 says "v2 is withdrawn"; the listing says "replaced".) Downloaded:
`sources/pdf/Pago-2021-CPT-symmetric-circuits-CFI-arXiv2107.03778v1.pdf`.
*Read:* pp. 1 to 3 (abstract, introduction), Definition 3.7 (p. 11), pp. 15 to 17
(Theorems 5.1, 5.3, 5.4, Corollary 5.5), Theorem 7.2 (p. 22), open questions (p. 32),
in full text. Sections 6 and 7 (the proofs) not read beyond the statements.

- **Definition 3.7 (p. 11), smooth sets.** For every $x\in\mathrm{tc}(\mu)$ and every
  connected component $y$ of $x$: the flip orbit of $y$ has size 2, and an element of
  $y$ moved by a flip that moves an even number of its own components stays in $y$.
- **Theorem 5.3 (p. 16), the lower-bound direction.** If the CFI graphs over $G_n$ are
  $C^{\mathrm{tw}_n}$-homogeneous and a CPT program decides the CFI query on them, then
  an XOR circuit over the edges with the properties of Theorem 5.1 exists. Stated "under
  the assumption that the following can be shown": (1) Theorem 5.1 holds for non-smooth
  sets, or every CPT program for the query has an equivalent one that activates only
  smooth sets; (2) objects over edge atoms only; (3) a support comparison.
- **Theorem 5.4 (p. 16), the upper-bound direction.** CPT decides the parity on inputs
  $(G^S,C)$, where $C$ is an XOR circuit **over the vertices** of the base graph with:
  root computing $\bigoplus_{v\in V}X_v$; fan-in dimension $O(\log|G^S|)$; **$C$ a
  tree**; path rank $O(\log|G^S|)$. The text adds that the theorem applies when such a
  circuit is CPT-definable in the CFI graph. Corollary 5.5: preorders with
  hierarchically partitioned colour classes of polylogarithmic size.
- **Theorem 7.2 (p. 22).** Given an XOR circuit over the vertices with root
  $\bigoplus_vX_v$ and fan-in dimension $O(\log|G^S|)$, CPT computes a super-symmetric
  object. (The tree and path-rank conditions enter later, p. 24: "it is this step that
  requires the technical imbalance condition".)
- **Open question (1), p. 32.** "Is there a graph class (e.g. hypercubes?) where we can
  prove super-polynomial lower bounds on the orbit-size of circuits satisfying the
  properties from Theorem 5.3?"

*Classification.* Hypercubes appear only as the suggested class for a lower bound.
No statement that the query over hypercubes is definable.

### 2.3 Pago 2023: arXiv 2302.05426v1; MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73

*Identifier.* arXiv API: "Lower bounds for Choiceless Polynomial Time via Symmetric
XOR-circuits", Benedikt Pago, posted 2023-02-08, only v1. The MFCS extended abstract
(local PDF, DOI printed on p. 1) has the same title. *Read:* pp. 1 to 4 (abstract,
results), Definition 9 (p. 11), Definition 17 context (p. 15), Theorem 67 (p. 46),
pp. 47 to 48 (the halved-hypercube circuit), pp. 59 to 61 (conclusion), in full text of
arXiv v1; MFCS version pp. 2, 3, 12 for the hypercube passages. Proofs not read.

- **p. 2.** "we come close to showing that the CFI-query over unordered hypercubes is
  undefinable by any CPT-algorithm from the general class we are considering." (Same
  sentence in the MFCS version, p. 3.)
- **p. 3.** The class of Section 4 "contains all the currently known ones". The algorithms
  of [10] (DRR) and [32] (PSS) "are based on h.f. sets which are both super-symmetric and
  CFI-symmetric".
- **p. 4.** It is open whether the class with symmetric bases is strictly larger than the
  CFI-symmetric class, "but it could also be that every CPT-algorithm for the CFI-query
  is equivalent to a CFI-symmetric one".
- **Definition 9 (p. 11).** $\mu_n$ is super-symmetric if its orbit under all edge flips
  is $\le\mathrm{poly}(|G_n^S|)$.
- **Theorem 67 (p. 46).** If a super-symmetric **and CFI-symmetric** CPT program decides
  the CFI query on all hypercube CFI structures, then XOR circuits over $H_n$ exist with:
  size and orbit polynomial in $2^n$; sensitivity to $\Omega(2^n/n^{1.5})$ edges; fan-in
  dimension $O(n)$.
- **pp. 47 to 48.** Tree-like circuits satisfy all properties "except (maybe) the
  orbit-size"; "we do not have a proof that tree-like circuits with the required orbit
  size do not exist, but we suspect that trees are not symmetric enough". The
  "halved-hypercube circuit" has orbit 1 and logarithmic degree, but every input reaches
  the root an even number of times, so it is sensitive to no input.
- **pp. 59 to 61 (conclusion).** "progress towards showing that no CFI-symmetric
  CPT-algorithm defines the CFI-query over unordered hypercubes". The open question on
  tree-like circuits with orbit above one: "We hope the answer will turn out to be
  negative." And: "we believe that a support theorem in that strong form does not hold"
  for poly-size circuits with hypercube symmetries.

*Classification.* Open; a proved near-miss lower bound for one class (CFI-symmetric
programs) under strengthened circuit conditions; a hope that the answer is negative.

### 2.4 Pago, dissertation, RWTH Aachen 2023

*Identifier.* "Limitations of Choiceless Computation", Benedikt Pago, RWTH Aachen,
oral examination 12 July 2023, referees Erich Grädel and Anuj Dawar (title page, p. 1).
Open copy: `logic.rwth-aachen.de/pub/pago/diss.pdf` (local:
`sources/pdf/Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf`, 257 pages). **No DOI
or URN found** on the title pages or by a web search; the RWTH publication server
returned a bot check, which I did not pass. *Read:* abstract (p. 3), table of contents
(p. 8), pp. 21 to 25 (contributions), p. 136 (7.3), p. 143 (Definition 8.1.3),
pp. 147 to 149 (Definitions 8.2.2, 8.2.4 and the discussion after them), pp. 187 to 188
(8.7), pp. 210 to 212 (9.3), in full text. Chapters 7 to 9 proofs not read.

- **Abstract, p. 3.** The query is CPT-definable over linearly ordered base graphs,
  preordered ones with logarithmic classes, and unordered ones of linear degree.
  "However, the general unordered case remains open." Chapter 8 defines "DRR-algorithms",
  which "encompasses all the known algorithms". Lifting the Chapter 9 bound "would show
  that no DRR-algorithm decides the CFI-query on unordered hypercubes". (The name
  "DRR-algorithm" occurs only in the abstracts, pp. 3 and 5. The body uses
  "CFI-symmetric", Definition 8.2.4.)
- **p. 22.** The result of Chapter 7 "establishes the CFI-query over unordered
  n-dimensional hypercubes as a potential candidate problem that might not be
  CPT-definable."
- **p. 25.** "we cannot definitely say at the moment that the CFI-query over hypercubes
  is not definable by a CFI-symmetric algorithm. However, we conjecture that this is the
  case". **This is the only explicit conjecture found.** It is restricted to
  CFI-symmetric algorithms.
- **Definition 8.1.3 (p. 143).** Super-symmetric: orbit under all edge flips
  $\le\mathrm{poly}(|G^S|)$. Same as Definition 9 of the 2023 paper.
- **Definition 8.2.4 (p. 148).** A program is CFI-symmetric if it activates a
  CFI-symmetric set $\mu$ "and this set $\mu$ is necessary for deciding the CFI-query";
  the text calls this condition "not very precise".
- **p. 149 (not p. 148).** "for algorithms based on super-symmetric objects (which is the
  only paradigm we know at the moment), we speculate that CFI-symmetry is no true
  restriction, i.e. that the class of 'super-symmetric CFI-algorithms' is a subclass of
  the CFI-symmetric ones." The first audit of A-04 cites this passage as p. 148; it
  begins at the foot of p. 148 and the sentence is on p. 149.
- **p. 187.** "we believe that showing the non-existence of the required circuit families
  may be a viable approach to rule out the existence of CFI-symmetric CPT-algorithms for
  the CFI-query on suitable unordered base graphs."
- **pp. 211 to 212.** Tree-like circuits with logarithmic fan-in degree cannot have orbit
  size one; the case of larger orbit is left open.

*Classification.* Open in general (abstract). Conjectured not definable **by
CFI-symmetric algorithms** (p. 25). A speculation (p. 149) that super-symmetric
algorithms are CFI-symmetric.

### 2.5 Dawar and Pago, SIGLOG News 2024 (doi 10.1145/3665453.3665459)

*Identifier.* Semantic Scholar lists "A Logic for P: Are we Nearly There Yet?",
A. Dawar, B. Pago, 2024, DOI 10.1145/3665453.3665459, as citing both 2401.07147 and
2302.05426. The open copy is the full issue, ACM SIGLOG News vol. 11 no. 2, April 2024,
downloaded from `siglog.org` (the SIG's newsletter page). The title, authors and
affiliations were read on PDF p. 38. Saved as
`sources/pdf/SIGLOG-News-11-2-April-2024-issue-with-Dawar-Pago-logic-for-P.pdf`.
*Read:* the title page and printed pp. 52 to 55 (Section 6 on CPT and Section 7), in full
text. The rest of the survey not read.

- **Theorem 6.3 (printed p. 52).** CPT defines the CFI query over base graphs that are
  linearly ordered, preordered with classes of size $O(\log|V|)$, or "contain a vertex of
  degree $\Omega(|V|)$". All three rest on "parity-tracking" h.f. sets. "pushing this
  idea beyond the base graphs mentioned in the above theorem, in particular to completely
  unordered ones, seems challenging."
- **Printed p. 54.** "this result establishes the CFI query over unordered hypercubes as
  an instance that beats the current techniques. Whether it beats CPT as a whole is
  unknown so far." Also: the circuit translation rules out CPT sentences "at least not
  using a 'parity-tracking' h.f. set, which is the only technique known so far".
- **Section 7 (printed p. 55).** "For CPT, progress on size lower bounds for certain
  symmetric circuits (or circuit-like structures), particularly over the automorphism
  group of hypercubes, would be highly useful towards a separation from P."

*Classification.* **Open** ("unknown so far"), stated by both authors in 2024.

### 2.6 Pago, ESSLLI 2025 lectures (slides)

*Read:* full text of lectures 3, 4 (local) and 1, 5 (downloaded from
`cl.cam.ac.uk/~btp26/esslli/`, saved as `Pago-2025-ESSLLI-lecture1-slides.pdf` and
`Pago-2025-ESSLLI-lecture5-CPT-slides.pdf`). Lecture 2 was fetched and searched, not
saved. Searched for "hypercube", "choiceless", "CPT", "open", "unordered".

- Lectures 1 to 4 do not mention hypercubes or the CPT status of the CFI query. The open
  problems of lectures 3 and 4 concern CSPs and rank logic.
- **Lecture 5 ("Choiceless Polynomial Time"), slide 19 (PDF p. 48).** A table: linearly
  ordered, preordered with log classes, linear degree: definable; "General unordered
  base graphs ?".
- **Slide 20.** The CSL 2021 theorem: "There are CFI-instances that cannot be handled
  with any of the known CPT-algorithms."
- **Slide 25 (PDF pp. 70 to 74).** "But: It seems plausible that CPT cannot distinguish
  unordered CFI graphs, e.g. over n-dimensional hypercubes." Then "Open problem: Separate
  CPT from Ptime."

*Classification.* Open; a stated belief (2025) that it fails.

### 2.7 Pakusa, Schalthöfer, Selman, CSL 2016 (doi 10.4230/LIPIcs.CSL.2016.19)

*Identifier.* DOI printed on p. 19:1 of the local LIPIcs PDF; title "Definability of
Cai-Fürer-Immerman Problems in Choiceless Polynomial Time". *Read:* abstract,
introduction pp. 19:1 to 19:2, Section 8 (conclusion), in full text. Proofs not read.
The journal version (TOCL 2018) was not opened.

- No occurrence of "hypercube" or "cube".
- Abstract: "the CFI query over general graphs remains one of the few known examples for
  which CPT-definability is open." Results: logarithmic colour classes; linear maximal
  degree, with sets of constant rank.
- Section 8: bounded-degree base graphs, "especially the possibly simpler case of
  3-regular graphs, seem to be an important benchmark for the general case."

### 2.8 Other opened sources

- **Pago, Highlights 2023 slides** (`logic.rwth-aachen.de/People/Pago/slides_Highlights2023.pdf`,
  saved): slide 6 states Theorems 1 and 2 informally ("parity summation"). No further
  claim. Read in full.
- **Pago, CSL 2021 handout** (`logic.rwth-aachen.de/People/Pago/csl2021_handout.pdf`,
  saved): slide 11 "Potential problem separating CPT from PTIME: CFI on unordered
  hypercubes", and "Work in progress: New choiceless CFI-algorithms using other
  'auxiliary structures', e.g. tree decompositions instead of preorders." Read in full.
- **Lichter, Schweitzer, arXiv 2205.14003v3** ("Choiceless Polynomial Time with
  Witnessed Symmetric Choice"; DOI 10.1145/3531130.3533348 per Semantic Scholar):
  Corollary 64 (p. 74): for base graphs with CPT-distinguishable orbits, the extension
  CPT+WSC defines the CFI query; Corollary 65 gives a class of coloured base graphs
  (a cycle of cliques). No occurrence of "cube". Whether hypercubes meet the hypothesis
  of Lemma 63 / Corollary 64 was **not checked**. This is a stronger logic than CPT.
  Read: abstract, pp. 73 to 74.
- **Dawar, Grädel, Kullmann, Pago, arXiv 2504.16820v1** ("Symmetric Proofs in the Ideal
  Proof System"): the CFI equations over 3-regular base graphs have polynomial-size IPS
  refutations symmetric under the group $\Gamma$ of edge flips with even sum at every
  vertex (Appendix C.1, pp. 22 to 23). The symmetry group is the flip group only, not
  the base-graph automorphisms. No occurrence of "cube". Read: abstract, pp. 22 to 23.
- **Pago, arXiv 2206.05086v3** (CPT and the extended polynomial calculus) and **Lichter,
  arXiv 2210.07869**: searched for "hypercube": none. Abstract and introduction lines on
  CFI read.
- **Dawar, Dwivedi, Pago, Seppelt, arXiv 2611.23541**: "hypercube sums" in the algebraic
  sense (VNP) only, pp. 2, 8, 22. Not about the CFI query.
- **Gaevoy, MFCS 2026, LIPIcs.MFCS.2026.97** (arXiv 2606.25895, "The Power of Small
  Symmetries"; saved): resolution with small symmetries; Tseitin formulas are used; no
  occurrence of "hypercube", "choiceless" or "CFI". Abstract and p. 1 read.
- **Rossman, arXiv 1806.04831** ("Subspace-Invariant AC$^0$ Formulas", LMCS 15(3:3) 2019,
  doi 10.23638/LMCS-15(3:3)2019): **abstract only**. It states that the recursive depth
  $d+1$ formulas for PARITY of size $O(n2^{dn^{1/d}})$ are invariant under the
  even-weight flip subspace, and proves a nearly matching lower bound for invariant
  formulas of depth $d+1$.
- **He, Rossman, arXiv 2211.15520**: abstract only (symmetric formulas for products of
  permutations).
- **Local texts with no occurrence of "hypercube":** Dawar, Richerby, Rossman 2008;
  Rossman 2010; Blass, Gurevich, Shelah 1999 and 2002; Abu Zaid et al. 2014; the
  "cptcan" author copy; Schweitzer, Seebach 2021 (arXiv 2101.05142, also no "cube");
  Itsykson et al. 2022; Grädel, Grohe, Pago, Pakusa 2018; Lichter 2021; Chen, Flum, Liu
  2025; Gkantzounis 2026; Grohe et al. 2023; Dawar, Grädel, Lichter 2021; Anderson,
  Dawar 2014; Dawar's Beroun slides.

### 2.9 Summary of the status in the literature

- **Open.** Dissertation abstract (2023, p. 3); Dawar and Pago (2024, printed p. 54:
  "Whether it beats CPT as a whole is unknown so far"); ESSLLI 2025 lecture 5, slide 19.
- **Believed or conjectured hard.**
  - CSL 2021 p. 6: "hard (and maybe even unsolvable) for CPT".
  - Dissertation p. 25: a conjecture, **for CFI-symmetric algorithms only**.
  - ESSLLI 2025 slide 25: "It seems plausible that CPT cannot distinguish unordered CFI
    graphs, e.g. over n-dimensional hypercubes."
  - 2023 paper p. 61: "We hope the answer will turn out to be negative" (tree-like
    circuits).
- **Proved, restricted.** Out of reach of the preorder technique (CSL 2021). A near-miss
  circuit lower bound for CFI-symmetric programs (2023, Theorems 67 and 68).
- No source found that claims the query over hypercubes is CPT-definable.

## 3. The search

### 3.1 Places

- **P1.** arXiv API (`export.arxiv.org/api/query`), metadata search: title, abstract,
  all fields. arXiv has no full-text search; full text was searched locally (P5).
- **P2.** Web search (general engine), 8 queries.
- **P3.** Semantic Scholar API, citing lists of arXiv 2401.07147, 2302.05426 and
  2107.03778 (the last returned none; the MFCS DOI was not found there).
- **P4.** Reference lists: 2401.07147 (p. 26), 2302.05426 (pp. 61 to 63), ESSLLI
  lecture 5 (slides 34 to 35).
- **P5.** Extracted full text of the PDFs named in Section 2 (38 files, counted by hand), searched for "hypercube",
  "cube", "subcube", "sub-cube", "torsor", "tree-like", "halv", "DRR-algorithm",
  "super-symmetric", "smooth".

### 3.2 Terms, per statement

**(s1) and (s2).**
- P1: `all:"choiceless polynomial time" AND all:hypercube`; the same with `hypercubes`;
  `all:"Cai-Furer-Immerman" AND all:hypercube`; `abs:CFI AND abs:hypercube`;
  `abs:CFI AND abs:hypercubes`; `abs:choiceless` (all 39 hits listed, 2021 to 2026);
  `abs:"Cai-Furer-Immerman" OR abs:"Cai-Fürer-Immerman"` (19 hits); `abs:"CFI graphs" OR
  abs:"CFI query" OR abs:"CFI-query" OR abs:"CFI graph" OR abs:"CFI-graphs"` (14 hits).
  - Results: only 2302.05426 and 2401.07147 match "hypercube". Among the CFI and
    choiceless hits from 2023 to 2026 none states (s1).
- P2: "Choiceless Polynomial Time CFI query hypercubes open problem"; "CFI hypercubes CPT
  definable 2025 OR 2026 lower bound symmetric circuits Pago"; "A Logic for P: Are we
  Nearly There Yet? Dawar Pago SIGLOG News pdf".
- P3, P4, P5 as above.

**(s3).**
- P1: `all:choiceless AND all:subcube`; `all:choiceless AND all:subcubes`;
  `all:"choiceless polynomial time" AND all:"dynamic programming"`;
  `all:choiceless AND all:torsor`: zero hits each.
- P2: "choiceless polynomial time Cai-Fürer-Immerman unordered hypercube algorithm
  subcubes symmetric construction"; "isomorphism-invariant algorithm parity hypercube
  'union over all' splits dimensions recursive symmetric hereditarily finite sets CFI".
- P5: "subcube", "sub-cube", "torsor": no occurrence in any local text. "cube" alone:
  one occurrence in the dissertation (Figure 5.2, p. 96, the 4-cube).

**(s4).**
- P1: `ti:"subspace-invariant"`; `ti:"symmetric formulas" OR ti:"symmetric circuits"`;
  `abs:"symmetric" AND abs:"XOR" AND abs:circuits`; `abs:Tseitin AND abs:"hypercube"`
  (zero); `abs:"hereditarily finite" AND abs:parity`; `abs:"Weisfeiler" AND
  abs:"hypercube" AND abs:CFI` (zero); `abs:"symmetric circuits" AND abs:parity`.
- P2: "symmetric polynomial-size representation parity of bits indexed by hypercube
  vertices invariant under hypercube automorphisms"; "Tseitin formulas hypercube graph
  symmetric proof system resolution symmetry rule lower bound".
- P5: "tree-like", "halv", "smooth", "super-symmetric".

## 4. Result per statement

- **(s1).** No source found after a search under the terms of 3.2 (s1) in P1 to P5. The
  nearest statements are positive results for other classes: Dawar and Pago 2024,
  Theorem 6.3 (printed p. 52), and 2107.03778 Theorem 5.4 (with an XOR circuit supplied
  or CPT-definable). Lichter and Schweitzer, Corollary 64, is for the stronger logic
  CPT+WSC and does not name hypercubes.
- **(s2).** Found in:
  - Dawar and Pago, SIGLOG News 11(2) 2024, doi 10.1145/3665453.3665459, printed p. 54:
    open ("unknown so far").
  - Pago, dissertation 2023, p. 3: "the general unordered case remains open"; p. 25: a
    conjecture that no **CFI-symmetric** algorithm defines it.
  - Pago, arXiv 2401.07147 (CSL 2021), p. 6: "hard (and maybe even unsolvable)".
  - Pago, ESSLLI 2025 lecture 5, slide 25: "seems plausible that CPT cannot".
  - Pago, arXiv 2302.05426, pp. 2 and 59: near-miss lower bound for CFI-symmetric
    programs.
- **(s3).** No source found after a search under: subcube, subcubes, sub-cube,
  "dynamic programming" with choiceless, torsor, "union over all" splits, halving,
  recursive decomposition; in P1, P2 and P5. The nearest constructions are in Section 5.
- **(s4).**
  - Found, in a different setting: Rossman, arXiv 1806.04831 (abstract): recursive
    PARITY formulas invariant under the even-weight flip subspace; the inputs are
    labelled, there is no symmetry of the index set.
  - Found, in a different setting: Dawar, Grädel, Kullmann, Pago, arXiv 2504.16820,
    Appendix C.1: polynomial-size flip-symmetric IPS refutations of the CFI equations
    over 3-regular graphs, symmetric under flips only.
  - For a representation symmetric under $\mathrm{Aut}(Q_n)$ (the full group, flips
    and $\mathrm{Sym}_n$): no source found after a search under the terms of 3.2 (s4).
  - Algorithms outside the classes with lower bounds: no source found that gives a CPT
    algorithm for an unordered base-graph family outside Theorem 6.3 of the survey and
    Theorem 5.4 of 2107.03778.

## 5. The nearest constructions and how each differs from (s3)

1. **DRR 2008 (ordered base graphs).** One nested object built edge by edge along a
   linear order; read out by substitution along that order (A-01). Differs: (s3) uses
   no order; it indexes by subcubes and takes the union over all split directions.
2. **PSS 2016 / TOCL 2018 (preorders with logarithmic classes; linear degree).** Labels
   each cut by the gadget vertices of one colour class at once. Differs: (s3) never
   labels a cut. A-04 part 3.1 shows a labelling of a subcube cut has orbit at least
   $2^{2^{d-1}-1}$. CSL 2021 shows the preorder itself is not CPT-definable on $Q_n$.
3. **Pago, arXiv 2107.03778 Theorem 5.4 (closest).** Recursion along a **given** XOR
   circuit over the vertices, which must be a **tree** with logarithmic fan-in dimension
   and path rank. A subcube recursion with one fixed split per subcube is such a tree.
   Differs:
   - In 2107.03778 the tree is supplied or must be CPT-definable. A fixed split for every
     subcube breaks the $\mathrm{Sym}_n$ symmetry. This is not checked here.
   - (s3) uses all splits at once. Taken as an XOR circuit, the union over $d$ splits
     would count each vertex $d$ times. (s3) avoids this by a set union whose members
     agree (TheUnique), not by an XOR gate.
   - Path rank was not computed for the subcube tree.
4. **Pago 2023, pp. 47 to 48: the halved-hypercube circuit.** The opposite extreme: a
   fully symmetric DAG in which every input cancels. Differs: (s3) is also a DAG with
   orbit 1 under $\mathrm{Sym}_n$, but its multi-path node is a consensus union, not an
   XOR. By the first audit of A-04 this is where (s3) fails Definition 17(1) and
   smoothness (2107.03778, Definition 3.7, condition 2). I verified the definition texts.
   I did not recheck their application to the block points.
5. **Tree-like symmetric circuits** (2023 p. 61; dissertation pp. 211 to 212). The source
   leaves open whether trees with orbit above one exist. Differs: (s3) is not a tree;
   each subcube is reached through all its splits.
6. **Union over all choices as a symmetrisation device.**
   - [PSS] Theorem 1 takes a union over all splits to avoid a choice (A-02 §2.1, as
     reported in A-04 part 3.1; not reread here).
   - No source found that uses a union over all splits of a cube whose members are
     equal objects, read out by TheUnique.
7. **Flip-symmetric parity objects.**
   - Rossman 1806.04831: formulas invariant under even flips, over labelled inputs.
   - Dawar, Grädel, Kullmann, Pago 2504.16820: IPS refutations symmetric under flips.

   Both are symmetric under the flip group only. (s3) is symmetric under flips and
   $\mathrm{Sym}_n$ together.
8. **Proof systems with symmetry for Tseitin formulas over hypercubes or grids.**
   - Schweitzer and Seebach 2021: no "cube" in the text.
   - Gaevoy 2026: small symmetries, Tseitin formulas; no hypercube.
   - No source found on Tseitin formulas over hypercubes in a symmetric proof system
     (terms in 3.2 (s4)).

## 6. What an expert should be asked, if the owner decides to ask one

Questions, in order:
1. Is a CPT algorithm for the CFI query over unordered hypercubes known, in print or in
   circulation? Is the construction of A-04 part 3.2 known under another name: subcube
   recursion, consensus over all splits, equality join on a shared edge block?
2. Is the A-04 program CFI-symmetric in the sense of Definition 8.2.4 of the
   dissertation? That definition contains the clause "this set $\mu$ is necessary",
   which its text calls "not very precise". If the program is not CFI-symmetric, does it
   contradict the speculation on p. 149?
3. Does the program fall under the "symmetric basis" theorems (2023, Theorems 32 and 33;
   dissertation 8.6)? If it does, the circuits of Theorem 8.6.2 exist for hypercubes.
   How do they escape Theorem 68?
4. Is the A-04 subcube recursion a CPT-definable instance of the tree circuits of
   2107.03778 Theorem 5.4? Or is it a new kind of input-free auxiliary structure?
5. Does the construction extend to other base graphs with a symmetric recursive
   decomposition, such as Hamming graphs, products, or Cayley graphs of
   $\mathbb{Z}_2^n$ with other generating sets? Would that change the status of the
   CFI query as a candidate to separate CPT from P?

Who has written on exactly this, as authors of the cited papers:
- Benedikt Pago: arXiv 2401.07147, 2107.03778 and 2302.05426, the dissertation, the
  ESSLLI 2025 lectures.
- Anuj Dawar: with Pago, SIGLOG News 2024; with Richerby and Rossman, DRR 2008.
- Erich Grädel: referee of the dissertation; co-author of 2504.16820.
- Wied Pakusa, Svenja Schalthöfer and Erkal Selman: CSL 2016 / TOCL 2018.
- Benjamin Rossman: DRR 2008; 1806.04831.
- Moritz Lichter and Pascal Schweitzer: CPT+WSC and the CFI query.

## 7. Not opened, or not verified

**Not opened:**
- Pakusa, dissertation, RWTH 2015: the file
  `sources/pdf/Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-publications-567588.pdf`
  is not a PDF. It is a 248-byte HTML bot-check page. The thesis was not searched.
- Pakusa, Schalthöfer, Selman, TOCL 2018, the journal version: not attempted.
- Schalthöfer, dissertation, RWTH 2019/2020 (publications.rwth-aachen.de record 780280):
  the server returned a bot check, which I did not pass.
- Grädel and Grohe, "Is Polynomial Time Choiceless?", Fields of Logic and Computation
  II, LNCS 9300, 2015: not attempted.
- The ACM Digital Library page of the SIGLOG survey: not needed, because the issue is
  open on siglog.org.

**Search limits:**
- Google Scholar citation lists: not used.
- The Semantic Scholar citing lists may be incomplete. That for 2107.03778 came back
  empty.
- arXiv was searched by metadata only, not full text.

**Not verified:**
- That the A-04 block points fail Definition 17(1) and smoothness. I read the
  definitions; the application is the auditors' and the builder's (check 7).
- Whether hypercubes satisfy the hypothesis of Lichter and Schweitzer, Corollary 64.
- Rossman 1806.04831 and He, Rossman 2211.15520 are cited from the abstracts only.
- The dissertation has no resolved identifier (rule 5). It is cited by its URL and its
  title page.
