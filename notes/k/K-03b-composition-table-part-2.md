# K-03b. The composition table, part 2

Scout run 1 of 8 Dec 2026. Status claimed: sourced, at the read depth given per paper
in Section 0 and Section 9. Everything marked "scout's remark" or "scout's reading" is
my own and is unaudited. No proofs. The sources of the first half (Håstad, Tal, Dinur
and Meir, Gavinsky and others, Edmonds and others, Koroth and Meir) are not read here;
they belong to K-03a. Layout, column names and row labels follow
`notes/k/K-03a-composition-table-part-1.md`, so that the two halves join.

**Notation of this sheet.** $D$, $L$, $KW_f$, $U_n$ as in `e2/STATE.md` and K-03a.
$f\diamond g$ as in N4 and K-02 (1.9): outer function first. All five papers write
$f\diamond g$ with the outer function first. Letters differ:

- de Rezende and others (dR), Meir 2025 (Me), Filmus, Meir, Tal (FMT): outer
  $f\colon\{0,1\}^m\to\{0,1\}$, inner $g\colon\{0,1\}^n\to\{0,1\}$. Same as N4.
- Mihajlin, Smal (MS): Def. 1 (p. 38:2) the same; but in the universal-relation results
  the outer object is $U_n$ and the inner function is written $g$ or $f$ (Thm 21,
  Thm 49).
- Wu: outer $U_m$, inner $f\colon\{0,1\}^n\to\{0,1\}$ (p. 4). In Wu, $f$ is the
  **inner** function.
- dR, Me, Wu define $KW_f$ with Alice on $f^{-1}(1)$ (dR p. 5, Me p. 3, Wu p. 3). MS
  Def. 3 (p. 38:2) gives Alice $f(x)=0$. Scout's remark: the two differ only by the roles
  of the players (as K-03a notes for its sources).

Abbreviations of rows: dR = de Rezende and others, journal text; Me = Meir 2025, arXiv
v5; MS = Mihajlin, Smal, LIPIcs; FMT = Filmus, Meir, Tal, Theory of Computing; Wu = Wu,
ECCC revision 1.

## 0. Identification and versions

Registries queried on 8 Dec 2026: Crossref (`api.crossref.org/works/<doi>`), DataCite
(`api.datacite.org/dois/<doi>`) and the doi.org handle API. Title, first author and
year compared with the citation of the dispatch in each case.

### 0.1 de Rezende, Meir, Nordström, Pitassi, Robere (dR)

| Version | Identifier | Resolves to / date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1, v2 | arXiv 2007.02740 | 6 Jul 2020; 27 Jan 2021 (listing as recorded in K-04-prior-art; not re-queried) | | yes | no |
| ECCC TR20-099 and revision 1 | | 6 Jul 2020; 27 Jan 2021 (same record) | | yes | no |
| Conference | doi 10.1109/FOCS46700.2020.00013 | Crossref: "KRW Composition Theorems via Lifting", Susanna F. de Rezende, Or Meir, Jakob Nordstrom, Toniann Pitassi, Robert Robere; 2020 IEEE 61st FOCS, pp. 43 to 49, Nov 2020. Matches | | not found | no |
| Journal | doi 10.1007/s00037-024-00250-7 | Crossref: "KRW Composition Theorems via Lifting", same five authors (Crossref splits the first name as given "Susanna F. de", family "Rezende"); computational complexity 33, issue 1, article 4; online 29 Apr 2024; print Jun 2024. Matches | CreationDate 2024-04-29, ModDate 2024-06-29 | **yes**: the typeset journal text on NSF PAR, `https://par.nsf.gov/servlets/purl/10596072` (97 pp.; title page "comput. complex. (2024) 33:4", "published online April 29, 2024") | **yes: read** |
| arXiv v3 | arXiv 2007.02740v3 | 7 May 2025 (stamp on p. 1); title page dated "May 8, 2025" | CreationDate 2025-05-07 | yes (held) | yes: compared, see below |
| Corrections | none found | Crossref `relation` empty, no `update-to` | | | |

Checked: the earlier run's finding that the journal text has an open copy is right.
The file held at `sources/pdf/deRezende-...-journal-NSF-PAR-10596072.pdf` (SHA-256
prefix `d4148734`) is the publisher's typeset text: it carries the journal's running
heads ("Page $k$ of 97") and the publisher's notes (pp. 1, 91). Journal page $k$ is PDF
page $k$.

Version read: the journal text, the version of record. arXiv v3 is later by date; it is
an author version in another layout (58 pp.). Compared in both files (text layers;
journal statements also on page images): Theorems 3.1, 4.1, 5.1, 6.7, 6.10, 6.13 have
the same wording and the same bounds. Differences seen in both files: the numbering of
the introduction (arXiv v3: Conjecture 1.1, Theorem 1.2, Conjecture 1.4, Theorem 1.5;
journal: Conjecture 1.2, Theorem 1.4, Conjecture 1.7, Theorem 1.9); the last theorem of
Section 6 is Theorem 6.14 in arXiv v3 and Theorem 6.15 in the journal, with the same
statement. Other differences: not determined. The FOCS 2020 text was not opened.

### 0.2 Meir 2025 (Me)

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1 to v4 | arXiv 2306.00615 | 1 Jun, 27 Jun, 11 Jul, 27 Jul 2023 (K-04-prior-art; not re-queried) | | yes | v1 held, not read here |
| ECCC TR23-078, report and revisions 1 to 5 | | 30 May 2023 to 12 Feb 2025 (same record) | | yes | no |
| Conference | doi 10.1109/FOCS57990.2023.00064 (K-04-prior-art, Crossref title search; not re-resolved here) | FOCS 2023. arXiv v5 footnote, p. 1: "A preliminary version of this work appeared in FOCS 2023" | | not found | no |
| arXiv v5 | arXiv 2306.00615v5 | 12 Feb 2025 (stamp, p. 1); title page "February 13, 2025" | CreationDate 2025-02-12 | yes (held, SHA-256 prefix `821ab345`) | **yes: read** |
| Journal | doi 10.1137/23M158615X | Crossref: "Toward Better Depth Lower Bounds: A KRW-like Theorem For Strong Composition", Or Meir; SIAM J. Comput. 54(5), pp. 1193 to 1240; online 5 Sep 2025; print 31 Oct 2025. Matches | | **not found** (one web search; the search returned the arXiv and ECCC records, a repository listing and no open copy of the journal text) | no |
| Corrections | none found | Crossref `relation` empty | | | |

Version read: arXiv v5, the latest open version. The journal text is later and has no
open copy found: listed for the owner. Differences between v5 and the journal: not
determined. Printed page $k$ of v5 is PDF page $k$.

### 0.3 Mihajlin, Smal (MS)

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| ECCC TR20-116, report and revision 1 | | 1 Aug 2020; 25 Nov 2020 (K-04-prior-art; not re-queried) | | yes | no |
| ECCC TR20-116, revision 2 | | 19 May 2021 (title page) | CreationDate 2021-05-19 | yes (held, `c36add40`) | yes: compared, see below |
| Conference | doi 10.4230/LIPIcs.CCC.2021.38 | **Resolved here.** Not in Crossref ("Resource not found"); registered at DataCite. DataCite: "Toward Better Depth Lower Bounds: The XOR-KRW Conjecture", Ivan Mihajlin, Alexander Smal; Schloss Dagstuhl; issued 2021; available 8 Jul 2021; `IsVersionOf` `https://eccc.weizmann.ac.il/report/2020/116/`. The doi.org handle points to the DROPS page. Matches the citation | XMP CreateDate 2021-06-29 | yes (held, `128c9efb`) | **yes: read** |

So the seed's note in Appendix D ("the registry returned no title") is explained: the
DOI is a DataCite DOI, and Crossref does not hold it. Version read: LIPIcs, CCC 2021,
pp. 38:1 to 38:24, the latest open version. Its p. 38:1 names ECCC TR20-116 as the full
version. Compared with revision 2 (text layers): the statements of Theorems 9, 21, 23,
40, 43, 49 and Conjectures 11, 14, 15 have the same wording and bounds. Theorem 40
prints $\frac1{\log 2.5}$ in LIPIcs and $\frac1{\log\frac52}$ in revision 2. The
reference labels differ. Other differences: not determined. Report and revision 1:
not opened.

### 0.4 Filmus, Meir, Tal (FMT), located in this run

Located by one web search under "Filmus Meir Tal shrinkage under random projections
cubic formula lower bounds AC0".

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1, v2 | arXiv 2012.02210 | 3 Dec 2020; 29 Dec 2020 (arXiv listing) | | yes | no |
| Conference | doi 10.4230/LIPIcs.ITCS.2021.89 | DataCite: "Shrinkage Under Random Projections, and Cubic Formula Lower Bounds for AC0 (Extended Abstract)", Yuval Filmus, Or Meir, Avishay Tal; issued 2021, available 4 Feb 2021; `IsVersionOf` an author-page file `yuvalfilmus.cs.technion.ac.il/Papers/shrinkage.pdf`. Wu's reference list gives ITCS 2021, LIPIcs 185, pp. 89:1 to 89:7 | | yes (DROPS; not downloaded) | no |
| Journal | doi 10.4086/toc.2023.v019a007 | Crossref: authors Yuval Filmus, Or Meir, Avishay Tal; Theory of Computing 19, issue 1, pp. 1 to 51, 2023; **Crossref gives an empty title**. The doi.org handle points to `theoryofcomputing.org/articles/v019a007`; that page gives the title "Shrinkage under Random Projections, and Cubic Formula Lower Bounds for $\mathsf{AC}^0$", received 19 Feb 2021, revised 28 Dec 2021, published 5 Dec 2023, CC-BY licence. Matches the citation of the dispatch (authors, subject) | CreationDate 2023-12-05 | **yes** (open access journal) | **yes: read** |
| arXiv v3 | arXiv 2012.02210v3 | 5 Dec 2024, submitted "via Theory of Computing Administrator as proxy"; the arXiv record carries the journal DOI | CreationDate 2024-12-09 | yes | downloaded; compared by page count only |

Version read: the journal text (Theory of Computing 19(7), 51 pp.; printed page $k$ =
PDF page $k$). arXiv v3 is later by date, has 51 pages and was posted by the journal's
administrator; scout's reading: it is the journal text. Their text layers differ in
encoding, so a `diff` was not informative; whether the two files are identical is not
determined. ITCS 2021 (7 pages, extended abstract): not opened.

### 0.5 Wu (Wu), located in this run

Located by one web search under "Hao Wu composition theorem universal relation most
functions effective restriction ECCC".

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| ECCC report | ECCC TR23-151, `eccc.weizmann.ac.il/report/2023/151/` | received 11 Oct 2023, published 18 Oct 2023 (ECCC page); title page "October 11, 2023"; title "An Improved Composition Theorem of a Universal Relation and Most Functions via Effective Restriction", Hao Wu | CreationDate 2023-10-18 | yes | **yes: statements of Thms 3.5, 3.6 compared (text layer)** |
| ECCC revision 1 | same report | accepted 12 Nov 2023 (ECCC page); title page "November 12, 2023"; same title | CreationDate 2023-11-12 | yes | **yes: read** |
| Other versions | none found | a second web search (author, title words, "conference OR journal 2024 OR 2025") returned no conference or journal version | | | |

No DOI or arXiv identifier exists for this paper among what was found; the ECCC report
number is the identifier. Version read: revision 1. Differences seen in both files
(original: extracted text only; revision 1: page image of p. 21):

- Thm 3.5 (boosting theorem). Original: conclusion
  $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s+(1-\epsilon)n-\log m-2\log n-4$.
  Revision 1: $\ge s+(1-\epsilon)n-\log m-6$.
- Thm 3.6. Original: hypotheses $n>2\log m+2\log n+7$,
  $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+2\log n+5}n)$; loss term
  $-\epsilon n-\log m-2\log n-9$. Revision 1: $n>2\log m+\log n+9$,
  $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+\log n+7}n)$; loss term
  $-\epsilon n-\log m-\log n-11$.
- The asymptotic statements (Thms 1.5, 1.6, 4.2: $m+n-O(\sqrt m)$) read the same in
  both text layers. Other differences: not determined.

## 1. The table

One row per composition theorem that the paper proves, plus marked rows for statements
that the paper states without proof or reports from others. Rule-4 fields: "model" is
the communication model or the formula model named in the "measure" column.

### 1.1 Proved in the version read

| # | Source, no., page | Outer | Inner | Notion | Measure | Bound, every parameter | Conditions; rule-4 fields |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dR-1 | dR Thm 3.1, p. 32 (formal form of Thm 1.4, pp. 9 to 10) | $f\colon\{0,1\}^m\to\{0,1\}$ non-constant **monotone** | $g\colon\{0,1\}^n\to\{0,1\}$ non-constant monotone, such that a lifted search problem $S\diamond\mathrm{gd}$ reduces to $mKW_g$ | monotone composition $mKW_f\diamond mKW_g$ ($=mKW_{f\diamond g}$, p. 8); a reduction in the sense of Def. 2.7 | $\log L$, $L$ = protocol size (Def. 2.5); by Thm 2.17, $L(mKW_{X\times Y})=mL(X\times Y)$, monotone formula size | For every $\eta>0$ there is $c\in\mathbb N$ such that: for all such $f,g$, every search problem $S\subseteq\{0,1\}^\ell\times\mathcal O$ and every $\mathrm{gd}\colon\{0,1\}^t\times\{0,1\}^t\to\{0,1\}$ with $t\ge c\cdot\log(m\cdot\ell)$ and $\mathrm{disc}(\mathrm{gd})\le2^{-\eta\cdot t}$ such that $S\diamond\mathrm{gd}$ reduces to $mKW_g$: $\log L(mKW_f\diamond mKW_g)\ge\log L(mKW_f)+\Omega(Q(S)\cdot t)$. Constant in $\Omega$ and its dependence on $\eta$: not stated in the source | Quantifiers in the source's order, page image p. 32. Model: deterministic protocols (Defs. 2.1 to 2.5, pp. 18 to 19); monotone formulas: binary tree, leaves labelled by input variables, internal vertices AND or OR, size = number of leaves (Def. 2.11, p. 21); $Q(S)$ = deterministic query complexity (Def. 2.20, p. 23); uniformity: not stated in the source. The intro says the formal statement "refers to formula complexity rather than depth complexity" (p. 10) |
| dR-2 | dR Thm 3.2, p. 33 | monotone $f$ | monotone $g$ | reduction: $mKW_f\diamond mKW_g$ reduces to $mKW_f\circledast mKW_g$, where a solution must also satisfy $a_i>b_i$ (Sect. 3.1.1, p. 33) | reduction (Def. 2.7) | no bound; a reduction with $R_{out}$ the identity. "Karchmer et al. (1995) implicitly observed" it (p. 33) | proof given, p. 33. Remark 3.3 (p. 34): it "works in the monotone setting but not in the non-monotone and the semi-monotone settings" |
| dR-3 | dR Thm 4.1, p. 54 (formal form of Thm 1.9, p. 13) | universal relation $U_m$ (non-monotone) | $g\colon\{0,1\}^n\to\{0,1\}$ non-constant monotone, with an **injective** reduction from $S_\phi\diamond\mathrm{eq}$ to $mKW_g$ | **semi-monotone composition** $U_m\diamond mKW_g$ (Def. 1.6 with the promise $a\ne b$ in place of $f(a)=1,f(b)=0$, p. 12; sub-problem Def. 4.3, pp. 55 to 56) | $\log L$ | Let $m\in\mathbb N$, $g$ as stated, $\mathrm{eq}$ the equality function on strings of length $t$. If some CNF contradiction $\phi$ over $\ell$ variables has $S_\phi\diamond\mathrm{eq}$ reducing to $mKW_g$ by an injective reduction and $t\ge2\log\ell$, then (4.2) $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)$. Constant in $\Omega$: not stated in the source | Page image p. 54. $NS_{\mathbb F_2}$: Nullstellensatz degree over $\mathbb F_2$ (Def. 2.23, p. 25). The proof bounds the Razborov rank measure over $\mathbb F_2$ (p. 56). Model: deterministic protocols; uniformity: not stated in the source. The outer object is the universal relation only: the paper proves Conj. 1.7 "only ... for the case where the outer relation $KW_f$ is replaced with the (non-monotone) universal relation" (p. 12) |
| dR-4 | dR Thm 6.7, p. 81 | (i) every non-constant monotone $f\colon\{0,1\}^m\to\{0,1\}$; (ii) $U_m$ | $\mathrm{stConn}_n$: adjacency matrix of a directed graph on $n$ vertices with distinguished $s,t$; outputs whether $s,t$ are connected (p. 80) | (i) monotone; (ii) semi-monotone | (i) $\log L$; (ii) $CC$ | For every such $f$ and every sufficiently large $n$: (i) $\log L(mKW_f\diamond mKW_{\mathrm{stConn}_n})=\log L(mKW_f)+\Omega(\log L(mKW_{\mathrm{stConn}_n}))$; (ii) $CC(U_m\diamond mKW_{\mathrm{stConn}_n})\ge m+\Omega(CC(mKW_{\mathrm{stConn}_n}))$ | Page image p. 81. Line (i) is printed with "$=$" and an $\Omega$ term; scout's reading: a lower bound. "Sufficiently large": threshold not stated in the source. Whether (ii) holds for every $m$: the statement quantifies "for every non-constant monotone function $f\colon\{0,1\}^m\to\{0,1\}$", so $m$ is fixed by $f$; scout's reading. Uniformity: not stated |
| dR-5 | dR Thm 6.10, p. 85 | (i) every non-constant monotone $f$; (ii) $U_m$ | $\mathrm{Clique}_{n,k}$: adjacency matrix of an $n$-vertex graph; whether it has a $k$-clique (p. 83) | (i) monotone; (ii) semi-monotone | (i) $\log L$; (ii) $CC$ | There is a constant $\varepsilon>0$ such that for every such $f$, every sufficiently large $n$ and every $k\le2^{\varepsilon\sqrt{\log n}}$: (i) $\log L(mKW_f\diamond mKW_{\mathrm{Clique}_{n,k}})=\log L(mKW_f)+\Omega(k)$; (ii) $CC(U_m\diamond mKW_{\mathrm{Clique}_{n,k}})\ge m+\Omega(k)$ | Page image p. 85; "$=$" read as in dR-4. In the proof $\varepsilon=\sqrt{1/(10c)}$, $c$ from dR-1 with $\eta=\frac12$ (p. 85) |
| dR-6 | dR Thm 6.13, p. 88 | every non-constant monotone $f$ | $\mathrm{Gen}_n$: input $T\subseteq[n]^3$; whether $T$ generates $n$ (p. 87) | monotone | $\log L$ | There is $\varepsilon>0$ such that for every such $f$ and every sufficiently large $n$: (6.14) $\log L(mKW_f\diamond mKW_{\mathrm{Gen}_n})=\log L(mKW_f)+\Omega(n^\varepsilon)$ | Page images pp. 88, 89. The proof takes $\varepsilon=\frac1{4c+2}$, $c$ from dR-1 with $\eta=\frac12$ (p. 88) |
| dR-7 | dR Thm 6.15, p. 89 (arXiv v3: Thm 6.14) | $U_m$ | $\mathrm{Gen}_n$ | semi-monotone | $CC$ | For every $m\in\mathbb N$ and every sufficiently large $n$: $CC(U_m\diamond mKW_{\mathrm{Gen}_n})\ge m+\Omega(n^{1/6})$ | Page image p. 89. Proof via dR-3 with the pebbling contradiction $\mathrm{Peb}_{\Delta_h}$, $NS_{\mathbb F_2}\ge\Omega(h)$, $t=\lceil2\log\ell\rceil$, $n=\Theta(h^6)$ (p. 89) |
| Me-1 | Me Thm 3.1, p. 24 (formal form of Thm 1.6, p. 5) | every non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | **some** $g\colon\{0,1\}^n\to\{0,1\}$ (existence) | **strong composition** $KW_f\circledast KW_g$ (Def. 1.5, p. 5) | $CC$, deterministic | There is a constant $\gamma>0.04$ such that for every non-constant $f$ and every $n\in\mathbb N$ there is $g$ with (5) $CC(KW_f\circledast KW_g)\ge\log L(KW_f)-(1-\gamma)\cdot m+n-O(\log(m\cdot n))$ | Page image p. 24. $L(KW_f)=L(f)$, de Morgan formula size (Thm 2.20, p. 20; Defs. 2.5, 2.6, p. 17: leaves labelled by literals, AND and OR gates, size = leaves; $D(f)$ = least formula depth). The informal Thm 1.6 (p. 5) has $CC(KW_f)$ in place of $\log L(KW_f)$; p. 6: that is "the only difference". Me p. 5: "The strong composition ... is not a KW relation, and hence our result does not imply depth lower bounds." Uniformity: not stated |
| Me-2 | Me Lemma 3.3, p. 25 | non-constant $f$ | some $g$ on $n$ bits | (a) $KW_f\diamond KW_g$ against $KW_f\diamond MUX_n$; (b) $KW_f\circledast KW_g$ against $KW_f\circledast MUX_n$ (Def. 3.2, p. 25) | $CC$ against $CC^{phd}$ (Def. 2.31, p. 24) | (a) there is $g$ with $CC(KW_f\diamond KW_g)\ge CC^{phd}(KW_f\diamond MUX_n)-\log(m\cdot n)-3$; (b) there is $g$ with $CC(KW_f\circledast KW_g)\ge CC^{phd}(KW_f\circledast MUX_n)-\log(m\cdot n)-4$ | Extracted text, p. 25. The proof is given for (b); (a) "can be proved similarly" (p. 25). The proof builds a protocol of complexity $c+\lceil\log(m\cdot n)\rceil+3$ (p. 25); scout's remark: the "$-4$" of (b) then covers the ceiling. Remark 3.4: "a straightforward adaptation of the proofs in [MS21]" |
| Me-3 | Me Thm 3.9 (structure theorem), p. 26 | $f\colon\{0,1\}^m\to\{0,1\}$ | multiplexor | $KW_f\circledast MUX_n$ | length of a protocol | There is $\gamma>0.04$ such that for every $f$, $n$ and every partially half-duplex protocol $\Pi$ for $KW_f\circledast MUX_n$ and every $\gamma$-live transcript $\pi_1$ of $\Pi$: the complexity of $\Pi$ is at least $\lvert\pi_1\rvert+n-O(\log(m\cdot n))$ | "$\gamma$-alive" (Def. 3.8, p. 26): a set $\mathcal V$ of balanced functions with $\lvert\mathcal V\rvert\ge2^{-m}\lvert\mathcal V_0\rvert$; for every $g\in\mathcal V$, $\log L(\mathcal A_{\pi_1}(g)\times\mathcal B_{\pi_1}(g))\ge(1-\gamma)m+\kappa\log m+\kappa$; and the density bounds $2^{-\gamma m+1}$ on $\mathcal X_{\pi_1}(g,a),\mathcal Y_{\pi_1}(g,b)$; $\kappa\ge8$ a universal constant. Extracted text only |
| Me-4 | Me Lemmas 4.2 and 4.4, p. 29 | $f$ | multiplexor | 4.2: $KW_f\diamond MUX_n$; 4.4: $KW_f\circledast MUX_n$ | length of a partially half-duplex protocol | For every transcript $\pi_1$ with $\mathcal V_{\pi_1}\ne\emptyset$, the complexity of $\Pi$ is at least $\lvert\pi_1\rvert+\log\log\chi(\mathcal G_{\pi_1})-\log\log\log\chi(\mathcal G_{\pi_1})-4$, $\chi$ the chromatic number of the characteristic graph (Defs. 4.1, 4.3, p. 29) | Extracted text only. Me p. 29: "[MS21] implicitly proved a similar result" with the clique number in place of $\chi$. Me applies the method only to $\circledast$ (p. 29) |
| MS-1 | MS Thm 9, p. 38:4; proof App. B, p. 38:24 | non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | the multiplexer **function** $M_n\colon\{0,1\}^{2^n}\times\{0,1\}^n\to\{0,1\}$, $M_n(f,x)=f_x$ (Def. 6, p. 38:4) | composition of functions, $KW_{f\diamond M_n}$ | $CC$ | For all $m,n\in\mathbb N$ with $n\ge6\log m$ and every non-constant $f$: $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$ | Page images pp. 38:4, 38:24. **The proof rests on a cited bound**: it reduces $KW_f\diamond U_n$ to $KW_{f\diamond M_n}$ with loss $O(\log n)$, then uses "the following bound from [13]": $CC(KW_f\diamond U_n)\ge\log L(f)+n-O(\log^*n)$; [13] is Koroth, Meir, APPROX-RANDOM 2018 (p. 38:23). Scout's remarks, unaudited: (1) K-03a records that bound as KM-3 (Thm 6, with $O(\log^*m)$ and $n\ge6\log m$), whose proof is deferred to a full version not found (K-03a Sect. 1.2); (2) the two steps of the proof as printed give loss $O(\log n)+O(\log^*n)$, while the theorem states $O(\log^*n)$; not resolved here. $L(f)$: "the minimal size of De Morgan formula computing $f$" (p. 38:4) |
| MS-2 | MS Thm 21, p. 38:7; restated and proved p. 38:19 onwards | $U_n$ | **some** $g\colon\{0,1\}^n\to\{0,1\}^n$ (existence) | **XOR-composition** $U_n\boxplus KW_g$ (Def. 20, p. 38:7) | $CC$ | For all $n\in\mathbb N$ there is $g$ with $CC(U_n\boxplus KW_g)\ge1.5n-O(\log n)$ | Page image p. 38:7. Trivial upper bound $CC(KW_g)+n+O(\log n)\le2n+O(\log n)$ (p. 38:7). Model: deterministic protocols; proof through partially half-duplex protocols (Def. 44, p. 38:19). Uniformity: not stated |
| MS-3 | MS Thm 23, p. 38:8; proof Sect. 3, p. 38:14 onwards | $U_n$ | $MUX_n$, the same-function multiplexer game (Def. 7, p. 38:4) | XOR-composition $U_n\boxplus MUX_n$ (Def. 22, p. 38:8) | $CC$ | For all $n\in\mathbb N$: $CC(U_n\boxplus MUX_n)\ge1.5n-o(n)$ | Page image p. 38:8. Rate in $o(n)$: not stated in the statement |
| MS-4 | MS Thm 40, p. 38:17; proof p. 38:18 | $U_n$ | $MUX_n$ | XOR-composition | $CC^{hd}$, half-duplex | For all $n$: $CC^{hd}(U_n\boxplus MUX_n)\ge(\frac1{\log2.5}+\frac14)n-O(1)\ge1.006n-O(1)$ | Statement: extracted text; the bound read on the page image of the proof (p. 38:18) |
| MS-5 | MS Thm 43, p. 38:18 | $U_n$ | some $g\colon\mathbb B^n\to\mathbb B^n$ | XOR-composition | $CC$ | There is $g$ with $CC(U_n\boxplus KW_g)\ge1.006n$ | Page image p. 38:18. Derived from MS-4 and Lemma 42 ($CC(U_n\boxplus KW_g)\ge CC^{hd}(U_n\boxplus MUX_n)-O(\log n)$ for some $g$); scout's remark: the statement has no error term although Lemma 42 loses $O(\log n)$ |
| MS-6 | MS Thm 49, App. A, p. 38:23; proof pp. 38:23 to 38:24 | $U_n$ | **some** Boolean $f$ (existence) | **block composition** $U_n\diamond g_m$ with rejection (Def. 48, p. 38:23) | $CC$ | There is $f\colon\{0,1\}^n\to\{0,1\}$ with $CC(U_n\diamond f_n)\ge1.5n-O(\log n)$ | Page images pp. 38:23, 38:24. Def. 48: $A,B\in\{0,1\}^{n\times m}$; output $(i,j)$ with $A[i,j]\ne B[i,j]$, or $\bot$ if $g(A[i])=g(B[i])$ for all $i\in[n]$. The proof builds $f\colon\{0,1\}^{n+\log n+1}\to\{0,1\}$, $f(x)=b_x\oplus g(x')[i_x]$, from the $g$ of MS-7, and ends with $CC(U_l\diamond f_l)\ge1.5n-O(\log n)$, $l=n+\log n+1$ (p. 38:24); scout's remark: the input length of $f$ in the statement ($n$) and in the proof ($n+\log n+1$) differ; the step to "$CC(U_n\diamond f_n)$" is one line |
| MS-7 | MS Thm 51, p. 38:23 | $U_n$ | some $g\colon\mathbb B^n\to\mathbb B^n$ | XOR-composition, variant $U_n\boxplus KW'_g$ (Def. 50: reject only if $x_a\oplus g(y_a)=x_b\oplus g(y_b)$) | $CC$ | For all $n$ there is $g$ with $CC(U_n\boxplus KW'_g)\ge1.5n-O(\log n)$ | Proof: one sentence, "if we do not use Lemma 35 in the proof of Theorem 21 then we prove" it (p. 38:23). Recorded here as proved by reference to the proof of MS-2; scout's reading |
| MS-8 | MS Thm 12, p. 38:5 | conditional | | iterated XOR-composition $f\boxplus_m g_1\boxplus_m\dots\boxplus_m g_t$ | $D$ | If Conjecture 11 holds then $\mathsf P\ne\mathsf{NC}^1$ | Page image p. 38:5. Proof given (p. 38:5): $h_t$ with $t=\log n$, input size $N=n^{O(1)}$, $D(h_{\log n})\ge\varepsilon\log^2n-O(\log n)$. Not a composition bound; recorded because it is a theorem on iterated composition |
| FMT-1 | FMT Thm 8.1, p. 33 | every non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | every non-constant $g\colon\{0,1\}^n\to\{0,1\}$ | composition of functions (p. 32) | $L$, formula size | $L(f\diamond g)^{1+O\left(\frac1{\sqrt{\log L(f\diamond g)}}\right)}\ge\frac1{O(m^4)}\cdot L(f)\cdot\mathrm{Adv}_s^2(g)$ | Page image p. 33. $\mathrm{Adv}_s$: soft-adversary bound (Def. 7.3, p. 30). Constants: the proof has "a constant $C>0$ such that for all non-constant $f$ and $g$" (p. 33); its value is not stated. Model: de Morgan formulas with bounded fan-in (Def. 2.1, p. 6, extracted text); size: leaves (scout's reading, not checked on an image); depth: none; uniformity: not applicable to $L$ of a single function |
| FMT-2 | FMT Cor. 8.2, p. 34 | as FMT-1 | $g$ with $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$ | composition of functions | $L$ | $L(f\diamond g)\ge\frac1{O(m^4)}\cdot L(f)^{1-O(1/\sqrt{\log L(f)})}\cdot L(g)^{1-O(1/\sqrt{\log L(g)})}$ | Page image p. 34. Called "a special case of the KRW conjecture for inner functions $g$ for which the soft-adversary bound is almost tight" (p. 33) |
| FMT-3 | FMT Cor. 8.3, p. 34 | as FMT-1 | every non-constant $g$; second part: $\mathrm{Khr}(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$ | composition of functions | $L$ | $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge\frac1{O(m^4)}L(f)\,\mathrm{Khr}(g)$; and, under the condition, the bound of FMT-2 | Page image p. 34. $\mathrm{Khr}$: Khrapchenko bound (Def. 7.9, p. 32). "Immediate", from Prop. 7.11 (p. 34). Scout's remark: p. 34 says "$\mathrm{Khr}(g)\le\mathrm{Adv}_s^2(g)$ (Proposition 7.11)", while Prop. 7.11 as printed (p. 32, page image) gives $\mathrm{Adv}_u(f)\ge\sqrt{\mathrm{Khr}(f)}/4$; with Prop. 7.4 that is $\mathrm{Khr}\le16\,\mathrm{Adv}_s^2$; the factor 16 is not mentioned; not checked whether the $O(m^4)$ absorbs it |
| FMT-4 | FMT Thm 1.1, p. 4; restated p. 34, proof pp. 34 to 36 | a maximally hard function (truth table part of the input) | $\mathrm{Surj}_n$, the Surjectivity function (Def. 8.4, p. 35) | not stated as a theorem on composition; the hard function is "a variant of the Andreev function" with Parity replaced by Surjectivity (p. 4) | $L$ | There is a family $h_n\colon\{0,1\}^n\to\{0,1\}$ such that (1) $h_n$ has uniform depth-4 unbounded fan-in formulas of size $O(n^3)$; (2) the formula size of $h_n$ is at least $n^{3-o(1)}$ | Page images pp. 4, 34. Rule-4 fields: problem $h_n$; model: formulas; basis: (1) unbounded fan-in AND, OR, depth 4 ($\mathsf{AC}^0$, footnote 2, p. 4: "variables or their negation at the leaves"); (2) de Morgan formulas (Def. 2.1); size: (1) $O(n^3)$; (2) $n^{3-o(1)}$; uniformity: (1) "uniform", the notion of uniformity not stated in the source; (2) non-uniform lower bound |
| Wu-1 | Wu Thm 3.5 (boosting theorem), p. 21 | $U_m$ | $MUX_{\mathcal F}$, multiplexor restricted to a set $\mathcal F$ of functions $\{0,1\}^n\to\{0,1\}$ (p. 5) | composition $U_m\diamond MUX_{\mathcal F}$ (p. 5) | $CC^{phd}$ | Let $m\ge1$, $n>2\log m+2$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m}n)$, integers $c\ge\frac{2m+\log m}{\epsilon n-\log m-2}$, $t\ge c+4$, $s\le m-t-1$; $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$; $\mathcal X=\{0,1\}^{m\times n}$. If $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s$ then $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s+(1-\epsilon)n-\log m-6$ | Page image p. 21. Scout's remark: the proof on the same page ends with "$d\ge s+(1-\epsilon)n-\log m-\log n-6$", one $\log n$ more than the statement; not resolved here. The original report has $-\log m-2\log n-4$ (Sect. 0.5) |
| Wu-2 | Wu Thm 3.6, pp. 21 to 22 (= Thm 1.6, p. 5) | $U_m$ | $MUX_{\mathcal F}$ | as Wu-1 | $CC^{phd}$ | Let $m\ge1$, $n>2\log m+\log n+9$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+\log n+7}n)$, $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$. Then $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge m+n-\left\lceil\frac{2m+\log m}{\epsilon n-\log m-2}\right\rceil-\epsilon n-\log m-\log n-11$. Furthermore, for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\frac{\sqrt m}n$: $\ge m+n-\lceil\frac{2m+\log m}{\sqrt m-\log m-2}\rceil-\sqrt m-\log m-\log n-11=m+n-O(\sqrt m)$ | Page images pp. 21, 22. Thm 1.6 (p. 5) states the asymptotic form with $\lvert\mathcal F\rvert\ge2^{2^n-2^{(1-\epsilon)n}}$ |
| Wu-3 | Wu Lemma 4.1, p. 22 | $U_m$ | $f\in\mathcal F$ | $U_m\diamond KW_f$ against $U_m\diamond MUX_{\mathcal F}$ | $CC$ against $CC^{phd}$ | For every set $\mathcal F$ of functions $\{0,1\}^n\to\{0,1\}$: $\max_{f\in\mathcal F}CC(U_m\diamond KW_f)\ge CC^{phd}(U_m\diamond MUX_{\mathcal F})-\log mn-2$ | Page image p. 22. Footnote 1, p. 22: the proof of "a similar lemma in [MS21]" lets both players receive after reaching leaves, which "is problematic" when they get the same function |
| Wu-4 | Wu Thm 4.2, p. 23 (= Thm 1.5, p. 4) | $U_m$ | **random** $f\colon\{0,1\}^n\to\{0,1\}$; all but a small set of $f$ | block composition of the universal relation with $KW_f$, with rejection (p. 4) | $CC$, deterministic | Let $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\frac{\sqrt m}n$. At least $2^{2^n}(1-2^{-2^{(1-\epsilon)n}})$ distinct $f\colon\{0,1\}^n\to\{0,1\}$ satisfy $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$. Thm 1.5: for $f$ uniformly random, this holds with probability $1-o(1)$ | Page images pp. 4, 23. Constant in $O(\sqrt m)$ and the rates in $\omega$: not stated in the source. Model: deterministic protocols; uniformity: not applicable (existence and counting) |

### 1.2 Stated, proof not given in the version read

| # | Source, no., page | Statement |
| --- | --- | --- |
| MS-9 | MS Thm 17, p. 38:6 | Conjecture 15 implies $L(\mathrm{Andr}_{\boxplus m})=\Omega(n^{3+\epsilon})$ for some $m$. "The proof of this theorem is identical to the original proof of Håstad" (p. 38:6, page image). $\mathrm{Andr}_{\boxplus m}$ is Def. 16, p. 38:6 |
| FMT-5 | FMT Thm 8.7, p. 37 | For every $g\colon\{0,1\}^n\to\{0,1\}$ and integer $k=\log n+O(1)$, the "$g$-based Andreev function" $F(f,x_1,\dots,x_k)=(f\diamond g)(x_1,\dots,x_k)$, $f\colon\{0,1\}^k\to\{0,1\}$, on $N=\Theta(n\log n)$ variables satisfies: (1) if $\mathrm{Adv}_s^2(g)$ or $\mathrm{Khr}(g)$ is at least $\Omega(n^{2-o(1)})$ then $L(F)=\Omega(N^{3-o(1)})$; (2) if $L(g)=O(n^{2+o(1)})$ then $L(F)=O(N^{3+o(1)})$. "very similar to the proof of Theorem 1.1, and so we leave it to the reader" (p. 37, page image). Scout's remark: the printed domain of $F$ is $\{0,1\}^{2^k+nk}$ |
| FMT-6 | FMT Cor. 8.8, p. 37 | "The formula complexity of the $\mathrm{Parity}_n$-based Andreev function is $\Theta(N^{3\pm o(1)})$." Derived in one sentence from FMT-5 and $\mathrm{Khr}(\mathrm{Parity})\ge n^2$ (p. 37). Inherits FMT-5 |
| FMT-7 | FMT Cor. 8.9, p. 37 | For odd $m\ge3$ the $\mathrm{Majority}$-based Andreev function has formula complexity $\Omega(N^{3-o(1)})$, from $\mathrm{Khr}(\mathrm{Majority})\ge\Omega(n^2)$ [33]. Inherits FMT-5. Scout's remark: the statement writes $\mathrm{Majority}_n\colon\{0,1\}^m\to\{0,1\}$ and then "$\mathrm{Majority}_n$-based" (page image at 100 dpi) |

### 1.3 Reported from other papers (as the paper reports; not sourced here)

| Reported in | What | Attributed to |
| --- | --- | --- |
| dR p. 3; Me p. 3 | state of the art for depth: $(3-o(1))\cdot\log n$; not improved "except for the lower-order terms" | Håstad 1998 (Me: [Hås93]); Tal 2014 |
| dR abstract, p. 1; p. 4 | the KRW conjecture "is known to hold for every outer function $f$, but only when combined with two specific choices of the inner function $g$: the parity function, and the universal relation" (p. 4) | DM18, EIRS01, GMWW17, Hås98, HW93, KRW95, KM18 |
| dR p. 6 | the conjecture holds for $KW_f\diamond U_n$ for every non-constant $f$ | GMWW17; KM18 |
| dR p. 6 | the case $KW_f\diamond KW_\oplus$ "proved implicitly" by Håstad; alternative proof by Dinur, Meir | Hås98; DM18 |
| dR pp. 6 to 7 | to prove $\mathsf P\not\subseteq\mathsf{NC}^1$ it suffices to prove a variant of the KRW conjecture for $KW_f\diamond MUX$ for every non-constant $f$ | Meir 2020 |
| Me p. 7 | lower bounds for multiplexor composition problems "can be used to derive depth lower bounds" | EIRS91, HW93, Mei20 |
| dR p. 8 | KRW95 proved the monotone KRW conjecture when $f$ and $g$ are both the set-cover function, and used it for monotone $\mathsf P\not\subseteq\mathsf{NC}^1$ | KRW95 |
| dR p. 12 | $CC(U_m)=m+\Theta(1)$ | KRW95; Tardos, Zwick 1997 |
| dR Thm 2.25, p. 27 | for every $\eta>0$ there is $c$: if $\mathrm{disc}(\mathrm{gd})\le2^{-\eta t}$ and $t\ge c\log\ell$ then $CC(S\diamond\mathrm{gd})=\Omega(Q(S)\cdot t)$ | Chattopadhyay and others 2019a |
| dR Thm 2.26, Cor. 2.27, pp. 27 to 28 | lifting of Nullstellensatz degree to the Razborov rank measure for gadgets of large rank | de Rezende and others 2020b |
| dR Thm 2.17, p. 22 | $mD(X\times Y)=CC(mKW_{X\times Y})$, $mL(X\times Y)=L(mKW_{X\times Y})$ | Karchmer, Wigderson 1990; Razborov 1990 |
| dR p. 80, 83, 87 | $CC(mKW_{\mathrm{stConn}_n})=\Theta(\log^2n)$; $CC(mKW_{\mathrm{Clique}_{n,k}})\ge\Omega(\sqrt k)$ for $k\le(n/2)^{2/3}$, improved by Raz, Wigderson; $CC(mKW_{\mathrm{Gen}_n})=\Omega(n^\varepsilon)$ | Karchmer, Wigderson; Grigni, Sipser; Potechin; Robere; Goldmann, Håstad; Raz, Wigderson; Raz, McKenzie |
| Me Prop. 1.3, p. 3 | the weak KRW conjecture implies $\mathsf P\not\subseteq\mathsf{NC}^1$ ("folklore") | Meir 2020, Prop. 2.10 |
| Me p. 6 | $U\diamond U$ (EIRS, alternative proof HW93); $KW_f\diamond U$ (GMWW, improved by KM18); $KW_f\diamond KW_{\mathrm{parity}}$ implicitly by Håstad, alternative proof DM16 | as named |
| Me p. 6 | FMT21 generalized Håstad's result to $KW_f\diamond KW_g$ for every $f$ and every $g$ "for which the soft quantum adversary bound is tight"; that does not imply the weak conjecture, "since the only functions $g$ that satisfy the latter condition are relatively easy to compute ($D(g)\le2\log n$)" | FMT21 |
| Me p. 6 | "Mihajlin and Smal [MS21] ... proved the weak KRW conjecture for compositions of the form $U\diamond KW_g$". Scout's remark: the bounds read in MS (LIPIcs) are $1.5n-O(\log n)$ with outer $U_n$ and inner length $n$ (MS-2, MS-6); the two descriptions differ; not argued here | MS21 |
| Me p. 6 | dR proved the monotone conjecture for every outer $f$ and a large family of inner $g$, and a semi-monotone conjecture for $U\diamond mKW_g$ | dRMN+20 |
| Me Lemma 1.7, p. 8; Lemmas 2.30, 2.32, pp. 23 to 24 | the clique-number lower bound for $KW_f\diamond MUX_n$; $CC(KW_g)\ge CC^{hd}(MUX_n)-O(\log n)$ and $CC(KW_g)\ge CC^{phd}(MUX_n)-O(\log n)$ for some $g$ | MS21 |
| Me Def. 2.23, p. 21 | $CC(MUX_n)=n+\Theta(1)$: upper bound from Tardos, Zwick; lower bound "from the techniques of [MS21] (see Lemma 33 there)" | TZ97; MS21 |
| Me p. 5 | in the monotone setting, strong composition is equivalent to standard composition | KRW91, dRMN+20 ("see [dRMN+24, Sec. 3.1.1] for a proof"; this is dR-2) |
| MS p. 38:3 | EIRS and HW93 proved the bound for two universal relations; GMWW and KM18 for an arbitrary function with the universal relation, "in terms of the number of leaves"; DM18 alternative proof for parity; dR for monotone and semi-monotone | as named |
| MS p. 38:24 | $CC(KW_f\diamond U_n)\ge\log L(f)+n-O(\log^*n)$ | KM18 ([13]) |
| FMT p. 3 | the conjecture "holds when either $f$ or $g$ is the AND or the OR function"; Håstad and its improvement (Tal) show it for inner Parity and any outer $f$; formula size of Parity on $n/\log n$ bits is $\Theta(n^2/\log^2n)$ | Hås98 [23], Tal [56] |
| FMT p. 4 | before FMT, the best formula size lower bounds for an explicit function in $\mathsf{AC}^0$ were quadratic | [43, 10, 30, 6] |
| FMT Thm 7.10, p. 32 | $L(f)\ge\mathrm{Khr}(f)$ for every non-constant $f$ | Khrapchenko [33] |
| FMT p. 37 | $\mathrm{Khr}(\mathrm{Parity})\ge n^2$, $\mathrm{Khr}(\mathrm{Majority})\ge\Omega(n^2)$; best upper bound on the formula complexity of Majority $O(n^{3.91})$ | [33]; [52] |
| Wu p. 3 to 4 | composition theorems for inner parity [Hås98, Tal14, DM18] and for inner functions "with a tight unweighted quantum adversary bound [FMT21]"; monotone and semi-monotone [dRMN+20]; strong [Mei23]; $U_m\diamond U_n$ [EIRS01, HW93]; $KW_f\diamond U_n$ [GMWW17], "essential optimal" [KM18] | as named. Scout's remark: the FMT abstract (p. 1, extracted text) says "unweighted quantum adversary bound"; FMT's theorems are stated with the soft-adversary bound, which is at least the unweighted one (Prop. 7.4, p. 30; FMT-1, FMT-2); Me p. 6 says "soft quantum adversary bound" |
| Wu p. 4 | MS proved: there is $f\colon\{0,1\}^n\to\{0,1\}$ with $CC(U_n\diamond KW_f)\ge1.5n-o(n)$ | MS21 (MS-6 reads $1.5n-O(\log n)$) |

### 1.4 Stated in the text without a proof in the version read

| # | Source, page | Claim | What the text gives |
| --- | --- | --- | --- |
| S-dR1 | dR p. 12 | $CC(KW_f\diamond mKW_g)\le CC(KW_f)+CC(mKW_g)$ | "It is also not hard to show", "by using an appropriate variant of the obvious protocol" |
| S-dR2 | dR p. 12 | when $a_i\ne b_i$, finding a solution in row $i$ of the semi-monotone composition is equivalent to solving $mKW_g$ on $X_i,Y_i$ | "it is not hard to see" |
| S-dR3 | dR p. 10; p. 66 | the monotone theorem "can be adapted to work with similar lifting theorems" (Chattopadhyay and others 2019b, Raz, McKenzie, Wu and others 2017); similar generalizations of those lifting theorems "possible" | "we believe" |
| S-dR4 | dR p. 10; p. 13 | the bounds (1.5) and of Thm 1.9 are "good enough for the purposes of the KRW conjecture" | no argument |
| S-dR5 | dR p. 21 | monotone depth defined by formulas equals monotone depth defined by circuits | "it is not hard to see" |
| S-dR6 | dR p. 55 | allowing failure when $a=b$ changes the complexity of $U_m\diamond mKW_g$ by at most two bits | cited to Håstad, Wigderson 1993; "It is not hard to see" |
| S-dR7 | dR p. 14 | the observation of KRW95 (forcing a row with $a_i>b_i$) fails for semi-monotone composition | stated; Remark 3.3 (p. 34) repeats it |
| S-dR8 | dR p. 90 | the Razborov rank measure "cannot prove interesting lower bounds for non-monotone KW relations" | cited to Razborov 1992 |
| S-Me1 | Me p. 5 | if Thm 1.6 were proved for standard composition, it "will imply a new depth lower bound of $3.04\cdot\log n$" | no proof |
| S-Me2 | Me p. 5 | Thm 1.6 can be strengthened to hold when $g$ is a random function, with high probability | "We believe ... we did not verify it" |
| S-Me3 | Me p. 5 | the proof of Thm 1.6 "can be adapted to monotone circuits in a straightforward manner", so the main result holds for standard composition in the monotone setting; believed also for a random (slice) function | no proof |
| S-Me4 | Me p. 27 | without loss of generality $\log L(KW_f)>(1-\gamma)\cdot m$, "since otherwise the desired result follows easily from a counting argument" | one clause |
| S-Me5 | Me p. 20 | modifying the relation (as described there) changes its complexity by at most a constant term | "It is not hard to see" |
| S-Me6 | Me Remarks 1.9, 1.13, pp. 9, 12 | the main theorem can also be proved by bounding the clique number of $\mathcal G_{\pi_1}$ and applying Lemma 1.7 | a sketch in Remark 1.13 |
| S-MS1 | MS p. 38:2 | the KRW argument "would work even assuming some weaker version", such as $D(f\diamond g)\ge D(f)+\epsilon D(g)$ or $D(f\diamond g)\ge\epsilon D(f)+D(g)$ | one sentence (page image) |
| S-MS2 | MS p. 38:5 | "Using the ideas from [10] one can show that XOR-KRW implies $\mathbf P\ne\mathbf{NC}^1$" | this is MS-8, proved on p. 38:5 |
| S-MS3 | MS p. 38:8; App. A | "A corresponding result for the block-composition follows from our proof" | App. A gives MS-6 |
| S-MS4 | MS p. 38:2 | $h(f,x)=(f\diamond\dots\diamond f)(x)$, $\log n/\log\log n$ copies, is in $\mathbf P$ and, under the KRW conjecture, not in $\mathbf{NC}^1$ | "It is not hard to see that $h\in\mathbf P$"; a short argument (page image) |
| S-FMT1 | FMT p. 33 | $L(f\diamond g)\le L(f)\cdot L(g)$ | "It is easy to see" |
| S-FMT2 | FMT p. 33 (proof of Thm 8.1) | $((f\diamond g)|_{\pi^m})(x_1,\dots,x_m)=f(g|_{\pi_1}(x_1),\dots,g|_{\pi_m}(x_m))$ | "it is not hard to see" |
| S-FMT3 | FMT Remark 8.6, p. 36 | the methods "cannot prove formula lower bounds that are better than cubic", since $\mathrm{Adv}_s(f)\le n$ (Remark 7.8, p. 31) | Remark 7.8 gives a proof sketch; extracted text only |
| S-Wu1 | Wu p. 23 | with the method, Dinur, Meir's Conjecture 9.4 holds with high probability "when choosing $f,\mathcal X$ randomly" | no proof |
| S-Wu2 | Wu p. 23 | a similar result holds for most function bundles: $CC(KW_F)$ about $m+n-O(\sqrt m)$ | "can be done with a slightly different way of restriction"; no proof |
| S-Wu3 | Wu p. 23 | the result can be extended to a slightly weaker bound in terms of protocol size | "We also suspect ... we haven't fully verify it" |

### 1.5 Not a composition theorem, recorded because the rows rest on it

- **dR Thm 5.1, p. 66** (= Thm 3.27, p. 53). Generalized lifting: for every $\eta>0$
  and $d\in\mathbb N$ there are $c\in\mathbb N$ and $\kappa>0$ such that for every search
  problem $S$ on $\{0,1\}^\ell$, every $\mathrm{gd}$ with $\mathrm{disc}(\mathrm{gd})\le
  2^{-\eta t}$ and $t\ge c\log\ell$, and all $\mathcal X,\mathcal Y\subseteq(\{0,1\}^t)^\ell$
  with $\mathrm{rAvgDeg}_I\ge1/(d\cdot\ell)^{d\lvert I\rvert}$ for every $I\subseteq[\ell]$:
  solving $S\diamond\mathrm{gd}$ on $\mathcal X\times\mathcal Y$ needs at least
  $\kappa\cdot Q(S)\cdot t$ bits. Extracted text only (exponent placement read from the
  text layer; not verified on an image).
- **dR Thm 3.8, p. 36** (structure theorem for $mKW_f\circledast S_{\mathrm{gd}}$): every
  live transcript $\pi_1$ has a suffix of length $\Omega(q\cdot t)$. Extracted text only;
  "live" (Def. 3.7) not read.
- **Me Prop. 7.1, p. 45** (barrier). For every $n$, every sufficiently large $m\ge2n$ and
  every $f\colon\{0,1\}^m\to\{0,1\}$ with $L(f)\ge\frac{2^m}m$: there is a standard
  protocol $\Pi$ for $KW_f\circledast MUX_n$ and a $0.64$-live transcript $\pi_1$ with
  $\chi(\mathcal G_{\pi_1})=1$. Page image.
- **FMT Prop. 7.5, p. 30**: $L(f)\ge\mathrm{Adv}_s^2(f)$ for every non-constant $f$.
  **Lemma 7.6, p. 30**: a $q$-hiding projection to one variable with
  $q=1/\mathrm{Adv}_s(f)$ and $f|_\pi$ non-constant. Page image.
- **Wu Lemma 3.2 (boosting lemma) and Lemma 3.4 (extraction lemma), pp. 13 to 21**: not
  read.

## 2. Definitions the rows depend on

**2.1 Composition of functions.** dR (1.1), p. 4; Me (1), p. 3; MS Def. 1, p. 38:2; FMT
p. 32; Wu p. 3: $(f\diamond g)(x_1,\dots,x_m)=f(g(x_1),\dots,g(x_m))$, $f$ on $m$ bits,
$g$ on $n$ bits (Wu uses $\circ$-like symbol, same order).

**2.2 Monotone KW relation and monotone composition** (dR). Def. 2.15, p. 22: for
$\mathcal X,\mathcal Y\subseteq\{0,1\}^n$ such that every $x\in\mathcal X$, $y\in\mathcal Y$
have some $x_i>y_i$, $mKW_{\mathcal X\times\mathcal Y}$: find $i$ with $x_i>y_i$. Def.
2.16: $mKW_f=mKW_{f^{-1}(1)\times f^{-1}(0)}$. $mKW_f\diamond mKW_g$ (p. 32): Alice and Bob
get $m\times n$ matrices $X,Y$; $a,b$ = $g$ applied to the rows; $f(a)=1$, $f(b)=0$;
find $(i,j)$ with $X_{i,j}>Y_{i,j}$. Page image p. 32.

**2.3 Semi-monotone composition** (dR Def. 1.6, pp. 11 to 12). $f\colon\{0,1\}^m\to
\{0,1\}$ non-constant, possibly non-monotone; $g\colon\{0,1\}^n\to\{0,1\}$ non-constant
monotone. Inputs $X,Y\in\{0,1\}^{m\times n}$; $a,b$ = $g$ applied to the rows; promise
$f(a)=1$, $f(b)=0$. Goal: an entry $(i,j)$ with ($a_i>b_i$ and $X_{i,j}>Y_{i,j}$) or
($a_i<b_i$ and $X_{i,j}<Y_{i,j}$) or ($a_i=b_i$ and $X_{i,j}\ne Y_{i,j}$). Page image
p. 12 for the last two cases. $U_m\diamond mKW_g$ (p. 12): the same with the promise
$a\ne b$ in place of $f(a)=1,f(b)=0$. Def. 4.3 (pp. 55 to 56): inputs restricted to a
set $\mathcal W$; no promise; $\bot$ allowed if $a=b$.

**2.4 Lifted search problem and reductions** (dR). p. 26: for $S\subseteq\{0,1\}^\ell
\times\mathcal O$ and $\mathrm{gd}\colon\Lambda\times\Lambda\to\{0,1\}$, $S\diamond
\mathrm{gd}\subseteq\Lambda^\ell\times\Lambda^\ell\times\mathcal O$ with $S\diamond
\mathrm{gd}((x_1,\dots,x_\ell),(y_1,\dots,y_\ell))=S(\mathrm{gd}(x_1,y_1),\dots,
\mathrm{gd}(x_\ell,y_\ell))$. Def. 2.24, p. 27: discrepancy, the maximum over rectangles
$R$ of $\lvert\Pr[\mathrm{gd}(u,v)=0,(u,v)\in R]-\Pr[\mathrm{gd}(u,v)=1,(u,v)\in R]\rvert$,
$u,v$ uniform. Def. 2.7, pp. 19 to 20: a reduction from $S$ to $S'$ is $R_A,R_B,R_{out}$
with $R_{out}$ independent of the inputs; injective if $R_A,R_B$ are injective. $S_\phi$
(p. 27): given an assignment to a CNF contradiction $\phi$, find a violated clause.
Extracted text; the domain $\Lambda^\ell$ and exponents read on the page image of p. 32.

**2.5 Strong composition** (Me Def. 1.5, p. 5, page image). $f,g$ non-constant. Inputs
$X\in(f\diamond g)^{-1}(1)$, $Y\in(f\diamond g)^{-1}(0)$, $a=g(X)$, $b=g(Y)$. Goal: $(i,j)$
with both $a_i\ne b_i$ and $X_{i,j}\ne Y_{i,j}$. Me p. 5: every protocol for
$KW_f\circledast KW_g$ solves $KW_f\diamond KW_g$. Me p. 5: "defined in passing, without a
name, by de Rezende et al."; scout's reading: dR's $mKW_f\circledast mKW_g$ of Sect.
3.1.1 (p. 33) is the monotone analogue.

**2.6 Multiplexor compositions** (Me Def. 3.2, p. 25). $KW_f\diamond MUX_n$: Alice gets
$g_A\colon\{0,1\}^n\to\{0,1\}$ and $X$ with $(f\diamond g_A)(X)=1$; Bob gets $g_B$ and $Y$
with $(f\diamond g_B)(Y)=0$; find $(i,j)$ with $X_{i,j}\ne Y_{i,j}$, or $\bot$ if
$g_A\ne g_B$. $KW_f\circledast MUX_n$: also $a_i\ne b_i$, $a=g_A(X)$, $b=g_B(Y)$. Remark
3.5: Meir 2020's definition gives $m$ inner functions and a promise of equality. Me Def.
2.23, p. 21 ($MUX_n$, after EIRS): Alice $g_A$, $x\in g_A^{-1}(1)$; Bob $g_B$,
$y\in g_B^{-1}(0)$; find $i$ with $x_i\ne y_i$, or $\bot$ if $g_A\ne g_B$. Extracted
text. MS Def. 7, p. 38:4 (page image): Alice $f$, $x$ with $f(x)=0$; Bob the same $g$, $y$
with $g(y)=1$; output $i$ with $x_i\ne y_i$, or $\bot$ if $f\ne g$. Wu p. 5 (page image):
$U_m\diamond MUX_{\mathcal F}$, Alice $f\in\mathcal F$, $X\in\{0,1\}^{m\times n}$, Bob $g\in
\mathcal F$, $Y$; find $(i,j)$ with $X_{i,j}\ne Y_{i,j}$; $\bot$ allowed if $f\ne g$ or
$f(X)=g(Y)$.

**2.7 Half-duplex and partially half-duplex protocols.** Me Def. 2.24, pp. 21 to 22
(after Hoover and others): rounds may be classical, wasted (both send) or silent (both
receive; bits chosen by an adversary); a pair of 4-ary trees. Me Def. 2.31, p. 24 (page
image), credited to "[MS21, Lemma 32]": inputs are pairs $(g_A,x)$, $(g_B,y)$; a
half-duplex protocol is partially half-duplex if on inputs with $g_A=g_B$ all rounds are
classical; $CC^{phd}$ the least complexity. MS Def. 44, p. 38:19: the same for
$U_n\boxplus MUX_n$. Extracted text for Def. 2.24.

**2.8 XOR-composition** (MS). Def. 10, p. 38:4 (page image): for $k\mid n$, $f\colon
\{0,1\}^n\to\{0,1\}$, $g\colon\{0,1\}^k\to\{0,1\}^k$, $(f\boxplus_m g)(x_{1,1},\dots,
x_{n/k,m})=f(g(x_{1,1})\oplus\dots\oplus g(x_{1,m}),\dots,g(x_{n/k,1})\oplus\dots\oplus
g(x_{n/k,m}))$, $\oplus$ bit-wise. Def. 13 ($k=n$, p. 38:5), Def. 18 ($m=2$, p. 38:7):
$(f\boxplus g)(x,y)=f(g(x)\oplus g(y))$. Def. 19 (p. 38:7): $KW_g$ for
$g\colon\{0,1\}^n\to\{0,1\}^k$, find $x_i\ne y_i$, $\bot$ allowed if $g(x)=g(y)$. Def. 20
(p. 38:7): $U_n\boxplus KW_g$: Alice $x_a,y_a$, Bob $x_b,y_b$; find $i\in[2n]$ with
$(x_a\circ y_a)_i\ne(x_b\circ y_b)_i$; $\bot$ allowed if $g(x_a)\oplus g(y_a)=g(x_b)
\oplus g(y_b)$. Def. 22 (p. 38:8): $U_n\boxplus MUX_n$, with $g_a,g_b$ in the inputs and
$\bot$ also if $g_a\ne g_b$.

**2.9 Universal relation and its block composition with a function.** dR p. 6 and MS
Def. 5, p. 38:3: as in K-03a 2.3 (MS: with $(x,x,\bot)$). MS Def. 48, p. 38:23 and Wu
p. 4: $U_n\diamond g$ (MS) and $U_m\diamond KW_f$ (Wu): matrices, find a differing entry,
$\bot$ allowed if the inner function agrees on every row (MS) or if $f(X)=f(Y)$ (Wu).

**2.10 Soft-adversary and Khrapchenko bounds** (FMT). Def. 7.3, p. 30 (page image):
$\mathrm{Adv}_s(f)$ is the maximum over distributions $(\mathbf a,\mathbf b)$ on
$f^{-1}(1)\times f^{-1}(0)$ of
$\sqrt{\min_{a\in\mathrm{supp}(\mathbf a),i\in[n]}\frac1{\Pr[\mathbf a_i\ne\mathbf b_i\mid
\mathbf a=a]}\cdot\min_{b\in\mathrm{supp}(\mathbf b),i\in[n]}\frac1{\Pr[\mathbf a_i\ne
\mathbf b_i\mid\mathbf b=b]}}$. Def. 7.9, p. 32 (page image):
$\mathrm{Khr}(f)=\max_{A\subseteq f^{-1}(1),B\subseteq f^{-1}(0)}\frac{\lvert E(A,B)
\rvert^2}{\lvert A\rvert\cdot\lvert B\rvert}$, $E(A,B)$ the pairs at Hamming distance one.

**2.11 Protocol size** (dR Def. 2.5, p. 19; Me Def. 2.13, p. 19): number of leaves;
$L(S)$ the least size of a protocol solving $S$. dR Fact 2.6 (cited, Kushilevitz, Nisan):
$\log L(S)\le CC(S)\le4\log L(S)$.

## 3. What each paper says is open

- **dR** Sect. 7, pp. 89 to 90: the semi-monotone theorem for every non-constant outer
  $f$, starting with inner $\mathrm{stConn}$; the monotone theorem with inner matching
  function; the monotone and semi-monotone versions for $KW_f\diamond MUX$ ("The monotone
  version might be within reach"). Not settled in the paper.
- **Me** p. 3: "the full KRW conjecture, or even just Conjecture 1.2, seem beyond our
  reach". p. 5: Thm 1.6 for a random $g$ (believed, not verified). Sect. 7, p. 45:
  improving $\gamma$ to $0.64$ "would require significant new ideas"; Prop. 7.1 shows
  that the chromatic-number route cannot give it. Not settled in the paper.
- **MS** pp. 38:21 to 38:22, "Open questions": (1) a generic conversion of classical
  lower bounds to half-duplex and partially half-duplex; (2) a proof without
  non-classical models; (3) $2n-o(n)$ for $U_n\boxplus MUX_n$ in any of the three
  models; (4) $f,g\colon\mathbb B^n\to\mathbb B^n$ with $CC(KW_{f\boxplus g})\ge
  (1+\epsilon)n$. p. 38:21: whether the techniques of MS and of GMWW "can be forced to
  work in harmony". p. 38:6: the case $k<n$. p. 38:3 and p. 38:7: the open question of
  GMWW for $U\diamond KW_g$ for every $g$, "partially" answered (p. 38:7). Not settled.
- **FMT** p. 3: "It remains a major open challenge to settle the KRW conjecture." Remark
  8.6, p. 36: the methods cannot give more than cubic. p. 37: Cor. 8.9 not expected to
  be tight (upper bound $O(n^{3.91})$). No list of open problems was found (text search
  for "open").
- **Wu** pp. 23 to 24: a bound for $U_m\diamond KW_f$ with poly-logarithmic additive loss;
  extension to protocol size; composition of two multiplexors $MUX_m\diamond MUX_n$
  ("new ideas are needed"); the strong composition of two multiplexors; "a composition
  theorem of a parity function and a multiplexor"; whether the method helps for the
  1-out-of-$k$ problem of DM18. Not settled.

## 4. Two random levels

Question: does the paper prove a bound where the inner function is a random function,
or itself a composition of functions?

- **dR**: not found. Inner functions: $\mathrm{stConn}_n$, $\mathrm{Clique}_{n,k}$,
  $\mathrm{Gen}_n$ (dR-4 to dR-7), or any monotone $g$ with a lifting reduction (dR-1,
  dR-3). Scout's remark: the lifted problem $S\diamond\mathrm{gd}$ is a search problem
  composed with a gadget, not a composition of Boolean functions in the sense of N4.
- **Me**: not found. Me-1 gives **some** $g$ (existence). p. 5: "We believe that Theorem
  1.6 can be strengthened to hold even when $g$ is a random function (in which case the
  lower bound holds with high probability). Nevertheless, we did not verify it." p. 5,
  monotone: "we believe this is true even when $g$ is a random (slice) function". Not
  proved.
- **MS**: not found. MS-2, MS-5, MS-6, MS-7 give **some** $g$ or $f$ (existence). MS-8 is
  an iterated XOR-composition, conditional on Conjecture 11. MS-1 has the fixed inner
  multiplexer function $M_n$.
- **FMT**: not found as a stated case. FMT-1 holds for every non-constant $g$, with the
  bound in terms of $\mathrm{Adv}_s^2(g)$. Scout's remark: the source states nothing for
  a random $g$ or a composed $g$; it bounds $\mathrm{Adv}_s(f)\le n$ in general (Remark
  7.8, p. 31, extracted text), and Me p. 6 reports that the functions with tight soft
  adversary bound are "relatively easy to compute ($D(g)\le2\log n$)" (as Me reports).
- **Wu**: **found, with outer the universal relation.** Wu Thm 4.2, p. 23 (= Thm 1.5,
  p. 4): for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, a uniformly random
  $f\colon\{0,1\}^n\to\{0,1\}$ satisfies $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$ with
  probability $1-o(1)$. The inner function is random; the outer object is $U_m$, not a
  function. No bound with an outer function and a random inner function was found in
  Wu. Wu p. 23 claims, without proof, that Dinur, Meir's Conjecture 9.4 holds with high
  probability for random $f,\mathcal X$ (S-Wu1).

**What these sources state on N9, second paragraph** (recorded, not argued). The seed
says that no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ is known in which $g$ is
a random function or a composition. In the five papers read here: no theorem with an
outer function $h$ and an inner random or composed function was found. The nearest
statements are Wu-4 (outer $U_m$, inner random $f$, $m+n-O(\sqrt m)$), Me-1 (outer every
$f$, inner some $g$, strong composition only), and the beliefs S-Me2, S-Me3. MS-8 shows
that an iterated XOR-composition bound (Conjecture 11) would give
$\mathbf P\ne\mathbf{NC}^1$; it proves no such bound.

## 5. The form of the conjecture

- **dR** Conj. 1.2, p. 4 (page image): for non-constant $f\colon\{0,1\}^m\to\{0,1\}$,
  $g\colon\{0,1\}^n\to\{0,1\}$, $D(f\diamond g)\approx D(f)+D(g)$, $D$ the least depth of
  a fan-in-2 circuit; credited to Karchmer et al. (1995); "approximate equality" is
  "intentionally left vague". KW form, p. 5. Monotone form, p. 8. Semi-monotone Conj. 1.7,
  p. 12 (the paper's own); (1.8), p. 12, for $U_m\diamond mKW_g$.
- **Me** Conj. 1.1, p. 3: the same depth form, credited to Karchmer et al. [KRW91]; the
  same "intentionally left vague" sentence. Conj. 1.2 (weak KRW), p. 3: for every
  non-constant $f$ and every $n$ there is $g\colon\{0,1\}^n\to\{0,1\}$ with
  $D(f\diamond g)\ge D(f)+n-O(\log(m\cdot n))$; Prop. 1.3 (folklore, [Mei20, Prop.
  2.10]): it implies $\mathbf P\not\subseteq\mathbf{NC}^1$. Remark 1.4, p. 4: the
  introduction "borrows heavily from [dRMN+20]".
- **MS** Conj. 2, p. 38:2 (page image): $D(f\diamond g)\approx D(f)+D(g)$ for non-constant
  $f,g$, $D$ the least depth of a de Morgan formula; credited to Karchmer, Raz,
  Wigderson [10]. Conj. 4, p. 38:3: KW form. Conj. 11 (XOR-KRW, own), p. 38:5: there are
  $m$ and $\epsilon>0$ such that for all $n,k$ with $k\mid n$ and every non-constant
  $f\colon\{0,1\}^n\to\{0,1\}$ there is $g\colon\{0,1\}^k\to\{0,1\}^k$ with
  $D(f\boxplus_m g)\ge D(f)+\epsilon k$. Conj. 14 (weak XOR-KRW), p. 38:6: as printed,
  "for any non-constant functions $f\colon\{0,1\}^n\to\{0,1\}$ and $g\colon\{0,1\}^n\to
  \{0,1\}^n$", $D(f\boxplus_m g)\ge D(f)+\epsilon n$ (scout's remark: here $g$ is
  universally quantified, in Conj. 11 and Conj. 15 existentially; same wording in ECCC
  revision 2). Conj. 15, p. 38:6: there is $g$ with $L(f\boxplus_m g)\ge2^{\epsilon n}
  \cdot L(f)$.
- **FMT** p. 3 (page image): formula-size form, "$L(f\diamond g)$ is (roughly) the product
  of the formula sizes"; credited to Karchmer, Raz, Wigderson [31]; footnote 1: "the
  original KRW conjecture [31] concerns depth complexity", the formula variant "was
  posed in [19]" = Gavinsky, Meir, Weinstein, Wigderson. p. 33: $L(f\diamond g)\gtrsim
  L(f)\cdot L(g)$.
- **Wu** Conj. 1.1, p. 3: $D(f\diamond g)\approx D(f)+D(g)$, credited to [KRW95]; Conj.
  1.2: KW form. Conj. 1.3, p. 4: $CC(U_m\diamond KW_f)\approx m+CC(KW_f)$, credited to
  [GMWW17, DM18]. Conj. 1.4, p. 4 (own): "with $m,n$ in proper range",
  $CC(U_m\diamond KW_f)=m+CC(KW_f)-o(\min\{m,CC(KW_f)\})$.

## 6. Seed check

Rule of this section: each sentence of a seed gets exactly one verdict. Where one
verdict cannot cover a sentence, the sentence is split into numbered parts, the split
is stated, and each part gets exactly one verdict; the unsplit sentence then gets none.
The extra verdict "not checked here: belongs to K-03a" is used for what rests on the
sources of the first half.

### 6.1 `e2/STATE.md` N6, second bullet (three sentences)

Sentence 1: "Composition is proved for every outer function and few inner functions
(abstract of de Rezende and others 2024)." — **confirmed** as what the abstract says:
dR abstract, journal p. 1: "these works proved the KRW conjecture for every outer
function f, but only for few inner functions g". It is the paper's report of other
work (p. 4 names parity and the universal relation and the seven papers; Sect. 1.3
above), not a theorem of dR.

Sentence 2: "By memory, the inner functions are: parity (Håstad 1998; Dinur, Meir 2018),
the universal relation (Edmonds and others 2001; Gavinsky and others 2017), monotone
functions whose bound comes from lifting, in a monotone or half-monotone sense (de
Rezende and others 2024)." Split as in K-03a 5.2 into parts 2.1 to 2.5, and part 2.5
further into 2.5a and 2.5b; the unsplit sentence gets no verdict. "By memory" makes no
claim about a source and gets no verdict.

- Parts 2.1 to 2.4 (parity, Håstad; parity, Dinur, Meir; universal relation, Edmonds
  and others; universal relation, Gavinsky and others) — not checked here: belongs to
  K-03a.
- Part 2.5a, "monotone functions whose bound comes from lifting, in a monotone ...
  sense (de Rezende and others 2024)" — **confirmed**: dR Thm 3.1, p. 32 (dR-1): every
  non-constant monotone outer $f$, every non-constant monotone inner $g$ with a reduction
  from a lifted problem $S\diamond\mathrm{gd}$ (low-discrepancy gadget, $t\ge
  c\log(m\ell)$) to $mKW_g$; measure $\log L$, monotone formula size. Qualification: the
  outer function ranges over monotone functions only.
- Part 2.5b, "... or half-monotone sense" — **corrected.** The paper's term is
  "semi-monotone" (Def. 1.6, p. 11). The semi-monotone theorem (Thm 4.1, p. 54; dR-3) is
  proved only with the outer object the universal relation $U_m$, not for every outer
  function (p. 12; Sect. 7, p. 89, lists every outer $f$ as open); it needs lifting of
  Nullstellensatz degree with the equality gadget and an injective reduction:
  $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)$.

Sentence 3: "Meir 2025 proves a variant for a 'strong composition' that is forced to
behave like a direct sum." Split into two parts; the unsplit sentence gets no verdict.

- Part 3.1, "Meir 2025 proves a variant for a 'strong composition'" — **confirmed** in
  arXiv v5: Thm 3.1, p. 24 (Me-1): there is $\gamma>0.04$ such that for every
  non-constant $f$ and every $n$ there is $g$ with $CC(KW_f\circledast KW_g)\ge
  \log L(KW_f)-(1-\gamma)m+n-O(\log(m\cdot n))$. Qualifications from the source: an
  analogue of the weak conjecture (existence of $g$), with loss $(1-\gamma)m$; not a KW
  relation, so no depth bound (p. 5). The journal text was not read (Sect. 0.2).
- Part 3.2, "that is forced to behave like a direct sum" — **confirmed** as the
  abstract's words (v5 abstract, p. 1: "the same as $f\diamond g$ except that it is
  forced to behave like a direct-sum problem"). The formal content is Def. 1.5, p. 5:
  the output entry must lie in a row with $a_i\ne b_i$.

### 6.2 `e2/STATE.md` N5, status line

"the abstracts of de Rezende and others 2024 and of Meir 2025 restate it". Split into
two parts; the unsplit clause gets no verdict.

- Part 1, de Rezende and others 2024 — **corrected.** The journal abstract (p. 1)
  restates it in words only: Karchmer et al. "suggested to approach this problem by
  proving that depth complexity behaves 'as expected' with respect to the composition of
  functions $f\diamond g$", and that its validity "would imply that $P\not\subseteq
  NC^1$". The formula $D(f\diamond g)\approx D(f)+D(g)$ is Conj. 1.2, p. 4, in the
  introduction.
- Part 2, Meir 2025 — **confirmed** for arXiv v5 (abstract, p. 1): Karchmer, Raz,
  Wigderson suggested "proving that the depth complexity of a composition of functions
  $f\diamond g$ is roughly the sum of the depth complexities of $f$ and $g$", with the
  implication $P\not\subseteq NC^1$. The journal abstract is not open and was not read.

### 6.3 `e2/STATE.md` N9, second paragraph

Recorded under Section 4 (end), as the dispatch asks; not argued, and no verdict is
given there.

## 7. Abstract against full text

- **dR** abstract (p. 1): "We prove it for every monotone inner function $g$ whose depth
  complexity can be lower-bounded via a query-to-communication lifting theorem." Full
  text: the formal theorem (Thm 3.1) is for formula size ($\log L$), not depth (p. 10),
  and needs a reduction from a lifted problem with a low-discrepancy gadget of length
  $t\ge c\log(m\ell)$; the outer function must be monotone. Abstract: semi-monotone "only
  for a specific choice of the outer function $f$"; full text: that choice is the
  universal relation $U_m$ (p. 12), and the inner lower bound must come from
  Nullstellensatz lifting with the equality gadget via an injective reduction (Thm 4.1).
- **Me** abstract (p. 1): "We prove a variant of the KRW conjecture for strong
  composition". Full text: the variant is for some $g$ (existence), with loss
  $(1-\gamma)\cdot m$, $\gamma>0.04$ (Thm 3.1), and gives no depth bound (p. 5).
- **MS** abstract (p. 38:1): "there exists a function $g$ such that the composition of
  the universal relation with $g$ is significantly harder than just a universal
  relation". Full text: $1.5n-O(\log n)$ for the XOR-composition with $g\colon\{0,1\}^n
  \to\{0,1\}^n$ (Thm 21) and for a block composition with an $f$ built from $g$ (Thm 49);
  the trivial upper bound is $2n+O(\log n)$ (p. 38:7).
- **FMT** abstract (p. 1, extracted text; the symbols are garbled in the text layer and
  read here as $\tilde\Omega(n^3)$): an $\tilde\Omega(n^3)$ formula size lower bound
  "for an explicit function computable in $\mathsf{AC}^0$"; the KRW conjecture "holds for
  inner functions for which the unweighted quantum adversary bound is tight", in
  particular for "a tight Khrapchenko bound". Full text: Thm 1.1 gives $n^{3-o(1)}$ and
  uniform depth-4 formulas of size $O(n^3)$; the composition theorem (Thm 8.1) is for
  formula size, uses the soft-adversary bound, and has the loss factor $O(m^4)$ and the
  exponent $1+O(1/\sqrt{\log L(f\diamond g)})$; "tight" is made precise in Cor. 8.2 as
  $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$.
- **Wu** abstract (rev. 1, p. 1): "asymptotically tight ... for most functions
  $f\colon\{0,1\}^n\to\{0,1\}$ we have $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$ when
  $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$". Full text Thm 4.2 the same; the
  non-asymptotic form (Thm 3.6) has the hypotheses and loss terms of Wu-2. Scout's
  remark: "tight" needs an upper bound on $CC(U_m\diamond KW_f)$; none is stated as a
  theorem in the sections read.

## 8. Not verified

- The constants hidden in $\Omega$, $O$, $o$ and $\omega$ in every row: not stated in the
  sources unless given above.
- MS-1: rests on a bound of Koroth, Meir whose proof K-03a found deferred; and the
  printed loss $O(\log^*n)$ against the proof's two steps (scout's remark). Not resolved.
- Wu-1: the statement's loss against the proof's last line (scout's remark). Not
  resolved.
- MS-6: input length of $f$ in the statement against the proof (scout's remark).
- dR-4, dR-5, dR-6: "$=$" with an $\Omega$ term read as a lower bound (scout's reading).
- FMT-3: the factor 16 between Prop. 7.11 and its use (scout's remark).
- A search display (not a read) attributed to Chukhin, Kulikov, Mihajlin (arXiv
  2410.10189) the sentence that Wu extended MS "to a wider range of functions (though
  still not with the majority of them)". Not read here; it disagrees with Wu's title and
  Thm 4.2. Recorded for a later run; no verdict.
- Journal texts not opened: Meir 2025 (SICOMP, closed); the FOCS 2020 text of dR; the
  FOCS 2023 text of Me; the ITCS 2021 text of FMT. Differences from the versions read:
  not determined.

## 9. Read depth and image record

- **dR, journal text**: abstract and contents (pp. 1 to 3); Sect. 1 in full (pp. 3 to 17);
  Sect. 2.1 (pp. 18 to 20), Sect. 2.3 (pp. 21 to 22), Defs. 2.19, 2.20, 2.23, Sect. 2.7 to
  Cor. 2.27 (pp. 23 to 28); Sect. 3 opening, 3.1 and Def. 3.4, Prop. 3.5 statement (pp.
  32 to 34); Thm 3.8 statement; Thm 3.27 and the end of Sect. 3 (pp. 53 to 54); Sect. 4
  opening to Prop. 4.4 (pp. 54 to 56); Thm 5.1 (p. 66); Sect. 6.2 to 6.4 openings and
  Thms 6.7, 6.10, 6.13, 6.15 with the proofs of 6.13 and 6.15 (pp. 80 to 89); Sect. 7
  (pp. 89 to 90). Not read: Sects. 2.2, 2.4 to 2.6 except the definitions named,
  3.2 to 3.4 (proofs), 4.1 to 4.3, 5 (proof), 6.1, the proofs of 6.7 and 6.10 beyond
  their first paragraphs. Numbered statements listed by text search; the table holds
  every theorem that bounds a composition. Page images (110 dpi): pp. 4, 12, 13, 32, 54,
  81, 85, 88, 89. Extracted text only: pp. 5 to 11, 14 to 28, 33 to 36, 53, 55 to 56, 66,
  80, 83, 87, 90.
- **dR, arXiv v3**: abstract; statements of Thms 3.1, 4.1, 6.7, 6.10, 6.13, 6.14 (text
  layer), for the comparison of Sect. 0.1.
- **Me, arXiv v5**: abstract, Sect. 1 to the start of 1.2.3 (pp. 1 to 8), Remarks 1.9,
  1.13 (pp. 9, 12); Defs. 2.5 to 2.7, Prop. 2.9 (p. 17); Thm 2.20 (p. 20); the end of
  p. 20, Def. 2.23, Sect. 2.4 opening and Def. 2.24 (pp. 20 to 22); Lemma 2.30 to Thm
  2.33 (pp. 23 to 24); Sect. 3 to the start of 3.3 (pp. 24 to 27) and the end of 3.3
  (p. 28); Sect. 4 opening, Defs. 4.1, 4.3, Lemmas 4.2, 4.4, Examples 4.5, 4.6 (p. 29);
  Sect. 7 opening, Prop. 7.1, Remark 7.2 (p. 45). Not read: Sects. 1.2.3 to 1.2.6 except
  the remarks named, 2.1, 2.2, most of 2.3, 4.1 to 6, the proof of Prop. 7.1. Page
  images (110 dpi): pp. 5, 24, 45. Extracted text only: pp. 1 to 4, 6 to 9, 12, 17, 20
  to 23, 25 to 29.
- **MS, LIPIcs**: pp. 38:1 to 38:8 in full; Thm 40 and its proof, Lemma 42, Thm 43
  (pp. 38:17 to 38:18); Def. 44 and Thm 21 restated (p. 38:19); Sect. 5 and open
  questions (pp. 38:21 to 38:22); references 13 to 18; App. A and App. B in full (pp.
  38:23 to 38:24). Not read: Sects. 2 to 4 except the parts named (pp. 38:9 to 38:21).
  Page images (100 dpi): pp. 38:2, 38:4, 38:5, 38:6, 38:7, 38:8, 38:18, 38:23, 38:24.
  Extracted text only: pp. 38:1, 38:3, 38:17, 38:19, 38:21, 38:22.
- **MS, ECCC revision 2**: statements named in Sect. 0.3, text layer.
- **FMT, journal**: abstract (p. 1, extracted text); Sect. 1.1.1 to 1.2 (pp. 3 to 5);
  Sect. 7.1 from Def. 7.3 to Lemma 7.6 (p. 30); Sect. 7.2 (p. 32); Sect. 8 in full
  except the proof of Thm 1.1 (pp. 32 to 37; Def. 8.4, Lemma 8.5 and Remark 8.6 from
  extracted text). Not read: Sects. 2 to 6, the rest of Sect. 7, the appendices, the
  proof of Thm 1.1 (pp. 34 to 36) beyond its first lines. Page images (100 dpi): pp. 3,
  4, 5, 30, 32, 33, 34, 37. Extracted text only: pp. 1, 6, 31, 35, 36.
- **Wu, revision 1**: abstract (p. 1); Sect. 1 to "Our approach" (pp. 3 to 5); Thms 3.5,
  3.6 with proofs (pp. 21 to 22); Sect. 4 in full (pp. 22 to 23); Sect. 5 (pp. 23 to 24).
  Not read: Sects. 2, 3.1 to 3.4 (Lemmas 3.2, 3.4), the rest of Sect. 1. Page images
  (100 dpi): pp. 4, 5, 21, 22, 23. Extracted text only: pp. 1, 3, 24.
- **Wu, original report**: title page and the statements of Thms 3.5, 3.6 and 4.2, text
  layer only.
