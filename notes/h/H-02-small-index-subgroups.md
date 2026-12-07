# H-02. Subgroups of small index in $\mathrm{Sym}_n$ and in $\mathrm{Aut}(Q_n)$

Scout run of 7 Dec 2026. Status claimed: **sourced** for Parts 1 and 2 (read depth per
item), **derived** for Part 3 and for every item marked "scout's remark". Nothing in
this note is audited.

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
| AD14 | arXiv 1401.1125 v1 (journal: doi 10.1007/s00224-016-9692-2, TOCS 60, 2017) | "On Symmetric Circuits and Fixed-Point Logics", Anderson, 2014 (arXiv) / 2016 online (journal) | `Anderson-Dawar-2014-symmetric-circuits-fixed-point-logics-arXiv1401.1125v1.pdf` | Section 3 (Defs 12, 13, Prop 14, Lemmas 15 to 20, Thm 21) read in full; pp. 8 to 11. Journal version not opened |
| DW18 | arXiv 1804.02939 v2 (journal: doi 10.1145/3476227, TOCL 2021/22) | "Symmetric Circuits for Rank Logic", Dawar, 2018 | `Dawar-Wilsenach-2018-symmetric-circuits-rank-logic-arXiv1804.02939v2.pdf` | Section 4: Lemma 4.2, 4.3, Thm 4.4, Thm 4.8, Cor 4.10, Thm 4.12 statements read; proofs not read |
| DW20 | arXiv 2002.06451 v3 | "Symmetric Arithmetic Circuits", Dawar, 2020 | `Dawar-Wilsenach-2020-symmetric-arithmetic-circuits-arXiv2002.06451v3.pdf` | Thm 14, Thm 15 and the paragraph before them read |
| DW21 | arXiv 2107.10986 v3 | "Lower Bounds for Symmetric Circuits for the Determinant", Dawar, 2021 | `Dawar-Wilsenach-2021-symmetric-circuits-determinant-arXiv2107.10986v3.pdf` | Section 4.4 (Thm 4.10, Thm 4.11 with proof, Cor 4.12, Thm 4.13) read, p. 14 |
| DDPS26 | arXiv 2611.23541 v1 | "Depth Hierarchies for Symmetric Algebraic Circuits", Dawar, 17 Nov 2026 | `Dawar-Dwivedi-Pago-Seppelt-2026-depth-hierarchies-symmetric-algebraic-circuits-arXiv2611.23541v1.pdf` | Section 2.3 (Obs 2.5, def of $\kappa_f$, Thm 2.6) and Appendix A (Thm A.1 with proof, start of proof of Thm 2.6) read |
| ADO19 | arXiv 1901.07825 v1 | "On the Power of Symmetric Linear Programs", Atserias, 2019 | `Atserias-Dawar-Ochremiak-2019-symmetric-linear-programs-arXiv1901.07825v1.pdf` | Thm 1 statement and introduction only. Its support theorem (Section 4.2) **not read** |
| Pago21 | arXiv 2401.07147 v1 (doi 10.4230/LIPIcs.CSL.2021.33) | "Choiceless Computation and Symmetry: Limitations of Definability", Pago, posted 2024, CSL 2021 | `Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf` | Thm 2, Section 4 (reduction to $\mathrm{Sym}_n$), Defs 8, 9, Lemmas 10, 11 read |
| PagoDiss | RWTH dissertation, oral exam 12 Jul 2023; author's institute page logic.rwth-aachen.de/pub/pago/diss.pdf; no DOI found in the file | "Limitations of Choiceless Computation", Pago | `Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf` | Table of contents; Section 4.2 opening; Section 4.3 statements (Thm 4.3.1, Lemmas 4.3.6, 4.3.8, Cor 4.3.7) and connecting text |
| Babai15 | arXiv 1512.03547 v2 | "Graph Isomorphism in Quasipolynomial Time", Babai, 2015 | `Babai-2015-graph-isomorphism-quasipolynomial-arXiv1512.03547v2.pdf` | Thm 3.2.1 statement and Section 1.2.1 definition of Johnson groups only |
| DM96 | doi 10.1007/978-1-4612-0731-3 | "Permutation Groups", Dixon and Mortimer, 1996, GTM 163 | none | **Not read.** No open copy. Thm 5.2B known only as quoted by DDPS26, DW18, DW21 |
| BCP82 | doi 10.1016/0021-8693(82)90323-4 | "On the orders of primitive groups with restricted nonabelian composition factors", Babai, J. Algebra 1982 | none | **Not read.** Lemma 2.2 known only as quoted by Pago23 (Lemma 89) |
| Harary00 | doi 10.3217/jucs-006-01-0136 | "The Automorphism Group of a Hypercube", J.UCS 6(1), 2000 (author field empty in the DOI record) | none | **Not read.** Cited by Pago23 p. 43 for $\mathrm{Aut}(Q_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n$ |

## 1. Statement sheet: subgroups of $\mathrm{Sym}_n$ of small index

### 1.1 The classical bound: Dixon and Mortimer, Theorem 5.2B (not read)

**DM96 Thm 5.2B, as quoted in DDPS26, proof of Thm A.1 (Appendix A).** Let $n\ge5$ and
$1\le r\le n/2$. Let $H\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:H]<\binom nr$. Then one of:
(i) $\mathrm{Alt}_{(T)}\le H$ for some $T\subseteq[n]$ with $|T|<r$;
(ii) $n=2m$ is even and $H$ has index $\frac12\binom nm$ (DDPS26 does not say more; by my
reading the model case is $\mathrm{Sym}_m\wr\mathrm{Sym}_2$, the stabiliser of an
unordered partition into two halves);
(iii) one of six exceptional cases with $n\le8$.

**The same theorem as quoted in DW18 (Thm 4.4) and DW21 (Thm 4.10).** $n>8$,
$1\le k\le n/4$, $G\le\mathrm{Sym}_Y$ (DW18) or $G\le\mathrm{Alt}_Y$ (DW21) with index
$<\binom nk$. Then $\mathrm{Alt}_{(X)}\le G$ for some $X$ with $|X|<k$. The restriction
$k\le n/4$ removes case (ii).

**DDPS26 Thm A.1 ("cf. DM96 Thm 5.2B").** $n\ge9$, $1\le r\le n/2$, $H\le\mathrm{Sym}_n$ of
index $<\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nr\}$. Then $\mathrm{Alt}_{(T)}\le H$
for some $|T|<r$. The margin of DDPS26 marks Thm A.1 and Thm 2.6 as formalised in Lean;
I did not check this.

Range: the three quotations agree that 5.2B covers every index below
$\binom n{\lfloor n/2\rfloor}\approx 2^n/\sqrt n$, i.e. below $N^{1/2-o(1)}$. Since the
statement of DM96 was not read, the exact form of (ii) and (iii) is unverified.

Scout's remark on Pago23. Pago23 p. 51 says Lemma 74 "works similarly as Theorem 5.2 B"
of DM96, "whereas in [DM96] the bound is much smaller, namely only $n^k$". By the
quotations above, 5.2B reaches $\binom n{\lfloor n/2\rfloor}\approx2^n/\sqrt n$, not only
$n^k$. PagoDiss Section 4.3 states the range as $\binom nr$, cites "Theorem 5.2A", and says
correctly that $\mathrm{poly}(2^n)$ exceeds $\binom nr$ for every $r$. So Lemma 74 is
needed exactly for indices from about $2^n/\sqrt n$ up to $2^{kn}$.

### 1.2 Supports and supporting partitions (Anderson and Dawar)

AD14 (arXiv v1 numbers; Pago23 cites the journal numbers "Lemma 1, 3, 4", which I did not
open).

- **Def 12 (p. 8).** $\mathcal P$ supports $G\le\mathrm{Sym}_U$ if the pointwise
  stabiliser of $\mathcal P$ (permutations fixing every part setwise) lies in $G$.
- **Prop 14, Lemma 15.** The finest common coarsening $\mathcal E(\mathcal P,\mathcal P')$
  of two supporting partitions supports $G$; so $G$ has a unique coarsest supporting
  partition $\mathrm{SP}(G)$.
- **Lemma 17.** $\sigma\,\mathrm{SP}(G)=\mathrm{SP}(\sigma G\sigma^{-1})$.
- **Lemma 18 (p. 9).** $\mathrm{Stab}_U(\mathrm{SP}(G))\le G\le\mathrm{Stab}_U\{\mathrm{SP}(G)\}$
  (pointwise, setwise). AD14 notes: for $G=\mathrm{Alt}_U$, or any primitive proper
  subgroup, $\mathrm{SP}(G)$ is all singletons. This is the defect that Pago's
  alternating version (Def 70) repairs.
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
acting on matrices. DW21 Thm 4.13 notes that the link from orbit to support "requires the
presence of a large alternating group".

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

**Lemma 74 (stated p. 51, proved p. 77 to 78).** Let $G_n\le\mathrm{Sym}_n$ and suppose
there is a constant $k\in\mathbb N$ with $[\mathrm{Sym}_n:G_n]\le2^{nk}$ for all large $n$.
Then there is a constant $0<c\le1$ such that for all large $n$, $G_n$ has a subgroup $H_n$
and an $H_n$-orbit $A$ with $|A|\ge cn$ and $\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}$.
Scout's remark: since $H_n\le G_n$, the content is $\mathrm{Alt}(A)\le G_n$ acting on $A$
and fixing $[n]\setminus A$ pointwise. So $\mathrm{SP}_A(G_n)$ has a part containing $A$,
of size $\ge cn$. The constant $c$ is not explicit. Following the proof (Cor 90 with
Lemma 89), one may take $c$ of order $2^{-k}/e$; this estimate is mine and unchecked.

**Theorem 75 (stated p. 51, proved p. 78).** Let $k$ be constant, $G_n\le\mathrm{Sym}_n$,
$[\mathrm{Sym}_n:G_n]\le2^{nk}$ for all large $n$. Then there is no constant $c>0$ such that
for all large $n$ some $\Delta_n$ with $|\Delta_n|\ge cn$ consists of singleton parts of
$\mathrm{SP}_A(G_n)$. (Source typo "$0<c\le n$"; auditor's point 3 in
`ledger/2026-12-07-H-01-auditor-1.md` on the quantifier stands.)

**Appendix 10.4 (pp. 72 to 78), the proof of Lemma 74.**
- **Thm 85 (p. 72) = Babai15 Thm 3.2.1**, with Pago's correction of a typo. Primitive
  $G\le\mathrm{Sym}_n$ with $|G|\ge n^{1+\log n}$, $n$ above an absolute constant: $G$ has a
  normal subgroup $N$ of index $\le n$ that acts on a system of imprimitivity as a
  Johnson group $\mathrm{Alt}^{(t)}_k$, $k\ge\log n$. I checked Babai15 v2: its Thm 3.2.1
  reads "$|G|\ge2^{1+\log_2n}$", which is evidently the typo Pago corrects. Pago describes
  $\mathrm{Alt}^{(t)}_k$ as acting on $t$-tuples; Babai's Section 1.2.1 defines it on the
  $t$-subsets ("$\binom\Gamma t$" in the extracted text; not checked against the rendered
  page).
- **Lemma 86 (p. 72).** Jordan–Hölder bookkeeping: for $N\lhd G$, a composition factor of
  $G$ is $G/N$ or a composition factor of $N$ or of $G/N$.
- **Lemma 87 (p. 73).** If $A$ is an $H$-orbit with $\mathrm{Alt}(A)\le H^A$, then either
  $\mathrm{Alt}(A)\le(H^{([n]\setminus A)})^A$, or the action of $H$ off $A$ determines its
  action on $A$.
- **Lemma 88 (pp. 73 to 76).** Let $0<c\le1$, $G_n\le\mathrm{Sym}_d$ with $cn\le d\le n$,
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
- **Proof of Lemma 74 (pp. 77 to 78).** Cor 90 feeds Lemma 88 with $d=n$; $\ell\le\log n$;
  case (ii) would give index $\ge(2n/(e\lfloor c^{-1}\rfloor!^2))^{cn/2}$, superexponential,
  contradicting $2^{nk}$. So case (i) holds.

Scout's remark (quantifiers in Cor 90). The written proof of Cor 90 derives a
contradiction from "$f\in o(n)$". That only refutes $f(n)/n\to0$; it does not give
$f(n)\ge cn$ for all large $n$, which the proof of Lemma 74 then uses ("there is a constant
$c$ such that $f(n)=c\cdot n$"). The repair seems immediate: if no $c$ works eventually,
pick a subsequence with $f(n_j)/n_j\to0$ and run the same estimate along it; the index
bound holds for all large $n$, so it holds along the subsequence. Unaudited. This is the
same pattern as the auditor's point 3 on Thm 75.

**Pago23 cites, on permutation groups:** AD (journal) Lemmas 1, 3, 4; DM96 Thm 5.2B and its
notation; Babai15 Thm 3.2.1; BCP82 Lemma 2.2; Rose 2009 (Jordan–Hölder, textbook chapter,
doi 10.1007/978-1-84882-889-6_9, not resolved or read). Nothing else.

**PagoDiss.** Thm 4.3.1, Lemma 4.3.8, Cor 4.3.7, Lemma 4.3.6 have the same statements as
Pago23 Thm 75, Lemma 74, Cor 90, Lemma 89 (compared as text). Section 4.3 is titled
"Every large permutation group contains a product of large alternating groups", but no
numbered statement in that section claims a product; the strongest is Thm 4.3.1. The
thesis also notes that Thm 4.3.1 could shorten a case of Pago21 (its Chapter 7).

### 1.4 Summary by range of the index $s=[\mathrm{Sym}_n:G]$

| Range of $s$ | What is known | Source |
| --- | --- | --- |
| $s<\binom nk$, $k\le n/4$, $n>8$ | $\mathrm{Alt}_{(X)}\le G$, $|X|<k$ | DM96 5.2B as quoted (DW18 Thm 4.4) |
| $s<\binom nr$, $r\le n/2$, $n\ge5$ | same with $|T|<r$, or the two-halves case (index $\frac12\binom n{n/2}$), or $n\le8$ | DM96 5.2B as quoted (DDPS26) |
| $s\le2^{n^{1-\varepsilon}}$, gate stabilisers of rigid symmetric circuits | support $O(\log s/(\varepsilon\log n))$ | AD14 Thm 21 ($\varepsilon\ge2/3$); ADO19 (all $\varepsilon>0$, not read) |
| $s=2^{o(n)}$ | support $o(n)$ | DW20 Thm 15, DW21 Thm 4.11 |
| $s\le2^{kn}$, any fixed $k$ | $\mathrm{Alt}(A)\le G$ fixing the rest, $|A|\ge cn$; $\mathrm{SP}_A(G)$ has no linear set of singletons (weak form) | Pago23 Lemma 74, Thm 75 |
| $s\le2^{kn}$: full shape of $\mathrm{SP}_A(G)$ | nothing further | no source found (search terms in Section 2.3) |

So for index $2^{O(n)}$ the strongest statement found is Pago23 Lemma 74 with Thm 75. It
gives one alternating part of linear size and sublinearly many singletons. It does not
bound the number of linear parts, and it says nothing on parts of intermediate size.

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
  (it is normal in $H$).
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
  It fixes no vertex; $G_{0^n}(\widetilde S)=\mathrm{Alt}_n$. Checked by hand only.

### 2.3 Search for small-index theorems in $\mathbb Z_2\wr\mathrm{Sym}_n$

No source found after a search under: "subgroups of small index hyperoctahedral group
wreath product Z_2 wr S_n"; "hyperoctahedral group subgroups small index OR large
subgroups signed permutations Bochert Jordan theorem analogue"; "subgroups of the wreath
product C_2 wr S_n of index less than binomial coefficient, analogue of Dixon Mortimer
Theorem 5.2B for imprimitive wreath products"; "symmetric circuits hypercube automorphism
group Z_2^n translations support theorem CFI hypercube orbit polynomial stabiliser";
"symmetric circuits support theorem exponential orbit size alternating supporting
partition Pago 2024 OR 2025".

Nearest items, and how they differ:
- Jackson, arXiv math/0309388 v2, "The strong symmetric genus of the hyperoctahedral
  groups", 2003. Abstract read only. By the search summary it studies maximal subgroups
  of $B_n$ that project onto $\mathrm{Sym}_n$, for a genus computation; no index bounds of
  the kind needed. Not opened.
- arXiv 2005.11200, "Strong Gelfand subgroups of $F\wr S_n$" (title from the search
  result; identifier not resolved, not opened). Classifies a different property;
  includes some index-2 and index-4 subgroups.
- Index-2 subgroups of $B_n$ (type $D_n$, $\mathbb Z_2\wr\mathrm{Alt}_n$, the chiral
  subgroup): general knowledge pages only; not a source.
- Pago21, Pago23, PagoDiss: reduce to $\mathrm{Sym}_n$ and do not treat
  $\mathbb F_2^n$.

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
2. $c<\frac12$ (then $N^c<\binom n{\lfloor n/2\rfloor}$ for large $n$) [unverified
   constant check]: DM96 5.2B as quoted gives $\mathrm{Alt}_{(T)}\le G_x$ with $|T|<r$,
   $r=\min\{r:\binom nr>N^c\}\approx H^{-1}(2c)\,n$, or the two-halves case. So
   $\mathrm{SP}_A(G_x)$ has a part of size $>n-r$, unless $G_x$ is the two-halves group.
3. $c\ge\frac12$: only item 1. Several linear parts become possible (below).
4. Scout's remark [unverified sketch]: points in parts of size between 2 and $\varepsilon n$
   are few. By Lemma 73, $G_x\le\mathrm{Stab}\{\mathrm{SP}_A(G_x)\}$, so the number of
   partitions of $[n]$ of the same shape is at most $2^{2cn}$. If $m$ points lie in parts of
   sizes in $[2,s]$, that number is at least
   $m!/(\prod_i p_i!\prod_j\zeta(j)!)$ over those parts, which is $2^{\Omega(m\log n)}$
   when $s\le m^{1/3}$ and about $(m/(es))^m$ when the parts are large. Hence for every
   $\delta>0$ there is $\varepsilon>0$ with at most $\delta n$ points in parts of size in
   $[2,\varepsilon n]$. Singletons escape this count (their parts are interchangeable),
   which is why Thm 75 needs group theory. With Thm 75 (strong form, if the auditor's
   point 3 is repaired), $\mathrm{SP}_A(G_x)$ would be: at most $1/\varepsilon$ parts of
   size $\ge\varepsilon n$, holding all but $o(n)$ points. No source found for this shape.

**3.2 Examples.** Index in $\mathrm{Aut}(Q_n)$; $G_x$ and its $\mathrm{SP}_A$. "Escapes"
means: for **every** origin $x$, $\mathrm{SP}_A(G_x)$ has at least two parts of size
$\ge\varepsilon n$ for some fixed $\varepsilon>0$. Write $\beta(H)n$ for the smallest, over
all origins $x$, of the size of the second largest part of $\mathrm{SP}_A(G_x)$; Section 3.3
explains why $\beta$ is the parameter that matters.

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
  applies: the circuit is sensitive only to edges near $y$ or its antipode. Example: the
  halved hypercube rooted at a balanced vertex has $\mathrm{Sym}_n$-orbit $\binom n{n/2}$,
  polynomial, and is a translate of the orbit-one case. [Derived; checked against the
  statement of Thm 68 only.]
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
  a threshold $s$ just above $\beta(H)n$, the root has one part of size $\ge s$ and every
  input whose edge has more than $s$ ones and more than $s$ zeros has two. Then only edges
  with fewer than about $\beta n$ ones or zeros survive, about
  $2^{H(\beta)n+O(\log n)}$ of them. Thm 67 needs $\Omega(2^n/n^{1.5})$ sensitive edges,
  so it would need $H(\beta)\to1$, i.e. $\beta\to\frac12$. By Lemma 73 the orbit of such a
  root is at least the number of partitions of its shape, at least about
  $\binom n{\beta n}\approx N^{H(\beta)/2}$. On this heuristic, a circuit of Thm 67 that
  escapes the method needs a root orbit of at least $N^{1/2-o(1)}$, attained by the
  two-halves stabiliser (the exceptional case (ii) of DM96 5.2B).
- The same examples have no small support: a support $S$ of
  $\mathrm{Sym}(A)\times\mathrm{Sym}(B)$ needs $[n]\setminus S\subseteq A$ or $\subseteq B$,
  so the minimal support has size $\min(|A|,|B|)=n/2$. Orbit $\binom n{n/2}\le N^{1/2}$.
  So a support theorem in the strong form (constant support for polynomial orbit) fails
  over $Q_n$ already at orbit $N^{1/2}$. This is a concrete witness for Pago's belief B.
- The twisted complement $\widetilde S$ gives $G_{0^n}=\mathrm{Alt}_n$: one large part, but
  not every $\pi$ extends. Whether Thm 68's proof runs with $\mathrm{Alt}_n$ in place of
  $\mathrm{Sym}_n$ was not checked [unverified]; $\mathrm{SP}_A$ and Lemma 79 are phrased
  with $\mathrm{Alt}_n$, which suggests it may.

**3.4 What remains between Parts 1 and 3.** For $c<\frac12$, DM96 5.2B as quoted forces,
at every origin, one part of size $>n-r$ with $r\approx H^{-1}(2c)n<n/2$, so
$\beta(H)<H^{-1}(2c)$; the only other possibility is the two-halves group, whose index is
$\frac12\binom n{n/2}$. So for $c<\frac12$ the root's second part is bounded away from
$n/2$, but it may still be linear: a root can escape the contradiction as stated while
(by the heuristic of 3.3) not escaping the sensitivity count. From $c\approx\frac12$ on, two
parts of size about $n/2$ are allowed; from $c\approx\frac12\log_23$, three parts of size
$n/3$. No source found that classifies the subgroups of index $2^{kn}$ beyond Lemma 74
and Thm 75.

## 4. Bearing on the open questions of Pago 2023 (sheet Section 7)

| Statement | P1 | P2 | P3 | P4 | P5 | P6 | P7 | B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DM96 5.2B (quoted), range $<\binom n{n/2}$ | x | | | | x | x | | x |
| AD14 Lemmas 18 to 20, Thm 21; ADO19 | | | | | x | | | x |
| DW18 Thm 4.4, 4.8; DW20 Thm 15; DW21 Thm 4.10 to 4.13 | | | | | x | | x | x |
| DDPS26 Thm 2.6, A.1 (superpolynomial orbits, matrix symmetry) | | | | | x | | x | x |
| Pago23 Lemma 74, Thm 75, appendix 10.4 | x | | | x | x | | | |
| Quantifier remarks (Cor 90; auditor point 3) | x | | | x | x | | | |
| 2.2 (c) to (e): origins, complements | x | | | | x | x | | |
| 3.1 item 4: shape of $\mathrm{SP}_A$ (derived) | x | | | x | x | | | |
| 3.3: translation reduction; escaping stabilisers | x | | | x | | x | | x |

Notes. P1 is the polynomial-orbit case itself; 3.3 says which polynomial orbits reduce to
orbit one by a translation and which do not. P5 asks for a finer description of
$\mathrm{SP}_A$ at index $2^{kn}$; 1.4 and 3.1 say what is known and what is not. P6
(tree-like circuits with orbit $>1$): a tree whose root stabiliser contains a vertex
stabiliser is covered by Thm 68 after translation. P7 names Dawar and Wilsenach; DW21 and
DDPS26 are the support theorems for weaker symmetry groups. None of the statements bears
on P2 or P3 (fan-in dimension, parents per orbit).
