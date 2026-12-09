# R-02. Statement sheet: natural proofs for formulas

Scout run of 9 Dec 2026. Status claimed: sourced for Razborov, Rudich (author copy of the
journal version, read in full); sourced at the depth "sections" for the other sources, as
given per row. Everything marked "scout's remark" or "my reading" is my own and is
unaudited. No proofs. No ranking. No verdict on any hypothesis.

Notation. $F_n$ is the set of Boolean functions on $n$ variables; $N=2^n$. $\mathsf{P/poly}$,
$\mathsf{NC}^1$, $\mathsf{TC}^0$, $\mathsf{AC}^0[m]$ are non-uniform unless said. A PRF is a
pseudo-random function family. "Formula" without a basis is the source's own word.

## 0. Identification and versions

### Razborov, Rudich, "Natural proofs"

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference, STOC 1994, pp. 204 to 213 | doi 10.1145/195058.195134 (Crossref: "Natural proofs", Razborov, Rudich, 1994; match) | 1994 | Unpaywall: closed. The ACM page refused an automated fetch (HTTP 403) | no |
| Report, ECCC TR94-010 | eccc.weizmann.ac.il/report/1994/010 | report page: published 12 Dec 1994; no revisions listed. Title page: "Received December ..., 1994" (day not legible at 80 dpi). No date in the file's metadata (producer "ESP Ghostscript 7.05") | yes | yes; compared on page images (pp. 1, 9, 12, 13, 14, 19) |
| Journal, J. Comput. Syst. Sci. 55(1):24 to 35 | doi 10.1006/jcss.1997.1494 (Crossref: "Natural Proofs", Razborov, Rudich, August 1997; match) | Aug 1997 | Crossref licence: Elsevier open-archive licence from 17 Jul 2013; Unpaywall: "bronze". ScienceDirect refused an automated fetch (HTTP 403) | no |
| Author copy of the journal version, Razborov's page, `files/int.ps`, 26 pp. | people.cs.uchicago.edu/~razborov/files/int.ps; the page lists it as JCSS 55(1), 1997, pp. 24 to 35 | title page "September 11, 1999"; PostScript CreationDate 11 Sep 1999 | yes | **yes, read in full** (all six sections, acknowledgements, references) |

**Version read.** The author copy. It thanks "both anonymous referees of the journal
version" (p. 23). My reading: it is the journal text as typeset by the authors. Whether it
differs from the printed JCSS pages is **not determined**: the JCSS PDF was not opened.
The printed JCSS version is listed for the owner (open archive exists, automated fetch
refused). All page numbers below are those of the author copy.

**Differences seen in both files (ECCC and author copy).**
- Theorem 4.1. ECCC p. 12: "Assume that there exists a lower bound proof which is
  $P/poly$-natural against $P/poly$. Then for every polynomial time computable
  $G_k:\{0,1\}^k\to\{0,1\}^{2k}$, $H(G_k)\le 2^{k^{o(1)}}$", followed by "Equivalently, if
  $2^{n^\epsilon}$-hard functions exist ...". Author copy p. 15: "unless $H(G_k)\le
  2^{k^{o(1)}}$ for every pseudo-random generator $G_k$ ... in $P/poly$", followed by "In
  particular". In ECCC the hardness of $G_n:\{0,1\}^n\to\{0,1\}^{2n}$ is defined with
  index $n$.
- Quasi-polynomial constructivity. ECCC: footnote 6 to Theorem 4.1 (p. 12), crediting
  Razborov. Author copy: a paragraph after Theorem 4.3 and a separate Theorem 4.4 (p. 17).
  ECCC p. 14 has only the first sentence of that paragraph.
- ECCC Section 4.1 is titled "Natural proofs are nor applicable ..." (typo); the author
  copy has "not".
- The conclusion with the $\mathsf{NC}^1$, $\mathsf{TC}^0$ paragraph is present in both
  (ECCC p. 19, citing [12] for subset sum; author copy p. 22, citing [16]).
- Other differences: **not determined**. The ECCC text layer is not machine-readable
  (Type 3 fonts); I compared six pages as images only.

### Naor, Reingold, "Number-theoretic constructions of efficient pseudo-random functions"

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference, FOCS 1997, pp. 458 to 467 | doi 10.1109/SFCS.1997.646134 (Crossref: title, Naor, Reingold; year field empty, the proceedings name the 38th FOCS) | 1997 | not found | no |
| Journal, J. ACM 51(2):231 to 262 | doi 10.1145/972639.972643 (Crossref: title, Naor, Reingold, March 2004; match) | Mar 2004 | Unpaywall: closed | no |
| Author copy on Naor's page, `PAPERS/gdh.ps`, 34 pp. | Naor's abstract page `gdh_abs.html`. The live site reset the connection; opened through the Internet Archive snapshot of 4 Oct 2026 | PostScript title "jacm.dvi", CreationDate 23 Apr 2003 | yes (archived copy of an open page) | yes; read: Sections 1 (pp. 1 to 6), 3.1 (Assumption 3.1), 4.1, 4.3, 5 (statements) |

Version read: the author copy, file named "jacm". Differences from the printed JACM:
**not determined**. A third-party PDF of the JACM pages turned up in a search on a site
that is neither the publisher nor an author; I did not use it.

### Other sources opened

| Source | Identifier checked | Version opened | Read |
| --- | --- | --- | --- |
| Naor, Reingold, Rosen, Pseudorandom functions and factoring | doi 10.1137/S0097539701389257 (Crossref: SICOMP 31(5):1383 to 1404, Jan 2002; match). STOC 2000 version not resolved | author copy `prff.ps` on Naor's page, dated May 9, 2001, via the Internet Archive | title page; text layer searched for "TC", "NC", "natural" |
| Banerjee, Peikert, Rosen, Pseudorandom functions and lattices | doi 10.1007/978-3-642-29011-4_42 (Crossref: EUROCRYPT 2012, LNCS, pp. 719 to 737; match; Unpaywall closed). ePrint 2011/401, received 28 Jul 2011, last of 2 revisions 10 Aug 2011, licence CC BY | ePrint version dated August 10, 2011. ePrint refused an automated fetch (403); opened through the Internet Archive snapshot of 20 Apr 2026 | pp. 1 to 6, 14 to 17 |
| Miles, Viola, Substitution-permutation networks, pseudorandom functions, and natural proofs | doi 10.1145/2792978 (Crossref: J. ACM 62(6), 2015; match; Unpaywall bronze at ACM, not fetched) | author copy on Viola's page `papers/spn.pdf`, dated August 20, 2015, 33 pp. | pp. 1 to 4; Candidate 3 passages pp. 10 to 11, 19 by text search |
| Fan, Li, Yang, The exact complexity of pseudorandom functions and the black-box natural proof barrier ... | ECCC TR21-125: original 29 Aug 2021, titled "... and Tight Barriers to Lower Bound Proofs"; revision 1 of 12 Jun 2022 with the longer title. doi 10.1145/3519935.3520010 (STOC 2022, pp. 962 to 975; Crossref match). doi 10.1137/22M1537515 (SICOMP, special issue, issued 4 Dec 2026 per Crossref, pp. STOC22-366 to STOC22-423; Unpaywall closed) | ECCC revision 1, 62 pp. | pp. 1 to 10, 15 to 23 (Section 3), Corollary 6.2 (p. 37) |
| Allender, Koucký 2010 | doi 10.1145/1706591.1706594 (resolved in Appendix D; the audited sheet M-01 records the versions) | author copy J-a, already in `sources/pdf/` | Section 8, pp. 30 to 32, read myself |
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam 2022 | doi 10.1145/3538391 (resolved in M-06) | version of record, already in `sources/pdf/` | pp. 25:3 to 25:6, read myself |
| Gavinsky, Meir, Weinstein, Wigderson 2017 | doi 10.1137/15M1018319 (Appendix D) | published SICOMP pages on the IAS site, already in `sources/pdf/` | p. 115 with footnote 4 |
| Ignatiev, Mihajlin, Smal, Super-cubic lower bound for generalized Karchmer-Wigderson games | ECCC TR22-016, revision 1 dated December 6, 2022 | revision 1 | p. 2 |

### Located, not opened (for the owner)

- Krause, Lucks, "Pseudorandom functions in $TC^0$ and cryptographic limitations to
  proving lower bounds", Computational Complexity 10(4), 2001, doi 10.1007/s000370100002
  (Crossref match; Unpaywall closed). Conference version STACS 2001, doi
  10.1007/3-540-44693-1_37 (closed). No open copy found. Statements about it below are
  only as other sources report them.
- Impagliazzo, Naor, "Efficient cryptographic schemes provably as secure as subset sum":
  FOCS 1989, doi 10.1109/SFCS.1989.63484; J. Cryptology 1996, doi 10.1007/BF00189260
  (Crossref also lists 10.1007/s001459900012 with the same title). Cited by Razborov,
  Rudich for a $\mathsf{TC}^0$ PRF. Not opened (time).
- Kharitonov 1993 (cited by Naor, Reingold p. 6): not located.
- Naor, Reingold, "Synthesizers and their application to the parallel construction of
  pseudo-random functions", JCSS 58(2):336 to 375, 1999, doi 10.1006/jcss.1998.1618
  (Crossref match). Not opened.
- The JCSS print of Razborov, Rudich; the JACM print of Naor, Reingold; the SICOMP
  version of Fan, Li, Yang (later than the version read; closed).

## 1. Razborov, Rudich: the definitions

All in the author copy.

**Combinatorial property** (Section 2.1, p. 3). A sequence $\{C_n\subseteq F_n\mid n\in\omega\}$.
$f_n$ has the property iff $f_n\in C_n$.

**Natural** (Section 2.1, pp. 3 to 4, default parameters). $C_n$ is natural if it contains a
subset $C_n^*$ with:
- Constructivity: the predicate $f_n\in C_n^*$ is in $\mathsf P$, that is, computable in
  time polynomial in the truth table of $f_n$, a string of length $2^n$.
- Largeness: $|C_n^*|\ge 2^{-O(n)}\cdot|F_n|$.

**Useful against $\mathsf{P/poly}$** (p. 4). For every sequence $f_1,f_2,\dots$ with
$f_n\in C_n$, and every constant $k$: for all sufficiently large $n$, the circuit size of
$f_n$ exceeds $n^k$.

**Natural proof against $\mathsf{P/poly}$** (p. 4). A proof that some function lacks
polynomial-size circuits which "contains, more or less explicitly", the definition of a
natural property useful against $\mathsf{P/poly}$. The paper says this notion is not
precise; its theorems are to be read as statements on natural combinatorial properties
(p. 4).

**$\Gamma$-natural with density $\delta_n$; useful against $\Lambda$** (Section 2.2, p. 7).
$\Gamma,\Lambda$ are complexity classes. $C_n$ is $\Gamma$-natural with density $\delta_n$
if it contains $C_n^*\subseteq C_n$ with:
- Constructivity: $f_n\in C_n^*$ is computable in $\Gamma$, on the truth table ($2^n$ bits).
- Largeness: $|C_n^*|\ge\delta_n\cdot|F_n|$.

$C_n$ is useful against $\Lambda$ if: for every sequence $f_n$ such that $f_n\in C_n$ for
infinitely many $n$, $\{f_n\}\notin\Lambda$. A lower-bound proof that an explicit function
is not in $\Lambda$ is $\Gamma$-natural against $\Lambda$ with density $\delta_n$ if it
states such a property useful against $\Lambda$. Defaults (p. 7): $\Gamma=\mathsf P$,
$\Lambda=\mathsf{P/poly}$, $\delta_n=2^{-O(n)}$. Scout's remark: the usefulness clause of
Section 2.2 ("infinitely often") is stated differently from that of Section 2.1 ("for
sufficiently large $n$"); the paper does not compare them.

**Hardness of a generator** (Section 4, p. 15). For $G_k:\{0,1\}^k\to\{0,1\}^{2k}$,
$H(G_k)$ is the least $S$ such that some circuit $C$ of size $\le S$ has
$|\mathbf P[C(G_k(x))=1]-\mathbf P[C(y)=1]|\ge 1/S$, with $x$ uniform in $\{0,1\}^k$, $y$
uniform in $\{0,1\}^{2k}$.

**$\tilde P/qpoly$** (p. 17). Non-uniform circuits of size $n^{\log^{O(1)}n}$.

**Half-exponential** (Section 4.1, p. 18). $t(n)$ non-decreasing with
$t^{-1}(n^C)\le o(\log t(n))$ for every $C>0$, where $t^{-1}(n)=\max\{x\mid t(x)\le n\}$.
Example given: $2^{2^{\sqrt{\log n}}}$ is half-exponential, $2^{(\log n)^C}$ is not
(pp. 18 to 19; formulas from the extracted text only).

**Formal complexity measure** (Section 5, pp. 19 to 20). An integer-valued $\mu$ on $F_n$
with $\mu(f)\le 1$ for $f$ a literal $x_i$ or $\neg x_i$, and $\mu(f*g)\le\mu(f)+\mu(g)$ for
all $f,g$ and $*\in\{\wedge,\vee\}$. The paper says $\mu(f)$ is then a lower bound on the
formula size of $f$ (p. 20). (The inequality sign on p. 19 is from the extracted text only.)

## 2. Razborov, Rudich: the main theorems

**Theorem 4.1** (p. 15). There is no lower-bound proof which is $\mathsf{P/poly}$-natural
against $\mathsf{P/poly}$, unless $H(G_k)\le 2^{k^{o(1)}}$ for every pseudo-random
generator $G_k:\{0,1\}^k\to\{0,1\}^{2k}$ in $\mathsf{P/poly}$.
- Hypothesis on the property: constructive in $\mathsf{P/poly}$ (non-uniform circuits
  polynomial in $2^n$), largeness $2^{-O(n)}$ (the default), useful against
  $\mathsf{P/poly}$ (every polynomial bound).
- Strength of the assumption: one generator in $\mathsf{P/poly}$ with
  $H(G_k)>2^{k^{\epsilon}}$ for some $\epsilon>0$ (my reading of the negation of
  "$2^{k^{o(1)}}$"; the paper says: "In particular, if $2^{n^\epsilon}$-hard functions
  exist then there is no $P/poly$-natural proof (against $P/poly$)", p. 15).
- The proof (pp. 15 to 16) builds from $G_k$ the function generator of Goldreich,
  Goldwasser, Micali with $n=\lceil k^\epsilon\rceil$ and obtains $H(G_k)\le 2^{O(n)}\le
  2^{O(k^\epsilon)}$ for every $\epsilon>0$. Quantifiers: for every polynomial-time
  computable generator; $\epsilon$ arbitrary.
- What "no natural proof" means: no natural combinatorial property with these parameters
  exists (p. 4).
- The default of Section 2.1 asks constructivity in $\mathsf P$; the theorem allows
  $\mathsf{P/poly}$ (scout's remark: a larger class, so a stronger statement).

**Theorem 4.2** (p. 16). For every integer $d$ there is a family $G_{n,s}\subseteq F_n$,
seed $s$ of length polynomial in $n$, with $G_{n,s}\in\mathsf{AC}^0[2]$, such that for every
depth-$d$ circuit family $C_n:F_n\to\{0,1\}$ of size polynomial in $2^n$:
$|\mathbf P[C_n(f_n)=1]-\mathbf P[C_n(G_{n,s})=1]|<2^{-\omega(n)}$. Attributed to an "easy
analysis" of Nisan's generator. Unconditional.

**Theorem 4.3** (p. 17). There is no lower-bound proof which is $\mathsf{AC}^0$-natural
against $\mathsf{AC}^0[2]$. Unconditional.

**General remark** (p. 17). Whenever a class $\Lambda$ contains pseudo-random function
generators "sufficiently secure against $\Gamma$-attack", there is no $\Gamma$-natural proof
against $\Lambda$. Theorems 4.1 and 4.3 remain valid with $\Gamma$ the class of
quasi-polynomial-size circuits. Stated without proof ("it is clear from the above proofs").
"Sufficiently secure" is not quantified in the source.

**Theorem 4.4** (p. 17). As Theorem 4.1 with $\tilde P/qpoly$-natural in place of
$\mathsf{P/poly}$-natural (constructivity by circuits of size $N^{\log^{O(1)}N}$, $N=2^n$),
against $\mathsf{P/poly}$, same condition on generators.

**Theorem 4.5** (p. 18). Let $t$ be half-exponential. There is no property $C_n$ useful
against $\mathrm{SIZE}(t(n))$, with $\mathsf{P/poly}$-constructivity and largeness, such that
$\bigcup_n C_n$ contains infinitely many of the functions $B_{p,g}$ (the hard bit of the
discrete logarithm, Blum, Micali). Unconditional. The paper adds (p. 19) that the proof
works for any functions polynomial-time non-uniformly Turing reducible to the discrete
logarithm.

**Corollary 4.6** (p. 19). The same with usefulness against
$\bigcap_{\epsilon>0}\mathrm{SIZE}(2^{n^\epsilon})$.

**Theorem 5.1** (p. 20). Let $\mu$ be a formal complexity measure on $F_n$ and $\mu(f)=t$
for some $f\in F_n$. Then (a) $\mu(g)\ge t/4$ for at least a $1/4$ fraction of $g\in F_n$;
(b) for every $\epsilon=\epsilon(n)$, for at least a $(1-\epsilon)$ fraction of $g\in F_n$,
$\mu(g)\ge\Omega\big(t/(n+\log\frac1\epsilon)^2\big)-n$. The paper draws (p. 20): every
property based on such a measure satisfies largeness. It gives no constructivity for such
properties.

**Theorem 5.2** (p. 20) and **Lemma 5.3** (p. 21): the Boolean-algebra statements behind
Theorem 5.1. (a) If $S\subseteq B$, $B$ with $N$ atoms, $|S|>\frac34|B|$, every element is
$(s_1\wedge s_2)\vee(s_3\wedge s_4)$ with $s_i\in S$. (b) If $S$ contains all atoms and
coatoms, every element is $\bigvee_{i\le\ell}\bigwedge_{j\le\ell}s_{ij}$ with $s_{ij}\in S$
and $\ell\le O(\log\frac{N|B|}{|S|})$. Lemma 5.3: some $S_0\subseteq S$ of size $O(\log N)$
has $\bigwedge S_0$ with at most $O(\log\frac{|B|}{|S|})$ atoms.

## 3. Razborov, Rudich on particular proofs

| Bound (as the paper states it) | Model | Property used | Class of constructivity said | Page | Formulas or depth |
| --- | --- | --- | --- | --- | --- |
| Parity not in $\mathsf{AC}^0$ (Furst, Saxe, Sipser; Ajtai; Yao; Håstad thesis 1986) | constant-depth unbounded fan-in | no restriction leaving the "appropriate" number $k$ of variables free makes $f_n$ constant; $C_n^*=C_n$ | $\mathsf{AC}^0$ (depth 3, size polynomial in $2^n$); largeness by counting | 7 to 8 | depth (constant) |
| $\mathsf{AC}^0[q]$ bounds, $q$ a prime power (Razborov, Smolensky, Barrington) | constant depth with MOD-$q$ gates | rank of a GF(2)-linear image of $f$ is large | $\mathsf{NC}^2$ | 8 | depth |
| Smolensky, parity not in small $\mathsf{AC}^0[3]$ | as above | $\dim(f_nL+L)\ge N(1/2+\epsilon)$ with $\epsilon=1/4$, $L$ the polynomials of degree $<n/2$ | $\mathsf{NC}^2$; density $\ge 1/2$ | 8 to 11 | depth |
| Aspnes, Beigel, Furst, Rudich: small constant-depth circuits with one majority gate do not approximate parity | constant depth plus one majority gate | weak degree $d_w(f)$ above a threshold | $\mathsf P$ (linear programming); paper doubts an $\mathsf{NC}$ choice. Theorem 3.1: $\mathbf P[d_w(f_n)\ge n/20]>1-2^{-2^{\Omega(n)}}$ | 11 to 12 | depth |
| Andreev; improved by Nisan, Impagliazzo and Paterson, Zwick; Håstad "nearly optimal lower bound (almost $n^3$) of the formula size for Andreev's function" | formulas (basis not named in the section; scout's remark: the cited works are on De Morgan formulas) | $C_{2n}$: some restriction of the $b$'s such that every extension leaving a free variable in each group of $a$'s gives a formula of size $\Omega(n/\log n)$; shrinkage factor $T=\tilde\Omega(n^2)$ | $\mathsf{AC}^0$ (heading "$AC^0$-natural"); constructivity "easy" since there are $2^{O(n)}$ formulas of size $<n/\log n$; largeness "easy to prove" | 12 to 13 | **formulas** |
| Hajnal, Maass, Pudlák, Szegedy, Turán: inner product needs exponential-size depth-2 threshold circuits | depth-2 threshold | matrix of $f$ "almost Hadamard" | $\mathsf{TC}^0$ | 13 to 14 | depth |
| Razborov 1990; Karchmer, Wigderson (span programs): size $\Omega(n\alpha(n))$ for symmetric functions | switching-and-rectifier networks, nondeterministic branching programs | a restriction-extension property built on a MINIMUM COVER characterization | $\mathsf{AC}^0$ | 14 | no (branching programs) |

Rule 4 for the rows above. Uniformity: the paper's classes are non-uniform (p. 3). Size
measure: the paper's words ("size", "formula size", "formula complexity"); leaves or gates
not stated in the source. Basis of the formulas in Section 3.4: not stated in the source.
Depth: as in the column "Model".

The paper says (p. 7) that for most known arguments $\Gamma$ can be restricted to
$\mathsf{NC}^2$ or lower, and (p. 7) that it is "unaware of a lower bound proof" for which it
cannot exhibit a $\mathsf P$-natural $C_n^*$ of density close to one. Monotone bounds are
named as an exception (p. 6): no workable notion of a random monotone function, so no
analogue of largeness. Counting arguments are "presumably not" natural (p. 6).

## 4. What Razborov, Rudich say about formulas, $\mathsf{NC}^1$ and $\mathsf{TC}^0$

- Formulas: the row of Section 3.4 above (pp. 12 to 13); Section 5 (pp. 19 to 21) on
  formal complexity measures, which the paper says bound formula size and cover "many known
  lower bounds, both for monotone and non-monotone formulae" (p. 20). The paper names no
  particular measure there; it cites Wegener's book, Section 8.8, and Razborov 1992.
- $\mathsf{NC}^1$, $\mathsf{TC}^0$: only in the conclusion (p. 22). A natural proof against
  a class $\Lambda$ "implicitly shows" that $\Lambda$ contains no strong pseudo-random
  function generators. "Even a natural proof against $NC^1$ (or $TC^0$) becomes difficult or
  impossible." Impagliazzo, Naor "argued based on the hardness of subset sum that a
  pseudo-random function should exist in $TC^0\subseteq NC^1$". The paper calls "plausible"
  the conjecture that some $f\in\mathsf{NC}^1$ (or $\mathsf{TC}^0$) makes
  $G_{n,s}(x)=f(s\#x)$ a pseudo-random function generator, and says a natural proof of
  $\mathsf P\ne\mathsf{NC}^1$ or $\mathsf P\ne\mathsf{TC}^0$ would break it.
- What it leaves open, with the security level: the conclusion does not say how secure the
  generator must be, nor against which $\Gamma$. No theorem of the paper is stated for
  $\mathsf{NC}^1$, $\mathsf{TC}^0$ or formulas. The paper does not identify $\mathsf{NC}^1$
  with polynomial-size formulas. Open problem named on pp. 9 to 10: whether a polynomial-size
  circuit decides if a truth table is well approximated by a low-degree polynomial over
  $\mathbb Z_3$. I found no later item of the paper that settles it.

## 5. Pseudo-random functions in $\mathsf{NC}^1$ and $\mathsf{TC}^0$

| Source | Number, page | Assumption, with strength | Class, uniformity | Security claimed | Natural-proofs consequence drawn by the source |
| --- | --- | --- | --- | --- | --- |
| Naor, Reingold (author copy of JACM) | Construction 4.1 (p. 14): key $\langle P,Q,g,\vec a\rangle$, $P$ an $n$-bit prime, $Q\mid P-1$ prime, $g$ of order $Q$, $\vec a\in Z_Q^{n+1}$; $f(x)=(g^{a_0})^{\prod_{x_i=1}a_i}$. Theorem 4.1 (p. 15); Theorem 4.3 (p. 16, for the hashed Construction 4.2) | Assumption 3.1 (p. 12), decisional Diffie-Hellman: every probabilistic polynomial-time algorithm has advantage $<1/n^c$ for every constant $c$ and almost all $n$, over $\langle P,Q,g\rangle\sim IG(1^n)$ | Theorem 4.5 (p. 21): there are a polynomial $p$ and an integer such that for every $n$ and every $f\in F_n$ a threshold circuit of that constant depth and size $\le p(n)$ computes $f$ (the statement names the integer $i$ and the depth $d$; as printed). After preprocessing of the key ($g^{2^i}$). Per key, so non-uniform in the key (my reading). Pages 21 to 22: depth 5 with more preprocessing; Krause, Lucks reduce it to four; "pseudo-random functions cannot be evaluated in $TC^0_2$" (citing Krause, Lucks); open: PRFs in $TC^0_3$ (not settled in the sections read; the rest of the paper not checked) | Theorem 4.1: polynomial-time oracle distinguishers have advantage $<1/n^c$; "moreover", a time-$t$ distinguisher with advantage $\epsilon$ gives a time $\mathrm{poly}(n)\cdot t$ algorithm against DDH with advantage $\epsilon/n$ | **Yes, p. 6**: if GDH holds against a subexponential-time adversary (in particular if factoring is sufficiently hard), "there are no Natural Proofs for separating $TC^0$ from $P/poly$". It adds that a similar result under factoring can be extracted from Kharitonov |
| Naor, Reingold, Section 5 | Construction 5.1; Theorem 5.2 (GDH); Theorem 5.4 (GDH in $Z_N^*$); Theorem 5.5 and Corollary 5.6 (factoring), pp. 22 to 28 | Assumption 5.1, generalized Diffie-Hellman, polynomial-time oracle adversaries; Corollary 5.6: if the Construction 5.2 family is not an efficiently computable PRF ensemble, a polynomial-time algorithm factors $N=PQ\sim FIG(1^n)$ with probability $>1/n^c$ for infinitely many $n$ | Remark 4.3 (p. 22): "similar analysis holds" for depth | as in the theorems | the p. 6 statement above names GDH and factoring |
| Naor, Reingold, Rosen (author copy of SICOMP) | not determined | factoring Blum integers (Assumption 4.1, Theorem 5.1, by text search) | no class claim found: the text layer has no "TC" or "NC" (searched) | not recorded | none found (searched "natural") |
| Banerjee, Peikert, Rosen (ePrint, Aug 2011) | Definition 5.1 (p. 16): $F_{A,\{S_i\}}(x)=\lfloor A^t\prod_{i=1}^k S_i^{x_i}\rceil_p$. Theorem 5.2 (p. 17) | $S_i$ entries from $D_{\mathbb Z,r}$; $q\ge p\cdot k(Cr\sqrt n)^k\cdot n^{\omega(1)}$; hardness of decision-LWE$_{n,q,\chi}$. Theorem 5.3: ring version, $q\ge p\cdot k(r\sqrt n\cdot\omega(\sqrt{\log n}))^k\cdot n^{\omega(1)}$, decision-RLWE. (The theorem says "Definition 5.2"; the definition printed is 5.1.) | Section 5.2 (p. 17): the matrix version "at worst" in $\mathsf{TC}^1$; the ring version, with preprocessing, in $\mathsf{TC}^0$ "matching (asymptotically)" Naor, Reingold and Naor, Reingold, Rosen. Section 4.3, "Efficiency" (pp. 14 to 15): the synthesizer in $\mathsf{TC}^0$; the tree PRF in $\mathsf{TC}^1$. P. 16: matrix multi-product in $\mathsf{TC}^0$ would give $\mathsf{TC}^0=\mathsf{NC}^1$ | pseudorandom against efficient adversaries (polynomial). P. 3: LWR "may be exponentially hard" for $p=\mathrm{poly}(n)$, stated as the state of attacks, not proved | none found in pp. 1 to 6, 14 to 17; text layer searched for "natural proof", "Razborov": none |
| Miles, Viola (author copy of JACM) | Candidate 3 (pp. 10, 19); Theorem 3.4 (p. 11): $(3,2^{-\Omega(n)})$-wise independence | security conjectured, not proved from a standard assumption; the paper proves resistance to some attacks (abstract, p. 1) | $\mathsf{TC}^0$ circuits of size $n^{1+\epsilon}$, depth $d(\epsilon)$, key length $O(n)$ (pp. 4, 19) | conjectured exponential | **Yes, pp. 3 to 4**: see item 7 |
| Krause, Lucks 2001 | not opened | not read | reported by Naor, Reingold p. 21 (depth four for the Naor, Reingold functions) and by Fan, Li, Yang p. 10 (no PRFs in unweighted depth-2 threshold circuits) | not read | title names "cryptographic limitations to proving lower bounds"; content not read |
| Impagliazzo, Naor (subset sum) | not opened | subset sum, as Razborov, Rudich p. 22 report | $\mathsf{TC}^0$, as Razborov, Rudich p. 22 report | not read | not read |
| Fan, Li, Yang (ECCC rev. 1) | Corollary 6.2 (p. 37); Theorem 1.1 (p. 5, informal) | existence of a PRF in $\mathsf{NC}^1$ (resp. uniform); security: probabilistic $s(n)$-time oracle adversary, polynomial by default (p. 3) | $\mathsf{NC}^1$ PRF of size $2n+o(n)$ and depth $(1+\varepsilon)\log n$ for every $\varepsilon>0$. Theorem 1.1: from a depth-$d_0$ $\mathsf{TC}^0$ PRF, for $d\ge d_0+4$ a depth-$d$ $\mathsf{TC}^0$ PRF with $n^{1+c\phi^{-d}}$ wires, $\phi=(1+\sqrt5)/2$. Uniform if the original is (p. 5) | as the input PRF | **Yes**: black-box natural proofs, item 6 and item 7 |

What the sources say is the standard assumption for $\mathsf{TC}^0$ and $\mathsf{NC}^1$:
- Fan, Li, Yang p. 3: candidates in $\mathsf{NC}^1$, $\mathsf{TC}^0$ or even
  $\mathsf{AC}^0[2]$ of polynomial size "follow from standard assumptions like Decisional
  Diffie-Hellman or Ring Learning-with-Error" [NRR00; NR04; BPR12; Vio15]. P. 10: from DDH,
  PRFs in $\mathsf{TC}^0$ [NR04; NRR00]; with a sub-exponential assumption, in
  $\mathsf{AC}^0[2]$ with quasi-polynomial security [Vio15].
- Miles, Viola p. 3: [NR04] and [BPR12] are implementable in $\mathsf{TC}^0$, with seed
  length $s=O(n^2)$ and hardness $2^{\Omega(n)}$ "under certain conjectures related to
  elliptic curves (for [NR04]) and lattices (for [BPR12])".
- Allender, Koucký p. 30: the Naor, Reingold generator is "a good candidate" computable in
  $\mathsf{TC}^0$; for $\mathsf{TC}^0$ the barrier is "a serious impediment".
- Scout's remark: Fan, Li, Yang cite [NRR00] for $\mathsf{TC}^0$; in the Naor, Reingold,
  Rosen author copy I found no class claim by text search. Not resolved here.

## 6. Which formula bounds the literature calls natural, or not

The judgment in each row is the source's. I make none.

| Bound | Source, place | What it says |
| --- | --- | --- |
| Shrinkage bounds for Andreev's function (Andreev; Nisan, Impagliazzo; Paterson, Zwick; Håstad, almost $n^3$) | Razborov, Rudich, Section 3.4, pp. 12 to 13 | heading "Lower bounds on formula size: $AC^0$-natural"; property and constructivity as in item 3 |
| Håstad's nearly cubic formula bound | Allender, Koucký J-a, Section 8, p. 31 | names it with the Impagliazzo, Paturi, Saks bound: "These are natural proofs" |
| Cubic bounds for $U_2$ (De Morgan) formulas [And87; IN93; PZ93; Hås98; Tal14] | Fan, Li, Yang, p. 20 | "natural in the sense of [RR97]". They do not seem black-box natural, the paper says, because they use non-constructive counting on particular functions. The underlying shrinkage exponent is black-box natural against probabilistic $U_2$-formulas of size $n^{2+\varepsilon}$ |
| Formula bounds for Andreev functions [And87; Hås98; Tal14] | Fan, Li, Yang, p. 8 | among techniques "not being black-box natural (at least in our eyes)" |
| Tal's shrinkage theorem (expected size $O(p^2L+p\sqrt L)$) | Fan, Li, Yang, p. 22 | "This property is black-box natural": simulate restrictions with $p=n^{o(1)-1}$ and test for a constant |
| Shrinkage of $U_2$-formulas, switching lemma | Fan, Li, Yang, p. 18 | imply PRF distinguishers "much more efficient than the requirements of natural proofs" |
| Nechiporuk's quadratic bound for $B_2$ (full binary basis) formulas | Fan, Li, Yang, p. 20 | "natural in the sense of [RR97]", not seemingly black-box natural (same sentence as above); shrinkage gives black-box naturalness against probabilistic $B_2$-formulas of size $n^{1+\varepsilon}$ |
| Formula-type bounds in the magnification frontiers of Chen and others: B3 ($\mathrm{InnerProduct}\notin\mathrm{Formula\text{-}XOR}[N^{1.99}]$), C3 ($\mathrm{PARITY}\notin N^{0.01}\text{-Almost-Formula}[N^{1.01}]$), D3.1 ($\mathrm{Andreev}_N\notin\mathrm{GapAND}_{O(N)}\text{-Formula}[N^{2.99}]$), B4, C4 ($\mathrm{MCSP}\notin\mathrm{Formula}[N^{1.99}]$), D4 | Chen and others 2022, footnote 7, p. 25:6 (frontiers on pp. 25:3 to 25:4) | "lower bounds from HM frontiers A3–E3 and A4–D4 do naturalize"; B3 through learning algorithms of their [34]; C3 through Lemma 52 of [34] (functions approximable by formulas of size $n^{1.99}$ correlate with a parity) |
| Lower bounds from formal complexity measures | Razborov, Rudich, Theorem 5.1, p. 20 | any property based on such a measure satisfies largeness; nothing on constructivity |
| Khrapchenko's bound | none | no statement found after a search under: "Khrapchenko" with "natural proof", "natural property", "naturalize", "Razborov Rudich"; and in the full text of Razborov, Rudich (no mention of Khrapchenko; Section 5 is general) |
| Bounds through the communication task of a function (Karchmer, Wigderson) | none for a proved bound | no statement found for a proved bound after a search under: "Karchmer-Wigderson" with "natural proofs", "naturalize", "natural property". Found only on the KRW route (a conjectured route, not a bound): Gavinsky, Meir, Weinstein, Wigderson p. 115 and footnote 4, the argument "does not seem to fall into the framework of 'natural proofs'", it "seems" to violate largeness (a lower bound for one artificial function); Ignatiev, Mihajlin, Smal p. 2, it "does not seem to break" natural proofs, the function "is very special, so the argument does not satisfy 'largeness'" |
| Nechiporuk's bound for branching programs | none | no statement found after a search under: "Nechiporuk" or "Neciporuk" with "natural proof", "natural property", "naturalizes". Scout's remark: Razborov, Rudich p. 14 treat switching-and-rectifier networks through another method, not Nechiporuk's |

Rule 4 for the rows above, as the sources fix it. Fan, Li, Yang: $U_2$ is the binary basis
without XOR and its complement, "also known as de Morgan formulas"; $B_2$ is the full
binary basis (p. 7, footnote 3; p. 4, footnote 1); size measure "size" (leaves or gates not
stated in the source); non-uniform unless said (p. 5). Chen and others: Formula-XOR$[s]$
counts leaves, $s$ at most, each leaf an XOR of inputs (p. 25:3). Razborov, Rudich and
Allender, Koucký: basis and size measure not stated in the source.

## 7. Thresholds

What the sources state on the size up to which a natural proof can still reach. Rule 4:
each statement keeps the model of its source; "circuits" are fan-in-2 circuits over a
complete basis unless said. Size measure: Fan, Li, Yang write "size" for $B_2$ circuits
and "wires" for $\mathsf{TC}^0$ and $\mathsf{AC}^0[2]$ (Table 1, p. 4); for Miles, Viola
not checked. Uniformity: non-uniform unless said. Where a source leaves one of these
open: not stated in the source.

- Razborov, Rudich: the theorems are for super-polynomial bounds against
  $\mathsf{P/poly}$ (Theorems 4.1, 4.4) and, unconditionally, for usefulness against
  $\mathrm{SIZE}(t)$, $t$ half-exponential, or $\bigcap_\epsilon\mathrm{SIZE}(2^{n^\epsilon})$,
  for properties hitting infinitely many discrete-log bits (Theorem 4.5, Corollary 4.6).
  No fixed-polynomial threshold is stated.
- Allender, Koucký p. 31: the Razborov, Rudich argument needs one natural property useful
  against size $n^k$ "for every $k$"; bounds for fixed $k$ give PRF lower bounds "so weak as
  to be uninformative"; a QuasiP-natural property useful against $\mathsf{TC}^0$ circuits
  of size $O(n^{1.5})$ is exhibited (pp. 31 to 32), and "one can easily come up with a
  QuasiP-natural property that will be useful against any class of circuits of a fixed
  polynomial size".
- Miles, Viola p. 3: from PRFs of security $2^{s^{\Omega(1)}}$ in seed length $s$, with
  $s:=n^c$: "no natural proof exists against circuits of size $n^c$, for some constant
  $c\ge 2$". For superlinear circuit bounds one would need a PRF in linear-size circuits
  with key $O(n)$ and hardness $2^{n}$; "there is no explanation" yet why superlinear
  bounds cannot be proved. P. 3: Allender, Koucký's setting, $\mathsf{TC}^0$ of size
  $n^{1+\epsilon}$ and depth $d(\epsilon)$, is one "where the Natural Proofs barrier does not
  apply", since the [NR04, BPR12] PRFs need larger size. P. 4: assuming the exponential
  security of the candidates, Candidate 2 (quasilinear-size circuits) and Candidate 3
  ($\mathsf{TC}^0$, size $n^{1+\epsilon}$) narrow the gap.
- Fan, Li, Yang p. 3: with exponentially secure low-complexity candidates (e.g. [MV15]),
  "natural proofs may not be able to prove even weaker lower bounds, say $NP\not\subseteq
  SIZE[n\log^{10}n]$" (read on the page image). P. 18: with stronger assumptions [MV15],
  natural proofs are ruled out for $\mathsf{TC}^0_d$ with $n^{1+O(1/d)}$ wires and
  $\tilde O(n)$-size circuits.
- Fan, Li, Yang, black-box natural properties (definition p. 19: an oracle probabilistic
  polynomial-time algorithm accepts every $f\in P_n$ with probability $\ge 2/3$ and a random
  function with probability $\le 1/3$; usefulness as in Razborov, Rudich). Proposition 3.1
  (p. 20): if standard PRFs have $s(n)$-size $\mathcal C$-circuits, there is no black-box
  natural property against $s(n)$-size $\mathcal C$-circuits. Examples (p. 20): none
  against $\mathrm{SIZE}[2n+o(n)]$ if PRFs exist; none against $n^{1+\varepsilon}$-size
  $B_2$-formulas or $n^{2+\varepsilon}$-size $U_2$-formulas, every $\varepsilon>0$, if
  $\mathsf{NC}^1$ PRFs exist; none against depth-$d$ $\mathsf{TC}^0$ with
  $n^{1+O(\phi^{-d})}$ wires if $\mathsf{TC}^0$ PRFs exist. P. 19: standard PRFs can be
  built in "$n^{1.01}$ size $B_2$ formulas".
- On $n^{1+\varepsilon}$ bounds: the statements found are those of Miles, Viola p. 3
  (circuits; $\mathsf{TC}^0$) and of Fan, Li, Yang (black-box, $B_2$-formulas and circuits).
  On fixed-degree polynomial bounds: Allender, Koucký p. 31 and Miles, Viola p. 3 above.
- For Razborov-Rudich naturalness (truth-table access, time $2^{O(n)}$) against De Morgan
  formulas of a fixed size $n^{c}$: no source found that states a threshold exponent, after
  a search under: "natural proofs" with "formula size" and "threshold", "cubic", "super-cubic",
  "$n^{3+\varepsilon}$", "De Morgan formulas"; and in the full texts above.

## Seed check

### `e2/STATE.md` N19

1. "Under standard assumptions there are pseudo-random functions in $\mathsf{NC}^1$, even in
   $\mathsf{TC}^0$ (Naor, Reingold)." Split.
   - "in $\mathsf{TC}^0$ (Naor, Reingold)": **confirmed**. Naor, Reingold, Construction 4.1
     (p. 14), Theorem 4.1 (p. 15), Theorem 4.3 (p. 16) under DDH (Assumption 3.1, p. 12),
     and Theorem 4.5 (p. 21, $\mathsf{TC}^0$ after preprocessing of the key). Section 5 gives
     the same under GDH and factoring. Security is against polynomial-time adversaries.
   - "in $\mathsf{NC}^1$": **confirmed** as a consequence printed in the sources:
     Razborov, Rudich p. 22 write "$TC^0\subseteq NC^1$"; Naor, Reingold p. 21 cite Beame,
     Cook, Hoover for multiple product in $\mathsf{NC}^1$.
2. "Then no constructive and large property is useful against polynomial-size formulas
   (Razborov, Rudich)." **Corrected.** Razborov, Rudich prove no theorem for formulas or
   for $\mathsf{NC}^1$. Their Theorems 4.1 and 4.4 concern $\Lambda=\mathsf{P/poly}$. For
   $\mathsf{NC}^1$ and $\mathsf{TC}^0$ they write in the conclusion (p. 22) that a natural
   proof "becomes difficult or impossible", under a "plausible conjecture"; the general
   remark (p. 17) asks PRFs "sufficiently secure against $\Gamma$-attack", unquantified.
   The consequence for $\mathsf{TC}^0$ is drawn by Naor, Reingold (p. 6), and needs the
   assumption against a subexponential-time adversary: then "there are no Natural Proofs
   for separating $TC^0$ from $P/poly$". The phrase "polynomial-size formulas" is in
   neither source.
3. "By memory, the shrinkage bound is natural." **Confirmed.** Razborov, Rudich Section 3.4,
   pp. 12 to 13 ($\mathsf{AC}^0$-natural, for the bounds on Andreev's function up to Håstad's
   almost $n^3$). Also Allender, Koucký p. 31 and Fan, Li, Yang p. 20 (natural in the sense
   of Razborov, Rudich; not, it seems, black-box natural).

### `e2/STATE.md` N20 (only: does a source call the row's lemma natural)

| Row | Lemma | Statement found |
| --- | --- | --- |
| Circuits, full binary basis | gate elimination | none calls it natural. Fan, Li, Yang p. 8: "not being black-box natural (at least in our eyes)"; p. 20: the bounds above $2n$ "highly rely on a non-black-box procedure". Razborov, Rudich: gate elimination not discussed (read in full) |
| De Morgan formulas | shrinkage | natural: Razborov, Rudich pp. 12 to 13; Allender, Koucký p. 31; Fan, Li, Yang p. 20 |
| Formulas, full binary basis | Nechiporuk | natural "in the sense of [RR97]": Fan, Li, Yang p. 20 |
| Branching programs | Nechiporuk | no statement found (search terms in item 6) |
| Threshold circuits, depth $d$ | Impagliazzo, Paturi, Saks | natural: Allender, Koucký p. 31 ("These are natural proofs") |
| Unbounded fan-in, depth $d$ | switching lemma | $\mathsf{AC}^0$-natural: Razborov, Rudich pp. 7 to 8 (bounds of Furst, Saxe, Sipser, Yao, Håstad thesis); Fan, Li, Yang p. 18 (distinguishers more efficient than natural proofs require) |

### `e2/CHARTER.md` X2 (only what the sources say; no verdict)

- Fan, Li, Yang p. 20: assuming $\mathsf{NC}^1$ PRFs exist, no black-box natural property
  against $U_2$-formulas of size $n^{2+\varepsilon}$; the cubic bounds are natural in the
  sense of Razborov, Rudich but do not seem black-box natural.
- Razborov, Rudich p. 22: a natural proof against $\mathsf{NC}^1$ "becomes difficult or
  impossible", under a plausible conjecture; no size threshold given.
- Miles, Viola p. 3: no natural proof against circuits of size $n^c$ for some constant
  $c\ge2$, from PRFs of security $2^{s^{\Omega(1)}}$; nothing specific to formulas.
- Allender, Koucký p. 31: natural properties useful against any fixed polynomial size
  exist; the barrier needs one property for every $n^k$.
- Chen and others, footnote 7, p. 25:6: their formula-type frontier bounds naturalize.
- Gavinsky, Meir, Weinstein, Wigderson p. 115; Ignatiev, Mihajlin, Smal p. 2: the KRW
  route to super-polynomial formula bounds does not seem to fall in the framework
  (largeness).
- For Razborov-Rudich naturalness against De Morgan formulas above cubic size, no source
  states a threshold (search terms in item 7).

## Abstract against full text

- Razborov, Rudich. Abstract: under a hardness assumption natural proofs cannot prove
  super-polynomial bounds for general circuits. Full text: Theorem 4.1 asks
  $\mathsf{P/poly}$-constructivity and an exponentially hard generator,
  $H(G_k)>2^{k^{\epsilon}}$ (p. 15); the default definition asks only $\mathsf P$.
- Abstract: without the assumption, no exponential bounds for discrete log. Full text:
  "exponential" means usefulness against $\bigcap_{\epsilon>0}\mathrm{SIZE}(2^{n^\epsilon})$
  or against $\mathrm{SIZE}(t)$, $t$ half-exponential, and the property must contain
  infinitely many $B_{p,g}$ (Theorem 4.5, Corollary 4.6).
- Abstract: $\mathsf{AC}^0$-natural proofs cannot prove "the bounds of Razborov and
  Smolensky". Full text: Theorem 4.3 is for $\mathsf{AC}^0[2]$ only (p. 17). The
  introduction (p. 3) speaks of $\mathsf{AC}^0[q]$. My reading; the paper does not comment.
- Abstract: formal measures giving super-polynomial bounds for one function do so for
  almost all. Full text: Theorem 5.1 is quantitative, with losses $t/4$ on a $1/4$
  fraction, or $\Omega(t/(n+\log\frac1\epsilon)^2)-n$ on a $1-\epsilon$ fraction.
- Fan, Li, Yang. Abstract (rev. 1): "black-box natural proof barrier". Full text: black-box
  constructivity is oracle access in probabilistic polynomial time (p. 19); the formula
  consequences are drawn in the text (p. 20), not in the abstract.

## Not verified

- The printed JCSS version of Razborov, Rudich: not opened. Differences from the author
  copy not determined.
- ECCC TR94-010: compared on six page images only.
- Page images read: Razborov, Rudich author copy pp. 3, 4, 7, 12, 13, 15, 16, 17, 20, 22;
  ECCC pp. 1, 9, 12 to 14, 19; Naor, Reingold pp. 6, 14, 21, 22; Banerjee, Peikert, Rosen
  p. 16; Fan, Li, Yang pp. 3, 20. Formulas on every other page cited were taken from
  extracted text only: Razborov, Rudich pp. 5, 6, 8 to 11, 14, 18, 19, 21 (in particular
  the definitions of half-exponential and of formal complexity measure, the example
  $2^{2^{\sqrt{\log n}}}$); Naor, Reingold pp. 12, 15, 16, 22 to 28; Banerjee, Peikert,
  Rosen pp. 3, 5, 14, 15, 17 (Theorems 5.2, 5.3, the $\mathsf{TC}^0$/$\mathsf{TC}^1$
  superscripts); Miles, Viola pp. 1, 3, 4, 10, 11, 19; Fan, Li, Yang pp. 5, 8, 10, 17 to
  19, 22, 37; Allender, Koucký pp. 30 to 32; Chen and others pp. 25:3 to 25:6; Gavinsky and
  others p. 115; Ignatiev and others p. 2.
- Naor, Reingold, Theorem 4.5: the integer named "$i$" and the depth "$d$" are as printed;
  I did not resolve which constant the source means.
- Krause, Lucks; Impagliazzo, Naor; Kharitonov: not opened. Every statement about them is
  reported by another source.
- Naor, Reingold, Rosen: only the title page was read; the absence of a $\mathsf{TC}^0$
  claim rests on a text search.
- Miles, Viola: security of the candidates is conjectural in the source.
- The Internet Archive copies (Naor's page, the ePrint PDF) were taken as faithful copies
  of the open originals.
