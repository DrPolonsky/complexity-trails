# M-01. Statement sheet: Allender, Koucký 2010

Scout runs of 8 Dec 2026 (run 1; run 2 after the audit `ledger/2026-12-08-M-01-auditor-1.md`).
Status claimed: sourced, with the read depth given per item in Section 9. Everything
marked "scout's remark" or "scout's reading" is my own reading. It is unaudited. No
proofs are reproduced. Page numbers are those of the copy named "J-a" below.

## 0. Identification and versions

| Tag | Version | Identifier | Date | Opened |
| --- | --- | --- | --- | --- |
| E0 | ECCC report TR08-038, original | eccc.weizmann.ac.il/report/2008/038 | posted 4 Apr 2008; title page "April 4, 2008"; 14 pp. | yes, full text |
| P | Preprint, Institute of Mathematics, AS CR, Prague; file `pre-127.pdf` on math.cas.cz | no DOI; open copy in the Internet Archive, web.archive.org/web/20081015193556/http://www.math.cas.cz/preprint/pre-127.pdf | header "Preprint, Institute of Mathematics, AS CR, Prague. 2008-5-4"; title page "May 5, 2008"; 14 pp.; archived 2, 8 and 15 Oct 2008, one content digest | yes; title page read on an image; body compared with E0 |
| C | Proc. 23rd IEEE Conference on Computational Complexity (CCC 2008), pp. 31 to 40 | doi 10.1109/CCC.2008.11 | June 2008 (conference 23 to 26 June 2008, College Park) | **no** (IEEE Xplore; no open copy found) |
| E1 | ECCC TR08-038, revision 1 | same report page | posted 2 Dec 2008; title page "August 26, 2008"; 18 pp. | yes, statements and Sections 3, 4, 6 |
| E2 | ECCC TR08-038, revision 2 | same report page | posted 26 Oct 2009; title page "October 22, 2009" | yes, statements; whole body compared with J-a |
| J | Journal of the ACM 57(3), pp. 1 to 36 (Crossref) | doi 10.1145/1706591.1706594 | March 2010; online 29 Mar 2010 | **no** (ACM DL returned HTTP 403; Unpaywall: not open access) |
| J-a | Author copy of J on Allender's page at Rutgers, JACM layout, placeholders "Vol. V, No. N, Month 20YY", 35 pp. | people.cs.rutgers.edu/~allender/papers/amplifying.pdf | file dated 2020-06-29 on the server | yes, full text |

Copies in the shared folder `sources/pdf/`:
`Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-original.pdf` (E0),
`Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-IM-ASCR-preprint-127-InternetArchive-20081015.pdf` (P),
`Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev1.pdf` (E1),
`Allender-Koucky-2009-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev2.pdf` (E2),
`Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-authorcopy-Rutgers.pdf` (J-a).

Identifier checks. doi 10.1145/1706591.1706594 resolves (Crossref) to "Amplifying lower
bounds by means of self-reducibility", Allender and Koucký, Journal of the ACM 57(3),
2010. Title, first author and year match the citation in `EXPEDITION-2.md` Appendix D.
doi 10.1109/CCC.2008.11 resolves to the same title and authors, CCC 2008, pp. 31 to 40.
J-a says on p. 1 that a preliminary version appeared at the 23rd IEEE CCC.

Corrections. None found (one web search for erratum, corrigendum, correction). Not
checked on the ACM page, which I could not open.

Other item met, not a version: Koucký 2009, "Circuit complexity of regular languages",
Theory Comput. Syst. 45(4), cited in J-a p. 3 footnote 1 as containing a special case
(regular sets).

**Version read.** Every statement below is read in J-a, the latest open version. The
published J was not opened. J-a's abstract agrees word for word with the abstract that
Crossref holds for J. Whether J-a's body equals J is **unverified**.

**P against E0.** Letters-only comparison of the whole body, from the first words of the
abstract to the acknowledgments (script outside the repository). No difference is longer
than 11 letters. I looked at all of them: sub- and superscript letters that the
extraction places elsewhere, and the ISSN string of the ECCC footer of E0. So P carries the text of
E0, with its numbering, under another header and date (scout's reading of the
comparison). P's abstract has no sentence on natural proofs.

**E2 against J-a.** Letters-only comparison of the whole body, from the start of the
introduction to the acknowledgments. Every difference longer than 25 letters is a running
head, a footnote, a figure caption, a citation (E2 numeric, J-a author and year) or a
reflowed line; I read all 42 of them. Differences of 25 letters or fewer were not
inspected. E2 numbers all items with one counter; J-a numbers by section. Concordance
(P has the numbering of E0):

| J-a | E2 | E1 | E0 |
| --- | --- | --- | --- |
| Def 3.1, Def 3.2 | Def 4, Def 5 | Def 1 (one definition) | unnumbered paragraph, Section 3 |
| Prop 3.3 (AND) | Prop 6 | Prop 2 | Prop 1 |
| Prop 3.4 ($W_M$) | Prop 7 | Prop 3 | Prop 2 |
| Cor 3.5 (MOD-$q$) | Cor 8 | Cor 4 | Cor 3 |
| Prop 3.6 (W5-STCONN) | Prop 9 | Prop 5 | Prop 4 |
| Thm 3.8 (MAJ) | Thm 11 | Prop 7 | Prop 6 |
| Prop 3.9 (BFE) | Prop 12 | Prop 8 | Prop 7 |
| Prop 3.10 (mIMM, BIMM) | Prop 13 | Prop 9 | Prop 8 |
| Lemma 3.11 (IMM) | Lemma 14 | Lemma 10 | Lemma 9 |
| Thm 4.2 (main) | Thm 16 | Thm 12 | Thm 11 |
| Cor 4.3 | Cor 17 | Cor 13 | Cor 12 |
| Cor 4.4 | Cor 18 | Cor 14 | Cor 13 |
| Thm 4.5 (NL) | Thm 19 | Thm 15 | Thm 14 |
| Thm 4.6 (#L) | Thm 20 | Thm 16 | Thm 15 |
| Thm 4.7 ($\mathsf{GapNC}^1$) | Thm 21 | Thm 17 | unnumbered remark after Thm 15 |
| Thm 5.1 | Thm 22 | Thm 18 | Thm 16 |
| Prop 5.3 | Prop 24 | Prop 19 | Prop 17 |
| Thm 6.1 (MAX-CLIQUE) | Thm 25 | Thm 20 | absent (no MAX-CLIQUE section) |
| Thm 7.3 (SAT) | Thm 31 | Thm 26 | Thm 20 |
| Section 8 (natural proofs) | Section 8 | Section 6 | Section 6 |

**How E0 (and so P) and E1 differ from J-a in the statements of this sheet.** Each item
was checked in the files; formulas on page images (E0 pp. 4 to 10, 13; E1 pp. 4 to 6, 8
to 11, 13, 15). The definitions of BFE and W5-STCONN in E0 and E1 were read in the text
layer (E0 and E1 Section 1).

- Size of a reduction. E0 (Section 3) and E1 (Def 1) count the size $s(n)$ of a pure
  reduction in **gates**. J-a counts **wires** (Def 3.1, Def 3.2; size of a circuit =
  number of wires, p. 5).
- BFE. E0 and E1 (Section 1) define BFE as the balanced formulas with constants 0 and 1,
  no variables, connectives $\{\mathrm{AND},\mathrm{OR},\oplus\}$, that evaluate to 1. They
  fix no order of the symbols. J-a fixes a recursive order (pp. 8 to 9).
- W5-STCONN. E0: a decision problem; a layered graph, possibly directed, layers of size at
  most 5, edges inside a layer or between consecutive layers; is the first vertex of the
  first layer connected to the last vertex of the last layer. E1: a decision problem;
  edges go from one layer to the next. J-a: a function, the product of $5\times5$ Boolean
  matrices; edges from one layer to the next (p. 8).
- Sizes of the self-reductions. E0 Props 1, 2, Cor 3, Prop 4 and E1 Props 2, 3, Cor 4,
  Prop 5 (AND, $W_M$, MOD-$q$, W5-STCONN): size $O(n^{1-\varepsilon})$. MAJ, E0 Prop 6 and
  E1 Prop 7: size $O(n\log n)$. BFE, E0 Prop 7 and E1 Prop 8: size $O(n)$, with a
  layering proof of a few lines. mIMM and BIMM, E0 Prop 8 and E1 Prop 9: size
  $O(n^{1-\varepsilon})$. IMM, E0 Lemma 9 and E1 Lemma 10: $O(d^2n^{3+2c_{CRR}})$ wires and
  $O(n^{3-\varepsilon})$ oracle gates. In J-a: AND, $W_M$, MOD-$q$, W5-STCONN, BFE of size
  $O(n)$ wires; MAJ of size $O(n^{1+\varepsilon})$ wires with a linear number of gates;
  mIMM of size $O(nd^2\log q)$ with $O(n)$ oracle gates, BIMM of size $O(nd^2)$ with
  $O(n)$ oracle gates; IMM with $O(n^3)$ oracle gates.
- Main theorem. E0 Thm 11 and E1 Thm 12 assume the self-reduction for **every**
  $\varepsilon>0$ with one size bound $s(n)$, and $f\in\mathcal C$. J-a Thm 4.2 assumes
  it for every $\varepsilon\in(0,\varepsilon_0]$ with size $O(s(n))$. E0 and E1 add:
  "For most of our arguments, $s(n)=O(n\log n)$". J-a: "either $s(n)=n$ or
  $s(n)=n^{1+\varepsilon_0}$".
- Corollary 4.3. E0 Cor 12 and E1 Cor 13, items 2 and 3, say "wires (gates)". J-a says
  wires.
- Thm 4.5. E0 Thm 14 and E1 Thm 15: $\mathsf{NC}^1$ circuits with $o(n^2)$ wires. J-a:
  size $O(n^{1+\varepsilon})$ for every $\varepsilon>0$.
- Thm 4.6. E0 Thm 15 and E1 Thm 16 give for $\mathsf{NC}^1$ size $O(n^{4c_{CRR}+8})$.
  J-a gives the bound $O(n^{2c_{CRR}+4})$ for $\mathsf{NC}^1$ as for $\mathsf{TC}^0$.
- Thm 4.7. The exponent $3+2c_{CRR}$ is the same in E0 (remark), E1 Thm 17 and J-a
  Thm 4.7. E0 and E1 write size $n^{3+2c_{CRR}}$; J-a writes $O(n^{2c_{CRR}+3})$.
- Limits (Thm 5.1). E0 Thm 16 and E1 Thm 18 have two parts: $\mathsf{TC}^0$ reductions to
  $f_{m(n)}$ with $m(n)<n^\varepsilon$ give $f\in\mathsf{NC}$ and $\mathsf{TC}^0$ size
  $2^{n^\delta}$; polynomial-time reductions give $f\in\mathsf P$. J-a adds part (1),
  pure self-reductions give $\mathsf{CC}^0[q]$ size $2^{n^\delta}$, and Cor 5.2.
- Prop 5.3. E0 Prop 17 and E1 Prop 19 concern only sets equivalent to BFE under
  $\le_T^{\mathsf{AC}^0}$, and give an $\mathsf{AC}^0$ self-reduction of depth $O(1)$ and
  size $n^{O(1)}$ with queries of length at most $n^\varepsilon$. J-a Prop 5.3 concerns any
  constant-depth class $\mathcal C$ and any $f\equiv g$ under $\le_T^{\mathcal C}$.
- Thm 6.1. Absent from E0. E1 Thm 20 states it for $\mathsf{ACC}^0$, and similarly for
  $\mathsf{TC}^0$ and $\mathsf{NC}^1$. J-a states it for $\mathsf{AC}^0[q]$, $\mathsf{TC}^0$,
  $\mathsf{NC}^1$.
- SAT bound. E0 Thm 20 and E1 Thm 26: no "Dlogtime-uniform" depth-$d$ $\mathsf{TC}^0$
  circuits "with fewer than $n^{1+\varepsilon}$ wires". J-a Thm 7.3: no
  "strongly-uniform" depth-$d$ $\mathsf{TC}^0$ circuits of size $O(n^{1+\varepsilon_d})$,
  and the same for $\mathsf{AC}^0[q]$, $\mathsf{CC}^0[q]$.
- Natural proofs. The sentence on natural proofs is absent from the abstracts of E0 and
  P. It is in the abstracts of E1, E2 (PDF) and J-a. The ECCC report page shows the
  abstract of E2 without that sentence (checked in the raw HTML; the only occurrence of
  "Natural Proof" there is in the abstract of revision 1). E0 Section 6 has the argument
  of J-a Section 8 without the numbered two-part outline and without the sentence that
  the Razborov, Rudich argument needs a single natural property useful against size $n^k$
  for every $k$.

## 1. The self-reducibility property

Notation of the paper. $f:\{0,1\}^*\to\{0,1\}^*$; $f_n$ is $f$ on inputs of length $n$.
Over an alphabet $\Sigma$, symbols are coded by a fixed-length map
$\mathrm{Bin}:\Sigma\to\{0,1\}^k$, and the input size is the number $n$ of symbols, not
$kn$ (pp. 5 to 6). Size of a circuit = number of wires, that is of edges of the
multigraph (p. 5). Depth = length of the longest path from an input node to an output
node (p. 5). Wires into oracle gates are counted: the proof of Prop 3.9 counts $O(m)$
wires for each oracle gate for $\mathrm{BFE}_m$ (p. 17). An oracle gate counts depth 1
(footnote 3, p. 10). $\le_T^{\mathcal C}$: a **polynomial-size** circuit family of class
$\mathcal C$ with oracle gates (p. 10).

- **$\mathcal C$ self-reduction** (unnumbered, p. 11). A family of oracle circuits
  witnessing $f\le_T^{\mathcal C}f$, where on input $x$ no oracle gate receives $x$.
- **Definition 3.1** (p. 11). Let $\mathcal C$ be a class of circuits and
  $s,m:\mathbb N\to\mathbb N$ with $m(n)<n$ for all $n$. $f_n$ is *downward
  self-reducible to $f_{m(n)}$ by a $\mathcal C$ reduction of size $s(n)$* if there is
  a family $\{C_n\}_{n\ge1}$ of $\mathcal C$ oracle circuits computing $f$ such that for
  each $n$, $C_n$ queries $f$ only on inputs of size at most $m(n)$ and has at most
  $s(n)$ wires.
- **Pure self-reduction** (unnumbered, p. 11). An $\mathsf{NC}^0$ self-reduction: its
  only gates are oracle gates, bounded fan-in AND and OR gates, and unary NOT gates.
- **Definition 3.2** (p. 12). Let $s,m$ be as above and $d\ge1$ an integer. $f_n$ is
  *downward self-reducible to $f_{m(n)}$ by a pure reduction of depth $d$ and size
  $s(n)$* if there is $\{C_n\}_{n\ge1}$ such that for each $n$: $C_n$ computes $f_n$, has
  depth at most $d$, size at most $s(n)$, and consists of fan-in-2 AND and OR gates,
  unary NOT gates, and oracle gates computing $f$ on inputs of size at most $m(n)$.
- **Strongly downward self-reducible** (unnumbered, p. 12). $f$ is downward
  self-reducible to $f_{n^\varepsilon}$ by a pure reduction, for some $\varepsilon>0$.
  "$\mathcal C$ strongly downward self-reducible": the same with a $\mathcal C$
  reduction. The paper calls this essentially the notion of "strong downward
  self-reducibility" of Goldwasser, Gutfreund, Healy, Kaufman, Rothblum (STOC 2007).

Scout's remark. The strong notion fixes no size and no depth in Def 3.2 itself.
Polynomial size and constant depth come in through the definition of a pure
self-reduction as an $\mathsf{NC}^0$ self-reduction (p. 11), that is a
$\le_T^{\mathsf{NC}^0}$ reduction, which has polynomial size (p. 10) and constant depth
(definition of $\mathsf{NC}^0$, p. 6). The proof of Thm 5.1 (p. 24) indeed starts from a
self-reduction "of depth $d$ and size $n^k$". The hypothesis of Thm 4.2 (this sheet's
Section 2; the paper's Section 4) is stated separately: a self-reduction for every
$\varepsilon\in(0,\varepsilon_0]$, of depth $O(1/\varepsilon)$ and size $O(s(n))$.

## 2. The main theorem

Conventions of the paper used below: size means wires (p. 5); the classes are
non-uniform as defined (p. 6: "As presented, these classes are nonuniform").

**Theorem 4.2** (p. 21). Let $\mathcal C$ be one of $\mathsf{AC}^0$, $\mathsf{ACC}^0$,
$\mathsf{CC}^0$, $\mathsf{TC}^0$, $\mathsf{NC}^1$ (the classes "considered above", p. 20),
and $f$ a function. Suppose

1. there are $\varepsilon_0$ and $s:\mathbb N\to\mathbb N$ such that for every
   $\varepsilon$ with $0<\varepsilon\le\varepsilon_0$, $f_n$ is downward self-reducible
   to $f_{n^\varepsilon}$ by a pure reduction of depth $O(1/\varepsilon)$ and size
   $O(s(n))$; and
2. $f$ has polynomial-size circuits of type $\mathcal C$.

Then for every $\varepsilon'>0$, $f$ has circuits of type $\mathcal C$ of size
$O(s(n)\,n^{\varepsilon'})$.

The source writes "for some $\epsilon_0$" with no sign condition. Scout's reading:
$\varepsilon_0>0$, since for $\varepsilon_0\le0$ the hypothesis is empty.

In order: $\exists\varepsilon_0\,\exists s\,\forall\varepsilon\in(0,\varepsilon_0]$
[self-reduction], and [$f\in\mathcal C$], imply $\forall\varepsilon'>0$ [circuits of
size $O(s(n)n^{\varepsilon'})$]. The paper does not say whether the constants in
$O(1/\varepsilon)$ and $O(s(n))$ may depend on $\varepsilon$.

- **Model.** Classes as defined on p. 6. $\mathsf{TC}^0$: polynomial size, constant
  depth, unbounded fan-in MAJ gates and unary NOT gates. $\mathsf{AC}^0$: unbounded
  fan-in AND, OR, unary NOT. $\mathsf{CC}^0[q]$: unbounded fan-in MOD-$q$ gates only.
  $\mathsf{AC}^0[q]$: AND, OR, NOT and MOD-$q$. $\mathsf{NC}^1$: fan-in-2 AND, OR, unary
  NOT, depth $O(\log n)$. Bounded fan-in gates of the pure reduction are simulated by
  constant-size $\mathcal C$ circuits (proof, p. 21).
- **Size measure.** Wires (p. 5; the proof counts wires).
- **Depth.** Remark after the proof (p. 21): if $\mathcal C$ is a class of bounded depth,
  the circuits obtained have depth $O(1/\varepsilon')$ and $O(s(n)n^{\varepsilon'})$
  wires. The proof (p. 21) sets $\varepsilon=\min(\varepsilon'/k,\varepsilon_0)$, where
  $n^k+k$ bounds the wires of the given circuits. For $\mathsf{NC}^1$ the paper states no
  depth.
- **Exponents.** In the applications $s(n)=n$, or $s(n)=n^{1+\varepsilon_0}$ for any
  $\varepsilon_0<1$ (p. 21). With $s(n)=n$ the conclusion is $O(n^{1+\varepsilon'})$
  wires for every $\varepsilon'>0$.
- **Uniformity.** The theorem is stated for the non-uniform classes (p. 6). All
  self-reductions of Section 3 are Dlogtime-uniform. Remark (p. 21): if BFE is in
  Dlogtime-uniform $\mathsf{TC}^0$, then it has $\mathsf{TC}^0$ circuits with
  $O(n^{1+\varepsilon})$ wires whose uniformity machine runs in time $K\log n$, for a
  constant $K$ the authors did not compute (they expect $K=4$). This uniform variant is a
  remark, not a numbered result.
- **Converse.** Scout's remark: size $O(n^{1+\varepsilon'})$ is polynomial, so the
  converse direction of the "if and only if" of the abstract is immediate.

**Corollary 4.3** (p. 21). Size in wires (p. 5). Classes non-uniform (p. 6). Scout's
reading of the word *requires*: every circuit family of the class, of any constant depth,
with one $\varepsilon$. This reading is supported by p. 3 ("$\varepsilon$ does not depend
on $d$") and by the abstract ("independent of the depth $d$").

1. If for some $\varepsilon>0$, W5-STCONN requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{NC}^1$. The same with
   $\mathsf{ACC}^0$ or $\mathsf{TC}^0$ in place of $\mathsf{CC}^0$, and with BFE or
   $W_{S_5}$ in place of W5-STCONN.
2. If for some $\varepsilon>0$, MAJ requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{TC}^0$. The same with
   $\mathsf{ACC}^0$.
3. If for some $\varepsilon>0$, AND requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{ACC}^0$.

The paper adds (p. 21) that these are equivalences, by completeness: W5-STCONN for
$\mathsf{NC}^1$ under $\le_m^{\mathsf{AC}^0}$, MAJ for $\mathsf{TC}^0$ under
$\le_T^{\mathsf{NC}^0}$, AND for $\mathsf{ACC}^0$ under $\le_T^{\mathsf{CC}^0}$. The intro
(p. 3) states the BFE case with $\mathsf{TC}^0$ and says $\varepsilon$ must not depend on
the depth $d$.

**Corollary 4.4** (p. 22). Let $f$ be computable by $\mathsf{NC}^1$ circuits of depth
$d(n)$. If $f$ has no $\mathsf{TC}^0$ circuits of size $O(3^{d(n)})$, then
$\mathsf{TC}^0\ne\mathsf{NC}^1$. The same with $\mathsf{ACC}^0$ or $\mathsf{CC}^0$ in place
of $\mathsf{TC}^0$. Size in wires (p. 5). Classes non-uniform (p. 6). $\mathsf{NC}^1$
circuits: fan-in-2 AND and OR gates and unary NOT gates (p. 6). Depth: the length of the
longest path from an input node to an output node (p. 5); NOT gates are gates of the
circuit, so a NOT gate on a path is counted (scout's reading of p. 5). The proof goes
through a balanced formula of size $2^{d(n)}$ and an instance of BFE (p. 22).

## 3. Formula evaluation, and the other problems

Conventions for every bound in this section: size means wires (p. 5); a class is
non-uniform unless a uniformity is named (p. 6).

**The problem BFE** (pp. 8 to 9). Balanced formulas only: the formula is a complete
binary tree of depth $d$. Alphabet $\Sigma=\{0,1,\wedge,\vee,\oplus\}$. A well-formed
instance is a string $vx$ with $x\in\{0,1\}^{2^d}$ (the values at the leaves) and
$v\in\{\wedge,\vee,\oplus\}^{2^d-1}$ (the labels of the internal nodes). The labels are
listed in a fixed recursive order: for $d=2c-1$ or $d=2c$, first the top subtree of depth
$c$, then the $2^c$ subtrees below it, each in the order for its own depth. BFE is the set
of well-formed instances that evaluate to 1. Instances have length $n=2^{d+1}-1$ symbols.
$\oplus$ is included so that PARITY reduces to BFE in linear size.

- **Proposition 2.1** (p. 9; Barrington 1989, Buss 1987): $W_{S_5}$, BFE and W5-STCONN
  are complete for $\mathsf{NC}^1$ under $\le_m^{\mathsf{NC}^0}$ reductions. For BFE in
  this restricted form the paper points to the proof of Lemma 7.2 of Barrington,
  Immerman, Straubing 1990.
- **Proposition 3.9** (p. 17). For every $0<\varepsilon<1$, $\mathrm{BFE}_n$ is downward
  self-reducible to $\mathrm{BFE}_{n^\varepsilon}$ by a Dlogtime-uniform pure reduction
  of depth $O(1/\varepsilon)$ and size $O(n)$ (wires). Attributed to a remark of
  M. Szegedy.
- **What the encoding costs** (p. 9). The authors say the choice of encoding is crucial
  to some extent. Formulas given as an unsorted list of gates and edges make evaluation
  complete for $\mathsf L$. General (unbalanced) formula evaluation is in $\mathsf{NC}^1$
  (Buss 1987) and reduces to their BFE by $\le_m^{\mathsf{AC}^0}$ reductions, but the
  known reductions do not appear to be computable by linear-size $\mathsf{AC}^0$ circuits.
  They say this is one reason they do not know linear-size strong downward
  self-reductions for general formula evaluation.

**Other problems with a self-reduction** (Section 3). Depth $O(1/\varepsilon)$;
reduction to inputs of size $n^\varepsilon$; $0<\varepsilon<1$. Pure and
Dlogtime-uniform unless the row says otherwise.

| Problem | Item, page | Size (wires) |
| --- | --- | --- |
| $\mathrm{AND}_n$, $\mathrm{OR}_n$ | Prop 3.3, p. 12 | $O(n)$ |
| word problem $W_M$, any finite monoid $M$ | Prop 3.4, p. 13 | $O(n)$ |
| MOD-$q$ | Cor 3.5, p. 13 | $O(n)$ |
| W5-STCONN (width-5 $s$-$t$ connectivity, as a product of $5\times5$ Boolean matrices) | Prop 3.6, p. 14 | $O(n)$ |
| $\mathrm{MAJ}_n$ | Thm 3.8, p. 15 | $O(n^{1+\varepsilon})$, with a linear number of gates |
| BFE | Prop 3.9, p. 17 | $O(n)$ |
| $\mathrm{mIMM}_{n,d,q}$ (iterated $d\times d$ matrix product mod $q$) | Prop 3.10, p. 19 | $O(nd^2\log q)$, $O(n)$ oracle gates for $\mathrm{mIMM}_{\ell,d,q}$, $n^\varepsilon/2\le\ell\le n^\varepsilon$ |
| $\mathrm{BIMM}_{n,d}$ (Boolean) | Prop 3.10, p. 19 | $O(nd^2)$, $O(n)$ oracle gates. The clause says "Similarly ... reducible ... by a reduction", without "pure" and without "Dlogtime-uniform" |
| $\mathrm{IMM}_{n,d(n),n}$, $d(n)\le n$ | Lemma 3.11, p. 19 | a Dlogtime-uniform $\mathsf{TC}^0$ reduction (not pure) to $\mathrm{IMM}_{n^\varepsilon,d(n),n^\varepsilon}$, size $O(d(n)^2n^{3+2c_{CRR}})$, $O(n^3)$ oracle gates; $c_{CRR}$ a constant from Hesse, Allender, Barrington 2002, estimated $<10$ |

**Applications of Theorem 4.2 beyond Cor 4.3.**

- Cor 4.4 (p. 22), above.
- Remark (p. 22): if $f\in\mathsf{TC}^0$ with size $O(n^k)$ and
  $\mathsf{TC}^0=\mathsf{ACC}^0$, then for every $\varepsilon>0$, $f$ has $\mathsf{ACC}^0$
  circuits with $O(n^{k(1+\varepsilon)})$ wires.
- **Theorem 4.5** (p. 22). If $\mathsf{NL}\subseteq\mathsf{NC}^1$ then for every
  $\varepsilon>0$, $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ has $\mathsf{NC}^1$ circuits of
  size $O(n^{1+\varepsilon})$. The same with $\mathsf{CC}^0$, $\mathsf{ACC}^0$,
  $\mathsf{TC}^0$. Only an implication; the paper notes it concerns circuit size, not
  formula size.
- **Theorem 4.6** (p. 23). If $\#\mathsf L\subseteq\mathsf{TC}^0$ then
  $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$ has $\mathsf{TC}^0$ circuits of size
  $O(n^{2c_{CRR}+4})$. The same with $\mathsf{NC}^1$.
- **Theorem 4.7** (p. 23). $\mathsf{GapNC}^1\subseteq\mathsf{TC}^0$ if and only if
  $\mathrm{IMM}_{n,3,n}$ has $\mathsf{TC}^0$ circuits of size $O(n^{2c_{CRR}+3})$. The same
  with $\mathsf{NC}^1$.
- **Proposition 5.3** (p. 25). For a constant-depth class $\mathcal C$: if $f\equiv g$
  under $\le_T^{\mathcal C}$ and $f$ is $\mathcal C$ strongly downward self-reducible, so
  is $g$; the size is determined by the sizes of the reductions.

**Limits** (Section 5). **Theorem 5.1** (p. 24). Let $\delta>0$. (1) If $f$ is strongly
downward self-reducible, then $f\in\mathsf{NC}$ and $f$ has $\mathsf{CC}^0[q]$ circuits of
size $2^{n^\delta}$ for every $q\ge2$ with at least two distinct prime factors. (2) If $f$
is $\mathsf{TC}^0$ strongly downward self-reducible, then $f\in\mathsf{NC}$ and $f$ has
$\mathsf{TC}^0$ circuits of size $2^{n^\delta}$. (3) If $f$ is strongly downward
self-reducible via polynomial-time Turing reductions, then $f\in\mathsf P$. **Corollary
5.2** (p. 25): every problem in $\mathsf{NC}^1$ has $\mathsf{CC}^0[q]$ circuits of size
$2^{n^\delta}$, for every $\delta>0$ and every such $q$. The paper reads Thm 5.1 as: to
show that a problem is strongly downward self-reducible, one must already have an
efficient algorithm for it (p. 24). For SAT one would first have to prove
$\mathsf P=\mathsf{NP}$ (p. 4).

**Lower bounds proved in the paper** (Section 7). **Theorem 7.3** (p. 29). For every
$d\ge1$ there is $\varepsilon_d>0$ such that SAT has no strongly-uniform depth-$d$
$\mathsf{TC}^0$ circuits of size $O(n^{1+\varepsilon_d})$. The same with
$\mathsf{AC}^0[q]$ or $\mathsf{CC}^0[q]$. Size: the proof speaks of $O(n^{1+\varepsilon})$
wires (p. 29). "Strongly uniform" (p. 28): Dlogtime-uniform, and the name of the $i$-th
input of a gate is computable in time $\log^{O(1)}n$. The proof uses a time-space
simulation (Thm 7.1, p. 29) and van Melkebeek's time-space lower bound for SAT (Thm 7.2,
p. 29).

Section 6 adapts the technique of Srinivasan to constant-depth circuit classes (p. 25).
I read only the statement of Thm 6.1 (p. 26): let $k>1$ and $\varepsilon=\varepsilon(n)<1$
with $\varepsilon(n)=\omega(\log\log n/\log n)$; if MAX-CLIQUE has $\mathsf{AC}^0[q]$
circuits of size $O(n^k)$, then an $n^{1-\varepsilon(n)}$-approximation to MAX-CLIQUE has
$\mathsf{AC}^0[q]$ circuits of size $O(n^{1+(k-1)\varepsilon(n)})$; the same with
$\mathsf{TC}^0$, $\mathsf{NC}^1$. The paper says (p. 26) that, as stated, it holds only
for non-uniform circuits.

## 4. Natural proofs

Section 8, pp. 30 to 32. Also intro p. 3, and abstract.

- The paper takes the Razborov, Rudich barrier as serious for $\mathsf{TC}^0$, because of
  the Naor, Reingold generator, and as less clear for $\mathsf{ACC}^0$ (p. 30).
- It calls it premature to argue very strongly that it has found a path around the
  obstacle. The only lower bound the paper offers as its own (Section 7) rests on
  time-space tradeoffs that use diagonalization, and is for uniform circuits (p. 30).
- The argument offered is one of plausibility (p. 30). A proof of
  $\mathsf{NC}^1\ne\mathsf{TC}^0$ could have two parts: (1) a proof that BFE requires
  $\mathsf{TC}^0$ circuits of size $n^{1.5}$; (2) Corollary 4.3. If part (1) were natural,
  the whole would still not be a natural proof. Strong downward self-reducibility holds
  for a vanishingly small fraction of functions; strictly it is not a combinatorial
  property, but such functions have truth tables of small Kolmogorov complexity (pp. 30
  to 31).
- Natural proofs of bounds $n^k$ for fixed $k$ exist already: Impagliazzo, Paturi, Saks
  for BFE in depth-$d$ $\mathsf{TC}^0$; Håstad's nearly cubic formula bound (p. 31).
- The Razborov, Rudich argument needs a single natural property useful against
  $\mathsf{TC}^0$ circuits of size $n^k$ for **every** $k$. Fixed-polynomial lower bounds
  give bounds against pseudo-random function generators that are uninformative (p. 31).
- An example property (p. 31): $T_n$ is the set of $f_n$ with no circuit of depth
  $\log^*n$ and size $n^2$ made of MAJ and NOT gates. The paper introduces $T$ as
  QuasiP-natural and useful against $\mathsf{TC}^0$ circuits of size $O(n^{1.5})$, and
  calls it "a trivial exercise" to verify that $T$ is natural and useful. No proof is
  given. The authors say they cannot establish that BFE has property $T$.
- Their conclusion, in one quotation (Allender, Koucký, J-a p. 30): "it is at least
  plausible that a natural proof could form the basis for a proof that
  $\mathsf{NC}^1\ne\mathsf{TC}^0$".
- Section 9 (p. 32). The paper cites Razborov 1995b (Izvestiya Math. 59): under
  cryptographic assumptions, the bounded arithmetic system $S^2_2$ cannot prove that SAT
  requires circuits of superpolynomial size. It suggests that similar techniques, with
  the paper's observations, might show that $S^2_2$ (or a similar system) cannot prove
  that BFE requires $\mathsf{TC}^0$ circuits of size $n^{1+\varepsilon}$. Read on a page
  image at 200 dpi.

## 5. Bounds the paper reports as known

"Not stated in the source" means: the passage cited gives no value for that field.

| Problem | Model | Basis | Size measure | Depth | Uniformity | Bound | Citation in the paper | Page |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PARITY; hence BFE, by a linear-size reduction (pp. 3, 9) | $\mathsf{TC}^0$ circuits | not stated at p. 3; the paper's $\mathsf{TC}^0$ has MAJ and NOT gates (p. 6) | wires | $d$ | not stated in the source | $n^{1+\varepsilon_d}$, $\varepsilon_d=\Omega(1/(2.5)^d)$ | Impagliazzo, Paturi, Saks, SIAM J. Comput. 26 (1997) 693 to 707 | 3; again 28, 31 |
| PARITY | $\mathsf{AC}^0$ circuits | not stated at p. 3; the paper's $\mathsf{AC}^0$ has unbounded fan-in AND, OR and NOT gates (p. 6) | "size", not specified further | $d$ | not stated in the source | $2^{\omega(n^{1/(d-1)})}$, "nearly optimal" | Håstad 1988 (MIT Press) | 3 |
| $k$-clique, $k$ constant | $\mathsf{AC}^0$ circuits | as in the previous row | gates | independent of the depth | not stated in the source | $\omega(n^{k/4})$ | Rossman, STOC 2008 | 3 |
| "a certain function" | formulas | not stated in the source | formula size, not specified further | not stated in the source | not stated in the source | nearly cubic | Håstad, SIAM J. Comput. 27 (1998) | 3, 31 |
| SAT | $\mathsf{NC}^1$ circuits | not stated at p. 4; the paper's $\mathsf{NC}^1$ has fan-in-2 AND, OR and NOT gates (p. 6) | "size", not specified at p. 4 | $O(\log n)$ (definition of $\mathsf{NC}^1$, p. 6) | logspace-uniform | no circuits of size $n^{1+o(1)}$ | Fortnow, JCSS 60 (2000); improvements in van Melkebeek 2004, Thm 1.5 | 4 |
| BFE | $\mathsf{CC}^0[q]$ circuits, $q$ with at least two distinct prime factors | not stated at p. 4; the paper's $\mathsf{CC}^0[q]$ has MOD-$q$ gates only (p. 6) | not stated in the source ("superlinear") | $d$ | not stated in the source | the authors say there seem to be no known superlinear lower bounds | none (statement of the authors) | 4 |
| an explicit function, meaning any problem in $\mathsf{NP}$ | width-5 branching programs | not stated in the source | length | not stated in the source | not stated in the source | it appears that nothing better than $\Omega(n^2/\log n)$ is known | Nečiporuk 1966; Razborov 1991 | 32 |

Open problem stated (p. 32): prove $\Omega(n^{1+1/\sqrt d})$ lower bounds on the size of
depth-$d$ $\mathsf{CC}^0[6]$ or $\mathsf{TC}^0$ circuits computing an explicit function.
Size measure: "size", not specified further. Uniformity: not stated in the source.

The gap in the paper's own terms (p. 3): to separate $\mathsf{TC}^0$ from $\mathsf{NC}^1$
"it would suffice to improve this to a lower bound of size $n^{1+\epsilon}$ where
$\epsilon$ does not depend on $d$". Not checked here: the model of the Impagliazzo,
Paturi, Saks bound (MAJ gates or general threshold gates) and its exact exponent; the
paper writes $(2.5)^d$. That belongs to M-02.

## 6. Seed check

`e2/STATE.md` N10, sentence by sentence. One verdict per item; notes after a verdict
add detail and do not change it.

1a. "For a problem with a certain self-reducibility property, polynomial-size
   $\mathsf{TC}^0$ circuits exist iff $\mathsf{TC}^0$ circuits of size
   $n^{1+\varepsilon}$ exist for every $\varepsilon>0$" **Confirmed.** Abstract; Thm 4.2
   with $s(n)=n$ (p. 21); Prop 3.9 (p. 17). Notes. (a) The property used by Thm 4.2 is:
   for every $\varepsilon\in(0,\varepsilon_0]$, a pure self-reduction to size
   $n^\varepsilon$ of depth $O(1/\varepsilon)$ and size $O(s(n))$; for BFE, AND, $W_M$,
   MOD-$q$, W5-STCONN the size is $O(n)$ wires; for MAJ it is $O(n^{1+\varepsilon})$, and
   Cor 4.3(2) applies Thm 4.2 to MAJ (p. 21). (b) The circuits constructed have depth
   $O(1/\varepsilon)$ (remark, p. 21); the paper gives no depth bound independent of
   $\varepsilon$. (c) Thm 4.2 also covers $\mathsf{AC}^0$, $\mathsf{ACC}^0$,
   $\mathsf{CC}^0$, $\mathsf{NC}^1$. (d) Non-uniform (p. 6). (e) The direction from size
   $n^{1+\varepsilon}$ to polynomial size is not a numbered result; scout's remark: it is
   immediate.
1b. "size counted in wires." **Confirmed.** Abstract; p. 5.
2. "Formula evaluation has the property." **Corrected.** The problem is BFE: balanced
   formulas over $\{\wedge,\vee,\oplus\}$, leaf values given as constants, labels in a
   fixed recursive order (pp. 8 to 9; Prop 3.9, p. 17). The paper says it does not know
   linear-size strong downward self-reductions for the general Boolean formula
   evaluation problem (p. 9).
3. "The proved bound for it at depth $d$ is $n^{1+\varepsilon_d}$." **Confirmed.** Note:
   the paper cites it (p. 3): the Impagliazzo, Paturi, Saks bound for PARITY in depth-$d$
   $\mathsf{TC}^0$, in wires, with $\varepsilon_d=\Omega(1/(2.5)^d)$, carried to BFE by a
   trivial reduction. It is not proved in this paper.
4. "A bound $n^{1+\varepsilon}$ with one $\varepsilon$ for all depths would give
   $\mathsf{TC}^0\ne\mathsf{NC}^1$." **Confirmed.** Cor 4.3(1) with BFE, p. 21; intro
   corollary, p. 3. Note: the paper says the corollary is an equivalence (p. 21).
5. "The abstract says that bounds of this form are not ruled out by the natural-proofs
   framework." **Confirmed** for the abstracts of J-a, J (Crossref), E1 and E2 (PDF).
   Notes: absent from the abstracts of E0 and P. The full text gives a plausibility
   argument (Section 7 below).

`e2/STATE.md` N14, last paragraph, split in two.

- (a) "the self-reduction to instances of size $n^{\varepsilon}$ is itself a nearly
  linear circuit with oracle gates of fan-in $n^{\varepsilon}$" **Confirmed** for BFE and
  MAJ. Prop 3.9 (p. 17): a pure circuit of $O(n)$ wires whose oracle gates compute BFE on
  inputs of at most $n^\varepsilon$ symbols. Thm 3.8 (p. 15): $O(n^{1+\varepsilon})$
  wires for MAJ. Def 3.2 (p. 12): the other gates have fan-in at most 2.
- (b) "For the self-reducible problems of N10 the reason is visible" (the reason of N14,
  locality). **Not found.** The paper says nothing on locality, nor on lower-bound
  methods that survive oracle gates. This part stays derived.

## 7. Abstract against full text

- Abstract: "A has polynomial-size $\mathsf{TC}^0$ circuits if and only if it has
  $\mathsf{TC}^0$ circuits of size $n^{1+\epsilon}$ for every $\epsilon>0$". Full text:
  the circuits constructed have depth $O(1/\varepsilon)$ (p. 21); no depth bound
  independent of $\varepsilon$ is given.
- Abstract: "(BFE), which is complete for $\mathsf{NC}^1$ and has the self-reducibility
  property". Full text: a balanced, specially encoded version with $\oplus$ gates (pp. 8
  to 9).
- Abstract: "not ruled out by the Natural Proof framework". Full text: it is premature to
  argue very strongly that a path around the obstacle was found; a plausibility argument
  follows; the usefulness of the example property is left as "a trivial exercise"
  (pp. 30 to 31).
- Abstract: "SAT requires uniform depth $d$ $\mathsf{TC}^0$ and $\mathsf{AC}^0[6]$ circuits
  of size $n^{1+c}$". Full text: the theorem is for strongly-uniform circuits (p. 28;
  Thm 7.3, p. 29).

## 8. Not verified

- That J-a equals the published J. J was not opened. J-a's abstract matches the abstract
  that Crossref holds for J.
- The conference version C. Not opened. Its relation to E0 and P is not known.
- Differences between E2 and J-a of 25 letters or fewer. Any difference between P and E0
  in non-letters (digits, symbols), which the comparison ignores.
- Proofs. None was checked. In particular the "trivial exercise" on the property $T$
  (p. 31) and the Dlogtime-uniformity claims, which the paper calls routine.
- The Impagliazzo, Paturi, Saks bound as stated by the paper (model, exponent). M-02.
- Page images. Every formula and symbol of this sheet taken from J-a was read on a page
  image of J-a: pp. 3 to 6, 8 to 15, 17 to 26, 28 to 32 (run 1: pp. 3, 9, 11, 12, 15, 17,
  19, 21 to 24, 29; run 2: pp. 4 to 6, 8, 10, 13, 14, 18, 20, 25, 26, 28, 30 to 32). The
  references (pp. 33 to 35) were read in the text layer only; the sheet takes no formula
  from them. Formulas from E0 and E1 were read on page images (pages listed in Section 0).

## 9. Read depth

| Item | Version | Depth |
| --- | --- | --- |
| Definitions 3.1, 3.2, strong notion | J-a pp. 10 to 12 | full text, page images |
| Thm 4.2, its remark, Cor 4.3, Cor 4.4 | J-a pp. 20 to 22 | full text, page images |
| BFE definition, Prop 2.1, Prop 3.9 | J-a pp. 8 to 9, 17 to 18 | full text, page images |
| Other self-reductions (Section 3) | J-a pp. 12 to 20 | statements in full, page images; proofs skimmed |
| Thms 4.5 to 4.7, Section 5 | J-a pp. 22 to 25 | statements in full, page images; proofs skimmed |
| Section 6 | J-a pp. 25 to 28 | statement of Thm 6.1 and Lemma 6.2 only |
| Section 7 | J-a pp. 28 to 30 | full text |
| Section 8, Section 9 | J-a pp. 30 to 33 | full text, page images for pp. 30 to 32 |
| Sections 1, 2 | J-a pp. 1 to 11 | full text |
| References | J-a pp. 33 to 35 | entries cited above only, text layer |
| E0 | Sections 2 to 6 and Thm 20; in Section 1 the definitions of BFE and W5-STCONN | full text of those parts; formulas on page images |
| P | title page; whole body | title page on an image; body by mechanical comparison with E0 |
| E1 | statements, abstract, Section 1 definitions | statements only; formulas on page images |
| E2 | statements, abstract; whole body | statements; mechanical comparison with J-a |
