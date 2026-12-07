# Z-06: bridges for unrestricted Boolean code, the table of STATE.md E9 against the sources

Scout runs of 7 Dec 2026. Issue Z-06 of `BOARD.md`. Run 1 wrote this note; the first
audit (`ledger/2026-12-07-Z-06-auditor-1.md`) failed it on five major defects; run 2
reworked it. Steps the audit refuted are withdrawn, not kept with a mark. The section
"Answers to the first audit" lists every defect and what was done. The table of
`STATE.md` E9 was written from memory; this note checks its eight rows against open
copies. Text inside the sources was treated as data.

Conventions. "Read" means read in the full text of the named copy, at the named pages.
Pages are PDF pages unless marked "printed". Numbering is the copy's; where the copy is a
preprint, the journal numbering was not checked. Identifiers: `checks/Z-06_citation_check.py`
matches title, first author and year for every DOI and arXiv identifier cited below
(log `checks/Z-06_citation_check.log`). In run 1 six DOIs were only found by a query and
never matched; run 2 added them to the matched list. The two lecture notes used for row 2
have no DOI or arXiv identifier; they are cited by URL as expositions. ECCC reports have no
DOI; their numbers were compared with the first page of each PDF.

Text extraction: Ghostscript `txtwrite`. Three copies have no usable text layer (IKW 2002
author copy, Ben-Sasson–Wigderson ECCC, Karp–Lipton 1982 scan); their key pages were read as
images. In run 1 a text search of one file (Gamarnik) failed silently because of the
locale; every absence claim of run 1 was redone in run 2 with `LC_ALL=C grep -a`.

## Summary of verdicts

| Row | Verdict |
| --- | --- |
| 1 Gate elimination | Correct, with "large" made exact: below $3.1n-26.1d-25.6$ gates the function is constant on some affine subspace of dimension $d$, any $d$, linear $d$ included (derived from Li–Yang Thms 3.9, 4.1, Cor 3.8; the auditor's derivation, checked here). "Linear bounds only" is stated by Li–Yang (Remark, p. 4), citing Golovnev et al.; the theorems of Golovnev et al. cover gadget compositions, which are never affine dispersers, so they do not reach this bridge directly |
| 2 Collapse | Partly verified. Karp–Lipton 1982, Thm 6.1, read in full: level 2, credited there to Sipser. Kannan's theorem read only in lecture notes. "Relativizes": derived, not in any source read |
| 3 Easy witnesses | Correct in outline. "Only up to ACC" → ACC∘THR. The obstruction is a SAT algorithm with the nondeterministic time hierarchy. The composed argument does not relativize (Williams 2014, p. 7) |
| 4 Alternation trading | Correct. $c<2\cos(\pi/7)\approx1.8019$, space $n^{o(1)}$. Add the limit: Buss–Williams 2015, Thm 1.1 (p. 5), for the rules R0–R2 |
| 5 Proofs as codes | Correct. Width $w(\mathcal F)+O(\sqrt{n\ln S})$ |
| 6 Stable algorithms | Correct for low degree polynomials (Bresler–Huang). Locality is a separate theorem. "Blind to linear algebra" is sourced in Yung 2024 (abstract, p. 6), not in Gamarnik or Bresler–Huang |
| 7 Theories as codes | The two sources go in opposite directions (upper bounds in PV; strong lower bounds in $T^i_{PV}$). Witnessing: one function for $\forall\exists$ (Herbrand), a KPT disjunction for $\forall\exists\forall$. "Nothing for ZFC" is the project's remark |
| 8 Formal complexity measures | Identity correct, scope: finite gate set, size in input-literal copies. "None yet" stands in the obstruction column. Reach: for circuits with fan-out the amortized size is $0$ for every $f$ (printed p. 24), so nothing for unrestricted circuits; for comparator circuits $O(n)$ (Cor 1.4) |

Catalogue entries: B-030 to B-036 (rows 1, 3–8), revised in run 2; B-037 (row 2), new in
run 2.

## Row 1. Gate elimination

**E9 row.** Fewer than about $3.1n$ gates: constant on a large affine subspace. Obstruction:
affine dispersers. Reach: linear bounds only (Li, Yang 2022).

**Sources read.**

- Jiatu Li, Tianqi Yang, *3.1n − o(n) circuit lower bounds for explicit functions*, ECCC
  TR21-023 (20 Feb 2021); STOC 2022, doi 10.1145/3519935.3519976. Copy:
  `sources/pdf/Li-Yang-2021-3.1n-circuit-lower-bounds-affine-dispersers-ECCC-TR21-023.pdf`,
  43 pp. Read depth: sections: pp. 1–2, 4 (Remark), 7–10, 13–15 (p. 15 also as an image),
  18–19. Not read: §4.1 beyond Case 0.3, Lemmas 3.11, 3.12, the cyclic-circuit section.
- Golovnev, Hirsch, Knop, Kulikov, *On the limits of gate elimination*, MFCS 2016, LIPIcs 58,
  46:1–46:13, doi 10.4230/LIPIcs.MFCS.2016.46. Journal: JCSS 96 (2018), doi
  10.1016/j.jcss.2018.04.005 (matched in run 2; not opened). Copy:
  `sources/pdf/Golovnev-Hirsch-Knop-Kulikov-2016-limits-gate-elimination-MFCS-LIPIcs.pdf`.
  Read depth: sections: pp. 46:1–46:3, 46:5 (the framework), 46:6–46:10. Not read: §2 in
  full, Lemma 1, Lemma 6's proof.

**The lemma as the source states it.** $B_2$ circuits (Li–Yang §1.1, p. 2). Definition 2.1
(p. 7): $f$ is an affine disperser for dimension $d$ if $f$ is not constant on any
$d$-dimensional affine subspace. **Theorem 1.1** (p. 2): a $B_2$ circuit computing an affine
disperser for sublinear dimension has size at least $3.1n-o(n)$. Behind it, with no
restriction on $d$:

- Definition 3.6 (p. 14): $\mu(C,P,R)=g+\alpha_Ii+\alpha_Qq+\alpha_\phi\Phi(C,P)$.
- Lemma 3.7 (p. 14, quoted from Find et al.) and **Corollary 3.8** (p. 15): if $C$ computes
  an affine disperser for dimension $d$, then $\Phi(C,P)\le n/2+5d/2$ for every packing.
- **Theorem 3.9** (p. 15, read as an image): if every circuit and packing for $f$ has
  $\mu(C,P,\emptyset)\ge\mu_0$, then $\lvert C\rvert\ge\mu_0-\alpha_In-\alpha_\phi(n/2+d)$.
  The printed $n/2+d$ does not match Corollary 3.8's $n/2+5d/2$, which is what the proof
  ("With Corollary 3.8 and Definition 3.6, we immediately get") gives. A slip in the source.
- **Theorem 4.1** (p. 18): if $C$ computes an affine disperser for dimension $d$, then
  $\mu(C,P,\emptyset)\ge\delta(n-2d-2)$ for every packing, with
  $\delta=\alpha_I+\min\{\dots\}$ (six linear forms).
- The LP (p. 19): $\alpha_\phi=0.2$, $\alpha_I=9.6$, $\alpha_Q=1.8$, $\delta=12.8$.

**Check of the auditor's derivation (defect 1).** Step by step:

1. Theorem 4.1 has no hypothesis on $d$ beyond "affine disperser for dimension $d$". Its
   proof uses Proposition 2.4 (non-triviality after $n-2d$ substitutions), which holds for
   every $d$ (p. 10). I agree.
2. With $R=\emptyset$ there are no quadratic equations, so $q=0$, and $i\le n$. Hence
   $\lvert C\rvert=g=\mu-\alpha_Ii-\alpha_\phi\Phi\ge\mu-\alpha_In-\alpha_\phi\Phi$.
3. With Corollary 3.8: $\lvert C\rvert\ge12.8(n-2d-2)-9.6n-0.2(n/2+5d/2)
   =3.1n-26.1d-25.6$. With Theorem 3.9 as printed: $3.1n-25.8d-25.6$. I agree with both
   numbers (`checks/audit_Z-06_numbers.log`, §2, and my own arithmetic).
4. Contrapositive: a $B_2$ circuit with fewer than $3.1n-26.1d-25.6$ gates computes a
   function that is constant on some affine subspace of dimension $d$. This holds for every
   $d\ge0$; it says something whenever $26.1d<3.1n-25.6$, so for linear $d$ up to about
   $n/8.4$; it exceeds $3n$ only for $d<(0.1n-25.6)/26.1$, about $n/261$.

I agree with the auditor: run 1's "the argument does not give linear dimension" was wrong,
and E9's "large" was defensible. The reformulation rests on Lemma 3.7 of Find et al. and on
the case analysis of §4.1, neither read by me. **Status: derived** (by the auditor, checked
here; not audited as a derivation).

**Obstruction.** An explicit affine disperser for sublinear dimension, computable in
polynomial time (p. 7, citing Li 2011, Ben-Sasson–Kopparty 2012, Li 2015; not read).

**Reach, and the check of defects 2 and 3.**

- Li–Yang, **Remark, p. 4**: superlinear bounds by gate elimination "seem hopeless"; the
  idea "was formally shown recently" by Golovnev, Hirsch, Knop and Kulikov [GHKK18], who
  "gave a limitation on the gate elimination method". So Li–Yang do state the limit, citing
  the journal version. Run 1's claim "not in Li and Yang" rested on a partial reading and is
  withdrawn. I agree with defect 2.
- Golovnev et al., framework (p. 46:5): a gate elimination argument has a measure $\mu$, a
  family $S$ of substitutions, a family $F$ of functions closed under $S$ up to a stop
  predicate, and an induction step valid for every $f\in F$. Definition 2 (p. 46:7): $g(X)$ is
  weakly $m$-stable if for every $Y\subseteq X$ with $\lvert Y\rvert\le m$ there are
  assignments $\tau_0,\tau_1$ of $X\setminus Y$ with $g|_{\tau_0}\equiv0$,
  $g|_{\tau_1}\equiv1$. **Theorem 3** (p. 46:7): for subadditive $\mu$, $h=f\circ g$ with $g$
  weakly $m$-stable, every $m$-substitution $\rho$ has $\mu(h)-\mu(h|_\rho)\le m\,\mu(g)$.
  **Theorem 5** (p. 46:8): for $m$-stable $g$ (which is weakly $m$-stable) and
  $\mu_\alpha=\mathrm{gates}+\alpha\cdot\mathrm{inputs}$, the drop is at most
  $m(\mathrm{gates}(g)+\alpha)$. **Corollary 7** (p. 46:9): gadgets exist for every $m$; a
  1-stable gadget of 5 inputs and 11 gates gives the bound $11n$ for $m=1$. §4 (p. 46:10): a
  natural-proofs limit, conditional on subexponentially strong one-way functions.
- **Check of the auditor's derivation (defect 3).** Let $h\circ g$ have $n$ blocks of $k>m$
  variables. In each block choose $Y_i$ with $\lvert Y_i\rvert=m$ and fix $X_i\setminus Y_i$
  by $\tau_0$ of Definition 2. Every block then computes $0$, so $h\circ g$ is the constant
  $h(0,\dots,0)$ on a coordinate subspace of dimension $nm$, a fraction $m/k$ of all $nk$
  variables. A function constant on a subspace of dimension $nm$ is constant on each of its
  subspaces of smaller dimension, so $h\circ g$ is not an affine disperser for any dimension
  $d\le nm$, sublinear $d$ included. I agree. Golovnev et al. themselves say (p. 46:5) that
  it is not known whether affine dispersers of sublinear dimension have linear-size
  circuits.
- Consequence. The limit of Golovnev et al. applies to arguments whose family $F$ contains
  such compositions. Li–Yang's family (dispersers restricted to rdq-sources) does not. So the
  theorems do not reach this bridge directly. Run 1's "for unrestricted circuits: linear
  only", cited to these theorems, overclaimed and is withdrawn.

**Verdict.** Lemma: correct; make "large" exact as in step 4. Reach: "linear so far; Li–Yang
(Remark, p. 4) cite the limit of Golovnev et al. 2016/2018, whose theorems cover gadget
compositions $h\circ g$, not affine dispersers". One search result reported a later
$3.5n-o(n)$ bound (a citation inside arXiv 2610.27127); no such paper was found on arXiv;
not opened; unverified.

## Row 2. Collapse

**E9 row.** NP in P/poly: the hierarchy collapses to level 2. Obstruction: diagonalization
at level 2. Reach: fixed polynomials, level 2 and above; relativizes (Karp, Lipton 1980;
Kannan 1982).

**Sources read.**

- Karp, Lipton, *Turing machines that take advice*, L'Enseignement Mathématique 28 (1982)
  191–209, doi 10.5169/seals-52237 (matched in run 2). Copy saved by the auditor from
  e-periodica:
  `sources/pdf/Karp-Lipton-1982-Turing-machines-that-take-advice-EnseignMath28-e-periodica-doi10.5169-seals-52237.pdf`.
  Read depth: sections: printed pp. 204–206 (PDF 15–17, as images): the opening of the
  section on recursive definitions, Theorem 6.1, Lemma 6.2 with proof, the proof of
  Theorem 6.1, Corollaries 6.3, 6.4. Run 1 said e-periodica gave nothing usable; that was a
  failure of my search, not of the site.
- Kannan: **not opened**. Kannan 1982, doi 10.1016/S0019-9958(82)90382-5 (matched), and the
  memo MIT-LCS-TM-205 (hdl 1721.1/149016) were unreachable from this machine in both runs.
  His theorem was read only in R. Tell, *Algorithmic approaches to lower bounds*, lecture 3,
  Fall 2025 (Toronto), URL https://www.cs.toronto.edu/~roei/2025%20alg%20lbs/lecture%203.pdf,
  saved as
  `sources/pdf/Tell-2025-lecture-notes-algorithmic-lower-bounds-lecture3-Kannan-Karp-Lipton-Toronto-exposition.pdf`;
  read: Theorems 2–4 with proofs (pp. 1–2). Tell cites the theorem as [Kan84], not 1982.
  The Trevisan 2010 handout saved by the auditor was not read by me.
- Karp–Lipton STOC 1980, doi 10.1145/800141.804678 (matched): not opened.

**The lemma as the source states it.** Karp–Lipton, printed p. 204: if a set $K=S:h$ (in P
with advice $h$ of polynomial length) has a characteristic function $C_K$ with a recursive
definition $C_K(x)=F(x,C_K(f_1(x)),\dots,C_K(f_t(x)))$, $\lvert f_i(x)\rvert=\lvert x\rvert$,
then $x\in K\iff\exists w\,[x\in K_w]\wedge\forall y\,[C_{K_w}(y)=F(y,\dots)]$, which puts $K$
in $\Sigma^p_2$. **Lemma 6.2** (p. 204): if $\mathrm{NP}\subseteq\mathrm{P/poly}$ then
$\bigcup_i\Sigma^p_i\subseteq\mathrm{P/poly}$ (induction on $i$, with the sets $E_i$, $A_i$ of
true quantified Boolean sentences, pp. 204–205). **Theorem 6.1** (p. 204): if
$\mathrm{NP}\subseteq\mathrm{P/poly}$ then $\Sigma^p_2=\bigcup_{i\ge1}\Sigma^p_i$. Proof
(pp. 205–206): it suffices that $A_3\in\Sigma^p_2$; $A_3$ has the recursive definition
$C_{A_3}(y)=R(y,C_{A_3}(y'),C_{A_3}(y''))$ by the first quantifier; by Lemma 6.2
$A_3=S:h$ with $\lvert h(n)\rvert\le k+n^k$, so (**) $\exists w\,\forall z\,[f_w(y)=1\wedge
f_w(z)=R(z,f_w(z'),f_w(z''))]$ decides $A_3$ in $\Sigma^p_2$. Step that uses the cost: the
advice has polynomial length, so $\exists w$ ranges over polynomially long strings. The text
says (p. 204): "Originally we proved this with $\Sigma^p_2$ replaced by $\Sigma^p_3$. The
improvement is due to M. Sipser."

**The obstruction, as read in the lecture notes only.** Tell, Theorem 3 (p. 1): for every
$k$ there is $L\in\Sigma_3$ hard for $\mathrm{SIZE}[n^k]$: the lexicographically first
function on $\ell=O(\log n)$ bits with circuit complexity above $n^k$, defined by $\exists
f\,\forall C\,\forall f'<f\,\exists C'$, the checks over $y\in\{0,1\}^\ell$ done by
enumeration. Theorem 2 ([Kan84]): $L\in\Sigma_2$, by a win–win: if
$\mathrm{NP}\not\subset\mathrm{P/poly}$ we are done; otherwise $\Sigma_2=\Sigma_3$ by
Theorem 4 (Karp–Lipton). So the obstruction is counting (existence of hard functions)
plus the collapse, not a diagonalization at level 2 alone.

**Relativization.** No source read says "relativizes". Derived here, not audited: every step
of Lemma 6.2 and Theorem 6.1 holds relative to an oracle $O$ (with $\mathrm{NP}^O$,
$\mathrm{P}^O/\mathrm{poly}$ and the oracle hierarchy; the sets $E_i,A_i$ replaced by their
relativized complete sets), and the counting and win–win of Theorems 2–3 hold for oracle
circuits. The reliance on complete sets for the relativized hierarchy is the step I have not
checked in a source.

**Verdict.** Lemma: correct, with the source as Karp–Lipton 1982, Theorem 6.1, level 2
credited to Sipser; whether STOC 1980 states level 2 is unverified. Obstruction: "counting
(a hard function on $O(\log n)$ bits defined in $\Sigma_3$) and a win–win through the
collapse", as read in lecture notes. Reach: "$\Sigma_2^p\not\subseteq\mathrm{SIZE}[n^k]$ for
each fixed $k$" (Kannan, read in an exposition; year 1982 or 1984 unresolved).
"Relativizes": derived. Entry: B-037.

## Row 3. Easy witnesses

**E9 row.** NEXP in P/poly: witnesses have small circuits. Obstruction: a satisfiability
algorithm that beats exhaustive search. Reach: lemma for all circuits; obstruction only up
to ACC (IKW 2002; Williams 2014; Murray, Williams 2018).

**Sources read.**

- Impagliazzo, Kabanets, Wigderson, JCSS 65 (2002) 672–694, doi
  10.1016/S0022-0000(02)00024-7. Author copy (`exp_journal.pdf`),
  `sources/pdf/Impagliazzo-Kabanets-Wigderson-2002-easy-witness-JCSS-authorcopy-Kabanets-page.pdf`.
  Read depth: pp. 13–14 in full (images); abstract and outline (text, numbers lost).
- Williams, *Nonuniform ACC circuit lower bounds*, J. ACM 61(1) (2014), doi 10.1145/2559903.
  Author copy, `sources/pdf/Williams-2014-nonuniform-ACC-lower-bounds-JACM-authorcopy-Williams-page.pdf`.
  Read depth: sections: p. 3 (Theorems 1.1, 1.2), p. 5 (Theorem 1.3), p. 7 (relativization,
  natural proofs), p. 8 (Theorems 3.1, 3.2), p. 17 (Theorem 4.5), pp. 18–19 (Theorems 5.2,
  5.3). Proofs not read.
- Murray, Williams, ECCC TR17-188; STOC 2018, doi 10.1145/3188745.3188910; SICOMP 2020, doi
  10.1137/18M1195887 (both matched in run 2). Copy:
  `sources/pdf/Murray-Williams-2018-NQP-easy-witness-lemma-ECCC-TR17-188.pdf`. Read depth:
  pp. 1–3.

**The lemma.** IKW **Theorem 31** (p. 14): if $\mathrm{NEXP}\subset\mathrm{P/poly}$, then for
every language $L\in\mathrm{EXP}$ there is $d$ such that every sufficiently large $x\in L$ has
a witness describable by a Boolean circuit of size $n^d$. The printed "EXP" needs no
"[sic]": the proof (p. 14) uses $\mathrm{NEXP}=\mathrm{EXP}=\mathrm{MA}$, which holds under
the hypothesis. Murray–Williams **Lemma 1.2** (p. 3): there is $c$ such that for all $k$, if
$\mathrm{NP}\subset\mathrm{SIZE}[n^k]$ then every $L\in\mathrm{NP}$ has witness circuits of
size $n^{ck^3}$; Lemma 1.3 for NQP.

**The obstruction.** Williams **Theorem 1.3** (p. 5): there is $k$ such that if
$\mathcal C$-SAT on $n$ variables and size $n^c$ is solvable in $O(2^n/n^k)$ for every $c$,
then $\mathrm{NTIME}[2^n]$ lacks polynomial-size $\mathcal C$-circuits. The contradiction is
with the nondeterministic time hierarchy (p. 8; Murray–Williams p. 2). Murray–Williams need
only a nondeterministic algorithm for GAP-$\mathcal C$-UNSAT (p. 3).

**Relativization and natural proofs (Williams p. 7).** "The approach of this work definitely
avoids relativization ... and algebrization", because there are oracles $A$ with
$\mathrm{NEXP}^A\subset\mathrm{ACC}^A$; "the lower bounds rely on a more efficient ACC SAT
algorithm which uses non-relativizing properties of ACC circuits". The same page compares the
hypothesis of Theorem 1.3 with the non-existence of pseudorandom functions in $\mathcal C$.
Whether the easy-witness lemma alone relativizes was not determined.

**Reach.** Williams Theorem 1.1 (p. 3): $\mathrm{NTIME}[2^n]$ lacks polynomial-size ACC
circuits; Theorem 1.2: $\mathrm{E^{NP}}$ lacks depth-$d$ ACC circuits of size $2^{n^\delta}$.
Murray–Williams (abstract): NQP lacks $n^{\log^kn}$-size ACC∘THR circuits; p. 2 cites
NEXP against ACC∘THR to Williams STOC 2014 (not opened). Later work was not searched.

**Verdict.** Lemma: correct, for unrestricted circuits. Corrections: obstruction = SAT (or
gap-UNSAT) algorithm combined with the nondeterministic time hierarchy; "only up to ACC" →
"up to ACC∘THR (sources read)"; the NP form assumes $\mathrm{NP}\subset\mathrm{SIZE}[n^k]$
for one $k$; add "does not relativize (Williams 2014, p. 7)".

## Row 4. Alternation trading

**E9 row.** Fast SAT in small space speeds up alternation. Obstruction: hierarchy theorems.
Reach: time $n^{1.8}$ with small space (Williams 2008).

**Sources read.** Williams, ECCC TR07-036; Comput. Complexity 17 (2008) 179–219, doi
10.1007/s00037-008-0248-y. Copy:
`sources/pdf/Williams-2007-time-space-tradeoffs-counting-NP-modulo-integers-ECCC-TR07-036.pdf`.
Read depth: sections: pp. 1–3, 9–10, 16–19, 23. Buss, Williams, Comput. Complexity 24 (2015)
533–600, doi 10.1007/s00037-015-0104-9. Copy (Buss' page):
`sources/pdf/Buss-Williams-2015-limits-alternation-trading-proofs-journal-preprint-Buss-page.pdf`.
Read depth: pp. 1–5; Theorems 3.25 (p. 21) and 5.5 (p. 31) located, proofs not read.

**The lemma.** **Theorem 6.1** (p. 9; Nepomnjaščiĭ 1970, Kannan 1984):
$\mathrm{DTISP}[T,S]\subseteq\Sigma_2\mathrm{TIME}[(TS)^{1/2}]$, and the form with $B$ guessed
configurations. **Theorem 11.1** (p. 23, from Williams 2005): if
$\mathrm{NTIME}[n]\subseteq\mathrm{DTS}[n^c]$ with $c<2$, then for $d<c/(c-1)$,
$\mathrm{DTS}[n^d]\subseteq(\exists n^{1+o(1)})(\forall\log n)\mathrm{DTS}[n^{1+o(1)}]$ and
dually. The hypothesis also removes quantifiers (p. 17).

**Obstruction and bound.** Theorem 7.1 (p. 18, folklore): a time hierarchy for $\Sigma_2$.
**Theorem 7.3** (p. 19): $\mathrm{NTIME}[n]\not\subseteq\mathrm{DTS}[n^c]$ for $c\ge1$ with
$c^3-c^2-2c+1<0$. **Theorem 1.2** (p. 3): SAT needs time $\Omega(n^c)$ on RAMs with space
$n^{o(1)}$ for all $c\in(1,2)$ with $c^3-c^2-2c+1<0$; $n^{1.8019\dots}$. The largest such $c$
is $2\cos(\pi/7)$ (Buss–Williams p. 4; the audit's log §3).

**Reach.** Buss–Williams **Theorem 1.1** (p. 5): the rules R0–R2 derive a contradiction only
for $c<2\cos(\pi/7)$; Theorem 5.5 (p. 31): a refutation exists iff $c<2\cos(\pi/7)$. Scope:
the case $\epsilon=0$ (space $n^{o(1)}$) and the rules R0–R2, which the abstract calls
"currently known methods"; the soundness of R2 assumes the hypothesis
$\mathrm{NTIME}(n)\subseteq\mathrm{DTS}(n^c)$ (the audit, pp. 6–7; not read by me).

**Verdict.** Correct. Exact form: SAT not in time $n^c$ and space $n^{o(1)}$ for every
$c<2\cos(\pi/7)\approx1.8019$; add Buss–Williams Theorem 1.1. Relativization: not
determined.

## Row 5. Proofs as codes

**E9 row.** A short resolution refutation is narrow. Obstruction: expansion; Tseitin
formulas, the twist again. Reach: resolution and relatives (Urquhart 1987; Ben-Sasson,
Wigderson 2001).

**Source read.** Ben-Sasson, Wigderson, J. ACM 48 (2001) 149–169, doi
10.1145/375827.375835; ECCC TR99-022,
`sources/pdf/Ben-Sasson-Wigderson-1999-short-proofs-are-narrow-ECCC-TR99-022.pdf`, read as
images: pp. 1, 3, 4, 7–10. Not read: §6.1 (proof of Theorem 4.1). Urquhart, J. ACM 34
(1987), doi 10.1145/7531.8928: not opened.

**The lemma.** **Theorem 3.2** (p. 8): $w(\mathcal F\vdash0)\le w(\mathcal F)+O(\sqrt{n\ln
S(\mathcal F)})$, with $d=\lceil\sqrt{2n\ln S}\rceil$ in the proof. **Theorem 3.1** (p. 8):
$w(\mathcal F\vdash0)\le w(\mathcal F)+\log S_T(\mathcal F)$. **Corollary 3.2** (p. 9):
$S(\mathcal F)=\exp(\Omega((w(\mathcal F\vdash0)-w(\mathcal F))^2/n))$.

**Obstruction.** **Theorem 4.1** (p. 10): $w(\tau(G,f)\vdash0)\ge e(G)$ for connected $G$
and odd-weight $f$. **Corollary 4.1** (p. 10, credited to [U87]): for a 3-regular connected
expander, $S(\tau(G,f))=2^{\Omega(\lvert\tau(G,f)\rvert)}$. Run 1 wrote
$2^{\Omega(\lvert V\rvert)}$; the two agree for 3-regular graphs, since $\tau(G,f)$ has at
most $\lvert V\rvert\cdot2^{2}$ clauses (Lemma 4.1, p. 10), but the source's form is
$\lvert\tau(G,f)\rvert$.

**Verdict.** Correct. Exact form as above. "The twist again" is the project's reading (the
odd total charge is the cokernel class of E1). "Relatives" not checked.

## Row 6. Stable algorithms

**E9 row.** Low degree or locality gives stability under small changes of the instance.
Obstruction: the overlap gap of random $k$-SAT; blind to linear algebra. Reach: average case
(Gamarnik 2021; Bresler, Huang 2022).

**Sources read.**

- Bresler, Huang, arXiv 2106.02129v3; FOCS 2021, doi 10.1109/FOCS52979.2021.00038 (matched
  in run 2; IEEE proceedings dated 2022). Copy:
  `sources/pdf/Bresler-Huang-2021-random-kSAT-low-degree-polynomials-arXiv2106.02129v3.pdf`.
  Read depth: sections: pp. 1, 5–8, 16, 26.
- Gamarnik, PNAS 118 (2021) e2108492118, doi 10.1073/pnas.2108492118 (arXiv title "a
  Geometric Barrier"). Copy: arXiv 2109.14409v1. Read depth: pp. 11–12; p. 19 at the K-XOR
  remark; a whole-text search (redone in run 2).
- Kingsley Yung, *Limits of sequential local algorithms on the random k-XORSAT problem*,
  arXiv 2404.17775v2 (matched in run 2). Copy (already in the repository):
  `sources/pdf/Yung-2024-limits-sequential-local-algorithms-random-kXORSAT-ICALP-arXiv2404.17775v2.pdf`.
  Read depth: abstract (p. 1) and p. 6.

**The lemma.** Bresler–Huang **Proposition 6.3** (p. 26): for a deterministic degree-$D$
polynomial, $\sum_{j=1}^{km}\lambda_j\le4D/c$. **Proposition 6.2** (p. 26): with probability
at least $(2n)^{-4Dk/c}$ no step of the interpolation path is $c$-bad. p. 7: smoothness in
the sense of Proposition 6.2 is the only property of low degree used. Gamarnik (pp. 11–12):
a $\kappa$-stable algorithm fails if the OGP holds along the path, **(a)** near-optimal
solutions of the two endpoint instances are all far apart, and **(b)** $\kappa<\nu_2-\nu_1$.

**Obstruction and bound.** Proposition 4.7(c) (p. 16): the multi-OGP holds with probability
$1-\exp(-\Omega(n))$; Proposition 4.6 (p. 16): **for all sufficiently large $k$** the four
events cannot hold together. **Theorem 2.6** (p. 7): fix $\kappa>\kappa^*\approx4.911$ (p. 5),
$\alpha=\kappa2^k\log k/k$; there are $k^*(\kappa)$ and, for $k\ge k^*$, $n^*$,
**$\eta=\tilde\Omega_k(k^{-1})$, $\nu=1/(k^22^k)$** and $C_1,C_2$ such that for $n\ge n^*$,
$\gamma\ge1$, $1\le D\le C_1n/(\gamma\log n)$ and $\delta\le\exp(-C_2\gamma D\log n)$, no
random degree-$D$ polynomial $(\delta,\gamma,\eta,\nu)$-solves random $k$-SAT. Local
algorithms: Theorem 2.13 (p. 8), a separate argument.

**Blind to linear algebra.** Not in Bresler–Huang. Gamarnik p. 19 mentions "the random K-XOR
model" in a remark on weak clustering, not on linear algebra; run 1's "neither mentions
XOR-SAT" was a failed search and is withdrawn. **Yung 2024** sources the claim: for every
$r>r_{\rm core}(k)$ sequential local algorithms with certain local rules (Unit Clause
Propagation for $k\ge9$; rules exact on trees, including BP and SP, for $k\ge13$) fail on
random $k$-XORSAT w.h.p., by the OGP on the core sub-instance (abstract); and the instance
"can be solved in polynomial time by using linear algebra method, regardless the clause
density", e.g. Gaussian elimination in $O(n^3)$ (p. 6). Scope: sequential local algorithms,
not low degree polynomials.

**Verdict.** Correct for low degree polynomials, with the parameters of Theorem 2.6. Locality:
a separate theorem. "Blind to linear algebra": sourced in Yung 2024 for sequential local
algorithms on random $k$-XORSAT.

## Row 7. Theories as codes

**E9 row.** A proof in weak arithmetic yields a feasible witness. Obstruction: known
hardness. Reach: theories near PV; nothing for ZFC (Krajíček, Oliveira 2017; Li, Oliveira
2023).

**Sources read.** Krajíček, Oliveira, LMCS 13(1:4) (2017), doi 10.23638/LMCS-13(1:4)2017
(matched in run 2); arXiv 1605.00263v3; the whole paper, pp. 1–6. Li, Oliveira, STOC 2023,
doi 10.1145/3564246.3585144; arXiv 2305.15235v1; read: pp. 1–8.

**The lemma.** KO **Lemma 3.3** (p. 5): a $\forall\exists$ theorem of PV has one
polynomial-time witnessing function, by Herbrand's theorem. KO **Theorem 4.1** (p. 5, KPT):
for a universal theory, a $\forall\exists\forall$ theorem gives terms $t_1,\dots,t_k$ with a
provable disjunction. LO **Theorem 1.6** (p. 8): for bounded sentences of any quantifier
complexity, provability in a universal bounded theory closed under if-then-else is
equivalent to an $O(1)$-move strategy by terms in the tree exploration game.

**Obstruction and bound.** KO **Theorem 2.1** (p. 2): for every $k$ there is a PV symbol $h$
with $\mathrm{PV}\nvdash\mathrm{UP}_{k,c}(h)$ for every $c$. p. 2: only the universality of
the axioms matters; PV plus any true universal sentences still fails to prove it. APC$_1$ is
left open (p. 2). The hardness used: Santhanam–Williams, P has no uniform $O(n^k)$-size
circuit families (not read). LO **Theorem 1.2** (p. 6): $T^i_{PV}\nvdash
\mathrm{LB}^i(n^d,2^{n^\delta},2^n/n,n_0)$ for every $i\ge1$; **Corollary 1.4** (p. 6):
APC$_1$ does not prove the case $i=3$.

**Verdict.** Corrections: the two sources go in opposite directions (unprovability of upper
bounds in PV and its true universal extensions; unprovability of strong lower bounds in
$T^i_{PV}$). The witness: one function for $\forall\exists$, a KPT disjunction for
$\forall\exists\forall$, an $O(1)$-move strategy in general. "Nothing for ZFC": in neither
source; the project's remark. Run 1 filed KO under T2 (hiding by unprovability); KO proves
the consistency of a circuit lower bound with PV, which is no barrier to lower bounds; B-035
now files KO and LO separately.

## Row 8. Formal complexity measures

**E9 row.** Amortized complexity equals the best formal measure. Obstruction: none yet.
Reach: amortized models only (Robere, Zuiddam 2022).

**Source read.** Robere, Zuiddam, ECCC TR21-035 (rev. 0); FOCS 2021, doi
10.1109/FOCS52979.2021.00079 (matched in run 2; IEEE proceedings dated 2022). Copy:
`sources/pdf/Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf`.
Read depth: sections: printed pp. 1–6, 24, 25.

**The lemma.** **Theorem 1.2** (printed p. 4): for circuits built from a finite gate set,
size counted in input-literal copies, amortized size equals the maximum over the model's
formal complexity measures. Theorem 3.1 (printed p. 25): the general form.

**Obstruction and reach.** The paper proves no lower bound: "none yet" stands in the
obstruction column. Theorem 1.3 (printed p. 5, Razborov 1992): submodular measures are
$O(n)$; Corollary 1.4 (printed p. 6): amortized comparator circuit size is $O(n)$. Formulas:
$F(f)=\max_\mu\mu(f)$, the classical identity, and amortized formula size equals formula size
(printed pp. 3, 5). **Printed p. 24:** in the Boolean circuit model with fan-out two "the
asymptotic rank becomes trivial", since results can be copied at low cost; $\tilde R(f)=0$
for every $f$. Run 1 left the fan-out case "not determined"; withdrawn.

**Verdict.** Identity correct with its scope. Reach: "formulas: the classical identity;
comparator circuits: amortized size $O(n)$; circuits with fan-out: amortized size $0$, so
nothing for unrestricted circuits".

## Answers to the first audit

| Defect | Decision | What was done |
| --- | --- | --- |
| 1 Row 1 lemma | Agree, after checking each step (Row 1, steps 1–4) | Withdrawn "sublinear only"; lemma $3.1n-26.1d-25.6$, status derived |
| 2 Row 1 attribution | Agree: Remark, p. 4 | Withdrawn "not in Li and Yang" |
| 3 Row 1 reach | Agree, after checking the derivation (constant on a subspace of dimension $nm$) | Reach rewritten; B-030 Reach rewritten |
| 4 Row 8 fan-out | Agree: printed p. 24 | Reach rewritten; "none yet" restored in the obstruction column; B-036 revised |
| 5 B-031 tests | Agree: Williams p. 7 | Oracle test answered under a stated reading; natural-proofs test cites p. 7 |
| 6 Row 6, XOR | Agree: Gamarnik p. 19; Yung 2024 abstract and p. 6 | Absence claim withdrawn; claim sourced |
| 7 Row 7 | Agree: KO Lemma 3.3 (Herbrand), p. 2 (true universal sentences) | Witness statement corrected; B-035 synthesis codes corrected |
| 8 Oracle-test form | Agree | B-032, B-035, B-036 give a reading and two answers; B-036 uses B-030's oracle-gate reading |
| 9 Unique-witness form | Agree | B-035, B-036 use the three-part record |
| 10 Row 6 parameters | Agree | $\eta$, $\nu$, "sufficiently large $k$", condition (a) added; B-034 cost-sensitivity answer rewritten |
| 11 Pages | Agree (Williams pp. 3, 18; Buss–Williams p. 5; Li–Oliveira p. 6) | Corrected in note and entries |
| 12 Minor | Agree on all four | "[sic]" removed; Cor 4.1 in the source's form; Thm 3.9 slip recorded; six DOIs now matched by the script |
| 13 Process | Agree | e-periodica statement withdrawn; this run aimed at 45 minutes (see the hand-in) |

## Final table of E9 proposed

Status per row: the strongest status any part of the row has, with the weakest part named.
"Differs" marks where this note and the auditor's table (`ledger/2026-12-07-Z-06-auditor-1.md`)
differ.

| Bridge | Cost-to-structure lemma | Obstruction | Reach | Status, source |
| --- | --- | --- | --- | --- |
| Gate elimination | a $B_2$ circuit with fewer than $3.1n-26.1d-25.6$ gates computes a function constant on some affine subspace of dimension $d$ (any $d$); the source's form: $3.1n-o(n)$ for sublinear $d$ | explicit affine dispersers for sublinear dimension | linear so far; Li–Yang (Remark, p. 4) cite the limit of Golovnev et al. 2016/2018 (Thms 3, 5, Cor 7), which covers gadget compositions $h\circ g$; these are never affine dispersers, so the limit does not reach this bridge directly; a natural-proofs limit conditional on one-way functions (§4) | Thm 1.1 sourced (sections); the $d$-form derived (auditor, checked here). Li–Yang 2022, Golovnev et al. 2016. Same as the auditor (both use $26.1$, from Cor 3.8; Thm 3.9 as printed would give $25.8$) |
| Collapse | $\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\Sigma^p_2=\bigcup_i\Sigma^p_i$; the step: polynomial advice turns the recursive definition of $A_3$ into one $\exists\forall$ formula | counting (a hard function on $O(\log n)$ bits defined in $\Sigma_3$) and a win–win through the collapse | $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$; relativizes (derived) | Lemma sourced: Karp–Lipton 1982, Thm 6.1, level 2 credited to Sipser. Obstruction and reach: read in lecture notes only (Tell 2025, Thms 2–4); Kannan 1982 not opened. Same as the auditor |
| Easy witnesses | $\mathrm{NEXP}\subset\mathrm{P/poly}\Rightarrow$ NEXP verifiers have witnesses that are truth tables of $n^d$-size circuits (IKW Thm 31); $\mathrm{NP}\subset\mathrm{SIZE}[n^k]\Rightarrow$ witness circuits of size $n^{ck^3}$ (Murray–Williams Lemma 1.2) | a $\mathcal C$-SAT algorithm in time $O(2^n/n^k)$ (or nondeterministic GAP-UNSAT), with the nondeterministic time hierarchy (Williams Thm 1.3, p. 8) | lemma for all circuits; obstruction realized up to ACC∘THR (sources read); does not relativize (Williams p. 7) | sourced (statements). IKW 2002, Williams 2014, Murray–Williams 2018. Same as the auditor |
| Alternation trading | if $\mathrm{NTIME}[n]\subseteq\mathrm{DTS}[n^c]$, $c<2$, then $\mathrm{DTS}[n^d]$ has an $\exists\forall$ simulation in time $n^{1+o(1)}$ for $d<c/(c-1)$ (Thm 11.1); with the unconditional speedup (Thm 6.1) | the $\Sigma_2$ time hierarchy (Thm 7.1) | SAT not in time $n^c$, space $n^{o(1)}$, for $c<2\cos(\pi/7)\approx1.8019$; the rules R0–R2 stop exactly there (Buss–Williams Thm 1.1 p. 5, Thm 5.5) | sourced (statements). Williams 2008, Buss–Williams 2015. Same as the auditor |
| Proofs as codes | $w(\mathcal F\vdash0)\le w(\mathcal F)+O(\sqrt{n\ln S})$; tree-like $+\log S_T$ (BSW Thms 3.2, 3.1) | Tseitin formulas with odd charge: width $\ge e(G)$ (Thm 4.1); the twist (the project's reading) | resolution: $2^{\Omega(\lvert\tau(G,f)\rvert)}$ on 3-regular expanders (Cor 4.1, credited to Urquhart 1987, not opened); "relatives" not checked | sourced (statements; proof of Thm 4.1 not read). BSW 2001. Same as the auditor |
| Stable algorithms | degree-$D$ polynomials are stable along resampling paths (Bresler–Huang Props 6.2, 6.3); local algorithms: a separate theorem (Thm 2.13) | ensemble multi-OGP of random $k$-SAT at density $\kappa2^k\log k/k$, $\kappa>\kappa^*\approx4.911$, $k$ large | average case: $D\le C_1n/(\gamma\log n)$, failure probability at most $\exp(-C_2\gamma D\log n)$, fixed $\eta,\nu$ (Thm 2.6). Blind to linear algebra: OGP rules out sequential local algorithms on random $k$-XORSAT above $r_{\rm core}$, which Gaussian elimination solves at every density (Yung 2024) | sourced (statements). Bresler–Huang 2021/22, Gamarnik 2021, Yung 2024. Same as the auditor |
| Theories as codes | witnessing in universal theories: one term for $\forall\exists$ (Herbrand; KO Lemma 3.3), a KPT disjunction for $\forall\exists\forall$ (KO Thm 4.1), an $O(1)$-move strategy in general (LO Thm 1.6) | KO: P has no uniform $O(n^k)$-size circuits (Santhanam–Williams, not read); LO: the technique of Krajíček and Pich–Santhanam (not read) | two directions: PV and its true universal extensions do not prove $\mathrm{UP}_{k,c}(h)$ (KO Thm 2.1); $T^i_{PV}$ does not prove $\mathrm{LB}^i$, so APC$_1$ not $\mathrm{LB}^3$ (LO Thm 1.2, Cor 1.4). Nothing on set theory in either source | sourced (statements). KO 2017, LO 2023. Same as the auditor |
| Formal complexity measures | finite gate set, size in input-literal copies: amortized size = max over the model's formal measures (RZ Thm 1.2, Thm 3.1) | none: no lower bound | formulas: the classical identity; comparator circuits: amortized size $O(n)$ (Cor 1.4, via Razborov 1992); circuits with fan-out: amortized size $0$ for every $f$ (printed p. 24), so nothing for unrestricted circuits | sourced (statements). Robere–Zuiddam 2021/22. Same as the auditor |

I differ from the auditor's table in no substantive entry. One point of form: for row 1 I
keep the source's slip visible (Thm 3.9 prints $n/2+d$; the derivation uses Cor 3.8).

## Not verified

- Row 1: Lemma 3.7 (Find et al.) and the case analysis of Li–Yang §4.1, on which the
  $d$-form rests. The disperser constructions.
- Row 2: Kannan 1982 and Karp–Lipton STOC 1980, not opened; Kannan's exact class
  ($\Sigma_2$ or $\Sigma_2\cap\Pi_2$) and year (1982 or 1984). "Relativizes": derived.
- Row 3: IKW Theorems 12, 13, 23, Lemma 17, Corollary 9; Williams' SAT algorithm; Williams
  STOC 2014 (ACC∘THR). Whether the easy-witness lemma alone relativizes.
- Row 4: the appendix induction of TR07-036; Buss–Williams beyond p. 5. Relativization.
- Row 5: BSW §6.1; Urquhart 1987.
- Row 6: Bresler–Huang §§5–6; Yung 2024 beyond the abstract and p. 6.
- Row 7: KPT 1991, Santhanam–Williams; LO's proofs.
- Row 8: proofs of Theorems 1.2, 3.1, 3.5; Razborov 1992; revision 1 of TR21-035.
- Journal numberings of the preprints read.
- The reported $3.5n$ bound: not found.
