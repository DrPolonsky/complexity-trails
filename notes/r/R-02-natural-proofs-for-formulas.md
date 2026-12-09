# R-02. Statement sheet: natural proofs for formulas

Scout runs of 9 Dec 2026: the first run, a second run after the audit
`ledger/2026-12-09-R-02-auditor-1.md`, and a third run after the audit
`ledger/2026-12-09-R-02-auditor-2.md` and the ruling `ledger/2026-12-09-R-02-chair-1.md`.
Status claimed: sourced (version read: author copy
of the journal version) for Razborov, Rudich, read in full; sourced (version read: ICALP
2018 text) for Bogdanov, read in full; sourced at the depth "sections" for the other
sources, with the version read named per row. Everything marked "scout's remark" or "my
reading" is my own and is unaudited. No proofs. No ranking. No verdict on any hypothesis.
Rows and bullets marked (3) were added in the third run, (4) in the fourth. Items 6 and 7
report a search, not a complete survey; the sweeps are recorded in
`ledger/2026-12-09-R-02-scout-3.md` and `ledger/2026-12-09-R-02-scout-4.md`.

Notation. $F_n$ is the set of Boolean functions on $n$ variables; $N=2^n$. $\mathsf{P/poly}$,
$\mathsf{NC}^1$, $\mathsf{TC}^0$, $\mathsf{AC}^0[m]$ are non-uniform unless said. A PRF is a
pseudo-random function family. "Formula" without a basis is the source's own word.

## 0. Identification and versions

### Razborov, Rudich, "Natural proofs"

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Conference, STOC 1994, pp. 204 to 213 | doi 10.1145/195058.195134 (Crossref: "Natural proofs", Razborov, Rudich, 1994; match) | 1994 | Unpaywall: closed. The ACM page refused an automated fetch (HTTP 403) | no |
| Report, ECCC TR94-010 | eccc.weizmann.ac.il/report/1994/010 | report page: published 12 Dec 1994; no revisions listed. Title page: "Received December 13, 1994" (read at 250 dpi in the second run). No date in the file's metadata (producer "ESP Ghostscript 7.05") | yes | yes; compared on page images (pp. 1, 9, 12, 13, 14, 19; printed p. 19 is file page 20) |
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
  (ECCC p. 19, citing [12] for subset sum; author copy p. 22, citing [16]). The wording on
  subset sum differs. ECCC p. 19: it is argued "that a pseudo-random function exists in
  $TC^0\subseteq NC^1$". Author copy p. 22: that one "should exist in $TC^0\subseteq NC^1$".
  (Both read on page images in the second run.)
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

### Bogdanov, "Small bias requires large formulas" (added in the second run)

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Report, ECCC TR17-091, original | eccc.weizmann.ac.il/report/2017/091 | report page: 17 May 2017. File metadata: CreationDate 17 May 2017 | yes | yes; Section 1 compared with the other versions |
| Report, ECCC TR17-091, revision 1 | same report page | report page: 26 Apr 2018. File metadata: CreationDate 26 Apr 2018. Changes noted on the page: a corrected high-probability shrinkage lemma, a generalized Proposition 2, fixed calculations and references | yes | yes; Section 1 compared |
| Conference, ICALP 2018, LIPIcs 107, Article 22, pp. 22:1 to 22:12 | doi 10.4230/LIPIcs.ICALP.2018.22 (DataCite: "Small Bias Requires Large Formulas", Bogdanov, 2018, available 4 Jul 2018; match). Licence CC BY 3.0 | file metadata: CreationDate 25 Jun 2018 | yes | **yes, read in full** (pp. 22:1 to 22:12) |

No journal version found: an OpenAlex title search lists only the ICALP item; one web
search found none; DBLP refused automated access. **Version read:** the ICALP text, the
latest version found. Page numbers below are those of the ICALP text.

**Differences seen in both files (ECCC original against revision 1 and ICALP).** In
Section 1 only; other sections were not compared.
- Original: "However, these barriers are not of the natural type since our function F is
  not cryptographically pseudorandom". Revision 1 and ICALP p. 22:3: "In the notation of
  Razborov and Rudich, our barriers are $\oplus$-natural, where $\oplus$ is the class of
  parity functions. However, they are not quasipolynomial-size-natural since our function F
  is not cryptographically pseudorandom".
- Original: whether the bounds can be matched by a construction "plausibly secure with
  respect to all polynomial-size circuits". Revision 1 and ICALP: "all subexponential-size
  circuits".
- Abstract. Original (p. 1): four models, including "Boolean formulas of fan-in two"; the
  construction is "tight with respect to lower bounds (1) and (2)". Revision 1 (p. 1) and
  ICALP (p. 22:1): three models; "tight with respect to lower bound (1)". (Third run: the
  second run had called this "the barrier for"; the source's word is "tight".)
- Section 1 (3). Original p. 3: "In the parameter regimes that yield the explicit formula
  size lower bounds 1, 2, and 3 in Theorem 12, the function F has fan-in two formula size
  $O((n\log n)^2)$ and de Morgan formula size $O(n^4(\log n)^3)$". Revision 1 p. 3 and
  ICALP p. 22:3: "In the parameter regimes that yield lower bounds 1 and 2 in Theorem 1, the
  function F has formula size $O((n\log n)^2)$ and De Morgan formula size
  $O(n^4(\log n)^3)$". (Text layer of all three files.)
- Original: candidates of Naor, Reingold [NR99] and Banerjee, Peikert, Rosen, "two such
  candidate families based on the Decisional Diffie Hellman and Learning With Errors
  hardness assumptions". Revision 1 adds [NRR02] and "hardness of factoring"; ICALP cites
  [16, 17] and [5] with the same three assumptions.
- Original p. 1: Nečiporuk gave the $\Omega(n^2/\log n)$ bound for element distinctness "in
  the same work". ICALP p. 22:1: "Boppana and Sipser [8] applied a variant of this method".
- Original: in the extreme regime the general and De Morgan formula sizes of $F$ are
  "$\Theta(n^4)$ and $\tilde\Theta(n^7)$". Revision 1 and ICALP: both "$\tilde\Theta(n^4)$".
- Numbering: original Theorems 12 and 13; revision 1 Theorems 1 and 2; ICALP Theorems 1
  and 6.
- Scout's remark: ICALP reference [16] is Naor, Reingold, "On the construction of
  pseudorandom permutations: Luby-Rackoff revisited", J. Cryptology 1999, not the
  number-theoretic PRF paper. As printed.

### Loff, Sherif, Talebanfard, Ugazio (added in the second run)

"The Switching Lemma shows what the Switching Lemma cannot prove: an unconditional
natural-proofs barrier". arXiv 2606.12631; the abstract page lists v1 only, 10 Jun 2026,
34 pages. File metadata: producer pikepdf, no creation date found. No conference or
journal version found (one web search). **Version read:** v1. Read: Section 1 in full
(pp. 3 to 7), Sections 2.2 and 2.3 (pp. 8 to 9), Section 3 opening and 3.1.1 (pp. 10 to
11), Section 7 (p. 25), and a full-text search for "formula", "branching", "cubic",
"quadratic". The copy in `sources/pdf/` is byte-identical to the one I downloaded.

### Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, "Mining circuit lower bound proofs for meta-algorithms" (3)

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Preprint on Kabanets's page, `papers/shrink-apr-3.pdf`, 35 pp. | linked from Kabanets's page `Research/shrink.html` | file metadata: CreationDate 3 Apr 2013 | yes | saved; not read (text search only) |
| Report, ECCC TR13-057 | eccc.weizmann.ac.il/report/2013/057; the report page lists no revision | report page: 5 Apr 2013. File metadata: CreationDate 5 Apr 2013. 35 pp. | yes | yes; compared with the journal author copy at the passages named below |
| Conference, CCC 2014, pp. 262 to 273 (pages per Kabanets's page) | doi 10.1109/CCC.2014.34 (Crossref: "Mining Circuit Lower Bound Proofs for Meta-algorithms", Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, June 2014; match) | 2014 | author copy `papers/shrink-CCC.pdf`, 12 pp., CreationDate 9 Apr 2014. Unpaywall: green, a "submittedVersion" at the Edinburgh repository; that site refused an automated fetch (HTTP 403) | the author copy; compared at the passages named below |
| Journal, Computational Complexity 24(2):333 to 392 | doi 10.1007/s00037-015-0100-0 (Crossref: "Mining Circuit Lower Bound Proofs for Meta-Algorithms", Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, published online 21 Apr 2015; match). Crossref licence: "tdm" only. Unpaywall: closed | Apr 2015 | no | no |
| Author copy of the journal version on Kabanets's page, `papers/shrink-journal.pdf`, 59 pp. | linked from `Research/shrink.html` as the journal version | title page "March 3, 2015"; CreationDate 3 Mar 2015 | yes | **yes**; read: pp. 1 to 22 (abstract, Section 1, Section 2, Section 3 to the proof of Theorem 3.6), pp. 46 to 52 (Remark 6.9, Sections 7 and 8); full-text search for "natural", "Razborov", "Nechiporuk", "complete basis" |

**Version read.** The author copy of the journal version, the latest version with an open
copy. Page numbers below are those of this copy. Whether it differs from the printed
journal pages is **not determined**: the journal print was not opened (closed). Listed for
the owner.

**Differences seen in both files** (ECCC TR13-057 and CCC author copy against the journal
author copy; at the passages below only, from the text layer):
- Razborov, Rudich's notion. ECCC p. 2 and CCC p. 1: a natural property "can be extracted
  from every lower bound proof known at the time". Journal p. 3: "from most lower bound
  proofs known at the time".
- The question. ECCC p. 3 and CCC p. 2: "Does every $\mathcal C$-circuit lower bound known
  today yield a compression algorithm for $\mathcal C$?" Journal p. 4: "Does every natural
  $\mathcal C$-circuit lower bound, currently known, yield a compression algorithm for
  $\mathcal C$?"
- Section 7 opening. ECCC p. 24 and CCC p. 10: "Since incompressibility of Boolean functions
  is a special case of a natural property in the sense of [RR97], the existence of
  compression algorithms for a circuit class $\mathcal C$ implies that there is no strong
  PRG in $\mathcal C$." Journal p. 46 adds the argument for largeness (counting),
  constructiveness (time $\mathrm{poly}(2^n)$) and "a $\mathcal C$-useful natural
  property".
- The Compression Theorem has the same sizes in all three ($n^{2.49}$, $n^{1.99}$,
  $n^{1.99}$): ECCC p. 3, CCC p. 2, journal p. 5. Other differences: not determined.

### Bogdanov, Rosen, "Pseudorandom functions: three decades later" (4)

| Version | Identifier | Date | Open copy | Opened |
| --- | --- | --- | --- | --- |
| Report, ECCC TR17-113, 72 pp. | eccc.weizmann.ac.il/report/2017/113; the report page lists no revision | report page: 1 Jul 2017. File metadata: CreationDate 1 Jul 2017 | yes | yes; text compared with the ePrint copy |
| Cryptology ePrint Archive 2017/652, 72 pp. | eprint.iacr.org/2017/652. The page: "2017-07-05: received"; licence CC BY; "Published elsewhere. Minor revision." with doi 10.1007/978-3-319-57048-8_3 | file metadata: CreationDate 1 Jul 2017. The live PDF link returned a challenge page to an automated fetch; opened through the Internet Archive snapshot of 9 Mar 2024. The archive's index gives one content digest for every snapshot from 9 Jul 2017 to 2024 | yes (archived copy of an open page) | **yes**; read: Section 6 (pp. 37 to 41) in full; full-text search for "natural", "formula", "Razborov", "Rudich" and each hit read |
| Book chapter, Tutorials on the Foundations of Cryptography (Springer, 2017), pp. 79 to 158 | doi 10.1007/978-3-319-57048-8_3 (Crossref: "Pseudorandom Functions: Three Decades Later", Bogdanov, Rosen, 2017; match). Crossref licence "unspecified" (tdm); Unpaywall: closed | 2017 | no | no |

**Version read.** The ePrint copy, the latest version with an open copy; the ePrint page
calls it a minor revision of the published chapter. Its text equals the ECCC text except
the ECCC header on p. 1 and footer on p. 72 (letters compared page by page, text layer).
Page numbers are those of both files. The book chapter is listed for the owner;
differences from it: not determined.

### Other sources opened

| Source | Identifier checked | Version opened | Read |
| --- | --- | --- | --- |
| Naor, Reingold, Rosen, Pseudorandom functions and factoring | doi 10.1137/S0097539701389257 (Crossref: SICOMP 31(5):1383 to 1404, Jan 2002; match). STOC 2000 version not resolved | author copy `prff.ps` on Naor's page, dated May 9, 2001, via the Internet Archive | title page; text layer searched for "TC", "NC", "natural" |
| Banerjee, Peikert, Rosen, Pseudorandom functions and lattices | doi 10.1007/978-3-642-29011-4_42 (Crossref: EUROCRYPT 2012, LNCS, pp. 719 to 737; match; Unpaywall closed). ePrint 2011/401, received 28 Jul 2011, last of 2 revisions 10 Aug 2011, licence CC BY | ePrint version dated August 10, 2011. ePrint refused an automated fetch (403); opened through the Internet Archive snapshot of 20 Apr 2026 | pp. 1 to 6, 14 to 17 |
| Miles, Viola, Substitution-permutation networks, pseudorandom functions, and natural proofs | doi 10.1145/2792978 (Crossref: J. ACM 62(6), 2015; match; Unpaywall bronze at ACM, not fetched) | author copy on Viola's page `papers/spn.pdf`, dated August 20, 2015, 33 pp. | pp. 1 to 4; Candidate 3 passages pp. 10 to 11, 19 by text search |
| Fan, Li, Yang, The exact complexity of pseudorandom functions and the black-box natural proof barrier ... | ECCC TR21-125: original 29 Aug 2021, titled "... and Tight Barriers to Lower Bound Proofs"; revision 1 of 12 Jun 2022 with the longer title. doi 10.1145/3519935.3520010 (STOC 2022, pp. 962 to 975; Crossref match). doi 10.1137/22M1537515 (SICOMP, special issue, issued 4 Dec 2026 per Crossref, pp. STOC22-366 to STOC22-423; Unpaywall closed) | ECCC revision 1, 62 pp. | pp. 1 to 10; pp. 15 to 25, that is all of Section 3 (pp. 15 to 24; it ends on p. 24) and Section 4 up to the paragraph on $U_2$-formulas in 4.1.2 (pp. 24 to 25); Corollary 6.2 (p. 37); the paragraph of Lemma 8.3 (p. 44). The first run claimed Section 3 at pp. 15 to 23; the second run read pp. 15 to 25 in full |
| Allender, Koucký 2010 | doi 10.1145/1706591.1706594 (resolved in Appendix D; the audited sheet M-01 records the versions) | published text, J. ACM 57(3), Article 14, March 2010 (owner copy in `sources/pdf/`). The first run read the author copy J-a | Section 8, pp. 14:31 to 14:33, and the opening of Section 9 (p. 14:33) |
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam 2022 | doi 10.1145/3538391 (resolved in M-06) | version of record, already in `sources/pdf/` | pp. 25:3 to 25:6 |
| Gavinsky, Meir, Weinstein, Wigderson 2017 | doi 10.1137/15M1018319 (Appendix D) | published SICOMP pages on the IAS site, already in `sources/pdf/` | p. 115 with footnote 4 |
| Ignatiev, Mihajlin, Smal, Super-cubic lower bound for generalized Karchmer-Wigderson games | ECCC TR22-016, revision 1 dated December 6, 2022 | revision 1 | p. 2 |
| Golovnev, Hirsch, Knop, Kulikov, On the limits of gate elimination (second run) | ECCC TR16-119: original 1 Aug 2016; revision 1 of 4 Jun 2020, which adds a limitation result and a decision-tree bound (report page). MFCS 2016 (LIPIcs; a copy is in `sources/pdf/`, not reopened). J. Comput. Syst. Sci. 2018, doi 10.1016/j.jcss.2018.04.005 (Crossref record: title, Golovnev, Hirsch, Knop, Kulikov, Sep 2018; match; not opened) | ECCC revision 1, the latest by date | Section 4, pp. 11 to 12 |
| Carmosino, Dang, Jackman, Convergent gate elimination and constructive circuit lower bounds (second run) | arXiv 2602.17942, v1 of 20 Feb 2026 only | v1 | p. 23:6 ("Barriers Against Gate Elimination"); full-text search for "natural" |
| Carmosino, Dang, Jackman, Constructive separations from gate elimination (second run) | arXiv 2604.23958, v1 of 27 Apr 2026 only | v1 | full-text search for "natural": no statement on the natural-proofs barrier |
| Ball, Holmgren, Ishai, Liu, Malkin, On the complexity of decomposable randomized encodings, or: how friendly can a garbling-friendly PRF be? (second run) | doi 10.4230/LIPIcs.ITCS.2020.86 (DataCite: title, Ball, 2020; match). No other version found (one web search) | ITCS 2020, LIPIcs 151, pp. 86:1 to 86:22 | abstract (p. 86:1); Section 1.1 to p. 86:4 with footnote 3; opening of Section 4.2 (p. 86:11); full-text search for "natural", "formula" |
| Blum, On the approximation method and the P versus NP problem (second run) | arXiv 1708.03486: v1 11 Aug 2017; v2 30 Aug 2017 (withdrawn); v3 15 Jun 2020 | v3 | pp. 4 to 5 (the discussion of natural proofs) |
| Chen, Chen, Kumar, Patro, Speelman, Fine-grained complexity via quantum natural proofs (second run) | arXiv 2504.10363: v1 14 Apr 2025; v2 15 Sep 2025 | v2 | full-text search for "formula", "natural": no statement on formula lower bounds |
| Guo, Komargodski, Negation-limited formulas (3) | ECCC TR15-026: original 21 Feb 2015 (CreationDate 22 Feb 2015), revision 1 of 18 Jun 2015 (report page). APPROX-RANDOM 2015, LIPIcs 40, pp. 850 ff., doi 10.4230/LIPIcs.APPROX-RANDOM.2015.850 (DataCite: "Negation-Limited Formulas", Guo, 2015, available 13 Aug 2015; match). Theoretical Computer Science, Jan 2017, doi 10.1016/j.tcs.2016.11.027 (Crossref: title, Guo, Komargodski; match); Unpaywall "bronze"; ScienceDirect refused an automated fetch (HTTP 403) | APPROX-RANDOM 2015 text, the latest opened; also ECCC original and revision 1 | full-text search of all three for "natural" and "Razborov"; the sentence in item 7 read in the original, p. 17 (file page 18) |
| Laplante, Lee, Szegedy, The quantum adversary method and classical formula size lower bounds (3) | arXiv quant-ph/0501057: v1 12 Jan 2005, v2 7 Jul 2005 (abstract page). Journal: Computational Complexity 15(2):163 to 196, June 2006, doi 10.1007/s00037-006-0212-7 ((4) Crossref: title, Laplante, Lee, Szegedy; match); the publisher's PDF link returned a web page, not a PDF; not opened | arXiv v2 (copy already in `sources/pdf/`) | Section 8, p. 13 (text layer); (4) Section 2.3, p. 3 (text layer); full-text search for "natural" |
| Ilango, Constant depth formula and partial function versions of MCSP are hard (3) | ECCC TR20-183, 6 Dec 2020, no revision listed. (4) SIAM J. Comput. 53(6), pp. FOCS20-317 to FOCS20-367, published online 31 Aug 2022, doi 10.1137/20M1383562 (Crossref: title, Ilango; match); not opened | ECCC TR20-183 | Section 1.4, p. 15; (4) pp. 5, 6, 8 (text layer) |
| Edmonds, Impagliazzo, Rudich, Sgall, Communication complexity towards lower bounds on circuit depth (3) | (4) FOCS 1991, pp. 249 to 257, doi 10.1109/SFCS.1991.185375 (Crossref: title, Edmonds, Impagliazzo, Rudich, Sgall; year field empty, the proceedings name the 32nd FOCS); Computational Complexity 10(3):210 to 246, 2001, doi 10.1007/s00037-001-8195-x (Crossref: match). Neither opened | author copy of the journal version dated August 8, 2000 (York; already in `sources/pdf/`) | p. 4 (text layer) |
| Raz, A note on natural-proofs for super-linear lower bounds for linear functions (3) | ECCC TR26-008, original and revision 1 (23 Jul 2026), report page; cited by Loff and others as [49] (p. 6) | revision 1 | search for "natural": it concerns circuits, Boolean or arithmetic, computing linear maps $A:\mathbb F^n\to\mathbb F^n$ (p. 1; Corollaries 3 and 4, p. 4); no statement on formulas or branching programs found. (4) Moved here from "Located, not opened" |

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
- (4) Later versions not opened, of sources read in an earlier version: the journal print
  of Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman (Computational Complexity 2015;
  closed); Guo, Komargodski in Theoretical Computer Science (2017; automated fetch
  refused); Ilango in SIAM J. Comput. (2022; not opened); Laplante, Lee, Szegedy in
  Computational Complexity (2006; not opened); the book chapter of Bogdanov, Rosen
  (Springer 2017; closed).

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
Example given (p. 18): $t(n)=2^{n^\epsilon}$ is half-exponential, whereas
$t(n)=2^{(\log n)^C}$ is not. (Definition and example read on the page image of p. 18 in
the second run. The function $2^{2^{\sqrt{\log n}}}$ appears in the proof of Corollary 4.6,
p. 19, not as the example of p. 18.)

**Formal complexity measure** (Section 5, pp. 19 to 20). An integer-valued $\mu$ on $F_n$
with $\mu(f)\le 1$ for $f$ a literal $x_i$ or $\neg x_i$, and $\mu(f*g)\le\mu(f)+\mu(g)$ for
all $f,g$ and $*\in\{\wedge,\vee\}$. The paper says $\mu(f)$ is then a lower bound on the
formula size of $f$ (p. 20). (The inequality sign on p. 19 is from the extracted text only;
the part on p. 20 was read on the page image.)

## 2. Razborov, Rudich: the main theorems

**Theorem 4.1** (p. 15). There is no lower-bound proof which is $\mathsf{P/poly}$-natural
against $\mathsf{P/poly}$, unless $H(G_k)\le 2^{k^{o(1)}}$ for every pseudo-random
generator $G_k:\{0,1\}^k\to\{0,1\}^{2k}$ in $\mathsf{P/poly}$.
- Hypothesis on the property: constructive in $\mathsf{P/poly}$ (non-uniform circuits
  polynomial in $2^n$), largeness $2^{-O(n)}$ (the default), useful against
  $\mathsf{P/poly}$ (every polynomial bound).
- Strength of the assumption. My reading of the negation of the "unless" clause: there is
  a generator $G_k$ in $\mathsf{P/poly}$ and an $\epsilon>0$ such that
  $H(G_k)>2^{k^{\epsilon}}$ for infinitely many $k$. The paper itself says only: "In
  particular, if $2^{n^\epsilon}$-hard functions exist then there is no $P/poly$-natural
  proof (against $P/poly$)", p. 15.
- The proof (pp. 15 to 16) builds from $G_k$ the function generator of Goldreich,
  Goldwasser, Micali with $n=\lceil k^\epsilon\rceil$ and obtains $H(G_k)\le 2^{O(n)}\le
  2^{O(k^\epsilon)}$ for every $\epsilon>0$; $\epsilon$ is arbitrary.
- Quantifiers, and a clash of two phrases inside the source. The statement of the theorem
  quantifies over every pseudo-random generator $G_k$ "in $P/poly$". The proof, on the
  same page, starts from "a polynomial time computable pseudo-random generator". The paper
  does not comment on the difference. (Read on the page image of p. 15 in the second run.)
  The ECCC version states the theorem with "polynomial time computable" (see Section 0).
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
| Razborov 1990 [30]: size $\Omega(n\alpha(n))$ for a large variety of symmetric functions; "a similar result" by Karchmer, Wigderson [18] (span programs) | switching-and-rectifier networks, in particular nondeterministic branching programs ([30]); $\oplus$-branching programs ([18]) | a restriction-extension property built on a MINIMUM COVER characterization | $\mathsf{AC}^0$ | 14 | no (branching programs) |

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
  lower bounds, both for monotone and non-monotone formulae" (p. 20). For examples it
  points to Wegener's book, Section 8.8, and Razborov 1992. It names one family itself
  (p. 20): for any approximation model $\mathfrak M$ (citing [39, 32]),
  $\rho(f*g,\mathfrak M)\le\rho(f,\mathfrak M)+\rho(g,\mathfrak M)+1$, hence
  $\rho(f,\mathfrak M)+1$ is a formal complexity measure (read on the page image of p. 20).
- $\mathsf{TC}^0$ appears in the notation (p. 3: $\mathsf{AC}^0[m]$, $\mathsf{TC}^0$ and
  $\mathsf{P/poly}$ are classes of polynomial-size circuits), as the constructivity class
  of Section 3.5 ("$TC^0$-natural", pp. 13 to 14), and in the conclusion (p. 22).
  $\mathsf{NC}^1$ appears only in the conclusion (p. 22). (Page 2 names "$NC$" without an
  index. Page 3 writes "$AC^k$, $NC^k$" with a generic index $k$, for the non-uniform
  classes; from the text layer, third run. Pages 7 to 11 name $\mathsf{NC}^2$.)
- The conclusion (p. 22). A natural proof against a class $\Lambda$ "implicitly shows" that
  $\Lambda$ contains no strong pseudo-random function generators. "Even a natural proof
  against $NC^1$ (or $TC^0$) becomes difficult or impossible." Impagliazzo, Naor "argued
  based on the hardness of subset sum that a pseudo-random function should exist in
  $TC^0\subseteq NC^1$" (the ECCC version has "exists", see Section 0). The paper calls
  "plausible" the conjecture that some $f\in\mathsf{NC}^1$ (or $\mathsf{TC}^0$) makes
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
| Naor, Reingold (author copy of JACM) | Construction 4.1 (p. 14): key $\langle P,Q,g,\vec a\rangle$, $P$ an $n$-bit prime, $Q\mid P-1$ prime, $g$ of order $Q$, $\vec a\in Z_Q^{n+1}$; $f(x)=(g^{a_0})^{\prod_{x_i=1}a_i}$. Theorem 4.1 (p. 15); Theorem 4.3 (p. 16, for the hashed Construction 4.2) | Assumption 3.1 (p. 12), decisional Diffie-Hellman: every probabilistic polynomial-time algorithm has advantage $<1/n^c$ for every constant $c$ and almost all $n$, over $\langle P,Q,g\rangle\sim IG(1^n)$ | Theorem 4.5 (p. 21): there are a polynomial $p$ and an integer such that for every $n$ and every $f\in F_n$ a threshold circuit of that constant depth and size $\le p(n)$ computes $f$ (the statement names the integer $i$ and the depth $d$; as printed). After preprocessing of the key ($g^{2^i}$). Per key, so non-uniform in the key (my reading). Pages 21 to 22: depth 5 with more preprocessing; Krause, Lucks reduce it to four; "pseudo-random functions cannot be evaluated in $TC^0_2$" (citing Krause, Lucks); open: PRFs in $TC^0_3$ (not settled in the sections read; the rest of the paper not checked) | Theorem 4.1: polynomial-time oracle distinguishers have advantage $<1/n^c$; "moreover", a time-$t$ distinguisher with advantage $\epsilon$ gives a time $\mathrm{poly}(n)\cdot t$ algorithm against DDH with advantage $\epsilon/n$ | none drawn for DDH in the sections read. The p. 6 consequence is drawn under GDH and factoring: see the next row |
| Naor, Reingold, Section 5 | Construction 5.1; Theorem 5.2 (GDH); Theorem 5.4 (GDH in $Z_N^*$); Theorem 5.5 and Corollary 5.6 (factoring), pp. 22 to 28 | Assumption 5.1, generalized Diffie-Hellman, polynomial-time oracle adversaries; Corollary 5.6: if the Construction 5.2 family is not an efficiently computable PRF ensemble, a polynomial-time algorithm factors $N=PQ\sim FIG(1^n)$ with probability $>1/n^c$ for infinitely many $n$ | Remark 4.3 (p. 22): "similar analysis holds" for depth | as in the theorems | **Yes, p. 6**: if GDH holds against a subexponential-time adversary (in particular if factoring is sufficiently hard), "there are no Natural Proofs for separating $TC^0$ from $P/poly$". It adds that a similar result under factoring can be extracted from Kharitonov |
| Naor, Reingold, Rosen (author copy of SICOMP) | not determined | factoring Blum integers (Assumption 4.1, Theorem 5.1, by text search) | no class claim found: the text layer has no "TC" or "NC" (searched) | not recorded | none found (searched "natural") |
| Banerjee, Peikert, Rosen (ePrint, Aug 2011) | Definition 5.1 (p. 16): $F_{A,\{S_i\}}(x)=\lfloor A^t\prod_{i=1}^k S_i^{x_i}\rceil_p$. Theorem 5.2 (p. 17) | $S_i$ entries from $D_{\mathbb Z,r}$; $q\ge p\cdot k(Cr\sqrt n)^k\cdot n^{\omega(1)}$; hardness of decision-LWE$_{n,q,\chi}$. Theorem 5.3: ring version, $q\ge p\cdot k(r\sqrt n\cdot\omega(\sqrt{\log n}))^k\cdot n^{\omega(1)}$, decision-RLWE. (The theorem says "Definition 5.2"; the definition printed is 5.1.) | Section 5.2 (p. 17): the matrix version "at worst" in $\mathsf{TC}^1$; the ring version, with preprocessing, in $\mathsf{TC}^0$ "matching (asymptotically)" Naor, Reingold and Naor, Reingold, Rosen. Section 4.3, "Efficiency" (pp. 14 to 15): the synthesizer in $\mathsf{TC}^0$; the tree PRF in $\mathsf{TC}^1$. P. 16: matrix multi-product in $\mathsf{TC}^0$ would give $\mathsf{TC}^0=\mathsf{NC}^1$ | pseudorandom against efficient adversaries (polynomial). P. 3: LWR "may be exponentially hard" for $p=\mathrm{poly}(n)$, stated as the state of attacks, not proved | none found in pp. 1 to 6, 14 to 17; text layer searched for "natural proof", "Razborov": none |
| Miles, Viola (author copy of JACM) | Candidate 3 (pp. 10, 19); Theorem 3.4 (p. 11): $(3,2^{-\Omega(n)})$-wise independence | security conjectured, not proved from a standard assumption; the paper proves resistance to some attacks (abstract, p. 1) | $\mathsf{TC}^0$ circuits of size $n^{1+\epsilon}$, depth $d(\epsilon)$, key length $O(n)$ (pp. 4, 19) | conjectured exponential | **Yes, pp. 3 to 4**: see item 7 |
| Krause, Lucks 2001 | not opened | not read | reported by Naor, Reingold p. 21 (depth four for the Naor, Reingold functions) and by Fan, Li, Yang p. 10 (no PRFs in unweighted depth-2 threshold circuits) | not read | title names "cryptographic limitations to proving lower bounds"; content not read |
| Impagliazzo, Naor (subset sum) | not opened | subset sum, as Razborov, Rudich p. 22 report | $\mathsf{TC}^0$, as Razborov, Rudich p. 22 report | not read | not read |
| Fan, Li, Yang (ECCC rev. 1) | Corollary 6.2 (p. 37); Theorem 1.1 (p. 5, informal) | existence of a PRF in $\mathsf{NC}^1$ (resp. uniform); security: probabilistic $s(n)$-time oracle adversary, polynomial by default (p. 3); p. 24: "Without further clarification", PRFs are secure against uniform probabilistic polynomial-time adversaries | $\mathsf{NC}^1$ PRF of size $2n+o(n)$ and depth $(1+\varepsilon)\log n$ for every $\varepsilon>0$. Theorem 1.1: from a depth-$d_0$ $\mathsf{TC}^0$ PRF, for $d\ge d_0+4$ a depth-$d$ $\mathsf{TC}^0$ PRF with $n^{1+c\phi^{-d}}$ wires, $\phi=(1+\sqrt5)/2$. Uniform if the original is (p. 5) | as the input PRF | **Yes**: black-box natural proofs, item 6 and item 7 |

What the sources say is the standard assumption for $\mathsf{TC}^0$ and $\mathsf{NC}^1$:
- Fan, Li, Yang p. 3: candidates in $\mathsf{NC}^1$, $\mathsf{TC}^0$ or even
  $\mathsf{AC}^0[2]$ of polynomial size "follow from standard assumptions like Decisional
  Diffie-Hellman or Ring Learning-with-Error" [NRR00; NR04; BPR12; Vio15]. P. 10: from DDH,
  PRFs in $\mathsf{TC}^0$ [NR04; NRR00]; with a sub-exponential assumption, in
  $\mathsf{AC}^0[2]$ with quasi-polynomial security [Vio15]. P. 23: "Assume that PRFs can
  be constructed in $TC^0$ (following from standard cryptographic assumptions such as DDH,
  factoring, and ring learning-with-errors)".
- Miles, Viola p. 3: [NR04] and [BPR12] are implementable in $\mathsf{TC}^0$, with seed
  length $s=O(n^2)$ and hardness $2^{\Omega(n)}$ "under certain conjectures related to
  elliptic curves (for [NR04]) and lattices (for [BPR12])".
- Allender, Koucký, published text p. 14:31: "for $TC^0$, this is a serious impediment,
  since Naor and Reingold [2004] have presented a good candidate pseudorandom function
  generator that is computable in $TC^0$".
- Bogdanov p. 22:2 (second run): $\mathsf{NC}^1$, "equivalent in power to polynomial-size
  formula families, is believed to contain pseudorandom functions"; candidate families of
  Naor, Reingold [16, 17] and Banerjee, Peikert, Rosen [5] "based on the Decisional Diffie
  Hellman, hardness of factoring, and Learning With Errors hardness assumptions,
  respectively". The values of the exponent "for the requisite levels of hardness" are
  "apparently rather large"; no value is stated in the source.
- Loff and others p. 3 (second run): "the widely believed assumption that sufficiently
  secure PRFs are computable by polynomial-size log-depth ($NC^1$) circuits". Footnote 1,
  p. 3: candidate PRFs in depth $(1+\epsilon)\log n$ (citing Fan, Li, Yang) "are PRFs with
  a different notion of security": the distinguisher makes polynomially many queries,
  while the distinguishers of their paper read the whole truth table. P. 6: "it is
  believed that $TC_0$ contains such PRFs". Scout's remark: this footnote bears on how the
  $\mathsf{NC}^1$ PRFs of Fan, Li, Yang enter a natural-proofs argument; I record both
  sources and do not judge.
- Scout's remark: Fan, Li, Yang cite [NRR00] for $\mathsf{TC}^0$; in the Naor, Reingold,
  Rosen author copy I found no class claim by text search. Not resolved here.

## 6. Which formula bounds the literature calls natural, or not

The judgment in each row is the source's. I make none. Rows marked (2) were added in the
second run.

| Bound | Source, place | What it says |
| --- | --- | --- |
| Shrinkage bounds for Andreev's function (Andreev; Nisan, Impagliazzo; Paterson, Zwick; Håstad, almost $n^3$) | Razborov, Rudich, Section 3.4, pp. 12 to 13 | heading "Lower bounds on formula size: $AC^0$-natural"; property and constructivity as in item 3 |
| Håstad's nearly cubic formula bound | Allender, Koucký, published text, Section 8, p. 14:32 (J-a p. 31) | names it with the Impagliazzo, Paturi, Saks bound: "These are natural proofs" |
| All formula size lower bounds known at the time of Razborov, Rudich (2) | Bogdanov p. 22:2 | "Razborov and Rudich [21] observed that all formula size lower bounds (known at the time) are natural, meaning that the formulas to which the bounds apply cannot compute cryptographically pseudorandom functions". [21] is the STOC 1994 version. Scout's remark: the author copy of Razborov, Rudich says "all lower bound proofs known to date against non-monotone Boolean circuits" (p. 2); the words "formula size lower bounds" are Bogdanov's |
| Nečiporuk's bound for general formulas of fan-in $c$; Tal's De Morgan bound $\Omega(n^3/(\log n)(\log\log n)^2)$; Tal's correlation bound (2) | Bogdanov, Theorem 1 (p. 22:2) and p. 22:3 | Theorem 1: any small-biased generator $SB_{n,2^{-15n}}:\{0,1\}^{O(n)}\to\{0,1\}$ requires fan-in-$c$ formulas of size $\Omega(n^2/2^c\log n)$, De Morgan formulas of size $\Omega(n^3/\log n\,(\log\log n)^2)$, and has correlation at most $2^{-\Omega(k)}$ with De Morgan formulas of size at most $n^3/(\log n)^{O(1)}k^2$, for $\omega(\log n)\le k\le n$. P. 22:3: item 1 "matches" Nečiporuk's bound, item 2 "matches" Tal [28], item 3 is "a minor improvement" over Tal [27]. "The value of Theorem 1 is in explaining hardness against formulas by a single natural property, namely small bias." P. 22:3 also: "natural (both in the common and technical sense)" |
| The known properties that separate small formulas from random functions (2) | Bogdanov p. 22:2 with footnote 3 | "From the perspective of natural proofs", they are "local": "a bounded number of non-adaptive queries to the function". Footnote 3: the correlation bounds [13, 14] "in fact apply adaptive queries of a restricted type". P. 22:4: the two techniques for general formulas that the author knows are Nečiporuk's and the variant of Boppana, Sipser; "both imply lower bounds on the formula size of almost locally independent functions" |
| Cubic bounds for $U_2$ (De Morgan) formulas [And87; IN93; PZ93; Hås98; Tal14] | Fan, Li, Yang, p. 20 | "natural in the sense of [RR97]". They do not seem black-box natural, the paper says, because they use non-constructive counting on particular functions. The underlying shrinkage exponent is black-box natural against probabilistic $U_2$-formulas of size $n^{2+\varepsilon}$ |
| Formula bounds for Andreev functions [And87; Hås98; Tal14] | Fan, Li, Yang, p. 8 | among techniques "not being black-box natural (at least in our eyes)" |
| Andreev's function lower bounds from the shrinkage exponent [And87; Hås98; Tal14] (2) | Fan, Li, Yang, Section 3.5, p. 21 | with the $\mathsf{AC}^0[2]$ bound from the polynomial method, among "practical techniques" that "do not induce such efficient PRF distinguishers"; so "the concept of the black-box natural property is less general than the natural property" |
| Tal's shrinkage theorem (expected size $O(p^2L+p\sqrt L)$), and the $n^{2-o(1)}$ bound of Chen, Jin, Williams for MCSP against probabilistic $U_2$-formulas that rests on it (2: the bound) | Fan, Li, Yang, Section 3.5.1, p. 22 | the MCSP bound "is proved by a derandomized version of shrinkage theorem for $U_2$-formulas [Hås98; Tal14]". Of Tal's theorem: "This property is black-box natural": simulate restrictions with $p=n^{o(1)-1}$ and test for a constant. "The gap between them cannot be closed unless there is no PRF in $NC^1$" |
| The $n^{3-o(1)}$ $U_2$-formula bound of Oliveira, Pich, Santhanam for Gap-MKtP "with different parameters" (2) | Fan, Li, Yang, Section 3.5.3, pp. 23 to 24 | the bound comes from the pseudorandom generator of Impagliazzo, Meka, Zuckerman, which "essentially follows from the shrinkage exponent of $U_2$ formulas". The magnification result "cannot be perfectly captured by our black-box natural proof barrier" (p. 23). P. 24: "the current proof follows from an $n^{2-o(1)}$ probabilistic $U_2$ formula lower bound, which is black-box natural, so at least we can say that this part cannot be improved" |
| Shrinkage of $U_2$-formulas, switching lemma | Fan, Li, Yang, p. 18 | imply PRF distinguishers "much more efficient than the requirements of natural proofs" |
| Nechiporuk's quadratic bound for $B_2$ (full binary basis) formulas | Fan, Li, Yang, p. 20 | "natural in the sense of [RR97]", not seemingly black-box natural (same sentence as above); shrinkage gives black-box naturalness against probabilistic $B_2$-formulas of size $n^{1+\varepsilon}$ |
| Lower bounds proved by random restrictions: for $\mathsf{AC}^0$ (Furst, Saxe, Sipser; Håstad 1986; Yao), for De Morgan formulas (Andreev 1987; Håstad 1998; Subbotovskaya 1961), for branching programs (Nechiporuk 1966), for read-once branching programs (3) | Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, journal author copy: p. 4; Compression Theorem, p. 5; Lemma 3.3, p. 18; Theorem 3.6, p. 21; Section 7, p. 46 (pp. 4, 5, 21, 46 read on page images) | P. 4: "We focus on the 'positive' part of the natural-property argument: known circuit lower bounds yield a natural property. One way to obtain such a natural property is to argue the existence of an efficient compression algorithm". The question "Does every natural $\mathcal C$-circuit lower bound, currently known, yield a compression algorithm for $\mathcal C$?"; "We hypothesize that the answer is 'Yes,'" and, towards it, the paper extracts "a compression algorithm from the lower-bound proofs based on the method of random restrictions", which "include" the bounds listed in the left column. Theorem 3.6 (p. 21): a compression algorithm that, given the truth table of a formula (branching program) $F$ on $n$ variables of size $L(F)\le n^d$, produces an equivalent Boolean circuit of size at most $2^{n-n^\epsilon}$, for some constant $0<\epsilon<1$ depending on $d$, where $d<2.5$ for De Morgan formulas and $d<2$ for formulas over the complete basis and for branching programs. "Efficient": running time $2^{O(n)}$, "polynomial in its input size" (p. 4); the set-cover algorithm used is deterministic, time $\mathrm{poly}(2^n)$ (Theorem 3.5, p. 19). The Compression Theorem (p. 5) states it with sizes $n^{2.49}$, $n^{1.99}$, $n^{1.99}$. P. 46: "Incompressibility is easily seen to be a special case of a 'natural property' in the sense of Razborov & Rudich (1997)": largeness "by counting", constructiveness because the compression algorithm runs in time $\mathrm{poly}(2^n)$; compression for a class $\mathcal C$ gives "a $\mathcal C$-useful natural property"; "the existence of compression algorithms for a circuit class $\mathcal C$ implies that there is no strong PRG in $\mathcal C$". The Shrinkage Lemma behind Theorem 3.6 (Lemma 3.3, p. 18) has $\Gamma=3/2$ for De Morgan formulas and $\Gamma=1$ for complete-basis formulas and branching programs. P. 51: with the shrinkage of Komargodski, Raz, Tal (2013) "we can get compression ... for de Morgan formulas of size almost $n^3$" (stated, not proved in the paper). (4) The next sentence of p. 51: "However, unlike our #SAT-algorithm (for $n^{2.5}$-size de Morgan formulas), the #SAT-algorithm resulting from Komargodski et al. (2013) is only randomized (due to the notion of random restrictions used there)." My reading: the source does not say whether the near-cubic compression would be deterministic; its constructiveness (p. 3) asks for a deterministic algorithm. The source names Nechiporuk 1966 for branching programs only; for formulas over the complete basis it names no lower-bound proof |
| Andreev's function not in De Morgan formulas of size $n^{3-\epsilon}$ (3) | Carmosino, Impagliazzo, Kabanets, Kolokolova, "Learning algorithms from natural proofs", CCC 2016, LIPIcs 50, doi 10.4230/LIPIcs.CCC.2016.10 (DataCite: title, Carmosino, 2016, available 19 May 2016; match), Section 1.3, p. 10:6 (page image) | "Each of the following results uses the proof of a lower bound to construct an algorithm": parity not in $\mathsf{AC}^0$; $\mathrm{MOD}_q$ not in $\mathsf{AC}^0[p]$; "Andreev's function $\notin$ deMorgan$[n^{3-\epsilon}]$ $\rightsquigarrow$ subcubic formula Compression [7]" ([7] is Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman). Then: "All the lower bounds listed above belong to the natural proofs framework." And: "[7] suggested that every natural circuit lower bound should imply a compression algorithm." Basis: De Morgan, as the passage writes "deMorgan$[n^{3-\epsilon}]$" ((4); the third run's "basis not stated" withdrawn). Size measure and uniformity: not stated in the passage. Other versions of this paper: not searched in this run |
| Håstad's proof of hardness for the Andreev function, applied to AND/OR formulas of size $k^{3-\varepsilon}$ (4) | Bogdanov, Rosen, ePrint 2017/652 (same text as ECCC TR17-113), Section 6.2, Proposition 13 and item 3, p. 39 (page image) | The notion is the survey's own, with domain $\{0,1\}^k$: "Smallness: Property P fails not only for the hard function, but for, say, at least half the functions from $\{0,1\}^k$ to $\{0,1\}$"; "Constructivity: There exists an oracle circuit of size $2^{O(k)}$ that, given oracle access to F, decides if F has property P"; "A small and constructive property that holds for all functions in a given class F is called natural for F". Footnote 8: Razborov and Rudich use the complementary property and call the condition largeness. Proposition 13: "If there exists a property that is natural for the function family $\{F_s\}$ then $F_s$ is not a $(2^{O(k)},\frac12)$-PRF" (a $(t,\varepsilon)$-PRF: every Boolean-valued oracle circuit of size at most $t$ has advantage at most $\varepsilon$; Definition 1, p. 8). Then: "Applying Proposition 13 to various properties implicit in circuit lower-bound proofs, Razborov and Rudich derive the following consequences among others", item 3: "Any function family implemented by AND/OR formulas of size $k^{3-\varepsilon}$ for any $\varepsilon>0$ and sufficiently large $k$ is not $(2^{O(k)},\frac12)$-pseudorandom. This follows from Håstad's proof of hardness for the Andreev function [74] (see also [39])." [74] is Håstad, "The shrinkage exponent of de Morgan formulas is 2", SIAM J. Comput. 1998; [39] is Bogdanov, "Small bias requires large formulas", ECCC 2017; Razborov, Rudich are cited as [124], the STOC 1994 version. Items 1 and 2 of the same list concern AND/OR circuits of depth $d$ (Håstad's parity bound) and $\mathsf{AC}^0[\oplus]$ (Razborov, Smolensky). Rule 4: basis AND/OR, as printed; fan-in, size measure and uniformity: not stated in the passage. Constructivity is by circuits, a non-uniform notion (scout's reading). Other formula passage of the survey: p. 38, by learning, not by natural proofs: PRFs "cannot be implemented by polynomial-size formulas in disjunctive normal form (DNF)" (Jackson's algorithm). P. 41: if the security conjectures of Miles, Viola hold, "quasilinear-size circuit families, $TC^0$-type circuit families of size $n^{1+\varepsilon}$, and quadratic-time single-tape Turing machines with a quadratic number of states are hard to learn and have no natural property" |
| Separation of depth-$(d+1)$ from depth-$d$ formulas of constant depth (unbounded fan-in), Ilango's Theorem 2 (3) | Ilango, "Constant depth formula and partial function versions of MCSP are hard", ECCC TR20-183 (6 Dec 2020; no revision listed), Section 1.4, p. 15 (text layer). SIAM J. Comput. version (doi 10.1137/20M1383562; (4) resolved at Crossref, see Section 0) not opened | "it is not clear to what extent this circuit class separation naturalizes in the sense of Razborov and Rudich's Natural Proofs Barrier"; the method "only proves a lower bound on a specific class of functions obtained via a direct sum. This seems to violate the largeness condition"; "it is not clear how to recognize the functions witnessing this lower bound in polynomial time given a truth table. This seems to violate the constructivity condition"; "this does not mean that this separation does not naturalize, just that it does not obviously naturalize". Constant-depth formulas, not De Morgan formulas of unbounded depth. (4) Model: formulas of depth $d$ whose AND and OR gates have unbounded fan-in (p. 5); size: "the number of leaves in the binary tree underlying" the formula (p. 8). P. 6: "the lower bound is existential and does not exhibit an explicit function witnessing this separation" (text layer) |
| Nečiporuk's method, in the model of decomposable randomized encodings (DRE) (2) | Ball, Holmgren, Ishai, Liu, Malkin, p. 86:3; p. 86:4, footnote 3 (text layer) | the authors prove $\Omega(n^2/\log n)$ DRE-size bounds by adapting Nečiporuk's method. P. 86:3: "Nečiporuk showed that functions with many subfunctions cannot have small formulas or branching programs"; "the other classes lower bounded by Nečiporuk's method, such as formulas and branching programs". Footnote 3 is attached to the $\Omega(n^2/\log n)$ DRE bound for exponentially secure PRFs (p. 86:4); it gives "a constructive proof for this fact in the uniform setting by exhibiting a sublinear test for an average-case variant of the natural property used in Nečiporuk's method". My reading: the footnote does not say for which model, formulas, branching programs or DRE, that property is meant (third run: the second run's "the source states this for DRE size only" was my reading, unmarked, and is withdrawn) |
| Formula-type bounds in the magnification frontiers of Chen and others: B3 ($\mathrm{InnerProduct}\notin\mathrm{Formula\text{-}XOR}[N^{1.99}]$), C3 ($\mathrm{PARITY}\notin N^{0.01}\text{-Almost-Formula}[N^{1.01}]$), D3.1 ($\mathrm{Andreev}_N\notin\mathrm{GapAND}_{O(N)}\text{-Formula}[N^{2.99}]$), D3.2 ($\mathrm{MCSP}[2^n/n^4]\notin\mathrm{GapAND}_{O(N)}\text{-Formula}[N^{2.99}]$, "implicit in Reference [18]"), B4, C4 ($\mathrm{MCSP}\notin\mathrm{Formula}[N^{1.99}]$), D4 | Chen and others 2022, footnote 7, p. 25:6 (frontiers on pp. 25:3 to 25:4; D3.2 read on the page image of p. 25:4) | "lower bounds from HM frontiers A3–E3 and A4–D4 do naturalize"; B3 through learning algorithms of their [34]; C3 through Lemma 52 of [34] (functions approximable by formulas of size $n^{1.99}$ correlate with a parity) |
| Lower bounds from formal complexity measures | Razborov, Rudich, Theorem 5.1, p. 20 | any property based on such a measure satisfies largeness; nothing on constructivity |
| The same (2) | Blum, arXiv 1708.03486 v3, pp. 4 to 5 | disputes the inference: Razborov, Rudich "do not formalize what they mean that a property is based on a formal complexity measure"; the property used to prove $\mu(f)\ge t$ need not contain the functions of the same measure; "Hence, Theorem 1 does not imply the largeness property for $C_n$" (his Theorem 1 restates Theorem 5.1(a)). The two sources disagree; I record both |
| The same (3) | Golovnev, Hirsch, Knop, Kulikov, ECCC TR16-119 rev. 1, p. 12 (file page 13; text layer) | "The drag-along principle [RR94, Lip10] shows that no useful formal complexity measure can capture specific properties of a function. Namely, it shows that if a function has measure $m$, then a random function with probability 1/4 has measure at least $m/4$." [RR94] is the STOC version of Razborov, Rudich. A third source on this question; recorded with the two above, no ranking |
| Khrapchenko's bound | none names it | no statement found that names it after a search under: "Khrapchenko" with "natural proof", "natural property", "naturalize", "Razborov Rudich"; and, in the second run, the queries of the search record below; and in the full text of Razborov, Rudich (no mention of Khrapchenko; Section 5 is general). Statements that cover it without naming it (scout's reading of their scope): Razborov, Rudich p. 2, "all lower bound proofs known to date against non-monotone Boolean circuits are natural, or can be represented as natural"; p. 6, "all known lower bound proofs against non-monotone circuits are natural by our definition"; p. 7, "unaware of a lower bound proof" without a $\mathsf P$-natural $C_n^*$ of density close to one; Bogdanov p. 22:2, "all formula size lower bounds (known at the time) are natural". Nearest source found (2): Golovnev and others, ECCC TR16-119 rev. 1, p. 12: convex measures, "including the measure used by Khrapchenko", cannot give superquadratic bounds (citing Hrubeš and others); this is a limit of the method, not a statement on naturalness |
| Bounds through the communication task of a function (Karchmer, Wigderson) | none for a proved bound | no statement found for a proved bound after a search under: "Karchmer-Wigderson" with "natural proofs", "naturalize", "natural property"; and, in the second run, "KRW conjecture" with "natural proofs". Found only on the KRW route (a conjectured route, not a bound): Gavinsky, Meir, Weinstein, Wigderson p. 115 and footnote 4, the argument "does not seem to fall into the framework of 'natural proofs'", it "seems" to violate largeness (a lower bound for one artificial function); Ignatiev, Mihajlin, Smal p. 2, it "does not seem to break" natural proofs, the function "is very special, so the argument does not satisfy 'largeness'". (3) The same sentence in Mihajlin, Smal, "Toward better depth lower bounds: the XOR-KRW conjecture", CCC 2021, LIPIcs 200, p. 38:2, and ECCC TR20-116 rev. 2, p. 2 (text layer). (3) Edmonds, Impagliazzo, Rudich, Sgall, author copy of the journal version (dated August 8, 2000; doi 10.1007/s00037-001-8195-x), p. 4, on their communication-complexity techniques for depth: "no progress has been made in using our techniques for their original purpose, proving circuit depth lower bounds. It would be interesting to see if this is because our techniques are 'natural' in the sense of Razbarov and Rudich ([8]). While we do not see how to use a general lower bound on compositions to derive a 'natural' property, such a property might be implicit in our proofs" (name spelled as printed; text layer). Statements that cover proved formula bounds without naming the method: Razborov, Rudich pp. 2, 6, 7 and Bogdanov p. 22:2, as in the Khrapchenko row (scout's reading of their scope) |
| Formula size lower bounds from the measure maxPI (quantum adversary method) (3) | Laplante, Lee, Szegedy, arXiv quant-ph/0501057 v2, Section 8, p. 13 (text layer) | open problems: "we do not know a nice dual expression for maxPI, and it does not seem to be a natural property in the sense of Razborov and Rudich". Per the abstract, sumPI and maxPI are measures that lower-bound formula size. (4) Model and size (Section 2.3, p. 3, text layer): "A Boolean formula over the standard basis $\{\vee,\wedge,\neg\}$" is a binary tree whose internal nodes are labelled $\vee$ or $\wedge$ and whose leaves are labelled by a variable or its negation; "The size of a formula is its number of leaves" (the third run's "not checked" withdrawn) |
| Nechiporuk's bound for branching programs | Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman (3), journal author copy, p. 4, Theorem 3.6 (p. 21), p. 46: see the row "Lower bounds proved by random restrictions" above | (3) The source lists "the lower bounds ... for branching programs (Nechiporuk 1966)" among the lower-bound proofs from which it extracts a compression algorithm (p. 4). Theorem 3.6 compresses branching programs of size $L(F)\le n^d$, $d<2$, where size is the number of nodes (p. 12), to circuits of size $2^{n-n^\epsilon}$ in time $\mathrm{poly}(2^n)$. P. 46: compression for a class $\mathcal C$ gives "a $\mathcal C$-useful natural property" in the sense of Razborov, Rudich. The source does not write the words "Nechiporuk's bound is natural"; it writes the three sentences above. The first and second runs found no source after a search under: "Nechiporuk" or "Neciporuk" with "natural proof", "natural property", "naturalizes"; and, in the second run, "branching programs" with "natural proofs" and "super-quadratic"; that search missed this source. Scout's remark: Razborov, Rudich p. 14 treat switching-and-rectifier networks through another method, not Nečiporuk's. Statements that cover it without naming it: Razborov, Rudich pp. 2, 6, 7 (scout's reading: whether "non-monotone circuits" there includes branching programs is not said in those passages). Other sources (2): Loff and others p. 6, the barrier "does not seem to address" why super-quadratic branching-program bounds since Nečiporuk are missing (item 7); Ball and others, the DRE row above |

Rule 4 for the rows above, as the sources fix it. Fan, Li, Yang: $U_2$ is the binary basis
without XOR and its complement, "also known as de Morgan formulas"; $B_2$ is the full
binary basis (p. 7, footnote 3; p. 4, footnote 1). Size measure: the size of a
$B_2$-formula "is defined as the number of leaves in the tree", and a $U_2$-formula is a
$B_2$-formula without $\oplus$-type gates (p. 25, Section 4.1.2; read in the second run,
which corrects the first run's "not stated in the source"). The same paragraph says "the
class of polynomial-size $B_2$ circuits is equivalent to $NC^1$" (as printed, in the
paragraph on $B_2$-formulas). A probabilistic $U_2$-formula
is a distribution on $U_2$-formulas that computes $h$ if $\Pr[f(x)=h(x)]\ge 2/3$ for all $x$
(p. 21). Non-uniform unless said (p. 5). Chen and others: Formula-XOR$[s]$ counts leaves,
$s$ at most, each leaf an XOR of inputs (p. 25:3); $\mathrm{GapAND}_{O(N)}$-Formula$[s]$ is
a $\mathrm{GapAND}_{O(N)}$ gate on formulas of size $s$ (p. 25:4). Bogdanov: general formulas
allow "any gate of some pre-specified fan-in $c$"; De Morgan formulas "only use NOT gates
and AND/OR gates of fan-in two" (p. 22:1); size is "the number of leaves" (p. 22:4); a
random function has formula size at most $s$ if every function in its support has
(p. 22:5); uniformity of the formulas: not stated in the source; the generator is
"strongly explicit" if its seed has length $O(n+\log 1/\varepsilon)$ and it is uniformly
polynomial-time computable (p. 22:4). Razborov, Rudich and Allender, Koucký: basis and size
measure not stated in the source. Ball and others: DRE size, a different model. Chen,
Kabanets, Kolokolova, Shaltiel, Zuckerman (3), p. 12: a formula is a tree whose leaves are
labelled by literals and whose other gates are labelled by "logical functions over 2
inputs" (the complete basis); a De Morgan formula uses only AND and OR; formula size
$L(F)$ is "the total number of leaves"; a branching program is a directed acyclic graph
with one source, sinks labelled 0 or 1, inner nodes of out-degree 2 labelled by a
variable; its size is "the number of nodes". Uniformity: not stated in the source.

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
  No fixed-polynomial threshold is stated (in the author copy read). (4) Bogdanov, Rosen
  p. 39 attribute to Razborov, Rudich, citing the STOC 1994 version, the consequence that
  AND/OR formulas of size $k^{3-\varepsilon}$ are not $(2^{O(k)},\frac12)$-pseudorandom
  (the Bogdanov, Rosen bullet below). Whether the STOC version prints it: not determined (not opened);
  in the author copy read, Section 3.4 (pp. 12 to 13) gives the $\mathsf{AC}^0$-natural
  property for the formula bounds on Andreev's function, and I found no sentence on PRFs
  computable by formulas of a fixed size (scout's reading). No ranking of the two.
- Allender, Koucký, published text p. 14:32: it is "absolutely essential" for the argument
  of Razborov, Rudich "that there be a single natural property $T$ that is useful against
  $TC^0$ circuits of size $n^k$ for every $k$"; bounds for fixed $k$ give PRF lower bounds
  "so weak as to be uninformative". Notion: QuasiP-natural, $|T_n^*|\ge|F_n|/2^{\epsilon n}$
  and a deterministic decision in time $2^{n^c}$ (p. 14:32, page image). A property
  "QuasiP-natural and useful against $TC^0$ circuits of size $O(n^{1.5})$" is defined on
  p. 14:32 (no circuits of depth $\log^* n$ and size $n^2$ of MAJ and NOT gates); it is
  called natural and useful on p. 14:33. P. 14:33: "one can easily come up with a Quasi
  P-natural property that will be useful against any class of circuits of a fixed
  polynomial size". (First run: J-a pp. 30 to 31; the published pages differ.)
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
  $\tilde O(n)$-size circuits. P. 18 (second run): the natural proof barrier "cannot
  capture many interesting bootstrapping results requiring only mild lower bounds due to
  our limited knowledge about the complexity of exponentially-secure PRFs"; "In most cases,
  we do not know plausible candidates of exponentially strong PRFs with such small
  complexity".
- Fan, Li, Yang, black-box natural properties (definition p. 19: an oracle probabilistic
  polynomial-time algorithm accepts every $f\in P_n$ with probability $\ge 2/3$ and a random
  function with probability $\le 1/3$; usefulness as in Razborov, Rudich). In the source's
  convention $P_n$ is the side that contains the functions of $\Lambda$ for infinitely many
  $n$ (pp. 17, 19), and the restatement of Razborov, Rudich on p. 17 calls the size
  condition "Smallness" (from extracted text; my reading: the complement of the property of
  Razborov, Rudich). Proposition 3.1 (p. 20): if standard PRFs have $s(n)$-size
  $\mathcal C$-circuits, there is no black-box natural property against $s(n)$-size
  $\mathcal C$-circuits. Examples (p. 20): none against $\mathrm{SIZE}[2n+o(n)]$ if PRFs
  exist; none against $n^{1+\varepsilon}$-size $B_2$-formulas or $n^{2+\varepsilon}$-size
  $U_2$-formulas, every $\varepsilon>0$, if $\mathsf{NC}^1$ PRFs exist; none against
  depth-$d$ $\mathsf{TC}^0$ with $n^{1+O(\phi^{-d})}$ wires if $\mathsf{TC}^0$ PRFs exist.
  P. 19: standard PRFs can be built in "$n^{1.01}$ size $B_2$ formulas". Theorem 3.3
  (p. 21): if $\mathcal C$ computes PRFs in polynomial size, a bootstrapping result whose
  byproduct puts error-correcting codes or almost universal hash functions in
  $\mathcal C$-circuits of size $s_{th}(n)-n^{\Omega(1)}$, and an explicit result for
  $s_{tr}(n)$-size $\mathcal C$-circuits resting on a black-box natural property, give
  $s_{th}(n)>s_{tr}(n)$. P. 24: their barrier limits improving the $n^{3+\varepsilon}$
  magnification threshold of Oliveira, Pich, Santhanam by a better code, "since we can prove
  PRF lower bound against probabilistic $U_2$-formulas of size $n^{2-o(1)}$".
- Bogdanov (2), ICALP text. P. 22:2: the $\mathsf{NC}^1$ candidates "suggest that explicit
  size $n^C$ lower bounds for formulas is out of reach for current techniques for
  sufficiently large values of the exponent $C$"; the values of $C$ "are apparently rather
  large, so they are unlikely to explain the perceived barriers of $n^2$ and $n^3$ for
  general and De Morgan formula size, respectively". No value of $C$ is stated in the
  source. Theorem 6 (p. 22:10): for every $n$, $k$, $\varepsilon$ there is a
  $(2^k,\varepsilon)$-biased $F:\{0,1\}^n\to\{0,1\}$ of fan-in-two formula size
  $O(nk^2\cdot\log 1/\varepsilon)$; unconditional. P. 22:3 and p. 22:11: in the parameter
  regimes of items 1 and 2 of Theorem 1, $F$ has formula size $O((n\log n)^2)$ (fan-in two)
  and De Morgan formula size $O(n^4(\log n)^3)$. P. 22:3: "We view this as a barrier to
  proving super-quadratic lower bounds for general formulas, and super-quartic ones for De
  Morgan formulas." Notion: "In the notation of Razborov and Rudich, our barriers are
  $\oplus$-natural, where $\oplus$ is the class of parity functions. However, they are not
  quasipolynomial-size-natural", since $F$ is in $\mathsf{AC}^0[\oplus]$ (polynomial size,
  depth 3), which "is known not to contain cryptographic pseudorandom functions". Open, as
  the source says: whether the bounds can be matched by a construction "plausibly secure
  with respect to all subexponential-size circuits". Size: leaves (p. 22:4). Uniformity of
  $F$: not stated in the source.
- Loff, Sherif, Talebanfard, Ugazio (2), v1, p. 6, "Related work": the barrier "rules out
  natural proofs of lower bounds against strong complexity classes that contain
  sufficiently secure PRFs"; "However, the barrier does not seem to address why even for
  weaker classes we are stuck. For example, we have failed to prove super-quadratic
  lower-bounds against branching programs since Nečiporuk in 1966 [42, 50], or super-cubic
  lower-bounds against Boolean formulas [55, 35, 5, 33, 44, 21, 56], or super-linear
  lower-bounds against Boolean circuits (we are stuck at $5n$ [38, 34]). It is conceivable
  that there are PRFs precisely at these thresholds." The cited formula works are
  Subbotovskaya, Khrapchenko, Andreev, Impagliazzo and Nisan, Paterson and Zwick, Håstad,
  Tal (reference list). Basis, size measure and uniformity: not stated in the passage. The
  paper proves nothing on formulas; its theorems are for $\mathsf{AC}^0$-natural proofs
  against depth-$d$ circuits (abstract; Theorem 3, p. 5).
- Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman (3), journal author copy. The sizes up to
  which the source derives a natural property, by compression (Theorem 3.6, p. 21; p. 46):
  De Morgan formulas of size $n^d$, $d<2.5$; formulas over the complete basis and
  branching programs of size $n^d$, $d<2$ (leaves; nodes; p. 12). Compressed size
  $2^{n-n^\epsilon}$; time $\mathrm{poly}(2^n)$. P. 51, stated without proof: compression for
  De Morgan formulas "of size almost $n^3$" follows from Komargodski, Raz, Tal (2013); (4)
  the next sentence says the #SAT algorithm from that route "is only randomized (due to the
  notion of random restrictions used there)", and the source does not say whether the
  near-cubic compression would be deterministic (my reading; item 6). P. 46:
  compression for $\mathcal C$ "implies that there is no strong PRG in $\mathcal C$";
  "strong" is not quantified there. P. 49 (page image): compressing functions computed by
  $\mathsf{AC}^0$ circuits of size $2^{n^\epsilon}$, $\epsilon\gg 1/d$, "is difficult since
  every function computable by a polynomial-size $NC^1$ circuit has an equivalent $AC^0$
  circuit of size $2^{n^\epsilon}$"; such compression "would imply a natural property in the
  sense of Razborov & Rudich (1997) useful against $NC^1$. The latter implies that no strong
  enough PRG can be computed by $NC^1$ circuits (Allender et al. 2008; Razborov & Rudich
  1997)". Theorem 7.4 (pp. 49 to 50): for every $\epsilon>0$ there is $d$ such that a
  deterministic polynomial-time algorithm compressing truth tables of $f\in\mathsf{AC}^0_d[2^{n^\epsilon}]$
  to circuits of size less than $2^n/n$ gives $\mathsf{NEXP}\not\subset\mathsf{NC}^1$ (p. 50
  from the text layer). Remark 7.3 (p. 49): a compression algorithm for $\mathsf{ACC}^0$
  "would yield a natural property for $ACC^0$", while "the overall lower bound proof would
  still use non-natural arguments".
- Guo, Komargodski, "Negation-limited formulas" (3). **Not found in the version read**
  (APPROX-RANDOM 2015 text; searched for "natural" and "Razborov"), nor in ECCC TR15-026
  revision 1 (same search). Printed in the ECCC original (21 Feb 2015), p. 17 (file
  page 18; read on the page image at 200 dpi); of the versions checked, only there; (4)
  whether the TCS 2017 version prints it is not determined (not opened): "one can combine the natural-proofs technique
  of Razborov and Rudich [RR97] and known lower bounds for formulas [Hås98, Tal14] to rule
  out the existence of super strong (say $(2^{n^{1-O(1)}},2^{-n^{1-O(1)}})$-secure) PRFs
  computable by formulas of size $O(n^{3-o(1)})$". (The image shows a capital $O$ in both
  exponents $1-O(1)$; the second audit transcribed a lowercase $o$.) (4) Basis and size, as
  the original fixes them (p. 8, file page 9, text layer): "We consider formulas over the De
  Morgan basis $B_{DM}=\{AND,OR,NOT\}$, where the AND and OR gates are of fan-in two.
  Whenever we refer to formulas we actually refer to De Morgan formulas"; size $L(F)$ is
  the number of leaves. (The third run's "on general 'Boolean formula' size" was my reading,
  unmarked, and wrong; withdrawn.) The Theoretical Computer Science version (2017) was not
  opened (automated fetch refused). Recorded in the form fixed by the ruling
  `2026-12-08-M-04-chair-1.md`.
- Bogdanov, Rosen (4), ePrint 2017/652, Section 6.2, p. 39 (page image): "Any function
  family implemented by AND/OR formulas of size $k^{3-\varepsilon}$ for any
  $\varepsilon>0$ and sufficiently large $k$ is not $(2^{O(k)},\frac12)$-pseudorandom. This
  follows from Håstad's proof of hardness for the Andreev function [74] (see also [39])",
  listed among the consequences that "Razborov and Rudich derive" by Proposition 13. The
  statement is unconditional. The size reached is $k^{3-\varepsilon}$, every
  $\varepsilon>0$, $k$ the input length; the security level ruled out is
  $(2^{O(k)},\frac12)$: distinguishers are oracle circuits of size $2^{O(k)}$, advantage
  $\frac12$. Basis AND/OR; fan-in, size measure and uniformity not stated in the passage.
  The notion of natural is the survey's (item 6). P. 40: "PRFs cannot be constructed in
  any class that is (a) learnable or (b) has a natural property."
- Boneh, Ishai, Passelègue, Sahai, Wu, "Exploring crypto dark matter: new simple PRF
  candidates and their applications" (4); TCC 2018, LNCS, pp. 699 to 729, doi
  10.1007/978-3-030-03810-6_25 (Crossref: title, Boneh, 2018; match; not opened); read in
  the ePrint 2018/1218 file through the Internet Archive (snapshot of 17 Feb 2026; ePrint
  revision history not checked), Remark 7.15, p. 49 (text layer): if the encoding and the
  evaluation are computed by circuits of size $O(\lambda)$ (Conjecture 7.12), "we obtain a
  candidate strong PRF with exponential security that can be computed by linear-size
  circuits. This gives an 'asymptotically optimal' PRF that rules out natural proofs of
  super-linear circuit lower bounds in the sense of Razborov and Rudich [RR94]"; "Assuming
  it is indeed exponentially secure, natural proof techniques cannot prove super-linear
  circuit lower bounds." Circuits, conjectured security; nothing on formulas. (Found in the
  fourth run's sweep; cited as [BIPSW18] by Fan, Li, Yang and as [19] by Ball and others.)
- On $n^{1+\varepsilon}$ bounds: the statements found are those of Miles, Viola p. 3
  (circuits; $\mathsf{TC}^0$) and of Fan, Li, Yang (black-box, $B_2$-formulas and circuits).
  On fixed-degree polynomial bounds: Allender, Koucký p. 14:32 to 14:33 and Miles, Viola
  p. 3 above.
- For Razborov-Rudich naturalness with $\mathsf P$ or quasi-polynomial constructivity
  against De Morgan formulas of a fixed size $n^{c}$: no source found that states a
  threshold exponent under a cryptographic assumption, after a search under: "natural
  proofs" with "formula size" and "threshold", "cubic", "super-cubic",
  "$n^{3+\varepsilon}$", "De Morgan formulas"; and, in the second run, the queries of the
  search record below; and, in the third run, the sweep recorded in
  `ledger/2026-12-09-R-02-scout-3.md`. The nearest statements are Bogdanov p. 22:2 (no value of $C$), his
  $\oplus$-natural barrier at super-quartic size (p. 22:3), Loff and others p. 6 (the
  question stated, not answered), and Fan, Li, Yang p. 20 (black-box notion, $n^{2+\varepsilon}$).
  (3) Chen and others 2015 derive a natural property for sizes $n^d$ with $d<2.5$ (De
  Morgan) and $d<2$ (complete basis, branching programs) (bullet above); they state no
  threshold under a cryptographic assumption. The Guo, Komargodski sentence
  at $O(n^{3-o(1)})$ is printed in the ECCC original and not in the later versions checked;
  (4) the TCS version was not opened (bullet above). (4) Bogdanov, Rosen p. 39 state,
  unconditionally, that AND/OR formulas of size $k^{3-\varepsilon}$ hold no
  $(2^{O(k)},\frac12)$-PRF (bullet above); in Section 6, read in full, they state no
  threshold above cubic size. Also,
  in the fourth run, the reference-list sweep recorded in `ledger/2026-12-09-R-02-scout-4.md`.

### Search record (second run)

Web queries, word for word:
1. `Bogdanov "Small bias requires large formulas" journal version`
2. `"The Switching Lemma shows what the Switching Lemma cannot prove" Loff Sherif Talebanfard Ugazio`
3. `"natural proofs" "De Morgan formulas" barrier "pseudorandom functions" formula size lower bounds`
4. `"natural proofs barrier" formulas "super-cubic" OR "cubic" formula lower bounds pseudorandom`
5. `"naturalizes" OR "naturalizable" "formula lower bound" shrinkage "natural property" Andreev`
6. `"pseudorandom functions" "formula size" "natural proofs" quadratic Nechiporuk Khrapchenko barrier`
7. `Ball Holmgren Ishai Liu Malkin decomposable randomized encodings "natural proof" super-quadratic Nechiporuk formula`
8. `"KRW conjecture" OR "Karchmer-Raz-Wigderson" "natural proofs" formula lower bounds largeness barrier`
9. `par.nsf.gov 10337890 natural proofs formulas`
10. `"How Friendly Can a Garbling-Friendly PRF Be" eprint OR arxiv OR ECCC`
11. `"branching programs" "natural proofs" barrier "super-quadratic" OR "quadratic" lower bounds pseudorandom functions Nechiporuk`
12. `Khrapchenko bound parity formula "natural property" OR "natural proof" largeness constructivity "formal complexity measure"`
13. `"gate elimination" "natural proofs" OR "natural property" OR "naturalize" circuit lower bound barrier`

Names under which the statement was searched: "natural proofs" for formulas; "natural
proofs barrier" at cubic or super-cubic size; "naturalizes" or "naturalizable" formula
bound; "natural property" with formal complexity measures; PRFs of small formula size.
Opened from these results: Bogdanov (ICALP, both ECCC versions); Ball and others (ITCS);
Blum (arXiv v3); Chen and others, quantum natural proofs (arXiv v2): no statement on
formula bounds. Already in the sheet or in the audit's record: Fan, Li, Yang; Filmus,
Meir, Tal; Gavinsky and others; Dinur, Meir; Loff and others. Not opened: Chow, "Almost
natural proofs" (arXiv 0805.1385; on circuits in general, per the result snippets only);
the record par.nsf.gov 10337890 (the search did not identify it).

## Seed check

### `e2/STATE.md` N19

1. "Under standard assumptions there are pseudo-random functions in $\mathsf{NC}^1$, even in
   $\mathsf{TC}^0$ (Naor, Reingold)." **Confirmed.** Naor, Reingold, Construction 4.1
   (p. 14), Theorems 4.1 (p. 15) and 4.3 (p. 16) under DDH (Assumption 3.1, p. 12), and
   Theorem 4.5 (p. 21: $\mathsf{TC}^0$ after preprocessing of the key); Section 5 gives the
   same under GDH and factoring; security against polynomial-time adversaries. $\mathsf{NC}^1$
   by the inclusion $TC^0\subseteq NC^1$ printed by Razborov, Rudich p. 22 (Naor, Reingold
   p. 21 cite Beame, Cook, Hoover for multiple product in $\mathsf{NC}^1$). Fan, Li, Yang
   p. 3 and p. 23 call DDH, factoring and ring LWE "standard". Recorded with the verdict,
   not as separate verdicts: Razborov, Rudich's own sentence on subset sum is "exists" in
   the ECCC version (p. 19) and "should exist" in the author copy (p. 22); Bogdanov
   p. 22:2 says $\mathsf{NC}^1$ "is believed to contain pseudorandom functions"; Loff and
   others p. 3, footnote 1, say the depth-$(1+\epsilon)\log n$ PRFs of Fan, Li, Yang have "a
   different notion of security".
2. "Then no constructive and large property is useful against polynomial-size formulas
   (Razborov, Rudich)." **Corrected.** Razborov, Rudich prove no theorem for formulas or
   for $\mathsf{NC}^1$. Their Theorems 4.1 and 4.4 concern $\Lambda=\mathsf{P/poly}$. For
   $\mathsf{NC}^1$ and $\mathsf{TC}^0$ they write in the conclusion (p. 22) that a natural
   proof "becomes difficult or impossible", under a "plausible conjecture"; the general
   remark (p. 17) asks PRFs "sufficiently secure against $\Gamma$-attack", unquantified.
   The consequence for $\mathsf{TC}^0$ is drawn by Naor, Reingold (p. 6), and needs the
   assumption against a subexponential-time adversary: then "there are no Natural Proofs
   for separating $TC^0$ from $P/poly$". In the author copy of Razborov, Rudich read, the
   consequence for polynomial-size formulas is not drawn; it is drawn by others ((4) this
   sentence is narrowed from the third run's "The consequence for formulas is drawn by
   others, not by Razborov, Rudich"): Bogdanov p. 22:2, the $\mathsf{NC}^1$ candidates "suggest" that
   explicit $n^C$ formula bounds are "out of reach for current techniques" for sufficiently
   large $C$, with no value of $C$; Fan, Li, Yang p. 20, for black-box natural properties
   and $n^{1+\varepsilon}$-size $B_2$- or $n^{2+\varepsilon}$-size $U_2$-formulas, if
   $\mathsf{NC}^1$ PRFs exist. The phrase "polynomial-size formulas" is not in Razborov,
   Rudich or in Naor, Reingold; Bogdanov p. 22:2 says $\mathsf{NC}^1$ is "equivalent in
   power to polynomial-size formula families". (4) Recorded beside the verdict, without a
   ranking: Bogdanov, Rosen, ePrint 2017/652, p. 39, list among the consequences that
   "Razborov and Rudich derive" (citing the STOC 1994 version, not opened) that "Any
   function family implemented by AND/OR formulas of size $k^{3-\varepsilon}$ for any
   $\varepsilon>0$ and sufficiently large $k$ is not $(2^{O(k)},\frac12)$-pseudorandom",
   following from Håstad's proof for the Andreev function. My reading: that statement is
   unconditional and concerns size $k^{3-\varepsilon}$, not polynomial size, so the
   verdict "corrected" stands; the attribution differs from what the author copy read
   prints (item 7, Razborov, Rudich bullet).
3. "By memory, the shrinkage bound is natural." **Confirmed.** Razborov, Rudich Section 3.4,
   pp. 12 to 13 ($\mathsf{AC}^0$-natural, for the bounds on Andreev's function up to Håstad's
   almost $n^3$). Also Allender, Koucký, published p. 14:32; Fan, Li, Yang p. 20 (natural in
   the sense of Razborov, Rudich; not, it seems, black-box natural; see also p. 21);
   Bogdanov p. 22:3 (Theorem 1 matches Tal's De Morgan bound and explains hardness "by a
   single natural property, namely small bias"). (3) Chen, Kabanets, Kolokolova, Shaltiel,
   Zuckerman, journal author copy, pp. 4, 21, 46: from the lower-bound proofs by random
   restrictions for De Morgan formulas (Andreev; Håstad; Subbotovskaya) they extract a
   compression algorithm for De Morgan formulas of size $n^d$, $d<2.5$, and compression
   gives "a $\mathcal C$-useful natural property" in the sense of Razborov, Rudich (item 6).
   (3) Carmosino, Impagliazzo, Kabanets, Kolokolova, CCC 2016, p. 10:6, list the bound for
   Andreev's function against De Morgan formulas of size $n^{3-\epsilon}$ and say: "All the
   lower bounds listed above belong to the natural proofs framework" (item 6).

### `e2/STATE.md` N20 (only: does a source call the row's lemma natural)

| Row | Lemma | Statement found |
| --- | --- | --- |
| Circuits, full binary basis | gate elimination | none calls it natural, after a search under: "gate elimination" with "natural proofs", "natural property", "naturalize" (query 13 of the search record in item 7; it returned the two sources below). Fan, Li, Yang p. 8: "not being black-box natural (at least in our eyes)"; p. 20: the bounds above $2n$ "highly rely on a non-black-box procedure". Razborov, Rudich: gate elimination not discussed (read in full). Golovnev, Hirsch, Knop, Kulikov, ECCC TR16-119 rev. 1, p. 11: "The natural proofs argument implies the following limitation for the gate elimination method": if subexponentially strong one-way functions exist, then for any class of predicates containing at least a $\frac1n$ fraction of $B_n$, any measure computable in time $2^{O(n)}$ and any family of substitutions enumerable in time $2^{O(n)}$, gate elimination "cannot prove lower bounds better than $O(n)$"; "the measures considered in this work are not known to be effective" (page image). Carmosino, Dang, Jackman, arXiv 2602.17942 v1, p. 23:6: the relativization, natural proofs and algebrization barriers "are not known to apply to gate elimination" |
| De Morgan formulas | shrinkage | natural: Razborov, Rudich pp. 12 to 13; Allender, Koucký, published p. 14:32; Fan, Li, Yang p. 20 (sense of Razborov, Rudich), p. 22 (Tal's shrinkage theorem "black-box natural"); Bogdanov p. 22:3 (small bias, "a single natural property", reproves Tal's bounds). Not black-box natural: Fan, Li, Yang pp. 8, 20, 21 for the bounds on Andreev's function. (3) Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman pp. 4, 21, 46: a "$\mathcal C$-useful natural property" from the random-restriction proofs for De Morgan formulas, at size $n^d$, $d<2.5$ (item 6). (3) Carmosino, Impagliazzo, Kabanets, Kolokolova p. 10:6: Andreev's function not in De Morgan formulas of size $n^{3-\epsilon}$ is among lower bounds that "belong to the natural proofs framework" (item 6). (4) Bogdanov, Rosen p. 39: from "Håstad's proof of hardness for the Andreev function", a property natural (in their sense) for AND/OR formulas of size $k^{3-\varepsilon}$, attributed to Razborov, Rudich; the passage does not use the word "shrinkage" (item 6) |
| Formulas, full binary basis | Nechiporuk | natural "in the sense of [RR97]": Fan, Li, Yang p. 20. Bogdanov p. 22:3: Theorem 1, item 1 matches Nečiporuk's bound for fan-in-$c$ formulas and rests on "a single natural property, namely small bias". Ball and others p. 86:3 and footnote 3, p. 86:4: "the natural property used in Nečiporuk's method"; the footnote is attached to a DRE bound, and p. 86:3 names formulas and branching programs as classes bounded by the method (item 6). (3) Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman pp. 21, 46: a "$\mathcal C$-useful natural property" for formulas over the complete basis of size $n^d$, $d<2$; the source names no lower-bound proof, Nečiporuk's or other, for this class (item 6) |
| Branching programs | Nechiporuk | (3) **Corrected.** The first two runs wrote that no source names Nečiporuk's branching-program bound as natural. Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, journal author copy: p. 4 lists the lower bounds "for branching programs (Nechiporuk 1966)" among the proofs from which they extract a compression algorithm; Theorem 3.6 (p. 21) compresses branching programs of size $n^d$, $d<2$; p. 46: compression gives "a $\mathcal C$-useful natural property" in the sense of Razborov, Rudich (item 6). Ball and others p. 86:3 and footnote 3, p. 86:4 (2): "the natural property used in Nečiporuk's method", attached to a DRE bound; p. 86:3 names branching programs among the classes the method bounds. Loff and others p. 6 name the missing super-quadratic branching-program bound and say the barrier "does not seem to address" it. Blanket statements of Razborov, Rudich pp. 2, 6, 7: scope as in item 6 |
| Threshold circuits, depth $d$ | Impagliazzo, Paturi, Saks | natural: Allender, Koucký, published p. 14:32 ("These are natural proofs"). Fan, Li, Yang p. 20 call the restriction lemma of their Lemma 8.3 (p. 44; "variants" in [CSS18; Tel18; HHTT21]) black-box natural against $\mathsf{TC}^0$ of wire complexity $n^{1+\Omega(c^{-d})}$; they do not name Impagliazzo, Paturi, Saks there (scout's remark) |
| Unbounded fan-in, depth $d$ | switching lemma | $\mathsf{AC}^0$-natural: Razborov, Rudich pp. 7 to 8 (bounds of Furst, Saxe, Sipser, Yao, Håstad thesis); Fan, Li, Yang p. 18 (distinguishers more efficient than natural proofs require); Loff and others, Section 3.1.1, pp. 10 to 11: the switching-lemma proof for parity gives a natural property testable by an $\mathsf{AC}^0$ circuit of depth 2 and size $O(N^2)$, "That this proof is $AC^0$-natural had already been observed by Razborov and Rudich" |

### `e2/CHARTER.md` X2 (only what the sources say; no verdict)

- Fan, Li, Yang p. 20: assuming $\mathsf{NC}^1$ PRFs exist, no black-box natural property
  against $U_2$-formulas of size $n^{2+\varepsilon}$; the cubic bounds are natural in the
  sense of Razborov, Rudich but do not seem black-box natural. Pp. 22 to 24: the $n^{2-o(1)}$
  probabilistic $U_2$-formula bounds behind two magnification results are black-box natural.
- Razborov, Rudich p. 22: a natural proof against $\mathsf{NC}^1$ "becomes difficult or
  impossible", under a plausible conjecture; no size threshold given.
- Miles, Viola p. 3: no natural proof against circuits of size $n^c$ for some constant
  $c\ge2$, from PRFs of security $2^{s^{\Omega(1)}}$; nothing specific to formulas.
- Allender, Koucký pp. 14:32 to 14:33: natural properties useful against any fixed
  polynomial size exist; the barrier needs one property for every $n^k$.
- Chen and others, footnote 7, p. 25:6: their formula-type frontier bounds naturalize.
- Gavinsky, Meir, Weinstein, Wigderson p. 115; Ignatiev, Mihajlin, Smal p. 2: the KRW
  route to super-polynomial formula bounds does not seem to fall in the framework
  (largeness).
- Bogdanov pp. 22:2 to 22:3: "The values of $C$ in these constructions (for the requisite
  levels of hardness) are apparently rather large, so they are unlikely to explain the
  perceived barriers of $n^2$ and $n^3$ for general and De Morgan formula size,
  respectively" (p. 22:2; third run: the second run's paraphrase had lost the subject and
  the word "apparently"); an unconditional $\oplus$-natural barrier at
  super-quadratic size for general formulas and super-quartic size for De Morgan formulas,
  "not quasipolynomial-size-natural".
- Loff and others p. 6: the barrier "does not seem to address" the super-cubic formula,
  super-quadratic branching-program and super-linear circuit thresholds; "It is conceivable
  that there are PRFs precisely at these thresholds."
- (3) Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman, journal author copy pp. 4, 21, 46,
  49: natural properties, by compression, from the random-restriction proofs, for De Morgan
  formulas of size $n^d$, $d<2.5$, and for complete-basis formulas and branching programs
  of size $n^d$, $d<2$; compression for $\mathcal C$ "implies that there is no strong PRG in
  $\mathcal C$"; compression for $\mathsf{AC}^0$ of size $2^{n^\epsilon}$ would give a
  natural property useful against $\mathsf{NC}^1$ (item 7).
- (3) Edmonds, Impagliazzo, Rudich, Sgall p. 4; Mihajlin, Smal p. 38:2: on communication
  routes to depth bounds, as recorded in item 6 (Karchmer, Wigderson row).
- (3) Guo, Komargodski: a natural-proofs limit for PRFs computable by De Morgan formulas
  (fan-in two, size in leaves; (4) the original's p. 8) of size $O(n^{3-o(1)})$ is printed
  in the ECCC original, p. 17, and was not found in revision 1 or in the APPROX-RANDOM
  text, the version read; (4) the TCS 2017 version was not opened (item 7).
- (4) Bogdanov, Rosen p. 39: AND/OR formulas of size $k^{3-\varepsilon}$ are not
  $(2^{O(k)},\frac12)$-pseudorandom, attributed to Razborov, Rudich and to Håstad's proof
  for the Andreev function; unconditional; their own notion of natural, with smallness at
  density one half and constructivity by oracle circuits of size $2^{O(k)}$ (items 6, 7).
- For Razborov-Rudich naturalness against De Morgan formulas above cubic size, no source
  states a threshold exponent under a cryptographic assumption (search terms in item 7).

## Abstract against full text

- Razborov, Rudich. Abstract: under a hardness assumption natural proofs cannot prove
  super-polynomial bounds for general circuits. Full text: Theorem 4.1 is stated for
  $\mathsf{P/poly}$-natural proofs and needs an exponentially hard generator,
  $H(G_k)>2^{k^{\epsilon}}$ (p. 15). It rules out properties constructive in
  $\mathsf{P/poly}$, a larger class than the $\mathsf P$ of the default definition, so it is
  stronger than the same statement for $\mathsf P$-natural proofs (scout's remark).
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
  consequences are drawn in the text (pp. 20 to 24), not in the abstract.
- Bogdanov. Abstract: "a natural-type barrier against substantially stronger lower bounds
  for general formulas". Full text p. 22:3: the barrier is $\oplus$-natural and "not
  quasipolynomial-size-natural"; it also covers De Morgan formulas, at super-quartic size.
  The ECCC original calls the same barriers "not of the natural type".
- Loff and others. Abstract: an unconditional barrier for $\mathsf{AC}^0$-natural proofs
  against constant-depth circuits. Full text: formulas appear only in "Related work"
  (p. 6), as a question; no result on formulas.
- Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman (3). Abstract: compression for (De
  Morgan) formulas and branching programs "of the size for which the lower bounds for the
  corresponding circuit class are known". Full text: the sizes proved are $n^d$, $d<2.5$,
  for De Morgan formulas and $d<2$ for complete-basis formulas and branching programs
  (Theorem 3.6, p. 21); p. 51 says size "almost $n^3$" for De Morgan formulas follows from
  Komargodski, Raz, Tal, without a proof in the paper. The abstract names "natural property"
  only as a keyword; the derivation is in Section 7 (p. 46).

## Not verified

- The printed JCSS version of Razborov, Rudich: not opened. Differences from the author
  copy not determined.
- ECCC TR94-010: compared on page images only (pp. 1, 9, 12 to 14, 19).
- Page images read. First run: Razborov, Rudich author copy pp. 3, 4, 7, 12, 13, 15, 16,
  17, 20, 22; ECCC pp. 1, 9, 12 to 14, 19; Naor, Reingold pp. 6, 14, 21, 22; Banerjee,
  Peikert, Rosen p. 16; Fan, Li, Yang pp. 3, 20. Second run: Razborov, Rudich author copy
  pp. 2, 14, 15, 18, 20; ECCC title page (250 dpi) and printed p. 19; Bogdanov pp. 22:2,
  22:3; Loff and others p. 6; Fan, Li, Yang pp. 21 to 24; Allender, Koucký published
  p. 14:32; Chen and others pp. 25:3, 25:4; Golovnev and others p. 11.
- Formulas taken from extracted text only: Razborov, Rudich pp. 5, 6, 8 to 11, 19, 21 (in
  particular the definition of formal complexity measure on p. 19); Naor, Reingold
  pp. 12, 15, 16, 22 to 28; Banerjee, Peikert, Rosen pp. 3, 5, 14, 15, 17 (Theorems 5.2,
  5.3, the $\mathsf{TC}^0$/$\mathsf{TC}^1$ superscripts); Miles, Viola pp. 1, 3, 4, 10, 11,
  19; Fan, Li, Yang pp. 5, 8, 10, 17 to 19, 37, 44 (in particular "Smallness" on p. 17);
  Allender, Koucký p. 14:33; Chen and others pp. 25:5, 25:6; Gavinsky and others p. 115;
  Ignatiev and others p. 2; Bogdanov pp. 22:4, 22:10, 22:11; Loff and others pp. 3, 5,
  10 to 11; Golovnev and others p. 12; Ball and others pp. 86:1, 86:4, 86:11; Blum pp. 4
  to 5.
- Naor, Reingold, Theorem 4.5: the integer named "$i$" and the depth "$d$" are as printed;
  I did not resolve which constant the source means.
- Krause, Lucks; Impagliazzo, Naor; Kharitonov; Raz (ECCC note): not opened. Every
  statement about them is reported by another source.
- Naor, Reingold, Rosen: only the title page was read; the absence of a $\mathsf{TC}^0$
  claim rests on a text search.
- Miles, Viola: security of the candidates is conjectural in the source.
- The Internet Archive copies (Naor's page, the ePrint PDF) were taken as faithful copies
  of the open originals.
- Bogdanov: the ECCC versions were compared with the ICALP text in Section 1 only.
- Loff and others: Sections 3.1.2 to 6 and the appendices were not read; the absence of
  further formula statements rests on a text search.
- Golovnev and others: the JCSS version (2018) and the MFCS version were not compared with
  ECCC revision 1. Ball and others, Blum: read only at the places named; other versions not
  searched beyond one query each.
- (3) Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman: the journal print (closed) was not
  opened; differences from the author copy not determined. Read: pp. 1 to 22 and 46 to 52
  of the author copy; Sections 3.4 to 6 (pp. 22 to 46) only by text search. Page images:
  pp. 4, 5, 21, 46, 49. Formulas from the text layer only: pp. 3, 10, 12, 18, 19, 50, 51.
  The ECCC and CCC versions were compared only at the passages listed in Section 0.
- (3) Guo, Komargodski: the Theoretical Computer Science version (2017) was not opened.
  The basis of the formulas in the sentence of the ECCC original, p. 17, was not checked
  beyond the words "Boolean formula" of Theorem 4.13.
- (3) Laplante, Lee, Szegedy; Edmonds, Impagliazzo, Rudich, Sgall; Mihajlin, Smal: read
  only at the passages quoted, from the text layer. The journal version of Laplante, Lee,
  Szegedy was not opened.
- (3) Ball and others, footnote 3: its anchor (the $\Omega(n^2/\log n)$ DRE bound) and
  p. 86:3 were read from the text layer only.
- (3) Golovnev and others, p. 12, the drag-along sentence: text layer only.
- (4) Bogdanov, Rosen: the book chapter (closed) was not opened; differences from the
  ePrint text not determined. The ePrint copy is an Internet Archive snapshot, taken as a
  faithful copy of the open page. Read: Section 6 (pp. 37 to 41) and every hit of the
  full-text search; p. 39 on a page image, pp. 8, 37, 38, 40, 41 from the text layer. Other
  sections were not read.
- (4) Guo, Komargodski p. 8 (basis), Laplante, Lee, Szegedy p. 3, Ilango pp. 5, 6, 8, Chen
  and others p. 51 (the "only randomized" sentence): text layer only.
