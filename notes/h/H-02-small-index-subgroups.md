# H-02. Subgroups of small index in $\mathrm{Sym}_n$ and in $\mathrm{Aut}(Q_n)$

Scout runs 1 and 2 of 7 Dec 2026. Status claimed: **sourced** for Parts 1, 2.1 and 2.3
(read depth per item), **derived** for Parts 2.2 and 3 and for every item marked "scout's
remark". Run 1 was audited (`ledger/2026-12-07-H-02-auditor-1.md`, fail); run 2 is not yet
audited. Section 5 lists the changes made after the audit. Section 6 lists the changes made
in run H-08 (Dixon and Mortimer read in the owner's scan; `ledger/2026-12-07-H-08-auditor-1.md`, pass).

Notation. $[n]=\{1,\dots,n\}$. For $T\subseteq[n]$, $\mathrm{Sym}_{(T)}$ and
$\mathrm{Alt}_{(T)}$ are the pointwise stabilisers of $T$ in $\mathrm{Sym}_n$ and
$\mathrm{Alt}_n$; so $\mathrm{Alt}_{(T)}=\mathrm{Alt}([n]\setminus T)$. A **support** of
$G\le\mathrm{Sym}_n$ is a set $S$ with $\mathrm{Sym}_{(S)}\le G$. $\mathrm{SP}(G)$ is the
coarsest supporting partition (Anderson and Dawar); $\mathrm{SP}_A(G)$ the coarsest
alternating supporting partition (Pago 2023, Def 70). $N=2^n(n+2^{n-1})$ is the size of
the hypercube CFI structure; $2^{2n-1}\le N\le 2^{2n}$, so $N^c\le 2^{2cn}$.

Scale of indices used below (standard estimate
$\binom{n}{\alpha n}=2^{H(\alpha)n+O(\log n)}$, $H$ the binary entropy):

| Index | Order of magnitude | As a power of $N$ |
| --- | --- | --- |
| $\binom nr$, $r$ fixed | $n^r$ | $N^{o(1)}$ |
| $2^{n^{1-\varepsilon}}$ | subexponential | $N^{o(1)}$ |
| $\binom n{\lfloor n/4\rfloor}$ | $2^{0.811n}$ | $N^{0.41}$ |
| $\binom n{\lfloor n/2\rfloor}$ | $2^n/\Theta(\sqrt n)$ | $N^{1/2-o(1)}$ |
| $2^{kn}$, $k$ fixed | $2^{O(n)}$ | $N^{k/2}$ |

The range that matters (STATE.md E3): a gate orbit of size $N^c$ gives index up to
$2^{2cn}$, with $c$ arbitrary but fixed.

## 0. Sources

All files are in the shared folder `sources/pdf/`. Every arXiv identifier was resolved on
arxiv.org/abs (title, first author, date checked). DOIs were resolved by doi.org metadata.

| Key | Identifier | Resolved to | File | Read depth |
| --- | --- | --- | --- | --- |
| Pago23 | arXiv 2302.05426 v1 | "Lower bounds for Choiceless Polynomial Time via Symmetric XOR-circuits", Pago, 2023 | `Pago2023-arXiv2302.05426v1-source.tar.gz` (TeX), `Pago2023-arXiv2302.05426v1.pdf` | Def 70, Lemmas 71 to 74, Thm 75, appendix 10.4 (Thm 85, Lemmas 86 to 89, Cor 90, proofs of Lemma 74 and Thm 75): statements and proofs read in the TeX source. Proofs read, not checked line by line |
| AD14 | arXiv 1401.1125 v1 (journal: doi 10.1007/s00224-016-9692-2, TOCS 60, 2017) | "On Symmetric Circuits and Fixed-Point Logics", Anderson, 2014 (arXiv) / 2016 online (journal) | `Anderson-Dawar-2014-symmetric-circuits-fixed-point-logics-arXiv1401.1125v1.pdf` | Section 3 (Defs 12, 13, Prop 14, Lemmas 15 to 20, Thm 21) read in full; pp. 7 to 11. Journal version not opened |
| DW18 | arXiv 1804.02939 v2 (journal: doi 10.1145/3476227, TOCL 2021/22) | "Symmetric Circuits for Rank Logic", Dawar, 2018 | `Dawar-Wilsenach-2018-symmetric-circuits-rank-logic-arXiv1804.02939v2.pdf` | Section 4: Lemma 4.2, 4.3, Thm 4.4, Thm 4.8, Cor 4.10, Thm 4.12 statements read; proofs not read |
| DW20 | arXiv 2002.06451 v3 | "Symmetric Arithmetic Circuits", Dawar, 2020 | `Dawar-Wilsenach-2020-symmetric-arithmetic-circuits-arXiv2002.06451v3.pdf` | Thm 14, Thm 15 and the paragraph before them read |
| DW21 | arXiv 2107.10986 v3 | "Lower Bounds for Symmetric Circuits for the Determinant", Dawar, 2021 | `Dawar-Wilsenach-2021-symmetric-circuits-determinant-arXiv2107.10986v3.pdf` | Section 4.4 (Thm 4.10, Thm 4.11 with proof, Cor 4.12, Thm 4.13) read, p. 14 |
| DDPS26 | arXiv 2611.23541 v1 | "Depth Hierarchies for Symmetric Algebraic Circuits", Dawar, 17 Nov 2026 | `Dawar-Dwivedi-Pago-Seppelt-2026-depth-hierarchies-symmetric-algebraic-circuits-arXiv2611.23541v1.pdf` | Section 2.3 (Obs 2.5, def of $\kappa_f$, Thm 2.6) and Appendix A (Thm A.1 with proof, start of proof of Thm 2.6) read |
| ADO19 | arXiv 1901.07825 v1 | "On the Power of Symmetric Linear Programs", Atserias, 2019 | `Atserias-Dawar-Ochremiak-2019-symmetric-linear-programs-arXiv1901.07825v1.pdf` | Thm 1 statement and introduction only. Its support theorem (Section 4.2) **not read** |
| Pago21 | arXiv 2401.07147 v1 (doi 10.4230/LIPIcs.CSL.2021.33) | "Choiceless Computation and Symmetry: Limitations of Definability", Pago, posted 2024, CSL 2021 | `Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf` | Thm 2, Section 4 (reduction to $\mathrm{Sym}_n$), Defs 8, 9, Lemmas 10, 11 read |
| PagoDiss | RWTH dissertation, oral exam 12 Jul 2023; author's institute page logic.rwth-aachen.de/pub/pago/diss.pdf; no DOI found in the file | "Limitations of Choiceless Computation", Pago | `Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf` | Table of contents; Section 4.2 opening; Section 4.3 statements (Thm 4.3.1, Lemmas 4.3.6, 4.3.8, Cor 4.3.7) and connecting text; run 2: Section 4.4 and 4.4.1 (pp. 83 to 86) read in full |
| Babai15 | arXiv 1512.03547 v2 | "Graph Isomorphism in Quasipolynomial Time", Babai, 2015 | `Babai-2015-graph-isomorphism-quasipolynomial-arXiv1512.03547v2.pdf` | Thm 3.2.1 statement; Section 1.2.1 (p. 6, rendered page); run 2: Section 8.4 (Obs 8.4.1, Thm 8.4.2, Notation 8.4.3, Remark 8.4.4, pp. 63 to 64, rendered p. 64) and Thm 8.5.1 statement (p. 64) |
| HS11 | arXiv 1109.3550 v5 | "On the diameter of permutation groups", Helfgott, 2011 | `Helfgott-Seress-2011-diameter-permutation-groups-arXiv1109.3550.pdf` | Run 2: Section 3 passage pp. 13 to 16 (Lemma 3.12 statement, Lemma 3.13 and most of its proof, the quotation (3.9) to (3.10), Lemma 3.14 statement), extracted text |
| ABO24 | arXiv 2406.18970 v2 | "Galois groups of reciprocal polynomials and the van der Waerden–Bhargava theorem", Anderson (Theresa C.), 2024 | `Anderson-Bertelli-ODorney-2024-Galois-reciprocal-polynomials-arXiv2406.18970.pdf` | Run 2: Section 3 (Lemmas 3.1 to 3.3 with proofs, Thm 3.4 statement and start of proof), pp. 7 to 9, extracted text |
| Jackson03 | arXiv math/0309388 v2 | "The strong symmetric genus of the hyperoctahedral groups", Jackson, 2003 | `Jackson-2003-strong-symmetric-genus-hyperoctahedral-arXiv-math0309388v2.pdf` | Run 2: Theorem 1 and the subgroup analysis up to Proposition 3, extracted text (pages not recorded) |
| CSS20 | arXiv 2005.11200 v2 | "Strong Gelfand subgroups of $F\wr S_n$", Can, 2020 | `Can-She-Speyer-2020-strong-Gelfand-subgroups-wreath-arXiv2005.11200.pdf` | Run 2: introduction and outline only |
| Rossman10 | author page math.utoronto.ca/rossman/yg70.pdf (dated 6 Jun 2010); published in "Fields of Logic and Computation", Springer 2010, pp. 565–580 per PagoDiss ref. [95]; no identifier resolved | "Choiceless Computation and Symmetry", Rossman | `Rossman-2010-choiceless-computation-symmetry-author-page-yg70.pdf` | Run 2: Definition 4.1 (supports, $(k,r)$-constructible, $(k,r)$-support property), Lemma 4.2, Prop 5.2 and the remark after it, Prop 6.2 (statements), extracted text |
| DM96 | doi 10.1007/978-1-4612-0731-3 (resolved on doi.org: title, J. D. Dixon, 1996 match) | "Permutation Groups", Dixon and Mortimer, 1996, GTM 163 | `Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf` (owner's scan; printing not identified) | Section 5.2, pp. 147 to 151, read in full from rendered images (run H-08, audited): Thms 5.2A, 5.2B, Lemma 5.2A, Cor 5.2A, Remarks, Exercises 5.2.1 to 5.2.9. Proofs of Lemma 5.2A and Thm 5.2A read, not checked line by line. Thm 5.2B has no proof in the book (Exercise 5.2.7). Notation p. 13; notes p. 176. See `notes/h/H-08-dixon-mortimer-5-2.md` |
| BCP82 | doi 10.1016/0021-8693(82)90323-4 | "On the orders of primitive groups with restricted nonabelian composition factors", Babai, J. Algebra 1982 | none | **Not read.** Lemma 2.2 known only as quoted by Pago23 (Lemma 89) |
| Harary00 | doi 10.3217/jucs-006-01-0136 | "The Automorphism Group of a Hypercube", J.UCS 6(1), 2000 (author field empty in the DOI record) | none | **Not read.** Cited by Pago23 p. 43 for $\mathrm{Aut}(Q_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n$ |

## 1. Statement sheet: subgroups of $\mathrm{Sym}_n$ of small index

### 1.1 The classical bound: Dixon and Mortimer, Theorems 5.2A and 5.2B

**The book (DM96 pp. 147, 150 to 151; read in run H-08).** Let $n=|\Omega|\ge5$ and
$1\le r\le n/2$. Thm 5.2B: if $G\le\mathrm{Sym}(\Omega)$ has index $<\binom nr$, then (i)
$\mathrm{Alt}_{(\Delta)}\le G\le\mathrm{Sym}_{\{\Delta\}}$ for some $\Delta$ with $|\Delta|<r$;
or (ii) $n=2m$, $G$ is transitive with two blocks of size $m$, and the index is
$\frac12\binom nm$; or (iii) one of six listed cases, all with $n\le8$. Thm 5.2A: the same for
$G\le\mathrm{Alt}(\Omega)$ and the index in $\mathrm{Alt}(\Omega)$, with
$G\le\mathrm{Alt}_{\{\Delta\}}$ in (i) and six listed cases with $n\le9$, among them
$(n,r,|A:G|,G)=(9,4,120,P\Gamma L_2(8))$. The book gives a proof of 5.2A that leaves the small
degrees to exercises (5.2.3 to 5.2.6, and one mis-cited) and to its Table 2.1; 5.2B has no
proof (Exercise 5.2.7). Six open texts quote these theorems. Each quotation is reported as
printed, with its range, and then compared with the book (H-08, Section 3).

**Q1. DW18 Thm 4.4, p. 16 ("[10], Theorem 5.2B"; rendered page read).** Let $Y$ be a set with
$n:=|Y|>8$ and $k$ an integer with $1\le k\le n/4$. If $G\le\mathrm{Sym}_Y$ and
$[\mathrm{Sym}_Y:G]<\binom nk$, then for some $X\subseteq Y$ with $|X|<k$,
$\mathrm{Stab}_{\mathrm{Alt}_Y}(X)\le G$. Range: index below $\binom n{\lfloor n/4\rfloor}$.
Against the book (H-08): accurate; case (i) of 5.2B.

**Q2. DW21 Thm 4.10, p. 14 ("[13], Theorem 5.2B"; rendered page read).** The same with
$G\le\mathrm{Alt}_Y$, index $[\mathrm{Alt}_Y:G]<\binom nk$, $1\le k\le n/4$, $n>8$, and
$X\subset Y$. Range: index below $\binom n{\lfloor n/4\rfloor}$.
Against the book (H-08): accurate; directly Thm 5.2A at $r=k$; also follows from Thm 5.2B at
$r=k+1$ with the setwise bound (H-08 audit, D1).

**Q3. DDPS26 Thm A.1 and its proof, p. 27 ("cf. [DM96, Theorem 5.2B]"; rendered page read).**
Statement: $n\ge9$, $1\le r\le n/2$; if $H\le\mathrm{Sym}_n$ has index less than
$\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nr\}$, then $\mathrm{Alt}_{(T)}\le H$ for
some $T\subseteq[n]$ with $|T|<r$. The proof quotes DM96 5.2B in full form: for $n\ge5$ and
index $<\binom nr$, one of (i) $\mathrm{Alt}_{(T)}\le H$ with $|T|<r$; (ii) $n=2m$ is even
and $H$ has index $\frac12\binom nm$; (iii) one of six exceptional cases with $n\le8$.
Range: index below $\frac12\binom n{\lfloor n/2\rfloor}$. The margin marks Thm A.1 as
formalised in Lean; not checked.
Against the book (H-08): accurate.

**Q4. HS11 (3.9) to (3.10), p. 15 (extracted text).** Attributed to Liebeck 1983 Lemma 1.1
"in a somewhat strengthened version [DM96, Thm. 5.2B]": if $H\le\mathrm{Sym}(n)$, $n\ge9$,
and $[\mathrm{Sym}(n):H]<\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nm\}$ for some
$m\ge n/2$, then there is $\Delta\subset[n]$, $|\Delta|>m$, with
$\mathrm{Alt}(n)_{([n]\setminus\Delta)}\le H\le\mathrm{Sym}(n)_{[n]\setminus\Delta}$
(pointwise, setwise). Range: index below $\frac12\binom n{\lfloor n/2\rfloor}$. (Here
$\binom nm=\binom n{n-m}$, so this is Q3 with $r=n-m$, plus the setwise upper bound.)
Against the book (H-08): accurate; the setwise bound is in the book's (i).

**Q5. Babai15 Thm 8.4.2 ("Jordan–Liebeck"), p. 64; attribution p. 63 (rendered p. 64 read).**
Babai says the result goes back to Jordan (1870), with a modern treatment by Liebeck
(Lie83, Lemma 1.1), and cites "the version given in [DiM, Thm. 5.2A,B]". Statement:
$\mathrm{Alt}(\Omega)\le K\le\mathrm{Sym}(\Omega)$, $H\le K$, $1\le r<n/2$, $n=|\Omega|\ge9$,
$[K:H]<\binom nr$. Then there is a unique $T\subset\Omega$ with $|T|<n/2$ and
$\mathrm{Alt}(\Omega)_{(T)}\le H\le\mathrm{Sym}(\Omega)_T$, and this $T$ has $|T|<r$.
Uniqueness comes from Obs 8.4.1 (p. 63). Printed range: index below
$\binom n{\lceil n/2\rceil-1}$, with no exception.
Against the book (H-08): inaccurate; omits case (ii) of 5.2A and 5.2B, and for
$K=\mathrm{Alt}(\Omega)$ the case $(9,4,120,P\Gamma L_2(8))$ of 5.2A.

Scout's remark on Q5 [derived, checked by hand only]. As printed, Q5 omits the case (ii)
that Q3 and Q4 keep, and it fails there. Take $n=10$, $r=4<n/2$,
$H=\mathrm{Sym}_5\wr\mathrm{Sym}_2$ (the stabiliser of a partition into two halves
$A,B$). $[\mathrm{Sym}_{10}:H]=10!/(2\cdot120^2)=126<210=\binom{10}4$. But $H$ contains no
$\mathrm{Alt}(\Omega)_{(T)}$ with $|T|<4$: such a group is $\mathrm{Alt}(S)$ with $|S|\ge7$;
$S$ meets one half in at least two points $a,a'$ and the other in a point $b$; the 3-cycle
$(a\,a'\,b)$ lies in $\mathrm{Alt}(S)$ and maps the half containing $a,a'$ onto a set that is
neither $A$ nor $B$. So Q5 is not an independent confirmation of the range up to
$\binom n{\lceil n/2\rceil-1}$; with the cap $\frac12\binom n{\lfloor n/2\rfloor}$ of Q3 and
Q4 it agrees with them, and it adds uniqueness of $T$ and the setwise upper bound.
The omitted case is in the book: case (ii) of Thms 5.2A and 5.2B (DM96 pp. 147, 150), with no
restriction on $r$ beyond $1\le r\le n/2$. A second failure of Q5 as printed, for
$K=\mathrm{Alt}(\Omega)$: $n=9$, $r=4$, $H=P\Gamma L_2(8)$, index $120<126$, listed by the book
as exception (iii)(b) of 5.2A; $5\nmid|H|=1512$, so $H$ contains no $\mathrm{Alt}_{(T)}$ with
$|T|<4$ [derived, H-08; computed in the H-08 audit, `checks/audit_H-08_dm52.log` Part C].

**Q6. Harman and Kalinov, arXiv 1901.05080 (resolved: "Classification of simple algebras in
Deligne category $Rep(S_t)$", Harman, 15 Jan 2019), Section 2.1, p. 9 (extracted text).**
Cited as "Theorem 5.2 in [DM96]". Prop 2.1.1: $N>10$, $r<N/2$, $G\le S_N$ of index
$<\binom Nr$; then up to conjugation $G$ contains $A_{N-j}$ with $j<r$. No exception. Fails for
$\mathrm{Sym}_6\wr\mathrm{Sym}_2$, $N=12$, $r=5$ (second audit, log Part D). Against the book
(H-08): inaccurate; omits case (ii).

**What is known, by range (restated after the audit; rewritten in run H-08).**
- Index $<\binom nk$, $1\le k\le n/4$, $n>8$: case (i) of DM96 Thm 5.2B (for
  $G\le\mathrm{Alt}_n$: Thm 5.2A); (ii) and (iii) cannot occur [H-08 C1, audited]. All six
  quotations apply here (Q6 for $N>10$).
- Index $<\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nr\}$, $r\le n/2$, $n\ge9$:
  $\mathrm{Alt}_{(T)}\le H\le\mathrm{Sym}_{\{T\}}$ with $|T|<r$. Source: DM96 Thm 5.2B (read;
  the cap excludes (ii), $n\ge9$ excludes (iii)); also Q3, Q4. Uniqueness of $T$: Babai15 Obs
  8.4.1, not in DM96. In powers of $N$: every orbit $N^c$ with $c<\frac12$ fixed, for large $n$.
- Index from $\frac12\binom n{\lfloor n/2\rfloor}$ up to $\binom n{\lfloor n/2\rfloor}$,
  $n\ge9$: DM96 Thm 5.2B gives case (i), or, for even $n$, case (ii), which is the two-halves
  group $\mathrm{Sym}_{n/2}\wr\mathrm{Sym}_2$ [H-08 C1]. For odd $n$, case (i) only.
- Index from $\binom n{\lfloor n/2\rfloor}\approx N^{1/2}$ to $2^{kn}$: DM96 Section 5.2 says
  nothing. Only Pago23 Lemma 74 and Thm 75 (Section 1.3).
- Throughout: Thm 5.2B is a statement of the book without a proof in the book (Exercise
  5.2.7).

Scout's remark on Pago23. Pago23 p. 51 says Lemma 74 "works similarly as Theorem 5.2 B"
of DM96, "whereas in [DM96] the bound is much smaller, namely only $n^k$". By DM96 Thm 5.2B
(read), the index bound is $\binom nr$ for every $r\le n/2$. So the theorem reaches
$\binom n{\lfloor n/2\rfloor}\approx2^n/\sqrt n$, with the two-halves case (ii), not only $n^k$
($n^k$ is the case of fixed $r=k$). PagoDiss Section 4.3 states the range as
$\binom nr$, cites "Theorem 5.2A", and says that $\mathrm{poly}(2^n)$ exceeds $\binom nr$
for every $r$. So Lemma 74 is needed for indices from about $2^n/\sqrt n$ up
to $2^{kn}$.

### 1.2 Supports and supporting partitions (Anderson and Dawar)

AD14 (arXiv v1 numbers; Pago23 cites the journal numbers "Lemma 1, 3, 4", which I did not
open).

- **Def 12 (p. 7).** $\mathcal P$ supports $G\le\mathrm{Sym}_U$ if the pointwise
  stabiliser of $\mathcal P$ (permutations fixing every part setwise) lies in $G$.
- **Prop 14 (p. 7), Lemma 15 (p. 8).** The finest common coarsening $\mathcal E(\mathcal P,\mathcal P')$
  of two supporting partitions supports $G$; so $G$ has a unique coarsest supporting
  partition $\mathrm{SP}(G)$.
- **Lemma 17 (p. 8).** $\sigma\,\mathrm{SP}(G)=\mathrm{SP}(\sigma G\sigma^{-1})$.
- **Lemma 18 (p. 8).** $\mathrm{Stab}_U(\mathrm{SP}(G))\le G\le\mathrm{Stab}_U\{\mathrm{SP}(G)\}$
  (pointwise, setwise). AD14 adds that the bounds need not be tight: "if $G$ is the
  alternating group on $U$ (or, indeed, any transitive, primitive subgroup of
  $\mathrm{Sym}_U$), then $\mathrm{SP}(G)$ is the partition of $U$ into singletons".
  Scout's note: read literally this includes $G=\mathrm{Sym}_U$, for which
  $\mathrm{SP}(G)=\{U\}$; the intended class is the primitive subgroups not containing
  $\mathrm{Alt}_U$ together with $\mathrm{Alt}_U$ itself (for $|U|\ge3$). This is the defect
  that Pago's alternating version (Def 70) repairs.
- **Lemma 19 (stated p. 8, proof p. 9).** $0\le\varepsilon<1$, $\log n\ge 4/\varepsilon$
  (the bound read from the proof on the rendered p. 9; the statement line was read in
  extracted text only). If $\mathcal P$ has
  $k$ parts and $s:=[\mathrm{Sym}_n:\mathrm{Stab}_n\{\mathcal P\}]$ satisfies
  $n\le s\le 2^{n^{1-\varepsilon}}$, then $\min\{k,n-k\}\le\frac{8}{\varepsilon}\frac{\log s}{\log n}$.
- **Lemma 20 (p. 9).** $0\le\varepsilon<1$, $\log n\ge 8/\varepsilon^2$. If
  $|\mathcal P|\le n/2$ and $n\le s\le2^{n^{1-\varepsilon}}$ as above, then $\mathcal P$ has a
  part of size $\ge n-\frac{33}{\varepsilon}\frac{\log s}{\log n}$.
- **Thm 21, Support Theorem (p. 10).** $\frac23\le\varepsilon\le1$, $n>2^{56/\varepsilon^2}$.
  If $C$ is a **rigid symmetric circuit** over $U$, $|U|=n$, and
  $s:=\max_{g}|\mathrm{Orb}(g)|\le 2^{n^{1-\varepsilon}}$, then every gate has a part $P$ in
  $\mathrm{SP}(g)$ with $|U\setminus P|\le\frac{33}{\varepsilon}\frac{\log s}{\log n}$.
  Hypothesis note: the theorem is about circuits. Lemmas 19, 20 are about partitions; the
  step "$\mathrm{SP}(g)$ has at most $n/2$ parts" uses the circuit structure (input gates and
  children), not group theory alone. Range: orbits up to $2^{n^{1/3}}$.

**ADO19 (not read beyond Thm 1).** DW20 p. 14 states that ADO19 [Theorem 1] extends the
support theorem to orbit size $O(2^{n^{1-\varepsilon}})$ for every $\varepsilon>0$, stated
for circuit size but with a proof that "easily yields" the orbit form. I read only ADO19
Thm 1 (about linear-program size and counting width) and the introduction, which says the
stronger support theorem is proved in Section 4.2. Status of the orbit form: quoted, not
read.

**DW18.** Lemma 4.2 (= AD Lemma 26 in the journal): if $A,B$ support $G$ and
$A\cup B\ne[n]$, then $A\cap B$ supports $G$. Lemma 4.3: a group with a support of size
$<n/2$ has a unique minimum support. Thm 4.8 (Support Theorem): an injective symmetric
circuit with unique extensions, of order $n>8$; for $1\le k\le n/4$, if every orbit is
smaller than $\binom nk$, every gate has a support of size $<k$. Cor 4.10: orbits $O(n^k)$
give supports $O(1)$. The text before Thm 4.4 explains that $\mathrm{Alt}_n$ is "essentially
the only counter-example" to "small index implies a large symmetric group", and that in
circuits this case does not arise.

**DW20 Thm 15 and DW21 Thm 4.11 (p. 14, proof read).** For rigid symmetric circuits
($\mathrm{Sym}_n$ in DW20, $\mathrm{Alt}_n$ in DW21): maximal orbit $2^{o(n)}$ implies
maximal support $o(n)$. DW21 Cor 4.12: the same for $\mathrm{Alt}_n\times\mathrm{Alt}_n$
acting on matrices. In the paragraph after the proof of Thm 4.13 (p. 15), DW21 notes that
the link from orbit size to support size proved in Thm 4.11 "requires the presence of a
large alternating group".

**DDPS26 Thm 2.6.** For $f:\mathbb N\to\mathbb N$ let
$\kappa_f(n)=\min\{r:\binom nr>f(n)\}$. If $n\ge20$ and $3\kappa_f(n)\le n+2$, every gate of a
reduced matrix-symmetric circuit ($\mathrm{Sym}_n\times\mathrm{Sym}_n$ on $n\times n$
matrices) of orbit size $\le f(n)$ has a minimal support of size $\le\kappa_f(n)-1$. The
paper says explicitly that it allows superpolynomial orbits. Range: up to
$\binom n{\lfloor(n+2)/3\rfloor}\approx2^{0.918n}$, still below $2^n$.

### 1.3 What Pago 2023 proves and cites (arXiv v1)

**Def 70, Lemmas 71 to 73** (p. 49 to 51): as in `H-01-statement-sheet.md` Section 3.
Lemmas 71 to 73 are the alternating versions of AD Lemmas 15, 17, 18 (Pago cites them as
AD "Lemma 1, 3, 4").

**Lemma 74 (stated p. 51, proved p. 78).** Let $G_n\le\mathrm{Sym}_n$ and suppose
there is a constant $k\in\mathbb N$ with $[\mathrm{Sym}_n:G_n]\le2^{nk}$ for all large $n$.
Then there is a constant $0<c\le1$ such that for all large $n$, $G_n$ has a subgroup $H_n$
and an $H_n$-orbit $A$ with $|A|\ge cn$ and $\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}$.
Scout's remark: since $H_n\le G_n$, the content is $\mathrm{Alt}(A)\le G_n$ acting on $A$
and fixing $[n]\setminus A$ pointwise. So $\mathrm{SP}_A(G_n)$ has a part containing $A$,
of size $\ge cn$. The constant $c$ is not explicit. Following the proof (Cor 90 with
Lemma 89), one may take $c$ of order $2^{-k}/e$; this estimate is mine and unchecked.

**Theorem 75 (stated p. 51, proved pp. 78 to 79).** Let $k$ be constant, $G_n\le\mathrm{Sym}_n$,
$[\mathrm{Sym}_n:G_n]\le2^{nk}$ for all large $n$. Then there is no constant $c>0$ such that
for all large $n$ some $\Delta_n$ with $|\Delta_n|\ge cn$ consists of singleton parts of
$\mathrm{SP}_A(G_n)$. (Source typo "$0<c\le n$"; auditor's point 3 in
`ledger/2026-12-07-H-01-auditor-1.md` on the quantifier stands.)

**Appendix 10.4 (pp. 71 to 79), the proof of Lemma 74.**
- **Thm 85 (p. 72) = Babai15 Thm 3.2.1**, with Pago's correction of a typo. Primitive
  $G\le\mathrm{Sym}_n$ with $|G|\ge n^{1+\log n}$, $n$ above an absolute constant: $G$ has a
  normal subgroup $N$ of index $\le n$ that acts on a system of imprimitivity as a
  Johnson group $\mathrm{Alt}^{(t)}_k$, $k\ge\log n$. I checked Babai15 v2: its Thm 3.2.1
  reads "$|G|\ge2^{1+\log_2n}$", which is evidently the typo Pago corrects. Babai's Section
  1.2.1 (p. 6, rendered page read) defines $\mathfrak S^{(t)}(\Gamma)$ as "the induced action
  of $\mathfrak S(\Gamma)$ on the set $\binom\Gamma t$ of $t$-tuples of elements of $\Gamma$",
  with $1\le t\le m/2$. The symbol $\binom\Gamma t$ denotes $t$-subsets; the words say
  "$t$-tuples". Pago copies the words ("$t$-tuples over $[k]$"). Scout's reading: the
  intended action is on $t$-subsets (the symbol, and the bound $t\le m/2$, fit only that);
  this is not stated by either source.
- **Lemma 86 (p. 72).** Jordan–Hölder bookkeeping: for $N\lhd G$, a composition factor of
  $G$ is $G/N$ or a composition factor of $N$ or of $G/N$.
- **Lemma 87 (p. 72).** If $A$ is an $H$-orbit with $\mathrm{Alt}(A)\le H^A$, then either
  $\mathrm{Alt}(A)\le(H^{([n]\setminus A)})^A$, or the action of $H$ off $A$ determines its
  action on $A$.
- **Lemma 88 (stated p. 73, proof to p. 76).** Let $0<c\le1$, $G_n\le\mathrm{Sym}_d$ with $cn\le d\le n$,
  and $G_n$ has a composition factor $\mathrm{Alt}_m$, $m\ge cn$, for large $n$. Then for
  large $n$: (i) some $H_n\le G_n$ has an orbit $A$, $|A|\ge cn$, with
  $\mathrm{Alt}(A)\le H_n^{([d]\setminus A)}$; or (ii)
  $[\mathrm{Sym}_d:G_n]\ge\frac1n\big(\frac{2d\alpha}{e}\big)^{cn/2}\alpha^\ell$, with
  $\alpha=1/\lfloor c^{-1}\rfloor!$ and $\ell$ the number of transitive imprimitive steps
  in the recursion. Proof by cases: intransitive, imprimitive, primitive (via Thm 85).
  Pago thanks D. Wiebking for the primitive case.
- **Lemma 89 (p. 77) = BCP82 Lemma 2.2 (not read).** A permutation group of degree $n$
  with no alternating composition factor of degree $>C$ ($C\ge6$) has order
  $\le C^{n-1}$.
- **Cor 90 (p. 77).** Index $\le2^{nk}$ gives an alternating composition factor of degree
  $\ge f(n)$ with $f\in\Theta(n)$, for all large $n$.
- **Proof of Lemma 74 (p. 78).** Cor 90 feeds Lemma 88 with $d=n$; $\ell\le\log n$;
  case (ii) would give index $\ge(2n/(e\lfloor c^{-1}\rfloor!^2))^{cn/2}$, superexponential,
  contradicting $2^{nk}$. So case (i) holds.

Scout's remark (quantifiers in Cor 90). The written proof of Cor 90 derives a
contradiction from "$f\in o(n)$". That only refutes $f(n)/n\to0$; it does not give
$f(n)\ge cn$ for all large $n$, which the proof of Lemma 74 then uses ("there is a constant
$c$ such that $f(n)=c\cdot n$"). The repair seems immediate: if no $c$ works eventually,
pick a subsequence with $f(n_j)/n_j\to0$ and run the same estimate along it; the index
bound holds for all large $n$, so it holds along the subsequence. The first audit checked
this repair (its Evidence point 4) and found it works. This is the same pattern as the
H-01 auditor's point 3 on Thm 75.

**Pago23 cites, on permutation groups:** AD (journal) Lemmas 1, 3, 4; DM96 Thm 5.2B and its
notation (the notation: $G_{(\Delta)}$ pointwise and $G_{\{\Delta\}}$ setwise stabiliser, DM96
p. 13); Babai15 Thm 3.2.1; BCP82 Lemma 2.2; Rose 2009 (Jordan–Hölder, textbook chapter,
doi 10.1007/978-1-84882-889-6_9, not resolved or read). Nothing else.

**PagoDiss.** Thm 4.3.1, Lemma 4.3.8, Cor 4.3.7, Lemma 4.3.6 have the same statements as
Pago23 Thm 75, Lemma 74, Cor 90, Lemma 89 (compared as text). Section 4.3 is titled
"Every large permutation group contains a product of large alternating groups", but no
numbered statement in that section claims a product; the strongest is Thm 4.3.1. The
thesis also notes that Thm 4.3.1 could shorten a case of Pago21 (its Chapter 7).

### 1.4 Summary by range of the index $s=[\mathrm{Sym}_n:G]$

| Range of $s$ | What is known | Source |
| --- | --- | --- |
| $s<\binom nk$, $k\le n/4$, $n>8$ | $\mathrm{Alt}_{(X)}\le G\le\mathrm{Sym}_{\{X\}}$, $|X|<k$ | DM96 Thm 5.2B (for $\mathrm{Alt}_n$: Thm 5.2A), read; exclusion of (ii), (iii) derived in H-08; also Q1, Q2 |
| $s<\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nr\}$, $r\le n/2$, $n\ge9$ | $\mathrm{Alt}_{(T)}\le G\le\mathrm{Sym}_{\{T\}}$, $|T|<r$, $T$ unique | DM96 Thm 5.2B, read (uniqueness of $T$: Babai15 Obs 8.4.1); also Q3 (DDPS26 Thm A.1), Q4 (HS11 (3.10)); Q5 within this cap |
| $s<\binom nr$, $1\le r\le n/2$, $n\ge5$ | (i) $\mathrm{Alt}_{(T)}\le G\le\mathrm{Sym}_{\{T\}}$, $|T|<r$; or (ii) $n=2m$, $G$ transitive with two blocks of size $m$, index $\frac12\binom nm$ (so $G=\mathrm{Sym}_m\wr\mathrm{Sym}_2$, derived); or (iii) six listed cases with $n\le8$ | DM96 Thm 5.2B, pp. 150 to 151, read; statement only (proof is Exercise 5.2.7). Uniqueness of $T$ is not in DM96 |
| $s\le(1/d)^n$, $\frac12<d<1$, $n$ large in $d$ | an orbit of length $\ge dn$ | HS11 Lemma 3.13 (p. 14); inside the previous range |
| $s\le2^{n^{1-\varepsilon}}$, gate stabilisers of rigid symmetric circuits | support $O(\log s/(\varepsilon\log n))$ | AD14 Thm 21 ($\varepsilon\ge2/3$); ADO19 (all $\varepsilon>0$, not read) |
| $s=2^{o(n)}$ | support $o(n)$ | DW20 Thm 15, DW21 Thm 4.11 |
| $s\le2^{kn}$, any fixed $k$ | $\mathrm{Alt}(A)\le G$ fixing the rest, $|A|\ge cn$; $\mathrm{SP}_A(G)$ has no linear set of singletons (weak form) | Pago23 Lemma 74, Thm 75 |
| $s\le2^{kn}$: full shape of $\mathrm{SP}_A(G)$ | nothing further | no source found (search record in Section 2.3, item S2) |

So for index $2^{O(n)}$ the strongest statement found is Pago23 Lemma 74 with Thm 75. It
gives one alternating part of linear size and sublinearly many singletons. It does not
bound the number of linear parts, and it says nothing on parts of intermediate size.

**Other items placed in run 2.**
- Babai15 Thm 8.5.1 (p. 64), "Main structure theorem": for $G\le\mathfrak S(\Omega)$ with a
  giant representation $\varphi:G\to\mathfrak S_k$, $k\ge\max\{9,2\log_2n_0\}$ ($n_0$ the
  largest orbit length), every point $x$ has a unique $T(x)\subset[k]$, $|T(x)|<k/4$, with
  $(\mathfrak A_k)_{(T(x))}\le G_x^\varphi\le(\mathfrak S_k)_{T(x)}$, and each orbit splits
  into standard blocks on which $G$ acts as a Johnson group. Statement read only. It
  describes groups with a large alternating quotient, as in Pago's appendix (Thm 85, Lemma
  88), not groups of a given index. Not used here.
- HS11 Lemma 3.12 (p. 13): a Bochert-type bound for subsets, $|A|>n!/\lfloor n/2\rfloor!$
  with $\langle A\rangle$ primitive. Lemma 3.14 (p. 15): the analogue of Lemma 3.13 for
  symmetric subsets. Statements only. They concern index below $2^n$.

## 2. Statement sheet: the hyperoctahedral group $\mathrm{Aut}(Q_n)$

### 2.1 Structure (sourced as stated in Pago23)

$\mathrm{Aut}(Q_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n=\mathbb Z_2\wr\mathrm{Sym}_n$, order
$2^nn!$. $\mathrm{Sym}_n$ permutes positions, $\pi(v)_i=v_{\pi^{-1}(i)}$; $\mathbb F_2^n$
acts by XOR (Pago23 p. 43, citing Harary00, not read). An element $(t,\pi)$ maps
$v\mapsto\pi(v)+t$.

**How Pago uses it.** Pago23 p. 43: "We will in the following pretend that
$\mathrm{Aut}(H_n)\cong\mathrm{Sym}_n$", justified because non-existence for
$\mathrm{Sym}_n$-symmetric circuits is "even more true" for the larger group. Pago21
Section 4 (p. 33:6 to 33:7) does the same for orbits of preorders: a superpolynomial
$\mathrm{Sym}_n$-orbit is a superpolynomial $\mathrm{Aut}$-orbit. Both papers attach
supporting partitions to subgroups of $\mathrm{Sym}_n$, i.e. of the stabiliser of the
vertex $0^n$.

### 2.2 Elementary facts (scout's remarks, derived, unaudited)

Let $H\le\mathrm{Aut}(Q_n)$ and $t_x$ the translation by $x$.

- (a) **Index inequalities.** For any subgroup $K$, $[K:K\cap H]\le[\mathrm{Aut}:H]$. So
  $H\cap\mathbb F_2^n$, $H\cap\mathrm{Sym}_n$, and the projection of $H$ to
  $\mathrm{Sym}_n$ all have index $\le[\mathrm{Aut}:H]$ in their groups.
- (b) **Translations are cheap.** $[\mathbb F_2^n:T]\le2^n\le\sqrt{2N}$ for every
  $T\le\mathbb F_2^n$. A polynomial orbit never constrains the translation part; any
  $T$ may occur as $H\cap\mathbb F_2^n$, if it is invariant under the projection of $H$
  (it is normal in $H$). Sourced fact used here (ABO24 Lemma 3.2, p. 7, proof read): the
  $\mathrm{Sym}_n$-invariant subspaces of $\mathbb F_2^n$ are $\mathbb F_2^n$,
  $\langle1\rangle^\perp$ (even weight), $\langle1\rangle$, $\{0\}$. So if $H$ projects onto
  $\mathrm{Sym}_n$, $H\cap\mathbb F_2^n$ is one of these four.
- (c) **The vertex stabilisers.** $\mathrm{Stab}(x)=t_x\mathrm{Sym}_nt_x$, index $2^n$. For
  each vertex $x$ put $G_x(H):=t_x\,(H\cap\mathrm{Stab}(x))\,t_x\le\mathrm{Sym}_n$. By (a),
  $[\mathrm{Sym}_n:G_x(H)]\le[\mathrm{Aut}:H]$ for every $x$. Pago's $\mathrm{Stab}_n$ is
  $G_{0^n}$.
- (d) **The partition depends on the origin.** For $H=\mathrm{Stab}(y)$:
  $G_x(H)=\mathrm{Sym}(D)\times\mathrm{Sym}([n]\setminus D)$ with $D=\mathrm{supp}(x+y)$. So
  $\mathrm{SP}_A(G_y)=\{[n]\}$ but $\mathrm{SP}_A(G_x)=\{D,[n]\setminus D\}$.
- (e) **Two kinds of complement.** Besides the conjugates $t_x\mathrm{Sym}_nt_x$ of
  $\mathrm{Sym}_n$, the set $\widetilde S=\{(\mathrm{odd}(\pi)\cdot1^n,\pi)\}$ is a
  subgroup isomorphic to $\mathrm{Sym}_n$, complementing $\mathbb F_2^n$ (because $1^n$ is
  fixed by every $\pi$). For $n\ge3$ it is not conjugate to $\mathrm{Sym}_n$: a
  transposition $(ij)$ conjugated by $t_x$ gets translation $(x_i+x_j)(e_i+e_j)\ne1^n$.
  It fixes no vertex; $G_{0^n}(\widetilde S)=\mathrm{Alt}_n$. Checked by hand only; the
  first audit reproduced it by brute force for $n=4,5,6$ (`checks/audit_H-02_examples.log`).
  Sourced frame (ABO24 Lemma 3.3, p. 8, proof read): for $X\rtimes S$ with $X$ abelian and
  $K\le X$ fixed by $S$, the subgroups $G$ with $G\cap X=K$ that surject onto $S$ are
  $\{(x,\sigma):x\equiv\varepsilon(\sigma)\bmod K\}$ for 1-cocycles
  $\varepsilon\in Z^1(S,X/K)$, and two are conjugate iff the cocycles are cohomologous. With
  $K=0$ this parametrises the complements; $\widetilde S$ is the cocycle
  $\sigma\mapsto\mathrm{odd}(\sigma)\cdot1^n$. ABO24 Thm 3.4 (p. 8, statement read) lists the
  maximal subgroups of $S_2\wr S_n$ projecting onto $S_n$, up to conjugacy, among them
  $\langle1\rangle^\perp\rtimes S_n$ and $\{(v,\sigma):\sum_iv_i=\mathrm{sgn}\,\sigma\}$. Jackson03
  (Prop 3) treats the subgroups of $\mathbb Z_2\wr\mathrm{Alt}_n$ projecting onto
  $\mathrm{Alt}_n$, $n\ge5$, in the same way. Neither gives index bounds.

### 2.3 Search record (rewritten in run 2)

**Places searched.** (a) A general web search engine (US results), 13 queries in all over
the two runs, listed below. (b) arxiv.org abstract pages, to resolve every item found.
(c) Author pages: logic.rwth-aachen.de (Pago's dissertation), math.utoronto.ca (Rossman).
(d) Full-text search, with Ghostscript text extraction, of the files in `sources/pdf/`
named in Section 0, for the strings "5.2B", "Dixon", "index", "support property",
"hyperoctahedral", "wreath", "translation", "singleton", "Johnson". Not searched:
MathSciNet, zbMATH, Google Scholar, publisher databases (no access tried).

**Queries (web).** Run 1: "subgroups of small index hyperoctahedral group wreath product
Z_2 wr S_n"; "hyperoctahedral group subgroups small index OR large subgroups signed
permutations Bochert Jordan theorem analogue"; "subgroups of the wreath product C_2 wr S_n
of index less than binomial coefficient, analogue of Dixon Mortimer Theorem 5.2B for
imprimitive wreath products"; "symmetric circuits hypercube automorphism group Z_2^n
translations support theorem CFI hypercube orbit polynomial stabiliser"; "symmetric
circuits support theorem exponential orbit size alternating supporting partition Pago 2024
OR 2025"; and five queries to resolve the papers of Part 1 (Anderson–Dawar, Dawar–Wilsenach
twice, Atserias–Dawar–Ochremiak, Pago 2021). Run 2:
"subgroups of the symmetric group of exponential index c^n structure alternating group
large orbit index at most 2^{cn}"; "permutation groups of order at least n!/c^n contain
product of alternating groups on large orbits classification"; "arXiv 1901.05080" (an item
named by the auditor; the search returned no record of it, and I did not resolve it).

**S1. Small-index theorems for $\mathbb Z_2\wr\mathrm{Sym}_n$.** No source found after a
search under the queries above, in places (a) to (d). Nearest items opened, and how each
differs:
- ABO24 Section 3 (opened, read): maximal subgroups of $S_2\wr S_n$ that project onto
  $S_n$, by cohomology (Lemmas 3.1 to 3.3, Thm 3.4). Structure, no index bounds. Used in
  2.2 (b), (e).
- Jackson03 (opened, read in part): subgroups of $B_n$ projecting onto $\Sigma_n$ or
  $\mathrm{Alt}_n$, for the strong symmetric genus. Structure, no index bounds.
- CSS20 (opened, introduction only): classifies strong Gelfand subgroups of $F\wr S_n$, with
  lists of index-2 subgroups. A representation-theoretic property, not index bounds.
- Pago21, Pago23 (read): reduce to $\mathrm{Sym}_n$ acting on positions and do not treat
  $\mathbb F_2^n$.

**S2. Structure of subgroups of $\mathrm{Sym}_n$ of index $2^{kn}$ beyond Pago23 Lemma 74 and
Thm 75** (the shape of $\mathrm{SP}_A$; used in 1.4, 3.1 item 4, 3.4). No source found after
a search under the run-2 queries and the run-1 queries on exponential orbits, in places (a)
to (d). Nearest items: HS11 Lemma 3.13 (index $\le(1/d)^n$, $d>\frac12$: one orbit of length
$\ge dn$; below $2^n$); Babai15 Thm 8.4.2 and Thm 8.5.1 (Section 1.4); the search summary
also named Babai–Pyber (groups without large alternating composition factors) and Maróti
(orders of primitive groups), not opened.

**S3. Supports of polynomial-index subgroups of $\mathrm{Aut}(Q_n)$ acting on vertices.**
Found in: PagoDiss Section 4.4.1, pp. 84 to 86 (read in full). Pago states Rossman's
$(k,r)$-support property (Def 4.4.2 = Rossman10 Def 4.1: supports are sets of atoms of the
universe; a $(k,r)$-constructible subgroup arises from $k$-supported ones by intersections
and overgroups of index $\le n^k$, $n$ the universe size) and Rossman's results:
$\mathrm{Sym}_n$ has it for $n>2kr$ (Thm 4.4.5 = Rossman10 Prop 5.2), $\mathrm{GL}(V)$ for
$\dim V>r^2k^2$ (Thm 4.4.6 = Prop 6.2). Then (p. 86): the hypercube automorphism group
contains $\mathrm{Sym}_n$, "however, in that case, $\mathrm{Sym}_n$ is acting on a set of size
$2^n$ instead of $n$, so the proof of the $(k,r)$-support property for $\mathrm{Sym}_n$ does
not translate"; "If it were clear that their automorphism groups satisfied the
$(k,r)$-support property, then CPT lower bounds on such structures would follow directly
from Rossman's results". And: the automorphism groups of CFI structures do not have the
property (PagoDiss Section 5.2, not read). So the vertex-support form of the polynomial
orbit question over $Q_n$ is stated by Pago as not known. This bears on belief B (3.3) and
on P1. Rossman10 itself (read in part) proves the property for $\mathrm{Sym}_n$ and
$\mathrm{GL}(V)$ only, and remarks that $\mathrm{Sym}_{kr+1}$ fails it through its alternating
subgroup.

## 3. What a polynomial orbit allows over $Q_n$ (derived)

Status: derived, unaudited. Steps marked [unverified] were not checked in detail.

**Setting.** A gate $g$ of a circuit over $Q_n$, stabiliser $H\le\mathrm{Aut}(Q_n)$ (or in
$\mathrm{Sym}_n$ alone, as in Pago), orbit $\le N^c$. Then
$[\mathrm{Sym}_n:G_x(H)]\le N^c\le2^{2cn}$ for every vertex $x$ (Section 2.2 (a), (c)).
(For a circuit with polynomial orbit, a gate's orbit under the circuit's stabiliser is at
most the gate count, so gate stabilisers have index $\mathrm{poly}(2^n)$; same argument as
the auditor's point 4 for H-01.)

**3.1 What Part 1 gives for each $G_x=G_x(H)$.**
1. All $c$ (Lemma 74, $k=\lceil2c\rceil$): $\mathrm{Alt}(A)\le G_x$ with $|A|\ge c'n$; so
   $\mathrm{SP}_A(G_x)$ has a part of linear size. Thm 75: no linear set of singletons, in
   the weak form.
2. $c<\frac12$ fixed: for large $n$, $N^c<\frac12\binom n{\lfloor n/2\rfloor}$ (since
   $N^c\le2^{2cn}$ and $\frac12\binom n{\lfloor n/2\rfloor}=2^{n-O(\log n)}$). DM96 Thm 5.2B (read; the
   capped form is also DDPS26 Thm A.1) then gives $\mathrm{Alt}_{(T)}\le G_x$ with $|T|<r$,
   $r=\min\{r:\binom nr>N^c\}\approx H^{-1}(2c)\,n<n/2$. The two-halves group does not occur:
   its index is $N^{1/2-o(1)}>N^c$. So $\mathrm{SP}_A(G_x)$ has a part of size $>n-r$, and all
   other parts lie in a set of fewer than $r$ points. Those other parts may still be linear
   in size: a second part of size up to about $H^{-1}(2c)\,n$ is allowed (3.2, set of
   directions).
3. $c\ge\frac12$: only item 1 applies. The largest part need no longer exceed $n/2$: two
   parts of size about $n/2$ (from $c\approx\frac12$), three of size $n/3$ (from
   $c\approx\frac12\log_23$), and so on. Two linear parts, one of them small, occur at every
   $c>0$ (item 2).
4. Scout's remark [unverified sketch]: points in parts of size between 2 and $\varepsilon n$
   are few. By Lemma 73, $G_x\le\mathrm{Stab}\{\mathrm{SP}_A(G_x)\}$, so the number of
   partitions of $[n]$ of the same shape is at most $2^{2cn}$. If $m$ points lie in parts of
   sizes in $[2,s]$, that number is at least
   $m!/(\prod_i p_i!\prod_j\zeta(j)!)$ over those parts, which is $2^{\Omega(m\log n)}$
   when $s\le m^{1/3}$ and about $(m/(es))^m$ when the parts are large. Hence for every
   $\delta>0$ there is $\varepsilon>0$ with at most $\delta n$ points in parts of size in
   $[2,\varepsilon n]$. Singletons escape this count (their parts are interchangeable),
   which is why Thm 75 needs group theory. Stated with explicit quantifiers, what the sketch
   gives together with Thm 75 in its strong form (if the H-01 auditor's point 3 is repaired)
   is: **for every $\delta>0$ there are $\varepsilon=\varepsilon(\delta,c)>0$ and $n_0$ such
   that for all $n\ge n_0$ and every origin $x$, all but at most $\delta n$ points of $[n]$
   lie in parts of $\mathrm{SP}_A(G_x)$ of size $\ge\varepsilon n$; there are at most
   $1/\varepsilon$ such parts.** The sketch does not give one $\varepsilon$ for all $\delta$,
   so it does not give "boundedly many linear parts holding all but $o(n)$ points" with a
   fixed lower bound on the part sizes. Unverified sketch. No source found for this shape
   (search record S2 in Section 2.3).

**3.2 Examples.** Index in $\mathrm{Aut}(Q_n)$; $G_x$ and its $\mathrm{SP}_A$. "Escapes"
means: for **every** origin $x$, $\mathrm{SP}_A(G_x)$ has at least two parts of size
$\ge\varepsilon n$ for some fixed $\varepsilon>0$. Write $\beta(H)n$ for the smallest, over
all origins $x$, of the size of the second largest part of $\mathrm{SP}_A(G_x)$. Section 3.3
argues, on an **unverified heuristic** (it assumes open question P1 can be handled with an
arbitrary threshold), that $\beta$ is the parameter that matters.

| Object stabilised | Index in $\mathrm{Aut}$ | Exponent of $N$ (asymptotic) | $\mathrm{SP}_A(G_x)$ | Escapes? |
| --- | --- | --- | --- | --- |
| vertex $y$ | $2^n$ | $1/2$ | $\{[n]\}$ at $x=y$; $\{D,[n]\setminus D\}$, $D=\mathrm{supp}(x+y)$ | no (origin $y$) |
| edge $\{y,y+e_i\}$ | $n2^{n-1}$ | $1/2$ | $\{\{i\},[n]\setminus\{i\}\}$ at $x=y$ | no |
| antipodal pair $\{y,y+1^n\}$ | $2^{n-1}$ | $1/2$ | $\{[n]\}$ at $x=y$ | no |
| direction class $i$ (all edges in direction $i$) | $n$ | $o(1)$ | $\{\{i\},[n]\setminus\{i\}\}$ for all $x$ | no |
| set $D$ of directions, $|D|=d$ (all edges in those directions) | $\binom nd$ | $\le1/2$ | $\{D,[n]\setminus D\}$ for all $x$ | **yes** if $d,n-d\ge\varepsilon n$ |
| unordered partition of directions into two halves | $\frac12\binom n{n/2}$ | $1/2$ | $\{A,B\}$ for all $x$ | **yes** (DM96 case (ii)) |
| ordered partition into $m$ blocks of size $n/m$ | $\approx m^n$ | $\frac12\log_2m$ | the $m$ blocks, for all $x$ | **yes**; needs $c\ge\frac12\log_2m$ |
| subcube $\{z: z_j=y_j\ (j\notin D)\}$, $|D|=d$ | $2^{n-d}\binom nd$ | $\le\frac12\log_23\approx0.79$ (all subcubes) | $\{D,[n]\setminus D\}$ for $x$ in it; $\{D,\ \text{agree},\ \text{disagree}\}$ outside | **yes** if $d,n-d\ge\varepsilon n$ |
| twisted complement $\widetilde S$ | $2^n$ | $1/2$ | $\{[n]\}$ at $x=0^n$ ($G=\mathrm{Alt}_n$) | no |

Index computations are mine; for the subcube: $(t,\pi)$ fixes it iff $\pi D=D$ and $t$ is
forced off $D$, giving $|\mathrm{Stab}|=2^dd!(n-d)!$. The asymptotic exponents use
$\log_2N=2n-1+o(1)$.

**3.3 Which escape the bound of the hypercube lower bound, and why.**
The lower bound (Pago23 Thm 68, via Lemma 80, Cor 81, Lemma 84, Thm 78; sheet Section 9)
works with $G_{0^n}$ only. Its contradiction needs a gate whose $\mathrm{SP}_A$ has one large
part (the root, since every $\pi\in\mathrm{Sym}_n$ extends) and inputs whose $\mathrm{SP}_A$
has two large parts (the $\epsilon$-balanced edges). Cor 81 says the number of large parts
does not drop along a wire with odd parent orbit. So the input-to-root count must drop
somewhere, which forces an even orbit, hence an even number of paths.

- A root whose stabiliser contains a vertex stabiliser $\mathrm{Stab}(y)$ does not escape.
  Relabel every leaf by $t_y$. The new circuit has the same DAG, gate count and number of
  sensitive inputs, and every $\pi\in\mathrm{Sym}_n$ extends to it. Its automorphisms in
  Pago's sense are the DAG automorphisms of the old circuit that realise elements of
  $\mathrm{Stab}(y)=t_y\mathrm{Sym}_nt_y$. So the orbit-wise degree bounds of Thm 68 item 3
  transfer if the old circuit satisfies them for all DAG automorphisms realising elements
  of $\mathrm{Aut}(Q_n)$ (as in Thm 2 item 4), since orbits only shrink in a subgroup. They
  need not transfer from bounds stated for $\mathrm{Sym}_n$ alone. Under that proviso Thm 68
  applies: the circuit is sensitive only to edges near $y$ or its antipode. Example: Pago's
  "halved hypercube" circuit (Pago23 p. 47: cut $H_n$ in the middle and use one half as the
  circuit, output gate $0^n$, input gates on the middle slice; not the halved cube graph of
  the literature). Translate it by $t_y$ with $|y|=n/2$: the output gate becomes $y$, the
  circuit's stabiliser is $\mathrm{Stab}(y)$, its $\mathrm{Sym}_n$-orbit is $\binom n{n/2}$,
  polynomial, and it is a translate of the orbit-one case. [Derived; checked against the
  statement of Thm 68 only; the first audit confirmed the step.]
- A root whose stabiliser has $\ge2$ parts of size $\ge\varepsilon n$ at every origin
  escapes the contradiction as stated: Cor 81 bounds the drop in the number of parts of
  size $\ge s$, and an input with two such parts may reach the root with no drop. This is
  the obstruction behind open question P1. Examples (table): a set of $\delta n$
  directions, a partition of the directions into $m\ge2$ linear blocks, a subcube of
  linear dimension and codimension. Escaping is cheap: a set of $\delta n$ directions has
  orbit $\binom n{\delta n}\approx N^{H(\delta)/2}$, below $N^c$ for every $c>0$ once
  $H(\delta)<2c$.
- Heuristic [unverified; it assumes that Cor 81, Lemma 84 and Thm 78 run with any even
  threshold $s$ and with a root of several large parts, which is open question P1]: with
  a threshold $s$ just above $\beta(H)n$, the root has at most one part of size $\ge s$
  (none, for $m\ge3$ equal blocks) and every
  input whose edge has more than $s$ ones and more than $s$ zeros has two. Then only edges
  with fewer than about $\beta n$ ones or zeros survive, about
  $2^{H(\beta)n+O(\log n)}$ of them. Thm 67 needs $\Omega(2^n/n^{1.5})$ sensitive edges,
  so it would need $H(\beta)\to1$, i.e. $\beta\to\frac12$. By Lemma 73 the orbit of such a
  root is at least the number of partitions of its shape, at least about
  $\binom n{\beta n}\approx N^{H(\beta)/2}$. On this heuristic, and only on it
  [unverified], a circuit of Thm 67 that escapes the method needs a root orbit of at least
  $N^{1/2-o(1)}$, attained by the two-halves stabiliser (case (ii) of DM96
  Thm 5.2B, p. 150).
- Supports, and Pago's belief B (rewritten in run 2). Pago23 p. 61 (TeX line 2755): support
  theorems "usually state that any gate in a highly symmetric circuit is supported by a
  constant number of elements of the permutation domain. For poly-size circuits with
  hypercube-symmetries, as we study here, we believe that a support theorem in that strong
  form does not hold." The text does not say which set is "the permutation domain". Two
  readings:
  (i) **Directions $[n]$.** Pago's circuits are symmetric under $\mathrm{Sym}_n$ acting on
  positions (p. 43), and his partitions are of $[n]$. In this reading the minimal support of
  $\mathrm{Sym}(A)\times\mathrm{Sym}(B)$ is $\min(|A|,|B|)$, so the examples of 3.2 have
  linear support at orbit $\le N^{1/2}$. But so does every input gate on a balanced edge at
  the origin $0^n$, already in the orbit-one setting of Thm 68. So in this reading B holds
  for trivial reasons, and my examples add only that no change of origin removes the
  linear support.
  (ii) **Vertices, the universe of $H_n$.** This is the sense of the support theorems the
  sentence cites (Anderson–Dawar, Dawar–Wilsenach: supports are elements of the universe of
  the input structure), and the sense of PagoDiss 4.4.1 (search record S3), where Pago calls
  the question for the hypercube automorphism group not clear. In this reading my examples
  are **not** witnesses: the stabiliser of a direction set $D$ has the 2-vertex support
  $\{0^n,1_D\}$ (its pointwise stabiliser is $\mathrm{Sym}(D)\times\mathrm{Sym}(D^c)$); a
  subcube through $y$ on $D$ has the support $\{y,y+1_D\}$; an ordered partition into $m$
  blocks has the support $\{0^n,1_{P_1},\dots,1_{P_{m-1}}\}$.
  Decision: the text does not settle the reading. Because reading (i) makes B immediate
  while Pago writes "we believe", and because reading (ii) matches the cited support
  theorems and PagoDiss 4.4.1, I take (ii) as the more likely intended sense, as my
  reading only. **I withdraw "a concrete witness for belief B".** Under (ii), B is open, and
  stated so by its author (S3).
  Scout's remark under (ii) [derived, by hand; unaudited]: the group-level analogue of the
  alternating counterexample of DW18 (text before Thm 4.4) exists. The groups
  $t_x\mathrm{Alt}_nt_x$ and $\widetilde S$ have index $2^{n+1}$ and $2^n$ (orbit
  $\le2N^{1/2}$) and no vertex support of size $k$ with $2^k<n$: for any $k$ vertices
  $s_1,\dots,s_k$ and $n>2^k$ two positions $i\ne j$ carry the same values in all $s_l$, so the
  pure transposition $(0,(i\,j))$ fixes all $s_l$, and it lies in neither group. As with
  $\mathrm{Alt}_n$ in DW18, whether such a group can be the stabiliser of a gate is a
  question about circuits, not settled here. Whether they are $(k,r)$-constructible in
  Rossman's sense I did not check.
- The twisted complement $\widetilde S$ gives $G_{0^n}=\mathrm{Alt}_n$: one large part, but
  not every $\pi$ extends. Whether Thm 68's proof runs with $\mathrm{Alt}_n$ in place of
  $\mathrm{Sym}_n$ was not checked [unverified]; $\mathrm{SP}_A$ and Lemma 79 are phrased
  with $\mathrm{Alt}_n$, which suggests it may.

**3.4 What remains between Parts 1 and 3.** For fixed $c<\frac12$ and large $n$, DM96
Thm 5.2B (read; capped form DDPS26 Thm A.1) forces, at every origin, one part of size $>n-r$ with
$r\approx H^{-1}(2c)n<n/2$, so $\beta(H)<H^{-1}(2c)$. The two-halves group is not a
possibility here: its index $\frac12\binom n{n/2}=N^{1/2-o(1)}$ exceeds $N^c$. So for
$c<\frac12$ the root's second part is bounded away from $n/2$, but it may still be linear:
a root can escape the contradiction as stated. Whether it then still fails the sensitivity
count rests on the **unverified heuristic** of 3.3. From $c\approx\frac12$ on, two parts of
size about $n/2$ are allowed; from $c\approx\frac12\log_23$, three parts of size $n/3$. No
source found that classifies the subgroups of index $2^{kn}$ beyond Lemma 74 and Thm 75
(search record S2 in Section 2.3).

## 4. Bearing on the open questions of Pago 2023 (sheet Section 7)

| Statement | P1 | P2 | P3 | P4 | P5 | P6 | P7 | B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DM96 Thms 5.2A, 5.2B (read): range $<\binom n{\lfloor n/2\rfloor}$ with cases (ii), (iii); quotations Q1 to Q6 compared in 1.1 | x | | | | x | x | | x |
| HS11 Lemma 3.13; Babai15 Thm 8.5.1 | | | | | x | | | |
| PagoDiss 4.4.1, Rossman10 (support property; open for $\mathrm{Aut}(Q_n)$) | x | | | | | | | x |
| ABO24 Section 3, Jackson03 (subgroups of $\mathbb Z_2\wr S_n$ projecting onto $S_n$) | x | | | | x | | | |
| AD14 Lemmas 18 to 20, Thm 21; ADO19 | | | | | x | | | x |
| DW18 Thm 4.4, 4.8; DW20 Thm 15; DW21 Thm 4.10 to 4.13 | | | | | x | | x | x |
| DDPS26 Thm 2.6, A.1 (superpolynomial orbits, matrix symmetry) | | | | | x | | x | x |
| Pago23 Lemma 74, Thm 75, appendix 10.4 | x | | | x | x | | | |
| Quantifier remarks (Cor 90; auditor point 3) | x | | | x | x | | | |
| 2.2 (c) to (e): origins, complements | x | | | | x | x | | |
| 3.1 item 4: shape of $\mathrm{SP}_A$ (derived) | x | | | x | x | | | |
| 3.3: translation reduction; escaping stabilisers (the $\beta$-heuristic unverified) | x | | | x | | x | | |
| 3.3: the two readings of "support" in B | | | | | | | | x |

Notes. P1 is the polynomial-orbit case itself; 3.3 says which polynomial orbits reduce to
orbit one by a translation and which do not. P5 asks for a finer description of
$\mathrm{SP}_A$ at index $2^{kn}$; 1.4 and 3.1 say what is known and what is not. P6
(tree-like circuits with orbit $>1$): a tree whose root stabiliser contains a vertex
stabiliser is covered by Thm 68 after translation. P7 names Dawar and Wilsenach; DW21 and
DDPS26 are the support theorems for weaker symmetry groups. B: whether the examples bear
on it depends on the reading of "support" (3.3); under the vertex reading B is open and
PagoDiss 4.4.1 says so. None of the statements bears on P2 or P3 (fan-in dimension, parents
per orbit).

## 5. Changes after the first audit

Audit: `ledger/2026-12-07-H-02-auditor-1.md`. Part and section numbers are unchanged; new
material was added inside existing sections, and Section 5 is new.

- D1: 1.1 rewritten. Five quotations (Q1 to Q5) reported as printed, with number, page and
  range; Q1, Q2 state only $k\le n/4$. Added HS11 (Q4) and Babai15 Thm 8.4.2 (Q5); Q5 as
  printed omits case (ii) and fails for $\mathrm{Sym}_5\wr\mathrm{Sym}_2$ (my check). Range
  restated; 1.4 table and Section 4 row corrected.
- D2: 1.3, Thm 85 item: Babai's p. 6 wording quoted exactly ("$\binom\Gamma t$ of
  $t$-tuples"); the $t$-subset reading is now marked as mine.
- D3: 1.2, DW21: the sentence is located in the paragraph after the proof of Thm 4.13, p. 15.
- D4: 1.2, Lemma 18: AD's words quoted; my repair marked as a scout's note.
- D5: 2.3 rewritten: places, all 13 queries, three findings S1 to S3. Opened ABO24, Jackson03,
  CSS20, Rossman10, PagoDiss 4.4.1 (read in full), Babai15 Section 8.4, HS11. "No source
  found" statements in 1.4, 3.1 item 4 and 3.4 now point to S2. ABO24 also sources parts of
  2.2 (b), (e).
- D6: pages corrected: Pago23 appendix pp. 71 to 79, Lemma 87 p. 72, Lemma 74 proof p. 78,
  Thm 75 proof pp. 78 to 79; AD14 Def 12 and Prop 14 p. 7, Lemmas 15, 17, 18 p. 8.
  arXiv 2005.11200 resolved (CSS20).
- D7: 3.3, belief B bullet rewritten: two readings, decision with reasons, the witness claim
  withdrawn; vertex supports of the examples given.
- D8: 3.1 items 2, 3 and 3.4: the two-halves case excluded for fixed $c<\frac12$; two linear
  parts at every $c>0$ stated consistently.
- D9: 3.1 item 4: the shape stated with explicit quantifiers ($\varepsilon$ depends on
  $\delta$), marked unverified.
- D10: 3.3 bullet 1: "halved hypercube" defined as Pago's circuit (p. 47), not the halved
  cube graph; the translated example made explicit.
- D11: the heuristic flagged in 3.2, 3.3, 3.4 and the Section 4 table; the root-part slip
  ("one part" for $m\ge3$ equal blocks) corrected to "at most one".

## 6. Changes after H-08

Source: `notes/h/H-08-dixon-mortimer-5-2.md` (Section 4, edits numbered there) and its audit
`ledger/2026-12-07-H-08-auditor-1.md` (pass, defects D1 to D4). DM96 Section 5.2 was read in
the owner's scan. Theorem 5.2B is a statement of the book without a proof in the book
(Exercise 5.2.7); no status here rests on more than that statement.

- Header: pointer to this section (added).
- Section 0, row DM96 (edit 1): file, resolution of the DOI, read depth; "Not read" removed.
- 1.1 heading (edit 2): "Theorems 5.2A and 5.2B"; "(not read)" removed.
- 1.1 first paragraph (edit 3, amended by D2): the book's statements of 5.2A and 5.2B; what the
  book proves and what it leaves to exercises.
- 1.1, one line after each of Q1 to Q5 (edit 4, Q2 line amended by D1): verdict against the
  book.
- 1.1, scout's remark on Q5 (edit 6): the omitted case is in the book; the second failure
  ($A_9$, $P\Gamma L_2(8)$), computed in the H-08 audit, log Part C.
- 1.1, new Q6, Harman and Kalinov (edit 5; the second audit's E4 for 1.1).
- 1.1, "What is known, by range" (edit 7, third bullet amended by D3): four bullets rewritten
  on the book (the second audit's E1); a closing bullet added on 5.2B being statement only.
- 1.1, scout's remark on Pago23 (edit 8): the range is read from the book, not from Q3, Q4.
- 1.3, "Pago23 cites" (edit 9): the book's notation, p. 13.
- 1.4, rows 1 to 3 (edit 10): sources now DM96 read; the setwise bound is in the book's (i)
  (half of the second audit's E2); uniqueness of $T$ stays with Babai15 Obs 8.4.1; the
  wreath-product identification marked derived.
- 3.1 item 2 (edit 11), 3.3 heuristic bullet (edit 12), 3.4 (edit 13): source pointers changed
  from "as quoted in Q3" to DM96 Thm 5.2B. The derived content of these items is unchanged.
- Section 4 table, first row (edit 14): DM96 read; Q1 to Q6.
- Not applied: edit 15 (Section 2.3 (d)), by the H-08 audit's D4: no full-text string search of
  the DM96 scan or of Harman–Kalinov was run, so the search record is not extended.
