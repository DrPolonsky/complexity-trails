# K-03a. The composition table, part 1

Scout run 1 of 8 Dec 2026. Revised in scout run 2 of the same day, after the first
audit (`ledger/2026-12-08-K-03a-auditor-1.md`); the changes are listed in
`ledger/2026-12-08-K-03a-scout-2.md`. Status claimed: sourced, at the read depth given
per paper in Section 0 and Section 7. Everything marked "scout's remark" or "scout's
reading" is my own and is unaudited. No proofs. Sources of the other half (de Rezende
and others, Meir 2025) are not read here; they belong to K-03b.

**Notation of this sheet.** $D$, $L$, $KW_f$ as in `e2/STATE.md`. $f\diamond g$ as in N4
and K-02 (1.9): outer function first. The papers differ in letters and order:

- Dinur, Meir and Koroth, Meir write $f\diamond g$ with $f\colon\{0,1\}^m\to\{0,1\}$
  outer and $g$ on $n$ bits inner. Same order as N4.
- Gavinsky, Meir, Weinstein, Wigderson (GMWW) write $g\diamond f$ with
  $g\colon\{0,1\}^m\to\{0,1\}$ **outer** and $f$ on $n$ bits inner (SICOMP Def. 1.1,
  p. 115). The rows below keep their letters and name outer and inner explicitly.
- Tal writes $f\circ g$, outer first (p. 12).
- Dinur, Meir and Koroth, Meir define $KW_f$ on $f^{-1}(0)\times f^{-1}(1)$ (Alice holds
  the 0-input). K-02 (1.3) records $R_f$ of Karchmer, Raz, Wigderson on
  $f^{-1}(1)\times f^{-1}(0)$. Scout's remark: the two differ only by the roles of the
  players.

## 0. Identification and versions

All five seed DOIs of the dispatch were resolved at Crossref on 8 Dec 2026. Title,
first author and year match the citation in each case.

### 0.1 Håstad 1998

| Version | Identifier | Resolves to / date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference | doi 10.1109/SFCS.1993.366876 | Crossref: "The shrinkage exponent is 2", Hastad, Proc. 34th FOCS 1993, pp. 114 to 123 (found by a Crossref title search; EIRS ref. [2] gives the same venue and pages) | not found | no |
| Journal | doi 10.1137/S0097539794261556 | Crossref: "The Shrinkage Exponent of de Morgan Formulas is 2", Johan Håstad, SIAM J. Comput. 27(1), pp. 48 to 64, print Jan 1998, online 28 Jul 2006 | publisher: not found | no |
| Author copy | `https://www.csc.kth.se/~johanh/shrinkgeneral.pdf` | 17 pages; title "The shrinkage exponent of de Morgan formulae is 2"; PDF CreationDate 2011-01-05. Page 1 carries the note: "Essentially this paper has been published in SIAM Journal on Computing" | yes | **yes: copy read** |
| Corrections | none found | Crossref `relation` and `update-to` empty | | |

Pages below are pages 1 to 17 of the author copy. Scout's remark: the journal pages 48
to 64 are also 17 pages; whether page $k$ of the copy is journal page $47+k$ is not
verified. Whether the copy equals the printed text: not determined.

### 0.2 Tal 2014 (lower-order terms only)

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| ECCC TR14-048, original | `eccc.weizmann.ac.il/report/2014/048` | 10 Apr 2014; PDF date same; 16 pp.; title "Shrinkage of De Morgan Formulae from Quantum Query Complexity" | yes | abstract, Sect. 1.1 and Sect. 7 read; the rest searched (see below) |
| Conference | doi 10.1109/FOCS.2014.65 | Crossref: "Shrinkage of De Morgan Formulae by Spectral Techniques", Avishay Tal, FOCS 2014, pp. 551 to 560, Oct 2014 | not found | no |
| ECCC TR14-048, revision 1 | same report | 19 Apr 2016; PDF date same; 18 pp.; title "Shrinkage of de Morgan Formulae by Spectral Techniques" | yes | **yes: copy read** |

Revision 1 is the latest version with an open copy. Printed page $k$ is PDF page
$k+1$ in both files; pages below are printed pages of revision 1 unless marked
"original". Differences seen in both files (page images of both abstracts and of
printed p. 2 of both):

- Titles, as in the table.
- Andreev's function. The original gives $\Omega\big(n^3/(\log^2 n\,\log^3\log n)\big)$
  in its abstract and $\Omega\big(n^3/(\log^2 n(\log\log n)^3)\big)$ on printed p. 2,
  "immediately (following the proof of Theorem 8.1 in [Hås98])". Revision 1 gives the
  latter on printed p. 2 and adds the better bound
  $\Omega\big(n^3/((\log n)^2\log\log n)\big)$ "(see Section 7)" (Ta-2).
- Tightness claim. Original abstract: "tight up to the $\log^3\log n$ factor". Revision
  1 abstract: "tight (for the function $A$) up to the $\log\log n$ factor".
- Section 7. In the original it is "Open Ends" (printed p. 12): only the open question
  on monotone formulae. It has no Lemma 7.1, no Theorem 7.2 and no definition of
  composition (text search for "composition", "Lemma 7", "Theorem 7"). In revision 1,
  Section 7 is "Lower Bound for Andreev's Function" (printed pp. 11 to 13), with the
  composition $f\circ g$, Lemma 7.1 and Theorem 7.2; "Open Ends" becomes Section 8.
- Domain in the abstract: $\{-1,1\}^n\to\{-1,1\}$ in the original, $\{0,1\}^n\to\{0,1\}$
  in revision 1.

So among the open files, the explicit $h\circ\oplus_m$ theorem (Ta-1) is in the 2016
revision only. The FOCS 2014 text has no open copy; what it contains is not
determined.

### 0.3 Dinur, Meir 2018

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| ECCC TR16-035, original | `eccc.weizmann.ac.il/report/2016/035` | 11 Mar 2016; 53 pp. | yes | downloaded, not read |
| ECCC revision 1 | same | 12 Mar 2016 | yes | no |
| Conference | doi 10.4230/LIPIcs.CCC.2016.3 | CCC 2016, LIPIcs 50, 3:1 to 3:51 (web search result; DOI not resolved in this run); PDF date 2016-05-14 | yes | downloaded, not read |
| ECCC revision 2 | same | 26 Jan 2017; PDF date same; 54 pp. | yes | **yes: copy read** |
| Journal | doi 10.1007/s00037-017-0159-x | Crossref: "Toward the KRW Composition Conjecture: Cubic Formula Lower Bounds via Communication Complexity", Irit Dinur, Or Meir, computational complexity 27(3), pp. 375 to 462, online 27 Jul 2017, print Sep 2018 | not found | no |

The journal version is later than revision 2 and has no open copy found: listed for the
owner. Pages below are pages of revision 2 (PDF page = printed page).

### 0.4 Gavinsky, Meir, Weinstein, Wigderson 2017

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| ECCC TR13-190, original and revisions 1 to 10 | `eccc.weizmann.ac.il/report/2013/190` | 28 Dec 2013 (original) to 20 Aug 2016 (revision 10) | yes | original downloaded, not read; revisions 1 to 10 not opened |
| Conference | doi 10.1145/2591796.2591856 | Crossref: "Toward better formula lower bounds: an information complexity approach to the KRW composition conjecture", STOC 2014, pp. 213 to 222 | not found | no |
| Journal | doi 10.1137/15M1018319 | Crossref: "Toward Better Formula Lower Bounds: The Composition of a Function and a Universal Relation", Dmitry Gavinsky, Or Meir, Omri Weinstein, Avi Wigderson, SIAM J. Comput. 46(1), pp. 114 to 131, Jan 2017. The file's footnote: received 24 Apr 2015, accepted 10 Oct 2016, published electronically 16 Feb 2017 | yes: the publisher's typeset PDF hosted at `https://www.ias.edu/sites/default/files/math/csdm/16-17/GavinskyMeWeWi2017.pdf` (18 pp.) | **yes: read** |
| ECCC revision 11 | same report | 23 Oct 2017; PDF date same; 49 pp.; title "Toward Better Formula Lower Bounds: An Information Complexity Approach to the KRW Composition Conjecture" | yes | **yes: read** |

Revision 11 is the latest open version by date. The journal file says an extended
version is ECCC TR13-190 (p. 114, footnote). Both were read for the statements named in
Section 7. Differences seen in both files: the titles; revision 11 contains Conjecture
1.10, Theorem 1.11, Theorem 3.10 and Section 5 (a candidate hard distribution), and the
journal file has none of them (its sections end with Section 3 and Remark 3.11,
p. 129). The statements of Theorems 1.5 and 1.6 read the same in both (journal p. 118,
extracted text and page image; revision 11 p. 5, page image). SICOMP page $p$ is PDF
page $p-113$.

### 0.5 Edmonds, Impagliazzo, Rudich, Sgall 2001

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference | doi 10.1109/SFCS.1991.185375 | Crossref: same title, Proc. 32nd FOCS 1991, pp. 249 to 257 | not found | no |
| Journal | doi 10.1007/s00037-001-8195-x | Crossref: "Communication complexity towards lower bounds on circuit depth", J. Edmonds, R. Impagliazzo, S. Rudich, J. Sgall, Computational Complexity 10(3), pp. 210 to 246, Dec 2001 | not found | no |
| Author copy | `https://www.eecs.yorku.ca/~jeff/research/tree/journal.pdf` | 27 pp.; title block dated "August 8, 2000"; PDF metadata 2008-02-27, title `tree00.dvi`. It says an extended abstract appeared in [1] (FOCS 1991) | yes | **yes: copy read** |

Whether the author copy equals the printed text: not determined. Pages below are pages
of the author copy (PDF page = printed page).

### 0.6 Koroth, Meir 2018 (located in this run)

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference | doi 10.4230/LIPIcs.APPROX-RANDOM.2018.48 | resolved at doi.org (citation metadata): "Improved Composition Theorems for Functions and Relations", Sajin Koroth, Or Meir, LIPIcs 116, APPROX/RANDOM 2018, pp. 48:1 to 48:18, Schloss Dagstuhl. PDF date 2018-07-31 | yes: `drops.dagstuhl.de/storage/00lipics/lipics-vol116-approx-random2018/LIPIcs.APPROX-RANDOM.2018.48/LIPIcs.APPROX-RANDOM.2018.48.pdf` | **yes: copy read** |
| "Full version" | none found | The paper defers proofs to "the full version of the paper" (pp. 48:5, 48:6, 48:14, 48:16) | not found | no |

Search for other versions: two web searches (title with "ECCC OR arXiv"; authors with
"log* m" and "full version") and a Crossref bibliographic query. No ECCC report, arXiv
record or journal version was found. A dblp query returned no data. The Crossref query
returned other papers first, among them Meir, "On Derandomized Composition of Boolean
Functions" (doi 10.1007/s00037-019-00188-1). Whether that is the wrong lookup that
Appendix D records is not determined.

## 1. The table

One row per composition theorem that the paper proves, plus marked rows for
statements that the paper states without proof or reports from others. Rule-4 fields:
"model" for every row is the communication task or the formula model named in the
"measure" column.

Abbreviations: Hå = Håstad 1998; Ta = Tal 2014 rev. 1; DM = Dinur, Meir rev. 2; GM =
GMWW (SICOMP unless "rev. 11"); EI = Edmonds and others 2001; KM = Koroth, Meir 2018.

### 1.1 Proved in the version read

| # | Source, no., page | Outer | Inner | Notion | Measure | Bound, every parameter | Conditions; rule-4 fields |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hå-1 | Hå Thm 8.1, p. 16 | $H$ on $\log n$ bits, given as the first $n$ input bits | parity of $n/\log n$ bits | **not stated as a composition**: Andreev's function $A$ (Def. 2.1 of this sheet); scout's reading: for fixed $H$ the function is $H\diamond\oplus_{n/\log n}$ | $L$, formula size | $L(A)=\Omega\big(n^3/((\log n)^{7/2}(\log\log n)^3)\big)$; $A$ has $2n$ inputs | $\log n$ an integer that divides $n$. Model: de Morgan formulas; basis $\wedge,\vee$, literals at leaves (Sect. 2, p. 2); size: leaves; depth: no depth bound stated; uniformity: not stated in the source |
| Ta-1 | Ta Lemma 7.1, p. 12 | any $h\colon\{0,1\}^r\to\{0,1\}$ | $\oplus_m$ | composition of functions (defined p. 12) | $L$ | $L(h\circ\oplus_m)=\Theta(L(h)\cdot L(\oplus_m))=\Theta(L(h)\cdot m^2)$ | none on $h,r,m$; the proof also covers $L(h)=0$ (p. 12). Constants in $\Theta$: not stated; the proof uses "some universal constant $C$" (p. 13) and $m^2\le L(\oplus_m)\le\frac98m^2$ (p. 12, by Fact 4.1 and Khrapchenko). Model: de Morgan formulae: a binary tree, leaves labelled by literals $x_i,\neg x_i$, internal nodes AND or OR (p. 1); size: number of leaves, $L(f)$ the least size of a formula for $f$ (p. 1); depth: none; uniformity: not applicable to $L$ of a single function; footnote 2 (p. 1) reads $\mathsf{NC}^1$ as non-uniform. Revision 1 only (Sect. 0.2) |
| Ta-2 | Ta Thm 7.2, p. 13 | truth table $x\in\{0,1\}^n$ of a function on $\log n$ bits | parity of rows of length $m=n/\log n$ | not stated as a composition; the proof restricts $A$ to $A_h=h\circ\oplus_m$ and applies Lemma 7.1 | $L$ | $L(A)\ge\Omega\big(n^3/(\log^2 n\,\log\log n)\big)$, $A\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$ | as Ta-1 |
| DM-1 | DM Thm 1.2, p. 4; restated p. 13 | $f\colon\{0,1\}^m\to\{0,1\}$ non-constant | $\oplus_n$ | composition of functions (p. 3) | $L$; equivalently the number of transcripts of a protocol for $KW_{f\diamond\oplus_n}$ (p. 14) | $L(f\diamond\oplus_n)\ge L(f)\cdot L(\oplus_n)/2^{\tilde O(\sqrt{m+\log n})}$, with $\tilde O(t)=O(t\log^{O(1)}t)$ (p. 8). The radical covers $m+\log n$ (page images of pp. 4 and 14 in run 2; p. 13 in run 2 from extracted text only, read on a page image by the first audit) | $f$ non-constant; no other. Model: de Morgan formulas (Def. 2.1, p. 8); size: leaves; depth: none stated; uniformity: not stated |
| DM-2 | DM Thm 3.4 (structure theorem), p. 15 | as DM-1 | $\oplus_n$ | composition; protocols for $KW_{f\diamond\oplus_n}$ | number of suffixes of a transcript | for every protocol $\Pi$ for $KW_{f\diamond\oplus_n}$ and every live partial transcript $\pi_1$: at least $L(\oplus_n)/2^{\tilde O(\sqrt m)}$ distinct $\pi_2$ with $\pi_1\circ\pi_2$ a full transcript | "live" = $(\ell,2^{-2m})$-alive, $\ell=C\sqrt m\log^C m$, $C$ a large enough constant (Def. 3.3, p. 15). Page image: the exponent is $\tilde O(\sqrt m)$, with no $\log n$ |
| DM-3 | DM Thm 1.3, p. 4; Sect. 8.1 | $f\colon\{0,1\}^m\to\{0,1\}$, $(s,\varepsilon)$-hard | $\oplus_n$ | composition | average-case formula size (Def. 8.1, p. 45: every formula of size $\le s$ is correct on at most a $\frac12+\varepsilon$ fraction) | $f\diamond\oplus_n$ is $(s',\varepsilon+2^{-m})$-hard for $s'\ge s\cdot L(\oplus_n)/2^{\tilde O(\sqrt{m+\log n})}$ | none stated beyond $(s,\varepsilon)$-hardness of $f$. Page image of p. 4: the radical covers $m+\log n$, as in DM-1 (the restatement on p. 45: extracted text only) |
| DM-4 | DM Thm 1.1, p. 3; proof Sect. 3.4, p. 18 | truth table of $f$ on $m=\log(n/2)$ bits | $\oplus_{n/2m}$ | Andreev's function; for fixed $f$ it "is exactly" $f\diamond\oplus_{n/2m}$ (p. 18) | $L$ | $L(\mathrm{And}_n)\ge n^{3-o(1)}$ (p. 3). The proof on p. 18 prints $2^{m-\tilde O(\sqrt{m+\log n})}\cdot(\frac n{2m})^2=n^{3-\tilde O(\sqrt{\log n})}$ (page image). Scout's correction, unaudited: with $m=\log(n/2)$ the left side is $n^{3-\tilde O(1/\sqrt{\log n})}$; the printed exponent $\sqrt{\log n}$ is read here as a misprint for $1/\sqrt{\log n}$, the exponent of Cor. 1.4 | $\mathrm{And}_n$ on $n$ bits. The proof fixes $f$ to a function on $m$ bits of formula complexity at least $2^m/\log m$, cited from [Juk12, Theorem 1.23] (p. 18). Model as DM-1 |
| DM-5 | DM Cor. 1.4, p. 4; restated and proved in Sect. 8.2, pp. 47 to 48 | $C(f)$, read as the truth table of a function on $m=10\cdot c\cdot\log n$ bits; $f\in\{0,1\}^{n/2}$ is the first half of the input and $C\colon\{0,1\}^{n/2}\to\{0,1\}^{2^m}$ is the list-decodable code of Fact 2.22 (p. 13) | $\oplus_{n/2m}$ | stated as a composition: $F_{n,c}(f,x_1,\dots,x_m)=(C(f)\diamond\oplus_{n/2m})(x_1,\dots,x_m)$, $x_i\in\{0,1\}^{n/2m}$ (p. 47); a variant of Andreev's function due to Komargodski, Raz [KR13] (p. 46) | average-case formula size, $(s,\varepsilon)$-hardness of Def. 8.1 | for every $n,c\in\mathbb N$ some $F_{n,c}\colon\{0,1\}^n\to\{0,1\}$ is $(S,n^{-c})$-hard for $S\ge n^{3-\tilde O(1/\sqrt{\log n})}$ (page images of pp. 4, 47) | The proof applies DM-3 with outer $C(f)$ for each $f$ such that $C(f)$ is $(s,n^{-2c})$-hard, and Claim 8.3 (a counting argument) for the probability of such $f$ (p. 47). Integrality of $n/2m$ and the range of $n$: not stated in the source. Formulas of Claim 8.3: extracted text only |
| GM-1 | GM Thm 1.6 (main theorem), p. 118; restated p. 126/127 with the first inequality | $g\colon\{0,1\}^m\to\{0,1\}$ non-constant | universal relation $U_n$ | composition of a function with a relation, $R_{g\diamond U_n}$ (Def. 2.4 of this sheet) | $C$, communication; and $\log L$ of the protocol (number of leaves) | $C(R_{g\diamond U_n})\ge\log L(R_{g\diamond U_n})\ge\log L(g)+n-O\!\left(1+\frac mn\right)\cdot\log m$ | $m,n\in\mathbb N$. Model: deterministic protocols (Def. 2.5); $L(g)$ is de Morgan formula size (Defs. 2.1, 2.2, p. 120); uniformity: not stated. Remark 3.11 (p. 129, page image): Lemma 2.24 "can only be applied if $m\le 2^n$"; this is assumed without loss of generality, since for $m\ge 2^n$ the bound of Thm 1.6 falls below $\log L(g)$, and a lower bound of $\log L(g)$ on $\log L(R_{g\diamond U_n})$ is "easy" by reducing $R_g$ to $R_{g\diamond U_n}$ (no proof given; Sect. 1.4). Footnote 8 (p. 129): Lemma 2.24 requires $m\le\lvert\mathbb F\rvert$, $\mathbb F=\{0,1\}^n$ |
| GM-2 | GM Thm 1.5, p. 118 | as GM-1 | $U_n$ | as GM-1 | $C$ | $C(R_{g\diamond U_n})\ge\Omega(C(R_g))+n-O\!\left(1+\frac mn\right)\cdot\log m$ | derived in the paper from GM-1 and $\log L(g)\ge\Omega(C(R_g))$ (p. 118) |
| GM-3 | GM rev. 11 Thm 1.11, p. 9; restated p. 24 | $\oplus_m$ | $U_n$ | $R_{\oplus_m\diamond U_n}$ | $C$ and $\log L$ | for every $m,n\in\mathbb N$: $C(R_{\oplus_m\diamond U_n})\ge\log L(R_{\oplus_m\diamond U_n})\ge2\log m+n-O(\log\log m)$ (p. 9 states the bound for $C$ and, "Moreover", the same bound for the logarithm of the number of leaves of any protocol; p. 24 restates it as this chain; page images of both) | not in the journal file (Sect. 0.4). On p. 24 the relation gives Alice $a$ of even weight and Bob $b$ of odd weight, and allows rejection if some $j\in[m]$ has $a_j\ne b_j$ and $X_j=Y_j$ (extracted text only). The paper calls the first inequality trivial, "since a binary tree of depth $c$ has at most $2^c$ leaves" (p. 24) |
| GM-4 | GM rev. 11 Thm 3.10, p. 22 | $\vee_m$ | any $f\colon\{0,1\}^n\to\{0,1\}$ | composition of functions | $L$ | $L(\vee_m\diamond f)=m\cdot L(f)=L(\vee_m)\cdot L(f)$ | called "well known (see, e.g., [Weg87, Chapter 10])" (p. 21); a proof is given (p. 22). Whether $f$ must be non-constant: not stated in the source; the proof assumes $f(\bar 0)=0$ without loss of generality. Page images of pp. 8 and 22 |
| EI-1 | EI Thm 1.2, p. 4; end of proof p. 23 | universal relation on $k$ bits at each of $d$ levels | the same | composition of $d$ universal relations: $UCR_{d,k}$ (Def. 2.5 of this sheet) | $CC$, deterministic communication of a task (Def. 2.4, p. 5) | $CC(UCR_{d,k})\ge dk-O\big(d^2(k\log k)^{1/2}\big)$ | quantifiers over $d,k$ and the constant: not stated in the source. The paper: "almost tight for $d=o((k/\log k)^{1/2})$" (p. 4). No function is composed |
| EI-2 | EI Thm 5.4, p. 17 | as EI-1, $d=2$ | | | $CC$ | $CC(UCR_{2,k})\ge2k-3\sqrt k-\log(6k^3)$ | none stated |
| KM-1 | KM Thm 8, p. 48:5; restated with constants p. 48:12 | $f\colon\{0,1\}^m\to\{0,1\}$ non-constant | $U_n$ | $KW_{f\diamond U_n}$, the composition of GMWW (pp. 48:3 to 48:4) | $CC$ | p. 48:5: $CC(KW_{f\diamond U_n})\ge\log L(f)+n-O(\log m)$. p. 48:12: $CC(KW_{f\diamond U_n})\ge\log L(f)+n-2\log m-10$ | $m,n\in\mathbb N$. **Proof incomplete in the version read**: it rests on Lemma 25, whose proof is deferred to the full version (p. 48:16); the construction of the set $S'$ (called $S^{reg}$, p. 48:14) and the proof of Claim 27 (p. 48:16) are also deferred. The proof is stated for the "totalized variant", which may reject inputs that break the promise (p. 48:12). The proof opens with a protocol of complexity "less than $\log L(f)+n-2\log m+10$ bits" (p. 48:12, page image), while the theorem has $-10$; scout's remark: one of the two signs looks like a misprint; not corrected here. Model: deterministic protocols; $L(f)$ is "the size of the smallest formula", formulas with 2-bit AND and OR gates (Sect. 2.1 and Def. 10, p. 48:9); whether size counts leaves: not stated in the source; uniformity: not stated |
| KM-2 | KM Cor. 9, p. 48:5 | $U_m$ | $U_n$ | composition of two universal relations | $CC$ | for any $m,n\in\mathbb N$: $CC(U_m\diamond U_n)\ge m+n-O(\log m)$ | proof: from KM-1 and an $f$ with formula complexity $2^m/\log m$ (p. 48:5). Inherits the deferrals of KM-1 |

### 1.2 Stated, proof deferred to a version not found

| # | Source, no., page | Statement |
| --- | --- | --- |
| KM-3 | KM Thm 6, p. 48:4 | for any $m,n\in\mathbb N$ with $n\ge6\log m$ and any non-constant $f\colon\{0,1\}^m\to\{0,1\}$: $CC(KW_{f\diamond U_n})\ge\log L(f)+n-O(\log^* m)$. "defer the proof of $O(\log^* m)$ improvement to the full version of the paper" (p. 48:5). Page image of p. 48:4 |
| KM-4 | KM Thm 7, p. 48:5 | for any $m,n$ with $n\ge6\log m$: $CC(U_m\diamond U_n)\ge m+n-O(\log^* m)$. Same deferral. Page image read |
| KM-5 | KM p. 48:6, unnumbered | $\log L(KW_{f\diamond U_n})\ge\log L(KW_f)+n-O\big(\sqrt{\log L(KW_f)}+\log m\big)$. "We defer the proof to the full version of this paper." The paper says it is "still stronger than the corresponding results of [3, 2] when $\log L(KW_f)\gg n$" (p. 48:6, page image; the $n$ carries the footnote mark 5, and footnote 5 says that [1] gives no result for formula lower bounds; scout's reading of the mark). Here $L(R)$ is the least number of distinct transcripts of a deterministic protocol for $R$ (p. 48:6) |

### 1.3 Reported from other papers (as the paper reports; not sourced here)

| Reported in | What | Attributed to |
| --- | --- | --- |
| DM p. 4 | $[$Hås98, Tal14$]$ "implicitly prove" $L(f\diamond\oplus_n)\ge L(f)\cdot L(\oplus_n)/\mathrm{poly}(\log m,\log n)$ | Håstad 1998, Tal 2014 |
| DM p. 4 | the KRW conjecture "has been verified on $U\diamond U$" | EIRS01 |
| GM rev. 11 Thm 2.22, p. 14 | $L(R_{U_n\diamond U_n})\ge(1-o(1))\cdot2^{2n-1}$ and $C(R_{U_n\diamond U_n})\ge2n-1$ for large $n$ | Håstad, Wigderson 1993 |
| EI p. 4 | $UCR_{d,k}$ needs $dk-2^{O(d)}$ | Håstad, Wigderson |
| KM p. 48:3 | $CC(U_n\diamond U_n)\ge2n-O(\sqrt n)$; $CC(U_n\diamond U_n)\ge2n-1$ for large $n$ | EIRS; Håstad, Wigderson |
| KM p. 48:4 | "straightforward generalization" of EIRS: $CC(U_m\diamond U_n)\ge m+n-O(\sqrt m)$ | EIRS (no proof given) |
| GM rev. 11 p. 8 | $L(\vee_m\diamond f)=m\cdot L(f)$ | Wegener 1987, Ch. 10 (and GM-4) |
| Ta p. 1 | Theorem 1.1, Håstad's shrinkage bound, restated | Håstad 1998 |
| KM p. 48:3 | $CC(U_n)=n+1$, deterministic | Tardos, Zwick |
| KM p. 48:4 | a "straightforward generalization" of Håstad, Wigderson "only gives a lower bound of $2n-o(1)$" for $CC(U_m\diamond U_n)$ (page image) | Håstad, Wigderson (no proof given) |
| KM p. 48:4, Theorem 5 | $CC(KW_{f\diamond U_n})\ge\log(L(f))+n-O(1+\frac mn)\log m$ for any $m,n\in\mathbb N$ and non-constant $f$ (page image) | GMWW (it is GM-1) |
| KM p. 48:12, Lemmas 21, 23 | $CP_i(S)\le1/\mathrm{avgdeg}_i(S)$; $\mathrm{avgdeg}_i(S')\ge\frac{\lvert S'\rvert}{\lvert S\rvert}\mathrm{avgdeg}_i(S)$ for $S'\subseteq S$ (extracted text only) | EIRS Lemmas 4.4, 4.5 |
| DM p. 18; Ta p. 13 | functions on $m$ bits with formula complexity at least $2^m/\log m$ (DM); $L(h)=\Omega(n/\log\log n)$ for the hardest $h$ on $\log n$ bits (Ta) | [Juk12, Theorem 1.23] |
| DM p. 48 | the communication complexity of the (relaxed) universal relation is at least $m$, and its "hardest inputs" have $x=y$ | KRW95, EIRS01, HW93, GMWW14 |
| DM p. 51 | the 1-out-of-$k$ problem of Conjecture 9.7 has complexity at least $\sqrt{C(f)}$ (page image) | FKNN95 |
| GM rev. 11 p. 8 | $L(\oplus_m)=m^2$, in (5) | Khrapchenko 1972 |
| Ta p. 12 | $m^2\le L(\oplus_m)\le\frac98m^2$ | Fact 4.1 of Tal; Khrapchenko |
| EI p. 5, Theorem 2.6 | $CC(R_f)=D(f)$ | Karchmer, Wigderson |

### 1.4 Stated in the text without a proof in the version read

Each item is a claim that the paper states, often with "easy", "not hard" or
"straightforward", and for which the version read gives no proof, or only a sentence of
argument. None is sourced as a theorem here. Pages of the versions named in Section 0.

| # | Source, page | Claim | What the text gives |
| --- | --- | --- | --- |
| S-Hå1 | Hå p. 16 | there are formulas for $A$ of size $O(n^3(\log n)^{-1})$, "and hence our bounds are close to optimal" (page image) | no proof |
| S-Ta1 | Ta abstract; p. 2 | the bound of Ta-2 "is tight (for the function $A$) up to the $\log\log n$ factor" | no upper bound on $L(A)$ in Sects. 1, 7, 8; a text search of Sects. 2 to 6 for "upper bound" and "Andreev" found none |
| S-DM1 | DM p. 49, Lemma 9.2 (universal-stage lemma) | there is a live partial transcript $\pi_1$ of length $m-\tilde O(\sqrt m)$ that has not solved the universal relation; "live" as in Def. 9.1 (density $2^{-(m-\tilde O(\sqrt m))}$ of $X\in\{0,1\}^{m\times n}$ with $(X,X)$ consistent with $\pi_1$) (page image) | "can now be proved using a straightforward averaging argument"; no proof |
| S-DM2 | DM p. 50 | "there is a simple (but non-trivial) proof" of Conjecture 9.3 for $g=\oplus_n$ (page image). Scout's instantiation of Conjecture 9.3, unaudited: for every $\mathcal X\subseteq\{0,1\}^{m\times n}$ of density at least $2^{-(m-\tilde O(\sqrt m))}$, $U\diamond\oplus_n$ restricted to $\mathcal X\times\mathcal X$ has complexity at least $C(KW_{\oplus_n})-\tilde O(\sqrt m)$ | no proof; "this observation was the trigger to this work" |
| S-DM3 | DM p. 50 | Conjecture 9.4 suffices for the lower bound on $C(U\diamond g)$ | "It is not hard to see"; one sentence: replace $\{0,1\}^{m\times n}$ by $\mathcal X_0$ in Def. 9.1 and Lemma 9.2 |
| S-DM4 | DM p. 49, footnote 7 | for $g(x)=$ a hard function of the remaining bits if $x_1=\dots=x_5=0$, else $g(x)=x_6$, and $\mathcal X$ the matrices with no row starting with five zeros: $U\diamond g$ on $\mathcal X\times\mathcal X$ has complexity at most $m+O(1)$; so Conjecture 9.3 fails for such $g$ when $m\ll n$ (page image) | "It is not hard to see"; no proof |
| S-DM5 | DM p. 48 | relaxing $x\ne y$ (and $g(X)\ne g(Y)$) to allow rejection does "not increase the complexity of the problem by much" | "It is not hard to show"; no proof |
| S-DM6 | DM p. 50 | Conjecture 9.6 is a special case of Conjecture 9.3; the 1-out-of-$k$ version of $KW_g$ has complexity at most $C(KW_g)$ | a paragraph of argument each |
| S-DM7 | DM p. 51 | a direct-sum conjecture for communication complexity implies the 1-out-of-$k$ conjecture ([BBKW14]'s observation) | a paragraph of argument |
| S-GM1 | GM p. 118, Remark 1.8 | Thm 1.6 "also implies a lower bound on" $R_{U_m\diamond U_n}$, "thus giving yet another proof for the results of [EIRS01, HW93]"; the techniques "can be used to give a simpler proof for those results" (page image) | no proof, no bound stated |
| S-GM2 | GM p. 118 | for every $f\colon\{0,1\}^n\to\{0,1\}$, $R_{g\diamond f}$ reduces to $R_{g\diamond U_n}$ | stated; no proof |
| S-GM3 | GM p. 129, Remark 3.11 | a lower bound of $\log L(g)$ on $\log L(R_{g\diamond U_n})$, by reducing $R_g$ to $R_{g\diamond U_n}$ (page image) | "it is easy to prove"; no proof |
| S-GM4 | GM rev. 11 p. 8 | Conjecture 1.10 would give an alternative proof of the cubic bound, via $F(f,x_1,\dots,x_m)=(\oplus_m\diamond f)(x_1,\dots,x_m)$, $m=2^n/n$, $N=2^{n+1}$, $f$ fixed of formula complexity $2^n/\log n$, $L(F)=\tilde\Omega(N^3)$ (page image) | a calculation of a few lines |
| S-GM5 | GM rev. 11 p. 8 | Thm 1.6 with $g=\oplus_m$ "would not give a meaningful lower bound" | one clause |
| S-EI1 | EI p. 2 | any protocol for $UCR$ also solves the game for any composition of functions; "Thus, a lower bound for any composition implies the same lower bound for" $UCR$ | one sentence |
| S-EI2 | EI p. 3 | an upper bound $kd+O(d)$ on the game of any composition of $d$ functions on $k$ bits, and on $UCR_{d,k}$ | a protocol described in prose |
| S-EI3 | EI p. 3 | the Universal Game on $k$ bits has complexity "between $k-1$ and $k+2$" | the $k+2$ protocol is given; the lower bound "we will present ... later" (not checked whether it is) |
| S-EI4 | EI p. 4 | the bound of EI-1, if proven for the Iterated Multiplexor, would give depth $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$ with $d=\varepsilon(k/\log k)^{1/2}$; the bound $dk-2^{O(d)}$ of Håstad, Wigderson, even if extended to functions, would give at most $\Omega(\log n\log\log n)$ (page image) | no proof |
| S-EI5 | EI p. 23 | a lower bound for the Same Function 1-Multiplexor game yields, within a constant factor, a matching bound for $R_f$ for some $f$ | "It is not difficult to see"; no proof |
| S-KM1 | KM p. 48:3 | $CC(KW_{f\diamond g})\le CC(KW_f)+CC(KW_g)$ | "It is easy to see" |
| S-KM2 | KM p. 48:4 | instances of $KW_{f\diamond U_n}$ are instances of $U_m\diamond U_n$; instances of $KW_{f\diamond g}$ are instances of $KW_{f\diamond U_n}$ with $a=g(X)$, $b=g(Y)$ | stated |
| S-KM3 | KM p. 48:5 | a bound for $U_m\diamond U_n$ with loss $O(\log^* m)$ (Theorem 7) by "a very similar proof" | no proof (KM-4) |
| S-KM4 | KM p. 48:5 | the KRW conjecture implies the two weaker conjectures up to sub-logarithmic additive losses; GMWW's bound is not meaningful for $m\ge n^2$; Theorem 8 is meaningful as long as $m=o(2^n)$ (page image) | no proof |
| S-KM5 | KM p. 48:12, Lemma 22 | the bound of Lemma 21 holds for each fixed $X\in S$ against a random $X'$ | "follows from proof of Lemma 4.4 of [1]" |

### 1.5 Not a composition theorem, recorded because the seeds rest on it

- **Hå Thm 7.1, p. 9** (page image). For a formula $\phi$ of size $L$ and $\rho$ from
  $R_p$, the expected size of $\phi\lceil_\rho$ is
  $O\big(p^2(1+(\log(\min(\frac1p,L)))^{3/2})L+p\sqrt L\big)$. The size is that of the
  formula after the simplification rules of Sect. 3 (pp. 2 to 3).
- **Ta Thm 1.2, p. 2** (page image). For every Boolean $f$ and every $p>0$:
  $\mathbb E_{\rho\sim\mathcal R_p}[L(f|_\rho)]=O\big(p^2L(f)+p\sqrt{L(f)}\big)$.
- **EI Thm 7.2, p. 23** ($d=1$). The Same Function 1-Multiplexor game on $U\subseteq
  \{0,1\}^k$ (Def. 7.1) requires $\Omega(\log|U|)$ bits; for $U=\{0,1\}^k$, $\Omega(k)$.
- **EI Thm 2.7, p. 5**, cited from Riordan, Shannon: a random $f$ on $\{0,1\}^k$ has,
  with high probability, $D(f)\ge k-O(\log k)$.

## 2. Definitions the rows depend on

**2.1 Andreev's function.**
- Hå Sect. 8, pp. 15 to 16. $2n$ input bits; $\log n$ an integer dividing $n$. The first
  $n$ bits define $H$ on $\log n$ bits. The other $n$ bits form $\log n$ groups of
  $n/\log n$ bits; $y_i$ is the parity of group $i$. Output $H(y)$.
- Ta p. 13. $A\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$; $r=\log n$, $m=n/\log n$; $y$ is
  an $r\times m$ matrix, $z_i=\bigoplus_j y_{i,j}$; $A(x,y)=x_{\mathrm{bin}(z)}$. Tal
  also reads $x$ as the truth table of a function on $\log n$ bits.
- DM p. 18. Input of two parts of length $n/2$: the truth table of
  $f\colon\{0,1\}^m\to\{0,1\}$, $m=\log(n/2)$, and $x_1,\dots,x_m\in\{0,1\}^{n/2m}$.
  $\mathrm{And}_n(f,x_1,\dots,x_m)=(f\diamond\oplus_{n/2m})(x_1,\dots,x_m)$. Page
  image. The defining display prints $\mathrm{And}_N$ on its left side; scout's
  reading: a misprint for $\mathrm{And}_n$, the name used in Thm 1.1 and in the proof.
- DM p. 47 (variant of Komargodski, Raz): $F_{n,c}(f,x_1,\dots,x_m)=(C(f)\diamond
  \oplus_{n/2m})(x_1,\dots,x_m)$, with $m=10\cdot c\cdot\log n$ and $C$ the code of
  Fact 2.22; see DM-5. Page image.

**2.2 Composition of functions.** Ta p. 12: $(f\circ g)(x)=f(g(x_1),\dots,g(x_n))$,
$f$ on $n$ bits, $g$ on $m$ bits. DM p. 3: $f\diamond g(x_1,\dots,x_m)=
f(g(x_1),\dots,g(x_m))$, $f$ on $m$ bits, $g$ on $n$ bits. GM Def. 1.1, p. 115:
$(g\diamond f)(x_1,\dots,x_m)=g(f(x_1),\dots,f(x_m))$, $f$ on $n$ bits, $g$ on $m$ bits.

**2.3 The universal relation.**
- GM intro p. 117: inputs $x,y\in\{0,1\}^n$ with the sole guarantee $x\ne y$; find $i$
  with $x_i\ne y_i$. GM Def. 2.20, p. 124 (rev. 11 p. 14, page image): no promise;
  $R_{U_n}=\{(x,y,i): x\ne y\in\{0,1\}^n, i\in[n], x_i\ne y_i\}\cup\{(x,x,\bot)\}$. The
  paper credits the rejection form to Håstad, Wigderson and says it changes the
  complexity by at most two bits (pp. 124 to 125).
- KM p. 48:3: promise form, $x\ne y$. DM p. 48: the same, with the relaxation that the
  players may reject when $x=y$.
- EI pp. 2 to 3: the "Universal Game", promise that the vectors differ; complexity
  "between $k-1$ and $k+2$" (p. 3).

**2.4 Composition with the universal relation.**
- GM p. 118 (intro) and Def. 3.1, p. 126: $R_{g\diamond U_n}$, $g\colon\{0,1\}^m\to
  \{0,1\}$. Alice: $X\in\{0,1\}^{m\times n}$, $a\in g^{-1}(0)$. Bob: $Y$, $b\in
  g^{-1}(1)$. Output an entry $(j,i)$ with $X_{j,i}\ne Y_{j,i}$, or $\bot$ if some
  $j\in[m]$ has $a_j\ne b_j$ and $X_j=Y_j$. Scout's remark: the intro (p. 118, page
  image) writes "for every $j\in[n]$ such that $a_j\ne b_j$"; Def. 3.1 has $j\in[m]$.
- GM rev. 11 Def. 2.21, p. 14 (page image): $R_{U_m\diamond U_n}$, both $a,b$ free; reject
  if $a=b$ or if some $j$ has $a_j\ne b_j$, $X_j=Y_j$. Scout's remark: the set notation
  there writes $a,b\in\{0,1\}^n$, the bullet list $\{0,1\}^m$.
- KM pp. 48:3 to 48:4: $U_m\diamond U_n$ and $KW_{f\diamond U_n}$ in promise form, and the
  GMWW rejecting form; "larger by at most two bits" (Remark, p. 48:4).
- DM p. 48 (Sect. 9): $U\diamond g$, $g$ a function, inner: $X,Y$ with $g(X)\ne g(Y)$;
  find a differing entry; may reject when $g(X)=g(Y)$.

**2.5 Universal composition relation of Edmonds and others.** Def. 1.1, p. 3 and Def.
2.8, p. 5 (page image). Complete ordered $k$-ary tree $\tau$ of depth $d+1$, root at
depth 1. Each player holds a Boolean labelling of the nodes. Def. 1.1: root labelled 0
for A and 1 for B; at every interior node labelled differently, some child is
labelled differently. Def. 2.8: labels of all nodes except the root; promise (i) some
child $i$ of the root has $L^A(i)\ne L^B(i)=1$, (ii) the child condition. Goal: a leaf
$j$ with $L^A(j)\ne L^B(j)$. Scout's remark: this is K-02's $U_{k,n}$ (1.10) with the
letters $d,k$; it composes $d$ universal relations and no function.

**2.6 Communication task of a function.** EI Def. 2.5, p. 5: $R_f$ on
$\{0,1\}^k$, A holds $x$ with $f(x)=0$, B holds $y$ with $f(y)=1$. EI Thm 2.6, p. 5,
cited: $CC(R_f)=D(f)$ over $\{\wedge,\vee,\neg\}$. GM Def. 1.2, p. 115: $D(f)$ is the
least depth of a fan-in-2 circuit with AND, OR, NOT; Def. 2.2, p. 120 uses formulas;
Remark 2.4 says the difference does not matter for their purposes.

**2.7 Shrinkage.** Hå p. 1 and Sect. 2: $R_p$ keeps each variable with probability $p$
and sets it to 0 or 1 with probability $\frac{1-p}2$ each, independently. Ta p. 1: the
same ("fixing it to a uniformly chosen random bit otherwise").

## 3. What each paper says is open

- **Hå** p. 16: the shrinkage exponent of monotone formulae; the least $\alpha$ such that
  for small $p$ some monotone formula of size $O(p^{-\alpha})$ is trivialized by $R_p$
  with probability at most $1/2$. p. 17: whether "these annoying log factors" are
  needed. Not settled in the same paper.
- **Ta** p. 13: the shrinkage exponent of monotone de Morgan formulae (attributed to
  Håstad). p. 2: no classical proof of $\widetilde{\deg}(f)=O(\sqrt{L(f)})$ is known to
  the author. The bound of Theorem 7.2 is called tight "(for the function $A$) up to
  the $\log\log n$ factor" (abstract; p. 2 has "tight up to the $\log\log n$ factor");
  no proof of the matching upper bound was found (S-Ta1).
- **DM** pp. 48 to 51: the KRW conjecture for $U\diamond g$, bound (17), p. 49;
  Conjecture 9.3 (p. 49); Conjecture 9.4, suggested "as an open problem" (p. 50). The
  authors do not know how to prove Conjecture 9.4 "even if the density of $\mathcal X$
  in $\mathcal X_0$ is allowed to be as high as $\frac12$, and the desired lower bound
  is allowed to be as small as $C(KW_g)-0.99\cdot m$" (p. 50, page image).
  Conjectures 9.6, 9.7, 9.8 on the 1-out-of-$k$ problem (pp. 50 to 51). Not settled in
  the same paper; for Conjecture 9.3 with $g=\oplus_n$ the paper says a proof exists
  but does not give it (S-DM2).
- **GM** p. 115: the KRW conjecture (Conjecture 1.3), "still an open question"
  (abstract, p. 114). p. 118: the analogue (1.4) for $R_{g\diamond U_n}$, of which
  Theorem 1.6 is "a closely related result". Rev. 11 p. 8: Conjecture 1.10,
  $L(\oplus_m\diamond f)=\tilde\Omega(m^2L(f))$ for every $f$ and $m$. Rev. 11 p. 9:
  "Another open problem", $C(R_{U_m\diamond f})\approx C(R_f)+n$, with $f$ on $n$ bits
  and $X,Y$ of size $m\times n$ (page image). Scout's remark, unaudited: by analogy
  with (1.4) of GM and with DM p. 48, where the outer universal relation on $m$ bits
  contributes $m$, one would expect $+m$; whether "$+n$" is a misprint is not
  determined. The candidate hard distribution (rev. 11 Thm 5.3, p. 35) is not known to
  be hard (p. 9).
- **EI** p. 2: additivity of depth under composition "seems extremely difficult, even
  for random functions". p. 4: the goal of proving the bound for the Iterated
  Multiplexor, to separate $\mathsf{AC}^1$ from $\mathsf{NC}^1$; whether the techniques are
  "natural". p. 24: a bound "significantly more than $k$" for the direct sum of two
  Same Function 1-Multiplexor games "is an open problem".
- **KM** p. 48:5: the relaxed KRW conjecture with $g$ random and $f$ arbitrary, which
  needs bounds meaningful for $m=n^{\omega(1)}$; the relaxation with $f$ random and $g$
  arbitrary "seems farther from our reach", since there is no result on
  $KW_{U_m\diamond g}$ for arbitrary $g$. The full version (Section 1.2 above).

## 4. Two random levels

Question: does the paper prove $D(h\diamond g)\ge D(g)+\dots$, or a bound of that kind,
with inner $g$ a random function or itself a composition?

- **Hå**: not found. The only inner function is parity (Hå-1).
- **Ta**: not found. Inner function parity (Ta-1, Ta-2).
- **DM**: not found. Inner function parity. Sect. 9, p. 50, of Conjecture 9.3 for
  $U\diamond g$: "it might be possible to prove this conjecture for the case where $g$
  is a random function". Not proved there. The paper says Conjecture 9.3 has a proof
  for $g=\oplus_n$ and gives none (p. 50; S-DM2); there the inner function is parity,
  not random.
- **GM**: not found. Inner $U_n$ (GM-1, GM-2), or $U_n$ under $\oplus_m$ (GM-3), or $f$
  under $\vee_m$ (GM-4). Footnote 3, p. 115: it would suffice to prove
  $D(g\diamond f)\ge\varepsilon D(g)+D(f)$ for a random outer $g$, or
  $D(g\diamond f)\ge D(g)+\varepsilon D(f)$ for a random inner $f$. Stated as
  sufficient, not proved.
- **EI**: for functions, not found; p. 2 calls additivity "extremely difficult, even
  for random functions". For relations: EI-1 (Thm 1.2, p. 4) bounds the composition of
  $d$ universal relations, so the inner object is itself a composition of $d-1$
  universal relations. No function enters. EI p. 2: a lower bound for any composition
  of functions implies the same lower bound for $UCR$; scout's remark: the converse
  direction is the one a depth bound needs, and the paper does not claim it.
- **KM**: not found. p. 48:5 names the case "$g$ is a random function (but $f$ is an
  arbitrary function)" as a relaxation that suffices for $\mathsf P\not\subseteq
  \mathsf{NC}^1$ and is not proved. KM-2 and KM-4 bound $U_m\diamond U_n$: two levels,
  both universal relations.

Scout's summary of this item, unaudited: in these five papers, every multi-level bound
is for universal relations only (EI-1, EI-2, KM-2, KM-4, and the reported bound of
Håstad, Wigderson). No bound with a random inner function or an inner composition of
functions was found.

## 5. Seed check

Rule of this section: each sentence of a seed gets exactly one verdict. Where one
verdict cannot cover a sentence, the sentence is split into numbered parts, the split
is stated, and each part gets exactly one verdict; the unsplit sentence then gets none.
The extra verdict "not checked here: belongs to K-03b" is used for what rests on de
Rezende and others or on Meir 2025.

### 5.1 `e2/STATE.md` N6, first bullet (one sentence)

Sentence 1: "Best depth bound for an explicit function: $(3-o(1))\log n$ (Håstad 1998;
lower order terms Tal 2014)." — **corrected.** The right statement, from the sources:
Håstad 1998 states a formula-size bound, not a depth bound: Thm 8.1, p. 16,
$L(A)=\Omega\big(n^3/((\log n)^{7/2}(\log\log n)^3)\big)$ for Andreev's function on
$2n$ inputs; abstract, p. 1: $\Omega(n^{3-o(1)})$ for an explicit function in
$\mathsf P$, "the strongest known lower bound for any explicit function in $NP$". The
lower-order terms are improved by Tal, also in formula size: Ta Thm 7.2, p. 13,
$L(A)\ge\Omega\big(n^3/(\log^2 n\log\log n)\big)$ (revision 1 of 2016); the 2014
original has $\Omega\big(n^3/(\log^2 n(\log\log n)^3)\big)$ (Sect. 0.2). Scout's remark,
unaudited: the depth form $(3-o(1))\log n$ would follow from $D\ge\log_2 L$ for
fan-in-2 formulas; that step is not in Håstad or Tal (GM rev. 11 p. 24 uses that a
binary tree of depth $c$ has at most $2^c$ leaves, for protocols). Whether the bound is
still the best known is not checked here.

### 5.2 N6, second bullet (three sentences)

Sentence 1: "Composition is proved for every outer function and few inner functions
(abstract of de Rezende and others 2024)." — not checked here: belongs to K-03b.

Sentence 2: "By memory, the inner functions are: parity (Håstad 1998; Dinur, Meir 2018),
the universal relation (Edmonds and others 2001; Gavinsky and others 2017), monotone
functions whose bound comes from lifting, in a monotone or half-monotone sense (de
Rezende and others 2024)." One verdict cannot cover it: its parts rest on different
papers with different outcomes. It is split into five parts; the unsplit sentence gets
no verdict.

- Part 2.1, "parity (Håstad 1998 ...)" — **corrected.** Håstad 1998 proves no
  composition theorem; Thm 8.1 bounds Andreev's function, which is $H\diamond
  \oplus_{n/\log n}$ for fixed $H$ only by the scout's reading (Hå-1). DM p. 4 reports
  that Håstad and Tal "implicitly prove" $L(f\diamond\oplus_n)\ge L(f)L(\oplus_n)/
  \mathrm{poly}(\log m,\log n)$ (as the paper reports). The explicit theorem is Tal's
  Lemma 7.1, p. 12 (Ta-1), formula size, in the 2016 revision only among the open
  files (Sect. 0.2).
- Part 2.2, "parity (... Dinur, Meir 2018)" — **confirmed**: DM Thm 1.2, p. 4 (rev. 2),
  every non-constant outer $f$, inner $\oplus_n$; measure formula size, loss
  $2^{\tilde O(\sqrt{m+\log n})}$. DM footnote 2, p. 3: the original KRW conjecture is
  in depth; the size variant is from GMWW.
- Part 2.3, "the universal relation (Edmonds and others 2001 ...)" — **corrected.** EI
  bound $UCR_{d,k}$, where every level is a universal relation (EI-1, EI-2, Def. 2.8).
  No outer function is arbitrary there; no function is composed.
- Part 2.4, "the universal relation (... Gavinsky and others 2017)" — **confirmed**:
  GM Thm 1.6, p. 118, every non-constant outer $g$ on $m$ bits, inner $U_n$, loss
  $O(1+\frac mn)\log m$. The bound is improved by KM-1 to loss $2\log m+10$ (with the
  deferrals of KM-1), and stated with loss $O(\log^* m)$ for $n\ge6\log m$ (KM-3,
  proof not given).
- Part 2.5, "monotone functions whose bound comes from lifting ... (de Rezende and
  others 2024)" — not checked here: belongs to K-03b.

The words "By memory" qualify the sentence and make no claim about a source; they get
no verdict.

Sentence 3: "Meir 2025 proves a variant for a 'strong composition' that is forced to
behave like a direct sum." — not checked here: belongs to K-03b.

### 5.3 `e2/STATE.md` N9, first paragraph (four sentences), against Håstad 1998

Sentence 1: "The cubic bound for Andreev's function, which is $h\diamond\oplus$,
charges for one random level." One verdict cannot cover it. It is split into two
parts; the unsplit sentence gets no verdict.

- Part 1.1, "The cubic bound for Andreev's function, which is $h\diamond\oplus$" —
  **confirmed** as a reading: Hå Sect. 8, p. 16 defines $A$ as $H$ applied to the
  parities of $\log n$ groups; for fixed $H$ this is $H\diamond\oplus_{n/\log n}$
  (scout's reading; Håstad does not use the word composition). Bound: Thm 8.1, p. 16.
  DM p. 18 says that after fixing $f$ the function "is exactly" $f\diamond
  \oplus_{n/2m}$; Tal p. 13 writes $A_h=h\circ\oplus_m$.
- Part 1.2, "charges for one random level" — **not found** in Håstad 1998. It is the
  seed's interpretation.

The remaining sentences, numbered as in the seed:

2. "Random restrictions turn each parity block into a literal or a constant." —
   **corrected.** Håstad's proof (p. 16) applies $R_p$ with
   $p=\frac{2\log n\log\log n}n$ and shows that with probability $1-o(1)$ every group
   keeps at least one live variable. It does not say that a block becomes a literal; a
   group with several live variables keeps their parity. Tal's proof of Lemma 7.1
   (p. 12) uses another distribution: one live variable per row, the rest fixed; there
   each block becomes a literal.
3. "Shrinkage bounds what is left of the formula." — **confirmed**: the proof of Thm
   8.1 (p. 16, page image) bounds the expected remaining size by the main theorem as
   $O(Sn^{-2}(\log n)^{7/2}(\log\log n)^2+1)$.
4. "What is left must still compute a random function of about $\log N$ bits, and that
   costs by counting." — **corrected.** Håstad fixes the table to a function of $\log n$
   variables that requires formula size $\Omega(n/\log\log n)$, cited from Wegener's
   book ([8], Ch. 4, Thm 3.1), p. 16. The source says "there is a function"; it does
   not say random, and it does not say how the cited theorem is proved. $N=2n$ here.
   (DM p. 18 and Tal p. 13 cite [Juk12, Theorem 1.23] for the same step; not read.)

### 5.4 `EXPEDITION-2.md` Appendix C

- **"Universal relation"**: "The task of finding a difference between two distinct
  strings, with no function attached" — **confirmed** for the promise form: GM p. 117,
  KM p. 48:3, EI pp. 2 to 3 (the "Universal Game"), DM p. 48. Qualification: the formal definition that GM use (Def. 2.20,
  p. 124) drops the promise and adds the answer $\bot$ on equal inputs; GM say this
  changes the complexity by at most two bits.
- **"Andreev's function"**: "A function with part of its input a truth table $h$: $h$
  applied to parities of blocks" — **confirmed**: Hå pp. 15 to 16; Ta p. 13; DM p. 18.
  The block sizes differ by paper (Section 2.1).
- **"Shrinkage"**: "Under a random restriction that keeps each variable with
  probability $p$, a De Morgan formula shrinks by a factor about $p^2$" —
  **corrected** in its terms: the bound has an additive term. Hå Thm 7.1, p. 9:
  $O(p^2(1+(\log\min(\frac1p,L))^{3/2})L+p\sqrt L)$; Ta Thm 1.2, p. 2:
  $O(p^2L(f)+p\sqrt{L(f)})$, for the formula complexity of the function. The
  restriction sets the other variables to uniform random bits (Section 2.7).

## 6. Abstract against full text

- **Hå** abstract (p. 1): $O(p^2(\log\frac1p)^{3/2}L+p\sqrt L)$. Thm 7.1 (p. 9) has
  $1+(\log\min(\frac1p,L))^{3/2}$ in place of $(\log\frac1p)^{3/2}$. The abstract's
  $\Omega(n^{3-o(1)})$ is made precise in Thm 8.1.
- **Ta** abstract: shrinkage by $O(p^2)$. Thm 1.2 has the additive $p\sqrt{L(f)}$.
  The abstract calls the Andreev bound tight up to the $\log\log n$ factor; no proof of
  the upper bound was found (S-Ta1).
- **DM** abstract (ECCC page): "extend the argument of Edmonds et al." to $f\diamond g$
  with $g$ parity. The full text proves it for formula size, with loss
  $2^{\tilde O(\sqrt{m+\log n})}$ (Thm 1.2).
- **GM** abstract (p. 114): "an analogue of the conjecture holds" for a function with a
  universal relation. The full text proves Thm 1.6 with loss $O(1+\frac mn)\log m$ and
  calls it "closely related" to the analogue (1.4) (p. 118).
- **EI** abstract (p. 1): "almost optimal lower bound of $dk-O(d^2(k\log k)^{1/2})$".
  The full text (p. 4) says "almost tight for $d=o((k/\log k)^{1/2})$".
- **KM** abstract: "almost tight lower bounds". The proved bounds have loss $O(\log m)$;
  the $O(\log^* m)$ bounds are deferred (p. 48:5); and the proof of the $O(\log m)$
  bound itself defers Lemma 25 (p. 48:16).

## 7. Not verified

- Read depth per paper (sections read in full; all else unread):
  - Hå: Sects. 1, 2, 8, 9 (pp. 1 to 2, 15 to 17); the statements of Lemma 4.1,
    Thm 5.2, Lemma 6.1, Thm 7.1, Lemma 7.2. Sects. 3 to 7 proofs not read.
  - Ta rev. 1: abstract, Sect. 1 to the end of 1.1 (pp. 1 to 2), Sect. 7 (pp. 11 to
    13), Sect. 8 (p. 13). Sects. 2 to 6 not read; searched for "upper bound" and
    "Andreev" only. The de Morgan formula and $L(f)$ are defined on p. 1 (read).
  - Ta original (2014): abstract, Sect. 1.1 (p. 2), Sect. 7 "Open Ends" (p. 12). The
    rest searched only, for "composition", "Lemma 7", "Theorem 7" and "Andreev".
  - DM rev. 2: Sect. 1 to before 1.1 (pp. 3 to 4), Sects. 2.1 to 2.3 (pp. 8 to 11),
    the statements of Fact 2.22, Thm 2.23 and Cor. 2.24 (p. 13), Sect. 3 to the end of
    3.1 (pp. 13 to 15), the end of Sect. 3.3 and Sect. 3.4 (pp. 17 to 18), Sect. 8
    (pp. 45 to 48), Sect. 9 (pp. 48 to 51). Sects. 1.1 to 1.3, 2.4 to 2.6 (except the
    statements named), 3.2, most of 3.3, 4 to 7 not read.
  - GM SICOMP: Sect. 1 to the end of 1.2 except 1.2.1 (pp. 114 to 119), Sects. 2.1,
    2.3.1, 2.4 (pp. 120 to 125), Sect. 3 opening and Def. 3.1 (p. 126), the end of
    Sect. 3 with Remark 3.11 and footnote 8 (p. 129). Rev. 11: Sect. 1.3 (pp. 8 to 9),
    Sect. 2.4 (p. 14), Sect. 3.2.1 opening and Thm 3.10 with its proof (pp. 21 to 22),
    Sect. 4 opening and Sect. 4.1 opening with Thm 1.11 (pp. 23 to 24), Defs. 5.1, 5.2,
    Thm 5.3 and Remark 5.4 (p. 35). A list of every numbered statement of rev. 11 was
    made by text search. The rest not read.
  - EI: Sects. 1, 2 (pp. 1 to 5), Thm 5.4 (p. 17), the end of Sect. 6 (p. 23), Sect. 7
    to the open-problem paragraph (pp. 23 to 24). Sects. 3 to 6 not read. A list of
    every numbered statement was made by text search: Thms 1.2, 2.6, 2.7, 5.4, 7.2,
    Lemmas 2.3, 4.3 to 4.10, 5.1 to 5.3, 6.1 to 6.3, 7.3, 7.4; the table holds every
    theorem among them.
  - KM: abstract; Sects. 1 to 1.2 (pp. 48:1 to 48:6); the end of Sect. 1.3 and Sect. 2.1
    (p. 48:9); Sects. 2.2 to 2.4 (pp. 48:10 to 48:12); Sect. 3 opening (p. 48:12); the
    appendix only located for its deferrals and the statements of Prop. 24, Lemma 25,
    Thm 26, Claim 27 (pp. 48:14 to 48:16). Most of Sect. 1.3 and the appendix proofs
    not read. Numbered statements by text search: Conjectures 2 to 4, Thms 5 to 8,
    Cor. 9, Def. 10, Thm 15, Lemmas 17, 21 to 23, 25, 28, Prop. 24, Thm 26, Claim 27.
- Formulas read on page images (run 1): Hå pp. 1, 9, 16; Ta pp. 2, 12, 13; DM p. 4; GM
  pp. 118, 126; GM rev. 11 pp. 5, 9, 14; EI pp. 4, 5, 17, 23; KM pp. 48:5, 48:12.
- Formulas read again on page images in run 2, at 250 to 300 dpi: Hå pp. 1, 9 (Thm
  7.1), 16 (Thm 8.1, its proof, Sect. 9); Ta rev. 1 abstract and printed pp. 1, 2, 12,
  13 (printed p. 11, the Sect. 7 heading: extracted text only); Ta original abstract
  and printed p. 2; DM pp. 3, 4, 14, 15, 18, 47, 48, 49, 50, 51;
  GM SICOMP pp. 118, 129; GM rev. 11 pp. 8, 9, 14, 22, 24; EI pp. 1, 3, 4, 5, 17, 23;
  KM pp. 48:3, 48:4, 48:5, 48:6, 48:9, 48:12.
  **Extracted text only**: Hå Lemma 4.1, Thm 5.2, Lemma 6.1 (pp. 5 to 7); DM Def. 8.1
  (p. 45; the same definition on p. 4 read on a page image), Claim 8.3 and its proof
  (p. 47); GM p. 117 and Defs. 2.20, 3.1 (pp. 124, 126 to 127; the first audit read
  them on page images); GM rev. 11 Thm 5.3 (p. 35) and the definition of
  $R_{\oplus_m\diamond U_n}$ (p. 24); DM p. 8 (the definition of $\tilde O$; confirmed
  by the first audit); EI Thm 7.2 (p. 23; read on a page image in run 1) and p. 24; KM
  the bounds of EIRS and Håstad,
  Wigderson reported at the foot of p. 48:3, Lemmas 21 to 23 (p. 48:12), the appendix
  statements (pp. 48:14 to 48:16), Defs. 11 to 14.
- Author copies against printed versions: not compared for Hå, EI. The printed DM
  journal text and the FOCS texts of Tal and EI, the STOC text of GMWW and the FOCS
  1993 text of Håstad were not opened.
- The LIPIcs DOI of the DM conference version was taken from a web search result and
  not resolved.
- KM: no full version found; KM-1 rests on a lemma whose proof is not in the version
  read.
