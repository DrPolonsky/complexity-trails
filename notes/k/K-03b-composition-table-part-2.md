# K-03b. The composition table, part 2

Scout run 1 of 8 Dec 2026; revised in scout run 2 (8 to 9 Dec 2026), after the first
audit (`ledger/2026-12-08-K-03b-auditor-1.md`), with the changes listed in
`ledger/2026-12-09-K-03b-scout-2.md`; revised in scout run 3 (9 Dec 2026), after the
second audit (`ledger/2026-12-09-K-03b-auditor-2.md`), with the changes listed in
`ledger/2026-12-09-K-03b-scout-3.md`. Status claimed: sourced, at the read depth given
per paper in Section 7. Everything marked "scout's remark" or "scout's reading" is my
own and is unaudited. No proofs. The sources of the first half (Håstad, Tal, Dinur and
Meir, Gavinsky and others, Edmonds and others, Koroth and Meir) are not read here; they
belong to K-03a. Section numbers 0 to 7 follow
`notes/k/K-03a-composition-table-part-1.md`; Section 8 holds item 6 of the dispatch
(the form of the conjecture), which K-03a does not have.

**Notation of this sheet.** $D$, $L$, $KW_f$, $U_n$ as in `e2/STATE.md` and K-03a.
$f\diamond g$ as in N4 and K-02 (1.9): outer function first. All five papers write
$f\diamond g$ with the outer function first. Letters differ:

- de Rezende and others (dR), Meir 2025 (Me), Filmus, Meir, Tal (FMT): outer
  $f\colon\{0,1\}^m\to\{0,1\}$, inner $g\colon\{0,1\}^n\to\{0,1\}$. Same as N4.
- Mihajlin, Smal (MS): Def. 1 (p. 38:2) the same; in the universal-relation results the
  outer object is $U_n$ and the inner function is written $g$ or $f$ (Thm 21, Thm 49).
- Wu: Conjs. 1.1, 1.2 (p. 3) use $f$ outer and $g$ inner, as N4. From Conj. 1.3 (p. 4)
  on, the outer object is $U_m$ and $f\colon\{0,1\}^n\to\{0,1\}$ is the **inner**
  function. Wu prints the composition as $\diamond$ (p. 3, page image).
- dR, Me, Wu define $KW_f$ with Alice on $f^{-1}(1)$ (dR p. 5, Me p. 3, Wu p. 3). MS
  Def. 3 (p. 38:2) gives Alice $f(x)=0$. Scout's remark: the two differ only by the roles
  of the players.

Abbreviations of rows: dR = de Rezende and others, journal text; Me = Meir 2025, arXiv
v5; MS = Mihajlin, Smal, LIPIcs; FMT = Filmus, Meir, Tal, Theory of Computing; Wu = Wu,
ECCC revision 1.

## 0. Identification and versions

Registries queried on 8 Dec 2026: Crossref (`api.crossref.org/works/<doi>`), DataCite
(`api.datacite.org/dois/<doi>`) and the doi.org handle API. Title, first author and
year compared with the citation of the dispatch in each case. Statements of the rows
were compared across every open version by the text layer (run 2), unless said
otherwise. A difference is reported only where it was seen in both files.

### 0.1 de Rezende, Meir, Nordström, Pitassi, Robere (dR)

| Version | Identifier | Resolves to / date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1 | arXiv 2007.02740v1 | 6 Jul 2020 (listing); title page "July 7, 2020"; 57 pp. | | yes | **yes: statements compared (run 2)** |
| arXiv v2 | arXiv 2007.02740v2 | 27 Jan 2021 (listing); title page "January 29, 2021"; 57 pp. | | yes | **yes: statements compared (run 2)** |
| ECCC TR20-099 and revision 1 | | ECCC record (fetched in run 3): report 6 Jul 2020 14:01, publication 14:22; revision 1 accepted 27 Jan 2021 22:06, note "Many minor fixes."; 57 pp. each | | yes (held, `222f0a18`, `2491616f`) | **yes: row statements compared (run 3)** |
| Conference | doi 10.1109/FOCS46700.2020.00013 | Crossref: "KRW Composition Theorems via Lifting", Susanna F. de Rezende, Or Meir, Jakob Nordstrom, Toniann Pitassi, Robert Robere; 2020 IEEE 61st FOCS, pp. 43 to 49, Nov 2020. Matches | | not found | no |
| Journal | doi 10.1007/s00037-024-00250-7 | Crossref: "KRW Composition Theorems via Lifting", same five authors (Crossref splits the first name as given "Susanna F. de", family "Rezende"); computational complexity 33, issue 1, article 4; online 29 Apr 2024; print Jun 2024. Matches | CreationDate 2024-04-29, ModDate 2024-06-29 | **yes**: the typeset journal text on NSF PAR, `https://par.nsf.gov/servlets/purl/10596072` (97 pp.; title page "comput. complex. (2024) 33:4", "published online April 29, 2024") | **yes: read** |
| arXiv v3 | arXiv 2007.02740v3 | 7 May 2025 (stamp on p. 1); title page "May 8, 2025"; 58 pp. | CreationDate 2025-05-07 | yes (held) | **yes: statements compared** |
| Corrections | none found | Crossref `relation` empty, no `update-to` | | | |

The earlier run's finding that the journal text has an open copy is right. The held
file (SHA-256 prefix `d4148734`) carries the journal's running heads ("Page $k$ of
97") and the publisher's notes (pp. 1, 91). Journal page $k$ is PDF page $k$.

Version read: the journal text, the version of record; the row pages are its pages.
arXiv v3 is later by date (7 May 2025) and is the latest version with an open copy; it
is an author version in another layout. In run 3 the statement of every row was read
in v3 as well, on page images at 100 dpi (pp. 20, 21, 23, 24, 26, 32, 33, 34, 41, 49,
51, 53, 54): Thms 3.1, 3.2, Remark 3.3, Def. 3.4, Prop. 3.5, Def. 3.6, Thm 3.7, Cor.
3.10, Def. 3.12, Lemma 3.14, Prop. 3.19, Thm 4.1, Def. 4.2, Thm 5.1 (p. 41, and as
restated on p. 32 with $d=4$), Thms 6.7, 6.10, 6.13, 6.14. Each has the hypotheses,
quantifiers and bounds of the journal statement that the row gives, under the numbers
mapped below.

Comparison of the row statements (text layers):

- **arXiv v3 against the journal**: Thms 3.1, 3.2, 4.1, 5.1, 6.7, 6.10, 6.13, Prop. 3.5
  and the structure theorem have the same wording and bounds. The numbering differs:
  introduction (arXiv v3: Conj. 1.1, Thm 1.2, Def. 1.3, Conj. 1.4, Thm 1.5, Thm 1.6;
  journal: Conj. 1.2, Thm 1.4, Def. 1.6, Conj. 1.7, Thm 1.9, Thm 1.10); Sect. 3 (arXiv v3 Thm 3.7, Lemma 3.9, Cor. 3.10, Lemma
  3.11, Lemmas 3.13, 3.14, Props. 3.15, 3.16, 3.19; journal Thm 3.8, Lemma 3.11, Cor.
  3.12, Lemma 3.13, Lemmas 3.16, 3.17, Props. 3.18, 3.21, 3.26); Sect. 4 (arXiv v3 Props.
  4.3 to 4.6; journal 4.4 to 4.6, 4.9); Sect. 6 (arXiv v3 Thm 6.14; journal Thm 6.15).
  Definitions that the rows use (run 3, text layer of v3): journal Def. 3.4 is v3 Def.
  3.4 (p. 21); journal Def. 3.7 (live transcript) is v3 Def. 3.6 (p. 23); journal Def.
  3.15 (collection, hard collection) is v3 Def. 3.12 (p. 26); journal Def. 4.3 is v3
  Def. 4.2 (p. 34); journal Def. 1.6 is v3 Def. 1.3 (p. 8); Defs. 2.7, 2.15, 2.16 have
  the same numbers (pp. 13, 14).
- **arXiv v1 and v2 against the journal**: Thms 3.1, 3.2, Prop. 3.5 and the structure
  theorem (v1, v2: Thm 3.7) read the same; Cor. 3.10, Lemma 3.14 and Prop. 3.20 (v1)
  read as journal Cor. 3.12, Lemma 3.17, Prop. 3.26. Differences seen in both files:
  - Thm 4.1, v1: "a $q$-CNF contradiction $\phi$" and the bound
    $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)-\log q$. v2,
    v3, journal: "a CNF contradiction", no $-\log q$.
  - The applications of Sect. 6 are Appendix A in v1 and v2 (Thms A.7, A.10, A.13,
    A.14).
  - stConn (v1 Thm A.7): "for almost all $n\in\mathbb N$"; v2 Thm A.7 and journal Thm
    6.7: "every sufficiently large $n$". Same bounds.
  - Clique (v1 Thm A.10): for almost all $n$ and $k=2^{\Theta(\sqrt{\log n})}$,
    $\log L(\dots)=\log L(mKW_f)+\tilde\Omega(\log L(\mathrm{Clique}_{n,k}))$ (the
    left side printed with $mKW_{\mathrm{stConn}_n}$) and
    $CC(U_m\diamond mKW_{\mathrm{Clique}_{n,k}})\ge m+\tilde\Omega(CC(mKW_{\mathrm{Clique}_{n,k}}))$.
    v2 Thm A.10: every sufficiently large $n$, $k=2^{\Theta(\sqrt{\log n})}$, bounds
    $\Omega(k)$. Journal Thm 6.10: there is $\varepsilon>0$, $k\le2^{\varepsilon\sqrt{\log n}}$,
    bounds $\Omega(k)$.
  - Gen, semi-monotone (v1 Thm A.14): "for almost all $n$"; v2 Thm A.14 and journal Thm
    6.15: "every sufficiently large $n$".
  - Gen, monotone (v1 Thm A.13, p. 53, page image, run 3): "There exists $\varepsilon>0$
    such that the following holds. For every non-constant monotone function $f$ ... it
    holds that for almost all $n\in\mathbb N$", with the bound
    $\log L(mKW_f\diamond mKW_{\mathrm{Gen}_n})=\log L(mKW_f)+\Omega(n^\varepsilon)$. v2
    Thm A.13 (p. 53, text) and journal Thm 6.13: "There exists $\varepsilon>0$ such
    that, for every non-constant monotone function $f$ ... and every sufficiently large
    $n$"; the same bound.
  - Other differences: not determined. FOCS text: not opened.
- **ECCC TR20-099 against arXiv v1 and v2** (run 3, text layers, statement by
  statement: Thms 3.1, 3.2, 3.7, 4.1, 5.1, A.7, A.10, A.13, A.14, Prop. 3.5, Cor. 3.10,
  Lemma 3.14). The report reads as arXiv v1, with $q$-CNF and $-\log q$ in Thm 4.1 and
  "for almost all $n$" in Thms A.7, A.13, A.14. Revision 1 reads as arXiv v2. Seen
  differences are of encoding only ($\diamond$ dropped, $\circledast$ and $\ell$ replaced
  by other characters in the ECCC text layers); every statement whose character count
  differed by more than three was read. Other differences: not determined.

### 0.2 Meir 2025 (Me)

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1 to v4 | arXiv 2306.00615v1 to v4 | 1 Jun, 27 Jun, 11 Jul, 27 Jul 2023 (K-04-prior-art); title pages "June 2, 2023", "June 28, 2023", "July 13, 2023", "July 28, 2023"; 48, 49, 49, 48 pp. | | yes | **yes: statements compared (run 2)** |
| ECCC TR23-078, report and revisions 1 to 5 | | ECCC record (fetched in run 3): report 30 May 2023; rev. 1 27 Jun 2023, "Minor corrections."; rev. 2 11 Jul 2023, "Minor fixes, and added credit to [ILO20] for introducing the graph equality problem."; rev. 3 27 Jul 2023, "Simplified the lower bound on the co-non-deterministic complexity of graph equality, gave credit to de Wolf for the introduction of this problem, and added a few acknowledgements."; rev. 4 11 Feb 2025, "Added a comparison between the techniques of this paper and previous papers, and fixed several typos."; rev. 5 12 Feb 2025, "Added acknowledgement to Lê Minh Quý."; 49, 49, 49, 48, 52, 52 pp. | | yes (held) | **yes: row statements compared (run 3)** |
| Conference | doi 10.1109/FOCS57990.2023.00064 (K-04-prior-art, Crossref title search; not re-resolved here) | FOCS 2023. v5 footnote, p. 1: "A preliminary version of this work appeared in FOCS 2023" | | not found | no |
| arXiv v5 | arXiv 2306.00615v5 | 12 Feb 2025 (stamp, p. 1); title page "February 13, 2025" | CreationDate 2025-02-12 | yes (held, `821ab345`) | **yes: read** |
| Journal | doi 10.1137/23M158615X | Crossref: "Toward Better Depth Lower Bounds: A KRW-like Theorem For Strong Composition", Or Meir; SIAM J. Comput. 54(5), pp. 1193 to 1240; online 5 Sep 2025; print 31 Oct 2025. Matches | | **not found** (one web search; it returned the arXiv and ECCC records, a repository listing and no open copy) | no |
| Corrections | none found | Crossref `relation` empty | | | |

Version read: arXiv v5, the latest open version. The journal text is later and has no
open copy found: listed for the owner. Differences between v5 and the journal: not
determined. Printed page $k$ of v5 is PDF page $k$.

Comparison of the row statements, v1 to v4 against v5 (text layers): Thm 1.6, Thm 3.1,
Lemma 3.3 (both inequalities), Thm 3.9, Lemmas 4.2, 4.4, Prop. 4.10 and Prop. 7.1 read
the same. Differences seen: the clique number is written $\mathrm{cl}(\mathcal G_{\pi_1})$
in v1 to v4 and $\omega(\mathcal G_{\pi_1})$ in v5 (remark after Lemma 4.2); page
numbers differ (Thm 3.9 on p. 22 in v1 to v4, p. 26 in v5). Other differences: not
determined.

ECCC TR23-078 against arXiv (run 3, text layers): Thms 1.6, 3.1, 3.9, Lemmas 3.3, 4.2,
4.4, Props. 4.10, 7.1 were compared in the report and revisions 1 to 5 with the arXiv
version of the same date (report with v1, revisions 1, 2, 3 with v2, v3, v4, revisions
4 and 5 with v5). Each was cut at its last formula and compared as a multiset of
characters; every larger count was read. The seen differences are of encoding only
(subscripts moved, "$\ne$" encoded differently, a dropped ligature). One wording
difference was seen, between arXiv versions: v1 Lemmas 4.2, 4.4 say "as in 4.1", "as in
4.3", where the later versions say "as in Definition 4.1", "4.3". Revision 4 has no arXiv
counterpart; its statements read as v5's. Definitions were not compared. Other
differences: not determined.

### 0.3 Mihajlin, Smal (MS)

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| ECCC TR20-116, report | | ECCC record: 1 Aug 2020 01:05, publication 2 Aug 2020 09:10; title page "August 1, 2020"; 20 pp. | | yes (held, `1e4ae08b`) | **yes: statements compared on page images (run 3)** |
| ECCC TR20-116, revision 1 | | ECCC record: accepted 25 Nov 2020 12:46; note "Multiple typos fixed."; title page "November 25, 2020"; 21 pp. | | yes (held, `8c67b7b8`) | **yes: statements compared on page images (run 3)** |
| ECCC TR20-116, revision 2 | | ECCC record: accepted 19 May 2021 06:55; note "Fix in the proof of the main theorem + lots of minor improvements"; title page 19 May 2021; 26 pp. | CreationDate 2021-05-19 | yes (held, `c36add40`) | yes: statements compared |
| Conference | doi 10.4230/LIPIcs.CCC.2021.38 | **Resolved here.** Not in Crossref ("Resource not found"); registered at DataCite. DataCite: "Toward Better Depth Lower Bounds: The XOR-KRW Conjecture", Ivan Mihajlin, Alexander Smal; Schloss Dagstuhl; issued 2021; available 8 Jul 2021; `IsVersionOf` `https://eccc.weizmann.ac.il/report/2020/116/`. The doi.org handle points to the DROPS page. Matches | XMP CreateDate 2021-06-29 | yes (held, `128c9efb`) | **yes: read** |

The seed's note in Appendix D ("the registry returned no title") is explained: the DOI
is a DataCite DOI, and Crossref does not hold it. Its p. 38:1 names ECCC TR20-116 as
the full version.

**Other versions** (run 3). One web search under "Mihajlin Smal XOR-KRW conjecture arXiv
OR journal" returned the CCC (DROPS) pages, the ECCC record and its downloads, and no
arXiv or journal version. dblp refused automated access and was not read. Also held in
`sources/pdf/`: talk slides "The KRW conjecture", Ivan Mihajlin, May 28, 2021, 36 pp.
They are not a version of the paper and were not compared.

**What the ECCC record says** (page `eccc.weizmann.ac.il/report/2020/116/`, fetched
9 Dec 2026): three entries, the report and revisions 1 and 2, with the same abstract.
"Changes to previous version": revision 1, "Multiple typos fixed."; revision 2, "Fix in
the proof of the main theorem + lots of minor improvements". No later entry. The record
does not say which change is the fix.

**Version read.** Every MS row was read in LIPIcs, CCC 2021, pp. 38:1 to 38:24. It is the
latest version with an open copy: the ECCC record ends with revision 2 (19 May 2021);
LIPIcs was created 29 Jun 2021 (XMP) and made available 8 Jul 2021 (DataCite); no
journal version was found.

Comparison of the row statements:

- **Revision 2 against LIPIcs** (text layers; run 3 also page images of rev. 2 pp. 4, 6,
  14, 19 and LIPIcs pp. 38:4, 38:6, 38:14, 38:18, 38:19, 38:23): Thms 9, 21, 23, 40, 43,
  49, 51, Lemmas 35, 42, 45, 46, Defs. 7, 34, 44, 50 and Conjs. 11, 14, 15 read the
  same; Thm 40 prints $\frac1{\log\frac52}$ in both (LIPIcs p. 38:17, page image).
  Reference labels differ: the closing bound of the proof of Thm 9 is cited "from
  [KM18]" (rev. 2) and "from [13]" (LIPIcs; [13] is Koroth, Meir).
- **Revision 1 against the report** (text layers of every page, diffed sentence by
  sentence; page images of report pp. 4 to 7, 12, 13, 15 to 17 and revision 1 pp. 4 to
  7, 12, 16, 17). The diff shows only typos, spacing, page breaks, a footnote and a
  reference, the last sentences of Defs. 19 and 21, the end of Def. 10 ("and $\oplus$
  denotes bit-wise XOR" added), and three formulas (text layer): in the proof of Lemma
  25 "$i\ne j$" becomes "$i=j$"; in the proofs of Thm 31 and Lemma 45 "$\ge\sqrt N$"
  becomes "$\ge\log\sqrt N$"; on p. 2 the weaker versions
  "$D(f\diamond g)\approx D(f)+\epsilon\cdot D(g)$" become "$\ge$". Thm 43 of Sect. 1.3
  is on p. 6 of the report and p. 7 of revision 1. No statement in the table below
  differs between the two. Below, "the report" stands for both.
- **The report against revision 2 and LIPIcs.** Each difference below was seen in both
  files: the report on page images unless said otherwise, LIPIcs on page images.
  - *The composed problems.* The report defines two (Sect. 3: report p. 12, page image;
    revision 1 p. 12, page image, and p. 13 for Def. 30, text layer).
    - Def. 29, $UF^g_n$ for $g\colon\mathbb B^n\to\mathbb B^n$, "the XOR-composition
      of $U'_n$ and $KW_g$": Alice $x_a,y_a$, Bob $x_b,y_b$; find $i\in[2n]$ with
      $(x_a\circ y_a)_i\ne(x_b\circ y_b)_i$; $\bot$ allowed if
      $x_a\oplus g(y_a)=x_b\oplus g(y_b)$. This is LIPIcs Def. 50, $U_n\boxplus KW'_g$
      (p. 38:23): the same inputs, goal and $\bot$ condition.
    - Def. 30, $UM_n$: the inputs add $g_a,g_b\colon\mathbb B^n\to\mathbb B^n$; $\bot$
      allowed if $x_a\oplus g_a(y_a)=x_b\oplus g_b(y_b)$ or $g_a\ne g_b$. This is
      LIPIcs Def. 34, $U_n\boxplus MUX'_n$ (p. 38:14).
    - Before Def. 29 the report argues in words, for functions: a lower bound for
      $f(x+g(y))$ (revision 1: $f(x\oplus g(y))$) "for some $g$ it will also imply a
      lower bound for $f(g'(x,b_0)\oplus g'(y,b_1))$", with $g'(z,1)=g(z)$,
      $g'(z,0)=z$; "We will use this simplification in the definition of both
      problems below." No numbered statement there concerns the communication
      problems.
  - *Absent from the report and revision 1* (text search of every page; report pp. 4,
    6 and revision 1 pp. 5, 6 also on images):
    LIPIcs Def. 19 ($KW_g$ for $g\colon\{0,1\}^n\to\{0,1\}^k$), Def. 20
    ($U_n\boxplus KW_g$) and Def. 22 ($U_n\boxplus MUX_n$). No problem in the report
    has the $\bot$ condition $g(x_a)\oplus g(y_a)=g(x_b)\oplus g(y_b)$; every $\bot$ of
    the report was listed. Also absent: Lemma 35 (row MS-10), and App. A with Def. 48
    and Thm 49 (row MS-6). The report's own Lemma 35 (p. 13) is another lemma: it
    extracts a set $H$ from a domain graph (rev. 2 Lemma 39, text layer).
  - *The multiplexer game.* Report Def. 7 (p. 3, text; revision 1 p. 4, image):
    $MUX_n$ with the promise that both players get the same function; no $\bot$. Def. 8
    (report p. 4, revision 1 p. 4): the non-promise game $MUX'_n$, "or output $\bot$
    if $f\ne g$". Revision 2 and LIPIcs Def. 7 (rev. 2 p. 4, LIPIcs p. 38:4): $MUX_n$
    with "or output $\bot$ if $f\ne g$", and "Remark 8" where Def. 8 was. So the
    report's $MUX'_n$ is the LIPIcs $MUX_n$. In LIPIcs the prime marks the
    $x\oplus g(y)$ variant (Def. 34), which the report calls $UM_n$.
  - *Statement by statement, for the rows of this paper:*

    | Row | LIPIcs (= rev. 2) | Report and revision 1 | Same, or how it differs |
    | --- | --- | --- | --- |
    | MS-1 | Thm 9 (p. 38:4): $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$ | Thm 9 (p. 4 in both): the same hypotheses, $\ge\log L(f)+n-O(\log n)$ | The bound differs. The proof has the same two steps in all four versions (App. A in the report, App. B in LIPIcs; text layers). Its closing bound $CC(KW_f\diamond U_n)\ge\log L(f)+n-O(\log^*n)$ is cited "from [GMWW17, KM18]" in the report and revision 1 |
    | MS-2 | Thm 21: for all $n$ some $g$ with $CC(U_n\boxplus KW_g)\ge1.5n-O(\log n)$; problem Def. 20 | none | Absent: the problem of Def. 20 is not defined. The report's main theorem is Thm 43 (report pp. 6, 17; revision 1 pp. 7, 17): for all $n$ some $g$ with $CC(UF^g_n)\ge1.5n-O(\log n)$. Its problem is LIPIcs Def. 50, so its content is that of Thm 51 (row MS-7) |
    | MS-3 | Thm 23: $CC(U_n\boxplus MUX_n)\ge1.5n-o(n)$; problem Def. 22 | Thm 31 (report pp. 7, 13; revision 1 p. 7): $CC(UM_n)\ge1.5n-o(n)$; restated p. 13 as $CC(UM_n)\ge CC_{\mathcal R}(UM_n)\ge1.5n-o(n)$ | The same bound. The problem differs: $UM_n$ is LIPIcs $U_n\boxplus MUX'_n$ (Def. 34), not Def. 22 |
    | MS-10 | Lemma 35 | none | Absent (see the paragraph before Def. 29 above) |
    | MS-4 | Thm 40: $CC^{hd}(U_n\boxplus MUX_n)\ge(\frac1{\log\frac52}+\frac14)n-O(1)\ge1.006n-O(1)$ | Thm 36 (report p. 15, revision 1 p. 16): $CC^{hd}(UM_n)\ge(\frac1{\log\frac52}+\frac14)n-O(1)\ge1.006n-O(1)$ | The same bound. The problem is $UM_n$. LIPIcs proves the bound for $U_n\boxplus MUX'_n$ and ends "Finally, we use Lemma 35 to translate this lower bound" (p. 38:18); the report's proof (p. 16) has no such step |
    | MS-11 | Lemma 42: some $g$ with $CC(U_n\boxplus KW_g)\ge CC^{hd}(U_n\boxplus MUX_n)-O(\log n)$; proof given | Lemma 38 (report p. 16, revision 1 p. 17): some $g$ with $CC(UF^g_n)\ge CC^{hd}(UM_n)$ | The problems differ (Defs. 29, 30). No $-O(\log n)$ term. No proof: "almost identical to the proof of Lemma 25 and we will omit it" |
    | MS-5 | Thm 43: some $g$ with $CC(U_n\boxplus KW_g)\ge1.006n$ | Thm 39 (report p. 16, revision 1 p. 17): some $g$ with $CC(UF^g_n)\ge1.006n$ | The same bound; the problem is $UF^g_n$. "Immediately we get the following theorem" in both |
    | MS-12 | Lemma 45: some $g$ with $CC(U_n\boxplus KW_g)\ge CC^{phd}(U_n\boxplus MUX_n)-O(\log n)$ | Lemma 41 (report p. 16, revision 1 p. 17): some $g$ with $CC(UF^g_n)\ge CC^{phd}(UM_n)$ | The problems differ. No $-O(\log n)$ term. Proof one sentence: "Similarly to the proof of Lemma 26, we only need to notice that the protocol for $UM_n$ that would appear in the proof of Lemma 38 is partially half-duplex" |
    | MS-13 | Lemma 46: every partially half-duplex protocol for $U_n\boxplus MUX_n$ has depth at least $\frac32n-O(\log n)$; model Def. 44 | Lemma 42 (report p. 17, revision 1 p. 17): "The shortest partially half-duplex protocol for $UM_n$ has length $\frac32n-O(\log n)$"; model Def. 40, for $UM_n$ | The problem is $UM_n$. The wording "has length" is printed; its proof ends with $d\ge1.5n-O(\log n)$ (report p. 18, text). The proofs were not compared: the report uses its Lemmas 44, 45 (p. 17); LIPIcs uses Lemma 47 and pp. 38:20 to 38:21 |
    | MS-2, MS-13 | "Together with Lemma 42, this lemma immediately implies our main result" (p. 38:19) | "Together with Lemma 38, this lemma immediately implies our main result" (report p. 17, revision 1 p. 17) | Both name the half-duplex lemma, not the partially half-duplex one (doubt in row MS-2) |
    | MS-6 | Thm 49 and Def. 48 (App. A) | none | Absent. Report p. 7 and revision 1 p. 7: "A corresponding result for the block-composition is unknown" |
    | MS-7 | Thm 51: for all $n$ some $g$ with $CC(U_n\boxplus KW'_g)\ge1.5n-O(\log n)$; Def. 50 | Thm 43 with Def. 29 | The same problem, quantifiers and bound. In the report it is the main theorem, derived from Lemma 42 "Together with Lemma 38" (p. 17). In LIPIcs it is proved by reference: "If we do not use Lemma 35 in the proof of Theorem 21" (p. 38:23) |
    | MS-9 | Thm 17 (p. 38:6): "Conjecture 15 implies that $L(\mathrm{Andr}_{\boxplus m})=\Omega(n^{3+\epsilon})$ for some $m\in\mathbb N$"; Def. 16 | Thm 17 and Def. 16 (p. 6 in both) | The same statement, the same proof sentence. Its hypothesis, Conj. 15, differs in the order of quantifiers. Report and revision 1: "For all $n\in\mathbb N$, there exists $\epsilon>0$ such that for every non-constant function $f$ ... there exists $m\in\mathbb N$ and non-constant function $g$". Revision 2 and LIPIcs: "There exists $m\in\mathbb N$ and $\epsilon>0$, such that for all $n\in\mathbb N$, for any non-constant function $f$ ... there exists a non-constant function $g$". The inequality $L(f\boxplus_m g)\ge2^{\epsilon n}\cdot L(f)$ is the same |
    | Thm 12 (Sect. 1.5) | Thm 12 (p. 38:5) | Thm 12 (p. 5 in both) | The same statement (LIPIcs by text layer). The proofs were not compared. Its hypothesis, Conj. 11, differs (below) |

  - Conj. 11: report and revision 1 (p. 5 in both, page images) end
    "$D(f\boxplus_m g)\ge D(f)+\epsilon k-O(1)$"; revision 2 and LIPIcs have
    $D(f\boxplus_m g)\ge D(f)+\epsilon k$.
  - Conj. 14: report: "For all $n$, there exists $\epsilon>0$ such that for every
    non-constant function $f$ ... there exists $m$ and non-constant function $g$" (an
    existential $g$); revision 2 and LIPIcs: "There exists $m$ and $\epsilon>0$ such
    that for all $n$, for any non-constant functions $f$ ... and $g$". Revision 1: the
    same as the report (p. 6, page image).
  - Other differences: not determined.

Scout's remark, unaudited: the ECCC note of revision 2 and the change of problem in the
main theorem (Def. 29 to Def. 20, with Lemma 35 added) were both seen; that the note
refers to this change is not stated in the record.

### 0.4 Filmus, Meir, Tal (FMT), located in run 1

Located by one web search under "Filmus Meir Tal shrinkage under random projections
cubic formula lower bounds AC0".

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| arXiv v1 | arXiv 2012.02210v1 | 3 Dec 2020 (listing); title page "December 7, 2020"; 42 pp. | | yes | **yes: statements compared (run 2)** |
| arXiv v2 | arXiv 2012.02210v2 | 29 Dec 2020 (listing); title page "January 1, 2021"; 42 pp. | | yes | **yes: statements compared (run 2)** |
| Conference | doi 10.4230/LIPIcs.ITCS.2021.89 | DataCite: "Shrinkage Under Random Projections, and Cubic Formula Lower Bounds for AC0 (Extended Abstract)", Yuval Filmus, Or Meir, Avishay Tal; issued 2021, available 4 Feb 2021; `IsVersionOf` an author-page file. 7 pp. | | yes (DROPS) | **yes: compared (run 2)** |
| Journal | doi 10.4086/toc.2023.v019a007 | Crossref: authors Yuval Filmus, Or Meir, Avishay Tal; Theory of Computing 19, issue 1, pp. 1 to 51, 2023; **Crossref gives an empty title**. The doi.org handle points to `theoryofcomputing.org/articles/v019a007`; that page gives the title "Shrinkage under Random Projections, and Cubic Formula Lower Bounds for $\mathsf{AC}^0$", received 19 Feb 2021, revised 28 Dec 2021, published 5 Dec 2023, CC-BY. Matches | CreationDate 2023-12-05 | **yes** | **yes: read** |
| arXiv v3 | arXiv 2012.02210v3 | 5 Dec 2024 (listing) | CreationDate 2024-12-09 | yes | **yes: compared (run 2)** |

The arXiv record has one "From" line, "via Theory of Computing Administrator as proxy",
for the whole record. Scout's reading, unaudited: v3 was posted by the journal's
administrator; the record does not say which version the line belongs to.

Version read: the journal text (Theory of Computing 19(7), 51 pp.; printed page $k$ =
PDF page $k$).

Comparison of the row statements:

- **arXiv v3 against the journal** (run 2): pages 3, 4, 5, 30, 32 to 35, 37 rendered from
  both files and compared bitmap against bitmap at 72 dpi; then pp. 32, 34, 37 of v3
  read on page images. Same text, same page breaks, same statements (Def. 7.9, Prop.
  7.11, Cor. 8.2, Cor. 8.3, Thm 1.1 restated, Thm 8.7, Cors. 8.8, 8.9); the bitmaps
  differ in a small share of pixels (scout's reading: typesetting details, not text).
- **arXiv v1 and v2 against the journal** (text layers). Differences seen in both files:
  - The composition theorem is Thm 7.1 in v1, v2:
    $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge\frac1{O(m^4)}\cdot(L(f)-O(1))
    \cdot\mathrm{Adv}_s(g)$. Journal Thm 8.1 has $L(f)\cdot\mathrm{Adv}_s^2(g)$.
  - $\mathrm{Adv}_s$ is normalised differently: v2 Def. 6.10 defines it as the maximum
    of the product of the two minima, without the square root of journal Def. 7.3.
    Scout's reading, unaudited: v2's $\mathrm{Adv}_s$ is the square of the journal's;
    the remaining difference is $L(f)-O(1)$ against $L(f)$.
  - v1, v2 Cor. 7.2: condition $\mathrm{Adv}_s(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$ and
    the constant $\frac1{O(m^4)}$ as in the journal's Cor. 8.2.
  - v1, v2 Cor. 7.3: for $g\colon\Sigma^r\to\{0,1\}$, with the min-entropy Khrapchenko
    bound $\mathrm{Khr}_{H_\infty}(g)$; Cor. 7.5: with $\mathrm{Khr}(g)$ and
    $(L(f)-O(1))$. The journal's Cor. 8.3 has $\mathrm{Khr}(g)$ and $L(f)$.
  - v1, v2 Thm 7.6 (restatement of Thm 1.1): formulas "with unbounded fan-in of depth
    4 and size $O(\frac{n^3}{\log^3n})$" and $L(F_n)=\Omega(n^{3-o(1)})$. Journal Thm 1.1
    (pp. 4, 34): size $O(n^3)$; the journal's proof (p. 35) also aims at
    $O(\frac{n^3}{\log^3n})$.
  - Cors. 7.10, 7.11 of v1, v2 read as journal Cors. 8.8, 8.9.
- **ITCS 2021** (text layer; p. 89:4 on a page image, run 3): Thm 1 has the statement
  of Thm 1.1 (size $O(n^3)$). The composition theorem is not a numbered statement. It
  is stated in the text of p. 89:4: for outer $f$ "any function" and $g$ "a function
  whose formula complexity is bounded tightly by the min-entropy Khrapchenko bound";
  more generally for $g$ "bounded tightly by the 'soft-adversary method'"; "We thus
  show that $L(f\diamond g)\gtrsim L(f)\cdot\mathrm{Adv}_s(g)$, and in particular, if
  $\mathrm{Adv}_s(g)\approx L(g)$, then $L(f\diamond g)\gtrsim L(f)\cdot L(g)$". It has
  $\mathrm{Adv}_s(g)$ to the first power, as arXiv v1, v2 Thm 7.1 do; journal Thm 8.1
  has $\mathrm{Adv}_s^2(g)$. The 7 pages do not define $\mathrm{Adv}_s$ (text search), so
  which normalization is meant: not determined. No other page prints a formula of the
  theorem (text search).

### 0.5 Wu (Wu), located in run 1

Located by one web search under "Hao Wu composition theorem universal relation most
functions effective restriction ECCC".

| Version | Identifier | Date | File metadata | Open copy | Opened |
| --- | --- | --- | --- | --- | --- |
| ECCC report | ECCC TR23-151, `eccc.weizmann.ac.il/report/2023/151/` | received 11 Oct 2023, published 18 Oct 2023 (ECCC page); title page "October 11, 2023"; title "An Improved Composition Theorem of a Universal Relation and Most Functions via Effective Restriction", Hao Wu | CreationDate 2023-10-18 | yes | **yes: statements compared** |
| ECCC revision 1 | same report | accepted 12 Nov 2023 (ECCC page); title page "November 12, 2023"; same title | CreationDate 2023-11-12 | yes | **yes: read** |
| Other versions | none found | a second web search (author, title words, "conference OR journal 2024 OR 2025") returned no conference or journal version | | | |

No DOI or arXiv identifier was found; the ECCC report number is the identifier.
Version read: revision 1. Differences seen in both files (original: extracted text;
revision 1: page images of pp. 15, 21):

- Lemma 3.2 (boosting lemma). Original: conclusion
  $d\ge s+\log\log H-\log m-2\log n-4$. Revision 1: $d\ge s+\log\log H-\log m-\log n-6$.
- Thm 3.5 (boosting theorem). Original:
  $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s+(1-\epsilon)n-\log m-2\log n-4$.
  Revision 1: $\ge s+(1-\epsilon)n-\log m-\log n-6$.
- Thm 3.6. Original: hypotheses $n>2\log m+2\log n+7$,
  $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+2\log n+5}n)$; loss term
  $-\epsilon n-\log m-2\log n-9$. Revision 1: $n>2\log m+\log n+9$,
  $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+\log n+7}n)$; loss term
  $-\epsilon n-\log m-\log n-11$.
- Lemma 4.1, Thm 4.2 and the asymptotic statements (Thms 1.5, 1.6, 4.2:
  $m+n-O(\sqrt m)$) read the same in both text layers. Other differences: not
  determined.

## 1. The table

**Rule for a row** (applied in run 2 to all five papers). A row is given to every
numbered theorem, proposition, corollary and lemma of the version read whose conclusion
is (a) a lower bound on a complexity measure of a composed problem (deterministic,
half-duplex or partially half-duplex communication complexity; the length, or the
number of leaves, of a protocol or of the part after a transcript; formula size or
depth), or (b) a reduction, or an inequality between complexities, between two problems
of which at least one is composed. "Composed problem" means a composition in one of the
notions of Sect. 2: of functions, of KW relations, of a KW relation with a universal
relation or a multiplexor, monotone, semi-monotone, strong, or XOR composition. A lifted
search problem $S\diamond\mathrm{gd}$ alone is not a composed problem here. Statements
of that kind for which the version read prints no proof go to Sect. 1.2; statements cited
from other papers to Sect. 1.3. A proof is printed when the version read gives a proof
environment, also one that names a change and refers to another proof for the rest
(MS-12, marked), or derives the statement from numbered statements of the paper that it
names (MS-2, FMT-3), unless one of them is in Sect. 1.2 (FMT-6, FMT-7). No proof is
printed when the text says only that the statement follows "immediately" without naming
from what (MS-5), or points to another proof in place of one: "identical to", "very
similar to", "if we do not use" (MS-7, MS-9, FMT-5); or when nothing is printed (Wu-6,
Wu-7). A row with parts is placed by its proved part; its parts without a printed proof
are marked in the row and listed in Sect. 1.4 (dR-4, dR-5, Me-2). Applied in this form
in run 3. Numbered statements whose conclusion concerns one
non-composed problem, or sets, matrices, ranks, graphs, densities, or the existence of
transcripts, nodes or protocols, get no row; Sect. 1.5 lists them by number. The lists
of numbered statements were made by text search of each version read.

Rule-4 fields: each row names model, basis, size measure, depth and uniformity; "n.s."
stands for "not stated in the source". For communication rows the "basis" field is not
applicable and is written "n/a".

### 1.1 Proved in the version read

| # | Source, no., page | Outer | Inner | Notion | Measure | Bound, every parameter | Conditions; proof status; rule-4 fields |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dR-1 | dR Thm 3.1, p. 32 (formal form of Thm 1.4, pp. 9 to 10) | $f\colon\{0,1\}^m\to\{0,1\}$ non-constant **monotone** | $g\colon\{0,1\}^n\to\{0,1\}$ non-constant monotone, such that a lifted search problem $S\diamond\mathrm{gd}$ reduces to $mKW_g$ | monotone composition $mKW_f\diamond mKW_g$ ($=mKW_{f\diamond g}$, p. 8); reduction in the sense of Def. 2.7 | $\log L$ | For every $\eta>0$ there is $c\in\mathbb N$ such that: for all such $f,g$, every search problem $S\subseteq\{0,1\}^\ell\times\mathcal O$ and every $\mathrm{gd}\colon\{0,1\}^t\times\{0,1\}^t\to\{0,1\}$ with $t\ge c\cdot\log(m\cdot\ell)$ and $\mathrm{disc}(\mathrm{gd})\le2^{-\eta\cdot t}$ such that $S\diamond\mathrm{gd}$ reduces to $mKW_g$: $\log L(mKW_f\diamond mKW_g)\ge\log L(mKW_f)+\Omega(Q(S)\cdot t)$. Constant in $\Omega$ and its dependence on $\eta$: n.s. | Page image p. 32. Proof: Sect. 3 (not read in full). The intro says the formal statement "refers to formula complexity rather than depth complexity" (p. 10). Rule 4: model deterministic protocols (Defs. 2.1 to 2.5, pp. 18 to 19); by Thm 2.17 $L(mKW_{\mathcal X\times\mathcal Y})=mL(\mathcal X\times\mathcal Y)$, monotone formulas: binary tree, leaves input variables, internal vertices AND, OR (Def. 2.11, p. 21); size: leaves; depth: no bound; uniformity n.s. $Q(S)$: deterministic query complexity (Def. 2.20, p. 23) |
| dR-2 | dR Thm 3.2, p. 33 | monotone $f$ | monotone $g$ | reduction: $mKW_f\circledast mKW_g$ **reduces to** $mKW_f\diamond mKW_g$; in $\circledast$ the output entry must also satisfy $a_i>b_i$ (Sect. 3.1.1, p. 33) | reduction (Def. 2.7) | no bound. $R_A$ keeps row $X_i$ if $g(X_i)=1$, else sets it to all zeros; $R_B$ keeps $Y_i$ if $g(Y_i)=0$, else all ones; $R_{out}$ the identity | Page image p. 33. Proof given, p. 33. The paper: "Karchmer et al. (1995) implicitly observed" it; "in order to prove Theorem 3.1, it suffices to prove a lower bound on $mKW_f\circledast mKW_g$" (p. 33). Remark 3.3 (p. 34): the reduction "works in the monotone setting but not in the non-monotone and the semi-monotone settings". Rule 4: model deterministic protocols; basis n/a; no size or depth; uniformity n.s. |
| dR-8 | dR Prop. 3.5, p. 34 | monotone $f$ | $S_{\mathrm{gd}}=S\diamond\mathrm{gd}$, which reduces to $mKW_g$ | reduction: $mKW_f\circledast S_{\mathrm{gd}}$ (Def. 3.4, p. 34) reduces to $mKW_f\circledast mKW_g$ | reduction | no bound | Page image p. 34. Proof given, pp. 34 to 35 (not read beyond p. 34). Rule 4 as dR-2 |
| dR-9 | dR Thm 3.8 (structure theorem), p. 37 | monotone $f$ | $S_{\mathrm{gd}}$ | $mKW_f\circledast S_{\mathrm{gd}}$ | length of a protocol after a transcript | For every protocol $\Pi$ for $mKW_f\circledast S_{\mathrm{gd}}$ and every live transcript $\pi_1$ of $\Pi$ there is a suffix $\pi_2$ of length at least $\Omega(q\cdot t)$ with $\pi_1\circ\pi_2$ a transcript of $\Pi$ | Page image p. 37. "Live" (Def. 3.7, p. 37): $\gamma(\pi)=\frac1{\lvert\Lambda^{m\times\ell}\rvert}\sum_{W\in\Lambda^{m\times\ell}}mL(\mathcal A_{\pi,W}\times\mathcal B_{\pi,W})\ge4m^2$. $q=Q(S)$ (p. 53, extracted text). Proof: from Lemmas 3.16 and 3.17 (p. 43). Rule 4: model deterministic protocols; basis n/a; size n/a; depth: transcript length; uniformity n.s. |
| dR-10 | dR Cor. 3.12, p. 39 | monotone $f$ | $S_{\mathrm{gd}}$ | $mKW_f\circledast S_{\mathrm{gd}}$ | number of full transcripts below a transcript | For every live transcript $\pi_1$ of $\Pi$ there are at least $2^{\Omega(q\cdot t)}$ suffixes $\pi_2$ with $\pi_1\circ\pi_2$ a full transcript of $\Pi$ | Page image p. 39. Proof given (pp. 39 to 40), from dR-9 and protocol balancing (Fact 2.6). Rule 4: model deterministic protocols; basis n/a; size: leaves of the subtree; uniformity n.s. |
| dR-11 | dR Lemma 3.17, p. 43 | monotone $f$ | $S_{\mathrm{gd}}$ | $mKW_f\circledast S_{\mathrm{gd}}$ | length after a transcript | If a transcript $\pi_1$ supports a hard collection, there is a suffix $\pi_2$ of length at least $\Omega(q\cdot t)$ with $\pi_1\circ\pi_2$ a transcript of $\Pi$ | Page image p. 43. Def. 3.15 (pp. 42 to 43; p. 42 on a page image in run 3): a collection is a set of matrices $\mathcal W\subseteq\Lambda^{m\times\ell}$ with column vectors $a^W\in f^{-1}(1)$, $b^W\in f^{-1}(0)$ for each $W\in\mathcal W$; a transcript $\pi_1$ with rectangle $\mathcal X_{\pi_1}\times\mathcal Y_{\pi_1}$ supports it if $(W,a^W)\in\mathcal X_{\pi_1}$ and $(W,b^W)\in\mathcal Y_{\pi_1}$ for every $W\in\mathcal W$. "Hard": revealed rows $R$; for every $I\subseteq[m]-R$, $\mathrm{rAvgDeg}_{I\times[\ell]}(\mathcal W|_{([m]-R)\times[\ell]})\ge\frac1{4^{\lvert I\rvert}}$, and $a^W|_R\le b^{W'}|_R$ for all $W,W'\in\mathcal W$. Proof: Sect. 3.4 (not read beyond Prop. 3.26 and Claim 3.28). Rule 4 as dR-9 |
| dR-12 | dR Prop. 3.26, p. 52 | monotone $f$ | $S_{\mathrm{gd}}$ | reduction: the problem $H$ reduces to solving $mKW_f\circledast S_{\mathrm{gd}}$ on $\mathcal X_{\pi_1}\times\mathcal Y_{\pi_1}$ | reduction | no bound. $H$ (p. 52): Alice $X'\in\mathcal W'$, Bob $Y'\in\mathcal W'$ (the matrices of the hard collection restricted to the unrevealed rows $U=[m]-R$); output $(i,o)\in U\times\mathcal O$ with $o\in S_{\mathrm{gd}}(X'_i,Y'_i)$ | Page image p. 52. Proof given, p. 52. Rule 4 as dR-2 |
| dR-3 | dR Thm 4.1, p. 54 (formal form of Thm 1.9, p. 13) | universal relation $U_m$ (non-monotone) | $g\colon\{0,1\}^n\to\{0,1\}$ non-constant monotone, with an **injective** reduction from $S_\phi\diamond\mathrm{eq}$ to $mKW_g$ | **semi-monotone composition** $U_m\diamond mKW_g$ (Def. 1.6 with the promise $a\ne b$ in place of $f(a)=1,f(b)=0$, p. 12; sub-problem Def. 4.3, pp. 55 to 56) | $\log L$ | Let $m\in\mathbb N$, $g$ as stated, $\mathrm{eq}$ the equality function on strings of length $t$. If some CNF contradiction $\phi$ over $\ell$ variables has $S_\phi\diamond\mathrm{eq}$ reducing to $mKW_g$ by an injective reduction and $t\ge2\log\ell$, then (4.2) $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)$. Constant in $\Omega$: n.s. | Page image p. 54. arXiv v1 differs (Sect. 0.1). $NS_{\mathbb F_2}$: Nullstellensatz degree over $\mathbb F_2$ (Def. 2.23, p. 25). Proof via the Razborov rank measure over $\mathbb F_2$ (p. 56); Sects. 4.1 to 4.3 not read. The paper proves Conj. 1.7 "only ... for the case where the outer relation $KW_f$ is replaced with the (non-monotone) universal relation" (p. 12). Rule 4: model deterministic protocols; basis n/a; size: leaves of the protocol (Def. 2.5); depth: none; uniformity n.s. |
| dR-4 | dR Thm 6.7, p. 81 | (i) every non-constant monotone $f\colon\{0,1\}^m\to\{0,1\}$; (ii) $U_m$ | $\mathrm{stConn}_n$: adjacency matrix of a directed graph on $n$ vertices with distinguished $s,t$; whether $s,t$ are connected (p. 80) | (i) monotone; (ii) semi-monotone | (i) $\log L$; (ii) $CC$ | For every such $f$ and every sufficiently large $n$: (i) $\log L(mKW_f\diamond mKW_{\mathrm{stConn}_n})=\log L(mKW_f)+\Omega(\log L(mKW_{\mathrm{stConn}_n}))$; (ii) $CC(U_m\diamond mKW_{\mathrm{stConn}_n})\ge m+\Omega(CC(mKW_{\mathrm{stConn}_n}))$ | Page images pp. 81 to 83. Line (i) is printed with "$=$" and an $\Omega$ term (also in arXiv v1 to v3); scout's reading: a lower bound, as in the proof's "$\ge$" (p. 82). The proof takes $c$ as "the maximum between 2 and the constant obtained from our monotone composition theorem for $\eta=\frac12$" (p. 81). Proof status: (i) proved for $n=\ell\cdot2^t+2$ (p. 82) and extended to all large $n$ by padding (pp. 82 to 83); (ii) for $n=\ell\cdot2^t+2$ only by one sentence, "Similarly, our semi-monotone composition theorem implies that", and one display (p. 82, page image, run 3), and for general $n$ by "The lower bound for the semi-monotone version can be proved similarly" (p. 83). Threshold of "sufficiently large": n.s. Rule 4: model deterministic protocols; monotone formulas for (i); basis n/a for (ii); size: leaves (i), depth of the protocol (ii); uniformity n.s. |
| dR-5 | dR Thm 6.10, p. 85 | (i) every non-constant monotone $f$; (ii) $U_m$ | $\mathrm{Clique}_{n,k}$: adjacency matrix of an $n$-vertex graph; whether it has a $k$-clique (p. 83) | (i) monotone; (ii) semi-monotone | (i) $\log L$; (ii) $CC$ | There is $\varepsilon>0$ such that for every such $f$, every sufficiently large $n$ and every $k\le2^{\varepsilon\sqrt{\log n}}$: (i) $\log L(mKW_f\diamond mKW_{\mathrm{Clique}_{n,k}})=\log L(mKW_f)+\Omega(k)$; (ii) $CC(U_m\diamond mKW_{\mathrm{Clique}_{n,k}})\ge m+\Omega(k)$ | Page images pp. 85 to 87. "$=$" read as in dR-4. The proof takes $c$ as the maximum between 2 and the constant of dR-1 for $\eta=\frac12$, and $\varepsilon=\sqrt{1/(10c)}$ (p. 85). Proof status: (i) proved for $n=2^{d+(d-1)t}$, $k=2^d$ (pp. 85 to 86) and extended by padding, with $n$ large enough that $m\le2^{\varepsilon\sqrt{\log n}}$ (p. 86); (ii) for the special $n,k$ only by "a similar calculation" (one line, p. 86), and for general $n,k$ "The lower bound for the semi-monotone version can be proved similarly" (p. 87). arXiv v1, v2 differ (Sect. 0.1). Rule 4 as dR-4 |
| dR-6 | dR Thm 6.13, p. 88 | every non-constant monotone $f$ | $\mathrm{Gen}_n$: input $T\subseteq[n]^3$; whether $T$ generates $n$ (p. 87) | monotone | $\log L$ | There is $\varepsilon>0$ such that for every such $f$ and every sufficiently large $n$: (6.14) $\log L(mKW_f\diamond mKW_{\mathrm{Gen}_n})=\log L(mKW_f)+\Omega(n^\varepsilon)$ | Page images pp. 88, 89. The proof takes $c$ from dR-1 with $\eta=\frac12$ and $\varepsilon=\frac1{4c+2}$ (p. 88). Proof given for $n=\ell\cdot2^t+2$ and extended by padding (pp. 88 to 89). arXiv v1 differs: "for almost all $n$" (Sect. 0.1). Rule 4: monotone formulas via deterministic protocols; size: leaves; depth: none; uniformity n.s. |
| dR-7 | dR Thm 6.15, p. 89 (arXiv v3: Thm 6.14; v1, v2: Thm A.14) | $U_m$ | $\mathrm{Gen}_n$ | semi-monotone | $CC$ | For every $m\in\mathbb N$ and every sufficiently large $n$: $CC(U_m\diamond mKW_{\mathrm{Gen}_n})\ge m+\Omega(n^{1/6})$ | Page image p. 89. Proof via dR-3 with $\mathrm{Peb}_{\Delta_h}$, $NS_{\mathbb F_2}\ge\Omega(h)$, $t=\lceil2\log\ell\rceil$, $n=\Theta(h^6)$, general $n$ "using padding as in the proof of Theorem 6.13" (p. 89). Rule 4: model deterministic protocols; basis n/a; size: depth of the protocol; uniformity n.s. |
| Me-1 | Me Thm 3.1, p. 24 (formal form of Thm 1.6, p. 5) | every non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | **some** $g\colon\{0,1\}^n\to\{0,1\}$ (existence) | **strong composition** $KW_f\circledast KW_g$ (Def. 1.5, p. 5) | $CC$ | There is a constant $\gamma>0.04$ such that for every non-constant $f$ and every $n\in\mathbb N$ there is $g$ with (5) $CC(KW_f\circledast KW_g)\ge\log L(KW_f)-(1-\gamma)\cdot m+n-O(\log(m\cdot n))$ | Page image p. 24. Proof: Sect. 3.3, pp. 27 to 28, from Lemma 3.3 and Thm 3.9; it assumes without loss of generality $\log L(KW_f)>(1-\gamma)m$ (S-Me4). $L(KW_f)=L(f)$ (Thm 2.20, p. 20). The informal Thm 1.6 (p. 5) has $CC(KW_f)$ in place of $\log L(KW_f)$; p. 6: that is "the only difference". Me p. 5: $KW_f\circledast KW_g$ "is not a KW relation, and hence our result does not imply depth lower bounds". Rule 4: model deterministic protocols; basis n/a; $L(f)$: de Morgan formulas (Defs. 2.5, 2.6, p. 17: leaves are literals, gates AND, OR, size = leaves); uniformity n.s. |
| Me-2 | Me Lemma 3.3, p. 25 | non-constant $f$ | some $g$ on $n$ bits | (a) $KW_f\diamond KW_g$ against $KW_f\diamond MUX_n$; (b) $KW_f\circledast KW_g$ against $KW_f\circledast MUX_n$ (Def. 3.2, p. 25) | $CC$ against $CC^{phd}$ (Def. 2.31, p. 24) | (a) there is $g$ with $CC(KW_f\diamond KW_g)\ge CC^{phd}(KW_f\diamond MUX_n)-\log(m\cdot n)-3$; (b) there is $g$ with $CC(KW_f\circledast KW_g)\ge CC^{phd}(KW_f\circledast MUX_n)-\log(m\cdot n)-4$ | Page image p. 25. **Proof given for (b) only; (a) "can be proved similarly"** (p. 25). The proof builds a protocol of complexity $c+\lceil\log(m\cdot n)\rceil+3$; scout's remark: $\lceil x\rceil+3\le x+4$ gives the $-4$ of (b). Remark 3.4: "a straightforward adaptation of the proofs in [MS21]". Rule 4: models deterministic and partially half-duplex protocols; basis n/a; uniformity n.s. |
| Me-3 | Me Thm 3.9 (structure theorem), p. 26 | $f\colon\{0,1\}^m\to\{0,1\}$ | multiplexor | $KW_f\circledast MUX_n$ | length of a partially half-duplex protocol | There is $\gamma>0.04$ such that for every $f$, every $n$, every partially half-duplex protocol $\Pi$ for $KW_f\circledast MUX_n$ and every $\gamma$-live transcript $\pi_1$ of $\Pi$: the complexity of $\Pi$ is at least $\lvert\pi_1\rvert+n-O(\log(m\cdot n))$ | Page image p. 26. "$\gamma$-alive" (Def. 3.8, p. 26): a set $\mathcal V\subseteq\mathcal V_{\pi_1}\cap\mathcal V_0$ of balanced functions with $\lvert\mathcal V\rvert\ge2^{-m}\lvert\mathcal V_0\rvert$; for every $g\in\mathcal V$, $\log L(\mathcal A_{\pi_1}(g)\times\mathcal B_{\pi_1}(g))\ge(1-\gamma)m+\kappa\log m+\kappa$; for every $g\in\mathcal V$, $a\in\mathcal A_{\pi_1}(g)$, $b\in\mathcal B_{\pi_1}(g)$: $\lvert\mathcal X_{\pi_1}(g,a)\rvert\ge2^{-\gamma m+1}\lvert g^{-1}(a)\rvert$ and $\lvert\mathcal Y_{\pi_1}(g,b)\rvert\ge2^{-\gamma m+1}\lvert g^{-1}(b)\rvert$; $\kappa\in\mathbb N$ a universal constant, "$\kappa\ge8$ is enough". Proof: Sects. 5, 6 (not read). Rule 4 as Me-2 |
| Me-4 | Me Lemmas 4.2 and 4.4, p. 29 | $f$ | multiplexor | 4.2: $KW_f\diamond MUX_n$; 4.4: $KW_f\circledast MUX_n$ | length of a partially half-duplex protocol | For every transcript $\pi_1$ with $\mathcal V_{\pi_1}\ne\emptyset$, the complexity of $\Pi$ is at least $\lvert\pi_1\rvert+\log\log\chi(\mathcal G_{\pi_1})-\log\log\log\chi(\mathcal G_{\pi_1})-4$; $\chi$ the chromatic number of the characteristic graph (Defs. 4.1, 4.3, p. 29) | Page image p. 29. Def. 4.1: $g_A,g_B\in\mathcal V_{\pi_1}$ adjacent iff $\mathcal X_{\pi_1}(g_A)\cap\mathcal Y_{\pi_1}(g_B)\ne\emptyset$ or $\mathcal X_{\pi_1}(g_B)\cap\mathcal Y_{\pi_1}(g_A)\ne\emptyset$. Def. 4.3: adjacent iff some $X\in\mathcal X_{\pi_1}(g_A)$, $Y\in\mathcal Y_{\pi_1}(g_B)$ have $X_i=Y_i$ for every $i$ with $a_i\ne b_i$, $a=g_A(X)$, $b=g_B(Y)$ (or with $g_A,g_B$ exchanged). Proof: Sect. 4.2, from p. 31 (not read). Me p. 29: "[MS21] implicitly proved a similar result" with the clique number in place of $\chi$. Rule 4 as Me-2 |
| Me-5 | Me Prop. 4.10, p. 31 | $f\colon\{0,1\}^m\to\{0,1\}$ | multiplexor | $KW_f\diamond MUX_n$ | length of a **standard** deterministic protocol | For every standard deterministic protocol $\Pi$ solving $KW_f\diamond MUX_n$, $n\in\mathbb N$, and every transcript $\pi_1$ of $\Pi$: the complexity of $\Pi$ is at least $\lvert\pi_1\rvert+\log\log\chi(\mathcal G_{\pi_1})-2$ | Page image p. 31. Proof given, pp. 31 to 32 ("As a warm-up ... a simpler result that only holds for standard protocols"); read on p. 31 only. Rule 4: model deterministic protocols; basis n/a; uniformity n.s. |
| MS-1 | MS Thm 9, p. 38:4; proof App. B, p. 38:24 | non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | the multiplexer **function** $M_n\colon\{0,1\}^{2^n}\times\{0,1\}^n\to\{0,1\}$, $M_n(f,x)=f_x$ (Def. 6, p. 38:4) | composition of functions, $KW_{f\diamond M_n}$ | $CC$ | For all $m,n\in\mathbb N$ with $n\ge6\log m$ and every non-constant $f$: $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$ | Page images pp. 38:4, 38:24. **The proof rests on a cited bound.** It reduces $KW_f\diamond U_n$ to $KW_{f\diamond M_n}$: "Using two extra bits" and "$\log n$ bits", so $CC(KW_f\diamond U_n)\le CC(KW_{f\diamond M_n})+O(\log n)$; then it uses "the following bound from [13]": $CC(KW_f\diamond U_n)\ge\log L(f)+n-O(\log^*n)$. The first step cites "[5, 13]" (GMWW; Koroth, Meir); [13] is Koroth, Meir, APPROX-RANDOM 2018 (p. 38:23). Scout's remarks, unaudited: (1) K-03a records that bound as KM-3 (Thm 6, loss $O(\log^*m)$, $n\ge6\log m$), with its proof deferred to a full version not found; MS writes $O(\log^*n)$; (2) the two printed steps give $\log L(f)+n-O(\log n)$, not $O(\log^*n)$; (3) the report and revision 1 of MS state $-O(\log n)$ (Sect. 0.3). Rule 4: model deterministic protocols; $L(f)$ "the minimal size of De Morgan formula computing $f$" (p. 38:4); size measure for $L$ n.s.; uniformity n.s. |
| MS-2 | MS Thm 21, p. 38:7; restated p. 38:19 | $U_n$ | **some** $g\colon\{0,1\}^n\to\{0,1\}^n$ (existence) | **XOR-composition** $U_n\boxplus KW_g$ (Def. 20, p. 38:7) | $CC$ | For all $n\in\mathbb N$ there is $g$ with $CC(U_n\boxplus KW_g)\ge1.5n-O(\log n)$ | Page images pp. 38:7, 38:19. Proof as printed: "Together with Lemma 42, this lemma immediately implies our main result" (p. 38:19, page image), "this lemma" being Lemma 46; so from Lemma 42 (MS-11) and Lemma 46 (MS-13). **Scout's doubt, unaudited:** the printed step does not give the theorem. Lemma 42 bounds $CC$ by $CC^{hd}$, and Lemma 46 bounds partially half-duplex depth. Every partially half-duplex protocol is a half-duplex protocol (Def. 44), so $CC^{hd}\le CC^{phd}$, and the two lemmas together give no bound on $CC^{hd}$. Lemma 45 (MS-12), "the following analogue of Lemma 42", with Lemma 46 gives the bound. The report and revision 1 print the same step with their Lemma 38 (Sect. 0.3). Not in the report or revision 1: there the problem of Def. 20 is not defined (Sect. 0.3). Trivial upper bound $CC(KW_g)+n+O(\log n)\le2n+O(\log n)$ (p. 38:7). Rule 4: model deterministic protocols; basis n/a; uniformity n.s. |
| MS-3 | MS Thm 23, p. 38:8; restated p. 38:14 | $U_n$ | $MUX_n$, the same-function multiplexer game (Def. 7, p. 38:4) | XOR-composition $U_n\boxplus MUX_n$ (Def. 22, p. 38:8) | $CC$ | For all $n\in\mathbb N$: $CC(U_n\boxplus MUX_n)\ge1.5n-o(n)$ | Page images pp. 38:8, 38:14. Proof: Sect. 3, pp. 38:14 to 38:16 (not read beyond p. 38:14). Rate in $o(n)$: n.s. Report and revision 1: Thm 31, the same bound for $UM_n$, which is LIPIcs $U_n\boxplus MUX'_n$ (Sect. 0.3). Rule 4 as MS-2 |
| MS-10 | MS Lemma 35, p. 38:14 | $U_n$ | $MUX_n$ and $MUX'_n$ (Def. 34: $g(x)\oplus g(y)$ replaced by $x\oplus g(y)$) | XOR-composition | $CC^*$, one of $CC$, $CC^{hd}$, $CC^{phd}$ | For all $n\in\mathbb N$: $CC^*(U_n\boxplus MUX_n)\ge CC^*(U_n\boxplus MUX'_n)-O(1)$ | Page image p. 38:14. Proof given, p. 38:14. It simulates a protocol for $U_{n+1}\circ MUX_{n+1}$, printed with a small circle (page image at 300 dpi; revision 2 p. 14 the same); scout's reading: $\boxplus$ meant. Not in the report or revision 1 (Sect. 0.3). Rule 4: models deterministic, half-duplex, partially half-duplex protocols; uniformity n.s. |
| MS-4 | MS Thm 40, p. 38:17; proof p. 38:18 | $U_n$ | $MUX_n$ | XOR-composition | $CC^{hd}$, half-duplex with adversary | For all $n$: $CC^{hd}(U_n\boxplus MUX_n)\ge(\frac1{\log\frac52}+\frac14)n-O(1)\ge1.006n-O(1)$ | Page images pp. 38:17, 38:18 (the proof writes $\log2.5$). Proof given, p. 38:18, via Lemma 41 (from [8, Thm 22], cited) and Lemma 35. Report and revision 1: Thm 36, the same bound for $UM_n$, without the step through Lemma 35 (Sect. 0.3). Rule 4: model half-duplex protocols; basis n/a; uniformity n.s. |
| MS-11 | MS Lemma 42, p. 38:18 | $U_n$ | some $g\colon\mathbb B^n\to\mathbb B^n$ | XOR-composition: $U_n\boxplus KW_g$ against $U_n\boxplus MUX_n$ | $CC$ against $CC^{hd}$ | There is $g$ with $CC(U_n\boxplus KW_g)\ge CC^{hd}(U_n\boxplus MUX_n)-O(\log n)$ | Page image p. 38:18. Proof given, p. 38:18 ("almost identical to the proof of Lemma 31"). Report and revision 1: Lemma 38, for $UF^g_n$ and $UM_n$, without $-O(\log n)$, proof omitted (Sect. 0.3). Rule 4: models deterministic and half-duplex protocols; uniformity n.s. |
| MS-12 | MS Lemma 45, p. 38:19 | $U_n$ | some $g\colon\mathbb B^n\to\mathbb B^n$ | XOR-composition: $U_n\boxplus KW_g$ against $U_n\boxplus MUX_n$ | $CC$ against $CC^{phd}$ | There is $g$ with $CC(U_n\boxplus KW_g)\ge CC^{phd}(U_n\boxplus MUX_n)-O(\log n)$ | Page image p. 38:19. **Proof by reference**: the protocol in the proof of Lemma 42 is partially half-duplex; "The rest of the proof is identical to the proof of Lemma 42" (p. 38:19). Report and revision 1: Lemma 41, for $UF^g_n$ and $UM_n$, without $-O(\log n)$ (Sect. 0.3). Rule 4: models deterministic and partially half-duplex protocols; uniformity n.s. |
| MS-13 | MS Lemma 46, p. 38:19 | $U_n$ | $MUX_n$ | XOR-composition | depth of a partially half-duplex protocol | Every partially half-duplex protocol for $U_n\boxplus MUX_n$ has depth at least $\frac32n-O(\log n)$ | Page image p. 38:19. Proof pp. 38:19 to 38:21 (not read beyond p. 38:19; it uses Lemma 47 and the proof of Thm 23). Report and revision 1: Lemma 42, "has length $\frac32n-O(\log n)$", for $UM_n$ (Sect. 0.3). Rule 4: model partially half-duplex protocols (Def. 44, p. 38:19); uniformity n.s. |
| MS-6 | MS Thm 49, App. A, p. 38:23; proof pp. 38:23 to 38:24 | $U_n$ | **some** Boolean $f$ (existence) | **block composition** $U_n\diamond g_m$ with rejection (Def. 48, p. 38:23) | $CC$ | There is $f\colon\{0,1\}^n\to\{0,1\}$ with $CC(U_n\diamond f_n)\ge1.5n-O(\log n)$ | Page images pp. 38:23, 38:24. Def. 48: $A,B\in\{0,1\}^{n\times m}$; output $(i,j)$ with $A[i,j]\ne B[i,j]$, or $\bot$ if $g(A[i])=g(B[i])$ for all $i\in[n]$. The proof builds $f\colon\{0,1\}^{n+\log n+1}\to\{0,1\}$, $f(x)=b_x\oplus g(x')[i_x]$, from the $g$ of MS-7, and ends with $CC(U_l\diamond f_l)\ge1.5n-O(\log n)$, $l=n+\log n+1$, "and hence" the statement (p. 38:24). Scout's reading: the last step renames the input length, for lengths of the form $n+\log n+1$. The proof uses Thm 51 (MS-7), which has no printed proof of its own (Sect. 1.2). Not in the report or revision 1 (Sect. 0.3). Rule 4 as MS-2 |
| FMT-1 | FMT Thm 8.1, p. 33 | every non-constant $f\colon\{0,1\}^m\to\{0,1\}$ | every non-constant $g\colon\{0,1\}^n\to\{0,1\}$ | composition of functions (p. 32) | $L$, formula size | $L(f\diamond g)^{1+O\left(\frac1{\sqrt{\log L(f\diamond g)}}\right)}\ge\frac1{O(m^4)}\cdot L(f)\cdot\mathrm{Adv}_s^2(g)$ | Page image p. 33. arXiv v1, v2 differ (Sect. 0.4). Proof given, p. 33, from Lemma 7.6, Lemma 6.3, Cor. 3.13; it has "a constant $C>0$ such that for all non-constant $f$ and $g$", value n.s. Rule 4: model de Morgan formulas with bounded fan-in: binary tree, leaves literals, gates AND, OR; size = number of leaves (Def. 2.1, p. 6, page image); depth: none; uniformity: not applicable to $L$ of a single function |
| FMT-2 | FMT Cor. 8.2, p. 34 | as FMT-1 | $g$ with $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$ | composition of functions | $L$ | $L(f\diamond g)\ge\frac1{O(m^4)}\cdot L(f)^{1-O(1/\sqrt{\log L(f)})}\cdot L(g)^{1-O(1/\sqrt{\log L(g)})}$ | Page image p. 34. Proof given, p. 34. Called "a special case of the KRW conjecture for inner functions $g$ for which the soft-adversary bound is almost tight" (p. 33). Rule 4 as FMT-1 |
| FMT-3 | FMT Cor. 8.3, p. 34 | as FMT-1 | every non-constant $g$; second part: $\mathrm{Khr}(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$ | composition of functions | $L$ | $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge\frac1{O(m^4)}L(f)\,\mathrm{Khr}(g)$; and, under the condition, the bound of FMT-2 | Page image p. 34. "Immediate" from "the fact that $\mathrm{Khr}(g)\le\mathrm{Adv}_s^2(g)$ (Proposition 7.11)" (p. 34); no further proof. Scout's remark: Prop. 7.11 (p. 32, page image) gives $\mathrm{Adv}_u(f)\ge\sqrt{\mathrm{Khr}(f)}/4$, and Prop. 7.4 (p. 30) $\mathrm{Adv}_s\ge\mathrm{Adv}_u$, so $\mathrm{Khr}\le16\,\mathrm{Adv}_s^2$; the factor 16 is absorbed by $\frac1{O(m^4)}$. Rule 4 as FMT-1 |
| FMT-4 | FMT Thm 1.1, p. 4; restated p. 34, proof pp. 35 to 36 | a maximally hard function (truth table part of the input) | $\mathrm{Surj}_n$, the Surjectivity function (Def. 8.4, p. 35) | a variant of the Andreev function with Parity replaced by Surjectivity (p. 4); for fixed $f$, $h_n=f\diamond\mathrm{Surj}_{2^k}$ (p. 35) | $L$ | There is a family $h_n\colon\{0,1\}^n\to\{0,1\}$ such that (1) $h_n$ has uniform depth-4 unbounded fan-in formulas of size $O(n^3)$; (2) the formula size of $h_n$ is at least $n^{3-o(1)}$ | Page images pp. 4, 34, 35. The proof rests on cited results: Lemma 8.5 ([6], Beame, Machmouchi), $\mathrm{Adv}_u(\mathrm{Surj}_{[s],2s-2})=\Omega(s)$ (p. 35), and a function with $L(f)=\Theta(2^k/\log k)$ by counting, "see [30, Theorem 1.23]" ([30] Jukna 2012; p. 36, extracted text); it applies Cor. 8.2. The proof aims at size $O(\frac{n^3}{\log^3n})$ (p. 35). Rule 4: problem $h_n$; model formulas; basis (1) unbounded fan-in AND, OR, depth 4, "variables or their negation at the leaves" (footnote 2, p. 4); (2) de Morgan formulas (Def. 2.1); size (1) $O(n^3)$ (2) $n^{3-o(1)}$; depth (1) 4 (2) none; uniformity (1) "uniform", the notion n.s.; (2) non-uniform lower bound |
| Wu-5 | Wu Lemma 3.2 (boosting lemma), p. 15 | $U_m$ | $MUX_{\mathcal F}$, multiplexor restricted to a set $\mathcal F$ of functions $\{0,1\}^n\to\{0,1\}$ (p. 5) | $U_m\diamond MUX_{\mathcal F}$ | depth of a partially half-duplex protocol | Let $\Pi$ be a partially half-duplex protocol solving $U_m\diamond MUX_{\mathcal F}$, $\mathcal X=\{0,1\}^{m\times n}$, $\tau\in\{0,1\}^s$ a partial transcript after $s\le m$ rounds, $\mathcal S\subseteq\mathcal F\times\mathcal X$ with every input $((f,X),(f,X))$, $(f,X)\in\mathcal S$, consistent with $\tau$, and $\mathcal H\subseteq\mathcal U_{\mathcal S}$ such that every two distinct $f,g\in\mathcal H$ have some $X$ with $(f,X),(g,X)\in\mathcal S$ and $f(X)\ne g(X)$. If $d$ is the depth of $\Pi$ and $d-s\le n$, then $d\ge s+\log\log\mathcal H-\log m-\log n-6$ | Page image p. 15. As printed "$\log\log\mathcal H$"; scout's reading: $\log\log\lvert\mathcal H\rvert$. Domain graph $\Gamma_{\mathcal S}=(\mathcal U_{\mathcal S},\mathcal V_{\mathcal S},\mathcal E_{\mathcal S})$, Def. 3.1, p. 15. Proof given, pp. 15 to 16 (not read beyond p. 15). The original report differs (Sect. 0.5). Rule 4: model partially half-duplex protocols with adversary, as Wu defines them (Def. 2.24, p. 11, and p. 14; Sect. 2.7); uniformity n.s. |
| Wu-1 | Wu Thm 3.5 (boosting theorem), p. 21 | $U_m$ | $MUX_{\mathcal F}$ | $U_m\diamond MUX_{\mathcal F}$ (p. 5) | $CC^{phd}$ | Let $m\ge1$, $n>2\log m+2$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m}n)$, integers $c\ge\frac{2m+\log m}{\epsilon n-\log m-2}$, $t\ge c+4$, $s\le m-t-1$; $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$; $\mathcal X=\{0,1\}^{m\times n}$. If $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s$ then $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s+(1-\epsilon)n-\log m-\log n-6$ | Page image p. 21 (200 dpi). Proof given, p. 21, from Lemmas 3.2, 3.4; it ends with the same bound. The original report has $-\log m-2\log n-4$ (Sect. 0.5). Rule 4 as Wu-5 |
| Wu-2 | Wu Thm 3.6, pp. 21 to 22 (= Thm 1.6, p. 5) | $U_m$ | $MUX_{\mathcal F}$ | as Wu-1 | $CC^{phd}$ | Let $m\ge1$, $n>2\log m+\log n+9$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+\log n+7}n)$, $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$. Then $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge m+n-\left\lceil\frac{2m+\log m}{\epsilon n-\log m-2}\right\rceil-\epsilon n-\log m-\log n-11$. Furthermore, for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\frac{\sqrt m}n$: $\ge m+n-\lceil\frac{2m+\log m}{\sqrt m-\log m-2}\rceil-\sqrt m-\log m-\log n-11=m+n-O(\sqrt m)$ | Page images pp. 21, 22. Proof given, p. 22, by repeated use of Wu-1. Thm 1.6 (p. 5) states the asymptotic form with $\lvert\mathcal F\rvert\ge2^{2^n-2^{(1-\epsilon)n}}$. Rule 4 as Wu-5 |
| Wu-3 | Wu Lemma 4.1, p. 22 | $U_m$ | $f\in\mathcal F$ | $U_m\diamond KW_f$ against $U_m\diamond MUX_{\mathcal F}$ | $CC$ against $CC^{phd}$ | For every set $\mathcal F$ of functions $\{0,1\}^n\to\{0,1\}$: $\max_{f\in\mathcal F}CC(U_m\diamond KW_f)\ge CC^{phd}(U_m\diamond MUX_{\mathcal F})-\log mn-2$ | Page image p. 22. Proof given, pp. 22 to 23. Footnote 1, p. 22: the proof of "a similar lemma in [MS21]" lets both players receive after reaching leaves, which "is problematic" when they get the same function. Rule 4: models deterministic and partially half-duplex protocols; uniformity n.s. |
| Wu-4 | Wu Thm 4.2, p. 23 (= Thm 1.5, p. 4) | $U_m$ | a random $f\colon\{0,1\}^n\to\{0,1\}$ (Thm 1.5); all but a small set of $f$ (Thm 4.2) | block composition of the universal relation with $KW_f$, with rejection if $f(X)=f(Y)$ (p. 4) | $CC$, deterministic | Let $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\frac{\sqrt m}n$. At least $2^{2^n}(1-2^{-2^{(1-\epsilon)n}})$ distinct $f\colon\{0,1\}^n\to\{0,1\}$ satisfy $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$. Thm 1.5: "if we pick a function $f$ ... randomly, the probability of $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$ is $1-o(1)$" | Page images pp. 4, 23. Thm 1.5 does not name the distribution; scout's reading, unaudited: uniform, which is what the count of Thm 4.2 gives. Proof given, p. 23, from Wu-2 and Wu-3. Constant in $O(\sqrt m)$ and the rates in $\omega$: n.s. Rule 4: model deterministic protocols; basis n/a; uniformity not applicable (existence and counting) |

### 1.2 Stated, proof not given in the version read

| # | Source, no., page | Statement |
| --- | --- | --- |
| MS-5 | MS Thm 43, p. 38:18 | There is $g\colon\mathbb B^n\to\mathbb B^n$ with $CC(U_n\boxplus KW_g)\ge1.006n$. Outer $U_n$, XOR-composition, measure $CC$. Page image p. 38:18. **No written proof**: "Immediately we get the following theorem", after MS-4 and MS-11; the text names neither. Scout's remark: the statement has no error term, while MS-11 loses $O(\log n)$; $\frac1{\log_2 2.5}+\frac14=1.00647$, so the slack over $1.006$ is about $0.00047n$, which absorbs $O(\log n)$ for large $n$; for small $n$ the statement as printed is not argued in the source. Report and revision 1: Thm 39, the same bound for $UF^g_n$ (Sect. 0.3). Rule 4: model deterministic protocols; basis n/a; uniformity n.s. (as MS-2). In Sect. 1.1 until run 3 |
| MS-7 | MS Thm 51, p. 38:23 | For all $n$ there is $g\colon\mathbb B^n\to\mathbb B^n$ with $CC(U_n\boxplus KW'_g)\ge1.5n-O(\log n)$. Outer $U_n$; XOR-composition, variant $U_n\boxplus KW'_g$ (Def. 50: $\bot$ allowed only if $x_a\oplus g(y_a)=x_b\oplus g(y_b)$); measure $CC$. Page image p. 38:23. **Proof by reference**: "If we do not use Lemma 35 in the proof of Theorem 21 then we prove the following lower bound" (p. 38:23); the scout's doubt on the printed proof of Thm 21 carries here (row MS-2). In the report and revision 1 this is the main theorem, Thm 43, with Def. 29 ($UF^g_n$, the same problem); there it is derived from Lemma 42 "Together with Lemma 38" (Sect. 0.3). Rule 4 as MS-5. In Sect. 1.1 until run 3 |
| MS-9 | MS Thm 17, p. 38:6 | Conjecture 15 implies $L(\mathrm{Andr}_{\boxplus m})=\Omega(n^{3+\epsilon})$ for some $m$. "The proof of this theorem is identical to the original proof of Håstad" (p. 38:6, page image). $\mathrm{Andr}_{\boxplus m}$ is Def. 16, p. 38:6. Report and revision 1: Thm 17 and Def. 16 the same; Conj. 15 differs in the order of quantifiers (Sect. 0.3). Rule 4: model de Morgan formulas (scout's reading of $L$, p. 38:4); size n.s.; uniformity n.s. |
| FMT-5 | FMT Thm 8.7, p. 37 | For every $g\colon\{0,1\}^n\to\{0,1\}$ and integer $k=\log n+O(1)$, the "$g$-based Andreev function" $F(f,x_1,\dots,x_k)=(f\diamond g)(x_1,\dots,x_k)$, $f\colon\{0,1\}^k\to\{0,1\}$, $F\colon\{0,1\}^{2^k+nk}\to\{0,1\}$ on $N=\Theta(n\log n)$ variables satisfies: (1) if $\mathrm{Adv}_s^2(g)$ or $\mathrm{Khr}(g)$ is at least $\Omega(n^{2-o(1)})$ then $L(F)=\Omega(N^{3-o(1)})$; (2) if $L(g)=O(n^{2+o(1)})$ then $L(F)=O(N^{3+o(1)})$. "very similar to the proof of Theorem 1.1, and so we leave it to the reader" (p. 37, page image). Rule 4 as FMT-1 |
| FMT-6 | FMT Cor. 8.8, p. 37 | "The formula complexity of the $\mathrm{Parity}_n$-based Andreev function is $\Theta(N^{3\pm o(1)})$." One sentence from FMT-5 and $\mathrm{Khr}(\mathrm{Parity})\ge n^2$ (p. 37). Inherits FMT-5 |
| FMT-7 | FMT Cor. 8.9, p. 37 | For odd $m\ge3$ the Majority-based Andreev function has formula complexity $\Omega(N^{3-o(1)})$, from $\mathrm{Khr}(\mathrm{Majority})\ge\Omega(n^2)$ [33]. Inherits FMT-5. Scout's remark: the statement writes $\mathrm{Majority}_n\colon\{0,1\}^m\to\{0,1\}$ and then "$\mathrm{Majority}_n$-based" (page image; the same in arXiv v1, v2 Cor. 7.11 and v3) |
| Wu-6 | Wu Fact 2.20, p. 10 | For an $(m,n)$ function bundle $F=(F_1,\dots,F_m)$ (Def. 2.19) and $h\colon\{0,1\}^{\log m+n}\to\{0,1\}$, $h(i,x)=F_i(x)$: $CC(U_m\diamond KW_h)\ge CC(KW_F)$. "implicit in [MS21]"; no proof (p. 10, page image). Rule 4: model deterministic protocols; uniformity n.s. |
| Wu-7 | Wu Fact 2.23, p. 10 | Let $\mathcal P$ be the set of permutations of $\{0,1\}^n$, and $\mathcal F$ a set of $(n,n+1)$ function bundles, each $F=(F_1,\dots,F_n)$ generated from some $G\in\mathcal P$ by $F_i(x\circ z)=G(x)_i\oplus z$, $x\in\{0,1\}^n$, $z\in\{0,1\}$. Let $\mathcal X=\{X\in\{0,1\}^{n\times(n+1)}\mid x,a\in\{0,1\}^n,\ \forall i,\ X_i=x\circ a_i\}$. "Then the communication problem $MUX_{\mathcal F,\mathcal X}$ is essentially the same as the communication problem $U_n\boxplus MUX'_n$." $MUX_{\mathcal F,\mathcal X}$ is Def. 2.21; $U_n\boxplus MUX'_n$ is Def. 2.22, credited to [MS21], with permutations $F,G$ and $\bot$ allowed if $F\ne G$ or $a\oplus F(x)=b\oplus G(y)$. No proof; "essentially the same" is not made precise (p. 10, page image, run 3). Rule 4: model n.s.; uniformity n.s. Listed in Sect. 1.5 until run 3 |

### 1.3 Reported from other papers (as the paper reports; not sourced here)

| Reported in | What | Attributed to |
| --- | --- | --- |
| dR p. 3; Me p. 3; Wu p. 3 | state of the art for depth: $(3-o(1))\cdot\log n$; not improved "except for the lower-order terms" (dR, Me) | Håstad 1998 (Me: [Hås93]); Tal 2014 |
| dR abstract, p. 1; p. 4 | the KRW conjecture "is known to hold for every outer function $f$, but only when combined with two specific choices of the inner function $g$: the parity function, and the universal relation" (p. 4) | DM18, EIRS01, GMWW17, Hås98, HW93, KRW95, KM18 |
| dR p. 6 | the conjecture holds for $KW_f\diamond U_n$ for every non-constant $f$ | GMWW17; KM18 |
| dR p. 6 | the case $KW_f\diamond KW_\oplus$ "proved implicitly" by Håstad; alternative proof by Dinur, Meir | Hås98; DM18 |
| dR pp. 6 to 7 | to prove $\mathsf P\not\subseteq\mathsf{NC}^1$ it suffices to prove a variant of the KRW conjecture for $KW_f\diamond MUX$ for every non-constant $f$ | Meir 2020 |
| Me p. 7 | lower bounds for multiplexor composition problems "can be used to derive depth lower bounds" | EIRS91, HW93, Mei20 |
| dR p. 8 | KRW95 proved the monotone KRW conjecture when $f$ and $g$ are both the set-cover function, and used it for monotone $\mathsf P\not\subseteq\mathsf{NC}^1$ | KRW95 |
| dR p. 12 | $CC(U_m)=m+\Theta(1)$ | KRW95; Tardos, Zwick 1997 |
| dR Thm 2.25, p. 27 | for every $\eta>0$ there is $c$: if $\mathrm{disc}(\mathrm{gd})\le2^{-\eta t}$ and $t\ge c\log\ell$ then $CC(S\diamond\mathrm{gd})=\Omega(Q(S)\cdot t)$ (page image) | Chattopadhyay and others 2019a |
| dR Thm 2.26, Cor. 2.27, pp. 27 to 28 | lifting of Nullstellensatz degree to the Razborov rank measure for gadgets of large rank | de Rezende and others 2020b |
| dR Thm 2.17, p. 22 | $mD(\mathcal X\times\mathcal Y)=CC(mKW_{\mathcal X\times\mathcal Y})$, $mL(\mathcal X\times\mathcal Y)=L(mKW_{\mathcal X\times\mathcal Y})$ (page image) | Karchmer, Wigderson 1990; Razborov 1990 |
| dR Lemma 3.13, p. 40 | protocol transformation with a separating set (extracted text) | Koroth, Meir 2018, following Tal 2014 |
| dR pp. 80, 83, 87 | $CC(mKW_{\mathrm{stConn}_n})=\Theta(\log^2n)$; $CC(mKW_{\mathrm{Clique}_{n,k}})\ge\Omega(\sqrt k)$ for $k\le(n/2)^{2/3}$, and $=\Omega(k)$ for $k\le\frac23n+1$; $CC(mKW_{\mathrm{Gen}_n})=\Omega(n^\varepsilon)$, $\Omega(n^{1/6})$, $\tilde\Omega(n)$ | Karchmer, Wigderson; Grigni, Sipser; Potechin; Robere; Goldmann, Håstad; Raz, Wigderson; Raz, McKenzie; Robere 2018; de Rezende and others 2020b |
| Me Prop. 1.3, p. 3 | the weak KRW conjecture implies $\mathsf P\not\subseteq\mathsf{NC}^1$ ("folklore") | Meir 2020, Prop. 2.10 |
| Me p. 6 | $U\diamond U$ (EIRS, alternative proof HW93); $KW_f\diamond U$ (GMWW, improved by KM18); $KW_f\diamond KW_{\mathrm{parity}}$ implicitly by Håstad, alternative proof DM16 | as named |
| Me p. 6 | FMT21 generalized Håstad's result to $KW_f\diamond KW_g$ for every $f$ and every $g$ "for which the soft quantum adversary bound is tight"; that does not imply the weak conjecture, "since the only functions $g$ that satisfy the latter condition are relatively easy to compute ($D(g)\le2\log n$)" | FMT21 |
| Me p. 6 | "Mihajlin and Smal [MS21] ... proved the weak KRW conjecture for compositions of the form $U\diamond KW_g$". Scout's remark: the bounds read in MS (LIPIcs) are $1.5n-O(\log n)$ with outer $U_n$ and inner length $n$ (MS-2, MS-6; the scout doubts the printed derivation of MS-2, see that row); the two descriptions differ; not argued here | MS21 |
| Me p. 6 | dR proved the monotone conjecture for every outer $f$ and a large family of inner $g$, and a semi-monotone conjecture for $U\diamond mKW_g$ | dRMN+20 |
| Me Lemma 1.7, p. 8; Lemmas 2.30, 2.32, pp. 23 to 24 | the clique-number lower bound for $KW_f\diamond MUX_n$ ("implicit in [MS21]"); $CC(KW_g)\ge CC^{hd}(MUX_n)-O(\log n)$ and $CC(KW_g)\ge CC^{phd}(MUX_n)-O(\log n)$ for some $g$ (page image p. 24 for 2.32) | MS21 |
| Me Def. 2.23, p. 21 | $CC(MUX_n)=n+\Theta(1)$: upper bound from Tardos, Zwick; lower bound "from the techniques of [MS21] (see Lemma 33 there)" (page image) | TZ97; MS21 |
| Me Prop. 4.8, p. 30 | $NCC(\mathrm{GraphEq}_G)$ for every graph (extracted text) | Ilango and others [ILO20] |
| Me p. 5 | in the monotone setting, strong composition is equivalent to standard composition | KRW91, dRMN+20 ("see [dRMN+24, Sec. 3.1.1] for a proof"; this is dR-2) |
| MS p. 38:3 | EIRS and HW93 proved the bound for two universal relations; GMWW and KM18 for an arbitrary function with the universal relation, "in terms of the number of leaves"; DM18 alternative proof for parity; dR for monotone and semi-monotone (page image) | as named |
| MS p. 38:24 | $CC(KW_f\diamond U_n)\ge\log L(f)+n-O(\log^*n)$ | KM18 ([13]) |
| MS Thms 24, 26, 30, Lemma 41 (pp. 38:9 to 38:17; extracted text, Lemma 41 page image) | $CC(\mathrm{EQ}_S)\ge\log\lvert S\rvert$; $NCC(\mathrm{NEQ}_S)\ge\log\log\lvert S\rvert$; $CC^{hd}(\mathrm{EQ}_S)\ge\log\lvert S\rvert/\log2.5$ ([9]); Lemma 41 for $t=1$ from [8, Thm 22] (Thm 30 and Lemma 41: credited; Thms 24, 26: proved there, not composition statements) | [9], [8] (Hoover and others) |
| FMT p. 3 | the conjecture "holds when either $f$ or $g$ is the AND or the OR function" (no citation given); Håstad and its improvement show it for inner Parity and any outer $f$; formula size of $\mathrm{Parity}_{n/\log n}$ is $\Theta(n^2/\log^2n)$ | AND/OR case: no source named; Parity case: Hås98 [23], Tal [56] |
| FMT p. 3 | under the KRW conjecture, "[31] constructed a function in P with no polynomial-size formulas" | KRW [31] |
| FMT p. 4 | before FMT, the best formula size lower bounds for an explicit function in $\mathsf{AC}^0$ were quadratic | [43, 10, 30, 6] |
| FMT Lemma 8.5, p. 35 | for every natural $s\ge2$: $\mathrm{Adv}_u(\mathrm{Surj}_{[s],2s-2})=\Omega(s)$ (page image) | Beame, Machmouchi [6] |
| FMT pp. 5, 37 | the cubic bound for the Majority-based variant considered in [17]; FMT rederive it (Cor. 8.9) | Gál, Tal, Trejo Nuñez [17] |
| FMT Thm 7.10, p. 32 | $L(f)\ge\mathrm{Khr}(f)$ for every non-constant $f$ (page image) | Khrapchenko [33] |
| FMT p. 37 | $\mathrm{Khr}(\mathrm{Parity})\ge n^2$, $\mathrm{Khr}(\mathrm{Majority})\ge\Omega(n^2)$; best upper bound on the formula complexity of Majority $O(n^{3.91})$ | [33]; [52] |
| FMT p. 36 | a function $f$ on $k$ bits with $L(f)=\Theta(2^k/\log k)$ by counting | Jukna [30, Theorem 1.23] |
| Wu pp. 3 to 4 | composition theorems for inner parity [Hås98, Tal14, DM18] and for inner functions "with a tight unweighted quantum adversary bound [FMT21]"; monotone and semi-monotone [dRMN+20]; strong [Mei23]; $U_m\diamond U_n$ [EIRS01, HW93]; $KW_f\diamond U_n$ [GMWW17], "essential optimal" [KM18] | as named. Scout's remark: the FMT abstract (p. 1, extracted text) says "unweighted quantum adversary bound"; FMT's theorems are stated with the soft-adversary bound, which is at least the unweighted one (Prop. 7.4, p. 30); Me p. 6 says "soft quantum adversary bound" |
| Wu p. 4 | MS proved: there is $f\colon\{0,1\}^n\to\{0,1\}$ with $CC(U_n\diamond KW_f)\ge1.5n-o(n)$ | MS21 (MS-6 reads $1.5n-O(\log n)$) |
| Wu p. 10 | "[MS21] proved $CC^{phd}(U_n\boxplus MUX'_n)\ge1.5n-o(n)$" (page image) | MS21 |
| Wu Thm 2.7, Fact 2.9, p. 8 | $NCC(f)+2\ge NCC'(f)\ge NCC(f)$; $NCC'(\mathrm{NEQ}_S)\ge\log\log\lvert S\rvert$ (extracted text) | MS21 |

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
| S-dR9 | dR pp. 82, 83, 86, 87 | the semi-monotone parts of Thms 6.7 and 6.10 | "Similarly, our semi-monotone composition theorem implies that" (p. 82); "can be proved similarly" (pp. 83, 87); "a similar calculation" (p. 86) (see dR-4, dR-5) |
| S-Me1 | Me p. 5 | if Thm 1.6 were proved for standard composition, it "will imply a new depth lower bound of $3.04\cdot\log n$" | no proof |
| S-Me2 | Me p. 5 | Thm 1.6 can be strengthened to hold when $g$ is a random function, with high probability | "We believe ... we did not verify it" |
| S-Me3 | Me p. 5 | the proof of Thm 1.6 "can be adapted to monotone circuits in a straightforward manner", so the main result holds for standard composition in the monotone setting; believed also for a random (slice) function | no proof |
| S-Me4 | Me p. 27 | without loss of generality $\log L(KW_f)>(1-\gamma)\cdot m$, "since otherwise the desired result follows easily from a counting argument" | one clause |
| S-Me5 | Me p. 20 | modifying the relation (as described there) changes its complexity by at most a constant term | "It is not hard to see" |
| S-Me6 | Me Remarks 1.9, 1.13, pp. 9, 12 | the main theorem can also be proved by bounding the clique number of $\mathcal G_{\pi_1}$ and applying Lemma 1.7 | a sketch in Remark 1.13 |
| S-Me7 | Me p. 25 | Lemma 3.3(a), for $KW_f\diamond KW_g$ | "can be proved similarly" (see Me-2) |
| S-MS1 | MS p. 38:2 | the KRW argument "would work even assuming some weaker version", such as $D(f\diamond g)\ge D(f)+\epsilon\cdot D(g)$ or $D(f\diamond g)\ge\epsilon\cdot D(f)+D(g)$ | one sentence (page image) |
| S-MS2 | MS p. 38:5 | "Using the ideas from [10] one can show that XOR-KRW implies $\mathbf P\ne\mathbf{NC}^1$" | this is Thm 12, proved on p. 38:5 (Sect. 1.5) |
| S-MS3 | MS p. 38:8; App. A | "A corresponding result for the block-composition follows from our proof" | App. A gives MS-6 |
| S-MS4 | MS p. 38:2 | $h(f,x)=(f\diamond\dots\diamond f)(x)$, $\log n/\log\log n$ copies, is in $\mathbf P$ and, under the KRW conjecture, not in $\mathbf{NC}^1$ | "It is not hard to see that $h\in\mathbf P$"; a short argument (page image) |
| S-MS5 | MS p. 38:18 | Thm 43 from Thm 40 and Lemma 42 | "Immediately we get" (see MS-5) |
| S-MS6 | MS pp. 38:19, 38:23 | Lemma 45 and Thm 51 | proofs by reference (see MS-12, MS-7) |
| S-FMT1 | FMT p. 33 | $L(f\diamond g)\le L(f)\cdot L(g)$ | "It is easy to see" |
| S-FMT2 | FMT p. 33 (proof of Thm 8.1) | $((f\diamond g)|_{\pi^m})(x_1,\dots,x_m)=f(g|_{\pi_1}(x_1),\dots,g|_{\pi_m}(x_m))$ | "it is not hard to see" |
| S-FMT3 | FMT Remark 8.6, p. 36 | the methods "cannot prove formula lower bounds that are better than cubic", since $\mathrm{Adv}_s(f)\le n$ (Remark 7.8, p. 31) | Remark 7.8 gives a proof sketch; extracted text only |
| S-FMT4 | FMT p. 6 (Sect. 1.2.1) | $L(f\diamond\mathrm{Majority}_m)\gtrsim L(f)\cdot m^2$, for non-constant $f$ on $k$ bits and odd $m$ | an informal outline: a projection that keeps one variable per block shrinks formulas "by a factor of $\approx1/m^2$" (page image) |
| S-FMT5 | FMT Sect. 3.3.2, p. 14 | $L(f\diamond\mathrm{Surj}_n)\approx\Omega(L(f)\cdot\frac{n^2}{\log^2n})=\tilde\Omega(L(f)\cdot n^2)$; and in Sect. 3.3.3, $L(h_n)\approx\Omega(n^{3-o(1)})$ | "We sketch a proof"; the power $\frac1{\sqrt{\log L}}$ of Cor. 3.13 "ignored ... to simplify the exposition" (page image) |
| S-Wu1 | Wu p. 23 | with the method, Dinur, Meir's Conjecture 9.4 holds with high probability "when choosing $f,\mathcal X$ randomly" | no proof |
| S-Wu2 | Wu p. 23 | a similar result holds for most function bundles: $CC(KW_F)$ about $m+n-O(\sqrt m)$ | "can be done with a slightly different way of restriction"; no proof |
| S-Wu3 | Wu p. 23 | the result can be extended to a slightly weaker bound in terms of protocol size | "We also suspect ... we haven't fully verify it" |
| S-Wu4 | Wu p. 10 | Fact 2.20 (Wu-6), "implicit in [MS21]"; Fact 2.23 (Wu-7): a multiplexor of function bundles $MUX_{\mathcal F,\mathcal X}$ "is essentially the same as" $U_n\boxplus MUX'_n$ | stated, no proof (page image) |

### 1.5 Numbered statements without a row, by the rule of the table

- **dR.** Thm 1.10, p. 15 (informal generalized lifting: a lifted search problem
  $S\diamond\mathrm{gd}$ restricted to inputs $\mathcal X\times\mathcal Y$ of large average
  degree needs $\Omega(Q(S)\cdot t)$ bits; extracted text, run 3; its formal form is Thm
  5.1, below; arXiv v3 Thm 1.6, p. 10); Claim 2.10 (subadditive measures); Thm 2.17, Thm 2.25, Thm 2.26, Cor. 2.27
  (cited, Sect. 1.3); Facts 2.6, 2.21, 2.28 to 2.31, 2.35 to 2.38, 2.40 to 2.43; Lemma
  3.11 (existence of a live transcript of length $\lfloor\log L(mKW_f)-2\log m-2\rfloor$
  or a live leaf; p. 38, extracted text); Lemma 3.13 (cited); Lemma 3.16 and Props.
  3.18, 3.21, Claims 3.22, 3.25, Lemmas 3.23, 3.24 (sets of matrices and rows); Claim
  3.28 (average degree); Props. 4.4 to 4.6, 4.9, 4.10 (matrices, ranks); Prop. 5.6,
  5.7, Lemma 5.9 (lifting internals); Thm 6.3, Props. 6.6, 6.8, 6.11 (reductions and
  projections between non-composed problems); Fact 6.5. Numbers missing from the list
  (1.1, 1.3, 1.5, 1.8, 2.18, 2.22, 3.6, 3.10, 3.14, 3.19, 3.20, 4.2, 4.7, 4.8, 4.11,
  5.2, 5.10, 6.14) are displayed equations, by a check of the text layer.
- **dR Thm 5.1, p. 66** (= Thm 3.27, p. 53), generalized lifting, page image at 200 dpi:
  for every $\eta>0$ and $d\in\mathbb N$ there are $c\in\mathbb N$ and $\kappa>0$ such
  that for every search problem $S$ on $\{0,1\}^\ell$, every
  $\mathrm{gd}\colon\{0,1\}^t\times\{0,1\}^t\to\{0,1\}$ with $\mathrm{disc}(\mathrm{gd})
  \le2^{-\eta\cdot t}$ and $t\ge c\cdot\log\ell$, and all $\mathcal X,\mathcal Y\subseteq
  (\{0,1\}^t)^\ell$ such that for every $I\subseteq[\ell]$ both
  $\mathrm{rAvgDeg}_I(\mathcal X)$ and $\mathrm{rAvgDeg}_I(\mathcal Y)$ are at least
  $1/(d\cdot\ell^d)^{\lvert I\rvert}$: solving $S\diamond\mathrm{gd}$ on
  $\mathcal X\times\mathcal Y$ needs at least $\kappa\cdot Q(S)\cdot t$ bits. Row dR-11
  uses it with $d=4$ (p. 53).
- **Me.** Lemma 1.7, 1.8, 1.11 (informal versions or cited); Prop. 1.10, Lemma 5.7
  (prefix-thick sets); Facts 2.1, 2.2, 2.4; Props. 2.8, 2.9 ($L(\mathrm{Parity}_n)\le
  4n^2$), 2.16; Thms 2.20, 2.22, 2.33, Lemmas 2.30, 2.32, 5.6, Prop. 4.8 (cited);
  Prop. 4.9 (graph inequality problem); Lemmas 6.1, 6.2 (sets of functions, graphs).
  **Prop. 7.1, p. 45** (barrier; existence of a protocol): for every $n$, every
  sufficiently large $m\ge2n$ and every $f\colon\{0,1\}^m\to\{0,1\}$ with
  $L(f)\ge\frac{2^m}m$ there is a standard protocol $\Pi$ for $KW_f\circledast MUX_n$
  and a $0.64$-live transcript $\pi_1$ with $\chi(\mathcal G_{\pi_1})=1$. Page image.
- **MS.** **Thm 12, p. 38:5** (was row MS-8 in run 1): if Conjecture 11 is true then
  $\mathbf P\ne\mathbf{NC}^1$; proof given there ($h_t$ with $t=\log n$, input size
  $N=n^{O(1)}$, $D(h_{\log n})\ge\epsilon\log^2n-O(\log n)$), page image. Thms 24, 26,
  28, Cor. 29, Thm 30, Lemmas 31, 32, 33 (equality, non-equality, multiplexer alone);
  Lemmas 36, 37, 39, 41, 47 (nodes, rectangles, sets, protocols).
- **FMT.** Thms 3.6, 3.7, 3.12, Cors. 3.8, 3.13 (shrinkage); Lemmas 4.1, 4.3, 4.4, 4.6,
  Cor. 4.7, Props. 4.9, 4.11, Lemma 5.1, Claim 5.2, Lemmas 6.2, 6.3 (projections); Thm
  7.2, Thm 7.10, Lemma 8.5 (cited); Props. 7.4, 7.5, 7.11, Lemma 7.6, Cor. 7.12 (one
  function). **Prop. 7.5, p. 30**: $L(f)\ge\mathrm{Adv}_s^2(f)$ for every non-constant $f$.
  **Lemma 7.6, p. 30**: a $q$-hiding projection to one variable with
  $q=1/\mathrm{Adv}_s(f)$ and $f|_\pi$ non-constant. Page images. The appendices were not
  listed.
- **Wu.** Thm 2.7, Fact 2.9 (cited); Facts 2.28, 2.29 (sets, protocols; Fact 2.23 is
  row Wu-7 since run 3); Lemma 3.4
  (extraction lemma: sets of functions; not read).

## 2. Definitions the rows depend on

**2.1 Composition of functions.** dR (1.1), p. 4; Me (1), p. 3; MS Def. 1, p. 38:2; FMT
p. 32; Wu p. 3: $(f\diamond g)(x_1,\dots,x_m)=f(g(x_1),\dots,g(x_m))$, $f$ on $m$ bits,
$g$ on $n$ bits. All page images; all print $\diamond$.

**2.2 Monotone KW relation and monotone composition** (dR). Def. 2.15, p. 22: for
$\mathcal X,\mathcal Y\subseteq\{0,1\}^n$ with $\mathcal X\succ\mathcal Y$ (every
$x\in\mathcal X$, $y\in\mathcal Y$ have some $x_i>y_i$), $mKW_{\mathcal X\times\mathcal Y}$:
find $i$ with $x_i>y_i$. Def. 2.16: $mKW_f=mKW_{f^{-1}(1)\times f^{-1}(0)}$.
$mKW_f\diamond mKW_g$ (p. 32): Alice and Bob get $m\times n$ matrices $X,Y$; $a,b$ = $g$
applied to the rows; $f(a)=1$, $f(b)=0$; find $(i,j)$ with $X_{i,j}>Y_{i,j}$.
$mKW_f\circledast mKW_g$ (p. 33): also $a_i>b_i$. $mKW_f\circledast S_{\mathrm{gd}}$ (Def.
3.4, p. 34): Alice $X\in\Lambda^{m\times\ell}$, $a\in f^{-1}(1)$; Bob $Y$, $b\in
f^{-1}(0)$; find $(i,o)\in[m]\times\mathcal O$ with $a_i>b_i$ and $o\in
S_{\mathrm{gd}}(X_i,Y_i)$. Page images pp. 22, 32, 33, 34.

**2.3 Semi-monotone composition** (dR Def. 1.6, pp. 11 to 12, page images). $f\colon
\{0,1\}^m\to\{0,1\}$ non-constant, possibly non-monotone; $g\colon\{0,1\}^n\to\{0,1\}$
non-constant monotone. Inputs $X,Y\in\{0,1\}^{m\times n}$; $a,b$ = $g$ applied to the
rows; promise $f(a)=1$, $f(b)=0$. Goal: an entry $(i,j)$ with ($a_i>b_i$ and
$X_{i,j}>Y_{i,j}$) or ($a_i<b_i$ and $X_{i,j}<Y_{i,j}$) or ($a_i=b_i$ and $X_{i,j}\ne
Y_{i,j}$). $U_m\diamond mKW_g$ (p. 12): the same with the promise $a\ne b$ in place of
$f(a)=1,f(b)=0$. Def. 4.3 (pp. 55 to 56, page image p. 56): inputs from a set $\mathcal
W$; the same three options; no promise; $\bot$ allowed if $a=b$.

**2.4 Lifted search problem and reductions** (dR). Pp. 25 to 26 (page image p. 26):
for $S\subseteq\{0,1\}^\ell\times\mathcal O$ and $\mathrm{gd}\colon\Lambda\times\Lambda\to
\{0,1\}$, $S\diamond\mathrm{gd}\subseteq\Lambda^\ell\times\Lambda^\ell\times\mathcal O$,
$S\diamond\mathrm{gd}((x_1,\dots,x_\ell),(y_1,\dots,y_\ell))=S(\mathrm{gd}(x_1,y_1),\dots,
\mathrm{gd}(x_\ell,y_\ell))$. Def. 2.24, p. 27 (page image): $\mathrm{disc}(\mathrm{gd},R)=
\lvert\Pr[\mathrm{gd}(u,v)=0\text{ and }(u,v)\in R]-\Pr[\mathrm{gd}(u,v)=1\text{ and }
(u,v)\in R]\rvert$, $u,v$ independent uniform on $\Lambda$; $\mathrm{disc}(\mathrm{gd})$ the
maximum over combinatorial rectangles. Def. 2.7, pp. 19 to 20 (page image p. 20): a
reduction from $S$ to $S'$ is $R_A\colon\mathcal X\to\mathcal X'$,
$R_B\colon\mathcal Y\to\mathcal Y'$, $R_{out}\colon\mathcal O'\to\mathcal O$ such that if
$o'$ solves $S'$ on $(R_A(x),R_B(y))$ then $R_{out}(o')$ solves $S$ on $(x,y)$;
$R_{out}$ does not depend on the inputs; injective if $R_A,R_B$ are. $S_\phi$ (p. 27):
given an assignment to a CNF contradiction $\phi$, find a violated clause.

**2.5 Strong composition** (Me Def. 1.5, p. 5, page image). $f,g$ non-constant. Inputs
$X\in(f\diamond g)^{-1}(1)$, $Y\in(f\diamond g)^{-1}(0)$, $a=g(X)$, $b=g(Y)$. Goal: $(i,j)$
with both $a_i\ne b_i$ and $X_{i,j}\ne Y_{i,j}$. Me p. 5: every protocol for
$KW_f\circledast KW_g$ solves $KW_f\diamond KW_g$; "defined in passing, without a name,
by de Rezende et al.". Scout's reading: dR's $mKW_f\circledast mKW_g$ (p. 33) is the
monotone analogue.

**2.6 Multiplexor compositions.** Me Def. 3.2, p. 25 (page image): $KW_f\diamond MUX_n$:
Alice gets $g_A\colon\{0,1\}^n\to\{0,1\}$ and $X\in\{0,1\}^{m\times n}$ with
$(f\diamond g_A)(X)=1$; Bob gets $g_B$ and $Y$ with $(f\diamond g_B)(Y)=0$; find $(i,j)
\in[m]\times[n]$ with $X_{i,j}\ne Y_{i,j}$, or $\bot$ if $g_A\ne g_B$. $KW_f\circledast
MUX_n$: also $a_i\ne b_i$, $a=g_A(X)$, $b=g_B(Y)$. Remark 3.5 (p. 26): Meir 2020's
definition gives $m$ inner functions and a promise of equality. Me Def. 2.23, p. 21
(page image; credited to [EIRS91]): $MUX_n$: Alice $g_A$, $x\in g_A^{-1}(1)$; Bob $g_B$,
$y\in g_B^{-1}(0)$; find $i$ with $x_i\ne y_i$, or $\bot$ if $g_A\ne g_B$. MS Def. 7, p.
38:4 (page image): Alice $f$, $x$ with $f(x)=0$; Bob the same $g$, $y$ with $g(y)=1$;
output $i$ with $x_i\ne y_i$, or $\bot$ if $f\ne g$. Wu p. 5 (page image):
$U_m\diamond MUX_{\mathcal F}$: Alice $f\in\mathcal F$, $X\in\{0,1\}^{m\times n}$; Bob
$g\in\mathcal F$, $Y$; find $(i,j)$ with $X_{i,j}\ne Y_{i,j}$; $\bot$ allowed if $f\ne g$
or $f(X)=g(Y)$.

**2.7 Half-duplex and partially half-duplex protocols.** Me Def. 2.24, pp. 21 to 22
(after Hoover and others; page image p. 21): rounds may be classical, wasted (both
send) or silent (both receive; the bits are chosen by an adversary); a protocol is a
pair of full 4-ary trees $\Pi_A,\Pi_B$. Me Def. 2.31, p. 24 (page image), credited to
"[MS21, Lemma 32]": inputs are pairs $(g_A,x)$, $(g_B,y)$; a half-duplex protocol is
partially half-duplex if on inputs with $g_A=g_B$ all rounds are classical; $CC^{phd}$
the least complexity. MS Def. 44, p. 38:19 (page image): the same for
$U_n\boxplus MUX_n$. Wu (run 3, page images pp. 11 to 14): Def. 2.24 (pp. 11 to 12),
"half-duplex protocol with adversary": a pair of full 4-ary trees $(\Pi_A,\Pi_B)$ of the
same depth $d$, edges labelled $\mathtt{r(0)},\mathtt{r(1)},\mathtt{s(0)},\mathtt{s(1)}$;
each node's set of inputs is split by the action taken; rounds are classical, wasted
(both send) or silent (both receive; the adversary chooses a bit for each player);
$\Pi$ solves $S$ if for every input both leaves reached carry the same $z$ with
$(x,y,z)\in S$, whatever the adversary chooses; $CC^{hd}(\Pi)=d$, $CC^{hd}(S)$ the least.
"Partially half-duplex communication" (p. 14): Alice gets $(f,x)$, Bob $(g,y)$; "when
$f=g$, the protocol is only allowed to perform classical rounds"; $CC^{phd}$ the
complexity in that model. Scout's remark, unaudited: the restriction is worded as in
MS Def. 44 and Me Def. 2.31; whether the three models agree in every detail was not
determined. Wu's footnote 1 (p. 22) disputes a step of a proof in [MS21] (row Wu-3),
not the definition.

**2.8 XOR-composition** (MS). Def. 10, p. 38:4 (page image): for $k\mid n$, $f\colon
\{0,1\}^n\to\{0,1\}$, $g\colon\{0,1\}^k\to\{0,1\}^k$, $(f\boxplus_m g)(x_{1,1},\dots,
x_{n/k,m})=f(g(x_{1,1})\oplus\dots\oplus g(x_{1,m}),\dots,g(x_{n/k,1})\oplus\dots\oplus
g(x_{n/k,m}))$, $\oplus$ bit-wise. Def. 13 ($k=n$, p. 38:5), Def. 18 ($m=2$, p. 38:7):
$(f\boxplus g)(x,y)=f(g(x)\oplus g(y))$. Def. 19 (p. 38:7): $KW_g$ for
$g\colon\{0,1\}^n\to\{0,1\}^k$: find $x_i\ne y_i$; $\bot$ allowed if $g(x)=g(y)$. Def. 20
(p. 38:7): $U_n\boxplus KW_g$: Alice $x_a,y_a$, Bob $x_b,y_b$; find $i\in[2n]$ with
$(x_a\circ y_a)_i\ne(x_b\circ y_b)_i$; $\bot$ allowed if $g(x_a)\oplus g(y_a)=g(x_b)
\oplus g(y_b)$. Def. 22 (p. 38:8): $U_n\boxplus MUX_n$, with $g_a,g_b$ in the inputs and
$\bot$ also if $g_a\ne g_b$. Def. 34 (p. 38:14): $U_n\boxplus MUX'_n$, with
$x_a\oplus g_a(y_a)=x_b\oplus g_b(y_b)$ in place of $g_a(x_a)\oplus g_a(y_a)=\dots$.
All page images.

**2.9 Universal relation and its block composition with a function.** dR p. 6 and MS
Def. 5, p. 38:3 (page image): as in K-03a 2.3; MS: $U_n=\{(x,y,i)\mid x,y\in\{0,1\}^n,
i\in[n],x_i\ne y_i\}\cup\{(x,x,\bot)\mid x\in\{0,1\}^n\}$. MS Def. 48, p. 38:23 and Wu
p. 4 (page images): $U_n\diamond g_m$ (MS) and $U_m\diamond KW_f$ (Wu): matrices; find a
differing entry; $\bot$ allowed if $g(A[i])=g(B[i])$ for every row (MS) or if
$f(X)=f(Y)$ (Wu).

**2.10 Soft-adversary and Khrapchenko bounds** (FMT). Def. 7.3, p. 30 (page image):
$\mathrm{Adv}_s(f)$ is the maximum over distributions $(\mathbf a,\mathbf b)$ on
$f^{-1}(1)\times f^{-1}(0)$ of
$\sqrt{\min_{a\in\mathrm{supp}(\mathbf a),i\in[n]}\frac1{\Pr[\mathbf a_i\ne\mathbf b_i\mid
\mathbf a=a]}\cdot\min_{b\in\mathrm{supp}(\mathbf b),i\in[n]}\frac1{\Pr[\mathbf a_i\ne
\mathbf b_i\mid\mathbf b=b]}}$ (arXiv v1, v2: without the square root; Sect. 0.4). Def.
7.9, p. 32 (page image): $\mathrm{Khr}(f)=\max_{A\subseteq f^{-1}(1),B\subseteq f^{-1}(0)}
\frac{\lvert E(A,B)\rvert^2}{\lvert A\rvert\cdot\lvert B\rvert}$, $E(A,B)$ the pairs at
Hamming distance one. All logarithms base 2 (p. 6).

**2.11 Protocol size** (dR Def. 2.5, p. 19; Me Def. 2.13, p. 19): number of leaves;
$L(S)$ the least size of a protocol solving $S$. dR Fact 2.6 (cited, Kushilevitz,
Nisan): $\log L(S)\le CC(S)\le4\log L(S)$. Extracted text.

**2.12 Function bundles** (Wu Def. 2.19, p. 10, page image). An $(m,n)$ function bundle
$F=(F_1,\dots,F_m)$, $F_i\colon\{0,1\}^n\to\{0,1\}$; $F(X)=(F_1(X_1),\dots,F_m(X_m))$;
$KW_F$: matrices $X,Y$ with the promise $F(X)\ne F(Y)$; find $X_{i,j}\ne Y_{i,j}$.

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
  work in harmony". p. 38:6: the case $k<n$. The open question of GMWW for
  $U\diamond KW_g$ for every $g$ (abstract, p. 38:1; pp. 38:7 to 38:8), "partially"
  answered (p. 38:7). Not settled.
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
- **MS**: not found. MS-2, MS-5, MS-6, MS-7, MS-11, MS-12 give **some** $g$ or $f$
  (existence; MS-5 and MS-7 have no printed proof, Sect. 1.2; the scout doubts the
  printed derivation of MS-2). Thm 12 (Sect. 1.5) uses an iterated XOR-composition, conditional on
  Conjecture 11. MS-1 has the fixed inner multiplexer function $M_n$.
- **FMT**: not found as a stated case. FMT-1 holds for every non-constant $g$, with the
  bound in terms of $\mathrm{Adv}_s^2(g)$. Scout's remark: the source states nothing for
  a random $g$ or a composed $g$; it bounds $\mathrm{Adv}_s(f)\le n$ in general (Remark
  7.8, p. 31, extracted text), and Me p. 6 reports that the functions with tight soft
  adversary bound are "relatively easy to compute ($D(g)\le2\log n$)" (as Me reports).
- **Wu**: **found, with outer the universal relation.** Wu Thm 4.2, p. 23 (= Thm 1.5,
  p. 4): for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, a randomly chosen
  $f\colon\{0,1\}^n\to\{0,1\}$ satisfies $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$ with
  probability $1-o(1)$ (Thm 1.5 does not name the distribution; Thm 4.2 counts at least
  $2^{2^n}(1-2^{-2^{(1-\epsilon)n}})$ such $f$; reading it as uniform is the scout's). The
  inner function is random; the outer object is $U_m$, not a function. No bound with an
  outer function and a random inner function was found in Wu. Wu p. 23 claims, without
  proof, that Dinur, Meir's Conjecture 9.4 holds with high probability for random
  $f,\mathcal X$ (S-Wu1).

**What these sources state on N9, second paragraph** (recorded, not argued). The seed
says that no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ is known in which $g$ is
a random function or a composition. In the five papers read here: no theorem with an
outer function $h$ and an inner random or composed function was found. The nearest
statements are Wu-4 (outer $U_m$, inner random $f$, $m+n-O(\sqrt m)$), Me-1 (outer every
$f$, inner some $g$, strong composition only), and the beliefs S-Me2, S-Me3. MS Thm 12
shows that an iterated XOR-composition bound (Conjecture 11) would give
$\mathbf P\ne\mathbf{NC}^1$; it proves no such bound.

## 5. Seed check

Rule of this section: each sentence of a seed gets exactly one verdict. Where one
verdict cannot cover a sentence, the sentence is split into numbered parts, the split
is stated, and each part gets exactly one verdict; the unsplit sentence then gets none.
The extra verdict "not checked here: belongs to K-03a" is used for what rests on the
sources of the first half. By the chair's ruling, a statement printed only in an
abstract, or only in an earlier version, gets "not found" for the version read, with
the place where it is printed.

### 5.1 `e2/STATE.md` N6, second bullet (three sentences)

Sentence 1: "Composition is proved for every outer function and few inner functions
(abstract of de Rezende and others 2024)." — **confirmed** as what the source says:
dR abstract, journal p. 1: "these works proved the KRW conjecture for every outer
function f, but only for few inner functions g"; the body says the same, p. 4 ("known to
hold for every outer function $f$, but only when combined with two specific choices of
the inner function $g$"). It is the paper's report of other work (Sect. 1.3), not a
theorem of dR.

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
- Part 3.2, "that is forced to behave like a direct sum" — **not found** in the body of
  arXiv v5. The words are printed only in the abstract (v5, p. 1: "the same as
  $f\diamond g$ except that it is forced to behave like a direct-sum problem"). The body
  names the direct-sum question as the second of two obstacles (p. 4) and defines strong
  composition by the condition that the output lie in a row with $a_i\ne b_i$ (Def. 1.5,
  p. 5).

### 5.2 `e2/STATE.md` N5, status line

"the abstracts of de Rezende and others 2024 and of Meir 2025 restate it". Split into
two parts; the unsplit clause gets no verdict.

- Part 1, de Rezende and others 2024 — **corrected.** The journal abstract (p. 1) says
  that Karchmer et al. "suggested to approach this problem by proving that depth
  complexity behaves 'as expected' with respect to the composition of functions
  $f\diamond g$", and that its validity "would imply that $P\not\subseteq NC^1$". It
  does not say that the depths add. The statement $D(f\diamond g)\approx D(f)+D(g)$ is
  Conj. 1.2, p. 4.
- Part 2, Meir 2025 — **confirmed** for arXiv v5 (abstract, p. 1): Karchmer, Raz,
  Wigderson suggested "proving that the depth complexity of a composition of functions
  $f\diamond g$ is roughly the sum of the depth complexities of $f$ and $g$", with the
  implication $P\not\subseteq NC^1$. The body states it as Conj. 1.1, p. 3. The journal
  abstract is not open and was not read.

### 5.3 `e2/STATE.md` N9, second paragraph

Recorded under Section 4 (end), as the dispatch asks; not argued, and no verdict is
given there.

## 6. Abstract against full text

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
  \to\{0,1\}^n$ (Thm 21; its printed derivation is doubted by the scout, row MS-2) and
  for a block composition with an $f$ built from $g$ (Thm 49, through Thm 51, row MS-7);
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

## 7. Not verified

- The constants hidden in $\Omega$, $O$, $o$ and $\omega$ in every row: not stated in the
  sources unless given above.
- MS-1: rests on a bound of Koroth, Meir whose proof K-03a found deferred; and the
  printed loss $O(\log^*n)$ does not follow from the two printed steps of the proof
  (scout's remark; the report and revision 1 state $O(\log n)$). Not resolved.
- MS-5: the statement without an error term for small $n$ (scout's remark).
- MS-2: the printed derivation ("Together with Lemma 42") does not give Thm 21; Lemma 45
  does (scout's doubt, run 3). The doubt carries to MS-7, proved by reference to the
  proof of Thm 21. The report and revision 1 print the same step with Lemma 38.
- dR-4, dR-5, dR-6: "$=$" with an $\Omega$ term read as a lower bound (scout's reading).
- The semi-monotone parts of dR-4 and dR-5 rest on one-sentence steps and on "proved
  similarly".
- Proofs not read in full: dR Sects. 3.2 to 3.4, 4.1 to 4.3, 5; Me Sects. 4.2, 5, 6;
  MS pp. 38:9 to 38:16, 38:20 to 38:21; Wu Lemma 3.2 proof beyond p. 15, Lemma 3.4;
  FMT Sects. 3 to 6.
- A search display (not a read) attributed to Chukhin, Kulikov, Mihajlin (arXiv
  2410.10189) the sentence that Wu extended MS "to a wider range of functions (though
  still not with the majority of them)". Not read here; it disagrees with Wu's title and
  Thm 4.2. Recorded for a later run; no verdict.
- Journal and conference texts not opened: Meir 2025 (SICOMP, closed); the FOCS 2020
  text of dR; the FOCS 2023 text of Me. Differences from the versions read: not
  determined. The ECCC versions of dR and Me were compared in run 3 by text layer only,
  for the row statements named in Sects. 0.1 and 0.2.
- Earlier versions compared by text layer only (Sect. 0), except where page images are
  named.

**Read depth per paper** (sections read; all else unread):

- **dR, journal text**: abstract and contents (pp. 1 to 3); Sect. 1 in full (pp. 3 to
  17); Sect. 2.1 (pp. 18 to 20), Sect. 2.3 (pp. 21 to 22), Defs. 2.19, 2.20, 2.23, Sect.
  2.7 to Cor. 2.27 (pp. 23 to 28); Sect. 3 opening, 3.1 (pp. 32 to 34); Def. 3.7, Thm
  3.8, Remark 3.9, the start of Sect. 3.2.2 (p. 37); Lemma 3.11 statement (p. 38); p.
  39 (Cor. 3.12); Lemma 3.13 statement (p. 40); Def. 3.15 (p. 42, run 3); p. 43 (Lemmas
  3.16, 3.17); p. 52 (Prop.
  3.26 and proof); Thm 3.27 and the end of Sect. 3 (pp. 53 to 54); Sect. 4 opening to
  Prop. 4.4 (pp. 54 to 56); Thm 5.1 (p. 66); Sect. 6.2 to 6.4 with Thms 6.7, 6.10, 6.13,
  6.15 and their proofs (pp. 80 to 89); Sect. 7 (pp. 89 to 90).
  Page images (run 1, 110 dpi): pp. 4, 12, 13, 32, 54, 81, 85, 88, 89. Page images (run
  2, 100 to 200 dpi): pp. 11, 20, 22, 26, 27, 33, 34, 37, 39, 43, 52, 56, 66, 82, 83, 86,
  87. Page images (run 3, 110 dpi): pp. 42, 82, 86. Extracted text only: pp. 5 to 10, 14
  to 19, 21, 23 to 25, 28, 38, 40, 53, 55, 80, 90.
- **dR, arXiv v1, v2**: statements of the rows, text layers; v1 Thm A.13 on a page
  image (p. 53, run 3). **arXiv v3**: statements of the rows on page images (run 3;
  pages in Sect. 0.1); definitions numbered by text layer.
- **Me, arXiv v5**: abstract, Sect. 1 to the start of 1.2.3 (pp. 1 to 8), Remarks 1.9,
  1.13 (pp. 9, 12); Defs. 2.5 to 2.7, Prop. 2.9 (p. 17); Thm 2.20 (p. 20); the end of
  p. 20, Def. 2.23, Sect. 2.4 opening and Def. 2.24 (pp. 20 to 22); Lemma 2.30 to Thm
  2.33 (pp. 23 to 24); Sect. 3 to the start of 3.3 (pp. 24 to 27) and the end of 3.3
  (p. 28); Sect. 4 opening, Defs. 4.1, 4.3, Lemmas 4.2, 4.4, Examples 4.5, 4.6 (p. 29);
  p. 31 (Prop. 4.10 and the start of its proof); Sect. 7 opening, Prop. 7.1, Remark 7.2
  (p. 45). Page images: pp. 5, 24, 45 (run 1); 21, 25, 26, 29, 31 (run 2). Extracted text
  only: pp. 1 to 4, 6 to 9, 12, 17, 19, 20, 22, 23, 27, 28.
- **Me, arXiv v1 to v4**: statements of the rows, text layers.
- **MS, LIPIcs**: pp. 38:1 to 38:8 in full; p. 38:14 (Thm 23 restated, Def. 34, Lemmas
  35 to 37); Thm 40 and its proof, Lemmas 41, 42, Thm 43 (pp. 38:17 to 38:18); p. 38:19
  (Def. 44, Lemmas 45 to 47, Thm 21 restated); Sect. 5 and open questions (pp. 38:21 to
  38:22); references 13 to 18; App. A and App. B in full (pp. 38:23 to 38:24). Page
  images: pp. 38:2, 38:4 to 38:8, 38:18, 38:23, 38:24 (run 1); 38:3, 38:14, 38:17, 38:19
  (run 2). Extracted text only: pp. 38:1, 38:21, 38:22.
- **MS, ECCC report and revision 1**: every page by text layer, diffed against each
  other; the statements of Sect. 0.3 on page images (run 3): report pp. 4 to 7, 12,
  13, 15 to 17; revision 1 pp. 4 to 7, 12, 16, 17. Proofs not read beyond the pages
  named. **Revision 2**: the statements of Sect. 0.3 by text layer; page images pp. 4,
  6, 14, 19 (run 3).
- **FMT, journal**: abstract (p. 1, extracted text); Sect. 1.1.1 to 1.4 and Def. 2.1
  (pp. 3 to 6); Sect. 3.3.2 to 3.3.3 (p. 14); Sect. 7.1 from Def. 7.3 to Lemma 7.6 (p.
  30); Sect. 7.2 (p. 32); Sect. 8 in full (pp. 32 to 37; p. 36 extracted text). Page
  images: pp. 3, 4, 5, 30, 32, 33, 34, 37 (run 1); 6, 14, 35 (run 2).
- **FMT, arXiv v1, v2, ITCS**: statements of the rows, text layers. **arXiv v3**: bitmap
  comparison and page images pp. 32, 34, 37.
- **Wu, revision 1**: abstract (p. 1); Sect. 1 to "Our approach" (pp. 3 to 5); p. 10
  (Defs. 2.19 to 2.22, Facts 2.20, 2.23); Sect. 2.3 with Def. 2.24 and the partially
  half-duplex model (pp. 11 to 14; page images, run 3); p. 15 (Def. 3.1, Lemma 3.2); Thms 3.5, 3.6
  with proofs (pp. 21 to 22); Sect. 4 in full (pp. 22 to 23); Sect. 5 (pp. 23 to 24).
  Page images: pp. 4, 5, 21, 22, 23 (run 1); 3, 10, 15, 21 at 200 dpi (run 2).
  Extracted text only: pp. 1, 9, 24.
- **Wu, original report**: title page and the statements of Lemma 3.2, Thms 3.5, 3.6,
  Lemma 4.1, Thm 4.2, text layer only.

## 8. The form of the conjecture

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
  Wigderson [10]. Conj. 4, p. 38:3: KW form (page image). Conj. 11 (XOR-KRW, own), p.
  38:5: there are $m$ and $\epsilon>0$ such that for all $n,k$ with $k\mid n$ and every
  non-constant $f\colon\{0,1\}^n\to\{0,1\}$ there is $g\colon\{0,1\}^k\to\{0,1\}^k$ with
  $D(f\boxplus_m g)\ge D(f)+\epsilon k$. Conj. 14 (weak XOR-KRW), p. 38:6: as printed,
  "for any non-constant functions $f\colon\{0,1\}^n\to\{0,1\}$ and $g\colon\{0,1\}^n\to
  \{0,1\}^n$", $D(f\boxplus_m g)\ge D(f)+\epsilon n$ (scout's remark: here $g$ is
  universally quantified, in Conj. 11 and Conj. 15 existentially; the same wording in
  revision 2; the report and revision 1 quantify $g$ existentially, Sect. 0.3). Conj. 15,
  p. 38:6 (page image, run 3): there are $m$ and $\epsilon>0$ such that for all $n$ and
  every non-constant $f$ there is $g$ with $L(f\boxplus_m g)\ge2^{\epsilon n}\cdot L(f)$
  (the report and revision 1 put "for all $n$" first and choose $m$ after $f$, Sect.
  0.3).
- **FMT** p. 3 (page image): formula-size form: "the formula size of the resulting
  function, $f\diamond g$, is (roughly) the product of the formula sizes of $f$ and
  $g$"; credited to Karchmer, Raz, Wigderson [31]; footnote 1: "the original KRW
  conjecture [31] concerns depth complexity", the formula variant "was posed in [19]" =
  Gavinsky, Meir, Weinstein, Wigderson. p. 33: $L(f\diamond g)\gtrsim L(f)\cdot L(g)$.
- **Wu** Conj. 1.1, p. 3 (page image): $D(f\diamond g)\approx D(f)+D(g)$, credited to
  [KRW95]; Conj. 1.2: KW form. Conj. 1.3, p. 4: $CC(U_m\diamond KW_f)\approx
  m+CC(KW_f)$, credited to [GMWW17, DM18]. Conj. 1.4, p. 4: "with $m,n$ in proper
  range", $CC(U_m\diamond KW_f)=m+CC(KW_f)-o(\min\{m,CC(KW_f)\})$; the source names no
  author for it and introduces it with "following conjecture should not be too
  ambitious" (scout's reading: Wu's own).
