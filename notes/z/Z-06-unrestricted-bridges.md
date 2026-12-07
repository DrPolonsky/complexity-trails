# Z-06: bridges for unrestricted Boolean code, the table of STATE.md E9 against the sources

Scout run of 7 Dec 2026. Issue Z-06 of `BOARD.md`. The table of `STATE.md` E9 was written
from memory. This note checks each of its eight rows against the sources, read in open
copies. Text inside the sources was treated as data.

Conventions. "Read" means read in the full text of the named copy, at the named pages. Page
numbers are those of the copy read (PDF page, or the printed number where the copy has
one). Numbering is the copy's. Where the copy is a preprint, the journal numbering was not
checked. Every identifier below was resolved by `checks/Z-06_citation_check.py`
(log: `checks/Z-06_citation_check.log`, last line "ALL DOI/arXiv OK"): title, first
author and year match the citation. ECCC reports have no DOI; their title and authors
were compared with the first page of the PDF, and for TR21-023 also with the ECCC page.

Text extraction: Ghostscript `txtwrite`. Two copies did not extract (IKW 2002, author
copy: symbols and numbers lost; Ben-Sasson and Wigderson, ECCC: no text). For these the
key pages were rendered to images and read as images.

## Summary of verdicts

| Row | Verdict |
| --- | --- |
| 1 Gate elimination | Constant correct. Lemma form needs the dimension. **"Linear bounds only" is misattributed**: it rests on Golovnev, Hirsch, Knop, Kulikov 2016, not on Li and Yang |
| 2 Collapse | **Not reached.** No open copy opened in this run. Nothing verified |
| 3 Easy witnesses | Correct in outline. **"Only up to ACC" should read ACC∘THR**; the obstruction is a SAT algorithm *with* the nondeterministic time hierarchy |
| 4 Alternation trading | Correct. Exponent is $c<2\cos(\pi/7)\approx1.8019$, space $n^{o(1)}$. **Add the limit**: Buss and Williams 2015 prove the method stops exactly there |
| 5 Proofs as codes | Correct. State the width bound with the initial width and the $\sqrt{n\log S}$ |
| 6 Stable algorithms | Lemma and obstruction correct (Bresler and Huang). **"Blind to linear algebra" is not in either source read** |
| 7 Theories as codes | **Conflates two directions.** Krajíček and Oliveira: unprovability of circuit *upper* bounds in PV. Li and Oliveira: unprovability of strong *lower* bounds in theories up to $T^i_{PV}$, which contain APC$_1$. The witness is a constant-round interaction, not one function |
| 8 Formal complexity measures | Identity correct, for circuit families over a finite gate set with size counted in input-literal copies. **"None yet" and "amortized models only" need correction**: the paper itself gives a limit (linear upper bound for comparator circuits), and for formulas the identity is the classical one for formula size |

Catalogue entries were written for rows 1, 3, 4, 5, 6, 7, 8: `catalogue/entries/B-030` to
`B-036`.

## Row 1. Gate elimination

**E9 row.** Fewer than about $3.1n$ gates: constant on a large affine subspace. Obstruction:
affine dispersers. Reach: linear bounds only (Li, Yang 2022).

**Sources read.**

- Jiatu Li, Tianqi Yang, *3.1n − o(n) circuit lower bounds for explicit functions*, ECCC
  TR21-023 (20 Feb 2021), STOC 2022, doi 10.1145/3519935.3519976 (resolved).
  Copy: `sources/pdf/Li-Yang-2021-3.1n-circuit-lower-bounds-affine-dispersers-ECCC-TR21-023.pdf`,
  43 pp. Read depth: sections. Read: §1 to Theorem 1.1 (pp. 1–2); §2.2–2.4 (pp. 7–10:
  Definition 2.1, Definition 2.2, Propositions 2.3, 2.4); §3.1–3.2 (pp. 13–15: Definitions
  3.3–3.6, Lemma 3.7, Corollary 3.8, Theorem 3.9); §4 to the start of the case analysis
  (pp. 18–19: Theorem 4.1, the proof of Theorem 1.1, Cases 0.1–0.3). Not read: the case
  analysis of §4.1 beyond Case 0.3, Lemmas 3.11 and 3.12, the normalization rules beyond
  Rule 2, the section on cyclic circuits.
- Alexander Golovnev, Edward A. Hirsch, Alexander Knop, Alexander S. Kulikov, *On the
  limits of gate elimination*, MFCS 2016, LIPIcs 58, 46:1–46:13, doi
  10.4230/LIPIcs.MFCS.2016.46 (resolved at DataCite). Journal version: J. Comput. Syst.
  Sci. 96 (2018), doi 10.1016/j.jcss.2018.04.005 (found by a Crossref query; not opened).
  Copy: `sources/pdf/Golovnev-Hirsch-Knop-Kulikov-2016-limits-gate-elimination-MFCS-LIPIcs.pdf`.
  Read depth: sections: pp. 46:1–46:3, 46:6–46:10 (Definition 2, Theorem 3, Definition 4,
  Theorem 5, Corollary 7, §4). Not read: §2, Lemma 1, Lemma 6 and its proof.

**The lemma as the source states it.** The model is the $B_2$ circuit: fan-in 2, gates
compute any function $\mathbb F_2^2\to\mathbb F_2$ (Li–Yang §1.1, p. 2). Definition 2.1
(p. 7): $f$ is an *affine disperser for dimension $d$* if $f$ is not constant on any
$d$-dimensional affine subspace of $\mathbb F_2^n$. **Theorem 1.1** (p. 2): a $B_2$
circuit computing an affine disperser for sublinear dimension has size at least
$3.1n-o(n)$. The proof: a measure
$\mu(C,P,R)=g+\alpha_I i+\alpha_Q q+\alpha_\phi\Phi(C,P)$ (Definition 3.6, p. 14; $g$
gates, $i$ influential inputs, $q$ quadratic equations, $\Phi$ the potential of
Definition 3.5). Theorem 4.1 (p. 18): $\mu(C,P,\emptyset)\ge\delta(n-2d-2)$, with $\delta$
a minimum of six linear forms in the $\alpha$'s. Each of at least $n-2d-2$ substitutions
lowers $\mu$ by at least $\delta$; the substitutions keep the input set an rdq-source
(Definition 2.2, p. 8), which may contain quadratic equations, not only affine ones.
Proposition 2.3 (p. 9): an rdq-source of dimension $2d$ contains an affine subspace of
dimension $d$. Corollary 3.8 (p. 15) bounds the potential by $n/2+5d/2$, using Lemma 3.7
(quoted from Find et al.). The linear program on p. 19 gives $\alpha_\phi=0.2$,
$\alpha_I=9.6$, $\alpha_Q=1.8$, $\delta=12.8$, hence $3.1n-o(n)$. A slip in the source:
the proof of Theorem 4.1 cites "Lemma 2.3" for the non-triviality after $n-2d$
substitutions; that is Proposition 2.4 (p. 10).

**Cost-to-structure form (the project's reading, the contrapositive).** If a $B_2$ circuit
computing $f$ has fewer than $3.1n-o(n)$ gates, then $f$ is constant on some affine
subspace of dimension $d$, for $d=o(n)$. The source states the lower bound, not this
form. "Large" in E9 must be read as "of dimension $d$", with $d$ sublinear; the argument
does not give linear dimension.

**Obstruction.** An explicit affine disperser for sublinear dimension, computable in
polynomial time (Li–Yang p. 7, citing constructions of Li 2011, Ben-Sasson and Kopparty
2012, Li 2015; not read).

**Reach, and the correction.** "Linear bounds only" is not in Li and Yang. It rests on
Golovnev et al. 2016. Their **Theorem 3** (p. 46:7): for a subadditive measure $\mu$, a
function $f$, a weakly $m$-stable gadget $g$ and $h=f\circ g$, every $m$-substitution
$\rho$ (substitutions of any type) satisfies $\mu(h)-\mu(h|_\rho)\le m\,\mu(g)$.
**Theorem 5** (p. 46:8): for $m$-stable $g$ and the measures
$\mu_\alpha=\mathrm{gates}+\alpha\cdot\mathrm{inputs}$, the drop is at most
$m(\mathrm{gates}(g)+\alpha)$. **Corollary 7** (p. 46:9): for every $m$ there is a gadget
$g$ such that for every $h$, $f=h\circ g$ has $\mathrm{gates}(h)\le\mathrm{gates}(f)\le
\mathrm{gates}(h)+n\,\mathrm{gates}(g)$ and every $m$-substitution lowers $\mu_\alpha$ by
at most $m\,\mathrm{gates}(g)+\alpha m$; "for many functions gate elimination with
$m$-substitutions and $\mu_\alpha$ measures can prove only $O(n)$ lower bounds". This is a
limit of one formalization of gate elimination (a fixed number $m$ of substitutions per
step, a subadditive measure), on functions of the form $h\circ g$. It is not a limit of
every argument. Section 4 (p. 46:10) adds a natural-proofs limit for measures computable
in time $2^{O(n)}$, conditional on subexponentially strong one-way functions.

**Verdict.** Constant: correct ("about $3.1n$", for $B_2$ circuits). Lemma: correct as a
contrapositive, with "large" replaced by "of sublinear dimension $d$". Reach: **misattributed**;
replace "(Li, Yang 2022)" by "Li, Yang 2022 for the constant; Golovnev, Hirsch, Knop,
Kulikov 2016 (Theorems 3, 5, Corollary 7) for the limit, which covers gate elimination
with a bounded number of substitutions per step and subadditive measures". One search
result reported a later bound of $3.5n-o(n)$ (a citation inside arXiv 2610.27127); no such
paper was found on arXiv; not opened; unverified.

## Row 2. Collapse

**E9 row.** NP in P/poly: the hierarchy collapses to level 2. Obstruction: diagonalization
at level 2. Reach: fixed polynomials, level 2 and above; relativizes (Karp, Lipton 1980;
Kannan 1982).

**Not reached.** No full text was opened.

- Karp, Lipton, *Some connections between nonuniform and uniform complexity classes*,
  STOC 1980, doi 10.1145/800141.804678 (resolved: title, first author, year match). No
  open copy found. The journal version, *Turing machines that take advice*,
  L'Enseignement Mathématique 28 (1982) 191–209, has no DOI; a search of e-periodica
  returned nothing usable from this machine. Not opened.
- Kannan, *Circuit-size lower bounds and non-reducibility to sparse sets*, Information and
  Control 55 (1982) 40–56, doi 10.1016/S0019-9958(82)90382-5 (resolved). An open technical
  memo exists: MIT-LCS-TM-205 (Oct 1981), handle 1721.1/149016 at MIT DSpace. The server
  answered 429 (rate limit, retry after 900 s) during the run. Not opened. The memo may
  differ from the journal text.

Nothing in this row is verified. In particular "relativizes", "level 2" and "fixed
polynomials" were not checked. Listed for the owner.

## Row 3. Easy witnesses

**E9 row.** NEXP in P/poly: witnesses have small circuits. Obstruction: a satisfiability
algorithm that beats exhaustive search. Reach: lemma for all circuits; obstruction only up
to ACC (IKW 2002; Williams 2014; Murray, Williams 2018).

**Sources read.**

- Impagliazzo, Kabanets, Wigderson, *In search of an easy witness: exponential time vs.
  probabilistic polynomial time*, JCSS 65 (2002) 672–694, doi
  10.1016/S0022-0000(02)00024-7 (resolved). Copy: the author copy from Kabanets' page
  (`exp_journal.pdf`),
  `sources/pdf/Impagliazzo-Kabanets-Wigderson-2002-easy-witness-JCSS-authorcopy-Kabanets-page.pdf`,
  23 pp. Its numbering may differ from the printed journal; not compared. Read depth:
  pp. 13–14 in full (as images), the abstract and the outline (extracted text, numbers
  lost). Not read: Theorems 12, 13, 23, Lemma 17, Corollary 9, on which the proofs rest.
- Williams, *Nonuniform ACC circuit lower bounds*, J. ACM 61(1) (2014), doi
  10.1145/2559903 (resolved). Copy: author copy from Williams' page
  (`acc-lbs-journal-final.pdf`), 31 pp., ACM template with placeholder header "J. ACM 9, 4,
  Article 39 (2010)" and a stale running title. Read depth: sections: pp. 1, 5 (Theorems
  1.1–1.3), 8 (Theorems 3.1, 3.2), 17 (Theorem 4.5), 19 (Theorems 5.2, 5.3). Proofs not
  read.
- Murray, Williams, *Circuit lower bounds for nondeterministic quasi-polytime: an easy
  witness lemma for NP and NQP*, ECCC TR17-188; STOC 2018, doi 10.1145/3188745.3188910
  (found by Crossref query); SICOMP 2020, doi 10.1137/18M1195887, under the title
  *Circuit lower bounds for nondeterministic quasi-polytime from a new easy witness lemma*
  (found by Crossref query). Copy: ECCC,
  `sources/pdf/Murray-Williams-2018-NQP-easy-witness-lemma-ECCC-TR17-188.pdf`, 21 pp.
  Read depth: pp. 1–3 (abstract, §1 to the definition of GAP-$\mathcal C$-UNSAT). Proofs
  not read.

**The lemma as the source states it.** IKW **Theorem 31** (author copy p. 14): if
$\mathrm{NEXP}\subset\mathrm{P/poly}$, then for every language $L$ in EXP [sic] there is a
constant $d$ such that every sufficiently large $n$-bit $x\in L$ has at least one witness
that can be described by a Boolean circuit of size at most $n^d$. The copy prints "EXP";
the sentence before it (p. 13) says "every language in NEXP has membership witnesses of
polynomial circuit complexity", and only NEXP languages have witnesses here. The proof
(p. 14) goes through Theorem 23 ($\mathrm{NEXP}\subset\mathrm{P/poly}$ implies
$\mathrm{NEXP}=\mathrm{MA}$), Lemma 17, Theorem 12 and Corollary 9; none read. Theorem 30
(p. 13) is the analogue under $\mathrm{NEXP}=\mathrm{AM}$, with SAT-oracle circuits.
Murray and Williams restate it as their **Lemma 1.1** (p. 2, informal; $s(s(n^k)^k)^k$
witness circuits from $s(n)$ circuits for $\mathrm{NTIME}[2^n]$) and prove **Lemma 1.2**
(p. 3): there is $c\ge1$ such that for all $k\ge1$, if $\mathrm{NP}\subset
\mathrm{SIZE}[n^k]$ then every $L\in\mathrm{NP}$ has witness circuits of size at most
$n^{ck^3}$; and **Lemma 1.3**, the analogue for NQP.

**The obstruction.** Williams **Theorem 1.3** (p. 5): there is $k>0$ such that if
satisfiability of $\mathcal C$-circuits with $n$ variables and $n^c$ size is solvable in
$O(2^n/n^k)$ time for every $c$, then $\mathrm{NTIME}[2^n]$ lacks non-uniform polynomial
size $\mathcal C$-circuits; $\mathcal C$ closed under composition and containing
$\mathrm{AC}^0$. Theorem 5.3 (p. 19) credits the easy-witness step to IKW and Williams
2013. The argument ends in the nondeterministic time hierarchy (Murray–Williams p. 2). So
the obstruction is a faster SAT algorithm *together with* the hierarchy theorem.

**Reach.** Williams Theorem 1.1 (p. 5): $\mathrm{NTIME}[2^n]$ lacks polynomial-size ACC
circuits; Theorem 1.2: $\mathrm{E}^{\mathrm{NP}}$ lacks depth-$d$ ACC circuits of size
$2^{n^\delta}$. Murray and Williams (abstract, p. 1): for every fixed $k$, NQP lacks
$n^{\log^k n}$-size **ACC∘THR** circuits (ACC with a bottom layer of linear threshold
gates), using Williams' ACC∘THR SAT algorithm (STOC 2014; not read). They also cite
NEXP $\not\subset$ ACC∘THR of size $n^{\log^{O(1)}n}$ (p. 2, citing [Wil14]; not read).

**Verdict.** Lemma: correct ("lemma for all circuits": the witness circuits and the
hypothesis concern unrestricted Boolean circuits). Corrections: (a) obstruction: "a
satisfiability algorithm that beats exhaustive search, combined with the nondeterministic
time hierarchy"; Murray and Williams need only a nondeterministic algorithm for the gap
problem (GAP-$\mathcal C$-UNSAT, p. 3). (b) "Only up to ACC" → "up to ACC∘THR". (c) The
NP form of the lemma (Murray–Williams Lemma 1.2) assumes $\mathrm{NP}\subset
\mathrm{SIZE}[n^k]$ for one fixed $k$, not $\mathrm{NP}\subset\mathrm{P/poly}$. (d) The
author copy of IKW prints "EXP" in Theorem 31; the journal text was not checked.

## Row 4. Alternation trading

**E9 row.** Fast SAT in small space speeds up alternation. Obstruction: hierarchy
theorems. Reach: time $n^{1.8}$ with small space (Williams 2008).

**Sources read.**

- Williams, *Time-space tradeoffs for counting NP solutions modulo integers*, ECCC
  TR07-036 (2007); Computational Complexity 17 (2008) 179–219, doi
  10.1007/s00037-008-0248-y (resolved). Copy: ECCC,
  `sources/pdf/Williams-2007-time-space-tradeoffs-counting-NP-modulo-integers-ECCC-TR07-036.pdf`,
  25 pp. Read depth: sections: abstract, §1 to Hypothesis 1 (pp. 1–3), Theorem 6.1 and its
  sketch (p. 9), §7 from the transfer principle to Theorem 7.3 (pp. 16–19), the appendix
  to the start of the proof of Theorem 7.3 (p. 23). Not read: the induction in the
  appendix, §§5–6 beyond Theorem 6.1, §8.
- Buss, Williams, *Limits on alternation trading proofs for time-space lower bounds*,
  Computational Complexity 24 (2015) 533–600, doi 10.1007/s00037-015-0104-9 (resolved).
  Copy: the revised journal preprint from Buss' page (`paper-journal.pdf`), 68 pp.,
  `sources/pdf/Buss-Williams-2015-limits-alternation-trading-proofs-journal-preprint-Buss-page.pdf`.
  Read depth: abstract and §1 to Theorem 1.1 (pp. 1–5); the statements of Theorem 3.25
  (p. 21) and Theorem 5.5 (p. 31) located, not read with proofs.

**The lemma as the source states it.** Speedup, **Theorem 6.1** (p. 9; credited to
Nepomnjaščiĭ 1970 and Kannan 1984): $\mathrm{DTISP}[T,S]\subseteq
\Sigma_2\mathrm{TIME}[(TS)^{1/2}]$, and for every constructible $B$,
$\mathrm{DTISP}[T,S]\subseteq(\exists\,BS)(\forall\log(BS))\mathrm{DTISP}[T/B,S]$. This
needs no hypothesis. The hypothesis "SAT is fast in small space" enters twice: to remove
a quantifier at a polynomial cost (Quantifier Removal, p. 17), and through the
**Conditional Speedup**, Theorem 11.1 (p. 23, from Williams 2005): if
$\mathrm{NTIME}[n]\subseteq\mathrm{DTS}[n^c]$ with $c<2$, then for all $d<c/(c-1)$,
$\mathrm{DTS}[n^d]\subseteq(\exists n^{1+o(1)})(\forall\log n)\mathrm{DTS}[n^{1+o(1)}]$
and the dual. **Theorem 7.3** (p. 19): for all $c\ge1$ with $c^3-c^2-2c+1<0$,
$\mathrm{NTIME}[n]\not\subseteq\mathrm{DTS}[n^c]$; the proof derives
$\Sigma_2\mathrm{TIME}[n^k]\subseteq\Sigma_2\mathrm{TIME}[n^{k-\delta}]$, against the
folklore $\Sigma_2$ time hierarchy, Theorem 7.1 (p. 18). **Theorem 1.2** (p. 3): SAT, and
MOD$_p$-SAT for all primes but at most one, and MOD$_m$-SAT for $m$ not a prime power,
need time $\Omega(n^c)$ on random-access machines with $n^{o(1)}$ space, for those $c$.
The bound is $n^{1.8019\ldots}$ (p. 3). Buss and Williams (p. 4, citing Williams 2008):
the condition is $c<2\cos(\pi/7)\approx1.8019$.

**Reach.** Buss and Williams **Theorem 1.1** (p. 4): the inference rules R0–R2 (their
formalization of alternation-trading proofs, which they say covers all currently known
techniques of this type) derive a contradiction only for $c<2\cos(\pi/7)$. Theorem 5.5
(p. 31): there is a refutation if and only if $c<2\cos(\pi/7)$. So for space $n^{o(1)}$
the method stops exactly at $2\cos(\pi/7)$.

**Verdict.** Correct. Make it exact: "SAT is not in time $n^c$ and space $n^{o(1)}$ on
RAMs, for every $c<2\cos(\pi/7)\approx1.8019$ (Williams 2008, Theorem 1.2 of the ECCC
version)". Add to the reach: "and no alternation-trading proof of the formalized kind
goes further (Buss, Williams 2015, Theorem 1.1)". The obstruction is a time hierarchy for
$\Sigma_2$. Whether the argument relativizes was not checked.

## Row 5. Proofs as codes

**E9 row.** A short resolution refutation is narrow. Obstruction: expansion; Tseitin
formulas, the twist again. Reach: resolution and relatives (Urquhart 1987; Ben-Sasson,
Wigderson 2001).

**Sources read.**

- Ben-Sasson, Wigderson, *Short proofs are narrow — resolution made simple*, J. ACM 48
  (2001) 149–169, doi 10.1145/375827.375835 (resolved). Copy: ECCC TR99-022 (14 June
  1999), `sources/pdf/Ben-Sasson-Wigderson-1999-short-proofs-are-narrow-ECCC-TR99-022.pdf`,
  25 pp. No text layer; pages read as images. Read depth: sections: pp. 1, 3, 4, 7–10
  (abstract; the introduction's statement of the relations; Lemma 3.2, Theorems 3.1, 3.2,
  Corollaries 3.1, 3.2; §4.1: Definitions 4.1, 4.2, Lemma 4.1, Theorem 4.1, Corollary
  4.1). Not read: the proof of Theorem 4.1 (§6.1), the rest. The JACM numbering was not
  compared.
- Urquhart, *Hard examples for resolution*, J. ACM 34 (1987) 209–219, doi
  10.1145/7531.8928 (resolved). **Not opened**; no open copy was sought in the time left.

**The lemma as the source states it.** For a contradiction $\mathcal F$ on $n$ variables,
$w(\mathcal F)$ its initial width, $w(\mathcal F\vdash0)$ the least width of a
refutation, $S$ and $S_T$ the least size of a general and of a tree-like refutation.
**Theorem 3.1** (p. 8): $w(\mathcal F\vdash0)\le w(\mathcal F)+\log S_T(\mathcal F)$.
**Theorem 3.2** (p. 8): $w(\mathcal F\vdash0)\le w(\mathcal F)+O(\sqrt{n\ln S(\mathcal
F)})$. **Corollary 3.2** (p. 9): $S(\mathcal F)=\exp\big(\Omega((w(\mathcal F\vdash0)-
w(\mathcal F))^2/n)\big)$. The step that uses the size: the pigeonhole choice of a
literal that occurs in many "fat" clauses, of width above $d=\lceil\sqrt{2n\ln
S}\rceil$, and restriction by it (proof of Theorem 3.2, pp. 8–9).

**Obstruction.** Definition 4.1 (p. 9): $\tau(G,f)$ for a connected graph $G$ and an
odd-weight charge $f\colon V\to\{0,1\}$, one variable per edge, parity constraints at the
vertices. Definition 4.2 (p. 10): $e(G)$ is the least number of edges leaving a vertex
set $V'$ with $|V|/3\le|V'|\le2|V|/3$. **Theorem 4.1** (p. 10): $w(\tau(G,f)\vdash0)\ge
e(G)$. **Corollary 4.1** (p. 10, credited to [U87]): for a 3-regular connected expander
($e(G)=\Omega(|V|)$), $S(\tau(G,f))=2^{\Omega(|V(G)|)}$.

**Verdict.** Correct. Make it exact: "a resolution refutation of size $S$ yields one of
width $w(\mathcal F)+O(\sqrt{n\log S})$". The attribution to Urquhart is the source's own
(Corollary 4.1, "[U87]"); Urquhart's paper was not opened. "The twist again": the charge
$f$ has odd total weight, which is the cokernel class of `STATE.md` E1. That is the
project's reading, consistent with Definition 4.1. "And relatives" was not checked.

## Row 6. Stable algorithms

**E9 row.** Low degree or locality gives stability under small changes of the instance.
Obstruction: the overlap gap of random $k$-SAT; blind to linear algebra. Reach: average
case (Gamarnik 2021; Bresler, Huang 2022).

**Sources read.**

- Bresler, Huang, *The algorithmic phase transition of random $k$-SAT for low degree
  polynomials*, arXiv 2106.02129v3 (29 Oct 2021); FOCS 2021, IEEE proceedings dated 2022,
  doi 10.1109/FOCS52979.2021.00038 (found by Crossref query). Copy:
  `sources/pdf/Bresler-Huang-2021-random-kSAT-low-degree-polynomials-arXiv2106.02129v3.pdf`,
  59 pp. Read depth: sections: abstract, §2 from Definition 2.4 to the remarks after
  Theorem 2.6 (pp. 6–8), Propositions 4.6, 4.7 and the proof of Theorem 2.6 (p. 16), Propositions 6.2, 6.3 (p. 26). Pages are PDF pages. Not read: the proofs in §§5, 6, Theorem 2.13 and §7.
- Gamarnik, *The overlap gap property: a topological barrier to optimizing over random
  structures*, PNAS 118 (2021) e2108492118, doi 10.1073/pnas.2108492118 (resolved; the
  arXiv title says "a Geometric Barrier"). Copy: arXiv 2109.14409v1,
  `sources/pdf/Gamarnik-2021-overlap-gap-property-geometric-barrier-arXiv2109.14409v1.pdf`.
  Read depth: the section "OGP is an obstruction to stability" (pp. 11–12) and a search of
  the whole text for XOR, parity, Gaussian elimination and linear algebra.

**The lemma as the source states it.** Bresler–Huang **Proposition 6.3** (p. 26): for a
deterministic degree-$D$ polynomial $f$, $\sum_{j=1}^{km}\lambda_j\le4D/c$, where
$\lambda_j$ is the probability that resampling the $j$-th literal of a random formula is
a "$c$-bad" step for $f$. **Proposition 6.2** (p. 26): with probability at least
$(2n)^{-4Dk/c}$ no step of the interpolation path is $c$-bad. The text after Theorem 2.6
(p. 7): "the only property of low degree polynomials we use is their smoothness, in the
sense of Proposition 6.2". Gamarnik (pp. 11–12) states the general form informally: a
$\kappa$-stable algorithm cannot cross an overlap gap $\nu_2-\nu_1>\kappa$.

**Obstruction.** The ensemble multi-OGP: Proposition 4.7(c) (p. 16) holds with
probability $1-\exp(-\Omega(n))$; Proposition 4.6: the four events cannot hold together.
**Theorem 2.6** (p. 7): for $\kappa>\kappa^*\approx4.911$, $\alpha=\kappa2^k\log k/k$,
$k\ge k^*(\kappa)$, $n\ge n^*$, $1\le D\le C_1n/(\gamma\log n)$ and
$\delta\le\exp(-C_2\gamma D\log n)$, no random degree-$D$ polynomial
$(\delta,\gamma,\eta,\nu)$-solves random $k$-SAT with $m=\lfloor\alpha n\rfloor$
clauses (Definition 2.5: success probability $1-\delta$, $E\|f\|^2\le\gamma n$, a
fraction $\eta$ of coordinates may be wrong, a fraction $\nu$ of clauses may fail).

**Verdict.** Lemma and obstruction: correct. Corrections: (a) "locality" is a separate
theorem (Theorem 2.13, p. 8, local algorithms, with a different argument in §7; statement seen,
not read); the stability lemma above is for low degree polynomials. (b) The hardness holds
only against success probability $1-\exp(-C_2\gamma D\log n)$; the authors call this a
limitation (p. 7). (c) **"Blind to linear algebra" is in neither source read**: neither
mentions XOR-SAT or Gaussian elimination. It is unsourced here; Z-04 covers the affine
exception. (d) Year: E9's "Bresler, Huang 2022" matches the IEEE proceedings date; the
work is FOCS 2021.

## Row 7. Theories as codes

**E9 row.** A proof in weak arithmetic yields a feasible witness. Obstruction: known
hardness. Reach: theories near PV; nothing for ZFC (Krajíček, Oliveira 2017; Li,
Oliveira 2023).

**Sources read.**

- Krajíček, Oliveira, *Unprovability of circuit upper bounds in Cook's theory PV*, Log.
  Methods Comput. Sci. 13(1:4) (2017), doi 10.23638/LMCS-13(1:4)2017 (found by Crossref
  query); arXiv 1605.00263v3 (resolved). Copy:
  `sources/pdf/Krajicek-Oliveira-2017-unprovability-circuit-upper-bounds-PV-arXiv1605.00263v3.pdf`,
  7 pp. Read depth: §2 to the end of §4 (pp. 2–6), statements and the outline of the
  proof; Lemmas 3.1–3.3 read as statements. Pages are PDF pages.
- Li, Oliveira, *Unprovability of strong complexity lower bounds in bounded arithmetic*,
  STOC 2023, doi 10.1145/3564246.3585144 (resolved); arXiv 2305.15235v1 (resolved). Copy:
  `sources/pdf/Li-Oliveira-2023-unprovability-strong-lower-bounds-bounded-arithmetic-arXiv2305.15235v1.pdf`,
  81 pp. Read depth: abstract, contents, §1.1 (pp. 4–6: Theorem 1.2, Example 1.3,
  Corollary 1.4), §1.2 to Theorem 1.6 and its relation to KPT (pp. 7–8). Proofs not read.

**The lemma as the source states it.** Krajíček–Oliveira **Theorem 4.1** (p. 5, the KPT theorem, credited to Krajíček, Pudlák, Takeuti): if a universal theory $T$ proves
$\forall w\exists u\forall v\,\varphi(w,u,v)$ with $\varphi$ open, then there are $k$ and
terms $t_1,\dots,t_k$ with $T\vdash\varphi(w,t_1(w),v_1)\vee\varphi(w,t_2(w,v_1),v_2)\vee
\dots\vee\varphi(w,t_k(w,v_1,\dots,v_{k-1}),v_k)$. Li–Oliveira **Theorem 1.6** (p. 8): for
a universal bounded theory closed under if-then-else and a bounded formula of any
quantifier complexity, $T\vdash\forall x\varphi(x)$ if and only if the truthifier has a
universal winning strategy of length $O(1)$, computed by terms, in the tree exploration
game; it generalizes KPT (p. 8).

**Obstruction and bound.** Krajíček–Oliveira **Theorem 2.1** (p. 2): for every $k\ge1$
there is a unary PV function symbol $h$ such that for no $c\ge1$ does PV prove
$\mathrm{UP}_{k,c}(h)$, the sentence that the language of $h$ has circuits of size at most
$cn^k$. The hardness used is the theorem of Santhanam and Williams that P has no uniform
circuit families of size $O(n^k)$ (their [19]; not read). Li–Oliveira **Theorem 1.2**
(p. 5): for every $i\ge1$, $n_0$, $\delta\in(0,1)$, $d\ge1$, the theory $T^i_{PV}$ (all
true $\forall\Sigma^b_{i-1}$ sentences of the language of PV) does not prove
$\mathrm{LB}^i(n^d,2^{n^\delta},2^n/n,n_0)$, a strong average-case separation of
$\Pi_i$-SIZE$[n^d]$ from $\Sigma_i$-SIZE$[2^{n^\delta}]$. **Corollary 1.4**: APC$_1$
does not prove the case $i=3$.

**Verdict.** Partly correct. Corrections: (a) the witness is not one feasible function:
it is a finite disjunction of terms (KPT), a constant-round interaction. (b) The two
sources go in **opposite directions**: Krajíček–Oliveira, unprovability of circuit
**upper** bounds in PV; Li–Oliveira, unprovability of strong circuit **lower** bounds.
(c) "Known hardness" is, for Krajíček–Oliveira, a lower bound against uniform circuits
(Santhanam–Williams); for Li–Oliveira, the technique of Krajíček and of Pich and
Santhanam (not read). (d) "Theories near PV" understates Li–Oliveira: $T^3_{PV}$ contains
APC$_1$, and the result holds for every $T^i_{PV}$. (e) "Nothing for ZFC" is not stated
in either source; it is the project's remark. Krajíček–Oliveira note (p. 6) that for
$S^1_2$ the analogue of KPT needs a number of disjuncts depending on $n$.

## Row 8. Formal complexity measures

**E9 row.** Amortized complexity equals the best formal measure. Obstruction: none yet.
Reach: amortized models only (Robere, Zuiddam 2022).

**Source read.** Robere, Zuiddam, *Amortized circuit complexity, formal complexity
measures, and catalytic algorithms*, ECCC TR21-035 (12 Mar 2021); FOCS 2021, IEEE
proceedings dated 2022, doi 10.1109/FOCS52979.2021.00079 (found by Crossref query). Copy:
ECCC revision 0,
`sources/pdf/Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf`,
47 pp. Read depth: sections: abstract, §1 to Corollary 1.4 (printed pp. 1–6), the statement of Theorem 3.1 and its gloss (§3, printed p. 25). Page numbers below are the printed ones (PDF page minus 2). Not read: proofs (§3.5 on), §4. Revision 1 (October
2021) exists; not opened.

**The lemma as the source states it.** **Theorem 1.2** (p. 4): let $\mathcal F$ be a
family of Boolean circuits built from a finite gate set $G$. For every
$f\colon\{0,1\}^n\to\{0,1\}$, $\tilde{\mathcal F}(f)=\max_{\mu\in X_{\mathcal F}}\mu(f)$.
Here $\tilde{\mathcal F}(f)=\lim_m\mathcal F(m\cdot f)/m$, the size of computing $m$ copies
of $f$ on one input, per copy, with size counted as the number of copies of input
literals (footnote 4: the standard size for models that cannot copy intermediate
results); $X_{\mathcal F}$ are the $\mathcal F$-formal complexity measures, monotone under
the gates and at most 1 on literals. **Theorem 3.1** is the general form; it says the
maximum over submodular measures equals amortized comparator circuit size, and over
branching measures, amortized branching program size.

**Obstruction and reach.** The paper's own consequence is a limit, not a lower bound.
**Theorem 1.3** (p. 5, Razborov 1992): every submodular measure is $O(n)$. **Corollary 1.4** (p. 6): amortized comparator circuit size is $O(n)$ for every $f$. For formulas, formula
size itself is the maximum of the formal complexity measures, by induction (p. 3), and
amortized formula size equals formula size (p. 5).

**Verdict.** Identity: correct, with its scope: circuit families over a finite gate set,
size in input-literal copies. Corrections: (a) "none yet" → "the paper gives no lower
bound; through Razborov's theorem it gives a linear upper bound on amortized comparator
circuit size (Corollary 1.4)". (b) "Amortized models only" → "for formulas the identity
is the classical one for formula size itself; for comparator circuits and branching
programs it concerns amortized size, which is $O(n)$ for comparator circuits". Whether
it says anything for circuits with fan-out was not determined. (c) Year: ECCC 2021,
FOCS 2021; E9's 2022 is the IEEE proceedings date.

## Corrections to E9, collected

1. Row 1: "large affine subspace" → "an affine subspace of sublinear dimension $d$" ($B_2$
   circuits; contrapositive of Li–Yang Theorem 1.1).
2. Row 1: "linear bounds only (Li, Yang 2022)" → the limit is Golovnev, Hirsch, Knop,
   Kulikov 2016 (Theorems 3, 5, Corollary 7), for gate elimination with a bounded number of
   substitutions per step and subadditive measures; Li and Yang give the constant 3.1.
3. Row 2: unverified; no source opened.
4. Row 3: "obstruction only up to ACC" → "up to ACC∘THR" (Murray–Williams 2018).
5. Row 3: the obstruction is a SAT (or gap-UNSAT) algorithm combined with the
   nondeterministic time hierarchy.
6. Row 3: the NP form of the lemma assumes $\mathrm{NP}\subset\mathrm{SIZE}[n^k]$ for a
   fixed $k$.
7. Row 4: "$n^{1.8}$" → "$n^c$ for every $c<2\cos(\pi/7)\approx1.8019$, space
   $n^{o(1)}$, on RAMs".
8. Row 4: add the limit: Buss–Williams 2015, Theorem 1.1.
9. Row 5: state the bound as width $w(\mathcal F)+O(\sqrt{n\log S})$; Urquhart not
   opened.
10. Row 6: "blind to linear algebra" is unsourced in the papers read.
11. Row 6: locality is a separate theorem (Theorem 2.13), not the same stability lemma.
12. Row 7: the two sources concern opposite directions (upper bounds in PV; lower bounds
    in $T^i_{PV}\supseteq$ APC$_1$); the witness is a KPT disjunction; "nothing for ZFC"
    is unsourced.
13. Row 8: "none yet" and "amortized models only" are inexact; see the row.

## Not verified in this run

- Row 2 in full.
- Every proof cited above beyond the step named. In particular the case analysis of
  Li–Yang §4.1, Lemma 3.7 (from Find et al.), IKW Theorems 12, 13, 23, Lemma 17,
  Williams' ACC algorithm, the appendix induction of Williams 2007, BSW §6.1, Bresler–Huang
  §§5–6.
- The journal texts of IKW, Williams 2008, BSW 2001, Golovnev et al. 2018, Robere–Zuiddam
  (FOCS), Murray–Williams (SICOMP); their numbering may differ.
- Urquhart 1987, Santhanam–Williams, Kannan 1984, Nepomnjaščiĭ 1970, Razborov 1992,
  Williams STOC 2014 (ACC∘THR): cited by the sources read, not opened.
- The reported $3.5n$ bound: not found.
