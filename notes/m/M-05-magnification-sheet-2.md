# M-05. Magnification sheet II: McKay, Murray, Williams 2019; Chen, Jin, Williams 2019 and 2020

Scout runs of 8 Dec 2026 (run 1) and 9 Dec 2026 (run 2, after the audit of run 1,
`ledger/2026-12-08-M-05-auditor-1.md`). Status claimed: sourced, with the read depth per
item in Section 15. Everything marked "scout's remark" or "scout's reading" is a reading
of a scout of this issue and is unaudited. What a paper says of other papers is marked
"as the paper reports" and is not sourced here.

Abbreviations used only in this sheet: **MMW19** for McKay, Murray, Williams 2019;
**CJW19** for Chen, Jin, Williams 2019; **CJW20** for Chen, Jin, Williams 2020.

Versions read (Section 0). MMW19: the author copy in ACM format (no later open version
found). CJW19: the published FOCS 2019 text, openly served by the IEEE Computer Society.
CJW20: the published STOC 2020 text, openly served by MIT DSpace (handle
1721.1/137205.3). Run 1 read the ECCC reports of CJW19 and CJW20. Run 2 moved every
statement, number and page of CJW19 and CJW20 to the published texts. A statement that
the published CJW20 text does not print is kept, read in ECCC TR20-065, and marked
"ECCC only".

Page conventions.

- CJW20: "p. k" is the printed page of the STOC 2020 text (pp. 1335-1348). In the DSpace
  file the PDF page is $k-1333$ (PDF p. 1 is an MIT cover page). "ECCC p. k" is the
  printed page of ECCC TR20-065, whose PDF page is $k+1$.
- CJW19: "p. k" is the printed page of the FOCS 2019 text (pp. 1240-1255). The PDF page
  is $k-1239$. "ECCC p. k" is the printed page of ECCC TR19-118; it equals the PDF page.
- MMW19: the author copy has no printed page numbers. "p. k" is PDF page $k$ of the author
  copy (11 pages). In the DSpace file it is PDF page $k+1$.

Theorem numbers: CJW19 numbers are those of FOCS (Theorem I.1, Theorem III.4, Lemma V.1,
...); CJW20 numbers are those of STOC. Section 0.4 maps the ECCC numbers and pages of
run 1 to them. Citation labels: CJW19 and CJW20 cite by number in the published texts;
this sheet writes the number and, once per place, the author-year label of the ECCC
version (map in Section 0.4).

Order of the sheet: identification and versions (Section 0); CJW20, the priority paper
(Sections 1 to 4); MMW19 (Sections 5 to 7); CJW19 (Sections 8 to 10); barriers
(Section 11); improvements and supersessions (Section 12); seed check (Section 13);
abstract against full text (Section 14); read depth (Section 15); not verified
(Section 16).

## 0. Identification and versions

### 0.1 MMW19

| Identifier | Resolves to | Check |
| --- | --- | --- |
| doi 10.1145/3313276.3316396 | Crossref: "Weak lower bounds on resource-bounded compression imply strong separations of complexity classes", Dylan M. McKay, Cody D. Murray, R. Ryan Williams; Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing (STOC '19); issued 23 Jun 2019; pp. 1215-1225 (resolved again in run 2). The DOI redirects to dl.acm.org, which returned HTTP 403 to my client in run 1 and in run 2 | title, first author, year match |

Versions found.

| Version | Date | Date in file metadata | Open copy | Opened |
| --- | --- | --- | --- | --- |
| STOC 2019, ACM, pp. 1215-1225, the published text | 23 Jun 2019 | not opened | no (ACM DL refused my client, runs 1 and 2; no open publisher copy found) | no |
| Author copy on R. Williams's MIT page, `people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf`, 11 pp., ACM two-column format with the DOI, the STOC '19 running head and the ACM copyright block on p. 1 | 2019 | CreationDate 2019-04-25 14:25:15Z | yes | yes; **read** |
| MIT DSpace, handle 1721.1/137518; record says "Author's final manuscript"; the bitstream is named `MCSP-MKTP-stoc19.pdf`, 829526 bytes, labelled "Accepted version". Served with an MIT cover page, 12 pp. | record of 2021 (SWORD entry dated 12 Apr 2021; available 5 Nov 2021) | CreationDate and ModDate not found in the served file by a text search | yes | yes; compared |
| ECCC, arXiv | none found (arXiv API title search; no dedicated ECCC search was made; the reference lists of CJW19 and CJW20 cite only the STOC version) | | | |
| Journal version | none found (Crossref title and bibliographic search, runs 1 and 2) | | | |

Version read: the author copy. It is in the ACM format of the published text and carries
its DOI (p. 1, image). Whether its text differs from the published text: not determined
(the published text was not opened).

Difference seen in both files: none. The MD5 listed on the DSpace record for its
bitstream (`d015276d...`) equals the MD5 of the author copy saved here (run 2). The served
DSpace file carries a cover page; its extracted text after the cover page is identical to
that of the author copy (run 1, a diff was empty). The DSpace item has no versions (its
version endpoint returned no content, run 2).

Related but not a version: D. McKay's MIT thesis of 2020, "Intermediate lower bounds and
their relationship with complexity theory" (DSpace 1721.1/129299), seen as a search
result only; not opened.

### 0.2 CJW19

| Identifier | Resolves to | Check |
| --- | --- | --- |
| doi 10.1109/FOCS.2019.00077 | Crossref: "Hardness Magnification for all Sparse NP Languages", Lijie Chen, Ce Jin, R. Ryan Williams; 2019 IEEE 60th Annual Symposium on Foundations of Computer Science (FOCS); issued Nov 2019; pp. 1240-1255 (resolved again in run 2). The DOI redirects to IEEE Xplore document 8948681 | title, first author, year match |
| ECCC TR19-118 | ECCC landing page: "Hardness Magnification for all Sparse NP Languages", Lijie Chen, Ce Jin, Ryan Williams; received 5 Sep 2019 19:02; "Publication" 15 Sep 2019 17:51. No revision listed (checked again in run 2) | title, first author, year match |

Versions found.

| Version | Date | Date in file metadata | Open copy | Opened |
| --- | --- | --- | --- | --- |
| ECCC TR19-118, 26 pp.; title page dated "September 5, 2019" | 15 Sep 2019 (publication on ECCC) | CreationDate 2019-09-15 17:51:41 +03'00' | yes | yes; read in run 1; compared in run 2 |
| FOCS 2019, IEEE, pp. 1240-1255, 16 pp.; page 1240: "2019 IEEE 60th Annual Symposium on Foundations of Computer Science (FOCS)", "2575-8454/19/\$31.00 ©2019 IEEE", "DOI 10.1109/FOCS.2019.00077", printed page 1240 (image) | Nov 2019 | CreationDate and ModDate 2019-11-06 18:04:46Z; Producer "OpenPDF 1.0.0-SNAPSHOT" | yes: served by the IEEE Computer Society at `https://conferences.computer.org/focs/2019/pdfs/FOCS2019-7pBwCpNH4Mz2L4MJWVl6Xp/5ScL7GgiEnHPjewpfISl0N/B38JapkkBgqolhJJCWLrC.pdf` (HTTP 200, application/pdf, 358578 bytes, 9 Dec 2026). Run 1 wrote "no (IEEE paywall)"; that was wrong | yes; **read** (run 2) |
| MIT DSpace, handle 1721.1/137492, "Author's final manuscript"; the bitstream is named `TR19-118.pdf`, 878442 bytes, labelled "Accepted version" | record available 5 Nov 2021 | not opened | listed on the record | not downloaded. The MD5 on the record (`b02e9c41...`) equals the MD5 of the ECCC file saved here: it is the ECCC file (run 2). The item has no versions |
| arXiv | none found (arXiv API title search) | | | |
| Journal version | none found (Crossref title and bibliographic search, runs 1 and 2) | | | |

Version read: the FOCS 2019 text, the latest version with an open copy.

Differences between ECCC TR19-118 and FOCS 2019, each seen in both files.

- Numbering. FOCS numbers sections by Roman numerals and statements by section
  (Theorem I.1, Definition II.1, Theorem III.4, Lemma V.1). ECCC numbers them 1.1, 2.1,
  3.4, 5.1. Map in Section 0.4.
- Citations. FOCS cites by number, ECCC by author and year. Map of the labels used here in
  Section 0.4.
- Appendices. ECCC has Appendix A (Theorem 1.3, ECCC p. 24) and Appendix B (Theorem 1.5,
  ECCC p. 25). FOCS has one appendix headed "APPENDIX" that holds both proofs (pp.
  1254-1255, text). FOCS p. 1242 (image) refers to "Appendix A" twice: for the
  time-hierarchy argument behind Theorem I.3 and for the proof of Theorem I.5.
- Statements. Every statement and definition used in Sections 8 to 10 reads the same in
  both, in words and in formulas, as far as compared: FOCS on page images pp. 1240-1245,
  1247, 1248, 1251; FOCS text pp. 1249, 1250, 1252, 1254. No difference of content was
  seen. Proofs, Section II.B-C beyond the statements named, and the reference list beyond
  the entries named were not compared.

### 0.3 CJW20

| Identifier | Resolves to | Check |
| --- | --- | --- |
| doi 10.1145/3357713.3384283 | Crossref: "Sharp threshold results for computational complexity", Lijie Chen, Ce Jin, R. Ryan Williams; Proceedings of the 52nd Annual ACM SIGACT Symposium on Theory of Computing (STOC '20); issued 22 Jun 2020; pp. 1335-1348 (resolved again in run 2). The DOI redirects to dl.acm.org, which returned HTTP 403 to my client in runs 1 and 2 | title, first author, year match |
| ECCC TR20-065 | ECCC landing page: "Sharp Threshold Results for Computational Complexity", Lijie Chen, Ce Jin, Ryan Williams; received 2 May 2020 05:45; "Publication" 2 May 2020 14:43. No revision listed (checked again in run 2) | title, first author, year match |

Versions found.

| Version | Date | Date in file metadata | Open copy | Opened |
| --- | --- | --- | --- | --- |
| ECCC TR20-065, 32 PDF pages (title page, pp. 1-26 of text and references, appendix) | 2 May 2020 | CreationDate 2020-05-02 14:43:17 +03'00' | yes | yes; read in run 1; still the source for the parts marked "ECCC only" |
| STOC 2020, ACM, pp. 1335-1348, 14 pp. | 22 Jun 2020 | the served DSpace file: not found by a text search | at ACM: no (HTTP 403, runs 1 and 2). Open at MIT DSpace, next rows | see the row of handle .3 |
| MIT DSpace, handle 1721.1/137205 (version 1) and 1721.1/137205.2; both say "Author's final manuscript". Version 1: bitstream `TR20-065-1.pdf`, 968627 bytes, labelled "Accepted version"; served with an MIT cover page, 33 pp. | record of 2021 (SWORD entry dated 5 Apr 2021; available 3 Nov 2021; version .2 also 16 Sep 2022) | not determined | yes | version 1 compared in run 1 (same text as ECCC). Version .2: bitstreams not listed by me |
| MIT DSpace, handle 1721.1/137205.3, the latest version of the record. Fields: Version "Final published version"; citation "Proceedings of the Annual ACM Symposium on Theory of Computing"; rights "Article is made available in accordance with the publisher's policy ..."; isversionof doi 10.1145/3357713.3384283. ORIGINAL bitstream `3357713.3384283.pdf`, 1087719 bytes, MD5 `5232f397...`. The content endpoint redirects to the repository's storage and serves a copy with an MIT cover page: 15 PDF pages, 1007894 bytes, MD5 `bc67120c...`, equal to the record's CITED_DOCUMENT bitstream | available 22 Nov 2022 | not found by a text search | yes (HTTP 200 after the redirect, 9 Dec 2026). The audit of run 1 got HTTP 403 from the same endpoint; I followed the redirect that the endpoint returns | yes; **read** (run 2) |
| arXiv | none found (arXiv API title search) | | | |
| Journal version | none found (Crossref title and bibliographic search, runs 1 and 2) | | | |

Version read: the STOC 2020 text from DSpace 1721.1/137205.3. Its cover page says
"Version: Final published version" (text). Its page 1335 (image) carries the
ACM reference format with the DOI, "STOC '20, June 22-26, 2020, Chicago, IL, USA" and the
ACM copyright block.

Differences between ECCC TR20-065 and STOC 2020, each seen in both files.

- Length and proofs. STOC has 14 pages, ECCC 26 pages of text and an appendix. STOC defers
  four proofs to "the full version of this paper": Theorem 4.1 (p. 1343, text),
  Theorem 4.4 (p. 1345, image), Theorem 5.3 (p. 1346, image), Lemma 6.1 (p. 1346, image).
  STOC does not say where the full version is. ECCC prints proofs of Theorem 4.4 (ECCC
  p. 18) and of its Theorem 5.5, which is STOC Theorem 5.3 (ECCC p. 22). Scout's reading:
  ECCC is a full version; neither file says so. ECCC Appendix A (the proof of Theorem 4.1)
  has no counterpart in STOC.
- Restatements. ECCC restates Theorems 1.3, 1.4 and 1.11 before their proofs (ECCC pp. 20,
  21 and 17). STOC does not restate them; it gives "Proof Sketch of Theorem 1.3", "... 1.4"
  (p. 1345, image) and "... 1.11" (p. 1344, image).
- Renumbering. ECCC Theorem 5.5 is STOC Theorem 5.3 (same statement; ECCC p. 22, image in
  run 1; STOC p. 1346, image). ECCC's own Theorem 5.3, the local PRG of [CKLM19] used in
  the proof of Theorem 5.5 (ECCC p. 21, text), is not stated in STOC; STOC p. 1346
  (image) only names "the Local PRG against formulas [23]". The tools of Section 2.3 are numbered differently (ECCC
  Definitions 2.6, 2.7, 2.10 and Theorems 2.5, 2.8, 2.9 against STOC Definitions 2.5, 2.6
  and Theorems 2.3, 2.4); none is used in this sheet.
- Absent from STOC (each searched in the STOC text and, where marked, seen on the STOC page
  image where it would stand):
  - ECCC footnote 6 to Definition 1.8, "Our definition is a little non-standard" (ECCC
    p. 4). STOC p. 1337 (image) prints Definition 1.8 without it.
  - The ECCC sentence "We remark that when $p(n)\le O(\log n)$, MKtP$[p(n)]\in\mathsf P$"
    (ECCC p. 10). STOC p. 1341 (image) goes from Definition 2.2 to the gap problems
    without it. Both versions have footnote 3 (STOC p. 1336, image): deciding
    $\mathrm{Kt}(x)\le c\log n$ takes $\mathrm{poly}(n)$ time.
  - ECCC Remark 4.5 (ECCC p. 19): the construction gives a two-sided black-box
    non-adaptive QD algorithm. STOC p. 1345 (image) has Theorem 4.4 and a deferred proof.
  - ECCC Remark 5.4 (ECCC p. 22) on the assumption $s\ge n$ of [CKLM19].
  - ECCC Section 7, "open problems" (ECCC p. 26), with its footnote 9 and its sentences on
    diagonalization, algebrization, natural proofs and the locality barrier. STOC p. 1347
    (image) goes from Proposition 6.2 to the references.
- Citations by number in STOC, by author and year in ECCC (map in Section 0.4).
- Statements. Every other statement and definition used in Sections 1 to 4 reads the same
  in both, in words and in formulas, as far as compared on the STOC page images pp.
  1335-1341 and 1344-1347. The STOC proofs of Section 3 (pp. 1342-1343) were not compared.

### 0.4 Maps from the ECCC numbers and pages of run 1

CJW19, ECCC TR19-118 to FOCS 2019.

| ECCC (run 1) | FOCS (run 2) | FOCS page |
| --- | --- | --- |
| Section 1.1, notation (p. 3) and comparisons (pp. 4-7) | Section I.A | 1241-1243 |
| Theorem 1.1 (pp. 3-4; restated p. 14) | Theorem I.1 | 1241-1242; restated 1248 |
| Theorem 1.2 (p. 4; restated p. 15) | Theorem I.2 | 1242; restated 1249 |
| Theorem 1.3 (p. 4; Appendix A, p. 24) | Theorem I.3 | 1242; Appendix, 1254 |
| Theorem 1.4 (p. 4; restated p. 16) | Theorem I.4 | 1242; restated 1249 |
| Theorem 1.5 (p. 5; Appendix B, p. 25) | Theorem I.5 | 1242; Appendix, 1254-1255 |
| Theorem 1.6 and Remark 1.7 (p. 5; restated p. 17) | Theorem I.6 and Remark I.7 | 1242; restated 1250 |
| Theorem 1.8 (p. 6; restated p. 20) | Theorem I.8 | 1243; restated 1252 |
| Theorem 1.9 (p. 6; restated p. 16) | Theorem I.9 | 1243; restated 1250 |
| Theorem 1.10 (p. 6; restated p. 17) | Theorem I.10 | 1243; restated 1250 |
| Definitions 2.1, 2.2 (p. 9) | Definitions II.1, II.2 | 1245 |
| Theorem 3.4 (p. 12); Corollary 3.5, Theorem 3.6 (p. 13) | Theorem III.4; Corollary III.5, Theorem III.6 | 1247; 1248 |
| Lemmas 5.1 and 5.2 (pp. 18-19) | Lemmas V.1 and V.2 | 1251 |
| Section 6, open problems (pp. 20-21) | Section VI | 1252 |

CJW19 citation labels used here: [1] = [OS18], [2] = [OPS19], [3] = [MMW19], [10] =
[HS17], [11]-[14] = [Hås98], [Tal14], [DM18], [Bog18], [15] = [Tal16], [16], [17] =
[RR97], [NR04], [18] = [Juk12], [19] = [Neč66], [20] = [IPS97], [21] = [CMMW19], [22] =
[FGHK16], [23] = [HS65] (FOCS reference list, text).

CJW20, ECCC TR20-065 to STOC 2020. Statement numbers are the same unless marked.

| ECCC (run 1) | STOC (run 2) | STOC page |
| --- | --- | --- |
| Abstract (title page) | Abstract | 1335 |
| Definition 1.1, Remark 1.2 (p. 1) | same | 1336 |
| Theorems 1.3, 1.4, 1.5 (p. 2); Theorem 1.6 (p. 3) | same | 1336 |
| Comparison with prior work, locality barrier (p. 3) | same passages | 1337 |
| Definitions 1.7, 1.8, Theorem 1.9 (p. 4) | same | 1337-1338 |
| Theorems 1.10, 1.11, Definition 1.12, Proposition 1.13 (p. 5) | same | 1338 |
| Theorems 1.14, 1.15 (p. 6) | same | 1338 |
| Theorem 1.16, Proposition 1.17, Theorem 1.18 (pp. 6-7) | same | 1339 |
| Notation (p. 9); Definition 2.1 (p. 10) | same | 1340 |
| Kt, Definition 2.2, gap problems (p. 10) | same | 1341 |
| Theorem 3.2 (p. 12) | same | 1341 |
| Lemma 4.2, Theorem 1.10 restated (p. 16); Remark 4.3, Theorem 1.11 restated (p. 17) | same; Theorem 1.11 not restated (proof sketch) | 1344 |
| Theorem 1.9 restated with proof, Theorem 4.4 (p. 18) | same | 1344-1345; 1345 |
| Remark 4.5 (p. 19) | absent | none |
| Theorem 5.1, Theorem 1.3 restated with proof (p. 20) | Theorem 5.1; proof sketch of Theorem 1.3 | 1345 |
| Theorem 1.4 restated (p. 21) | proof sketch of Theorem 1.4 | 1345 |
| Theorem 5.2, proof of Theorem 1.5, Section 5.3 (p. 21) | same | 1346 |
| Remark 5.4 (p. 22) | absent | none |
| Theorem 5.5 with proof (p. 22) | Theorem 5.3, proof deferred | 1346 |
| Theorem 1.14 restated with proof (p. 23) | same | 1346 |
| Theorem 1.15 restated with proof (p. 24) | same | 1346-1347 |
| Theorem 1.16, Proposition 1.17, Theorem 1.18 restated (p. 25) | same | 1347 |
| Closing sentence of Theorem 1.18, Proposition 6.2 (p. 26) | same | 1347 |
| Section 7 with footnote 9 (p. 26) | absent | none |

CJW20 citation labels used here: [1] = [AW09], [9] = [AK10], [14] = [BGS75], [18] =
[CHO+20], [19] = [CJW19], [21] = [CT19], [22] = [CSS16], [23] = [CKLM19], [24] =
[FGHK16], [28] = [GW14], [29] = [Hås98], [32] = [HS17], [36] = [IPS97], [37] = [IW97],
[38] = [IM02], [40] = [KRT17], [41] = [LR01], [43] = [Li16], [46] = [MMW19], [49] =
[MW18], [51] = [Neč66], [52] = [NW94], [54] = [OPS19], [55] = [OS18], [56] = [RR97],
[59] = [STV01], [60] = [Tal14], [61] = [Tel18], [65] = [Weg87], [66] = [Wil13], [67] =
[Wil14] (STOC reference list, text; the authors and year of each entry checked).

## 1. CJW20: the problems and models

All CJW20 pages are STOC pages; "image" means read on a page image.

- **Formulas** (p. 1336, image; p. 1340, image). "Formulas" means De Morgan formulas by
  default (p. 1336). Gates AND, OR, NOT. Size $L(F)$ is the number of leaves (p. 1340).
  Depth: not stated in the source. $L(f)$ is the least size of a formula computing $f$
  (p. 1340).
- **$B_2$-formulas** (p. 1339, image): "formulas over AND, OR, and XOR". Size measure: not
  stated in the source.
- **Branching programs** (p. 1339): named, not defined. Size measure: not stated in the
  source.
- **Probabilistic formula** (Definition 1.1, p. 1336, image). A distribution $\mathcal F$
  over De Morgan formulas. $\mathcal F$ computes $f$ if for all $x$,
  $\Pr_{F\sim\mathcal F}[F(x)=f(x)]\ge 2/3$. Remark 1.2 (p. 1336): one may assume a
  uniform distribution over $O(n)$ formulas. The size of a probabilistic formula is not
  defined in Definition 1.1. The proof of Theorem 1.9 (p. 1345, image) bounds $L(F)$ for
  every $F$ in the support ("each formula $F$ in its support has size $L(F)\le\dots$").
  So do the proofs of Theorems 4.4 and 5.5 in ECCC (ECCC pp. 18, 22, images, run 1;
  ECCC only, as STOC defers both proofs). Scout's reading: size means the largest leaf
  count in the support.
- **Generalized probabilistic formula** (p. 1337, image). A distribution $\mathcal F$ over
  $n$-input formulas. With $p_x:=\Pr_{F\sim\mathcal F}[F(x)=1]$, the value on $x$ is
  $\mathbf 1$ if $p_x\ge 2/3$, $\mathbf 0$ if $p_x\le 1/3$, and ? otherwise. $\mathcal F$
  has at most $B(n)$ exceptional inputs if its value is in $\{\mathbf 0,?\}$ for at most
  $B(n)$ inputs.
- **Quantified derandomization** (Definition 1.7, p. 1337, image, after [28] = [GW14]).
  For a class $\mathcal C$ and $B:\mathbb N\to\mathbb N$: given an $n$-input
  $C\in\mathcal C$ that evaluates to 0 on at most $B(n)$ inputs, deterministically output
  an $n$-bit string on which $C$ evaluates to 1. Footnote 5 (p. 1337): the one-sided
  problem.
- **Hitting set** (Definition 1.8, p. 1337, image). $\mathcal H\subseteq\{0,1\}^n$ such
  that every generalized $\mathcal F$ with at most $B(n)$ exceptional inputs has some
  $x\in\mathcal H$ with value $\mathbf 1$ or ?. ECCC adds footnote 6, the definition is
  "a little non-standard" (ECCC p. 4; ECCC only).
- **MCSP** (Definition 2.1, p. 1340, image). $s:\mathbb N\to\mathbb N$ with $s(m)\ge m-1$
  for all $m$. Input: $f:\{0,1\}^m\to\{0,1\}$ as a truth table of $n=2^m$ bits. Question:
  does $f$ have a "(fan-in two) Boolean circuit" of size at most $s(m)$. Gate basis beyond
  fan-in two: not stated in the source. Unit of circuit size: not stated in the source.
  Indexing: Section 1 (p. 1336, image) indexes the parameter by the truth-table length
  $n$: MCSP$[s(n)]$ asks whether a length-$n$ truth table has an $s(n)$-size circuit on
  $m=\log n$ inputs. Theorems 1.3 to 1.6 and 5.3 use this indexing (MCSP$[n^\alpha]$,
  MCSP$[(\log n)^d]$). Definition 2.1 indexes by $m$.
- **Kt and MKtP** (p. 1341 and Definition 2.2, p. 1341, image). $\mathrm{Kt}(x)$ is the
  least $c+\log t$ such that a Turing machine of description length $c$ prints $x$ within
  $t$ steps. MKtP$[p(n)]$: input $x\in\{0,1\}^n$; does $x$ have Kt complexity at most
  $p(n)$. The universal machine is not specified. Footnote 3 (p. 1336, image): to decide
  $\mathrm{Kt}(x)\le c\log n$ one enumerates the machines of $c\log n$-bit description
  and runs them for $n^c$ steps, in $\mathrm{poly}(n)$ time. ECCC also says "when
  $p(n)\le O(\log n)$, MKtP$[p(n)]\in\mathsf P$" (ECCC p. 10; ECCC only).
- **Gap-MCSP$[f(n),g(n)]$, Gap-MKtP$[f(n),g(n)]$** (p. 1341, image). The input has circuit
  complexity (Kt complexity) either at least $g(n)$ or at most $f(n)$; distinguish the
  two.
- **Sparse** (p. 1340, image). $L$ is $f(n)$-sparse if $|L_n|\le f(n)$,
  $L_n=L\cap\{0,1\}^n$.
- **Explicit obstruction** (Definition 1.12, p. 1338, image). An explicit
  $\mathcal C$-obstruction is a deterministic polynomial-time algorithm $A$ such that for
  all large $n$, $A(1^n)$ outputs a list $L_n=\{(x_i,y_i)\}$ with $x_i\ne x_j$ for
  $i\ne j$, and every $n$-input $C\in\mathcal C$ has some $(x_i,y_i)\in L_n$ with
  $C(x_i)\ne y_i$. An anti-checker for $f$ against $\mathcal C$ is a list
  $\{(x_i,f(x_i))\}$ on which every circuit of $\mathcal C$ fails to compute $f$ on at
  least one $x_i$ (p. 1338).
- **Classes.** $\mathsf E=\mathsf{TIME}[2^{O(n)}]$ (Theorem 1.15, p. 1338);
  $\mathsf{NE}=\mathsf{NTIME}[2^{O(n)}]$ (Theorem 1.11, p. 1338). $\mathsf{NC}^1$ is not
  defined in the source.
- **Uniformity.** Not stated in the source for formulas or probabilistic formulas.
  Scout's reading: non-uniform (one distribution per input length). The proof sketch of
  Theorem 1.3 calls the oracle algorithm "(nonuniform)" (p. 1345, image).

The tool behind every lower bound of CJW20, for reference only. Theorem 3.2 (p. 1341,
image): for all sufficiently large $n$ and $p\in[20/n,1]$ there is a family of
pseudorandom restrictions $\rho:[n]\to\{0,1,\star\}$ samplable with $O(\log n)$ random
bits, with a universal $C>0$, such that $\mathbb E[L(F|_\rho)]\le\bigl(p^2L(F)+
p\sqrt{L(F)}\bigr)\cdot n^{C/\log\log n}$ for all $n$-variable formulas $F$;
$\Pr[|\rho^{-1}(\star)|\ge pn/2]>2/3$; and $\rho(1),\dots,\rho(n)$ are computable from
the seed in $\mathrm{poly}(n)$ time, and $\rho(i)$ by a $\mathrm{polylog}\,n$-size
circuit given $i$ and the seed.

## 2. CJW20: the table of threshold theorems

Every row: model "probabilistic formulas" means probabilistic De Morgan formulas
(p. 1336); basis AND, OR, NOT (p. 1340); measure leaves (p. 1340), with the reading of
Section 1 for the size of a distribution; depth not stated in the source; uniformity not
stated in the source (scout's reading: non-uniform). The last column gives the
bound for the same problem in the same model, then, marked, what the paper gives for
another problem or another model; what it reports of others is "as the paper reports".

| # | Statement, page | Problem, parameters | Model; basis; measure; depth; uniformity | Threshold (assumed) | Conclusion | Best bound, as the paper gives it |
| --- | --- | --- | --- | --- | --- | --- |
| C20-1 | Thm 1.3(1), p. 1336 (image); proof sketch p. 1345 (image) | MCSP$[n^\alpha]$; $n$ the truth-table length | probabilistic formulas; as above | $\exists\varepsilon>0$ such that for all sufficiently small $\alpha>0$: MCSP$[n^\alpha]$ has no $n^{2+\varepsilon}$-size probabilistic formulas | $\oplus\mathsf P\not\subset\mathsf{NC}^1$ | Same problem and model, proved here: Thm 1.6 (row P-4): MCSP$[n^\alpha]$ has no probabilistic formulas of size $n^{2+\alpha-\varepsilon}$, every $\alpha\in(0,1)$, $\varepsilon>0$ (p. 1336); the paper says Theorem 1.6 "should be contrasted with Item (1) of Theorem 1.3" (p. 1336). Thm 1.5(2) (row P-2) for $(\log n)^d<s(n)\le n/(200\log n)$. Other functions, same model, as the paper reports: "multiple known methods for proving $n^{3-\varepsilon}$-size lower bounds against probabilistic formulas computing certain functions" [23, 40] = [CKLM19, KRT17] (p. 1337, image) |
| C20-2 | Thm 1.3(2), p. 1336; proof sketch p. 1345 | MKtP$[n^\alpha]$ | as C20-1 | $\exists\varepsilon>0$, for all sufficiently small $\alpha>0$: no $n^{2+\varepsilon}$-size probabilistic formulas | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | Same problem family and model, proved here: Thm 1.5(1) (row P-1): MKtP$[t(n)]$, $c\log n<t(n)\le n/20$, no probabilistic formulas of size $n^{2-K/\log\log n}/t(n)$ (p. 1336). Other model, as the paper reports: [32, 54] = [HS17, OPS19] showed MKtP$[\mathrm{polylog}(n)]$ "does not have $n^{2-\varepsilon}$-size formulas" (p. 1337, image); the formulas there are deterministic De Morgan formulas by the default of p. 1336 (scout's reading) |
| C20-3 | Thm 1.3(3), p. 1336; proof sketch p. 1345 | a family $\{L_\beta\}_{\beta\in(0,1)}$, $L_\beta$ a $2^{n^\beta}$-sparse $\mathsf{NP}$ language | as C20-1 | $\exists\varepsilon>0$, and for all $\beta$: $L_\beta$ has no $n^{2+\varepsilon}$-size probabilistic formulas | $\mathsf{NP}$ does not have $n^k$-size formulas, for all $k$ | Same family and model: not stated in the source. Section 5.3 (p. 1346, image): "There is a gap between the known formula lower bounds for sparse and non-sparse NP languages (near $n^2$ versus near $n^3$)"; model and measure of those bounds not stated in the source |
| C20-4 | Thm 1.4(1), p. 1336 (image); proof sketch p. 1345 (image) | MCSP$[(\log n)^d]$ | as C20-1 | for an unbounded function $f(n)$ (any): $\exists d>0$ such that MCSP$[(\log n)^d]$ has no $n^2(\log n)^{f(n)}$-size probabilistic formulas | $\oplus\mathsf P\not\subset\mathsf{NC}^1$ | as C20-1 (Thm 1.5(2), row P-2) |
| C20-5 | Thm 1.4(2), p. 1336; proof sketch p. 1345 | MKtP$[(\log n)^d]$ | as C20-1 | as C20-4 | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | as C20-2 (Thm 1.5(1), row P-1) |
| C20-6 | unnumbered sentence, p. 1336 (image) | "a subexponentially-sparse problem computable in $2^{n^{o(1)}}$ time" | probabilistic formulas (by context, scout's reading) | the lower bound of Thm 1.5 "improved to $n^{2+\varepsilon}$" | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | as C20-2. No theorem number and no proof are given for this sentence |
| C20-7 | Thm 1.10, p. 1338 (image); restated with proof p. 1344 (image) | QD of generalized probabilistic formulas of size $n^{2-\alpha+\varepsilon}$ with $B(n)=2^{n^\alpha}$ exceptional inputs | the object: generalized probabilistic formulas, as above. The assumed algorithm: deterministic, polynomial time, uniform; basis and depth not applicable (a machine) | $\exists\varepsilon>0$, $\alpha\in(0,1)$, and a poly-time QD algorithm for that size and $B$ (an assumed upper bound). By Remark 4.3 (row C20-15) the algorithm need only handle support size at most $n^{1-\alpha+\varepsilon}$ | a poly-time algorithm that finds a satisfying assignment of any poly-size formula with at most $2^n/3$ falsifying assignments; "As a corollary, $\mathsf{NP}$ does not have $n^k$-size formulas for all $k$" (via [49, Theorem 1.1] = [MW18], p. 1344). Moreover, if the algorithm is black-box: a poly-time algorithm that additively approximates the acceptance probability of every poly-size formula to any constant error | Same model, proved here: Thm 1.9 (row P-5): poly-time hitting set for generalized probabilistic formulas of size $n^{2-K/\log\log n}/s(n)^2$ with $B(n)=2^{s(n)}$, $1\le s(n)\le n/20$ (pp. 1337-1338). Thm 4.4 (row P-6) for probabilistic formulas with the BPP-style promise (p. 1345). Other model ($\mathsf{TC}^0_d$ circuits, wires), as the paper reports: [21, 61] = [CT19, Tel18]: a QD algorithm for $n^{1+1/\phi^d}$-wire $\mathsf{TC}^0_d$ circuits with $B(n)=2^{n^{o(1)}}$, any $\phi<1.62$, gives a full derandomization of $\mathsf{TC}^0$; [61] gives a QD algorithm for $n^{1+1/c^d}$-wire $\mathsf{TC}^0_d$, $c\approx30$ (p. 1338, image) |
| C20-8 | Thm 1.11, p. 1338 (image); proof sketch p. 1344 (image) | as C20-7 | as C20-7, with a $2^{n^{o(1)}}$-time algorithm | $\exists\varepsilon>0$, $\alpha\in(0,1)$, a $2^{n^{o(1)}}$-time QD algorithm for size $n^{2-\alpha+\varepsilon}$, $B(n)=2^{n^\alpha}$ | a $2^{n^{o(1)}}$-time algorithm for satisfying assignments of poly-size formulas with at most $2^n/3$ falsifying assignments; corollary $\mathsf{NE}=\mathsf{NTIME}[2^{O(n)}]\not\subset\mathsf{NC}^1$ (via [66, 67] = [Wil13, Wil14], p. 1344). Moreover, black-box gives $2^{n^{o(1)}}$-time additive approximation | as C20-7 |
| C20-9 | Lemma 4.2, p. 1344 (image) | generalized probabilistic formulas of size $n^{2+\alpha}$ with $B(n)=2^{n^\alpha}$ | as C20-7 | $\exists$ constant $\alpha>0$ and a deterministic poly-time algorithm that, given such $\mathcal F$, finds $x$ on which $\mathcal F$ outputs 1 with non-zero probability | a poly-time algorithm finding an accepting assignment of any poly-size formula with at most $2^n/3$ falsifying assignments | as C20-7 |
| C20-10 | Thm 1.15, p. 1338 (image); restated with proof pp. 1346-1347 (image) | explicit obstructions against formulas (Definition 1.12) | De Morgan formulas (Section 6 opening and Thm 1.14, p. 1346); AND, OR, NOT; leaves; depth not stated in the source; the obstruction is a uniform deterministic poly-time algorithm, the formulas non-uniform (scout's reading) | an equivalence: (1) $\exists\alpha>0$ and an explicit obstruction against formulas of size $n^{2+\alpha}$; (2) for all $k$, an explicit obstruction against formulas of size $n^k$; (3) $\exists\varepsilon>0$ and a function in $\mathsf E=\mathsf{TIME}[2^{O(n)}]$ that does not have $2^{\varepsilon n}$-size formulas, "even infinitely often" | (1), (2), (3) equivalent | Same model, proved here: Thm 1.14 (row P-7): an explicit obstruction against formulas of size $n^{2-K/\log\log n}$ (p. 1338). Lower bounds (not obstructions), same model, as the paper reports: the best De Morgan formula lower bounds are "nearly cubic" [29, 60] = [Hås98, Tal14] (p. 1338, image) |
| C20-11 | Thm 1.16, p. 1339 (image); restated with proof sketch p. 1347 (image) | explicit obstruction against formulas | as C20-10 | for an unbounded $f(n)$: an explicit obstruction against formulas of size $n^2\cdot(\log n)^{f(n)}$ | $\mathsf E\not\subset\mathsf{NC}^1$ | as C20-10 |
| C20-12 | Thm 1.18, p. 1339 (image); restated with proof sketch p. 1347 (image) | explicit obstructions against $B_2$-formulas; and against branching programs | $B_2$-formulas (AND, OR, XOR); size measure not stated in the source. Branching programs: measure not stated in the source. Depth not stated in the source. Obstruction: uniform poly-time algorithm | equivalence: (1) $\exists\alpha>0$ and an explicit obstruction against $B_2$-formulas of size $n^{1+\alpha}$; (2) for all $k$, against $B_2$-formulas of size $n^k$; (3) $\exists\varepsilon>0$ such that $\mathsf E$ cannot be computed by $2^{\varepsilon n}$-size formulas, even infinitely often. "The same equivalence also holds with 'branching programs' in place of '$B_2$-formulas.'" (in italics after item (3), p. 1339; and after the restatement, p. 1347; both images) | (1), (2), (3) equivalent | Same model, proved here: Prop. 1.17 (row P-8): explicit obstructions against $B_2$-formulas of size $o(n)$ and branching programs of size $o(n)$ (p. 1339). Lower bounds (not obstructions), as the paper reports: $n^{2-o(1)}$ for branching programs and $B_2$-formulas ([51], [65, p.253-255, p.422] = [Neč66], [Weg87]) (p. 1339, image); size measures not stated in the source. Which formulas item (3) means (De Morgan, $B_2$, or branching programs in the second reading): not stated in the source |
| C20-13 | Prop. 1.13, p. 1338 (image) | explicit obstruction against a class $\mathcal C$ | any $\mathcal C$ | an explicit obstruction against $\mathcal C$ exists | "there is a function in $\mathsf P$ that is not in $\mathcal C$" | not applicable (an implication without a threshold) |
| C20-14 | unnumbered sentence after Thm 1.15, pp. 1338-1339 (image), opening "As a corollary" | an anti-checker (Section 1) for any $f$ | De Morgan formulas; AND, OR, NOT; leaves; depth not stated in the source; the anti-checker poly-time computable | "any poly-time computable anti-checker for any $f$ that does not have $n^{2+\varepsilon}$-size De Morgan formulas". Scout's reading: an anti-checker for $f$ against $n^{2+\varepsilon}$-size De Morgan formulas. Quantifier on $\varepsilon$: not stated in the source | "would also imply strong formula lower bounds sufficient for a full derandomization of $\mathrm{poly}(n)$-size De Morgan formulas (any anti-checker is also an obstruction)" | as C20-10. The sentence gives no proof of its own; it calls itself a corollary of Thm 1.15 |
| C20-15 | Remark 4.3, p. 1344 (image) | as C20-7, with the generalized probabilistic formula of support size at most $n^{1-\alpha+\varepsilon}$ | as C20-7 | "in the hypothesis of Theorem 1.10, we can assume that the generalized probabilistic formula has support size at most $n^{1-\alpha+\varepsilon}$" | as C20-7 | as C20-7. The remark's reason: $\mathcal F$ may be assumed to have support size $m^{1+\beta}$, from the small seed length of the extractor in the proof of Lemma 4.2, and the support size of $\mathcal G$ is $m^{1+\beta}=n^{t+\beta t}\le n^{1-\alpha+\varepsilon}$ (p. 1344) |

Two lead-in sentences restate the idea of C20-4 and C20-5 without further parameters:
"In fact, lower bounds which are 'barely' above quadratic size would still imply a
breakthrough" (p. 1336, image), and, after the proof sketch of Theorem 1.3, "We note that
even slightly super-quadratic lower bounds would suffice" (p. 1345, image).

Two further statements that the paper does not prove but cites, as the paper reports.
Theorem 5.1 (p. 1345, image), "[19, Theorem 3.6, Lemma 5.1, Lemma 5.2], adapted" (the
ECCC numbers of CJW19; FOCS Theorem III.6, Lemmas V.1, V.2): for $f:\{0,1\}^n\to\{0,1\}$
of sparsity $S_{\mathrm{sparse}}$ with $\log n\le\log S_{\mathrm{sparse}}\le
n^{1-\Omega(1)}$ there is $H:\{0,1\}^{\Theta(\log S_{\mathrm{sparse}})}\to\{0,1\}$,
computable in nondeterministic $O(n)$ time with one oracle query to $f$, and a
randomized $O(n)$-time algorithm $O_{\mathrm{rand}}$ computing $f$ with error $0.01$
using $O(\log n)$ random bits, $O(\log S_{\mathrm{sparse}})$ advice bits and $O(1)$
non-adaptive queries to $H$; each query bit is a parity of input bits; $H\in\mathsf E$ if
$f$ is MKtP, $H\in(\Sigma_2\mathsf P)^{\oplus\mathsf P}$ if $f$ is MCSP.
Proposition 6.2 (p. 1347, image), from [37, 52, 59] = [IW97, NW94, STV01]: $\mathsf E$
lacks $2^{\varepsilon n}$-size formulas (respectively branching programs) for some
$\varepsilon>0$, even infinitely often, iff for all $k$ there is an $O(\log n)$-seed PRG
fooling $n^k$-size formulas (respectively branching programs) computable in
$\mathrm{poly}(n)$ time.

## 3. CJW20: the quantifiers, in the source's order

- **C20-1, C20-2** (Thm 1.3(1),(2)): $\exists\varepsilon>0\ \forall$ sufficiently small
  $\alpha>0$ [no $n^{2+\varepsilon}$-size probabilistic formulas for MCSP$[n^\alpha]$,
  resp. MKtP$[n^\alpha]$]. How small $\alpha$ must be: not stated in the source.
- **C20-3** (Thm 1.3(3)): $\exists\varepsilon>0$ and a family
  $\{L_\beta\}_{\beta\in(0,1)}$; $\forall\beta$: $L_\beta$ is $2^{n^\beta}$-sparse, in
  $\mathsf{NP}$, and has no $n^{2+\varepsilon}$-size probabilistic formulas. Conclusion:
  $\forall k$, $\mathsf{NP}$ does not have $n^k$-size formulas.
- **C20-4, C20-5** (Thm 1.4): $\forall$ unbounded $f(n)$: [$\exists d>0$: no
  $n^2(\log n)^{f(n)}$-size probabilistic formulas] implies the conclusion.
- **C20-6**: none stated beyond the sentence.
- **C20-7** (Thm 1.10): $\exists\varepsilon>0$, $\exists\alpha\in(0,1)$, $\exists$ a
  poly-time QD algorithm. The size $n^{2-\alpha+\varepsilon}$ and $B(n)=2^{n^\alpha}$ use
  the same $\alpha$. Conclusion: $\forall k$, $\mathsf{NP}$ does not have $n^k$-size
  formulas. Remark 4.3 (C20-15): the same quantifiers, with support size at most
  $n^{1-\alpha+\varepsilon}$, the same $\alpha$ and $\varepsilon$.
- **C20-8** (Thm 1.11): as C20-7 with $2^{n^{o(1)}}$ time.
- **C20-9** (Lemma 4.2): $\exists$ a constant $\alpha>0$; size $n^{2+\alpha}$ and
  $B(n)=2^{n^\alpha}$ with the same $\alpha$.
- **C20-10** (Thm 1.15): (1) $\exists\alpha>0$; (2) $\forall k$; (3) $\exists\varepsilon>0$
  and a function in $\mathsf E$, failing for all large $n$ ("even infinitely often" is
  explained in the proof, p. 1347, image: "for all but finitely many $n$").
- **C20-11** (Thm 1.16): $\exists$ an unbounded $f(n)$.
- **C20-12** (Thm 1.18): (1) $\exists\alpha>0$; (2) $\forall k$; (3) $\exists\varepsilon>0$.
- **C20-14**: the sentence quantifies $f$ ("any $f$") and the anti-checker ("any");
  $\varepsilon$: not stated in the source.

## 4. CJW20: the lower bounds and algorithms it proves (marked: proved bound)

Same conventions as Section 2. These are the matching results of the "sharp threshold".

| # | Statement, page | Problem, parameters | Model; basis; measure; depth; uniformity | Proved bound | Quantifiers, in the source's order | Paired with |
| --- | --- | --- | --- | --- | --- | --- |
| P-1 (proved bound) | Thm 1.5(1), p. 1336 (image); proof p. 1346 (image) | MKtP$[t(n)]$ | probabilistic formulas; AND, OR, NOT; leaves; depth not stated in the source; uniformity not stated in the source | no probabilistic formulas of size $n^{2-K/\log\log n}/t(n)$ | $\exists c>0,d>0,K>0\ \forall t(n)$ with $c\log n<t(n)\le n/20$ | C20-2, C20-5 |
| P-2 (proved bound) | Thm 1.5(2), p. 1336; proof p. 1346 | MCSP$[s(n)]$ | as P-1 | no probabilistic formulas of size $n^{2-K/\log\log n}/s(n)$ | the same $c,d,K$; $\forall s(n)$ with $(\log n)^d<s(n)\le n/(200\log n)$ | C20-1, C20-4 |
| P-3 (proved bound, the gap form) | Thm 5.2, p. 1346 (image); with p. 1336: "the lower bound of Theorem 1.5 holds for 'gap' versions of MCSP and MKtP (see Section 5.2 for details)" | Gap-MKtP$[A(n),\log B(n)]$; Gap-MCSP$[A(n),\log B(n)/(10\log\log B(n))]$ | any circuit class $\mathcal C$ closed under negation | if $S\subseteq\{0,1\}^n$ is a hitting set against $\mathcal C$-circuits with $B(n)$ exceptional inputs and every $s\in S$ has Kt complexity (resp. circuit size) at most $A(n)$, then Gap-MKtP$[A(n),\log B(n)]\notin\mathcal C$ (resp. Gap-MCSP$[A(n),\frac{\log B(n)}{10\log\log B(n)}]\notin\mathcal C$) | for a given $\mathcal C$, $S$, $B$, $A$ | the text before the proof of Thm 1.5 says "Combined with Theorem 4.4, we immediately prove Theorem 1.5 as a corollary"; the proof uses that the strings of the generator of Thm 3.2 have Kt complexity $O(\log n)$ and circuit size $\mathrm{polylog}\,n$ (p. 1346, image). The parameters of the gap form that results are not stated in the source |
| P-4 (proved bound) | Thm 1.6, p. 1336 (image) = Thm 5.3, p. 1346 (image) (ECCC Thm 5.5, ECCC p. 22). STOC defers the proof to "the full version"; ECCC prints one (ECCC p. 22; ECCC only) | MCSP$[n^\alpha]$ "on input length $n=2^m$" (p. 1346) | as P-1 | no probabilistic formulas of size $n^{2+\alpha-\varepsilon}$ | $\forall\alpha\in(0,1)$, $\forall\varepsilon>0$ | C20-1; the paper: "MCSP gets 'harder' as the size parameter increases" (p. 1336) |
| P-5 (proved algorithm) | Thm 1.9, pp. 1337-1338 (image); restated with proof pp. 1344-1345 (image) | QD of generalized probabilistic formulas of size $n^{2-K/\log\log n}/s(n)^2$ with $B(n)=2^{s(n)}$ | generalized probabilistic formulas; the hitting set is poly-time computable | a poly-time computable hitting set | $\forall s(n)$ with $1\le s(n)\le n/20$; $K>0$ a universal constant | C20-7, C20-8, C20-9, C20-15 |
| P-6 (proved algorithm) | Thm 4.4, p. 1345 (image). STOC defers the proof to "the full version"; ECCC prints one (ECCC p. 18; ECCC only) | QD of probabilistic formulas (with the BPP-style promise, p. 1345) of size $n^{2-K/\log\log n}/b(n)$ with $B(n)=2^{b(n)}$ | probabilistic formulas | a poly-time computable hitting set | $\forall b(n)$ with $1\le b(n)\le n/20$; $K>0$ universal | the paper: "slightly better" than Thm 1.9 (p. 1345). ECCC Remark 4.5 (ECCC p. 19, text; ECCC only): the construction gives a two-sided black-box non-adaptive QD algorithm |
| P-7 (proved obstruction) | Thm 1.14, p. 1338 (image); restated with proof p. 1346 (image) | explicit obstruction against De Morgan formulas | De Morgan formulas; leaves; uniform poly-time algorithm | an explicit obstruction against formulas of size $n^{2-K/\log\log n}$; the proof builds an anti-checker for PARITY | $\exists$ a universal $K>0$ | C20-10, C20-11, C20-14. The proof writes the size as $N^{2-K/\log\log N}$ (p. 1346, image) |
| P-8 (proved obstruction) | Prop. 1.17, p. 1339 (image); restated with proof p. 1347 (image) | explicit obstructions against $B_2$-formulas and branching programs | $B_2$-formulas; branching programs | size $o(n)$ in both models | none beyond $o(n)$ | C20-12 |

Scout's remark, arithmetic on two statements, no claim of the paper: with
$s(n)=n^\alpha$, the size in Thm 1.9 is $n^{2-2\alpha-o(1)}$, which is the form of item
(a) of the abstract (Section 14); Thm 1.10 assumes size $n^{2-\alpha+\varepsilon}$. The
paper says of its QD pair that "in our case, the gap in the exponent can be made
arbitrarily small" (p. 1338, image).

## 5. MMW19: the problems and models

All MMW19 pages are pages of the author copy, read on images.

- **MCSP$[s(n)]$** (p. 1, boxed). $s:\mathbb N\to\mathbb N$ with $s(n)\ge n$ for all $n$.
  Given $f:\{0,1\}^n\to\{0,1\}$ as a truth table of $N=2^n$ bits. Decide: does $f$ have a
  "(fan-in two) Boolean circuit of size at most $s(n)$". Unit of size: gates, by the
  oracle version of p. 2 ("an $A$-oracle circuit of at most $s(n)$ gates").
- **$A$-oracle circuit** (p. 2). For $A:\{0,1\}^\star\to\{0,1\}$: gate basis OR, AND, NOT
  and all finite slices of $A$. **MCSP$^A[s(n)]$**: does $f$ have an $A$-oracle circuit
  of at most $s(n)$ gates. **search-MCSP$^A[s(n)]$**: output such a circuit when it exists
  (abstract, p. 1: "or report that no such circuit exists").
- **$\Sigma_3\mathrm{SAT}^A$** (p. 2). Given an $A$-oracle formula $F(x,y,z)$ (over
  $\wedge,\vee,\neg$ and $A$-oracle predicates): is there $x$ such that for all $y$ there
  is $z$ with $F(x,y,z)$ true.
- **MKtP$[p(N)]$** (p. 4, boxed, after [Lev84]). Given $x\in\{0,1\}^N$: is there a Turing
  machine $M$ of description length $c$ that prints $x$ in at most $t$ steps, with
  $c+\log_2 t\le p(N)$.
- **MKTP$[p(N)]$** (p. 4, boxed, after [All01]). Given $x\in\{0,1\}^N$: is there $M$ of
  description length $c$ that, given $i$, prints the $i$-th bit of $x$ in at most $t$
  steps, with $c+t\le p(N)$.
- **Gap-MKtP$[\alpha(N),\beta(N)]$** (p. 4): the Kt complexity of the input is promised to
  be at most $\alpha(N)$ or at least $\beta(N)$; distinguish.
- **Circuit-Min-Merge$^A[s(n)]$** (p. 5, boxed): given $A$-oracle circuits $C_1,\dots,C_l$
  on $n$ inputs and integers $(a_1,b_1),\dots,(a_l,b_l)$ with $a_i<b_i\le a_{i+1}$, output
  $1\langle C'\rangle$ for the lexicographically first minimum-size $A$-oracle circuit $C'$
  of size at most $s(n)$ that agrees with $C_i$ on $[a_i,b_i)$, or the all-zero string of
  length $100s(n)\log s(n)$ if none exists.
- **Streaming algorithm** (p. 5). A space-$s(n)$ streaming algorithm with update time
  $u(n)$ on $x\in\{0,1\}^n$ has $s(n)$ bits of working storage; each step is one RAM
  operation on $O(1)$ bits or a read of the next input bit; at most $u(n)$ time between
  two reads; output within $O(u(n))$ time. Deterministic, by the statements (p. 1:
  "1-pass deterministic"; p. 2).
- **Circuit classes** (p. 5). "We assume these circuit classes are non-uniform unless
  otherwise specified." "an AC circuit family is any circuit family over the basis of
  NOT, unbounded fan-in OR, and unbounded fan-in AND". $\mathsf{TC}^0$, $\mathsf{ACC}^0$,
  $\mathsf{NC}^1$: not defined in the source; the size unit of $\mathsf{TC}^0$ circuits:
  not stated in the source.

## 6. MMW19: the table

Every circuit row: non-uniform, by "We assume these circuit classes are non-uniform unless
otherwise specified" (p. 5). The last column gives the bound for the same problem in the
same model, then, marked, what the paper gives for another problem or model.

| # | Statement, page | Problem, parameters | Model; basis; measure; depth; uniformity | Threshold (assumed) | Conclusion | Best bound, as the paper reports |
| --- | --- | --- | --- | --- | --- | --- |
| M-1 | Thm 1.3, p. 2; restated p. 9 | search-MCSP$^A[s(n)]$ on $N=2^n$ bits; $s(n)\ge n$ time-constructible; $A\in\mathsf{PH}$ | deterministic streaming algorithms (p. 5); basis and depth not applicable (a machine model); space and update time; uniform | some $s(n)$ and some $A\in\mathsf{PH}$ such that search-MCSP$^A[s(n)]$ is not solvable by a $\mathrm{poly}(s(n))$-space streaming algorithm with $\mathrm{poly}(s(n))$ update time | $\mathsf P\ne\mathsf{NP}$ | Same problem and model: no lower bound is stated. Upper bound for MCSP$[s(n)]$: the known algorithm runs in $s(n)^{O(s(n))}$ time and $\tilde O(s(n)+n)$ space, and "No further improvements in the time complexity ... are known" (p. 2). Other problem (equality), same model: "one cannot even compute whether two given $N$-bit strings are equal with $o(N)$ space" by deterministic streaming algorithms (p. 2, no citation). Time-space lower bounds [BJS01, Ajt02, BSSV03, Ajt05, FLvMV05, Wil08, BW15] are cited without values (p. 2) |
| M-2 | Thm 1.4, bullet 1, p. 3; restated p. 9 | search-MCSP$^A[2^{\varepsilon n/c}]$ on $N=2^n$; $s(n)\ge n$; $A\in\mathsf{PH}$ | $\mathsf{TC}^0$ circuits; basis not stated in the source; size measure not stated in the source; depth $O(1/\varepsilon)$; non-uniform (p. 5). Footnote 3 (p. 3) and footnote 5 (p. 9): $\mathsf{TC}^0$ "could be substituted with any other constant-depth circuit family, such as $\mathsf{AC}^0[6]$" | $\exists\varepsilon>0\ \forall c\ge1$: no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$ circuits | $\mathsf{NP}\not\subset\mathsf{TC}^0$ | Same problem and model: not stated in the source. Other problem (SAT) in uniform $\mathsf{TC}^0$, as the paper reports of [AK10] (p. 3): for sufficiently large $d$, SAT does not have $n^{1+1/(3d)}$-size $d$-depth uniform $\mathsf{TC}^0$ circuits. Size measure and basis not stated in the source |
| M-3 | Thm 1.4, bullet 2, p. 3; restated p. 9 | search-MCSP$^A[s(n)]$ on $N=2^n$; $A\in\mathsf{PH}$ | circuits; basis not stated in the source; size measure not stated in the source; depth $O(\log N)$; non-uniform (p. 5) | no circuits of size $N\cdot\mathrm{poly}(s(n))$ and depth $O(\log N)$ | $\mathsf{NP}\not\subset\mathsf{NC}^1$ | Same problem and model: not stated in the source. "proving even lower bounds for $O(N)$-size $O(\log N)$-depth circuits remains an open challenge in complexity theory, even for functions with $N^{\Omega(1)}$ outputs" (p. 3). Other problem (MCSP$[2^{\sqrt n}]$) and model (formulas), abstract only (p. 1): "It is known that MCSP$[2^{\sqrt n}]$ does not have formulas of $N^{1.99}$ size [Hirahara and Santhanam, CCC 2017]"; formula basis and measure not stated in the source |
| M-4 | Thm 1.4, bullet 3, p. 3; restated p. 9 | as M-3 | circuits; basis and size measure not stated in the source; depth $\mathrm{poly}(s(n))$; non-uniform (p. 5) | no circuits of size $N\cdot\mathrm{poly}(s(n))$ and depth $\mathrm{poly}(s(n))$ | $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ | not stated in the source |
| M-5 | Thm 1.5, p. 3; restated p. 9 | search-MCSP$^A[s(n)]$ on $2^n$ bits; constructible $s(n)$; $A\in\mathcal C$, $\mathcal C$ one of $\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE}$ | streaming algorithms; as M-1 | $\forall c\ge1$: no $s(n)^c$-space streaming algorithm with update time $s(n)^c$ | $\mathsf P\ne\mathcal C$ | as M-1 |
| M-6 | Thm 1.6, p. 3; restated p. 9 | search-MCSP$^A[s(n)]$ on $2^n$ bits; $A\in\mathcal C$. $\mathcal C$ is one of $\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE}$ on p. 3, and in $\{\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE},\mathsf{EXP}\}$ in the restatement on p. 9 | circuits; basis and size measure not stated in the source; depth $O(n)$; non-uniform (p. 5) | some $s(n)$ and $A\in\mathcal C$ such that $\forall c\ge1$: no circuits of depth $O(n)$ and size $2^n\cdot s(n)^c$ | $\mathcal C$ does not have polynomial-size formulas, "(i.e., $\mathcal C\not\subset\mathsf{NC}^1$)" | not stated in the source. The example that follows on p. 3 is row M-18 |
| M-7 | Thm 1.7, bullet 1, p. 4; restated p. 10 | MKTP$[p(N)]$; $p(N)\ge\log N$ time-constructible | streaming; as M-1 | not solvable by a $\mathrm{poly}(p(N))$-space streaming algorithm with $\mathrm{poly}(p(N))$ update time | $\mathsf P\ne\mathsf{NP}$ | not stated in the source |
| M-8 | Thm 1.7, bullet 2 | MKTP$[N^{\varepsilon/c}]$ | $\mathsf{TC}^0$; as M-2; depth $O(1/\varepsilon)$ | $\exists\varepsilon>0\ \forall c\ge1$: no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$ circuits | $\mathsf{NP}\not\subset\mathsf{TC}^0$ | as M-2 |
| M-9 | Thm 1.7, bullet 3 | MKTP$[p(N)]$ | circuits; as M-3; depth $O(\log N)$ | no $N\cdot\mathrm{poly}(p(N))$-size $O(\log N)$-depth circuits | $\mathsf{NP}\not\subset\mathsf{NC}^1$ | as M-3 |
| M-10 | Thm 1.7, bullet 4 | MKTP$[p(N)]$ | circuits; basis not stated in the source; size measure not stated in the source; depth $\mathrm{poly}(p(N))$; non-uniform (p. 5) | no $N\cdot\mathrm{poly}(p(N))$-size $\mathrm{poly}(p(N))$-depth circuits | $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ | not stated in the source |
| M-11 | Thm 1.7, bullet 5 | MKtP$[p(N)]$ | as M-10 | as M-10 | $\mathsf{EXP}\not\subset\mathsf P/\mathrm{poly}$ | Same problem and model: not stated in the source. Other problem (Gap-MKtP), circuits without depth bound, a threshold and not a bound, as the paper reports (p. 4): [OS18]: if $\exists\delta>0$ and an $N^{1+\delta}$-size lower bound on Gap-MKtP$[N^\varepsilon,N^\varepsilon+5\log N]$ for all $\varepsilon>0$, then $\mathsf{EXP}\not\subset\mathsf P/\mathrm{poly}$. No unconditional bound stated |
| M-12 | Thm 1.7, bullet 6 | MKtP$[p(N)]$ | circuits; basis not stated in the source; size measure not stated in the source; depth $O(\log N)$; non-uniform (p. 5) | no $N\cdot\mathrm{poly}(p(N))$-size $O(\log N)$-depth circuits | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | as M-3 |
| M-13 | Thm 1.7, bullet 7 | MKtP$[N^{\varepsilon/c}]$ | $\mathsf{TC}^0$; basis not stated in the source; size measure not stated in the source; depth $O(1/\varepsilon)$; non-uniform (p. 5) | $\exists\varepsilon>0\ \forall c\ge1$: no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$ circuits | $\mathsf{EXP}\not\subset\mathsf{TC}^0$ | Same problem and model: not stated in the source. Other problem (Gap-MKtP), a threshold and not a bound, as the paper reports (p. 4): [OPS18] generalizes [OS18] to classes $\mathcal C\subset\mathsf P/\mathrm{poly}$: an $N^{1+\delta}$-size lower bound on $\mathcal C$-circuits for Gap-MKtP$[N^\varepsilon,N^\varepsilon+c\log N]$ for all $\varepsilon>0$ gives $\mathsf{EXP}\not\subset\mathcal C$ |
| M-14 | unnumbered sentence of the introduction, p. 3, right column, paragraph "Comparison With [OS18] and [OPS18]" (image) | MCSP$[2^{\varepsilon n}]$ on $N=2^n$ bits, "exactly solving". Written without "search-" and without an oracle; by the notation of p. 1 (boxed), MCSP$[s(n)]$ is the decision problem with no oracle | circuits; basis not stated in the source; size measure not stated in the source; depth $N^\delta$; non-uniform (p. 5) | "$N^{1+\delta}$-size $N^\delta$-depth circuit lower bounds on exactly solving MCSP$[2^{\varepsilon n}]$". Quantifiers on $\varepsilon$ and $\delta$: not stated in the source | $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ | as M-4. The same paragraph: "proving even lower bounds for $O(N)$-size $O(\log N)$-depth circuits remains an open challenge" (p. 3). Other problem (approximation), as the paper reports: [OPS18] show that lower bounds on $O(n)$-approximation to MCSP$[2^{\varepsilon n}]$ (for all $\varepsilon>0$) with $N^{1+\delta}$-size circuits imply $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ (p. 3) |
| M-15 | unnumbered sentence, p. 4, left column, paragraph "Comparison With [OS18] and [OPS18]" (image) | "the exact MKtP problem (with no gap)"; size parameter not stated in the sentence | circuits; basis not stated in the source; size measure not stated in the source; depth $N^\varepsilon$; non-uniform (p. 5) | "lower bounds on the exact MKtP problem (with no gap) against $N^{1+\varepsilon}$-size $N^\varepsilon$-depth circuits". Quantifier on $\varepsilon$: not stated in the source | "are already sufficient for $\mathsf{EXP}\not\subset\mathsf P/\mathrm{poly}$" | as M-11 |
| M-16 | unnumbered sentence after Thm 1.4, p. 3, left column ("For example", image) | "compression of $N$-bit strings to $(\log N)^c$-size $A$-oracle circuits", $c\ge1$, $A$ in $\mathsf{PH}$. Scout's reading: search-MCSP$^A[n^c]$ on $N=2^n$ bits | circuits; basis not stated in the source; size measure not stated in the source; depth $O(\log N)$; non-uniform (p. 5) | "if we find an $c\ge1$ and $A$ in the polynomial-time hierarchy such that compression ... cannot be performed by $N\cdot\mathrm{poly}(\log N)$-size $O(\log N)$-depth circuits" | "NP does not have polynomial-size formulas" | as M-3 |
| M-17 | the next sentence, p. 3 (image) | as M-16 | as M-16, with depth "arbitrary polylogs" | "If the depth lower bound can be improved to arbitrary polylogs" | "then already NP is not in P/poly" | as M-4 |
| M-18 | unnumbered sentence after Thm 1.6, p. 3, right column ("For instance", image) | MCSP$^{\mathsf{EXP}}[n^{10}]$, as written (no "search-") | circuits; basis not stated in the source; size measure not stated in the source; "quasi-linear size ... logarithmic depth"; non-uniform (p. 5) | "proving MCSP$^{\mathsf{EXP}}[n^{10}]$ does not have quasi-linear size circuits of logarithmic depth" | "would imply $\mathsf{EXP}\not\subset\mathsf{NC}^1$" | as M-6 |
| M-19 | unnumbered sentence, p. 3, right column, paragraph "Comparison With [AK10]" (image) | MCSP$^{SAT}[2^{o(n)}]$ | uniform $\mathsf{TC}^0$ (by the conclusion; scout's reading); basis, size measure and depth not stated in the source | "The proof of Theorem 1.4 implies that slightly stronger results for MCSP$^{SAT}[2^{o(n)}]$ ..."; stronger than what, and which results: not stated in the source | "would separate NP and uniform $\mathsf{TC}^0$" | as M-2 |

Kind of statement, rows M-14 to M-19. Each is a sentence of the introduction, not
numbered, in the paper's own voice ("our results show" in M-14; "we show" in M-15; "we
can conclude" in M-16; "The proof of Theorem 1.4 implies" in M-19). None of them gives a
proof. M-14 cites no theorem. M-15 follows "Theorem 1.7 strengthens several of the prior
magnification results in multiple ways. In particular, we show" (p. 4). M-16 and M-17
follow Theorem 1.4; M-18 follows Theorem 1.6. Scout's remark on M-14, no claim of the
paper: its nearest numbered statement is Theorem 1.4 bullet 3 (row M-4), which is for
search-MCSP$^A$ with $A\in\mathsf{PH}$ and depth $\mathrm{poly}(s(n))$; the paper does not
say how the sentence follows from it. Scout's remark on M-15: Theorem 1.7 bullet 5
(row M-11) with $p(N)=N^{\varepsilon'}$ has this form; the paper does not print that
choice. The lead-in to Theorem 1.4 (p. 3: "modest $\mathsf{TC}^0$ lower bounds for
MCSP$^{SAT}$ imply $\mathsf{NP}\not\subset\mathsf{TC}^0$, modest log-depth circuit lower
bounds imply $\mathsf{NP}\not\subset\mathsf{NC}^1$, and larger-depth circuit lower bounds
imply $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$") names no parameters and has no row.

The proof of Theorem 1.7 is omitted (p. 10: "each claim follows easily"). The paper
says the claims of Theorem 1.7 also hold for the search versions and for $A$-oracle
versions MKTP$^A$, MKtP$^A$ (p. 4, p. 10).

The unconditional constructions behind every row (proved, not thresholds):

| # | Statement, page | Construction |
| --- | --- | --- |
| M-U1 (proved) | Thm 1.1, p. 2; restated p. 6 | $s(n)\ge n$, $\ell(n)\ge s(n)^2$, both time-constructible; $A$ an arbitrary oracle. A uniform AC circuit family for MCSP$^A[s(n)]$ on $2^n$-bit inputs, of size $\tilde O(2^n\cdot s(n)^2)$ and depth $O(n/\log\ell(n))$, with $\Sigma_3\mathrm{SAT}^A$ oracle gates, each taking only $\tilde O(\ell(n))$ bits of input |
| M-U2 (proved) | Lemma 3.1, p. 6 | the same hypotheses. A uniform AC circuit family for MCSP$^A[s(n)]$ of size $\tilde O(2^n\cdot s(n)/\ell(n))$ and depth $O(n/\log\ell(n))$ with Circuit-Min-Merge$^A[s(n)]$ oracle gates, each taking only $\ell(n)$ bits of input. Example p. 7: for $s(n)\le O(2^{(1-\varepsilon)n/2})$ one may take $\ell(n)=2^{(1-\varepsilon)n}$ and the circuit has constant depth |
| M-U3 (proved) | Thm 1.2, p. 2; restated p. 8 | $s(n)\ge n$ time-constructible; $A$ arbitrary. A one-pass streaming algorithm for search-MCSP$^A[s(n)]$ on $2^n$-bit inputs, time $2^n\cdot\tilde O(s(n))$, update time $\tilde O(s(n)^2)$, space $\tilde O(s(n))$, with a $\Sigma_3\mathrm{SAT}^A$ oracle and queries of length $\tilde O(s(n))$ |
| M-U4 (proved) | Thm 3.2, Thm 3.3, p. 7; Thm 4.1, p. 8; Thm 4.2, p. 8; Thm 4.3, p. 9 | the analogues for MKTP$^A$ (size $\tilde O(N\cdot p(N)^2)$, depth $O(\log N/\log\ell(\log N))$, $\Sigma_3\mathrm{SAT}^A$ gates of input length $\ell(\log N)\cdot\mathrm{poly}(\log\log N)$), for MKtP$^A$ (a language $B\in\mathsf{TIME}[2^{O(p(N))}]^A$ in place of $\Sigma_3\mathrm{SAT}^A$), and the streaming versions. Theorem 4.1: an oracle $B_n:\{0,1\}^{t(n)}\to\{0,1\}^{t(n)}$ "whose output bits are computable in PH", with which search-MCSP$^A[s(n)]$ has a streaming algorithm in $O(2^n)$ time and $O(t(n))$ space, $t(n)=200s(n)\log s(n)$ |

## 7. MMW19: the quantifiers, in the source's order

- **M-1** (Thm 1.3): $\exists$ time-constructible $s(n)\ge n$ $\exists A\in\mathsf{PH}$.
- **M-2** (Thm 1.4 bullet 1): for $s(n)\ge n$ and $A\in\mathsf{PH}$ fixed in the preamble:
  $\exists\varepsilon>0\ \forall c\ge1$. The preamble's $s(n)$ does not appear in bullet 1
  (scout's remark).
- **M-3, M-4** (Thm 1.4 bullets 2, 3): for the $s(n)\ge n$ and $A\in\mathsf{PH}$ of the
  preamble; no further quantifier. Whether the $\mathrm{poly}$ is a fixed polynomial or
  any polynomial: not stated in the source.
- **M-5** (Thm 1.5): $\exists$ constructible $s(n)$ $\exists A\in\mathcal C$ $\forall c\ge1$.
- **M-6** (Thm 1.6): $\exists s(n)$ $\exists A\in\mathcal C$ $\forall c\ge1$.
- **M-7 to M-13** (Thm 1.7): $p(N)\ge\log N$ time-constructible, given. Bullets 2 and 7:
  $\exists\varepsilon>0\ \forall c\ge1$.
- **M-14**: $\varepsilon$ and $\delta$ are not quantified in the sentence. In the clause
  on [OPS18] just before it, "(for all $\varepsilon>0$)" is attached to the
  approximation problem.
- **M-15**: $\varepsilon$ not quantified in the sentence.
- **M-16, M-17**: "an $c\ge1$ and $A$ in the polynomial-time hierarchy": $\exists c\ge1$
  $\exists A\in\mathsf{PH}$; M-17: "arbitrary polylogs", no further quantifier.
- **M-18, M-19**: none stated.
- **M-U1, M-U2**: $\forall s(n)\ge n$, $\ell(n)\ge s(n)^2$ time-constructible, $\forall A$.

## 8. CJW19: the problems and models

All CJW19 pages are FOCS pages; "image" means read on a page image.

- **Classes** (p. 1241, image). $\mathsf{Circuit}[s]$ (also $\mathsf{SIZE}[s]$): "a family
  of (fan-in two) circuits of size at most $s(n)$"; size unit and basis: not stated in the
  source. $\mathsf{AC}_d[m][s]$: size $s(n)$, depth $d$, gates AND, OR, NOT, MOD$_m$,
  unbounded fan-in; size = gates. $\mathsf{TC}_d[s]$: threshold circuits of size $s(n)$,
  depth $d$; size = wires. $\mathsf{BP}[s]$: deterministic branching programs of size at
  most $s(n)$, defined by reference to [18, Chapter 1.3] = [Juk12]. Formulas: $U_2$
  (NOT, AND$(x,y)$, OR$(x,y)$), $B_2$ (all two-input Boolean functions), and
  $U_2$-formulas whose leaves may be constants or parities over input bits of arbitrary
  arity; size = number of leaves. Classes $U_2$-$\mathsf{Formula}[s]$
  ($=\mathsf{Formula}[s]$), $B_2$-$\mathsf{Formula}[s]$, $U_2$-$\mathsf{Formula}$-$\oplus[s]$.
  Depth of formulas: not stated in the source.
- **Uniformity.** Theorem I.6 is introduced as a result for "a variety of well-studied
  non-uniform models of computation" (p. 1242, image). For Theorem I.1 uniformity is not
  stated in the source; scout's reading: non-uniform ("a family of ... circuits").
- **$\exists\cdot\mathcal C$** (p. 1245, image): the languages $L$ with a relation
  $R\in\mathcal C$ such that $x\in L$ iff some $\mathrm{poly}(|x|)$-length $y$ has
  $R(x,y)$.
- **Sparse** (p. 1245, image): $L$ is $f(n)$-sparse if $|L_n|\le f(n)$. Sparsity of a
  function $f$: $|f^{-1}(1)|$ (p. 1247, image).
- **MCSP$[s(m)]$** (Definition II.1, p. 1245, image): $s(m)\ge m$ for all $m$; truth table
  of $n=2^m$ bits; "(fan-in two) Boolean circuit $C$ of size at most $s(m)$".
- **MKtP$[p(n)]$** (Definition II.2, p. 1245, image): $p(n)\ge\log n$; $x\in\{0,1\}^n$; is
  there a Turing machine of description length $c$ printing $x$ in at most $t$ steps
  with $c+\log t\le p(n)$.
- **search-MCSP, search-MKtP** (p. 1245, image): a witness circuit $C$ (or Turing machine
  $M$) is output when the answer is YES. Remark I.7 (p. 1242, image): one may require the
  lexicographically first one.
- **Zero-error average-case algorithm** (p. 1243, image): a deterministic algorithm with
  outputs in $\{0,1,?\}$, never incorrect, output ? with probability at most $1/n$ over
  uniform $n$-bit inputs; a circuit outputs two bits encoding $0,1,?$.
- **$\mathsf{TS}[T(n),S(n)]$** (p. 1242, image): languages decidable by $O(T(n))$-time
  $O(S(n))$-space algorithms. A RAM model is assumed for algorithms (p. 1245, image).

## 9. CJW19: the table

The last column gives the bound for the same problem in the same model, then,
marked, what the paper gives for another problem or model.

| # | Statement, page | Problem, parameters | Model; basis; measure; depth; uniformity | Threshold (assumed) | Conclusion | Best bound, as the paper reports |
| --- | --- | --- | --- | --- | --- | --- |
| J-1 | Thm I.1 item 1, p. 1241 (image); restated p. 1248 (image) | a family $\{L_\beta\}_{\beta\in(0,1)}$, $L_\beta$ a $2^{n^\beta}$-sparse language in $\mathcal C$, where $\exists\cdot\mathcal C=\mathcal C$ (e.g. $\mathsf{NP},\mathsf{MA},\mathsf{AM}$) | $\mathsf{Circuit}$; fan-in two; basis and size unit not stated in the source; no depth bound; uniformity not stated in the source (scout's reading: non-uniform) | $\exists\varepsilon>0\ \forall\beta$: $L_\beta\notin\mathsf{Circuit}[n^{1+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$ | Same family: not stated in the source. Other functions, same model, as the paper reports: "the best known explicit circuit size lower bound for NP (even $\mathsf E^{\mathsf{NP}}$) functions is only $(3+1/86-o(1))n$ [22]" (p. 1242, image; [22] = [FGHK16]); basis and size measure not stated in the source |
| J-2 | Thm I.1 item 2, p. 1241 | as J-1 | $U_2$-$\mathsf{Formula}$-$\oplus$; NOT, AND, OR, with constant or parity leaves of any arity; leaves; depth not stated in the source; uniformity as J-1 | $L_\beta\notin U_2$-$\mathsf{Formula}$-$\oplus[n^{1+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{Formula}[n^k]$ for all $k$ | Same family: not stated in the source. Other function, as the paper reports: MOD2-Inner-Product "satisfies the required lower bound in Item (3), even for $n^{2-\varepsilon}$ size [15]" (p. 1241, image; Item (3) there is the [2] = [OPS19] item for De Morgan formulas with unbounded XORs at the bottom layer, p. 1240; [15] = [Tal16]); "existing $n^{2-\varepsilon}$ lower bounds [15]" (p. 1242, image) |
| J-3 | Thm I.1 item 3, p. 1241 | as J-1 | $B_2$-$\mathsf{Formula}$; all two-input functions; leaves; depth not stated in the source; uniformity as J-1 | $L_\beta\notin B_2$-$\mathsf{Formula}[n^{2+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{Formula}[n^k]$ | Same family: not stated in the source. Other NP functions: "the state-of-the-art NP lower bounds ... for these models [11], [19], [20]" (p. 1242, image; = [Hås98], [Neč66], [IPS97]); values, model details and size measure not stated in the source |
| J-4 | Thm I.1 item 4, p. 1241 | as J-1 | $U_2$-$\mathsf{Formula}$; NOT, AND, OR; leaves; depth not stated in the source; uniformity as J-1 | $L_\beta\notin U_2$-$\mathsf{Formula}[n^{3+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{Formula}[n^k]$ | Same family: not stated in the source. Other functions, as the paper reports: "the $n^{3-o(1)}$ formula-size lower bounds have resisted improvement for over 20 years ([11], [12], [13], [14])" (p. 1241, image; = [Hås98], [Tal14], [DM18], [Bog18]); basis and functions not stated in the source |
| J-5 | Thm I.1 item 5, p. 1241 | as J-1 | $\mathsf{BP}$; deterministic; size as in [18] = [Juk12], not stated in the source; depth not stated in the source; uniformity as J-1 | $L_\beta\notin\mathsf{BP}[n^{2+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{BP}[n^k]$ | as J-3 |
| J-6 | Thm I.1 item 6, p. 1241 | as J-1 | $\mathsf{AC}_{d+2}[m]$; AND, OR, NOT, MOD$_m$, unbounded fan-in; gates; depth $d+2$; uniformity as J-1 | $L_\beta\notin\mathsf{AC}_{d+2}[m][n^{1+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{AC}_d[m][n^k]$ for all $k$, all constants $d$, all even $m\ge2$ | as J-3 |
| J-7 | Thm I.1 item 7, p. 1242 (image) | as J-1 | $\mathsf{TC}$; threshold gates; wires; depth $d+O(\log 1/\varepsilon)$; uniformity as J-1 | $L_\beta\notin\mathsf{TC}_{d+O(\log1/\varepsilon)}[n^{1+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{TC}_d[n^k]$ for all $k$, all constants $d$ | as J-3 ([20] = [IPS97] is cited, no value) |
| J-8 | Thm I.2 bullet 1, p. 1242 (image); restated p. 1249 (text) | as J-1 | deterministic algorithms, RAM (p. 1245); time and space, with advice; a uniform algorithm with advice; basis and depth not applicable | $\exists\varepsilon>0\ \forall\beta$: $L_\beta$ not computable by an $n^{1+\varepsilon}$-time $n^\varepsilon$-space deterministic algorithm with $n^\varepsilon$ advice bits | $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$ | Same family: not stated in the source. Another language, proved in the paper: Thm I.3 (row J-P1): a $(2^{n^\varepsilon}\cdot n)$-sparse language in time $n^{1+\varepsilon}\cdot\mathrm{polylog}(n)$ that no $n^{1+\varepsilon}$-time deterministic algorithm with $n^\varepsilon$ advice bits computes (p. 1242) |
| J-9 | Thm I.2 bullet 2 | as J-1 | randomized algorithms; time $O(n)$; $n^\varepsilon$ advice; $O(\log n)$ random bits; a uniform algorithm with advice; basis and depth not applicable | $L_\beta$ not computable that way | $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$ | not stated in the source |
| J-10 | Thm I.4, p. 1242 (image); restated p. 1249 (text) | a $2^{n^\varepsilon}$-sparse $L\in\mathsf{NP}$ | deterministic algorithms; time $\tilde O(n)$; $\tilde O(n^\varepsilon)$ advice bits; a uniform algorithm with advice; basis and depth not applicable | $\exists\varepsilon\in(0,1)$ and such an $L$ not computable by any $\tilde O(n)$-time deterministic algorithm with $\tilde O(n^\varepsilon)$ advice | $\mathsf{NP}\not\subset\mathsf{SIZE}(n\cdot\log^c n)$ for all $c\ge1$ | Same model: not stated in the source. For the conclusion's model: "a super-linear lower bound for NP (which is still notoriously open [22])" (p. 1242, image) |
| J-11 | Thm I.6 item 1, p. 1242 (image); restated p. 1250 (text) | search-MCSP$[s(m)]$; $n=2^m$; $m\le s(m)\le2^{(1-\Omega(1))m}$; $\mathcal C\in\{\oplus\mathsf P,\mathsf{PP},\mathsf{PSPACE}\}$ | $\mathsf{Circuit}$; fan-in two; basis and size unit not stated in the source; no depth bound; non-uniform (p. 1242) | search-MCSP$[s(m)]\notin\mathsf{Circuit}[n\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{Circuit}[\mathrm{poly}(n)]$ | Same problem and model: not stated in the source |
| J-12 | Thm I.6 item 2 | as J-11 | $U_2$-$\mathsf{Formula}$-$\oplus$; leaves; depth not stated in the source; non-uniform (p. 1242) | $\notin U_2$-$\mathsf{Formula}$-$\oplus[n\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$ | as J-11 |
| J-13 | Thm I.6 item 3 | as J-11 | $B_2$-$\mathsf{Formula}$; leaves; depth not stated in the source; non-uniform (p. 1242) | $\notin B_2$-$\mathsf{Formula}[n^2\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$ | as J-11 |
| J-14 | Thm I.6 item 4 | as J-11 | $U_2$-$\mathsf{Formula}$; leaves; depth not stated in the source; non-uniform (p. 1242) | $\notin U_2$-$\mathsf{Formula}[n^3\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$ | Same problem and model: not stated in the source. Other problem (Gap-MKtP), same model, as the paper reports (p. 1240, image): [2] (adapting [10]) = [OPS19] (adapting [HS17]) showed Gap-MKtP$[2^{\beta m},2^{\beta m}+O(m)]$ does not have De Morgan formulas of size $n^{2-\varepsilon}$ |
| J-15 | Thm I.6 item 5 | as J-11 | $\mathsf{BP}$; size as in [18]; depth not stated in the source; non-uniform (p. 1242) | $\notin\mathsf{BP}[n^2\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{BP}[\mathrm{poly}(n)]$ | as J-11 |
| J-16 | Thm I.6 item 6 | as J-11 | $\mathsf{AC}_{d+2}[m_\star]$; AND, OR, NOT, MOD$_{m_\star}$; gates; depth $d+2$; non-uniform (p. 1242) | $\notin\mathsf{AC}_{d+2}[m_\star][n\cdot\mathrm{poly}(s(m))]$ | $\mathcal C\not\subset\mathsf{AC}_d[m_\star][\mathrm{poly}(n)]$, all constants $d$, even $m_\star\ge2$ | as J-11 |
| J-17 | Thm I.6 item 7 | search-MCSP$[2^{\beta m}]$ | $\mathsf{TC}_{d+O(\log1/\varepsilon)}$; threshold gates; wires; non-uniform (p. 1242) | $\exists\varepsilon>0\ \forall$ small enough $\beta>0$: $\notin\mathsf{TC}_{d+O(\log1/\varepsilon)}[n^{1+\varepsilon}]$ | $\mathcal C\not\subset\mathsf{TC}_d[\mathrm{poly}(n)]$, all constants $d$ | as J-11 |
| J-18 | Thm I.6, "Moreover", p. 1242 | search-MKtP in place of search-MCSP, items 1 to 7 | as J-11 to J-17 | as J-11 to J-17 | the same with $\mathcal C=\mathsf{EXP}$ | Same problem: not stated in the source. Other problem (Gap-MKtP): as J-14 |
| J-19 | Thm I.8 bullet 1, p. 1243 (image); restated p. 1252 (text) | search-MCSP$[s(m)]$, $n=2^m$, $m\le s(m)\le2^{(1-\Omega(1))m}$, $\mathcal C\in\{\oplus\mathsf P,\mathsf{PP},\mathsf{PSPACE}\}$ | deterministic algorithms (RAM, p. 1245); time $n\cdot\mathrm{poly}(s(m))$, space $\mathrm{poly}(s(m))$, $\mathrm{poly}(s(m))$ advice bits; a uniform algorithm with advice; basis and depth not applicable | not computable that way | $\mathcal C\not\subset\mathsf{Circuit}[\mathrm{poly}(n)]$ | not stated in the source |
| J-20 | Thm I.8 bullet 2 | search-MKtP$[p(n)]$, $\log n\le p(n)\le n^{1-\Omega(1)}$ | as J-19 with $p(n)$ | not computable that way | $\mathsf{EXP}\not\subset\mathsf{Circuit}[\mathrm{poly}(n)]$ | not stated in the source |
| J-21 | Thm I.9, p. 1243 (image); restated p. 1250 (text) | $\{L_\beta\}_{\beta\in(0,1)}$, $L_\beta$ a $2^{n^\beta}$-sparse $\mathsf{NP}$ language | any circuit class $\mathscr C$ ("e.g., $\mathscr C$ could be Circuit, Formula, $\mathsf{AC}^0[6]$, etc."); basis, measure and depth those of $\mathscr C$; uniformity not stated in the source; zero-error average case | $\exists\varepsilon>0\ \forall\beta$: $L_\beta$ not solvable on average with zero error by $\mathscr C$-circuits of size $n^\varepsilon$ | $\mathsf{NP}\not\subset\mathscr C[n^k]$ for all $k$ | not stated in the source |
| J-22 | Thm I.10 bullet 1, p. 1243 (image); restated p. 1250 (text) | MCSP$[s(m)]$, $s(m)\ge m$, $n=2^m$ | as J-21 | not solvable on average with zero error by $\mathscr C[\mathrm{poly}(s(m))]$ | $\mathsf{NP}\not\subset\mathscr C[\mathrm{poly}(n)]$ | not stated in the source |
| J-23 | Thm I.10 bullet 2 | MKtP$[p(n)]$, $p(n)\ge\log n$ | as J-21 | not solvable on average with zero error by $\mathscr C[\mathrm{poly}(p(n))]$ | $\mathsf{EXP}\not\subset\mathscr C[\mathrm{poly}(n)]$ | not stated in the source |
| J-24 | unnumbered sentence of the introduction, p. 1243, right column, paragraph "Comparison with [1]" ([1] = [OS18]) (image) | MCSP$[m^k]$ on $n=2^m$, for some $k\ge1$: the problem of the [OS18] result named in the sentence before (scout's reading; the sentence itself does not name the problem) | $\mathsf{Circuit}$; fan-in two; basis and size unit not stated in the source; no depth bound; average case of a kind not stated in the sentence (Thm I.10 is zero-error); uniformity not stated in the source | "average-case lower bound against $\mathsf{Circuit}[2^{m^{o(1)}}]$" | "the same consequence $\mathsf{NP}\not\subset\mathsf{Circuit}[2^{n^{o(1)}}]$ still follows" | not stated in the source |

Kind of statement, row J-24: a sentence of the introduction, not numbered, in the paper's
voice: "our proof of Theorem I.10 can easily show (just plug in different parameters)
that ...". The paragraph says "We did not state a theorem comparable to this result."
No proof is printed. The [OS18] result it is compared with, as the paper reports: "if
for some $k\ge1,c>0$ MCSP$[m^k]$ is not solvable on average by $\mathsf{Circuit}[2^{cm}]$,
then $\mathsf{NP}\not\subset\mathsf{Circuit}[2^{n^{o(1)}}]$" (p. 1243). The same
paragraph says that Theorem I.10 gives the [OS18] consequence $\mathsf{NP}\not\subset
\mathsf{NC}^1$ "while only assuming the average-case lower bound against
$\mathsf{Formula}[\mathrm{poly}(m)]$"; that is row J-22 with $\mathscr C=\mathsf{Formula}$
and has no row of its own.

Proved bounds and constructions of CJW19 (not thresholds):

| # | Statement, page | Bound or construction |
| --- | --- | --- |
| J-P1 (proved bound) | Thm I.3, p. 1242 (image); proof in the Appendix, p. 1254 (text) | adaptation of [23] = [HS65]: $\forall\varepsilon\in(0,1)$ there is a $(2^{n^\varepsilon}\cdot n)$-sparse language in time $n^{1+\varepsilon}\cdot\mathrm{polylog}(n)$ not computable by any $n^{1+\varepsilon}$-time deterministic algorithm with $n^\varepsilon$ bits of advice |
| J-P2 (proved bound) | Thm I.5, p. 1242 (image); proof in the Appendix, pp. 1254-1255 (text) | $\forall c<\phi=(1+\sqrt5)/2$ there is a 1-sparse $L\in\mathsf{coNTIME}[n^{1+o(1)}]$ with $L\notin\mathsf{TS}[n^c,n^{o(1)}]$ |
| J-K (proved construction) | Thm III.4, p. 1247 (image) | for $f:\{0,1\}^n\to\{0,1\}$ of sparsity $S_{\mathrm{sparse}}$, $\log n\le\log S_{\mathrm{sparse}}\le n^{1-\Omega(1)}$: a function $H:\{0,1\}^{\Theta(\log S_{\mathrm{sparse}})}\to\{0,1\}$ computable in nondeterministic $O(n)$ time with one oracle query to $f$, and a deterministic $O(n)$-time algorithm $O_{\mathrm{det}}$ computing $f$ with $O(\log S_{\mathrm{sparse}})$ advice bits and $O(n/\log S_{\mathrm{sparse}})$ non-adaptive queries to $H$. "$O_{\mathrm{det}}$ can also be computed by a $O(n)$-size circuit with $O(n/\log S_{\mathrm{sparse}})$ $H$-oracle gates." Theorem III.6 (p. 1248, image): a randomized version, $O_{\mathrm{rand}}$ computing $f$ "(with one-sided error probability 0.01)" with $O(\log n)$ random bits, $O(\log S_{\mathrm{sparse}})$ advice bits and $O(1)$ non-adaptive queries to $H$ |
| J-K2 (proved construction) | Lemma V.1, p. 1251 (image) | there is a language $H\in\mathsf{EXP}$ (Algorithm 3) such that for any $p(n)\ge\log n$ a deterministic $O(n\cdot p(n))$-time algorithm $O_{\mathrm{det}}$ (Algorithm 4) computes search-MKtP$[p(n)]$ with oracle access to $H$, "only making non-adaptive queries to $H_t$ where $t=\Theta(p(n))$", with $O(p(n))$ bits of advice |
| J-K3 (proved construction) | Lemma V.2, p. 1251 (image) | there is a language $H\in(\Sigma_2\mathsf P)^{\oplus\mathsf P}$ (Algorithm 5) such that for any $s(m)\ge m$ a deterministic $n\cdot\mathrm{poly}(s(m))$-time algorithm $O_{\mathrm{det}}$ computes search-MCSP$[s(m)]$ with oracle access to $H$, "only making non-adaptive queries to $H_t$ where $t=\Theta(s(m)\log s(m))$", with $O(s(m)\log s(m))$ bits of advice |

Before Lemma V.1 the paper says, as it reports of MMW19 (p. 1250, text): "Prior work [3]
proved a similar result requiring (highly) adaptive query access; as far as we can tell,
their approach cannot be used to prove tight hardness magnification results for more
restricted classes such as branching programs and Boolean formulas, as in Theorem I.6."

## 10. CJW19: the quantifiers, in the source's order

- **J-1 to J-7** (Thm I.1): for $\mathcal C$ with $\exists\cdot\mathcal C=\mathcal C$:
  $\exists\varepsilon>0$ $\exists\{L_\beta\}_{\beta\in(0,1)}$, each $L_\beta$
  $2^{n^\beta}$-sparse in $\mathcal C$, and $\forall\beta$ [item hypothesis]; conclusion
  $\forall k$. Items 6 and 7: $\forall$ constants $d$ (and $\forall$ even $m\ge2$).
  "Moreover, the converse of each item above also holds, except for the last two"
  (p. 1242, image).
- **J-8, J-9** (Thm I.2): as Thm I.1; "Moreover, the converse of each item above also
  holds" (p. 1242).
- **J-10** (Thm I.4): $\exists\varepsilon\in(0,1)$ $\exists L$; conclusion $\forall c\ge1$.
- **J-11 to J-18** (Thm I.6): $\mathcal C$ and $s(m)$ with
  $m\le s(m)\le2^{(1-\Omega(1))m}$ given; no quantifier on the polynomial in
  $n\cdot\mathrm{poly}(s(m))$ is stated. Item 6: $\forall d$, even $m_\star\ge2$. Item 7:
  $\exists\varepsilon>0\ \forall$ small enough $\beta>0$; $\forall d$.
- **J-21** (Thm I.9): $\exists\varepsilon>0$ $\exists\{L_\beta\}$ $\forall\beta$.
- **J-22, J-23** (Thm I.10): $s(m)\ge m$, resp. $p(n)\ge\log n$, given.
- **J-24**: $\exists k\ge1$ for the problem (from the [OS18] statement, scout's reading);
  the $o(1)$ in $2^{m^{o(1)}}$ and in $2^{n^{o(1)}}$ is not quantified in the source.
- **J-K2, J-K3** (Lemmas V.1, V.2): $\exists H$ $\forall p(n)\ge\log n$ (resp.
  $\forall s(m)\ge m$).

## 11. Barriers: what each paper says

**MMW19.**

- Natural proofs. p. 2 (image): the Natural Proofs barrier [RR97] "strongly suggests
  that MCSP$[n^c]$ is *not* in P for sufficiently large $c$"; footnote 1: if
  MCSP$[n^c]\in\mathsf P$ for all $c\ge1$, there are P-natural properties useful against
  $\mathsf P/\mathrm{poly}$. p. 5 (image): the consequences of the paper are "not the sort
  of barrier that arises with relativization [BGS75], natural proofs [RR97], and
  algebrization [AW09]".
- Relativization. p. 5: the sentence above, with "(a relativizing/algebrizing proof
  *cannot* resolve P vs NP)". Theorems 1.1 and 1.2 hold for "an arbitrary oracle" $A$
  (p. 2). The paper draws no conclusion about relativization from this (scout's
  reading).
- Locality. Not mentioned (the word does not occur; extracted-text search). Related:
  p. 5: "our main results are not implications per se, but rather unconditional
  constructions of fast algorithms and circuits with short calls to $\Sigma_3SAT$".
  Scout's remark: Theorem 1.1 and Lemma 3.1 are constructions with oracle gates of small
  fan-in, the kind that the locality barrier of CHO+20 speaks of; the paper does not
  draw that link. p. 10, Conclusion: "it does not seem right to call our results a
  'barrier'".

**CJW19** (FOCS pages).

- Natural proofs. p. 1241 (image): the natural proof barrier [16], [17] = [RR97], [NR04];
  "It has been argued that hardness magnification results offer a way to bypass the
  natural proofs barrier"; a proof by magnification "would violate the 'largeness
  condition' of natural proofs". p. 1241 (image): understanding which properties suffice
  "may in turn inspire a new barrier to circuit lower bounds".
- Relativization: not mentioned (FOCS text search for "relativ" and "algebriz": the only
  hits are "relative distance").
- Locality: not mentioned (FOCS text search for "local": the only hit is a reference
  title, p. 1254).

**CJW20** (STOC pages unless marked).

- Natural proofs, relativization, algebrization. p. 1335 (image): "Well-known complexity
  barriers [1, 14, 56]" = [AW09], [BGS75], [RR97]; [14] is "Relativizations of the P =?
  NP question" in the reference list (text). Nothing more in the STOC text.
- Locality. p. 1337 (image): [18] = [CHO+20] formulated "The Locality Barrier": (a) almost
  all current lower bound proofs (random restrictions, polynomial approximation, etc.)
  satisfy a certain property; (b) proofs with that property cannot give the lower bounds
  for MCSP or MKtP that magnification needs. "It is discussed in [18] (HM Frontier D)
  that our magnification result for probabilistic formulas is also subject to this
  barrier" (as the paper reports).
- ECCC only (ECCC Section 7, p. 26, image in run 1; STOC has no Section 7). "As far as we
  can tell, the standard barriers such as diagonalization [BGS75], algebrization [AW09],
  and natural proofs [RR97] do not directly stand in the way" of open problems (1) to (3);
  ECCC calls [BGS75] "diagonalization" there. Footnote 9: problem (1) "would apparently
  violate the largeness condition of natural proofs"; none of the three tasks
  "apparently fit within the framework of natural proofs". The locality barrier
  "suggests that inherently new techniques are required to resolve question (1) above.
  However, its results do not apply to questions such as (2) and (3)" (as ECCC reports of
  [CHO+20]).

## 12. Where a later paper says it improves, corrects or supersedes an earlier one

- **CJW19 on MMW19** (FOCS pages).
  - p. 1240 (image), item 1 of three "representative results": "If MCSP$[2^{\beta m}]$
    doesn't have $n^{1+\varepsilon}$ size circuits on input of length $n=2^m$, then
    $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ [3]", under "there is an
    $\varepsilon>0$ such that for all small enough constants $\beta>0$" (as the paper
    reports; [3] = [MMW19]).
  - p. 1242 (image): with $L_\beta=$ MCSP$[2^{0.99\beta n}]$ and $\mathcal C=\mathsf{NP}$
    in Theorem I.1, "we recover a main result of [3], although with a weaker (yet still
    very strong) consequence $\mathsf{NP}\not\subset\mathsf{Circuit}[n^k]$ for all $k$".
  - p. 1243 (image), paragraph "Comparison with Previous Works on MKtP": "[3] improve some
    of these results, by showing that the same lower bounds on exact search-MKtP problem
    already yield similar consequences", with footnote 1: "They also considered the oracle
    version of search-MKtP, which we do not discuss." The next sentence: "In particular,
    Item (1) and (a weaker version of) Items (6) and (7) in our Theorem I.6 were already
    proved by [3]." Scout's reading, from its place in the MKtP paragraph: the items meant
    are those of the search-MKtP form of Theorem I.6 ($\mathcal C=\mathsf{EXP}$, row
    J-18). Then: MMW19's techniques "are not fine-grained enough to apply to more
    restricted models such as BP or Formula, or fixed depth circuits such as
    $\mathsf{AC}_d[m]$ and $\mathsf{TC}_d$"; footnote 2: they "seem to inherently induce
    at least a multiplicative constant factor increase in the depth". "Our results on
    MKtP improve both of them" ([1], [2] and [3]).
  - p. 1243 (image), paragraph "Comparison with Previous Works on MCSP": [2] show that
    $n^{1+\varepsilon}$-size lower bounds for approximating MCSP$[2^{\beta m}]$ with
    multiplicative error $O(m)$ (for all small $\beta>0$) would imply
    $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$; "[3] improve that by showing the same
    lower bounds on exact search-MCSP$[2^{\beta m}]$ suffice (that is, they already proved
    Item (1) of Theorem I.6)" (as the paper reports).
  - p. 1250 (text): MMW19's result analogous to Lemma V.1 requires "(highly) adaptive
    query access" (Section 9, after J-K3).
- **What MMW19 itself prints on the MCSP form** (corrected in run 2, after the audit of
  run 1). MMW19 prints, in its own voice, an unnumbered sentence (p. 3, row M-14): exact
  MCSP$[2^{\varepsilon n}]$, written without "search-" and without an oracle, with
  $N^{1+\delta}$-size $N^\delta$-depth circuits, gives $\mathsf{NP}\not\subset
  \mathsf P/\mathrm{poly}$. Its numbered Theorem 1.4 bullet 3 (row M-4) is for
  search-MCSP$^A$, $A\in\mathsf{PH}$, depth $\mathrm{poly}(s(n))$; its abstract bullet 2
  has $\tilde O(1)$ depth (Section 14). Scout's remark: the form that CJW19 (p. 1240) and
  CJW20 (p. 1337) attribute to MMW19 has no depth bound; I found no depth-free MCSP
  statement in MMW19 (pp. 1-10 read on images; text search for "P/poly"). Whether the
  depth-free form follows from what MMW19 prints: not stated in any of the three
  sources.
- **CJW19 on others.** p. 1242 (image): [21] = [CMMW19] proved a result similar to item 1
  of Theorem I.1 "but with the much weaker consequence $\mathsf{NEXP}\not\subset
  \mathsf P/\mathrm{poly}$" (as the paper reports). p. 1243 (image): Theorem I.10 against
  [1] = [OS18] on average-case lower bounds; rows J-22 and J-24.
- **CJW20 on CJW19** (STOC pages). p. 1337 (image): "Most recently, the reference [19]
  proves Theorem 1.3 for deterministic formula lower bounds of size $n^{3+\varepsilon}$;
  we generalize their results for probabilistic formula lower bounds of size
  $n^{2+\varepsilon}$". Theorem 1.3 is headed "adapting [19]" (p. 1336); its proof sketch
  says it is "a minor adaptation of the main results in [19]" (p. 1345). "Theorems 1.3
  and 1.5 improve both of these results" (p. 1337): the threshold $n^{3+\varepsilon}$
  for MKtP$[n^{o(1)}]$ of [19, 54, 55] and the bound $n^{2-\varepsilon}$ of [32, 54].
- **CJW20 on MMW19.** p. 1337 (image): "[46] show MCSP$[n^{o(1)}]\notin\mathsf{SIZE}
  [n^{1+\varepsilon}]$ implies $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$, and it is
  not hard to establish an $\Omega(n)$-size lower bound for MCSP$[n^{o(1)}]$" (the clause
  on [46] as the paper reports; [46] = [MMW19]). Scout's remark: as for CJW19's report
  above; MMW19's own nearest statement is row M-14, with depth $N^\delta$.
- **CJW20 on others.** p. 1337: Theorem 1.5 "generalizes $n^{2-\varepsilon}$-size formula
  lower bounds for MCSP [32, 54, 55] on larger circuit sizes". p. 1339 (image): the
  generator "improves generators implicit in [54] which have $O(\log^2 n)$ seed length".
  ECCC Remark 5.4 (ECCC p. 22, image in run 1; ECCC only): the assumption $s\ge n$ of
  [CKLM19] "can be weakened to $s\ge n^\delta$ ... without affecting the original proof".
- **MMW19 on others.** Abstract (p. 1): "We strengthen these results in several
  directions" ([OS18], [OPS18]). p. 4: "Theorem 1.7 strengthens several of the prior
  magnification results"; in particular, lower bounds for exact MKtP against
  $N^{1+\varepsilon}$-size $N^\varepsilon$-depth circuits already give
  $\mathsf{EXP}\not\subset\mathsf P/\mathrm{poly}$ (row M-15). p. 4 (image): "[OPS18] also
  show other interesting connections of MKtP to other classes, e.g., $B_2$ and $U_2$
  formula lower bounds and AND-THR-THR-XOR circuit lower bounds, which we do not discuss
  here. Our techniques do not seem to apply to these cases." p. 3: comparison with
  [AK10]: "The first bullet of Theorem 1.4 manages to prove an analogous result for some
  problems in PH!"
- **Corrections.** None of the three papers says that it corrects an earlier one (scout's
  reading of the passages above).
- **Questions called open, and whether the same paper settles them.** MMW19 p. 3: lower
  bounds for $O(N)$-size $O(\log N)$-depth circuits remain "an open challenge"; p. 10:
  four questions (the moral; sparse problems; bounded nondeterminism; truth tables in
  other orders). None is settled later in MMW19 (scout's reading of pp. 3-10). On sparse
  problems MMW19 writes "as far as we can tell, sparsity does not seem to be enough to
  yield such results" (p. 10). Scout's remark: CJW19's main theorem concerns all sparse
  $\mathsf{NP}$ languages; CJW19 does not say, in the parts read, that it answers this
  question of MMW19. CJW19 Section VI (p. 1252, text): two open problems, not settled in
  CJW19. CJW20: the three open problems of ECCC Section 7 (ECCC p. 26) are ECCC only.
  STOC p. 1347 (image) calls explicit obstructions against $cn$-size $B_2$-formulas or
  branching programs for every constant $c\ge1$ "One interesting open problem"; not
  settled in CJW20.

## 13. Seed check

Verdicts are for what the version read of MMW19, CJW19 and CJW20 prints. One rule for
all parts: "confirmed" needs a statement printed in the paper's own voice (a theorem, a
lemma, or a sentence such as "our results show"). A part that these papers print only as
a report of another paper gets "not found", and the report is recorded with its place.
Each part has exactly one verdict; the parts of a sentence together make the whole
sentence.

### 13.1 `e2/STATE.md` N13

N13 names Oliveira, Pich, Santhanam 2021 as its source. That paper is not one of the
three; M-04 checks N13 against it.

| Sentence | Part | Verdict |
| --- | --- | --- |
| Status line: "To be sourced; abstract. Source: Oliveira, Pich, Santhanam 2021." | whole | not found in these three papers. They cite earlier versions of a paper with the same title: CJW19 as [2], CCC 2019, pp. 27:1-27:29 (FOCS reference list, text); MMW19 as [OPS18] (reference list, extracted text). CJW20's entry [54] was not checked beyond its opening line (Oliveira, Pich, Santhanam, 2019, "Hardness Magnifi-") |
| 1: "With $N=2^n$ the input length, and for a gap version of the problems named: a bound $N^{1+\varepsilon}$ for circuits (Gap-MCSP) gives $\mathsf{NP}\not\subseteq\mathsf P/\mathrm{poly}$." | (a) "With $N=2^n$ the input length," | not found as a statement about the gap problems. Notation only: MMW19 writes $N=2^n$ for the truth-table length (p. 1; p. 3, "inputs of length $N=2^n$"); CJW19 and CJW20 write $n=2^m$ (CJW19 p. 1241; CJW20 p. 1340) |
| | (b) "and for a gap version of the problems named:" | not found as a statement of the three papers. None of them states a magnification theorem for Gap-MCSP or an approximate MCSP in its own voice. Reports of gap or approximate forms: MMW19 p. 3, [OPS18], "$O(n)$-approximation to MCSP$[2^{\varepsilon n}]$ (for all $\varepsilon>0$)"; CJW19 p. 1243, [2] = [OPS19], "approximating MCSP$[2^{\beta m}]$ with multiplicative error $O(m)$ (for all small $\beta>0$)" (both as the paper reports). CJW20 proves a gap form of a lower bound, not of a threshold (Thm 5.2, row P-3) |
| | (c) "a bound $N^{1+\varepsilon}$ for circuits (Gap-MCSP) gives $\mathsf{NP}\not\subseteq\mathsf P/\mathrm{poly}$." | not found for Gap-MCSP as a statement of the three papers. The nearest statement in a paper's own voice: MMW19 p. 3 (row M-14, image): "our results show $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ follows from $N^{1+\delta}$-size $N^\delta$-depth circuit lower bounds on exactly solving MCSP$[2^{\varepsilon n}]$": exact MCSP, not a gap version, with a depth bound $N^\delta$, an unnumbered sentence without proof. The numbered MMW19 statement is Thm 1.4 bullet 3 (row M-4: search-MCSP$^A$, $A\in\mathsf{PH}$, size $N\cdot\mathrm{poly}(s(n))$, depth $\mathrm{poly}(s(n))$). CJW19 Thm I.1 item 1 (row J-1) concludes only $\mathsf{NP}\not\subset\mathsf{Circuit}[n^k]$ for all $k$. Reports with the size $N^{1+\varepsilon}$ and this conclusion: for approximate MCSP, [OPS18] (MMW19 p. 3) and [2] = [OPS19] (CJW19 p. 1243); for MCSP without depth bound, attributed to MMW19 by CJW19 (p. 1240) and CJW20 (p. 1337) (Section 12) |
| 2: "For Gap-MKtP: $N^{1+\varepsilon}$ for $\mathsf{TC}^0$, $N^{2+\varepsilon}$ for formulas over the full binary basis, $N^{3+\varepsilon}$ for De Morgan formulas, $N^{2+\varepsilon}$ for branching programs each give that $\mathsf{EXP}$ is outside the polynomial-size class of that model." | (a) "For Gap-MKtP: $N^{1+\varepsilon}$ for $\mathsf{TC}^0$" | not found for Gap-MKtP as a statement of the three papers. Nearest statements in a paper's own voice: MMW19 Thm 1.7 bullet 7 (row M-13): exact MKtP$[N^{\varepsilon/c}]$, $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$, gives $\mathsf{EXP}\not\subset\mathsf{TC}^0$; CJW19 Thm I.6 item 7 with "Moreover" (row J-18): search-MKtP, $\mathsf{TC}_{d+O(\log1/\varepsilon)}[n^{1+\varepsilon}]$ (wires), gives $\mathsf{EXP}\not\subset\mathsf{TC}_d[\mathrm{poly}(n)]$. Reports: MMW19 p. 4, [OPS18] for every class $\mathcal C\subset\mathsf P/\mathrm{poly}$ with Gap-MKtP$[N^\varepsilon,N^\varepsilon+c\log N]$ (row M-13); CJW19 p. 1244 (image): [2] "also apply sparse $\mathsf{TC}^0$-computable error correcting codes to prove hardness magnification results for $\mathsf{TC}^0$", no values |
| | (b) "$N^{2+\varepsilon}$ for formulas over the full binary basis" | not found for Gap-MKtP as a statement of the three papers. Nearest in a paper's own voice: CJW19 Thm I.6 item 3 with "Moreover" (row J-18): search-MKtP $\notin B_2$-$\mathsf{Formula}[n^2\cdot\mathrm{poly}(p)]$ gives $\mathsf{EXP}\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$; scout's remark: the threshold there is $n^2\cdot\mathrm{poly}(s(m))$, not $n^{2+\varepsilon}$. Reports: MMW19 p. 4 (image): [OPS18] "also show other interesting connections of MKtP to other classes, e.g., $B_2$ and $U_2$ formula lower bounds", no values; CJW19 p. 1243: [2] generalize the [1] connection "to other computational models listed in Theorem I.6", no values |
| | (c) "$N^{3+\varepsilon}$ for De Morgan formulas" | not found as a statement of the three papers in their own voice for Gap-MKtP. Reports: CJW19 p. 1240 (image), item 2 of the representative results: "If Gap-MKtP$[2^{\beta m},2^{\beta m}+O(m)]$ doesn't have $n^{3+\varepsilon}$ size De Morgan formulas on input of length $n=2^m$, then $\mathsf{EXP}\not\subset\mathsf{NC}^1$ [2]", under "there is an $\varepsilon>0$ such that for all small enough constants $\beta>0$"; CJW20 p. 1337 (image): "In [19, 54, 55] it is shown that an $n^{3+\varepsilon}$-size formula lower bound for MKtP$[n^{o(1)}]$ implies $\mathsf{EXP}\not\subset\mathsf{NC}^1$". Nearest in a paper's own voice: CJW19 Thm I.6 item 4 with "Moreover" (row J-18), search-MKtP $\notin U_2$-$\mathsf{Formula}[n^3\cdot\mathrm{poly}(p)]$; CJW20's own threshold for probabilistic formulas is $n^{2+\varepsilon}$ (row C20-2) |
| | (d) "$N^{2+\varepsilon}$ for branching programs" | not found for Gap-MKtP as a statement of the three papers. Nearest in a paper's own voice: CJW19 Thm I.6 item 5 with "Moreover" (row J-18): search-MKtP $\notin\mathsf{BP}[n^2\cdot\mathrm{poly}(p)]$ gives $\mathsf{EXP}\not\subset\mathsf{BP}[\mathrm{poly}(n)]$. Reports: as in 2(b), no values |
| | the shared predicate "each give that $\mathsf{EXP}$ is outside the polynomial-size class of that model" | not found for Gap-MKtP as a statement of the three papers (it is the conclusion of the parts above). For the nearest statements of 2(a) to 2(d) the conclusion is as stated in each: $\mathsf{EXP}$ outside the polynomial-size class of the model, except that J-18 items 3 and 4 conclude $\mathsf{EXP}\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$ (De Morgan formulas) also for the $B_2$ threshold |
| 3: "These concern $\mathsf{NP}$ and $\mathsf{EXP}$, not $\mathsf P$." | whole | not found (the sentence is about the thresholds of the seed's source). Recorded, not a verdict: MMW19 Thm 1.3 and 1.5 conclude $\mathsf P\ne\mathsf{NP}$ and $\mathsf P\ne\mathcal C$ (rows M-1, M-5); CJW20 Prop. 1.13 concludes a function in $\mathsf P$ outside $\mathcal C$ from an explicit obstruction (row C20-13) |

### 13.2 `e2/STATE.md` N14, sentences 1 and 2

| Sentence | Verdict |
| --- | --- |
| 1: "The problems that magnify have, without any assumption, small circuits once oracle gates of small fan-in are allowed." | corrected, to what the three papers prove, unconditionally. MMW19: MCSP$^A[s(n)]$ has uniform AC circuits of size $\tilde O(2^n s(n)^2)$ and depth $O(n/\log\ell(n))$ with $\Sigma_3\mathrm{SAT}^A$ oracle gates of fan-in $\tilde O(\ell(n))$, for $s(n)\ge n$, $\ell(n)\ge s(n)^2$, any oracle $A$ (Thm 1.1, p. 2); with Circuit-Min-Merge$^A$ gates of fan-in $\ell(n)$, size $\tilde O(2^n s(n)/\ell(n))$ (Lemma 3.1, p. 6); the analogues for MKTP$^A$ and MKtP$^A$ (Thms 3.2, 3.3, p. 7). CJW19: every $f$ on $n$ bits of sparsity $S$ with $\log n\le\log S\le n^{1-\Omega(1)}$ has an $O(n)$-size circuit with $O(n/\log S)$ oracle gates for a function $H$ on $\Theta(\log S)$ bits (Thm III.4, p. 1247), and a randomized version with $O(1)$ queries (Thm III.6, p. 1248); search-MKtP$[p(n)]$ is computed by a deterministic $O(n\cdot p(n))$-time algorithm with non-adaptive queries of length $\Theta(p(n))$ to some $H\in\mathsf{EXP}$ and $O(p(n))$ advice bits (Lemma V.1, p. 1251); search-MCSP$[s(m)]$ by an $n\cdot\mathrm{poly}(s(m))$-time algorithm with non-adaptive queries of length $\Theta(s(m)\log s(m))$ to some $H\in(\Sigma_2\mathsf P)^{\oplus\mathsf P}$ and $O(s(m)\log s(m))$ advice bits (Lemma V.2, p. 1251). CJW19 says MMW19's similar result needs "(highly) adaptive query access" (p. 1250). CJW20 restates the randomized form as Thm 5.1 (p. 1345), "adapted" from CJW19. The oracle gates compute hard functions ($\Sigma_3\mathrm{SAT}^A$; $H$ in nondeterministic linear time with an $f$-oracle; $H\in\mathsf{EXP}$; $H\in(\Sigma_2\mathsf P)^{\oplus\mathsf P}$). Scout's reading: Lemmas V.1 and V.2 state algorithms with oracle queries, not circuits with oracle gates; the paper turns them into circuits only inside the proof of Thm I.6, after replacing $H$ under the hypothesis (p. 1251). None of the three states the property for "the problems that magnify" as a class |
| 2: "The usual lower-bound techniques for weak models extend to circuits with such gates." | not found in these papers as a statement they prove. CJW20 reports the locality barrier of [18] = [CHO+20] (p. 1337, Section 11): "almost all current lower bound proofs (random restrictions, polynomial approximation, etc.) satisfy a certain property"; the property is not named in CJW20 |

### 13.3 `e2/BOARD.md` section 6.1, seed rows

The two rows that cite N13 get one verdict per cell. The other five rows get one verdict
each: whether one of the three papers states a threshold or a bound for that problem in
that model. The rows are not rewritten.

Row "$\mathsf{NC}^1$ against $\mathsf{EXP}$ | Gap-MKtP | formulas, leaves |
$N^{2+\varepsilon}$ full basis; $N^{3+\varepsilon}$ De Morgan (N13) | as the paper
reports | $\varepsilon$".

| Cell | Verdict |
| --- | --- |
| Separation | confirmed: CJW20 Thm 1.3(2) and 1.4(2) conclude $\mathsf{EXP}\not\subset\mathsf{NC}^1$ (p. 1336, rows C20-2, C20-5); MMW19 Thm 1.7 bullet 6 the same (p. 4, row M-12); CJW19 Thm I.6 "Moreover" concludes $\mathsf{EXP}\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$ (p. 1242, row J-18) |
| Problem "Gap-MKtP" | not found as the problem of a threshold statement of the three papers in their own voice. Their own thresholds are for MKtP$[n^\alpha]$ and MKtP$[(\log n)^d]$ (CJW20), search-MKtP (CJW19), MKtP and MKTP (MMW19). Reported for Gap-MKtP: CJW19 p. 1240, [2] = [OPS19] (13.1, 2(c)) |
| Model and measure "formulas, leaves" | confirmed: probabilistic De Morgan formulas, leaves (CJW20 pp. 1336, 1340); $U_2$, $B_2$ and $U_2$-with-parity-leaves formulas, leaves (CJW19 p. 1241) |
| Threshold "$N^{2+\varepsilon}$ full basis; $N^{3+\varepsilon}$ De Morgan" | not found with these exponents as a statement of the three papers in their own voice. Their own: $B_2$-$\mathsf{Formula}[n^2\cdot\mathrm{poly}(p)]$ and $U_2$-$\mathsf{Formula}[n^3\cdot\mathrm{poly}(p)]$ for search-MKtP (CJW19, row J-18); $n^{2+\varepsilon}$ for probabilistic De Morgan formulas (CJW20, row C20-2). Reported: $n^{3+\varepsilon}$ De Morgan for Gap-MKtP (CJW19 p. 1240) and for MKtP$[n^{o(1)}]$ (CJW20 p. 1337) |
| Best proved "as the paper reports" | corrected (the cell is a placeholder): CJW20 proves no probabilistic formulas of size $n^{2-K/\log\log n}/t(n)$ for MKtP$[t(n)]$, $c\log n<t(n)\le n/20$ (Thm 1.5(1), p. 1336, row P-1), with a gap form (Thm 5.2, p. 1346, row P-3). As the papers report: MKtP$[\mathrm{polylog}(n)]$ has no $n^{2-\varepsilon}$-size formulas [32, 54] (CJW20 p. 1337); Gap-MKtP$[2^{\beta m},2^{\beta m}+O(m)]$ has no De Morgan formulas of size $n^{2-\varepsilon}$ [2] adapting [10] (CJW19 p. 1240) |
| Gap "$\varepsilon$" | corrected: CJW20 p. 1337 (image) says that before it "the 'gap' between the magnification threshold and known lower bounds was $n^{3+\varepsilon}$ versus $n^{2-\varepsilon}$", and that Theorems 1.3 and 1.5 "show an arbitrarily small gap between the magnification threshold and known lower bounds for probabilistic formulas" |

Row "$\mathsf P/\mathrm{poly}$ against $\mathsf{NP}$ | Gap-MCSP | circuits, gates |
$N^{1+\varepsilon}$ (N13) | linear | $\varepsilon$".

| Cell | Verdict |
| --- | --- |
| Separation | confirmed: MMW19 Thm 1.4 bullet 3 (p. 3, row M-4) and the p. 3 sentence (row M-14) conclude $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ |
| Problem "Gap-MCSP" | not found as the problem of a statement of the three papers in their own voice: MMW19's are for search-MCSP$^A$ (M-4) and exact MCSP$[2^{\varepsilon n}]$ (M-14). Reported for approximate MCSP: MMW19 p. 3 ([OPS18]) and CJW19 p. 1243 ([2] = [OPS19]) (13.1, 1(b)) |
| Model and measure "circuits, gates" | not found without a depth bound as a statement of the three papers in their own voice for this separation: MMW19's own statements bound the depth: $N^\delta$ (M-14) and $\mathrm{poly}(s(n))$ (M-4); their basis and size measure are not stated in the source. CJW19's $\mathsf{Circuit}$ has no depth bound and no stated unit (p. 1241), but its Thm I.1 item 1 concludes only $\mathsf{NP}\not\subset\mathsf{Circuit}[n^k]$ for all $k$ (row J-1) |
| Threshold "$N^{1+\varepsilon}$" | confirmed as a size bound, in MMW19's own sentence for exact MCSP$[2^{\varepsilon n}]$ with depth $N^\delta$ (p. 3, row M-14, image). Without a depth bound it is printed only as reports: for approximate MCSP ([OPS18], MMW19 p. 3; [2], CJW19 p. 1243) and for MCSP as attributed to MMW19 (CJW19 p. 1240; CJW20 p. 1337) |
| Best proved "linear" | confirmed in CJW20's own voice, without proof: "it is not hard to establish an $\Omega(n)$-size lower bound for MCSP$[n^{o(1)}]$" (p. 1337, image). For explicit functions, as the papers report: $(3+1/86-o(1))n$ for NP (even $\mathsf E^{\mathsf{NP}}$) functions [22] = [FGHK16] (CJW19 p. 1242); $5\cdot n$ for De Morgan circuits [38, 41] and $(3+1/86)\cdot n$ for $B_2$-circuits [24] (CJW20 footnote 4, p. 1337) |
| Gap "$\varepsilon$" | not found as a statement of the three papers. Scout's remark: between a linear bound and $N^{1+\varepsilon}$ the exponents differ by $\varepsilon$ (arithmetic on the two cells). CJW20 p. 1337 (image) says, in its own voice: "in the case of general circuits, researchers have been stuck for decades on proving even a $6n$-size lower bound for De Morgan circuits, so an $n^{1+\varepsilon}$-size lower bound on MCSP seems *far*, relatively speaking" |

The other five rows.

| Seed row | Verdict |
| --- | --- |
| $\mathsf{TC}^0$ against $\mathsf{NC}^1$; formula evaluation; threshold circuits, depth $d$, wires | not found: no threshold for this separation and problem in the three papers. Nearby: CJW19 Thm I.1 item 7 (row J-7) gives $\mathcal C\not\subset\mathsf{TC}_d[n^k]$ for classes with $\exists\cdot\mathcal C=\mathcal C$, wires, depth $d+O(\log1/\varepsilon)$; MMW19 Thm 1.4 bullet 1 (row M-2) gives $\mathsf{NP}\not\subset\mathsf{TC}^0$. MMW19 p. 3 reports [AK10]: for some $\mathsf{NC}^1$ problems such as Boolean Formula Evaluation, no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$ circuits implies $\mathsf{NC}^1\not\subset\mathsf{TC}^0$, and SAT lacks $n^{1+1/(3d)}$-size $d$-depth uniform $\mathsf{TC}^0$ circuits (as the paper reports). CJW20 p. 1337 reports [9, 21] = [AK10, CT19] and the lower bounds [22, 36] = [CSS16, IPS97] without values |
| $\mathsf{NC}^1$ against $\mathsf P$; $T_{m,k}$; De Morgan formulas, depth | not found in the three papers |
| $\mathsf{NC}^1$ against $\mathsf P$; any function in $\mathsf P$; unbounded fan-in depth $d$, size | not found in the three papers |
| $\mathsf{NC}$ against $\mathsf P$; circuit evaluation; fan-in 2 | not found in the three papers |
| $\mathsf L$ against $\mathsf P$; tree evaluation; space | not found in the three papers |

## 14. Abstract against full text

- **CJW20, MCSP lower bound.** Abstract (p. 1335, image): "for some $c$, ...
  (MCSP$[(\log n)^c]$) does not have $n^{2-o(1)}$-size probabilistic formulas". Full text,
  Thm 1.5(2) (p. 1336): there are $c,d,K>0$ such that for $(\log n)^d<s(n)\le
  n/(200\log n)$, no probabilistic formulas of size $n^{2-K/\log\log n}/s(n)$. The
  abstract's $c$ is the theorem's $d$ (scout's reading).
- **CJW20, the consequences.** Abstract: an $n^{2+\varepsilon}$ lower bound for
  MCSP$[(\log n)^c]$ "(for any $\varepsilon>0$ and $c\ge1$) would imply ... NP does not
  have $n^k$-size formulas for all $k$, and #SAT does not have log-depth circuits". Full
  text: Thm 1.3(1) assumes the bound for MCSP$[n^\alpha]$ for all small $\alpha$ and
  concludes $\oplus\mathsf P\not\subset\mathsf{NC}^1$; Thm 1.4(1) assumes
  $n^2(\log n)^{f(n)}$ for MCSP$[(\log n)^d]$ and concludes $\oplus\mathsf P\not\subset
  \mathsf{NC}^1$. "$\mathsf{NP}$ does not have $n^k$-size formulas" is Thm 1.3(3), for
  sparse $\mathsf{NP}$ languages. "#SAT" occurs in the abstract only (STOC text search).
- **CJW20, QD item (a).** Abstract: for all $\alpha,\varepsilon>0$ a deterministic
  poly-time algorithm "finds satisfying assignments to every probabilistic formula of
  $n^{2-2\alpha-\varepsilon}$ size with at most $2^{n^\alpha}$ falsifying assignments".
  Full text, Thm 1.9: a hitting set for generalized probabilistic formulas of size
  $n^{2-K/\log\log n}/s(n)^2$ with $B(n)=2^{s(n)}$. The abstract's form is the case
  $s(n)=n^\alpha$ (scout's arithmetic; the full text does not print this case).
- **CJW20, QD item (b).** Abstract: such an algorithm for size $n^{2-\alpha+\varepsilon}$
  gives "a full derandomization of $\mathsf{NC}^1$ ... additively approximating the
  acceptance probability". Full text, Thm 1.10: the additive approximation needs the
  hypothesized algorithm to be black-box; without it the conclusion is the one-sided
  search for satisfying assignments.
- **CJW20, explicit obstructions.** Abstract: "for all $\varepsilon>0$, there is an
  explicit obstruction against $n^{2-\varepsilon}$-size formulas"; full text, Thm 1.14:
  size $n^{2-K/\log\log n}$. Abstract: equivalent to "E does not have $2^{o(n)}$-size
  formulas"; full text, Thm 1.15 item 3: some $\varepsilon>0$ and a function in
  $\mathsf E$ without $2^{\varepsilon n}$-size formulas, even infinitely often.
- **CJW20, versions.** The STOC abstract (p. 1335, image) has the same sentences as the
  ECCC abstract quoted in run 1; STOC labels the two QD items (a) and (b).
- **MMW19.** Abstract bullet 2: "If search-MCSP$[n^c]$ lacks $\tilde O(N)$-size,
  $\tilde O(1)$-depth circuits for a $c\ge1$, then $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$".
  Full text, Thm 1.4 bullet 3: search-MCSP$^A[s(n)]$ with $A\in\mathsf{PH}$, size
  $N\cdot\mathrm{poly}(s(n))$, depth $\mathrm{poly}(s(n))$; the p. 3 sentence (row M-14):
  exact MCSP$[2^{\varepsilon n}]$, size $N^{1+\delta}$, depth $N^\delta$. The abstract
  bullets 2 to 4 omit the oracle $A$. Whether $A$ may be trivial: not stated in the
  source.
- **MMW19.** Abstract bullet 4: "If there is an $\varepsilon>0$ such that for all $c\ge1$,
  search-MCSP$[2^{n/c}]$ does not have $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth
  $\mathsf{ACC}^0$ circuits, then $\mathsf{NP}\not\subset\mathsf{ACC}^0$". Full text,
  Thm 1.4 bullet 1: search-MCSP$^A[2^{\varepsilon n/c}]$ and $\mathsf{TC}^0$, with
  footnote 3 allowing "any other constant-depth circuit family, such as
  $\mathsf{AC}^0[6]$". The abstract has $2^{n/c}$; the theorem has $2^{\varepsilon n/c}$.
- **MMW19.** Abstract: "It is known that MCSP$[2^{\sqrt n}]$ does not have formulas of
  $N^{1.99}$ size [Hirahara and Santhanam, CCC 2017]". Not repeated in the body
  (extracted-text search for "1.99").
- **MMW19, Theorem 1.6.** Not abstract against text, but two statements of one theorem:
  $\mathcal C$ ranges over $\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE}$ on p. 3
  and over the same with $\mathsf{EXP}$ added in the restatement on p. 9 (both images).
- **CJW19.** Abstract (FOCS p. 1240, image): "suppose there is an $\varepsilon>0$ and a
  language $L\in\mathsf{NP}$ which is $2^{n^{o(1)}}$-sparse, and
  $L\notin\mathsf{Circuit}[n^{1+\varepsilon}]$". Full text, Thm I.1: a family
  $\{L_\beta\}_{\beta\in(0,1)}$, each $2^{n^\beta}$-sparse, with the hypothesis for all
  $\beta$.
- **CJW19.** Abstract (p. 1240): "if there is an $\varepsilon>0$ such that
  search-MCSP$[2^{\beta m}]$ does not have De Morgan formulas of size
  $n^{3+\varepsilon}$ for all constants $\beta>0$, then $\oplus\mathsf P\not\subset
  \mathsf{NC}^1$". Full text, Thm I.6 item 4: for $m\le s(m)\le2^{(1-\Omega(1))m}$,
  search-MCSP$[s(m)]\notin U_2$-$\mathsf{Formula}[n^3\cdot\mathrm{poly}(s(m))]$ gives
  $\mathcal C\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$,
  $\mathcal C\in\{\oplus\mathsf P,\mathsf{PP},\mathsf{PSPACE}\}$.

## 15. Read depth

- **CJW20.** Version read: STOC 2020 (DSpace 1721.1/137205.3). Read on page images, in
  full: pp. 1335-1341 and 1344-1347 (abstract, Section 1, Section 2, the opening of
  Section 3 with Theorems 3.1, 3.2 and Lemma 3.3, Section 4.1 from Lemma 4.2, Section
  4.2, Section 5, Section 6). Read in text only: p. 1343 (the deferral sentence for
  Theorem 4.1) and the reference entries named in Section 0.4. Not read: pp. 1342-1343
  (the proofs of Section 3), the rest of the reference list. ECCC only, read in run 1
  (ECCC TR20-065): footnote 6 (p. 4), the sentence on MKtP in P (p. 10), Remark 4.5
  (p. 19), Remark 5.4 and the proof of Theorem 5.5 (p. 22), the proof of Theorem 4.4
  (p. 18), Section 7 with footnote 9 (p. 26). Depth: sections.
- **MMW19** (author copy). Read: pp. 1-10 in full on page images (all sections, including
  the conclusion); pp. 3 and 4 read again on images in run 2. The reference list (pp.
  10-11) read only for the entries cited above. Depth: full text, except the reference
  list.
- **CJW19.** Version read: FOCS 2019. Read on page images: pp. 1240-1245 (abstract,
  Section I with all theorem statements and comparisons, Section II.A-B), p. 1247
  (Lemma III.3, Section III.B, Theorem III.4 with its proof), p. 1248 (Corollary III.5,
  Theorem III.6, the opening of Section IV), p. 1251 (Lemmas V.1, V.2). Read in text:
  pp. 1249-1250 and 1252 (restatements; the sentence before Lemma V.1; Section VI), pp.
  1254-1255 (the appendix statements), the reference entries named in Section 0.4. Not
  read: p. 1246 (Section II.C and Section III.A), p. 1253, the proofs of Sections IV and
  V beyond the statements, the appendix proofs. Depth: sections.
- Versions: DSpace copies of MMW19 and CJW19 identified by MD5; DSpace version 1 of CJW20
  compared with ECCC by a diff of extracted text (run 1); ECCC TR19-118 against FOCS and
  ECCC TR20-065 against STOC compared statement by statement (Section 0).

## 16. Not verified

- Formulas taken from extracted text only, not from page images:
  - CJW20 (STOC): p. 1343 (the deferral sentence only) and the reference list. Every
    formula of Sections 1 to 4 of this sheet was read on a STOC page image, except the
    ECCC-only items, which run 1 read in ECCC text: Remark 4.5 (ECCC p. 19) and the
    sentence on MKtP in P (ECCC p. 10, image in run 1).
  - CJW19 (FOCS): pp. 1249, 1250, 1252, 1254, 1255 (restatements, the sentence before
    Lemma V.1, Section VI, the appendix statements) and the reference list. The intro
    statements of the same theorems were read on images (pp. 1241-1243).
  - MMW19: none for the statements (pp. 1-10 read on images).
- The published STOC 2019 text of MMW19 was not opened (ACM DL refused my client).
  Differences from the author copy: not determined.
- The DSpace copy of CJW19 was not downloaded; it is identified with the ECCC file by the
  MD5 on the record.
- CJW20 STOC: that ECCC TR20-065 is "the full version" the STOC text refers to is my
  reading; neither file says so.
- The ECCC-to-published comparison covers the statements and definitions this sheet
  uses, not every sentence of the two texts.
- Every "best bound" taken from a cited work is as the paper reports. None of the cited
  sources was opened: [KRT17], [CKLM19], [HS17], [OPS19], [OPS18], [OS18], [Tel18],
  [CT19], [Hås98], [Tal14], [Neč66], [Weg87], [FGHK16], [LR01], [IM02], [AK10],
  [IPS97], [CSS16], [Tal16], [DM18], [Bog18], [CMMW19], [CHO+20], [MW18], [Wil13],
  [Wil14], [NW94], [IW97], [STV01], [Li16], [GW14].
- The reading that the size of a probabilistic formula is the largest leaf count in its
  support (CJW20) is a scout's reading; the source does not define it.
- The scout's remarks on the reports of MMW19 by CJW19 and CJW20 (Section 12) compare
  wording only. Whether MMW19's p. 3 sentence (row M-14) follows from its Theorem 1.4,
  and whether the depth-free form follows from anything MMW19 prints, is not determined.
- MMW19 rows M-14 to M-19: unnumbered sentences found on pp. 3-4 (images) and by a text
  search of pp. 1-10 for "P/poly", "NC" and "TC". Other unnumbered sentences of MMW19
  with a threshold and no row: none found by that search; a sentence-by-sentence search
  was not made.
