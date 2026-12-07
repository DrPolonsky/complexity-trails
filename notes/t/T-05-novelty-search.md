# T-05. Novelty search for E1 and Proposition U

Scout run, 7 Dec 2026. Status of this note: **sourced** for what each opened source
states, at the read depth given for it. Every inference of this run is marked
**[derived here]** and is not audited. Where nothing was found, the note says "no source
found after a search under" and names the terms.

Source copies are in `sources/pdf/` of the main checkout (git ignores it). File names
are given in Section 3 so that an auditor reads the same copy.

## 1. The statements searched for

### (a) E1, the twist as a class

Let $G=(V,E)$ be a connected graph and $t\colon V\to\mathbb Z_2$ a charge. $G^t$ is the
CFI graph with two vertices $e^0,e^1$ per edge and, at each vertex $v$, one gadget
vertex per set $S$ of edges at $v$ with $|S|\equiv t(v)$. Let
$\partial\colon\mathbb Z_2^E\to\mathbb Z_2^V$ be the boundary map.

- (a1) Flipping the pairs of $F\subseteq E$ maps $G^t$ to $G^{t+\partial F}$. The
  isomorphism types over $G$ are $\operatorname{coker}\partial\cong\mathbb Z_2$, the
  total charge.
- (a2) The flips that are automorphisms are $\ker\partial$, the cycle space.
- (a3) Cohomological form. Cover $G^t$ by its vertex gadgets, with coefficients
  $\mathcal A_v=$ the even subsets of the edges at $v$ and $\mathcal A_e=\mathbb Z_2$,
  and $\delta\colon\bigoplus_v\mathcal A_v\to\mathbb Z_2^E$. Then
  $H^0=\ker\delta\cong$ cycle space and
  $H^1=\mathbb Z_2^E/\langle\text{even subsets of stars}\rangle\cong\mathbb Z_2$; the
  twist is the nonzero class.
- (a4) Local triviality. For every proper $U\subsetneq V$ the composite
  $\mathbb Z_2^E\to\mathbb Z_2^V\to\mathbb Z_2^U$ is surjective.

### (b) Proposition U and its ingredients

- (b0) No formula of FPC, and none of $C^\omega_{\infty\omega}$, decides solvability on
  the class of systems $Ax=b$ over $\mathbb F_2$ (given as structures with unordered
  variables and equations) that have at most one solution.
- (b0') Nor does any such formula define the solution, on the systems that have one.
- (b1) The feet-system $\Sigma(M)$ of a 2-multipede $M$: one variable $z_f$ per foot;
  $z_f+z_{f'}=1$ for the two feet of a segment; $z_a+z_b+z_c=1$ for each positive
  triple. It is first-order interpretable in $M$ without choices. Its solutions are
  the orientations of $M$; for odd $M$ there is at most one.
- (b2) Orientation or isomorphism of multipedes expressed as a linear system over
  $\mathbb F_2$.

## 2. The search

### Places searched

A general web search engine (standard and extended modes); arXiv abstract pages for
every identifier used; Crossref (`api.crossref.org`) for two DOIs; Cambridge Core;
the Cambridge repository Apollo (its search could not be queried by script); the
RWTH Aachen logic group pages and the RWTH publication server; the home page of
Anuj Dawar at Cambridge. Inside every opened PDF: a full-text search (Ghostscript
text extraction, then `grep`) for the terms listed below.

### Terms for E1

1. `Cai-Fürer-Immerman graphs cohomology twist "first cohomology" OR "H^1" OR torsor isomorphism class`
2. `CFI construction sheaf cohomology gadgets "cokernel" boundary map isomorphism classes twisted CFI graphs`
3. `Tseitin OR CFI "homology" OR "cohomology" boundary map isomorphism type "cycle space" automorphisms twisted graph`
4. In the PDFs: `cohomolog`, `cokernel`, `torsor`, `H^1`, `first cohomology`,
   `twist`, `isomorphic if and only if`, `locally`.

### Terms for Proposition U

1. `"at most one solution" OR "uniquely solvable" linear equation systems "counting logic" OR "Weisfeiler-Leman" OR "fixed-point logic" solvability lower bound` (extended mode)
2. `linear equations over GF(2) "unique solution" not definable fixed-point logic with counting OR "counting logic" rigid structures`
3. `multipede orientation "linear equations" GF(2) rigid structures solution definable choiceless`
4. `"multipedes" "fixed-point logic with counting" linear system "solvability" "unique" OR "trivial kernel" OR "only the trivial solution"`
5. `Holm thesis multipedes isomorphism "linear equation" rank logic Gurevich Shelah multipedes definable`
6. `"multipedes" "rank logic" OR "rank operators" isomorphism linear equations Holm Dawar`
7. `homomorphism indistinguishability OR "game comonad" linear equations over F2 "unique solution" OR "rigid" CFI multipedes counting logic`
8. In the PDFs: `multiped`, `unique solution`, `uniquely solvable`,
   `at most one solution`, `exactly one solution`, `trivial solution`, `homogeneous`,
   `rigid`, `shoe`.

Searches to locate copies: `Bjarki Holm "Descriptive complexity of linear algebra"
PhD thesis Cambridge`, the same with `pdf download` (extended mode), and
`Pakusa PhD thesis RWTH Aachen "Linear Equation Systems and the Search for a Logical
Characterisation of Polynomial Time" pdf`.

## 3. Sources opened, and what each states

Identifiers were resolved on the arXiv abstract page (title, first author, date
compared) or by Crossref, as stated. "Read" gives the read depth. Page numbers are
those of the copy named.

### 3.1 The three sources named by the issue

**Holm, *Descriptive complexity of linear algebra*, PhD thesis, University of
Cambridge, 2010.** No DOI or arXiv identifier. Copy:
`https://www.cl.cam.ac.uk/~ad260/Holm_2010_phd-thesis.pdf` (supervisor's home page),
file `Holm-2010-PhD-thesis-descriptive-complexity-linear-algebra-Cambridge-Dawar-page.pdf`.
Title page matches; the declaration names the supervisor, Anuj Dawar. The year 2010
is the one in the citing papers; one search snippet gives 2011 (not checked).
Read: contents; Section 5.1 (5.1.1 and 5.1.2), pp. 73–84 (PDF pp. 81–92), full text;
the rest searched by term only. Caution: the thesis prints digits in a font that the
text extraction loses. Numbers below (Section 5.1.2, Definition 5.5, Lemmas 5.6, 5.7,
Theorem 5.8, pages) were decoded from the contents and running heads. An auditor
should check them on the rendered PDF.

- 5.1.1, p. 75: recalls from Cai, Fürer, Immerman that for connected $G$ with all
  degrees $\ge2$, $G^T\cong G^S$ iff $|T|\equiv|S|\pmod 2$. Lemma 5.3: a first-order
  definable system $S_{G^T}$ over $\mathrm{GF}(2)$ is solvable iff $G^T$ is even.
  Theorem 5.4: the CFI query is definable in $\mathrm{FOR}_2$.
- 5.1.2, pp. 78–84. Definition 5.5: a multipede has a **linear order on segments**
  and a constant $c$, the "foot with a shoe", on the first segment (the 3-multipedes
  of Gurevich and Shelah with the shoe of Blass, Gurevich, Shelah). The thesis
  recalls from Blass, Gurevich, Shelah that multipede isomorphism is in PTIME and not
  in $C^\omega$.
- p. 81: the system $S_M$ for a pair $M_1,M_2$. Variables: all feet of both
  multipedes and the hyperedges of $M_1$. Segment equations $x_e+x_f=1$. Hyperedge
  equations: for **every** triple of feet $\{e,f,g\}$ over a hyperedge $h$ of $M_1$,
  $(x_e+x_f+x_g)+x_h=1$ if the triple is positive and $=0$ otherwise; the same over
  $\iota(h)$ in $M_2$ with the same $x_h$, where $\iota$ is the segment-hypergraph
  isomorphism given by the two orders. Shoe equation $x_{c_1}+x_{c_2}=0$.
- Lemma 5.6 (p. 81): $S_M$ is first-order definable over $M$. Lemma 5.7 (p. 83):
  $S_M$ is solvable iff $M_1\cong M_2$. Theorem 5.8 (p. 84): a sentence of
  $\mathrm{FOR}_2$ defines isomorphism of multipedes.
- **How it differs from (b).** $S_M$ is the nearest text to the feet-system (b1):
  feet variables, the segment equations, parity on foot triples. But it carries a
  variable $x_h$ per hyperedge, encodes a pair of multipedes, and needs the order on
  segments. In the proof of Lemma 5.7 the values on the feet of $M_1$ are chosen
  "arbitrarily". **[derived here]** So a solvable $S_M$ has many solutions: for each
  set $X$ of segments of $M_1$, flipping the feet over $X$ in $M_1$ and over
  $\iota(X)$ in $M_2$, and the $x_h$ with $|h\cap X|$ odd, maps solutions to
  solutions. No uniqueness. The thesis proves an upper bound ($\mathrm{FOR}_2$), not a
  lower bound, and says nothing about orientations or unique-solution systems.

**Grädel and Pakusa, *Rank logic is dead, long live rank logic!*** arXiv 1503.05423v1
(title, authors Grädel and Pakusa, 18 Mar 2015, checked). Journal: J. Symbolic Logic
84(1) (2019) 54–87, doi 10.1017/jsl.2018.33 (Crossref: title and first author match,
issued March 2019). File `Gradel-Pakusa-2015-rank-logic-is-dead-arXiv1503.05423v1.pdf`.
Read: Section 1 (pp. 1–3) and the construction of Section 3, pp. 11–14 (Lemmas 8–11),
full text; the rest by term only. The journal PDF was served by Cambridge Core without
a login, but the record carries no open licence (Crossref license: Cambridge Core
terms), so the access may have come through an institutional network. I did not use
that copy and deleted it. Journal page numbers are therefore not given.

- **The passage on multipedes** (arXiv v1, p. 2): rank operators "can be used to
  define the isomorphism problem on various classes of structures on which the
  Weisfeiler-Lehman method (and thus fixed-point logic with counting) fails, e.g.
  classes of C(ai)-F(ürer)-I(mmerman) graphs [4, 7] and multipedes [12, 15]. The
  common idea of these isomorphism procedures is to reduce the isomorphism problem of
  structures to a suitable linear equation system over a finite field." [12] is
  Gurevich and Shelah 1996, [15] is Holm's thesis. The next sentence: by Abu Zaid,
  Grädel, Grohe, Pakusa, FPR captures PTIME on structures of colour class size two
  "(to which CFI-graphs and multipedes belong)".
  So the paper names multipede **isomorphism** as reducible to a linear system, with
  Holm as the source. It says nothing about unique solutions, about solvability on a
  class of systems, or about orientations.
- **Lemmas 9–11** (pp. 13–14), generalised CFI structures $\mathrm{CFI}_q(G,\vec d)$
  over a **connected, ordered** graph $G$, prime $q$, gadget values
  $\vec d\in[q]^V$. $\Gamma$ is the group of shift vectors $\pi\in\mathbb F_q^{\vec E}$
  with $\pi(e)+\pi(e^{-1})=0$. Lemma 9: each $\pi\in\Gamma$ has exactly one extension
  that maps $A$ to a CFI-structure. Text after Lemma 9 (p. 13): $\mathrm{Aut}(A)$ is a
  subgroup of $\Gamma$ and $\mathrm{Iso}(A,B)$ a coset; $\pi$ stabilises the gadget
  relation at $v$ iff $\sum_{e\in E(v)}\pi(e)=0$. Lemma 10:
  $\pi(\mathrm{CFI}_q(G,\vec d))=\mathrm{CFI}_q(G,\vec d^*)$ with
  $d^*(v)=d(v)+\sum_{e\in E(v)}\pi(e)$. Lemma 11:
  $\mathrm{CFI}_q(G,\vec d)\cong\mathrm{CFI}_q(G,\vec d^*)$ iff
  $\sum\vec d=\sum\vec d^*$.
  **How it differs from (a).** Lemma 10 is (a1)'s "flip $F$ maps $t$ to
  $t+\partial F$", for any prime $q$. Lemma 11 is the classification, stated by the
  total sum, not as $\operatorname{coker}\partial$. **[derived here]** The text after
  Lemma 9 gives $\mathrm{Aut}=\ker\partial$, (a2), but not as a numbered statement.
  $G$ is ordered there. No cover, no $H^1$, no local-triviality statement; the proof
  of Lemma 11 moves the difference along a path.

**Dawar, Grädel, Holm, Kopczyński, Pakusa, *Definability of linear equation systems
over groups and rings*.** LMCS 9(4:12) 2013, doi 10.2168/LMCS-9(4:12)2013; arXiv
1204.3022 (title, authors, and this DOI on the arXiv page checked; Crossref record in
`checks/round22_citation_check.json`). File
`Dawar-Kopczynski-Holm-Gradel-Pakusa-2013-linear-systems-groups-rings-arXiv1204.3022.pdf`
(the LMCS-formatted version). Read: abstract, introduction (pp. 1–3) and Section 5
(pp. 20–25), full text; Sections 2–4 at the level of statements found by term search.

- p. 2: Atserias, Bulatov, Dawar showed that solvability over any finite Abelian group
  is not FPC-definable and that the CFI query reduces to it; rank logic defines
  solvability over finite fields and the CFI query.
- p. 21: "It was shown in [8] [Blass, Gurevich, Shelah 2002] that over finite fields,
  the class of invertible matrices can be defined in FPC and that there is an
  FPC-definable interpretation that associates each invertible matrix with its
  inverse." Theorem 5.6 (p. 22): the same for commutative rings with a linear order,
  and for rings that split into $k$-generated local rings. Theorem 5.8 (p. 23):
  characteristic polynomial and determinant over Galois rings are FPC-definable.
- **How it differs from (b).** No multipedes; no systems with at most one solution;
  no lower bound beyond the cited one. It bears on row 1 of the E2 table only: the
  attribution of the inverse over finite fields is on p. 21, now read in full text.

### 3.2 The nearest source for Proposition U

**Bodirsky and Rydval, *On the descriptive complexity of temporal constraint
satisfaction problems*.** arXiv 2002.09451v8 (title, authors Bodirsky and Rydval,
first version 21 Feb 2020, checked). Journal: J. ACM, doi 10.1145/3566051 (Crossref:
title and journal match, issued 19 Dec 2022; first author not checked through
Crossref). File `Bodirsky-Rydval-2020-temporal-CSP-descriptive-complexity-arXiv2002.09451.pdf`.
Read: Section 4 from Definition 4.14 to Theorem 4.23, pp. 30–32 of arXiv v8, full
text; acknowledgements (p. 55); the rest not read. The journal numbering was not
compared.

- Definition 4.14 (p. 30): multipedes **with a linear order on the segments**, triples
  stored as ordered tuples; odd; $k$-meager (with a factor 6 against the original,
  Remark 4.15).
- Proposition 4.16 (from Blass, Gurevich, Shelah, Prop. 17): odd multipedes are
  rigid. Lemma 4.17 (from Gurevich and Shelah, Lemma 4.5): for a $2k$-meager
  multipede, the two expansions by a constant on the two feet of one segment are
  $C^k$-equivalent, also after adding constants for all segments. Proposition 4.18:
  odd $k$-meager multipedes exist for all $k$.
- p. 31: $H$ is the incidence matrix of hyperedges on segments; $A$ is the system
  $H\bar x=0$, one equation $x_a+x_b+x_c=0$ per hyperedge, **one variable per
  segment**. Lemma 4.19 (cf. Blass, Gurevich, Shelah, proof of Thm 23): the partial map
  that swaps the feet over $Y\subseteq X$ is a partial isomorphism of $M$ iff the
  indicator of $Y$ is a partial solution of $A$.
- **Proposition 4.21** (p. 31): for every $k\ge3$ there are instances $A_1,A_2$ of
  $\mathrm{CSP}(E_{\mathbb Z_2,3})$ (systems of mod-2 equations, three variables per
  equation) such that (1) $A_1$ and $A_2$ have the same homogeneous companion, and it
  has only the trivial solution; (2) $A_1$ has no solution and $A_2$ has one; (3)
  $A_1\equiv_{C^k}A_2$.
- Proof (pp. 31–32): $A_2'$ is $H\bar x=0$ for an odd $6k$-meager multipede; it has
  only the trivial solution by rigidity and Lemma 4.19. $A_1'$ adds $x_s=1$ for the
  **first segment** $s$ (in the order); it is unsolvable. Lemma 4.17 gives Duplicator
  strategies in the existential $k$-pebble game. The construction of Atserias and
  Dawar (Lemma 4.22, their Lemma 2) turns $A_i'$ into $A_i$ with
  $A_1\equiv_{C^k}A_2$. $A_2$ is solved by $x_{v,a}=a$.
- Theorem 4.23 (p. 32): $\mathrm{CSP}(\mathbb Q;X)$ is not expressible in FPC; the
  proof uses Proposition 4.21.
- Acknowledgements (p. 55): the authors thank Wied Pakusa "for the idea how to use the
  multipedes construction in our context".
- **How it differs from (b).** **[derived here]** A system whose homogeneous companion
  has only the trivial solution has at most one solution. So Proposition 4.21 gives,
  for each $k\ge3$, a solvable and an unsolvable system with at most one solution that
  $C^k$ does not separate. A sentence of $C^\omega_{\infty\omega}$ lies in some $C^k$,
  so none decides solvability on the class; FPC embeds in $C^\omega_{\infty\omega}$ on
  finite structures (a standard fact, used in the proof of Lemma 8 of Grädel and
  Pakusa, arXiv v1, p. 11; not proved here), so neither does FPC. That is (b0), for the subclass with three variables per equation.
  The paper states the pair, not the class formulation; the inference is this run's.
  Differences: the logic and the uniqueness are as in (b0). The systems differ: they
  live on segments, not feet; the unsolvable one names the first segment through the
  order; both pass through the Atserias–Dawar doubling. They are not the feet-system
  (b1) and are not interpreted in an unordered 2-multipede. (b0') is not addressed:
  the unique solution of $A_2$ is $x_{v,a}=a$, which is first-order definable.

### 3.3 Other sources on multipedes and linear systems

**Blass, Gurevich, Shelah, *On polynomial time computation over unordered
structures*.** arXiv math/0102059 (title, first author Blass, 7 Feb 2001, checked);
J. Symbolic Logic 67(3) (2002) 1093–1125, doi 10.2178/jsl/1190150152 (key `bgs2002` in
`checks/round22_citation_check.json`: Crossref title, authors Blass, Gurevich, Shelah,
year 2002 match). File
`Blass-Gurevich-Shelah-2002-polytime-unordered-structures-arXiv-math0102059.pdf`.
Read: abstract, the overview in Section 1, and Section 5 (pp. 26–32), full text.

- Definitions 13–16 (pp. 26–27): 2-, 3-, 4-multipedes; odd. Proposition 17 (p. 28):
  odd 3- and 4-multipedes are rigid. Proposition 18: odd $l$-meager multipedes of
  every size exist. **Proposition 19** (p. 28, combining Lemmas 4.2 and 4.5 of
  Gurevich and Shelah): "No formula of $C^l_{\infty,\omega}$ can distinguish between
  the two feet of any segment in an $l$-meager multipede."
- Definition 20 (p. 29): multipede with a shoe (a distinguished foot, on the first
  segment for 3- and 4-multipedes). Theorem 21: isomorphism of 4-multipedes with
  shoes is in $\tilde{\mathrm{CPT}}$. **Theorem 22** (p. 30): it is not in
  $C^\omega_{\infty,\omega}$, hence not in FP+Card; p. 31: the same holds for
  3-multipedes "with the same proof".
- **Theorem 23** (pp. 31–32): isomorphism of 3-multipedes with shoes is in PTime. The
  proof fixes left and right feet with an auxiliary linear order of the input, takes
  the left-to-left matching $\mu$, and reduces isomorphism to solvability of
  $A\vec x=\vec v$ over $\mathbb Z/2$, $A$ the $m\times n$ hyperedge–segment incidence
  matrix, $\vec v$ the failures of $\mu$. Question 24: is it in
  $\tilde{\mathrm{CPT}}+\mathrm{Card}$ or $\tilde{\mathrm{CPT}}$?
- **How it differs from (b).** The lower bound (Theorem 22) is about multipede
  isomorphism, not about a class of linear systems. The linear system of Theorem 23
  is built with an order of the input, so it is not a choiceless interpretation.
  **[derived here]** For odd multipedes $A$ has trivial kernel, so that system has at
  most one solution; the paper does not remark it. Proposition 19 with Theorem 22 is
  the nearest statement to (b0'): an $l$-meager multipede has no $C^l$-definable
  choice of one foot per segment. The paper does not phrase this as non-definability of
  a solution.

**Gurevich and Shelah, *On finite rigid structures*,** J. Symbolic Logic 61 (1996),
doi 10.2307/2275675; arXiv math/9411236. Files: the arXiv TeX source and the journal
copy from the Shelah archive. Read by this run: term search of the arXiv TeX for
`linear`, `equation`, `solvab`, `shoe`, and the end of Section 4 (Theorems 4.1, 4.2).
The paper contains no linear equation systems and no shoes. Lemma 4.2 itself was not
re-read in this run; its exact form is the subject of T-01 and T-02.

**Lichter, *Separating rank logic from polynomial time*.** arXiv 2104.12999 (title,
author, 27 Apr 2021, and doi 10.1145/3572918 on the arXiv page, checked). Read:
Introduction p. 2 only. "Another example that demonstrates the expressiveness of rank
logic are multipedes. These structures come also with an isomorphism problem, which
cannot be defined in IFP+C but in rank logic [21, 23]." [23] is Holm's thesis.

**Abu Zaid, Grädel, Grohe, Pakusa, *Choiceless Polynomial Time on structures with
small Abelian colour classes*.** Author copy `https://logic.rwth-aachen.de/pub/pakusa/cptcan.pdf`,
6 pages, file `Pakusa-et-al-cptcan-RWTH-author-copy.pdf`. Published version doi
10.1007/978-3-662-44522-8_5 (per `sources/README.md`); I did not check which version
the 6-page copy is. Read: abstract and p. 2. States that CPT captures PTIME on
2-bounded structures, so "the isomorphism problem of multipedes is definable in CPT",
answering Question 24 of Blass, Gurevich, Shelah. Bears on the CPT column of E2 row 2
and on Q3, not on (b0).

**Atserias, Bulatov, Dawar, *Affine systems of equations and counting infinitary
logic*,** TCS 410 (2009), doi 10.1016/j.tcs.2008.12.049. Copy read: the Newton
Institute preprint NI07002, file
`Atserias-Bulatov-Dawar-2007-affine-systems-Newton-preprint-NI07002.pdf`. Read: the
construction, Lemmas 5–7 and Theorem 9 (preprint pp. 5–7), full text. Theorem 9: for
every nontrivial finite Abelian group $G$, $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$. The witnesses are systems $E_aH^u$ over a connected
3-regular graph $H$ of large treewidth; $E_aH^u$ is solvable iff $a=0$ (Lemma 5).
**[derived here]** The homogeneous companion forces $x^{v,e}_i$ to be independent of
$i$ and reduces to the cycle space of $H$ over $G$, which is nonzero; so the solvable
instance has many solutions. These are row 3 systems of the E2 table. No uniqueness.

**Grädel, Grohe, Pago, Pakusa, *A finite-model-theoretic view on propositional proof
complexity*.** arXiv 1802.09377 (title, first author, 26 Feb 2018, checked); running
head LMCS 15:1. Read: Lemma 4.15 and part 1 of the proof of Theorem 4.12
(pp. 4:25–4:26). Over $\mathbb Q$, FPC defines solvability, a solution, and a
generating set of the kernel. A contrast only: (b0) is over $\mathbb F_2$.

**Schweitzer and Seebach, *Resolution with symmetry rule applied to linear
equations*.** arXiv 2101.05142 (checked). Read: Section 2.4 (pp. 5–6). The multipede
graphs of Neuen and Schweitzer (CFI gadgets over a bipartite graph) have automorphisms
in bijection with the solutions of $M(G)y=0$. About proof complexity; no
definability statement. **Neuen and Schweitzer, *Benchmark graphs for practical graph
isomorphism*,** arXiv 1705.03686 (checked): term search only; multipede graphs as
asymmetric hard instances.

Opened, term search only, no hits for multipedes or unique-solution systems:
Blass, Gurevich, Shelah, *Choiceless polynomial time*, arXiv math/9705225; Dawar,
Grädel, Lichter, arXiv 1902.06648 and arXiv 2109.07218 (titles checked); slides of
A. Dawar (`cl.cam.ac.uk/~ad260/talks/beroun4.pdf`) and of B. Pago
(`cl.cam.ac.uk/~btp26/esslli/lecture4.pdf`).

### 3.4 Sources on CFI classification and cohomology (for E1)

**Cai, Fürer, Immerman 1992,** doi 10.1007/BF01305232. Copy: file
`Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf`,
downloaded by another run; I did not check its provenance. Read: Lemma 6.2 and the
first part of its proof (PDF p. 17), and the passage in the proof of Corollary 7.1
(PDF p. 19). Lemma 6.2: for finite connected $G$ with every degree $\ge2$, the graph
with exactly $t$ twisted edges is isomorphic to $X(G)$ iff $t$ is even and to
$\tilde X(G)$ iff $t$ is odd; the proof shows $X(G)\not\cong\tilde X(G)$. Proof of
Corollary 7.1: with twisted vertices and edges, the type is the sum mod 2 of their
numbers. **How it differs from (a).** Twists on edges, a parity count, the degree
hypothesis; not phrased as a cokernel or a cohomology class.

**Ó Conghaile, *Cohomology in constraint satisfaction and structure isomorphism*,**
MFCS 2022, doi 10.4230/LIPIcs.MFCS.2022.75; arXiv 2206.15253. File
`OConghaile-2022-cohomology-CSP-SI-arXiv2206.15253.pdf` (downloaded by another run;
arXiv page checked: title, author Ó Conghaile, 30 Jun 2022). Read: abstract, Section 5.2 (pp. 11–12) and the
opening of Appendix F.3, full text. Fact 9 (p. 11), called "well-known": for a prime
power $q$, an ordered graph $G$ and $g,h\colon E(G)\to\mathbb Z_q$,
$\mathrm{CFI}_q(G,g)\cong\mathrm{CFI}_q(G,h)$ iff $\sum g=\sum h$. Theorem 12 (p. 12):
there is a fixed $k$ such that for all $q$ and $\sum g=0$, cohomological
$k$-equivalence of $\mathrm{CFI}_q(G,g)$ and $\mathrm{CFI}_q(G,h)$ coincides with
isomorphism. **How it differs from (a).** The cohomology is Čech cohomology of the
presheaf of local partial isomorphisms on the cover by small subsets, not the gadget
cover with coefficients in local automorphism groups. The classification is quoted
without proof, with edge labels and an ordered base. No comparison map to a class of
type (a3).

**Abramsky, Barbosa, Kishida, Lal, Mansfield, *Contextuality, cohomology and
paradox*,** CSL 2015, doi 10.4230/LIPIcs.CSL.2015.211; arXiv 1502.03097. File
`Abramsky-et-al-2015-contextuality-cohomology-paradox-arXiv1502.03097.pdf`. Read:
abstract, statement of Theorem 21 (Section 6, p. 15). Theorem 21: for an empirical
model $S$ over a ring $R$,
$\mathrm{AvN}_R(S)\Rightarrow\mathrm{SC}(\mathrm{Aff}\,S)\Rightarrow\mathrm{CSC}_R(S)\Rightarrow\mathrm{CSC}_{\mathbb Z}(S)\Rightarrow\mathrm{SC}(S)$:
when the $R$-linear theory of $S$ has no solution, the Čech obstruction witnesses
strong contextuality. **Difference.** Presheaf of local sections of a model; the class
obstructs extending a section. No CFI graphs and no isomorphism types.

**Abramsky, *Notes on presheaf representations of strategies and cohomological
refinements of k-consistency and k-equivalence*,** arXiv 2206.12156 (checked). Term
search only: mentions the CFI construction as a family of counterexamples; not read.

**Gkantzounis, *Cohomological k-equivalence does not capture graph isomorphism*,**
arXiv 2611.26672, research manuscript of 19 Nov 2026 (title and author checked; not
peer reviewed as far as the page says). File
`Gkantzounis-2026-cohomological-k-equivalence-arXiv2611.26672.pdf`. Read: abstract,
Section 1, start of Section 4 (pp. 1–5). Theorem 1: for every $k\ge1$ there are graphs
$A_k\not\cong B_k$ that are cohomologically $k$-equivalent (negative answer to
Question 14 of Ó Conghaile). The part over $\mathbb F_3$ uses the map
$\partial T=\sum_{i\in T}(T\setminus\{i\})$ on spaces spanned by subsets of an index
set $D$, and "a nonzero class in the cokernel of the unsigned boundary map". **Difference.**
The cokernel vocabulary is the same; the complex is on subsets of $D$ over
$\mathbb F_3$, not the graph boundary $\mathbb Z_2^E\to\mathbb Z_2^V$ of a CFI base.

Term search only, for the classification: Grohe, Lichter, Neuen, Schweitzer,
arXiv 2308.11970 (checked), p. 5: "$\mathrm{CFI}(G,f)$ and $\mathrm{CFI}(G,g)$ are
isomorphic if and only if modulo 2 we have $\sum f=\sum g$" (edge labels). Chen,
Flum, Liu, arXiv 2507.01459 (checked): the introduction says the twisted and untwisted
graphs are "locally indistinguishable" (pointing to its Corollary 6.3, which states
$X^e(G)\cong X^{e'}(G)$ for edges $e,e'$). Neither was read beyond these lines.

## 4. Not opened (for the owner)

- Pakusa, PhD thesis, RWTH Aachen (2015 or 2016), *Linear equation systems and the
  search for a logical characterisation of polynomial time*. The link on the author's
  page (`logic.rwth-aachen.de/~pakusa/diss.pdf`) returns 404. The RWTH publication
  server (`publications.rwth-aachen.de/record/567588`) answers scripts with a bot
  challenge; not bypassed. A third-party mirror was not used. **Relevance:** Bodirsky
  and Rydval credit Pakusa with the idea of using multipedes for linear systems; the
  thesis may contain (b0) or (b1).
- Grädel and Pakusa, J. Symbolic Logic 2019: open status not established (above).
- Bodirsky and Rydval, J. ACM version; Blass, Gurevich, Shelah, JSL version: only the
  arXiv versions were read.
- Atserias and Dawar, *Definable inapproximability* (source of Lemma 4.22 of Bodirsky
  and Rydval): not opened.
- Work on homomorphism indistinguishability and game comonads (Lichter, Pago, Seppelt
  2024, arXiv 2308.05693; Dawar, Jakl, Reggio 2021, arXiv 2105.03274; Roberson 2022):
  found by search, not opened. The search snippets mention neither multipedes nor
  unique-solution systems.

## 5. Result per statement

- **(a1) Classification by the total charge.** Found in: Cai, Fürer, Immerman 1992,
  Lemma 6.2 (author copy, PDF p. 17), as parity of twisted edges, degree $\ge2$;
  Grädel and Pakusa, arXiv 1503.05423v1, Lemmas 10 and 11 (p. 14), which state the
  action $d^*=d+\sum_{e\in E(v)}\pi(e)$ and the classification by $\sum\vec d$ over
  $\mathbb F_q$ for connected ordered $G$; Ó Conghaile, arXiv 2206.15253, Fact 9
  (p. 11), "well-known", edge labels. None states it as
  $\operatorname{coker}\partial$.
- **(a2) Automorphisms are the cycle space.** Found in substance in Grädel and Pakusa,
  arXiv v1, p. 13, text after Lemma 9 (not a numbered statement; the identification
  with $\ker\partial$ is this run's reading).
- **(a3) The twist as the nonzero class of $H^1$ of the gadget cover with coefficients
  in local automorphism groups.** No source found after a search under: the three E1
  web queries of Section 2 and the in-text terms `cohomolog`, `cokernel`, `torsor`,
  `H^1`, `first cohomology`. Nearest: Ó Conghaile 2022 (Čech cohomology of the presheaf
  of local isomorphisms, Theorem 12), Abramsky and others 2015 (Theorem 21),
  Gkantzounis 2026 (cokernel class of a different boundary map).
- **(a4) Local triviality as surjectivity onto $\mathbb Z_2^U$ for proper $U$.** No
  source found after the same search. The idea (moving a twist along paths) is in the
  proof of Lemma 6.2 of Cai, Fürer, Immerman and of Lemma 11 of Grädel and Pakusa;
  Chen, Flum, Liu say "locally indistinguishable" (term search only).
- **(b0) Solvability on $\mathbb F_2$-systems with at most one solution is not
  $C^\omega_{\infty\omega}$- or FPC-definable.** Found in substance in: Bodirsky and
  Rydval, arXiv 2002.09451v8, Proposition 4.21 (p. 31), which states: for every
  $k\ge3$ there are mod-2 systems $A_1,A_2$ with three variables per equation, with
  the same homogeneous companion having only the trivial solution, $A_1$ unsolvable,
  $A_2$ solvable, and $A_1\equiv_{C^k}A_2$. The step from this pair to the class
  statement is one line and is this run's. The systems are not feet-systems.
- **(b0') No formula defines the unique solution.** No source found after a search
  under: the seven U queries of Section 2 and the in-text terms listed there. Nearest:
  Blass, Gurevich, Shelah 2002, Proposition 19 (p. 28) with Theorem 22 (p. 30): no
  $C^l$ formula distinguishes the two feet of a segment of an $l$-meager multipede;
  multipede isomorphism with shoes is not in $C^\omega_{\infty\omega}$.
- **(b1) The feet-system.** No source found for the system on an unordered
  2-multipede with at most one solution, after the same search. Nearest: Holm 2010,
  the system $S_M$ of Section 5.1.2 (pp. 81–83), with hyperedge variables, a pair of
  ordered multipedes, and many solutions.
- **(b2) Isomorphism of multipedes as a linear system.** Found in: Blass, Gurevich,
  Shelah 2002, Theorem 23 (pp. 31–32), on segment variables, built with an order of
  the input; Holm 2010, Lemma 5.7 and Theorem 5.8 (pp. 83–84), first-order with
  counting, for ordered multipedes. Grädel and Pakusa (arXiv v1, p. 2) and Lichter
  (arXiv 2104.12999, p. 2) cite these.
- **Audit point (c) of E2.** The passage exists (Grädel and Pakusa, arXiv v1, p. 2,
  quoted in 3.1). It concerns isomorphism, not unique solutions. The source closest to
  (b0) is Bodirsky and Rydval, not Grädel and Pakusa.

## 6. Questions for an expert, if the owner decides to ask

1. Is the statement "no $C^\omega_{\infty\omega}$ formula decides solvability of
   $\mathbb F_2$-systems with at most one solution" stated as such anywhere, earlier
   than or apart from Bodirsky and Rydval, Proposition 4.21? Is it in Pakusa's thesis?
2. Is the function version known: on $\mathbb F_2$-systems with exactly one solution,
   no FPC (or $C^\omega_{\infty\omega}$) formula defines the solution? Is the
   orientation of an odd meager multipede, as the unique solution of its feet-system,
   in print?
3. Is there a choiceless (order-free) interpretation of a unique-solution system that
   is hard for $C^k$, on unordered 2-multipedes? Bodirsky and Rydval use the order to
   name the first segment.
4. Is the description of CFI isomorphism types as $H^1$ of the cover by gadgets, with
   coefficients in the local automorphism groups (equivalently
   $\operatorname{coker}\partial$), in print, for $\mathbb Z_2$ or for CFI graphs over
   other Abelian groups?
5. Is a comparison map known between that class and the Čech obstruction of the
   presheaf of local solutions or local isomorphisms (Abramsky and others; Ó
   Conghaile)?
6. Does CPT decide solvability on unique-solution $\mathbb F_2$-systems without an
   order (Q3)? Abu Zaid, Grädel, Grohe, Pakusa settle multipede isomorphism with
   ordered segments.
