# T-05. Novelty search for E1 and Proposition U

Scout runs 1 and 2, 7 Dec 2026. Run 2 reworks run 1 after the failed audit
`ledger/2026-12-07-T-05-auditor-1.md`; Section 7 lists the changes. Status of this
note: **sourced** for what each opened source states, at the read depth given for it.
Every inference of these runs is marked **[derived here]** and is not audited. Where
nothing was found, the note says "no source found after a search under" and names the
terms. The labels (a1) to (a4), (b0), (b0'), (b1), (b2) are unchanged from run 1.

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
every identifier used, including earlier versions; Crossref and DataCite for DOIs;
Cambridge Core and the ACM Digital Library (for open status only); the Cambridge
repository Apollo (its search could not be queried by script); the RWTH Aachen logic
group pages and the RWTH publication server; the home pages of A. Dawar and B. Pago at
Cambridge; Dagstuhl LIPIcs (conference versions). Inside every opened PDF: a full-text
search (Ghostscript text extraction, then `grep`) for the terms listed below.

### Terms for E1

Run 1:
1. `Cai-Fürer-Immerman graphs cohomology twist "first cohomology" OR "H^1" OR torsor isomorphism class`
2. `CFI construction sheaf cohomology gadgets "cokernel" boundary map isomorphism classes twisted CFI graphs`
3. `Tseitin OR CFI "homology" OR "cohomology" boundary map isomorphism type "cycle space" automorphisms twisted graph`

Run 2, for (a3):
4. `Tseitin OR "Cai-Fürer-Immerman" sheaf OR torsor OR "Čech cohomology" twist class "H^1" graph gadgets local automorphisms`

Run 2, for (a4), under three names (local isomorphism, minimal unsatisfiability,
deletion of a vertex), each in the general web search engine, standard mode, once:
5. `CFI graphs "locally isomorphic" OR "local indistinguishability" twisted untwisted remove vertex isomorphic proper subset of vertices` (general web search engine, standard mode)
6. `Tseitin formula connected graph "minimally unsatisfiable" removing any vertex constraint satisfiable lemma` (general web search engine, standard mode)
7. `CFI graph twisted untwisted "isomorphic" after deleting a gadget OR "vertex-deleted" OR "proper subgraph" base graph connected twist removed` (general web search engine, standard mode)

Query 6 did not return the SAT 2022 paper of Itsykson, Riazanov, Smirnov. Its results
were other Tseitin papers, among them one with the same first author
(`logic.pdmi.ras.ru/~dmitrits/papers/SAT_vs_UNSAT_Tseitin.pdf`), which run 2 did not
open. The second audit found the SAT 2022 paper under "minimally unsatisfiable". Run 3
reads it (Section 3.4).

In the PDFs: `cohomolog`, `cokernel`, `torsor`, `H^1`, `first cohomology`, `twist`,
`isomorphic if and only if`, `mod 2`, `locally`, `satisfiable`.

### Terms for Proposition U

Run 1:
1. `"at most one solution" OR "uniquely solvable" linear equation systems "counting logic" OR "Weisfeiler-Leman" OR "fixed-point logic" solvability lower bound` (extended mode)
2. `linear equations over GF(2) "unique solution" not definable fixed-point logic with counting OR "counting logic" rigid structures`
3. `multipede orientation "linear equations" GF(2) rigid structures solution definable choiceless`
4. `"multipedes" "fixed-point logic with counting" linear system "solvability" "unique" OR "trivial kernel" OR "only the trivial solution"`
5. `Holm thesis multipedes isomorphism "linear equation" rank logic Gurevich Shelah multipedes definable`
6. `"multipedes" "rank logic" OR "rank operators" isomorphism linear equations Holm Dawar`
7. `homomorphism indistinguishability OR "game comonad" linear equations over F2 "unique solution" OR "rigid" CFI multipedes counting logic`

Run 2:
8. `"overdetermined" systems mod-2 equations fixed-point logic counting inexpressible "homogeneous companion"` (b0, a third name)
9. `definability of the unique solution of a linear equation system fixed-point logic counting "define the solution" OR "definable solution" finite field` (b0')
10. `multipede feet "system of linear equations" orientation segments positive triples one foot per segment solution unique` (b1)

Names used per statement: (b0) "at most one solution", "uniquely solvable", "trivial
kernel", "only the trivial solution", "overdetermined", "homogeneous companion";
(b0') "unique solution not definable", "define the solution", "definable solution";
(b1) "multipede orientation", "multipede feet system of linear equations",
"multipedes rank logic isomorphism"; (b2) queries 5, 6, 10.

In the PDFs: `multiped`, `unique solution`, `uniquely solvable`,
`at most one solution`, `exactly one solution`, `trivial solution`, `homogeneous`,
`overdetermined`, `rigid`, `shoe`, `extended version`, `conference version`.

Conference and earlier versions (run 2): the arXiv version histories of every arXiv
source used; for Bodirsky and Rydval this gives v1 with another title and a third
author (Section 3.2). Grädel and Pakusa, CSL 2015 version (opened). Searches to locate
copies of Holm's and Pakusa's theses are listed in run 1's hand-in.

## 3. Sources opened, and what each states

Identifiers were resolved on the arXiv abstract page (title, all authors, date
compared in run 2) or by Crossref or DataCite, as stated. "Read" gives the read depth.
Page numbers are those of the copy named.

### 3.1 The three sources named by the issue

**Holm, *Descriptive complexity of linear algebra*, PhD thesis, University of
Cambridge, 2010.** No DOI or arXiv identifier. Copy:
`https://www.cl.cam.ac.uk/~ad260/Holm_2010_phd-thesis.pdf` (supervisor's home page),
file `Holm-2010-PhD-thesis-descriptive-complexity-linear-algebra-Cambridge-Dawar-page.pdf`.
Title page matches; the declaration names the supervisor, Anuj Dawar. The year 2010
is the one in the citing papers; one search snippet gives 2011 (not checked).
Read: contents; Section 5.1 (5.1.1 and 5.1.2), pp. 73–84 (PDF pp. 81–92), full text;
the rest searched by term only. Caution: the thesis prints digits in a font that the
text extraction loses. Numbers below were decoded from the contents and running heads;
the first auditor checked pp. 80–83 on the rendered PDF.

- 5.1.1, p. 75: recalls from Cai, Fürer, Immerman that for connected $G$ with all
  degrees $\ge2$, $G^T\cong G^S$ iff $|T|\equiv|S|\pmod 2$. Lemma 5.3: a first-order
  definable system $S_{G^T}$ over $\mathrm{GF}(2)$ is solvable iff $G^T$ is even.
  Theorem 5.4: the CFI query is definable in $\mathrm{FOR}_2$.
- 5.1.2, pp. 78–84. Definition 5.5: a multipede has a **linear order on segments**
  and a constant $c$, the "foot with a shoe", on the first segment. The thesis recalls
  from Blass, Gurevich, Shelah that multipede isomorphism is in PTIME and not in
  $C^\omega$.
- p. 81: the system $S_M$ for a pair $M_1,M_2$. Variables: all feet of both
  multipedes and the hyperedges of $M_1$. Segment equations $x_e+x_f=1$. Hyperedge
  equations: for **every** triple of feet $\{e,f,g\}$ over a hyperedge $h$ of $M_1$,
  $(x_e+x_f+x_g)+x_h=1$ if the triple is positive and $=0$ otherwise; the same over
  $\iota(h)$ in $M_2$ with the same $x_h$, where $\iota$ is the segment-hypergraph
  isomorphism given by the two orders. Shoe equation $x_{c_1}+x_{c_2}=0$.
- Lemma 5.6 (p. 81): $S_M$ is first-order definable over $M$. Lemma 5.7 (p. 83):
  $S_M$ is solvable iff $M_1\cong M_2$. Theorem 5.8 (p. 84): a sentence of
  $\mathrm{FOR}_2$ defines isomorphism of multipedes.
- **How it differs from (b).** $S_M$ has feet variables, the segment equations and
  parity on foot triples, but also a variable $x_h$ per hyperedge, two multipedes, and
  the order on segments. **[derived here]** A solvable $S_M$ has many solutions: for
  each set $X$ of segments of $M_1$, flipping the feet over $X$ in $M_1$ and over
  $\iota(X)$ in $M_2$, and the $x_h$ with $|h\cap X|$ odd, maps solutions to
  solutions. The thesis proves an upper bound ($\mathrm{FOR}_2$), not a lower bound.

**Grädel and Pakusa, *Rank logic is dead, long live rank logic!*** arXiv 1503.05423v1
(title, authors Grädel and Pakusa, 18 Mar 2015, checked). Conference version: CSL 2015,
LIPIcs 41, doi 10.4230/LIPIcs.CSL.2015.390, file
`Gradel-Pakusa-2015-rank-logic-is-dead-CSL2015-LIPIcs.pdf` (Dagstuhl, open). Journal:
J. Symbolic Logic 84(1) (2019) 54–87, doi 10.1017/jsl.2018.33 (Crossref: title and
first author match, issued March 2019). File
`Gradel-Pakusa-2015-rank-logic-is-dead-arXiv1503.05423v1.pdf`. Read: arXiv v1,
Section 1 (pp. 1–3) and pp. 11–14 (Lemmas 8–11), full text; CSL version, the same
passage on p. 391. The journal PDF was served by Cambridge Core without a login, but
the record carries no open licence, so the access may have come through an
institutional network; that copy was deleted unused. Journal pages not given.

- **The passage on multipedes** (arXiv v1, p. 2; CSL 2015, p. 391, with references
  [13, 14]): rank operators "can be used to define the isomorphism problem on various
  classes of structures on which the Weisfeiler-Lehman method (and thus fixed-point
  logic with counting) fails, e.g. classes of C(ai)-F(ürer)-I(mmerman) graphs [4, 7]
  and multipedes [12, 15]. The common idea of these isomorphism procedures is to
  reduce the isomorphism problem of structures to a suitable linear equation system
  over a finite field." [12] is Gurevich and Shelah 1996, [15] is Holm's thesis. Next
  sentence: FPR captures PTIME on structures of colour class size two "(to which
  CFI-graphs and multipedes belong)". So the paper names multipede **isomorphism** as
  reducible to a linear system, with Holm as the source. Nothing on unique solutions.
- **Lemmas 9–11** (pp. 13–14), generalised CFI structures $\mathrm{CFI}_q(G,\vec d)$
  over a **connected, ordered** graph $G$ (p. 11), prime $q$, gadget values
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
  $t+\partial F$", for any prime $q$. Lemma 11 is the classification by the total
  sum, not as $\operatorname{coker}\partial$. **[derived here]** The text after Lemma 9
  gives $\mathrm{Aut}=\ker\partial$, (a2), not as a numbered statement. $G$ is ordered.
  No cover, no $H^1$, no local-triviality statement.

**Dawar, Grädel, Holm, Kopczyński, Pakusa, *Definability of linear equation systems
over groups and rings*.** LMCS 9(4:12) 2013, doi 10.2168/LMCS-9(4:12)2013; arXiv
1204.3022 (title, the five authors, and this DOI on the arXiv page, checked). File
`Dawar-Kopczynski-Holm-Gradel-Pakusa-2013-linear-systems-groups-rings-arXiv1204.3022.pdf`.
Read: abstract, introduction (pp. 1–3) and Section 5 (pp. 20–25), full text; Sections
2–4 at the level of statements found by term search.

- p. 2: Atserias, Bulatov, Dawar showed that solvability over any finite Abelian group
  is not FPC-definable and that the CFI query reduces to it.
- p. 21: "It was shown in [8] [Blass, Gurevich, Shelah 2002] that over finite fields,
  the class of invertible matrices can be defined in FPC and that there is an
  FPC-definable interpretation that associates each invertible matrix with its
  inverse." Theorem 5.6 (p. 22): the same over commutative rings with a linear order,
  and over rings that split into $k$-generated local rings. Theorem 5.8 (p. 23):
  characteristic polynomial and determinant over Galois rings are FPC-definable.
- **How it differs from (b).** No multipedes, no systems with at most one solution.
  It bears on row 1 of the E2 table only.

### 3.2 The nearest sources for Proposition U

**(i) Bodirsky, Pakusa, Rydval, *Temporal constraint satisfaction problems in
fixed-point logic*.** arXiv 2002.09451**v1** (abs page checked in run 2: this title,
authors Bodirsky, Pakusa, Rydval, 21 Feb 2020). Conference version: LICS 2020,
pp. 237–251, doi 10.1145/3373718.3394750 (Crossref: title, the three authors, 8 Jul
2020). File `Bodirsky-Pakusa-Rydval-2020-temporal-CSP-fixed-point-logic-arXiv2002.09451v1.pdf`
(saved by the first auditor). Read: pp. 29–32, from Definition 4.3 to the proof of
Corollary 4.12, full text in a text extraction; p. 31 also on a Ghostscript rendering
(run 3). The LICS text was not opened: the ACM
PDF answers a script with HTTP 403, and the Crossref licence is the ACM copyright
policy, so open status is not established. Whether the LICS text equals v1 is not
known.

- Definition 4.3 (p. 29): a 3-multipede has linearly ordered segments, two feet per
  segment, and over each hyperedge exactly four of the eight foot triples are
  positive, any two of them differing in an even number of places. Definition 4.4
  (p. 30): odd and $k$-meager 3-multipedes. Proposition 4.5 (cf. Blass, Gurevich,
  Shelah, Prop. 17): odd 3-multipedes are rigid. Proposition 4.6: odd $k$-meager 3-multipedes exist.
- Definition 4.8 (p. 30, "cf. [29], p. 12", the arXiv text of Gurevich and Shelah):
  $M_2$ is obtained from $M_1$ by transposing the feet of a segment $s$ if both have
  the same domain and relations except that a positive triple $t$ of $M_1$ is positive
  in $M_2$ iff $s$ is not a segment of $t$. Lemma 4.9 (p. 31, cf. Gurevich and Shelah,
  Lemma 4.5): for $2k$-meager $M_1,M_2$ related in this way, $M_1\equiv_{C^k}M_2$,
  also with constants for every segment.
- **Proposition 4.10** (p. 31): for every $k\ge2$ there are Boolean vectors
  $b,c\ne0$ and a Boolean matrix $A$ with 3 non-zero entries per row such that (1)
  $Ax=0$ only admits the trivial solution; (2) $Ax=c$ has a solution and $Ax=b$ has
  none; (3) $\mathbb I_{A,b}\equiv_{C^{2k}}\mathbb I_{A,c}$, where $\mathbb I_{A,b}$ is
  the system as a structure. The index is $C^{2k}$: so it reads in my extraction, on
  my Ghostscript rendering of p. 31 (run 3), and on the rendered page read by the
  second audit. The first audit's $C^k$ was a misreading. Lemma 4.9 on the same page
  has $\equiv_{C^k_{\infty\omega}}$.
- Observation 4.11 (cf. Blass, Gurevich, Shelah, proof of Thm 23): for an
  order-preserving bijection $f$ and a set $X$ of segments, $f_X$ is an isomorphism
  $M_1\to M_2$ iff the indicator $t_X$ solves $A'x=b'$, where $A'$ is the
  hyperedge–segment incidence matrix and $b'[i]=0$ iff $f$ preserves positivity at
  the $i$-th hyperedge.
- Proof (pp. 31–32): $M_1$ odd and $12k$-meager; $M_2$ by transposing the feet of "an
  arbitrary segment $g$"; the proof states that $M_1\not\cong M_2$, so $A'x=b'$ is
  unsolvable; $A'x=0$ has only the trivial solution by rigidity. Local solvability of
  $\mathbb I_{A',b'}$ comes from the game of Lemma 4.9 with constants for all
  segments. The Atserias–Dawar construction (their Lemma 2 and Lemma 3) turns
  $A'x=b'$, $A'x=1$, $A'x=0$ into $Ax=b$, $Ax=c$, $Ax=z$ with
  $\mathbb I_{A,b}\equiv\mathbb I_{A,z}\equiv\mathbb I_{A,c}$. Corollary 4.12 (p. 32)
  is a homogeneous form used for $\mathrm{CSP}(\mathbb Q;X)$.
- **[derived here; computed] One step of the v1 proof fails as written.** By
  Definition 4.3, the positive triples over a hyperedge form one of the two classes of
  four triples with pairwise even differences. Definition 4.8 removes $M_1$'s class
  over each hyperedge through $g$, so $M_2$, being a 3-multipede, has the other class
  there. Hence the map $\sigma_g$ that swaps the two feet of $g$ and fixes all else
  is an isomorphism $M_1\to M_2$; it fixes every segment, so it respects the order and
  constants for segments. So $M_1\cong M_2$, and for $f=\mathrm{id}$ the indicator of
  $\{g\}$ solves $A'x=b'$. The sentence "Hence $M_1$ and $M_2$ are non-isomorphic. But
  then $A'x=b'$ cannot have a solution" does not hold. Check:
  `checks/T-05_v1_transposition_check.py` and its log (Example 4.7, all nine $g$, and
  50 random hypergraphs: no exception; the second audit confirmed it with
  `checks/audit2_T-05_v1_gap_check.py`). The same point for the arXiv form of Lemma 4.2
  of Gurevich and Shelah is recorded in `ledger/2026-12-07-T-01-auditor-1.md`, item 1
  of its checks (an in-repo audit, not a published source). The later version (ii) replaces this step by the
  two expansions with a constant on either foot of one segment, which are not
  isomorphic by rigidity. **[derived here]** The statement of Proposition 4.10 follows
  from Proposition 4.21 of (ii), except "3 non-zero entries per row" (see below).

**(ii) Bodirsky and Rydval, *On the descriptive complexity of temporal constraint
satisfaction problems*.** arXiv 2002.09451v8 (abs page: this title, authors Bodirsky
and Rydval; the version history runs v1 to v8). p. 1, footnote: "An extended version
of an article which appeared in LICS 2020 [19]". Journal: J. ACM 70(1), doi
10.1145/3566051 (Crossref: title and journal match, issued 19 Dec 2022). File
`Bodirsky-Rydval-2020-temporal-CSP-descriptive-complexity-arXiv2002.09451.pdf`.
Read: p. 1 footnote; Introduction p. 4 (the passage below); Section 4 from
Definition 4.13 (p. 29) to Theorem 4.23 (p. 32), full text; acknowledgements (p. 55).
The journal numbering was not compared.

- **Introduction, p. 4:** "In our inexpressibility result for 3-Ord-Xor-Sat, we use a
  Datalog-reduction from satisfiability of mod-2 equations restricted to those systems
  which have at most one solution." The source thus names the class of (b0).
- Definition 4.13 (p. 29): $E_{G,\ell}$ has a relation for every length $j\in[\ell]$
  and right-hand side $g\in G$; the homogeneous companion of an instance moves every
  tuple to the relation with right-hand side $0$.
- Definition 4.14 (p. 30): multipedes with a linear order on segments, triples stored
  as ordered tuples. Proposition 4.16: odd multipedes are rigid. Lemma 4.17 (from
  Gurevich and Shelah, Lemma 4.5): for a $2k$-meager multipede, the two expansions by
  a constant on the two feet of "one particular segment" are $C^k$-equivalent, also
  with constants for all segments. Proposition 4.18: odd $k$-meager multipedes exist.
- p. 31: $A$ is the system "incidence matrix times $\bar x=0$" (one variable per
  segment, one equation $x_a+x_b+x_c=0$ per hyperedge). Lemma 4.19 (cf. Blass,
  Gurevich, Shelah, proof of Thm 23): for $X\subseteq Y\subseteq\mathrm{SG}(M)$, let
  $h_{X,Y}$ be the map on $Y\cup\mathrm{sg}^{-1}(Y)$ that swaps the feet of the
  segments in $X$ and fixes the rest, and $\tilde h_{X,Y}\colon Y\to\{0,1\}$ the
  indicator of $X$. Then $h_{X,Y}$ is a partial isomorphism from $M$ to $M$ iff
  $\tilde h_{X,Y}$ is a partial homomorphism from $A$ to $E_{\mathbb Z_2,3}$.
- **Proposition 4.21** (p. 31): for every $k\ge3$ there are instances $A_1,A_2$ of
  $\mathrm{CSP}(E_{\mathbb Z_2,3})$ such that (1) they have the same homogeneous
  companion, which only has the trivial solution; (2) $A_1$ has no solution and $A_2$
  has one; (3) $A_1\equiv_{C^k}A_2$.
- Proof (pp. 31–32): $A_2'$ is $A$ with $x_s=0$ added, $A_1'$ is $A$ with $x_s=1$ added,
  $s$ the first segment; the Atserias–Dawar construction (Lemma 4.22) gives
  $A_i=G(A_i')$, which contains, for each equation $x_1+\dots+x_j=b$ and all
  $a_1,\dots,a_j\in\{0,1\}$, the equation $x_{1,a_1}+\dots+x_{j,a_j}=b+a_1+\dots+a_j$.
  Equations have **at most three** variables: the pin gives one-variable equations
  $x_{s,a}=b+a$. Theorem 4.23 (p. 32): $\mathrm{CSP}(\mathbb Q;X)$ is not expressible
  in FPC.
- Acknowledgements (p. 55): the authors thank Wied Pakusa "for the idea how to use the
  multipedes construction in our context".

**(ii′) The final systems are feet-systems.** The first audit read this and confirmed
it by `checks/audit_T-05_br_feet_check.py`. I checked the reading step by step against
p. 31 and the script. **[derived here]**
1. Variables of $A_i$: the pairs $(t,a)$, $t$ a segment, $a\in\{0,1\}$. These are the
   feet of the standard-form multipede of STATE.md E2 step 1.
2. For a hyperedge (all orderings) the equations are
   $x_{t_1,a_1}+x_{t_2,a_2}+x_{t_3,a_3}=a_1+a_2+a_3$. So the relation "length 3,
   right side 0" is the set of positive foot triples (bits sum to 0), and "length 3,
   right side 1" the negative ones. $A_1$ and $A_2$ have the same ternary relations.
3. Pins: $A_2$ has $x_{s,0}=0$, $x_{s,1}=1$; $A_1$ has $x_{s,0}=1$, $x_{s,1}=0$.
4. Under $z=x+1$ a positive triple gives $z_a+z_b+z_c=1$, as in $\Sigma(M)$; a negative
   triple gives $z_a+z_b+z_c=0$, which follows from $\Sigma(M)$; the segment equation
   $z_{(t,0)}+z_{(t,1)}=1$ is not in $A_i$ but follows from two triple equations over a
   hyperedge through $t$ (every segment of an odd multipede lies in one). $A_2$'s pins
   become $z_{(s,0)}=1$ and $z_{(s,1)}=0$; $A_1$'s become $z_{(s,1)}=1$ and
   $z_{(s,0)}=0$.
5. So $A_2$ and $\Sigma(M)+[z_{(s,0)}=1]$ have the same solution set after $z=x+1$
   (one point: $z_{(t,a)}=1+a$), and $A_1$ and $\Sigma(M)+[z_{(s,1)}=1]$ are both
   unsolvable. The script reports this on Example 4.20 and 200 random odd hypergraphs.
6. The order on segments is used only to pick $s$; the systems $A_i$ carry no order,
   and Lemma 4.17 holds for any segment with constants for all segments. In v1 the
   segment is arbitrary. Proposition U also takes the foot $f$ as a parameter.

What still differs from (b1) and from U's proof, as far as I can see:
- **Presentation.** $A_i$ lists equations for negative triples and none for segments,
  in the variable $x=z+1$. As structures, $A_i$ and $\Sigma(M)+[z_f=1]$ are different;
  each is first-order definable from the other on odd multipedes **[derived here, not
  checked]**, at the cost of a few variables.
- **What the source says.** It does not call $A_i$ the feet-system of the multipede,
  does not mention orientations, and does not present $A_i$ as interpreted in $M$; it
  builds $A_i$ from the segment system by the Atserias–Dawar construction.
- **Proof route.** (3) is proved by a Duplicator strategy transferred from the game on
  $M$ with constants for all segments (Lemma 4.17, from the arXiv text of Gurevich and
  Shelah, $2k$-meager) through existential pebble games and Atserias–Dawar Lemma 2,
  with $6k$-meager multipedes. U's step 4 instead interprets $\Sigma(M)+[z_f=1]$ in
  $(M,f)$ and uses Lemma 4.2 of Gurevich and Shelah (journal form). The meagerness
  parameters differ.
- **(b0') is not stated** in (i), (ii) or (iii); it follows in one line, see 3.2(iv).

**(iii) Pinsker, Rydval, Schöbi, Spiess, Winkler, *Three fundamental questions in
modern infinite-domain constraint satisfaction*.** arXiv 2502.06621 (abs page: this
title, the five authors, 10 Feb 2025); file
`Pinsker-Rydval-Schoebi-Spiess-Winkler-2025-arXiv2502.06621v4.pdf` (v4, saved by the
first auditor). MFCS 2025, doi 10.4230/LIPIcs.MFCS.2025.83 (DataCite: title matches,
2025, four creators Pinsker, Rydval, Schöbi, Spiess). Read: Section 4.3, p. 28 and the
top of p. 29, full text in a text extraction.
- p. 28: "It is well-known that the class of all satisfiable systems of mod-2
  equations cannot be defined in FPC [2]. However, the fact that CSP(Q;X) is not
  solvable in FPC does not immediately follow from the aforementioned result about
  mod-2 equations. Instead, one needs to specifically prove the inexpressibility in
  FPC for overdetermined systems of equations, i.e., those whose homogeneous companion
  only has the trivial solution $\bar 0$." [2] is Atserias, Bulatov, Dawar 2009; [37]
  is Bodirsky and Rydval, J. ACM, with the note that a conference version under the
  title "Temporal Constraint Satisfaction Problems in Fixed-Point Logic" appeared at
  LICS.
- Lemma 4.10 (p. 28, "Proof of Theorem 4.23 in [37]"): for every $k$ there are
  structures $A_k,B_k$ with relations $R_i$ of arities $2,3,4,5$, equivalent in the
  $k$-variable counting logic, such that, reading $R_i(x_1,\dots,x_i)$ as
  $x_1+\dots+x_i=0$ mod 2, (1) $A_k$ has a solution mapping at least one variable of
  each equation to 1, and (2) $B_k$ only has the trivial solution. This is a
  homogeneous form, not the solvability statement itself.

**(iv) (b0') follows from (b0) in one line** (argument of the first audit, checked
here). Suppose $\varphi(v)\in C^m$ defines, on every system with exactly one solution,
the set of variables set to 1. Let $\psi$ say: for every relation "length $j$, right
side $b$" and every tuple in it, the number of entries satisfying $\varphi$ has parity
$b$. Evaluating $\varphi$ at one entry while the other at most two are held needs at
most $m+2$ variables, so $\psi\in C^{m+2}$. $\psi$ holds in $A_2$ and fails in $A_1$,
which has no solution. With $k=\max(3,m+2)$ this contradicts Proposition 4.21(3). FPC
formulas are equivalent on finite structures to formulas of some $C^m$. Run 1 called
(b0') "not addressed" because "the unique solution of $A_2$ is $x_{v,a}=a$, which is
first-order definable". That was wrong: the structure $A_2$ consists of its variables
and relations only and does not carry the index $a$; by the argument just given, no
$C^k$ formula defines that solution.

### 3.3 Other sources on multipedes and linear systems

**Blass, Gurevich, Shelah, *On polynomial time computation over unordered
structures*.** arXiv math/0102059 (title, authors Blass, Gurevich, Shelah, 7 Feb 2001,
checked); J. Symbolic Logic 67(3) (2002) 1093–1125, doi 10.2178/jsl/1190150152 (key
`bgs2002` in `checks/round22_citation_check.json`: Crossref title, authors, year 2002
match). File `Blass-Gurevich-Shelah-2002-polytime-unordered-structures-arXiv-math0102059.pdf`.
Read: abstract, the overview in Section 1, and Section 5 (pp. 26–32), full text.

- Definitions 13–16 (pp. 26–27): 2-, 3-, 4-multipedes; odd. Proposition 17 (p. 28):
  odd 3- and 4-multipedes are rigid. Proposition 18: odd $l$-meager multipedes of
  every size exist. **Proposition 19** (p. 28, combining Lemmas 4.2 and 4.5 of
  Gurevich and Shelah): "No formula of $C^l_{\infty,\omega}$ can distinguish between
  the two feet of any segment in an $l$-meager multipede."
- Definition 20 (p. 29): multipede with a shoe. Theorem 21: isomorphism of
  4-multipedes with shoes is in $\tilde{\mathrm{CPT}}$. **Theorem 22** (p. 30): it is
  not in $C^\omega_{\infty,\omega}$; p. 31: the same holds for 3-multipedes "with the
  same proof".
- **Theorem 23** (pp. 31–32): isomorphism of 3-multipedes with shoes is in PTime, by
  reduction to $A\vec x=\vec v$ over $\mathbb Z/2$, $A$ the hyperedge–segment incidence
  matrix, built with an auxiliary order of the input. Question 24: is it in
  $\tilde{\mathrm{CPT}}+\mathrm{Card}$ or $\tilde{\mathrm{CPT}}$?
- **How it differs from (b).** The lower bound (Theorem 22) is about multipede
  isomorphism, not about a class of linear systems. **[derived here]** For odd
  multipedes $A$ has trivial kernel, so the system of Theorem 23 has at most one
  solution; the paper does not remark it. This is the source of Observation 4.11 of
  (i) and Lemma 4.19 of (ii).

**Gurevich and Shelah, *On finite rigid structures*,** J. Symbolic Logic 61 (1996),
doi 10.2307/2275675; arXiv math/9411236. Read here: term search of the arXiv TeX for
`linear`, `equation`, `solvab`, `shoe`, and the end of Section 4. No linear systems
and no shoes. Lemma 4.2 itself is the subject of T-01 and T-02, not of this note.

**Lichter, *Separating rank logic from polynomial time*.** arXiv 2104.12999 (title,
author, 27 Apr 2021, doi 10.1145/3572918 on the arXiv page, checked). Read: p. 2.
"Another example that demonstrates the expressiveness of rank logic are multipedes.
These structures come also with an isomorphism problem, which cannot be defined in
IFP+C but in rank logic [21, 23]." [23] is Holm's thesis.

**Abu Zaid, Grädel, Grohe, Pakusa, *Choiceless Polynomial Time on structures with
small Abelian colour classes*.** Author copy `https://logic.rwth-aachen.de/pub/pakusa/cptcan.pdf`,
6 pages, file `Pakusa-et-al-cptcan-RWTH-author-copy.pdf`; published version doi
10.1007/978-3-662-44522-8_5 (per `sources/README.md`); which version the copy is was
not checked. Read: abstract and p. 2: CPT captures PTIME on 2-bounded structures, so
"the isomorphism problem of multipedes is definable in CPT", answering Question 24 of
Blass, Gurevich, Shelah. Bears on E2 row 2 (CPT) and Q3.

**Atserias, Bulatov, Dawar, *Affine systems of equations and counting infinitary
logic*,** TCS 410 (2009), doi 10.1016/j.tcs.2008.12.049. Copy read: Newton Institute
preprint NI07002, file `Atserias-Bulatov-Dawar-2007-affine-systems-Newton-preprint-NI07002.pdf`.
Read: the construction, Lemmas 5–7 and Theorem 9 (preprint pp. 5–7). Theorem 9: for
every nontrivial finite Abelian $G$, $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$, with witnesses $E_aH^u$ over a connected 3-regular $H$
(solvable iff $a=0$, Lemma 5). **[derived here]** The solvable instance has as many
solutions as the cycle space of $H$ over $G$; no uniqueness.

**Grädel, Grohe, Pago, Pakusa, *A finite-model-theoretic view on propositional proof
complexity*.** arXiv 1802.09377 (title, the four authors, 26 Feb 2018, checked);
running head LMCS 15:1. Read: Lemma 4.15 and part 1 of the proof of Theorem 4.12
(pp. 4:25–4:26). Over $\mathbb Q$, FPC defines solvability, a solution, and a
generating set of the kernel. A contrast only.

**Schweitzer and Seebach,** arXiv 2101.05142 (checked): Section 2.4 (pp. 5–6),
automorphisms of the multipede graphs of Neuen and Schweitzer correspond to solutions
of $M(G)y=0$; no definability statement. **Neuen and Schweitzer,** arXiv 1705.03686
(checked): term search only.

Opened, term search only, no hits for multipedes or unique-solution systems: Blass,
Gurevich, Shelah, *Choiceless polynomial time*, arXiv math/9705225; Dawar, Grädel,
**Pakusa**, *Approximations of isomorphism and logics with linear-algebraic
operators*, arXiv 1902.06648 (file renamed in run 2 to
`Dawar-Gradel-Pakusa-2019-approximations-isomorphism-arXiv1902.06648.pdf`); Dawar,
Grädel, Lichter, *Limitations of the invertible-map equivalences*, arXiv 2109.07218
(all authors checked in run 2); slides of A. Dawar (`~ad260/talks/beroun4.pdf`) and of
B. Pago (`~btp26/esslli/lecture4.pdf`).

### 3.4 Sources on CFI classification and cohomology (for E1)

**Cai, Fürer, Immerman 1992,** doi 10.1007/BF01305232. File
`Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf`
(downloaded by another run; provenance not checked). Read: Lemma 6.2 and the first part
of its proof (PDF p. 17), and the passage in the proof of Corollary 7.1 (PDF p. 19).
Lemma 6.2: for finite connected $G$ with every degree $\ge2$, the graph with exactly
$t$ twisted edges is isomorphic to $X(G)$ iff $t$ is even and to $\tilde X(G)$ iff $t$
is odd; the proof shows $X(G)\not\cong\tilde X(G)$. Proof of Corollary 7.1: with
twisted vertices and edges, the type is the sum mod 2 of their numbers.

**Roberson, *Oddomorphisms and homomorphism indistinguishability over graphs of
bounded degree*,** arXiv 2206.10321 (title, author, 21 Jun 2022, checked); file
`Roberson-2022-oddomorphisms-arXiv2206.10321.pdf`. Read: Lemma 3.2 with proof (PDF
p. 9). The CFI graph $G_U$ has vertices $(v,S)$, $S\subseteq E(v)$ of the parity
fixed by $U$. Lemma 3.2: for connected $G$ and $|U|\equiv|U'|\pmod 2$,
$G_U\cong G_{U'}$; the proof shows $G_U\cong G_{U\triangle\{u,v\}}$ for each edge $uv$
by flipping $uv$ in the gadgets at $u$ and $v$. **[derived here]** That flip is
$U\mapsto U+\partial(uv)$: the vertex-charge form of (a1), one direction, with
single-edge flips. No cokernel or cohomology.

**Neuen, *Homomorphism-distinguishing closedness for graphs of bounded tree-width*,**
arXiv 2304.07011 (title, author, 14 Apr 2023, checked); file
`Neuen-2023-homomorphism-distinguishing-closedness-arXiv2304.07011.pdf`. Read:
the definition and the lead-in sentence (PDF p. 3) and Lemma 3.2 (top of PDF p. 4,
checked on a rendering in run 3). Lemma 3.2, "well-known": for
connected $G$ and $U,U'\subseteq V(G)$, $\mathrm{CFI}(G,U)\cong\mathrm{CFI}(G,U')$ iff
$|U|\equiv|U'|\pmod 2$. Same vertex-charge model as Roberson. This is (a1) in E1's
charge form, as a parity statement.

**Ó Conghaile, *Cohomology in constraint satisfaction and structure isomorphism*,**
MFCS 2022, doi 10.4230/LIPIcs.MFCS.2022.75; arXiv 2206.15253 (title, author, 30 Jun
2022, checked). File `OConghaile-2022-cohomology-CSP-SI-arXiv2206.15253.pdf`. Read:
abstract, Section 5.2 (pp. 11–12), opening of Appendix F.3. Fact 9 (p. 11),
"well-known": for a prime power $q$, an ordered graph $G$ and
$g,h\colon E(G)\to\mathbb Z_q$, $\mathrm{CFI}_q(G,g)\cong\mathrm{CFI}_q(G,h)$ iff
$\sum g=\sum h$. Theorem 12 (p. 12): a fixed $k$ such that for all $q$ and $\sum g=0$,
cohomological $k$-equivalence of $\mathrm{CFI}_q(G,g)$ and $\mathrm{CFI}_q(G,h)$
coincides with isomorphism. The cohomology is Čech cohomology of the presheaf of
local partial isomorphisms, not of the gadget cover.

**Abramsky, Barbosa, Kishida, Lal, Mansfield, *Contextuality, cohomology and
paradox*,** CSL 2015, doi 10.4230/LIPIcs.CSL.2015.211; arXiv 1502.03097. Read:
abstract, Theorem 21 (Section 6, p. 15):
$\mathrm{AvN}_R(S)\Rightarrow\mathrm{SC}(\mathrm{Aff}\,S)\Rightarrow\mathrm{CSC}_R(S)\Rightarrow\mathrm{CSC}_{\mathbb Z}(S)\Rightarrow\mathrm{SC}(S)$.
No CFI graphs and no isomorphism types. **Abramsky,** arXiv 2206.12156 (checked):
term search only.

**Gkantzounis, *Cohomological k-equivalence does not capture graph isomorphism*,**
arXiv 2611.26672v1, research manuscript of 19 Nov 2026 (title, single author,
checked). Read: pp. 1–5 (abstract, Section 1, start of Section 4) and, in run 2,
Lemma 7 with proof (pp. 14–15). Theorem 1: for every $k\ge1$ there are graphs
$A_k\not\cong B_k$ that are cohomologically $k$-equivalent. The part over
$\mathbb F_3$ uses $\partial T=\sum_{i\in T}(T\setminus\{i\})$ on spaces spanned by
subsets of an index set $D$. **Lemma 7 (Lift test, pp. 14–15):** for its graphs,
$G^\circ(b,c)\cong G^\circ(\hat b,\hat c)$ iff there is a permutation $g$ of $D$ with
$[\hat b]=[gb]$ in the cokernel $Q$ and $\mathrm{sgn}(g)=(-1)^{p(c)+p(\hat c)}$. The
proof: an isomorphism gives shifts with $\partial h=\hat b-gb$ and a second system
over $\mathbb F_2$ on a connected graph $J$, which "is solvable exactly when its
right-hand sides have sum zero". **Difference.** Isomorphism by equality of cokernel
classes is the shape of (a1) and (a3), but for a boundary map on subsets of $D$ over
$\mathbb F_3$, not the graph boundary of a CFI base.

**Pago, ESSLLI 2025 lecture 3 slides,** `https://www.cl.cam.ac.uk/~btp26/esslli/lecture3.pdf`,
file `Pago-2025-ESSLLI-lecture3-slides.pdf`. Read: the slides "Tseitin systems" (PDF
pp. 18, 20, 21). Lemma: $T(G,\lambda)$, one variable per edge and one equation
$\sum_{e\ni v}x_e=\lambda(v)$ per vertex, is satisfiable over $\mathbb Z_2$ iff
$\sum_v\lambda(v)=0$. The slide (numbered 9, PDF p. 18) states no connectedness
hypothesis in the text extraction; **[derived here]** the "if" direction needs $G$
connected. This is $\operatorname{im}\partial=$ the even-sum vectors, i.e.
$\operatorname{coker}\partial\cong\mathbb Z_2$ for connected $G$, and (a4) follows:
contract $V\setminus U$ to one unconstrained vertex.

**Itsykson, Riazanov, Smirnov, *Tight bounds for Tseitin formulas*,** SAT 2022,
LIPIcs 236, doi 10.4230/LIPIcs.SAT.2022.6 (DataCite, checked in run 3: title, the
three authors, 2022; the DOI is printed on p. 6:1 of the copy). File
`Itsykson-Riazanov-Smirnov-2022-tight-bounds-Tseitin-SAT2022-LIPIcs.pdf` (Dagstuhl,
open; saved by the second auditor). Read in run 3: the definitions of Tseitin
formulas and Lemmas 2.12 to 2.18 (pp. 6:7–6:8), full text in a text extraction, and
the proof of Theorem 3.1 that uses Lemma 2.17 (p. 6:8).
- Setting (p. 6:7): $G=(V,E)$ a graph, $c\colon V\to\{0,1\}$ a charge; $T(G,c)$ has a
  variable $x_e$ per edge and, for each vertex $v$, the parity condition
  $P_v\colon\sum_{e\in E(v)}x_e\equiv c(v)\pmod 2$, written in CNF in the canonical
  way. $T(G,c)$ is the conjunction of all $P_v$.
- **Lemma 2.12** (p. 6:7, "Folklore, see, e.g., [31]", [31] = Urquhart 1987): $T(G,c)$
  is satisfiable iff for every connected component $C$ of $G$ the charges in $C$ sum to
  $0$ mod 2.
- **Lemma 2.18** (p. 6:8, "Folklore, see, e.g., [18, Lemma 5.2]", [18] = Glinskih and
  Itsykson, Theory Comput. Syst. 65(3) (2021) 613–633, doi 10.1007/s00224-020-10007-8):
  let $G$ be a **2-connected** graph and $T(G,c)$ unsatisfiable; then $T(G,c)$ is
  minimally unsatisfiable, i.e. removing any of its clauses makes it satisfiable.
- Context (p. 6:7): Lemma 2.17 ([18, Lemma 5.5]): for connected $G$ and a connected
  subgraph $G'$ with at least one edge, obtained by deleting vertices and edges, every
  unsatisfiable $T(G,c)$ has an assignment to the variables of $E\setminus E'$ that
  falsifies no clause. Lemma 2.18 is invoked again on p. 6:9 for a 2-connected graph
  (seen by term search only).

**How it relates to (a4)** **[derived here]**. Statement (a4) is: for connected $G$
and every proper $U\subsetneq V$, every $\tau\in\mathbb Z_2^U$ is
$(\partial x)|_U$ for some $x\in\mathbb Z_2^E$. Equivalently, for connected $G$: for
every charge $c$ with odd sum and every vertex $v$, the system $T(G,c)$ with the whole
parity condition $P_v$ removed is satisfiable ("vertex-level" minimal
unsatisfiability). Proof of the equivalence: given $\tau$ and $v\notin U$, put
$c=\tau$ on $U$, $0$ on $V\setminus(U\cup\{v\})$, and $c(v)$ so that the sum is odd;
a solution of $T(G,c)$ without $P_v$ has $(\partial x)|_U=\tau$. Conversely take
$U=V\setminus\{v\}$.
- Lemma 2.18 is the **clause-level** statement under the **stronger hypothesis**
  "2-connected". Removing one clause of $P_v$ and getting a satisfiable formula implies
  that removing all of $P_v$ does. So for 2-connected bases (a4) is a **consequence** of
  Lemma 2.18, in one line; it is weaker than Lemma 2.18, not the same, and not a special
  case of it.
- For bases that are connected but not 2-connected, which E1 allows, Lemma 2.18 does
  not apply. There (a4) is a consequence, in one line, of Lemma 2.12 of the same paper:
  for connected $G$ the image of $\partial$ is the set of even-sum vectors, and the
  restriction of that set to a proper $U$ is all of $\mathbb Z_2^U$.
- Neither lemma states (a4) in the form of E1 (surjectivity onto $\mathbb Z_2^U$, or
  "twisted and untwisted graphs agree locally").

Term search only: Grohe, Lichter, Neuen, Schweitzer, arXiv 2308.11970, p. 5:
"$\mathrm{CFI}(G,f)$ and $\mathrm{CFI}(G,g)$ are isomorphic if and only if modulo 2 we
have $\sum f=\sum g$" (edge labels). Chen, Flum, Liu, arXiv 2507.01459: the
introduction calls the twisted and untwisted graphs "locally indistinguishable",
pointing to Corollary 6.3 ($X^e(G)\cong X^{e'}(G)$ for edges $e,e'$).

## 4. Not opened (for the owner)

- Pakusa, PhD thesis, RWTH Aachen (2015 or 2016), *Linear equation systems and the
  search for a logical characterisation of polynomial time*. The author-page link
  returns 404; the RWTH publication server (record 567588) answers scripts with a bot
  challenge; not bypassed; the third-party mirror was not used. **Relevance:** Pakusa
  is a co-author of the LICS 2020 version (i), and Ó Conghaile's Lemma 32 credits a
  CFI solvability lemma to Lemma 4.36 of the thesis (first audit, not verified here).
- Bodirsky, Pakusa, Rydval, LICS 2020 (doi 10.1145/3373718.3394750): ACM PDF refused
  to a script (403); open status not established. Whether it contains Proposition 4.10,
  and with which proof, is not known.
- Grädel and Pakusa, J. Symbolic Logic 2019: open status not established.
- Journal versions of Bodirsky–Rydval and of Blass–Gurevich–Shelah: not read.
- Atserias and Dawar, *Definable inapproximability* (Lemma 2 used by (i) and (ii)):
  not opened.
- Found by the first audit's search agent and not opened by me: Neuen and Schweitzer,
  arXiv 1705.03283, Lemma 4.4; Lichter, arXiv 2210.07869, Section 7.1; Ó Conghaile,
  arXiv 2206.15253, Lemma 32.
- Work on homomorphism indistinguishability and game comonads (Lichter, Pago, Seppelt,
  arXiv 2308.05693; Dawar, Jakl, Reggio, arXiv 2105.03274): found by search, not
  opened; the snippets mention neither multipedes nor unique-solution systems.
- The source of the Tseitin satisfiability criterion for disconnected graphs ("[28]"
  in a snippet of Itsykson and others): not opened. The criterion itself is Lemma 2.12
  of Itsykson, Riazanov, Smirnov 2022 (read, Section 3.4).
- Glinskih and Itsykson 2021, doi 10.1007/s00224-020-10007-8, Lemma 5.2 (the source
  that Lemma 2.18 of Itsykson, Riazanov, Smirnov cites): not opened; an arXiv title
  query found no copy, and the DOI was not resolved.

## 5. Result per statement

- **(a1)** Found in: Cai, Fürer, Immerman 1992, doi 10.1007/BF01305232, Lemma 6.2
  (author copy, PDF p. 17), which states the classification by the parity of twisted
  edges for connected $G$ with degrees $\ge2$; Neuen, arXiv 2304.07011, Lemma 3.2
  (p. 4), which states $\mathrm{CFI}(G,U)\cong\mathrm{CFI}(G,U')$ iff
  $|U|\equiv|U'|\pmod2$ for connected $G$, in E1's vertex-charge form, as well-known;
  Roberson, arXiv 2206.10321, Lemma 3.2 (p. 9), whose proof is the single-edge flip
  $U\mapsto U\triangle\{u,v\}$; Grädel and Pakusa, arXiv 1503.05423v1, Lemmas 10–11
  (p. 14), which state the action $d^*=d+\sum_{e\in E(v)}\pi(e)$ and the
  classification by $\sum\vec d$ over $\mathbb F_q$ for connected ordered $G$. None
  states it as $\operatorname{coker}\partial$.
- **(a2)** Found in substance in: Grädel and Pakusa, arXiv 1503.05423v1, p. 13, text
  after Lemma 9, which states that $\pi$ stabilises the gadget at $v$ iff
  $\sum_{e\in E(v)}\pi(e)=0$ and that automorphisms form a subgroup of $\Gamma$ (the
  reading as $\ker\partial$ is mine).
- **(a3)** No source found after a search under: E1 queries 1–4 of Section 2 and the
  in-text terms `cohomolog`, `cokernel`, `torsor`, `H^1`, `first cohomology`. Nearest:
  Gkantzounis, arXiv 2611.26672, Lemma 7 (pp. 14–15), isomorphism by equality of
  cokernel classes for another boundary map; Ó Conghaile, arXiv 2206.15253, Theorem 12
  (p. 12), Čech cohomology of the presheaf of local isomorphisms; Abramsky and others,
  arXiv 1502.03097, Theorem 21 (p. 15).
- **(a4)** Found in substance, for 2-connected bases, in: Itsykson, Riazanov,
  Smirnov, SAT 2022, doi 10.4230/LIPIcs.SAT.2022.6, Lemma 2.18 (p. 6:8), marked
  folklore with a pointer to Glinskih and Itsykson 2021, Lemma 5.2, which states that
  for 2-connected $G$ an unsatisfiable Tseitin formula $T(G,c)$ becomes satisfiable
  when any one clause is removed. (a4) for 2-connected bases is a consequence of it in
  one line, and is weaker (Section 3.4) [derived here]. For connected bases that are not
  2-connected, (a4) is a consequence in one line of Lemma 2.12 (p. 6:7) of the same
  paper, the folklore criterion "$T(G,c)$ is satisfiable iff every connected component
  has even charge sum" [derived here]. A source stating (a4) itself for connected bases,
  as surjectivity onto $\mathbb Z_2^U$: none found after a search under E1 queries 5–7
  of Section 2 (local isomorphism or local indistinguishability, minimal
  unsatisfiability of Tseitin formulas, deletion of a vertex or gadget) and the in-text
  terms `locally`, `satisfiable`. Also near: Pago, ESSLLI 2025 lecture 3 (the
  criterion for connected $G$); Chen, Flum, Liu, arXiv 2507.01459, "locally
  indistinguishable" (term search only).
- **(b0)** Found in: Bodirsky and Rydval, arXiv 2002.09451v8, Proposition 4.21 (p. 31),
  which states that for every $k\ge3$ there are mod-2 systems with at most three
  variables per equation, with the same homogeneous companion having only the trivial
  solution, one unsolvable and one solvable, that are $C^k$-equivalent; the same
  source, Introduction p. 4, names the restriction to "those systems which have at most
  one solution"; Pinsker, Rydval, Schöbi, Spiess, Winkler, arXiv 2502.06621v4, Section
  4.3 (p. 28), which says that the inexpressibility in FPC "for overdetermined systems
  of equations, i.e., those whose homogeneous companion only has the trivial solution"
  had to be proved and attributes it to Bodirsky and Rydval. Earlier form: Bodirsky,
  Pakusa, Rydval, arXiv 2002.09451v1 (LICS 2020 title), Proposition 4.10 (p. 31): one
  matrix with three non-zero entries per row and trivial kernel, two right-hand sides,
  one solvable, $C^{2k}$-equivalent; **[derived here, computed]** its proof as written
  in v1 has a gap (Section 3.2(i)); v8's proof repairs it. The step from the pairs to
  $C^\omega_{\infty\omega}$ and FPC is one line.
- **(b0')** Not stated in the sources found. It follows from (b0) in one line
  (Section 3.2(iv), the first audit's argument, checked here). So the nearest source
  is the same as for (b0): Bodirsky and Rydval, arXiv 2002.09451v8, Proposition 4.21
  (p. 31), plus that one-line argument. A source stating (b0') itself: none found
  after a search under U queries 2, 4 and 9 of Section 2 and the in-text terms.
- **(b1)** Found in substance in: Bodirsky and Rydval, arXiv 2002.09451v8, proof of
  Proposition 4.21 (pp. 31–32): the final systems $A_1,A_2$ are, after $z=x+1$ and up
  to equations that follow from the others, $\Sigma(M)+[z_{(s,1)}=1]$ and
  $\Sigma(M)+[z_{(s,0)}=1]$ for the standard-form multipede. This is the reading of the
  first audit, checked here step by step (Section 3.2(ii′)); the source does not say
  it, does not mention orientations, and builds the systems from the segment system.
  A source that defines the feet-system on an unordered 2-multipede by an
  interpretation and names its solution as the orientation: none found after a search
  under U queries 3, 6 and 10 of Section 2. Nearest otherwise: Holm 2010, $S_M$ of
  Section 5.1.2 (pp. 81–83).
- **(b2)** Found in: Blass, Gurevich, Shelah, arXiv math/0102059, Theorem 23
  (pp. 31–32), isomorphism of 3-multipedes with shoes as $A\vec x=\vec v$ on segment
  variables, built with an order of the input; Holm 2010, Lemma 5.7 and Theorem 5.8
  (pp. 83–84), first-order with counting, for ordered multipedes. Grädel and Pakusa
  (arXiv v1, p. 2; CSL 2015, p. 391) and Lichter (arXiv 2104.12999, p. 2) cite these.
- **Audit point (c) of E2.** The Grädel–Pakusa passage exists and concerns
  isomorphism. The sources nearest to Proposition U are Bodirsky, Pakusa, Rydval (v1,
  LICS 2020) and Bodirsky and Rydval (v8, J. ACM).

## 6. Questions for an expert, if the owner decides to ask

1. Does Pakusa's thesis, or the LICS 2020 text of Bodirsky, Pakusa, Rydval, state the
   inexpressibility for systems with at most one solution, and with which proof? Does
   the LICS proof use the transposed multipede (as v1 does) or a pinned foot (as v8)?
2. Is the function form (b0') stated anywhere, or regarded as folklore?
3. Is it recorded that the hard systems of Bodirsky and Rydval are the feet-systems of
   standard-form multipedes, i.e. that the unique solution is the orientation?
4. Is the description of CFI isomorphism types as $H^1$ of the cover by gadgets, with
   coefficients in the local automorphism groups (equivalently
   $\operatorname{coker}\partial$), in print, for $\mathbb Z_2$ or other Abelian groups?
5. Is a comparison map known between that class and the Čech obstruction of the
   presheaf of local solutions or local isomorphisms (Abramsky and others; Ó
   Conghaile)?
6. Does CPT decide solvability on unique-solution $\mathbb F_2$-systems without an
   order (Q3)?

## 7. Changes after the first audit

One line per defect of `ledger/2026-12-07-T-05-auditor-1.md`.

1. Missed earlier source: added arXiv 2002.09451v1 (Bodirsky, Pakusa, Rydval; LICS 2020
   title), Proposition 4.10 with its proof (3.2(i), §5 (b0)); added that its proof has
   a gap, with a check script.
2. (b0'): the one-line derivation from (b0) is checked and recorded (3.2(iv)); the false
   reason of run 1 is withdrawn; §5 and §6 rewritten.
3. Feet-system: the audit's reading is checked step by step and recorded (3.2(ii′));
   the remaining differences are stated (presentation, what the source says, proof
   route).
4. Order: stated that the final systems carry no order and that the segment is
   arbitrary in v1 (3.2(ii′) item 6); the order is no longer listed as a difference.
5. Variables per equation: "three" corrected to "at most three" for v8 (Definition
   4.13, p. 29, now read); "exactly three" kept for v1.
6. arXiv 1902.06648: authors corrected to Dawar, Grädel, Pakusa; file renamed; all
   authors of every arXiv source rechecked.
7. (a4): searched under three further names (queries 5–7); nearest source added (Pago
   lecture 3); result restated.
8. Lemma 4.19: restated with $X\subseteq Y$, the domain $Y\cup\mathrm{sg}^{-1}(Y)$ and
   the indicator of $X$ on $Y$; the symbol $H$ for the incidence matrix dropped.
9. "No source found" now appears only with its search list (§5).
10. The p. 4 sentence of v8 naming "systems which have at most one solution" is
    quoted; the claim that the class form was this run's inference is withdrawn.
11. Added Pinsker, Rydval, Schöbi, Spiess, Winkler 2025, Section 4.3 and Lemma 4.10
    (p. 28).
12. Gkantzounis: Lemma 7 (pp. 14–15) read and reported; read range updated.
- Also added in run 2: conference version of Grädel–Pakusa (CSL 2015, same passage,
  p. 391); Neuen 2023 Lemma 3.2 and Roberson 2022 Lemma 3.2 for (a1).

## 8. Changes after the second audit

One line per defect of `ledger/2026-12-07-T-05-auditor-2.md` (run 3).

1. (a4): Itsykson, Riazanov, Smirnov 2022, Lemmas 2.12 and 2.18, read and placed
   against (a4) (Section 3.4); result in Section 5 restated.
2. Neuen, Lemma 3.2: page corrected to p. 4 (definition on p. 3).
3. Gap argument in 3.2(i): Definition 4.3 (p. 29) now cited and read; read range now
   from Definition 4.3; script docstring updated.
4. The cross-reference on Lemma 4.2 of Gurevich and Shelah now points to
   `ledger/2026-12-07-T-01-auditor-1.md`, item 1 of its checks.
5. The run-2 hand-in sentence "(b0) and (b0') are in print in substance" is withdrawn
   in the run-3 hand-in; (b0') is stated in no source found and follows in one line.
6. Places given per query for the (a4) queries 5–7 (Section 2).
- Also (point 3 of the chair's brief): Proposition 4.10(3) of v1 reads $C^{2k}$ on a
  rendering of p. 31; recorded in 3.2(i).
