# K-04. Prior art for seed S-K (N7) and its oracle-gate reading (N8)

Scout runs 1 and 2 of 8 Dec 2026, before the builder run (rule 2 of the rules added
for expedition 2). Run 2 answers `ledger/2026-12-08-K-04-auditor-1.md`. Status claimed:
sourced for the statements of Section 2, with the version read and the read depth per
source in Section 1. The comparison table of Section 4 is the scout's comparison; its
status is derived. Everything marked "scout's remark" or "scout's reading" is my own
and is unaudited. No proofs. Nothing here says whether N7 is correct; that is the
builder's run.

The audited sheet `notes/k/K-02-karchmer-raz-wigderson-1995.md` (KRW below) is not
redone. Its Sections 2, 3 and 5 are taken as given. K-02 read the author copy (pages 1
to 15). Run 2 also opened the owner's copy of the printed journal text; where a KRW
passage is cited below, both pages are given: "journal p. 197; author copy p. 8 (K-02)".
This note adds what later papers and expositions state.

## 0. The search

**Run 1.** Names under which the statement was searched, with the terms used:

1. The weak forms of the conjecture: "KRW conjecture" with "weak version", "weak KRW
   conjecture", "suffices", "P not in NC1".
2. Truth tables as input: "multiplexor relation", "iterated multiplexor",
   "tree-evaluation function", "truth table" with "composition".
3. Iterated composition of random functions: "composition of random functions",
   "depth", "log n/log log n".
4. The per-level threshold: "omega(log n)" per level of composition; "c log n" per
   level; "3 log n" with composition; "(1+eps) log n".
5. The oracle-gate reading: "oracle gates" with "small fan-in", "depth", "locality",
   "Karchmer-Wigderson"; "Yao local computation 1989".
6. Expositions: "Mathematics and Computation" with "KRW"; "On the works of Avi
   Wigderson".

Run 1 used a general web search engine (eight queries built from the terms above); the
listing pages of ECCC and arXiv; Crossref and doi.org; the reference lists and
related-work paragraphs of every source opened. The eight queries of run 1 were not
recorded word for word, and run 2 cannot reconstruct them.

**Run 2.** Queries to a general web search engine, word for word, on 8 Dec 2026:

- Q1. `"iterated multiplexor" "one function per level" truth table composition depth`
- Q2. `"tree evaluation" "same function" each level truth table input circuit depth lower bound composition KRW`
- Q3. `KRW conjecture "truth tables" given as input composition "log n/log log n" levels uniform NC2`
- Q4. `"self-composition" KRW conjecture depth "f ⋄ f" iterated composition lower bound`
- Q5. `"iterated composition" "same function" depth complexity KRW weak hypothesis "P not in NC1"`
- Q6. `Karchmer Raz Wigderson "f ◇ f" OR "f composed with itself" depth "(1+epsilon)" NC1 NC2`
- Q7. `"multiplexer function" circuit size "O(2^n)" depth "O(n)" truth table selector lower bound textbook`
- Q8. `"iterated multiplexor" AC1 circuit construction size depth Edmonds Impagliazzo Rudich Sgall`
- Q9. `"tree evaluation" "NC^2" OR "SAC^1" OR "LogDCFL" circuit k-ary tree function at each node Karchmer Raz Wigderson conjecture`
- Q10. `"KRW conjecture" "ω(log n)" per composition weak version suffices P ⊄ NC1 folklore`
- Q11. `composition "c log n" per level depth only polynomial formula lower bound "KRW" "3 log n" barrier better-than-3 log n`
- Q12. `composition of parity "function not in NC" depth "d(2 log n)" gain via composition`
- Q13. `"oracle gates" depth lower bound technique "fan-in" "log n" composition KRW barrier depth charge`
- Q14. `"locality barrier" "circuit depth" OR "formula depth" "Karchmer-Wigderson" oracle small fan-in`
- Q15. `Yao 1989 "local computation" circuits oracle gates bounded fan-in monotone Karchmer Wigderson st-connectivity`
- Q16. `Wigderson "Mathematics and Computation" book pdf KRW conjecture composition depth "Karchmer, Raz"`
- Q17. `Jukna "Boolean Function Complexity" "Karchmer, Raz and Wigderson" composition depth conjecture draft pdf`
- Q18. `"KRW conjecture" lecture notes survey formula depth lower bounds composition exposition`
- Q19. `"Improved Composition Theorems for Functions and Relations" Koroth Meir ECCC OR arXiv`

Run 2 also queried: Crossref (`query.bibliographic`) with "Communication complexity
towards lower bounds on circuit depth", "Toward Better Depth Lower Bounds A KRW-like
theorem for Strong Composition", "Improved composition theorems for functions and
relations Koroth Meir", "Tree Evaluation is in Space O(log n log log n) Cook Mertz",
"On the works of Avi Wigderson Barak Kalai Raz Vadhan Vishnoi", "Beyond natural proofs
hardness magnification and locality Chen Hirahara"; the arXiv API with
`au:Koroth AND au:Meir` and `ti:"Improved Composition Theorems"`; the ECCC report pages
of every ECCC identifier below; the arXiv abstract pages of every arXiv identifier
below; the DROPS pages of the two LIPIcs papers of 2021 and 2025; the availability
service of the Internet Archive for three closed or moved author pages. The DBLP search
interface and the ECCC search form returned nothing usable to an automated client.

What the run-2 queries turned up that run 1 had not opened, and what was done:

- Cook, Mertz, "Tree Evaluation is in space $O(\log n\cdot\log\log n)$" (Q2, Q3, Q9):
  opened, Section 2.12.
- Wigderson's book, through an archived copy of the author's page (Q16): opened,
  Section 2.13.
- Lecture slides of Koroth, "Topics course on KRW conjecture", Fall 2020 (Q18), through
  an archived copy; talk slides of Mihajlin, "The KRW conjecture", 28 May 2021 (Q10):
  opened, Section 2.13.
- Not opened, listed for the follow-up issues: Meir's talk slides on a Warwick page and
  a Simons page (Q5, Q6, Q10; the audit opened them and reports them not nearer);
  Mihajlin, Sofronova, ECCC TR22-033 (Q11; the audit opened the CCC 2022 version and
  reports it not nearer for row 4); arXiv 2404.15613 on a depth bound for formulas with
  restricted top layers (Q11); for N8: arXiv 1704.06241, on monotone circuits with
  local oracles; arXiv 2503.24061, on magnification for formulas with oracle gates
  (Q14; the second audit read their abstracts and reports them not nearer). Pich,
  arXiv 2212.09285 (Q14), was opened in run 3: Section 2.14.

**Run 3** (answers `ledger/2026-12-08-K-04-auditor-2.md`). Opened the sources that the
second audit names: Wegener 1987 (Section 2.15), Pich 2024 (Section 2.14), and the
version of record of Chen and others (Section 2.10). Queries of run 3, word for word:
web search `Pich "Localizability of the approximation method" ora.ox.ac.uk OR pdf
computational complexity 2024` and `"Circuits and local computation" Yao 1989 pdf`;
Crossref `query.bibliographic` with "Localizability of the approximation method Pich",
"The complexity of Boolean functions Wegener 1987", "Circuits and local computation
Yao"; OpenAlex records of doi 10.1007/s00037-024-00257-0 and doi 10.1145/73007.73025.
Yao 1989, doi 10.1145/73007.73025, resolves at Crossref ("Circuits and local
computation", Yao, STOC 1989, pp. 186 to 196). OpenAlex lists it as closed, with no
repository copy; the ACM file and landing page answer 403 to an automated client; the
Internet Archive has no copy of the file. Not opened; listed for the owner.

## 1. Identification, versions, read depth

Every identifier below was resolved on 8 Dec 2026 at Crossref, or at doi.org by
content negotiation for the DataCite DOIs of LIPIcs and arXiv. Title, first author and
year match in every case unless said. "Latest open" names the latest version with an
open copy that I found; statements were read there. A difference between versions is
reported only where I saw the passage in both files; otherwise "not determined".
Publisher landing pages of Springer (link.springer.com) answered with a script check
("Client Challenge") and those of SIAM (epubs.siam.org) with a challenge page (403);
I did not go around them. Crossref lists only text-and-data-mining licences for the
Springer articles below. So no open publisher copy was found for any Springer or SIAM
version.

| Source | Versions found (identifier; date; date in the file's metadata; open copy; opened) | Version read; latest open? | Where an earlier version differs, in the statements used | Read depth |
| --- | --- | --- | --- | --- |
| Meir 2020, "Toward better depth lower bounds: two results on the multiplexor relation" | ECCC TR19-120 report: 11 Sep 2019 (listing); title page "September 11, 2019"; PDF metadata 15 Sep 2019; open; opened in run 2. Revision 1: 25 Feb 2020; title page "February 25, 2020"; metadata 25 Feb 2020; open; opened in run 2. Revision 2: posted 26 Mar 2023; title page "May 5, 2020"; metadata 26 Mar 2023; open; opened. Journal: doi 10.1007/s00037-020-00194-8, computational complexity 29 (1), article 4, online 6 Jun 2020; no open copy found | Revision 2. It is the latest open version. The journal version may be later than the text of revision 2 (title page 5 May 2020, journal online 6 Jun 2020); not determined | Report against revisions 1, 2 (text layers, compared by search and by the passages below): Conjecture 2.8 is stated with $D(f\circ(g_1,\dots,g_m))\ge D(f)+\omega(\log n)$ in the report, with $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\omega(\log n)$ in revisions 1 and 2. The proof of Proposition 2.9 is Section 2.3 of the report (the iterated multiplexor is Definition 2.14 there, with the bound $D(\mathit{IMUX}_{n,d})\ge(d-1)\alpha(n)$); it is Appendix A in revisions 1 and 2 (Definition A.1, with $C(KW_{\mathit{IMUX}_{n,d}})$). Conjecture 2.12 is titled "Weak version of the KRW conjecture" in the report, "Weak alternating version of the KRW conjecture" in revisions 1 and 2. In all three, the label 2.9 is Proposition 2.9 and the label 2.10 is Conjecture 2.10, the flawed implication from Conjecture 2.3. Revision 1 against revision 2: the full text layers differ only in Appendix B (the proof of the Kővári, Sós, Turán theorem) and in typography | Revision 2: full text, pp. 1 to 15, all sections and both appendices, as claimed by run 1. The statements recorded are those of Sections 1, 2, 4 and Appendix A; nothing from Section 3 or Appendix B is used, and run 2 did not reread them. Formulas of pp. 2, 5, 6, 13 on page images (run 1). Report and revision 1: the passages named, text layer (run 2) |
| Edmonds, Impagliazzo, Rudich, Sgall (EIRS), "Communication complexity towards lower bounds on circuit depth" | Conference: doi 10.1109/SFCS.1991.185375, FOCS 1991 (32nd Symposium), resolved in run 2 by a Crossref title search (title and first author match; Crossref gives no date); no open copy sought; not opened. Author copy (York): title page "August 8, 2000"; PDF metadata 27 Feb 2008 (Ghostscript 8.56 from dvips); open; opened. Journal: doi 10.1007/s00037-001-8195-x, computational complexity 10 (3), 210 to 246, Dec 2001; no open copy found | Author copy. Latest open version found | Not determined: the conference and journal texts were not opened | Sections: abstract and Section 1, pp. 1 to 4. P. 2 on a page image in runs 1 and 2; p. 4 on a page image in run 1 |
| Gavinsky, Meir, Weinstein, Wigderson (GMWW) | ECCC TR13-190: report of 28 Dec 2013 and revisions 1 to 11; revision 11 of 23 Oct 2017 (listing), PDF metadata 23 Oct 2017; the ECCC title is "Toward Better Formula Lower Bounds: An Information Complexity Approach to the KRW Composition Conjecture"; open; revision 11 opened in run 2, the others not. Conference: doi 10.1145/2591796.2591856, STOC 2014 (Crossref title search; title "Toward better formula lower bounds", first author Gavinsky, 2014); not opened. Journal: doi 10.1137/15M1018319, SIAM J. Comput. 46 (1), 114 to 131, online 16 Feb 2017, title "...: The Composition of a Function and a Universal Relation"; typeset text on an IAS page, open; opened in run 1 | **Run 2 read the statements in ECCC revision 11**, the latest open version (it is dated after the journal's online date) | Journal text (run 1, and run 2 by search of its text layer) against revision 11: Definitions 1.1, 1.2, footnotes 1 to 4, Conjecture 1.3, the KRW paragraph, Theorem 1.6 and Remark 1.7 have the same wording, up to typesetting. The titles differ. Revisions 1 to 10, the report and the conference version: not determined | Revision 11: sections, pp. 2, 3 (Section 1 to 1.1.1), pp. 5, 6 (Section 1.2 to 1.2.1), all four pages on page images in run 2. Journal: pp. 114 to 116, 118 to 119 (run 1) |
| Mihajlin, Smal, "Toward better depth lower bounds: the XOR-KRW conjecture" | ECCC TR20-116: report of 1 Aug 2020, revision 1 of 25 Nov 2020, revision 2 of 19 May 2021 (listing; metadata of revision 2: 19 May 2021); open; revision 2 opened in run 2, the others not. Conference: doi 10.4230/LIPIcs.CCC.2021.38, LIPIcs 200, 38:1 to 38:24, publication date 8 Jul 2021 (DROPS page, which names ECCC TR20-116 as the full version); open; opened | LIPIcs, the latest open version | Revision 2 against LIPIcs (text layers): the passage on $h$ (p. 38:2), Conjecture 11, Theorem 12 and its proof (p. 38:5) have the same wording; reference labels differ ("[KRW95]" in revision 2, "[10]" in LIPIcs). Report and revision 1: not determined | LIPIcs: sections, 38:1 to 38:7 and the reference list (38:22, 38:23). Pp. 38:2 and 38:5 on page images (run 1). Revision 2: the passages named, text layer |
| Koroth, Meir, "Improved composition theorems for functions and relations" | LIPIcs: doi 10.4230/LIPIcs.APPROX-RANDOM.2018.48, APPROX/RANDOM 2018, 48:1 to 48:18; PDF metadata 31 Jul 2018; open; opened. A copy on CORE (core.ac.uk/download/160477894.pdf) answered with a challenge page; not opened. No ECCC report, arXiv version or journal version found after a search under: Q19; Crossref title search; arXiv API (`au:Koroth AND au:Meir`, `ti:"Improved Composition Theorems"`) | LIPIcs, the only version found | No other version found | Sections: 48:1 to 48:3, 48:5 to 48:6. Text layer only |
| Meir 2025, "Toward better depth lower bounds: a KRW-like theorem for strong composition" | arXiv 2306.00615: v1 1 Jun 2023, v2 27 Jun 2023, v3 11 Jul 2023, v4 27 Jul 2023, v5 12 Feb 2025; open; v1 opened in run 2, v5 opened. ECCC TR23-078: report 30 May 2023, revisions 1 to 5 (27 Jun 2023, 11 Jul 2023, 27 Jul 2023, 11 Feb 2025, 12 Feb 2025); open; not opened. Conference: doi 10.1109/FOCS57990.2023.00064, FOCS 2023 (Crossref title search: title, Meir, 2023); not opened. Journal: doi 10.1137/23M158615X, SIAM J. Comput. 54 (5), 1193 to 1240, online 5 Sep 2025, print 31 Oct 2025; no open copy found | arXiv v5. Latest open version found; the journal text is later and closed | v1 against v5: Conjecture 1.2, Theorem 1.6, the remarks with $3.04\cdot\log n$ and $D(g)\le2\log n$ have the same wording (text layers). Proposition 1.3 cites "[Mei19, Prop. 2.9]" in v1 and "[Mei20, Prop. 2.10]" in v5. The reference [Mei20] of v5 is the journal version ("Computational Complexity, 29(1):4, 2020. Available on ECCC as TR19-120"). v2 to v4 and the ECCC revisions: not determined | v5: sections, pp. 1 to 7 (abstract, Section 1 to the start of 1.2.2). Pp. 3 and 5 on page images (run 1). v1: the passages named, text layer |
| de Rezende, Meir, Nordström, Pitassi, Robere, "KRW composition theorems via lifting" | arXiv 2007.02740: v1 6 Jul 2020, v2 27 Jan 2021, v3 7 May 2025; open; v3 opened. ECCC TR20-099: report 6 Jul 2020, revision 1 27 Jan 2021; not opened. Conference: doi 10.1109/FOCS46700.2020.00013, FOCS 2020, pp. 43 to 49; not opened. Journal: doi 10.1007/s00037-024-00250-7, computational complexity 33, article 4, online 29 Apr 2024, 97 pages; an open copy of the typeset journal text is on NSF PAR, `https://par.nsf.gov/servlets/purl/10596072`; run 2 opened its title page only | arXiv v3, the latest open version (later than the journal) | Not determined by me. The audit reports the two sentences used (pp. 4 to 5 of v3) present in the journal text | Sections: abstract and Section 1 up to "Motivation", pp. 1, 4 to 6. Text layer only |
| Dinur, Meir, "Toward the KRW composition conjecture: cubic formula lower bounds via communication complexity" | ECCC TR16-035: report 11 Mar 2016, revision 1 12 Mar 2016, revision 2 26 Jan 2017 (listing); open; report and revision 2 in `sources/pdf/`, revision 2 opened. Conference: doi 10.4230/LIPIcs.CCC.2016.3, CCC 2016 (doi.org: title, Dinur, 2016); in `sources/pdf/`; not opened by me. Journal: doi 10.1007/s00037-017-0159-x, computational complexity 27 (3), 375 to 462, online 27 Jul 2017, print Sep 2018; no open copy found | ECCC revision 2, the latest open version found | Not determined | Sections: pp. 1 to 4 (abstract, Section 1 to 1.1) and pp. 48 to 49 (opening of Section 9). Text layer only |
| Barak, Kalai, Raz, Vadhan, Vishnoi (BKRVV), "On the works of Avi Wigderson" | arXiv 2307.09524 v1, 18 Jul 2023 (only version; the arXiv comment says "To appear in The Abel Laureates 2018-2022"); open; opened. Book chapter: doi 10.1007/978-3-031-33973-8_20, "The Abel Prize" (Springer, 2024), pp. 595 to 705 (Crossref title search: title, Barak, 2024); landing page behind a script check; not opened | arXiv v1, the latest open version found; the book chapter is later and was not opened | Not determined | Section 4.6, pp. 64 to 65. P. 64 on a page image (run 1); pp. 64 to 65 text layer (run 2) |
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, "Beyond natural proofs: hardness magnification and locality" | arXiv 1911.08297 v1, 19 Nov 2019 (only version); ECCC TR19-168, 20 Nov 2019 (no revision); ITCS 2020, LIPIcs (in `sources/pdf/`; identifier not resolved in run 2); journal: doi 10.1145/3538391, J. ACM 69 (4), online 23 Aug 2022; accepted manuscript on WRAP (170343); all four files in `sources/pdf/`; version of record: DSpace@MIT, hdl 1721.1/146303, cover sheet "Version: Final published version", J. ACM 69 (4), Article 25, 49 pages; in `sources/pdf/` (`...JACM-version-of-record-DSpaceMIT-1721.1-146303.pdf`); opened in run 3 | **Run 3 reads the statements in the version of record** (DSpace@MIT copy), the latest open version. Run 1 read the accepted manuscript | Theorem 2 (items B1$^O$, B3$^O$, B4$^O$) and the paragraph on Yao are in all five files (text layers). Accepted manuscript against version of record: the same content; the adaptivity footnote is footnote 9 in the manuscript, footnote 11 in the version of record; item B1$^O$ reads "for some oracle $O$, where every oracle gate has fan-in at most $N^\varepsilon$" in the version of record and "where every oracle $O$ has fan-in at most $N^\varepsilon$" in the manuscript (text layers). arXiv v1 against the manuscript: the wording of Theorem 2 is the same, up to the placement of a footnote mark. Proposition 40 and Lemma 42 in the earlier versions: not determined | Version of record: sections, pp. 25:1 to 25:2 (abstract), 25:8 to 25:10 (Theorem 2, the paragraph on Yao), 25:28 to 25:29 (Section 5.1.1: Proposition 40, Lemmas 41, 42, proof of item A3$^O$); pp. 25:28, 25:29 on page images, the rest text layer. Accepted manuscript (run 1): printed pp. 1, 8 to 10, text layer |
| Chukhin, Kulikov, Mihajlin, "Toward better depth lower bounds: strong composition of XOR and a random function" | arXiv 2410.10189: v1 14 Oct 2024, v2 13 Jan 2025, v3 29 Jan 2025 (metadata 30 Jan 2025); open; v3 opened in run 2. Conference: doi 10.4230/LIPIcs.STACS.2025.26, LIPIcs 327, 26:1 to 26:15, publication date 24 Feb 2025 (DROPS page); open; opened | LIPIcs, the latest open version | v3 against LIPIcs (full text layers compared by `diff`): the abstract, pp. 26:2 to 26:3 and Corollary 2 agree up to typesetting and affiliations. One formula differs, in their restatement of Meir's theorem (their Theorem 1, p. 26:3): "$CC(KW_f)$" in v3, "$\log CC(KW_f)$" in LIPIcs (text layer only; not checked on a page image; not used here). v1 and v2: not determined | LIPIcs: sections, 26:1 to 26:3. Text layer only |
| Cook, Mertz, "Tree Evaluation is in space $O(\log n\cdot\log\log n)$" (added in run 2) | ECCC TR23-174, 15 Nov 2023 (no revision); open; opened. Conference: doi 10.1145/3618260.3649664, STOC 2024, 1268 to 1278 (Crossref title search: title, Cook, 2024); not opened. Journal: doi 10.1137/24M1690126, SIAM J. Comput., STOC24-120 to STOC24-150, 10 Oct 2025 (Crossref title search: title, Cook, 2025); closed. A copy on the second author's page (`iuuk.mff.cuni.cz/~iwmertz/papers/cm25...pdf`) has a title footnote "A previous version of this work appeared in STOC'24" and thanks the reviewers of SIAM J. Comput.; scout's reading: an author copy of the journal version; opened | The author's copy of the journal version (cm25), the latest open version found | ECCC report against cm25 (text layers, and cm25 pp. 16, 17 on page images): the conjecture is stated "for almost all functions $g_1,g_2$" in the report (Conjecture 1), "for large enough $n_1,n_2$, every function $g_1$, and at least a 2/3 fraction of functions $g_2$" in cm25 (Conjecture 6.1). The lemma is Lemma 17 in the report, Lemma 6.3 in cm25; the report applies the conjecture to $g_1=f_1$, $g_2=f_2$, then to $g_1=f_1\circ f_2$, $g_2=f_3$, and so on; cm25 states the two properties chosen for each $f_\ell$. The separation theorems differ in the upper bound and in the depth: the report's Theorem 19 (p. 15, text layer) gives a function "computed by branching programs of size poly($n$)" that "requires formula depth" $\Omega(\log^2N/\log^3\log N)$, in the length $N$ after padding; cm25's Theorem 6.5 (p. 20) gives a function in $\mathsf L$ that requires formula depth $\Omega(\log^2n/\log\log n)$. The weakening said to suffice differs: the report (pp. 3 to 4) asks for any statement implying that TreeEval "requires formula depth $\omega(\log n\cdot\log\log n)$"; cm25 (pp. 3 to 4, and p. 20, "superlogarithmic") asks for formula depth $\omega(\log n)$ for alphabet size $k=2$ (text layers). STOC version: not determined | cm25: sections, p. 1 (abstract, start of Section 1.1) and Section 6.1 with Theorem 6.5 (pp. 16, 17, 20); pp. 16, 17 on page images. Report: Section 6, text layer |
| Wigderson, "Mathematics and Computation" (added in run 2) | Princeton University Press, Oct 2019; the publisher's ebook is not an open copy. The author's page `https://www.math.ias.edu/avi/book` answers 403 to automated clients. Its archived copy (Internet Archive, 27 Nov 2026) says the page offers "a final draft of a book that has been published by Princeton University Press", "version 8/6/2019", and drafts of 25 Mar 2019 and 27 Mar 2018. The draft of 6 Aug 2019 (`/files/Book-online-Aug0619.pdf`), archived copy of 6 Oct 2026; PDF metadata 6 Aug 2019; opened. The drafts of 2019 and 2018: not opened | Draft of 6 Aug 2019, the latest open version found; the printed book was not opened | Not determined | Pages: Section 5.2.2 to the start of 5.2.3, p. 53 (PDF p. 69) on a page image; a search of the full text layer for "KRW", "Karchmer" and "composition" |
| Lecture and talk slides (added in run 2) | Koroth, "Topics course on KRW conjecture, Fall 2020, UCSD", lecture 1; the SFU page answers 404; archived copy of 9 Dec 2025; opened. Mihajlin, "The KRW conjecture", slides dated 28 May 2021, `indico.eimi.ru`; opened | the files named | n/a | full text of both files, text layer |
| Pich, "Localizability of the approximation method" (added in run 3) | arXiv 2212.09285 v1, 19 Dec 2022 (only version); open; opened. Journal: doi 10.1007/s00037-024-00257-0 (Crossref: title, Pich, computational complexity 33, issue 2, article 12, online 5 Sep 2024; licence CC BY 4.0). The publisher's landing page (read through the fetch tool) says open access, received 11 Dec 2023, published 5 Sep 2024; the publisher's PDF answers with a script check. A copy of the published version is in the Oxford University Research Archive (ORA, uuid ee520070-4016-4695-b5d6-6a2096d554db, listed by OpenAlex as "publishedVersion"); opened. Its title page reads "comput. complex. (2024) 33:12" but prints doi 10.1007/s00037-024-00255-2, which Crossref resolves to another article of the same volume (Kluge, "Combinatorial refinement on circulant graphs", 33:9). Which DOI the publisher's own PDF prints: not determined | ORA copy of the published version, the latest open version | arXiv v1 against the ORA copy (text layers): the informal theorem is Theorem 1 (p. 4) in v1 and Theorem 1.1 (p. 6) in the journal; the formal theorem is Theorem 5 (p. 20) in v1 and Theorem 3.13 (p. 28) in the journal; v1 allows "possibly different and noncommutative" oracles, the journal "possibly different and asymmetric" oracles; the hypotheses, the parameters and the remark on DNFs read the same | ORA copy: sections, pp. 1 (abstract), 6 (Theorem 1.1 and the remark), 10 to 11 (definition of circuits and depth), 28 (Theorem 3.13, the remark, footnote 9); pp. 6 and 28 on page images, the rest text layer. v1: the two theorems, text layer |
| Wegener, "The Complexity of Boolean Functions" (added in run 3) | Book: Wiley-Teubner series in computer science, John Wiley & Sons and B. G. Teubner, 1987; ISBN 0 471 91555 6 (Wiley), 3 519 02107 2 (Teubner) (from the copy); no DOI found (Crossref title search). Open copy on ECCC, `https://eccc.weizmann.ac.il/resources/pdf/cobf.pdf`; PDF metadata 11 Jan 2009. Its preface "On this version of the 'Blue Book'" says it is a "facsimile" of the 1987 monograph typeset in LaTeX; page breaks may differ, but every numbered item (theorem, equation) is on the same page as in the 1987 book. Opened. The printed book: not opened | ECCC facsimile, the only open version found | Not determined (the printed book was not opened); the facsimile's own note on pages is given at left | Section 3.5, pp. 76 to 78; pp. 76, 77 on page images, p. 78 text layer |

KRW itself: K-02 (audited) read the author copy. Run 2 opened the owner's copy of the
printed journal text (`sources/pdf/`, "published-owner-copy"), page 7 of the file (journal
p. 197), on a page image, for Section 5 only.

## 2. What the sources state

For each source: the form of the conjecture, the weaker forms said to suffice for
$\mathsf P\not\subseteq\mathsf{NC}^1$, any function with truth tables in the input,
any per-level threshold, and the credits. Letters are the source's own. Where a
source's outer and inner letters differ from N4, I say so.

### 2.0 KRW, journal p. 197 (owner's copy), on a page image

Read in run 2 to place the passages used in rows "Definitions", $H(t)$, 4 and 7.

- Opening of Section 5 (p. 197): the main idea is to start with a hard function on a
  few bits and "compose it with itself many times", to get a function on $n$ variables
  of super-logarithmic depth that can be defined in $\mathsf P$ "(and even in
  $\mathsf{NC}^2$)".
- Theorem 5.1 (p. 197): if for some $1\ge\varepsilon>0$ every $f$ satisfies
  $C(R_{f\diamond f})\ge(1+\varepsilon)C(R_f)$, then $\mathsf{NC}^1\ne\mathsf{NC}^2$.
  Proof: $f$ the hardest function on $\log n$ variables, $k=\log n/\log\log n$, the
  iterate $f^{(k)}$ (one function at every level).
- Theorem 5.2 (p. 197): if for a random function $f$ and for every $g$,
  $C(R_{f\diamond g})\ge C(R_g)+\varepsilon\cdot C(R_f)$, then
  $\mathsf{NC}^1\ne\mathsf{NC}^2$. Proof: $k$ random $f_1,\dots,f_k$ on $\log n$
  variables, induction with $f=f_1$ and $g=f_2\diamond\dots\diamond f_k$.
- Remark after Theorem 5.2 (p. 197): any function on $\log n$ variables "can be
  described with only $n$ bits", so the theorems give a separation "between
  non-uniform $\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$".
- These match K-02, Section 3 (author copy p. 8; Theorem 5.1 on author copy p. 7).

### 2.1 Meir 2020, ECCC revision 2

- **Depth** (p. 1): $D(f)$ is the least depth of a circuit with fan-in 2. The gate set
  and the place of negations: not stated in the source.
- **Conjecture 1.1** (p. 1). For non-constant $f\colon\{0,1\}^m\to\{0,1\}$ and
  $g\colon\{0,1\}^n\to\{0,1\}$: $D(f\diamond g)\approx D(f)+D(g)$. Outer $f$ on $m$
  bits, inner $g$ on $n$ bits. "$\approx$" is not defined.
- **The function $F$** (p. 2, Equation (2)). $F\colon\{0,1\}^{2N}\to\{0,1\}$ takes the
  truth table of $f\colon\{0,1\}^{\log N}\to\{0,1\}$ and $\bar x\in\{0,1\}^N$, and
  returns $(f\diamond\dots\diamond f)(\bar x)$ with $\log N/\log\log N$ copies of $f$.
  One table, used at every level. The text notes $(\log N)^{\log N/\log\log N}=N$.
  Claim on p. 2: fix $f$ (non-explicit) of maximal depth, about $\log N$; then the
  conjecture gives $D(F)=D(f\diamond\dots\diamond f)\approx\frac{\log N}{\log\log N}D(f)
  \approx\frac{\log^2N}{\log\log N}$. Integrality of $\log N$ and of the number of
  levels: not stated in the source. Credit: "Karchmer et. al. [KRW95] observed" (p. 2).
- **$\mathrm{MUX}_n$** (p. 3). Alice gets $f\colon\{0,1\}^n\to\{0,1\}$ and
  $x\in f^{-1}(1)$; Bob gets the same $f$ and $y\in f^{-1}(0)$; they must find $i$
  with $x_i\ne y_i$. Credit: Edmonds and others [EIRS01], who view it as a "single
  level" version of $F$ (p. 3). Footnote 5 (p. 3): the approach of bounding $F$
  directly was suggested by [EIRS01] and independently by Karchmer (see [HW93]).
  Bounds stated on p. 3: $C(\mathrm{MUX}_n)\le n+2$ [TZ97];
  $C(\mathrm{MUX}_n)\ge n-\log\log n+\Theta(1)$, by fixing $f$ of maximal depth.
- **Definition 2.1** (p. 4): $f\diamond\mathrm{MUX}_n$. Both players get the same
  $g_1,\dots,g_m\colon\{0,1\}^n\to\{0,1\}$; Alice gets $x_1,\dots,x_m$, Bob
  $y_1,\dots,y_m$, with $a=(g_i(x_i))_i\in f^{-1}(1)$ and $b=(g_i(y_i))_i\in
  f^{-1}(0)$; they must find $(i,j)$ with $(x_i)_j\ne(y_i)_j$. Upper bound (p. 4):
  $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$.
- **Conjecture 2.2** (p. 5). For every non-constant $f$ on $m$ bits and every
  $n\in\mathbb N$: $C(f\diamond\mathrm{MUX}_n)\ge C(KW_f)+n-O(\log\log n)$.
- **Conjecture 2.3** (p. 5), "weak". For every $f\colon\{0,1\}^m\to\{0,1\}$ (the word
  "non-constant" is absent here) and $n\in\mathbb N$:
  $C(f\diamond\mathrm{MUX}_n)\ge C(KW_f)+\omega(\log n)$. The source says it suffices
  "for the purpose of separating $\mathsf{NC}^1$ and $\mathsf P$" in the sense of the
  discussion below it, and then (p. 5): it believes that Conjecture 2.3 implies
  $\mathsf P\not\subseteq\mathsf{NC}^1$ but does not know how to prove that implication.
- **Definition 2.4 and Equation (3)** (p. 5). Alternating protocols; for every $h$ on
  $k$ bits, $C(KW_h)\le C_{\mathrm{ALT}}(KW_h)\le2C(KW_h)$.
- **Conjecture 2.5** (p. 5). For every non-constant $f$ on $m$ bits and $n\in\mathbb N$:
  $C_{\mathrm{ALT}}(f\diamond\mathrm{MUX})\ge C_{\mathrm{ALT}}(KW_f)+\omega(\log n)$.
  Footnote 9 (p. 5): it does not follow from Conjecture 2.3 through Equation (3),
  since a factor 2 cannot be lost.
- **Theorem 2.6** (p. 5; proof p. 8). Conjecture 2.5 implies
  $\mathsf P\not\subseteq\mathsf{NC}^1$.
- **Notation 2.7** (p. 6): $f\circ(g_1,\dots,g_m)(x_1,\dots,x_m)=f(g_1(x_1),\dots,
  g_m(x_m))$.
- **Conjecture 2.8** (p. 6), "weak version of the KRW conjecture". For every
  non-constant $f\colon\{0,1\}^m\to\{0,1\}$ and every $n\in\mathbb N$ there exist
  $g_1,\dots,g_m\colon\{0,1\}^n\to\{0,1\}$ with
  $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\omega(\log n)$. Quantifiers in the
  source's order: $\forall f\ \forall n\ \exists g_1,\dots,g_m$. The meaning of
  $\omega(\log n)$ inside a statement for each $n$ is fixed only in Appendix A (below).
  In the ECCC report of 11 Sep 2019 the same conjecture is stated with $D$ instead of
  $C(KW)$ (Section 1).
- **Proposition 2.9** (p. 6). Conjecture 2.8 implies $\mathsf P\not\subseteq
  \mathsf{NC}^1$. Credit (p. 6): "a simple variant of the argument of [KRW95] and other
  folklore arguments". P. 6 also says Conjecture 2.8 follows from Conjecture 1.1 by
  taking $g_1=\dots=g_m$ a hard function from a counting argument.
- **Conjecture 2.10** (p. 6): "If Conjecture 2.3 holds then $\mathsf P\not\subseteq
  \mathsf{NC}^1$", followed by a "Proof" in quotation marks; Section 2.1 explains why
  the argument is flawed.
- **Section 2.1** (pp. 6 to 7): the argument from Conjecture 2.3 to 2.8 is flawed: in
  the protocol built for $f\diamond\mathrm{MUX}$ the speaking order depends on
  $g_1,\dots,g_m$, which an outside observer does not know. Credit: pointed out by
  Russell Impagliazzo and Ivan Mihajlin (p. 7); related to Hoover and others [HIMS18].
  The repair with alternating protocols is credited to Avishay Tal (footnote 7, p. 3;
  Section 2.2, pp. 7 to 8). **Conjecture 2.12 and Proposition 2.13** (p. 8): the same
  with $C_{\mathrm{ALT}}$.
- **Section 4** (p. 12), open problems: the analogue for the universal relation,
  $C(U\diamond\mathrm{MUX})\ge m+\omega(\log n)$, and a monotone analogue with
  $C(mKW_f)+\omega(\log n)$. The source notes that proving either would not imply
  circuit lower bounds beyond those already known.
- **Appendix A** (pp. 12 to 13), proof of Proposition 2.9. It fixes $\alpha\colon
  \mathbb N\to\mathbb N$ with $\alpha(n)=\omega(\log n)$ such that Equation (4),
  $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\alpha(n)$, holds (p. 13; Equation (4) is
  the restatement of Conjecture 2.8 on p. 12).
  - **Definition A.1** (p. 13). $T_{n,d}$ is the perfect $n$-ary tree of height $d$.
    $\mathit{IMUX}_{n,d}$ takes a bit at every leaf and a function
    $h_v\colon\{0,1\}^n\to\{0,1\}$ at every internal node $v$, and returns the value
    of the root. Credit: the "iterated multiplexor function" of [EIRS01], "(a.k.a. the
    'tree-evaluation function')". Input length
    $N=n^d+\frac{n^d-1}{n-1}\cdot2^n=\Theta(n^{d-1}\cdot2^n)$. One table per internal
    node.
  - Parameters (p. 13): $d-1=n/\log n$ gives $N=\Theta(2^{2n})$ and
    $C(KW_{\mathit{IMUX}_{n,d}})\ge\frac{n}{\log n}\alpha(n)=\omega(n)=\omega(\log N)$.
    The source: "$\mathit{IMUX}_{n,d}$ is a function in $\mathbf P$ with
    super-logarithmic depth complexity". No circuit construction or size bound is
    given. Uniformity of $\mathsf{NC}^1$: not stated in the source.
  - **Proposition A.2** (p. 13). Assuming Conjecture 2.8: for every $n,d\in\mathbb N$
    there is a labelling $L$ of the internal nodes of $T_{n,d}$ with
    $C(KW_{\mathit{IMUX}_{n,d}[L]})\ge(d-1)\alpha(n)$, where $[L]$ means the labels
    are hard-wired. Proof by induction on $d$: Conjecture 2.8 is applied with
    $f=\mathit{IMUX}_{n,d}[L_d]$ (outer, $m=n^d$ bits) and gives $g_1,\dots,g_m$ for the
    $n^d$ added nodes at depth $d$.
  - Scout's remarks on Appendix A: (a) each induction step adds a level at the bottom
    of the tree, as inner functions; (b) the proof does not check that
    $\mathit{IMUX}_{n,d}[L_d]$ is non-constant, which Conjecture 2.8 requires; (c) the
    symbol $C(KW_{F_d})$ on p. 13 is not defined in the text;
    $\mathit{IMUX}_{n,d}[L_d]$ fits.
- **Numbering across versions.** Meir 2025, arXiv v5 (p. 3), cites "[Mei20, Prop.
  2.10]" for the folklore implication; arXiv v1 of the same paper cites "[Mei19, Prop.
  2.9]". In all three ECCC versions the implication is Proposition 2.9, and the label
  2.10 is Conjecture 2.10, the flawed implication from Conjecture 2.3. The numbering of
  the journal version: not determined (no open copy).

### 2.2 Edmonds, Impagliazzo, Rudich, Sgall, author copy of 8 Aug 2000

- **Depth** (p. 1): circuit depth over the basis $\wedge,\vee,\neg$, through the
  Karchmer and Wigderson game. The abstract says "(bounded fan-in) circuit".
- **Abstract** (p. 1). KRW 1991 discuss $n$-bit functions built by composing up to
  $d=\log n/\log\log n$ levels of $k=\log n$-bit functions; any such function is in
  $\mathsf{AC}^1$; KRW conjecture that depth is additive under composition, which
  would give depth $\Omega(dk)=\Omega(\log^2n/\log\log n)$ "for this problem" and
  separate $\mathsf{AC}^1$ from $\mathsf{NC}^1$.
- **The Iterated Multiplexor** (p. 2). Parameters $k,d$, "for optimal results"
  $k=\log n$ and $d=\log n/\log\log n$. A complete ordered $k$-ary tree of depth
  $d+1$ (root at depth 1). The $k^d$ leaves carry input bits. Every interior node
  carries $2^k$ input bits, read as a function $\{0,1\}^k\to\{0,1\}$. Output: the
  induced bit of the root. Input length $k^d+2^k\sum_{i=0}^{d-1}k^i\in O(n^2)$. It
  "can easily be seen to be in $\mathsf{AC}^1$" (p. 2); no construction. One table per
  node. Credit: KRW [4], who "sketched a plan of attack" (p. 1).
- **Restriction to one function per level** (p. 2, page image in run 2). If the $2^k$
  bits of every node are fixed, and the functions on each level are identical, the
  Iterated Multiplexor "becomes a composition of these functions"; for $d=3$, with
  level $i$ labelled $f_i$, the restricted function on $k^3$ inputs is
  $f_1(f_2(f_3(\vec x_{11}),\dots,f_3(\vec x_{1k})),\dots)$. The source adds that the
  depth of this function "should be" the sum of those of $f_1,f_2,f_3$.
- P. 2: "To prove an $\Omega(\log^2n/\log\log n)$ depth lower bound for the Iterated
  Multiplexor function, it suffices to prove that" depth is roughly additive under
  composition; random $k$-bit functions need depth $k-o(k)$, so $d$ levels should need
  about $dk\in\Omega(\log^2n/\log\log n)$.
- **Parity example** (p. 2, page image in run 2). "There are no known examples of
  functions where the depth of the composition is smaller than the sum of the depths."
  If all functions are parity on $n$ bits, $d$ levels give parity on $n^d$ bits, whose
  depth is "roughly $2\log n^d=d(2\log n)$, $d$ times the depth of the function being
  composed". The source concludes: "to gain via composition, we need to start with a
  function not in $NC$"; the Iterated Multiplexor gets around this by composing
  arbitrary functions on $O(\log n)$ bits.
- **Definition 1.1** (pp. 3 to 4): the Universal Composition Relation
  $\mathrm{UCR}_{d,k}$. **Theorem 1.2** (p. 4):
  $CC(\mathrm{UCR}_{d,k})\ge dk-O(d^2(k\log k)^{1/2})$, "almost tight" for
  $d=o((k/\log k)^{1/2})$.
- P. 4: if the bound of Theorem 1.2 were proved for the Iterated Multiplexor, setting
  $d=\varepsilon(k/\log k)^{1/2}$ would give depth
  $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$.
- P. 4: Håstad and Wigderson [3] proved $dk-2^{O(d)}$ for $\mathrm{UCR}_{d,k}$;
  "even if extended to the actual composition of functions, this would give a depth
  bound of at most $\Omega(\log n\log\log n)$".
- Scout's remark: the two passages of p. 4 compute what a bound with a given loss per
  level gives for the Iterated Multiplexor. The parity passage of p. 2 computes the
  depth of $d$ levels when each level costs $2\log(\text{arity})$. The source states no
  general per-level threshold.

### 2.3 Gavinsky, Meir, Weinstein, Wigderson, ECCC revision 11

Pages of revision 11, all four on page images (run 2). Run 1 read the same passages in
the journal text (pp. 115, 116, 118); the wording agrees (Section 1).

- **Definition 1.1** (p. 2): $(g\diamond f)(x_1,\dots,x_m)=g(f(x_1),\dots,f(x_m))$
  with $f$ on $n$ bits and $g$ on $m$ bits. Here $g$ is the outer function.
- **Definition 1.2** (p. 2): $D(f)$ is the least depth of a circuit of fan-in 2 with
  AND, OR and NOT gates. Footnote 1: all circuits have constant fan-in. Footnote 2:
  $\mathsf{NC}^1$ always means non-uniform $\mathsf{NC}^1$.
- **Conjecture 1.3** (p. 2). For non-constant $f,g$: $D(g\diamond f)\approx
  D(g)+D(f)$.
- P. 3: KRW showed the conjecture could prove $\mathsf P\not\subseteq\mathsf{NC}^1$:
  "apply $O(\log n)$ compositions" of a random $f\colon\{0,1\}^{\log n}\to\{0,1\}$,
  get a function on $n$ bits, computable in polynomial time, of depth
  $\tilde\Omega(\log^2n)$; a random function on $\log n$ bits has depth
  $\log n-o(\log n)$ and "can be described explicitly using $n$ bits". Footnote 4
  (p. 3): the argument seems to violate the largeness property of natural proofs.
  Scout's remark: the number of compositions is printed as $O(\log n)$; the passage
  does not say how this fits $n$ input bits.
- **Footnote 3** (p. 2). "$\approx$" is left vague. Either of (i)
  $D(g\diamond f)\ge\varepsilon\cdot D(g)+D(f)$ or (ii) $D(g\diamond f)\ge
  D(g)+\varepsilon\cdot D(f)$ would imply $\mathsf P\not\subseteq\mathsf{NC}^1$; it is
  also sufficient to prove (i) for a random $g$ (the outer function) or (ii) for a
  random $f$ (the inner function). Quantifiers over $\varepsilon$, $f$, $g$: not stated
  in the source.
- **Theorem 1.6** (p. 5): for non-constant $g$ on $m$ bits,
  $C(R_{g\diamond U_n})\ge\log L(g)+n-O(1+\frac mn)\cdot\log m$.
  **Remark 1.7** (p. 6). In the target application, $\mathsf P\not\subseteq
  \mathsf{NC}^1$, the parameters can be chosen with $m\ll n$ (outer arity much below
  inner arity), so the loss $O(1+\frac mn)\cdot\log m$ matters little. Recorded for
  K-03a.
- No per-level threshold of the kind of N7 claims 4 or 5 in the pages read.

### 2.4 Mihajlin, Smal 2021, LIPIcs

- **Depth** (p. 38:2): $D(f)$ is the least depth of a De Morgan formula.
- **Credits** (pp. 38:1 to 38:2). KRW [10] "suggested an approach" for super-polynomial
  formula size bounds for functions in $\mathsf P$: bound the formula depth of
  block-composition (p. 38:1); KRW [10] "conjectured" that $D(f\diamond g)\le
  D(f)+D(g)$ is roughly optimal (p. 38:2).
- **Conjecture 2** (p. 38:2): for non-constant $f$ on $m$ bits, $g$ on $n$ bits,
  $D(f\diamond g)\approx D(f)+D(g)$.
- **The function $h$** (p. 38:2). $h\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$ reads
  its left argument as the truth table of $f\colon\{0,1\}^{\log n}\to\{0,1\}$ and
  returns $(f\diamond\dots\diamond f)(x)$ with $\log n/\log\log n$ copies. $h\in\mathsf
  P$, "not hard to see". With $\tilde f$ of maximal depth, about $\log n$ by Shannon's
  counting, the conjecture gives depth about $\log n\cdot(\log n/\log\log n)=
  \omega(\log n)$; "Any formula for $h$ must compute $\tilde f\diamond\cdots\diamond
  \tilde f$ if we hard-wire $f=\tilde f$ in it", so $h\notin\mathsf{NC}^1$. The proof
  "would work even assuming some weaker version", such as $D(f\diamond g)\ge
  D(f)+\epsilon\cdot D(g)$ or $D(f\diamond g)\ge\epsilon\cdot D(f)+D(g)$ for some
  $\epsilon>0$. One table for every level. The passage on $h$ and the weaker forms
  carries no citation.
- **Definitions 6 and 7** (p. 38:4): the multiplexer function $M_n(f,x)=f(x)$ and the
  same-function game $\mathrm{MUX}_n$, credited to EIRS [4]. For how a bound on the
  composition of $KW_f$ with $\mathrm{MUX}$ would separate $\mathsf P$ and
  $\mathsf{NC}^1$: "see [15]" (Meir 2020), "independently proved by Russell
  Impagliazzo" (p. 38:4).
- **Theorem 9** (p. 38:4): for $n\ge6\log m$ and non-constant $f$ on $m$ bits,
  $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$.
- **Conjecture 11** (p. 38:5), XOR-KRW: there are $m\in\mathbb N$ and $\epsilon>0$
  such that for all $n,k$ with $k\mid n$ and every non-constant $f\colon\{0,1\}^n\to
  \{0,1\}$ there is $g\colon\{0,1\}^k\to\{0,1\}^k$ with $D(f\boxplus_mg)\ge
  D(f)+\epsilon k$ ($\boxplus_m$ is the XOR-composition of Definition 10, p. 38:4).
- **Theorem 12** (p. 38:5): Conjecture 11 implies $\mathsf P\ne\mathsf{NC}^1$. Proof:
  $f$ any non-constant function on $\log n$ bits;
  $h_t(x,g_1,\dots,g_t)=(f\boxplus_mg_1\boxplus_m\cdots\boxplus_mg_t)(x)$ with
  $x\in\{0,1\}^{m^t\log n}$ and $g_i\colon\{0,1\}^{\log n}\to\{0,1\}^{\log n}$ given in
  the input ($n\log n$ bits each). Then $D(h_t)\ge\epsilon t\log n-O(t)$; $t=\log n$
  gives $\epsilon\log^2n-O(\log n)$, input length $N=n^{O(1)}$, so
  $\Omega(\log^2N)$; $h_{\log n}$ is computable "in a natural way in $\mathbf P$".
  Credit: "Using the ideas from [10]" (KRW), p. 38:5. Scout's remark: one table per
  level is in the input; the cost per level is linear in the arity $\log n$.

### 2.5 Koroth, Meir 2018

- **Depth** (p. 48:2): least depth of a circuit of AND, OR, NOT gates of fan-in 2.
  **Conjecture 2** (p. 48:2): KRW, $D(f\diamond g)\approx D(f)+D(g)$; footnote 3:
  "$\approx$" left vague, several weaker definitions would still imply the separation.
- **Motivation** (p. 48:5). To obtain $\mathsf P\not\subseteq\mathsf{NC}^1$ it
  suffices to prove a relaxed variant with $g$ (inner) random and $f$ (outer)
  arbitrary; deriving the separation from it needs bounds meaningful for $m=n^{\omega(1)}$
  ($m$ outer arity, $n$ inner arity); the bound of [GMWW] is not meaningful for
  $m\ge n^2$, theirs (Theorem 8) is meaningful for $m=o(2^n)$. The other relaxation,
  $f$ random and $g$ arbitrary, also implies $\mathsf P\ne\mathsf{NC}^1$ but "seems
  farther from our reach", since nothing is known on $KW_{U_m\diamond g}$ for arbitrary
  $g$.
- Scout's remark: GMWW Remark 1.7 asks $m\ll n$ and Koroth and Meir ask
  $m=n^{\omega(1)}$. Koroth and Meir's own text ties the regimes to which side is
  random; neither source states the comparison.

### 2.6 Meir 2025, arXiv v5

- **Depth** (p. 3): least depth of a circuit with fan-in 2. **Conjecture 1.1** (p. 3),
  as in Meir 2020. P. 3: "$\approx$" is "intentionally left vague", many variants imply
  the separation, in particular one that holds only for some hard $g$.
- **Conjecture 1.2** (p. 3), weak KRW: for every non-constant
  $f\colon\{0,1\}^m\to\{0,1\}$ and every $n\in\mathbb N$ there is
  $g\colon\{0,1\}^n\to\{0,1\}$ with $D(f\diamond g)\ge D(f)+n-O(\log(m\cdot n))$.
- **Proposition 1.3** (p. 3), "folklore, see, e.g., [Mei20, Prop. 2.10]": the weak
  KRW conjecture implies $\mathsf P\not\subseteq\mathsf{NC}^1$. No proof in the
  passage. On the label, see Section 2.1, "Numbering across versions". Scout's remark:
  the loss $O(\log(m\cdot n))$ grows with the outer arity $m$; the version of Meir 2020
  read here states its weak form with $\omega(\log n)$ and no $m$ (Conjecture 2.8). How
  the loss is handled in an iteration is not shown in the pages read.
- **Theorem 1.6** (p. 5), informal; formal version Theorem 3.1, not read. There is
  $\gamma>0.04$ such that for every non-constant $f$ on $m$ bits and every $n$ there is
  $g$ on $n$ bits with $CC(KW_f\circledast KW_g)\ge CC(KW_f)+n-(1-\gamma)m-
  O(\log(m\cdot n))$; $\circledast$ is the strong composition of Definition 1.5 (p. 5).
- **Remarks after Theorem 1.6** (p. 5). Strong composition is not a KW relation, so
  the theorem gives no depth bound. If it held for standard composition, it would give
  a depth lower bound of $3.04\cdot\log n$, which the source counts as a significant
  improvement in depth lower bounds after three decades, but it would "not be
  strong enough to imply $\mathsf P\not\subseteq\mathsf{NC}^1$". How $3.04$ is
  computed is not stated in the passage.
- P. 6 (text layer): the composition theorem of Filmus, Meir, Tal [FMT21] does not
  give the weak KRW conjecture, since the only $g$ meeting its condition have
  $D(g)\le2\log n$.
- P. 7 (text layer): "Multiple works have observed that lower bounds for such
  multiplexor composition problems can be used to derive depth lower bounds (see,
  e.g., [EIRS91, HW93, Mei20])". Observation credited to Mihajlin and Smal [MS21]: for
  every $f$ on $m$ bits and every $n$ there is $g$ on $n$ bits with
  $CC(KW_f\diamond KW_g)\ge CC^{\mathrm{phd}}(KW_f\diamond\mathrm{MUX}_n)-
  O(\log(m\cdot n))$, phd meaning partially half-duplex protocols.

### 2.7 de Rezende, Meir, Nordström, Pitassi, Robere, arXiv v3

- **Depth** (p. 4): least depth of a circuit with fan-in 2. **Conjecture 1.1**
  (p. 4), as above; "$\approx$" "intentionally left vague, since there are many
  variants that would imply the separation". P. 4: KRW also used the approach for an
  alternative proof of the monotone separation.
- P. 5: Meir [Mei20] observed that it suffices to prove a version with $KW_g$ replaced
  by the multiplexor relation of [EIRS01]: a variant for $KW_f\diamond\mathrm{MUX}$
  for every non-constant $f$ gives $\mathsf P\not\subseteq\mathsf{NC}^1$.
- No truth-table function and no per-level threshold in the pages read.

### 2.8 Dinur, Meir, ECCC revision 2

- P. 3: the KRW conjecture "says roughly that $L(f\diamond g)\approx L(f)\cdot L(g)$";
  footnote 2: KRW stated it for depth; the size form is from [GMWW14]. It implies
  super-polynomial formula lower bounds for an explicit function [KRW95].
- Section 9 (starts on p. 48): bound (17) on p. 49, for the composition $U\diamond g$,
  $C(U\diamond g)\ge m+C(KW_g)-\tilde O(\sqrt m)$, "would have been sufficiently good
  for our purposes".
- No truth-table function and no per-level threshold in the pages read.

### 2.9 Barak, Kalai, Raz, Vadhan, Vishnoi 2023, Section 4.6

- Pp. 64 to 65. $k=\log n$, with $\log\log n$ assumed integral. A random
  $f\colon\{0,1\}^k\to\{0,1\}$ has, by counting, say $D(f)\ge k/2$ with high
  probability; $D$ is "circuit depth", no basis stated.
- The form attributed to KRW (p. 64): "for a random function" $f$ on $k$ bits "and any
  function" $g$ on $m$ bits, $D(f\circ g)\ge\varepsilon\cdot D(f)+D(g)$ "(with high
  probability over the choice of $f$)", for some constant $\varepsilon>0$; "There are
  also various variants of this conjecture." Outer $f$ random, inner $g$ arbitrary.
  Scout's remark: the text does not fix whether "any $g$" stands inside or outside
  "with high probability over $f$".
- P. 64: the chain printed is $D(f^{(d)})\ge\varepsilon\cdot D(f)\ge\frac\varepsilon2
  \cdot d\cdot k$; $f^{(d)}$ is "the composition of $f$ with itself $d$ times". Scout's
  remark: the middle term as printed has no factor $d$; and the chain applies the form
  with $g=f^{(d-1)}$, which depends on $f$. $d=k/\log k$ gives super-logarithmic depth.
  P. 65: the truth table of $f$, of size $n$, "can be given as $n$ additional input
  variables". One table for every level.
- Credit: KRW [156]; steps toward it by EIRS, Håstad and Wigderson, GMWW, Dinur and
  Meir, Meir.

### 2.10 Chen and others 2022 (for N8), version of record (DSpace@MIT copy)

Run 3 read these passages in the version of record; run 1 had read them in the accepted
manuscript (printed pp. 1, 9, 10). Pages below are those of J. ACM 69 (4), Article 25.

- Abstract (pp. 25:1 to 25:2): the locality barrier. Magnification theorems show that the
  problems concerned have highly efficient circuits extended with small fan-in oracle
  gates, while lower-bound techniques against weak models often extend to circuits
  with such oracles.
- Theorem 2 (p. 25:8; text layer). Statements for one magnification frontier,
  with oracle gates of fan-in at most $N^{\varepsilon}$ (item B1$^O$) or $N^{\delta}$
  (item B3$^O$). Item B4$^O$ charges an oracle gate of fan-in $\beta$ as a formula of
  size $\beta^t$ ($\mathrm{Size}_t$; the item uses $t=3$) and bounds the number of
  oracles on a root-to-leaf path by $o(\log N/\log\log N)$ ("adaptivity", footnote 11,
  p. 25:8; the definition of $\mathrm{Size}_t$ on p. 25:9). All items concern size, for
  MCSP and Inner Product.
- P. 25:9: credits Yao 1989 ("local computation") for the observation that many
  lower-bound techniques extend to devices with small fan-in oracles; Yao argues that
  Karchmer and Wigderson's monotone formula size bound for ST-CONN extends to devices
  with monotone oracles of bounded fan-in. Yao 1989 was not opened (Section 0, run 3).
- **Proposition 40, item A3$^O$** (p. 25:28, page image). For a constant $d$, assume
  $O_1,\dots,O_d\in\mathbb N$ satisfy $\prod_{i=1}^dO_i\le\sqrt N/\omega(\log N)^d$.
  Then Majority is not computed by a depth-$d$ polynomial-size oracle
  $(\mathsf{AC}^0[\oplus])^O$ circuit whose oracle gates on the $i$th level have fan-in
  at most $O_i$. ($N$ is the number of input bits; Lemma 41.)
- **Lemma 42** (p. 25:29, page image). For $C$ as above there is a polynomial over
  $\mathbb F_2$ of degree at most $O(\log N)^d\cdot\prod_{i=1}^dO_i$ that agrees with $C$
  on more than $3/4$ of the inputs. The proof sketch represents each oracle gate on level
  $i$ by its multilinear extension, of degree at most $O_i$, and each other gate by a
  probabilistic polynomial of degree $O(\log N)$. So each oracle gate occupies one level
  of the depth $d$, like any other gate of the circuit.
- No statement on composition in the pages read. The depth statements (Proposition 40)
  are for constant depth $d$ and unbounded fan-in.

### 2.11 Chukhin, Kulikov, Mihajlin 2025, LIPIcs

- P. 26:2: $D$ is the least depth of a de Morgan formula; "Karchmer, Raz, and
  Wigderson [11] proved that if the conjecture is true, then $\mathsf P\not\subseteq
  \mathsf{NC}^1$".
- Abstract (p. 26:1): the strongest known formula depth bound is $(3-o(1))\log n$,
  by Håstad.
- **Corollary 2** (p. 26:3). With probability $1-o(1)$ over a random
  $f\colon\{0,1\}^{\log m}\to\{0,1\}$, any protocol solving the strong composition
  $KW_{\mathrm{XOR}_m}\circledast KW_f$ has at least $n^{3-o(1)}$ leaves, where
  $n=m\log m$. The source says (p. 26:3) this "immediately implies a $(3-o(1))\log n$
  depth lower bound", meaning the depth of protocols for this strong composition, and
  says in the abstract that bounds for strong composition "do not translate directly to
  formula depth bounds". P. 26:3: the communication complexity of this game is at most
  $3\log n$.
- No iterated composition and no per-level threshold in pp. 26:1 to 26:3.

### 2.12 Cook, Mertz, author copy of the journal version (cm25), added in run 2

- **Conjecture 6.1** (p. 16, page image), "KRW Conjecture [KRW95]". $\mathrm{depth}(f)$
  is the least depth of a fan-in two formula (p. 16: AND, OR and NOT gates). For
  $g_1\colon\{0,1\}^{n_1}\to\{0,1\}$ and $g_2\colon\{0,1\}^{n_2}\to\{0,1\}$,
  $g_1\circ g_2$ applies $g_1$ to $n_1$ copies of $g_2$; $g_1$ is the outer function.
  "Then for large enough $n_1,n_2$, every function $g_1$, and at least a 2/3 fraction of
  functions $g_2$", $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+
  \mathrm{depth}(g_2)-O(1)$. The source notes it can be weakened by increasing the
  $O(1)$ term.
- **Definition 6.2** (p. 17): $\mathrm{TreeEval}_{k,d,h}$, tree evaluation with
  alphabet size $k$, height $h$, each internal node with $d$ children; each internal
  node is given a function as a table (Section 1.1, p. 1, for $d=2$). Input size
  $n=d^hk^d\log k$ (p. 17). One table per internal node.
- **Lemma 6.3** (p. 17, page image): Conjecture 6.1 implies
  $\mathrm{depth}(\mathrm{TreeEval}_{2,d,h})=\Omega(dh)$. Proof: for each layer
  $\ell\in[h]$ a random $f_\ell\colon\{0,1\}^d\to\{0,1\}$; fix $f_\ell$ with (1)
  formula depth at least $d/2$ (counting, probability $99/100$) and (2)
  $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)-O(1)$ for
  $g_1=f_1\circ\dots\circ f_{\ell-1}$ and $g_2=f_\ell$ (probability $2/3$ by
  Conjecture 6.1). "Fix each internal $\mathrm{TreeEval}_{2,d,h}$ node at height $\ell$
  to $f_\ell$." The result is the iterated composition of $f_1,\dots,f_h$, of depth
  $h\cdot(d/2-O(1))=\Omega(dh)$. With $k=2$, $\log n=O(h\log d+d)$, so for suitable
  parameters $\Omega(dh)=\omega(\log n)$ and $\mathrm{TreeEval}_{2,d,h}\notin
  \mathsf{NC}^1$.
- **Theorem 6.5** (p. 20, text layer): under Conjecture 6.1 there is a function in
  $\mathsf L$ that needs formulas of depth $\Omega(\log^2n/\log\log n)$. Proof:
  $d=\Theta(\log n)$, $h=\Theta(\log n/\log\log n)$ with $d^h\cdot2^d=n$; Theorem 6.4
  puts $\mathrm{TreeEval}_{2,d,h}$ in $\mathsf L$. P. 20: Theorem 6.5 uses the
  strongest version of Conjecture 6.1, but "any weakening which implies that
  $\mathrm{TreeEval}_{2,d,h}$ requires superlogarithmic formula depth is sufficient".
- Scout's remarks: one function per level, fixed by restriction from a table per node;
  each step adds a random level at the bottom (inner), with the outer function the
  composition built so far; the per-level cost is $d/2-O(1)$, about half the arity.
  Uniformity of $\mathsf{NC}^1$: not stated in the pages read.

### 2.13 Expositions, added in run 2

- **Wigderson, "Mathematics and Computation", draft of 6 Aug 2019, p. 53** (page
  image). Conjecture 5.11: there is $f$ with $S(f)=O(n)$ and $L(f)\ne n^{O(1)}$.
  Definition 5.12: $g\circ f$, with $g$ on $m$ bits outer and $f$ on $n$ bits inner.
  Conjecture 5.13, attributed to [KRW95]: for every $f,g$, $L(g\circ f)\ge\alpha\cdot
  L(g)\cdot L(f)$ for some absolute constant $\alpha>0$. Footnote 10: the slack "can be
  super-constant", and the statement is interesting even for most $f$ (or most $g$).
  The text: KRW "further show how this conjecture (and even weaker ones) implies
  Conjecture 5.11". The form is formula size, not depth per level. No truth-table
  function and no per-level threshold on that page. The full text layer has the KRW
  conjecture also in footnote 13 (Section 5.2.3, monotone case) and a reference to
  [KRW95] in Section 15.3.1 (monotone formulas); those passages were not read.
- **Koroth, lecture slides, Fall 2020**: the conjecture $\mathrm{depth}(f\circ g)\approx
  \mathrm{depth}(f)+\mathrm{depth}(g)$ for non-constant $f,g$; "Many versions of
  $\approx$": (a) $\ge\mathrm{depth}(f)+\epsilon\,\mathrm{depth}(g)$, (b)
  $\ge\epsilon\,\mathrm{depth}(f)+\mathrm{depth}(g)$, $1\ge\epsilon>0$. The implication
  to $\mathsf P\ne\mathsf{NC}^1$ is deferred to handwritten notes, not found.
- **Mihajlin, talk slides, 28 May 2021**: Conjecture and "Theorem: KRW conjecture
  implies $\mathsf P\not\subseteq\mathsf{NC}^1$", without proof on the slides; a lemma
  that for every $n$ there is $f$ on $n$ bits with $CC(KW_f)\ge CC^{hd}(\mathrm{MUX}'_n)-
  O(\log n)$ (text layer; the prime as extracted). No per-level threshold.
- **Jukna, "Boolean Function Complexity" (Springer, 2012)**: the author's page offers
  the table of contents, Chapter 1 and Chapter 9 only; the draft of the second edition
  is password-protected. The table of contents lists Section 3.3, "Games and Circuit
  Depth" (p. 88). Where the book treats the KRW conjecture: not determined. Not opened
  beyond the table of contents.

### 2.14 Pich 2024, ORA copy of the published version (for N8), added in run 3

- **Circuits and depth** (pp. 10 to 11). A circuit is a directed acyclic graph whose
  non-input vertices are labelled by symmetric connectives $\circ(y_1,\dots,y_m)\colon
  \{0,1\}^m\to\{0,1\}$; "The depth of a circuit is the number of edges on the longest
  path from the output to an input or to a constant." Scout's reading: an oracle of
  arity $m$ is such a gate, so it adds one to the length of a path, like any connective.
- **Theorem 3.13** (p. 28, page image). Let $\mathcal M$ be any legitimate model of
  Boolean circuits over $\bigcup_{a\ge2}\{\neg,\wedge_a,\vee_a\}$ such that the
  approximator of $\neg$ is $\neg$, and $f\in\mathcal F_n$. Suppose
  $\rho_{d(2d+6)}(f,\mathcal M)\ge s$, for $d\ge1$. Then $f$ is not computable by depth
  $d$ circuits of size $s-\mathrm{poly}(kdn(2^{m/d}+1))$ using connectives
  $\neg,\wedge_a,\vee_a$ ($a\ge2$) and $k$ arbitrarily powerful, possibly different and
  asymmetric, oracles of arity $m$. The constants in $\mathrm{poly}(\cdot)$ are universal,
  independent of $d$. $\rho_d$ is Razborov's measure for depth-$d$ circuits (Definitions
  2.4, 3.9; not read). Footnote 9: the theorem also holds for the asymmetric $\rho$, for
  circuits with monotone oracles and negations at the bottom.
- **Theorem 1.1** (p. 6, page image), the informal version: the same with hypothesis
  $\rho_{O(d^2)}(f,\mathcal M)\ge s$, for "any legitimate model of constant-depth
  circuits".
- **Remark** (pp. 6 and 28): a lower bound against $\mathrm{poly}(n2^m)$-size circuits of
  depth $d$ gives one against p-size circuits of depth $d/3$ with oracles of arity $m$,
  "because we can replace such oracles by DNFs of size $2^{O(m)}$"; Theorem 3.13 shows
  that even $\mathrm{poly}(n2^{m/d})$-size lower bounds localize.
- **Abstract** (p. 1): "one cannot use the approximation method to derive an extremely
  strong constant-depth circuit lower bound and then magnify it to an $NC^1$ lower bound
  for an explicit function"; lower bounds by the approximation method "are in many cases
  localizable", that is, they hold for circuits with arbitrarily powerful oracles of
  small fan-in.
- No statement on fan-in-2 depth of order $\log n$ and none on composition in the pages
  read.

### 2.15 Wegener 1987, ECCC facsimile (for claim 1), added in run 3

- **Definition 5.1** (p. 76, page image). For $n=2^k$, the storage access function
  $\mathrm{SA}_n\in B_{n+k}$ takes a $k$-bit number $a=(a_{k-1},\dots,a_0)$ and
  $x=(x_0,\dots,x_{n-1})$, and $\mathrm{SA}_n(a,x)=x_{|a|}$.
- **Recursion (5.1), (5.2)** (p. 77, page image). $\mathrm{SA}_n$ is the OR of
  $a_{k-1}\wedge\mathrm{SA}_{n/2}$ on the upper half of $x$ and $\bar a_{k-1}\wedge
  \mathrm{SA}_{n/2}$ on the lower half; so $C(n)=2C(n/2)+3$, $D(n)=D(n/2)+2$,
  $C(1)=D(1)=0$, with solution $C(n)=3n-3$, $D(n)=2\log n$.
- **Lemma 5.1** (p. 77, page image): $\mathrm{SA}_n$ "can be computed by a circuit of
  size $3n-3$ and depth $2\log n$". P. 77 adds a lower bound of $2n-2$ on the size
  (proved in Chapter 5), nearly optimal by Klein and Paterson.
- **Theorem 5.1** (p. 78, text layer): $\mathrm{SA}_n$ can be computed by circuits of
  size $2n+O(n^{1/2})$ and depth $\log n+\log\log n+1$.
- The basis of these circuits and any uniformity: not stated on pp. 76 to 78. Scout's
  reading: the count of 3 gates per step in (5.2) fits binary gates for
  $a\wedge y$, $\bar a\wedge y$ and $y\vee z$.

## 3. Threshold record (rule 4) for the depth bounds of Section 2

All are conditional or hypothetical, as marked, except the EIRS parity row, which is
the source's estimate of an upper bound. "n.s." means not stated in the source.

| Item | Problem | Model | Basis | Size measure | Depth | Uniformity |
| --- | --- | --- | --- | --- | --- | --- |
| KRW, journal p. 197 (K-02, Section 3) | see K-02, Section 3 | see K-02 | n.s. | n.s. | see K-02 | non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$ (remark, p. 197) |
| Meir 2020, p. 2 | $F$, one table, $\log N/\log\log N$ levels, $2N$ input bits | circuits of fan-in 2 | n.s. | n.s. | $\approx\log^2N/\log\log N$, under Conj. 1.1 | n.s. |
| Meir 2020, App. A, p. 13 | $\mathit{IMUX}_{n,d}$, $d-1=n/\log n$, $N=\Theta(2^{2n})$ | depth via $C(KW)$ | n.s. | n.s. | $\ge(d-1)\alpha(n)=\omega(\log N)$, under Conj. 2.8 | upper: "in $\mathbf P$"; $\mathsf{NC}^1$: n.s. |
| EIRS, p. 2 and abstract | Iterated Multiplexor, $k=\log n$, $d=\log n/\log\log n$, input $O(n^2)$ | circuits, bounded fan-in | $\wedge,\vee,\neg$ (p. 1) | n.s. | $\Omega(\log^2n/\log\log n)$, under additivity; upper: in $\mathsf{AC}^1$ | n.s. |
| EIRS, p. 2, parity | $d$ levels of parity on $n$ bits, that is parity on $n^d$ bits | circuits | $\wedge,\vee,\neg$ (p. 1) | n.s. | "roughly $2\log n^d=d(2\log n)$" (an estimate of the depth, stated without proof) | n.s. |
| EIRS, p. 4 | Iterated Multiplexor, $d=\varepsilon(k/\log k)^{1/2}$ | same | same | n.s. | $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$, if Thm 1.2's bound held for it | n.s. |
| EIRS, p. 4 | composition, bound of the form $dk-2^{O(d)}$ | same | same | n.s. | at most $\Omega(\log n\log\log n)$ | n.s. |
| GMWW rev. 11, p. 3 | "$O(\log n)$ compositions" of a random $f$ on $\log n$ bits, $n$ input bits | circuits of fan-in 2 | AND, OR, NOT | n.s. | $\tilde\Omega(\log^2n)$, under Conj. 1.3 | $\mathsf{NC}^1$ non-uniform (fn. 2); upper: polynomial time |
| Mihajlin, Smal, p. 38:2 | $h(f,x)$, one table, $\log n/\log\log n$ levels | De Morgan formulas | De Morgan | n.s. | $\approx\log n\cdot\log n/\log\log n$, under Conj. 2 | upper: $h\in\mathbf P$ |
| Mihajlin, Smal, Thm 12, p. 38:5 | $h_{\log n}$, one table per level, $N=n^{O(1)}$ | De Morgan formulas | De Morgan | n.s. | $\ge\epsilon\log^2n-O(\log n)=\Omega(\log^2N)$, under Conj. 11 | upper: in $\mathbf P$ |
| BKRVV, p. 64 | $f^{(d)}$, $d=k/\log k$, $k=\log n$ | "circuit depth" | n.s. | n.s. | $\ge\frac\varepsilon2dk$ as printed, under the form of 2.9 | n.s. |
| Meir 2025, p. 5 | Thm 1.6 if it held for standard composition | depth | n.s. | n.s. | $3.04\cdot\log n$ | n.s. |
| Chukhin and others, Cor. 2, p. 26:3 | $KW_{\mathrm{XOR}_m}\circledast KW_f$, $f$ random on $\log m$ bits, $n=m\log m$ | protocols for the strong composition (communication); not a formula model (abstract) | n/a | leaves of the protocol: $n^{3-o(1)}$ (proved, probability $1-o(1)$) | $(3-o(1))\log n$ for protocol depth, as the source states; no formula depth bound | n/a |
| Cook, Mertz, Lemma 6.3, p. 17 | $\mathrm{TreeEval}_{2,d,h}$, one table per node, $n=d^h2^d$ | fan-in two formulas | AND, OR, NOT (p. 16) | n.s. | $\Omega(dh)$, under Conj. 6.1 | not stated in the pages read for the lemma; p. 4 (text layer) speaks of "a superpolynomial size separation between non-uniform formulas and uniform branching programs" |
| Cook, Mertz, Thm 6.5, p. 20 | $\mathrm{TreeEval}_{2,d,h}$, $d=\Theta(\log n)$, $h=\Theta(\log n/\log\log n)$ | fan-in two formulas | AND, OR, NOT | n.s. | $\Omega(\log^2n/\log\log n)$, under Conj. 6.1 | upper: in $\mathsf L$ (Thm 6.4); lower: not stated in the pages read for the theorem; p. 4 as in the row above |
| Wegener, Lemma 5.1, p. 77 | $\mathrm{SA}_n$, $n=2^k$ memory bits and a $k$-bit address | circuits | not stated on pp. 76 to 77 | size $3n-3$ (gates) | $2\log n$ (upper bound, proved) | not stated in the source |
| Wegener, Thm 5.1, p. 78 | $\mathrm{SA}_n$ | circuits | not stated on p. 78 | $2n+O(n^{1/2})$ | $\log n+\log\log n+1$ (upper bound, proved; text layer) | not stated in the source |
| Pich, Thm 3.13, p. 28 | $f\in\mathcal F_n$ with $\rho_{d(2d+6)}(f,\mathcal M)\ge s$ | depth-$d$ circuits with $k$ oracles of arity $m$ | $\neg,\wedge_a,\vee_a$, $a\ge2$, and the oracles | size $s-\mathrm{poly}(kdn(2^{m/d}+1))$ (lower bound, proved) | $d$, constant; each oracle counts one edge on a path | not stated in the pages read |
| Chen and others, Prop. 40 A3$^O$, p. 25:28 | Majority on $N$ bits | depth-$d$ oracle $(\mathsf{AC}^0[\oplus])^O$ circuits, oracle fan-in $\le O_i$ on level $i$, $\prod O_i\le\sqrt N/\omega(\log N)^d$ | $\mathsf{AC}^0[\oplus]$ gates and oracle gates | polynomial size excluded (lower bound, proved) | $d$, constant; each oracle gate is one level | not stated in the pages read |

## 4. Comparison with N7 and N8

**Scout's comparison. Status: derived.** Every verdict below is mine. The sources make
none of these comparisons. N7's letters: $h$ on $m$ bits, $k$ levels, input length
$N=k2^m+m^k$. KRW rows rest on the audited K-02 sheet (Sections 3 and 5) and on Section
2.0 above.

"Search R1" below means the six names of run 1 (Section 0). Query numbers Q1 to Q19 are
those of run 2, recorded word for word in Section 0.

| Part of N7 or N8 | Nearest statement in print | How it differs |
| --- | --- | --- |
| Definitions: $h_1\diamond\dots\diamond h_k$; $T_{m,k}$ with $k$ tables and $N=k2^m+m^k$ | (d) KRW Thm 5.2 with the remark after it, journal p. 197 (author copy p. 8; K-02): $k$ random $f_1,\dots,f_k$ on $\log n$ variables, $\diamond$-composed, $f_1$ at the root; each "described with only $n$ bits". (e) EIRS, p. 2: the Iterated Multiplexor restricted to fixed tables, identical on each level, "becomes a composition" $f_1(f_2(f_3(\cdot)))$. (f) Cook, Mertz, Lemma 6.3, p. 17: $\mathrm{TreeEval}_{2,d,h}$ with each node at height $\ell$ fixed to $f_\ell$. (a) Mihajlin, Smal, Thm 12 proof, p. 38:5: one table per level in the input ($g_i$ on $\log n$ bits). (b) Meir 2020, Def. A.1, p. 13, and EIRS, p. 2: one table per node. (c) Meir 2020, Eq. (2), p. 2; Mihajlin, Smal, p. 38:2; BKRVV, pp. 64 to 65: one table for all levels | (d) has $k$ per-level functions, $\diamond$, and the tables as input bits ($k$ tables of $n=2^m$ bits and $n=m^k$ composition variables, with $m=\log n$); it names no function and states no input length (scout's reading, as in K-02, Section 5). (e) and (f) obtain one function per level by restriction from a table per node; the input of the unrestricted function holds $\Theta(m^{k-1})$ tables, not $k$. (a) uses XOR-composition with multi-output $g_i$, not $\diamond$. (c) has one table. No source states a function with exactly $k$ per-level tables as input and the input length $k2^m+m^k$: no source found after a search under: search R1 names 2 and 3; Q1, Q2, Q3, Q8, Q9 |
| $H(t)$: for large $m$ some $h$ on $m$ bits with $D(h^{\diamond k})\ge k\,t(m)$ for all $k$ | KRW, journal p. 197: Section 5 starts from a hard function on a few bits composed "with itself many times"; Thm 5.1 concludes about $f^{(k)}$, the iterate of one hardest $f$, from $C(R_{f\diamond f})\ge(1+\varepsilon)C(R_f)$ for every $f$. Meir 2020, p. 2 ($F$) and Mihajlin, Smal, p. 38:2 ($h$): the iterate of one fixed function of maximal depth. BKRVV, p. 64: $D(f^{(d)})\ge\frac\varepsilon2dk$ for one random $f$. Meir 2020, App. A, p. 13: $\alpha(n)=\omega(\log n)$ and a labelling with $C\ge(d-1)\alpha(n)$. KRW form E (K-02): direct sum, $\omega(k\log n)$ | The sources state bounds on iterates of one function as consequences of a hypothesis on one composition step: KRW Thm 5.1 (factor $1+\varepsilon$, doubling the number of levels), Meir 2020 p. 2 and Mihajlin, Smal (Conj. 1.1 or 2, "$\approx$"), BKRVV (gain $\varepsilon D(f)$). None takes a lower bound on $D(h^{\diamond k})$ for all $k$, with a general rate $t$, as the hypothesis. Meir's App. A is per composition step, for every outer $f$, with inner functions per node. No source found for $H(t)$ as stated, after a search under: search R1 names 1, 3, 4; Q4, Q5, Q6, Q10 |
| 1. Uniform circuits, size $O(N^2)$, depth $O(km)$ | For one selector: Wegener 1987, Lemma 5.1, p. 77: the storage access function $\mathrm{SA}_n$ ($n=2^k$ memory bits, a $k$-bit address; Definition 5.1, p. 76) has a circuit of size $3n-3$ and depth $2\log n$, built by the recursion (5.1), (5.2); Theorem 5.1, p. 78: size $2n+O(n^{1/2})$, depth $\log n+\log\log n+1$. For the whole function: EIRS, p. 2 and abstract: "in $\mathsf{AC}^1$". Meir 2020, p. 13: "in $\mathbf P$". Mihajlin, Smal, pp. 38:2, 38:5: in $\mathbf P$. GMWW rev. 11, p. 3: polynomial time. KRW, journal p. 197: "readily seen to be in $\mathsf{NC}^2$", "uniform $\mathsf{NC}^2$". Cook, Mertz, proof of Thm 6.5, p. 20: $\mathrm{TreeEval}_{2,d,h}\in\mathsf L$, by their Thm 6.4 (not read). For the cost of one node: Meir 2020, p. 3, $C(\mathrm{MUX}_n)\le n+2$ [TZ97], and p. 4, $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$ | The per-node selector of claim 1 is in print: Wegener's $\mathrm{SA}_n$ with $n=2^m$ is a selector of size $3\cdot2^m-3$ and depth $2m$, by an explicit recursive construction. It is one selector; Wegener does not assemble selectors into a tree, and states neither a basis nor uniformity on pp. 76 to 78. The other entries are membership statements for the whole function, and for one node communication upper bounds of about the arity for the same-function game (both players hold the same table). No source gives size $O(N^2)$ or depth $O(km)$ in $k,m$ for the whole function, or a uniformity statement for the circuits. No source found after a search under: Q7, Q8, Q9; search R1 name 2 |
| 2. Fixing the tables is a restriction, $D(T_{m,k})\ge D(h^{\diamond k})$ | Mihajlin, Smal, p. 38:2: any formula for $h$ computes $\tilde f\diamond\cdots\diamond\tilde f$ when $f=\tilde f$ is hard-wired. EIRS, p. 2: fixing the tables, identical per level, turns the Iterated Multiplexor into a composition. Cook, Mertz, Lemma 6.3, p. 17: fix each node at height $\ell$ to $f_\ell$. Meir 2020, p. 2 ("fix $f$") and p. 13 ($\mathit{IMUX}_{n,d}[L]$, hard-wired). BKRVV, p. 65; GMWW rev. 11, p. 3 | Same step, used in passing; for formulas (Mihajlin, Smal; Cook, Mertz) or for circuits (EIRS). No source found that states it as a lemma with a depth convention, after a search under: search R1 name 2; Q1, Q2, Q3 |
| 3. $m=\lfloor\log N-\log\log N\rfloor$, $k=\lfloor\log N/\log\log N\rfloor-1$, padding, $D(T_N)\ge(1-o(1))\frac{\log N}{\log\log N}t(\cdot)$ | Meir 2020, App. A, p. 13: $d-1=n/\log n$, $N=\Theta(2^{2n})$, bound $(d-1)\alpha(n)$ with a general $\alpha$. Cook, Mertz, Thm 6.5, p. 20: $d=\Theta(\log n)$, $h=\Theta(\log n/\log\log n)$, $d^h2^d=n$, bound $\Omega(dh)$. Meir 2020, p. 2: $\log N$-bit $f$, $\log N/\log\log N$ levels. EIRS, p. 2: $k=\log n$, $d=\log n/\log\log n$. KRW Thm 5.2, journal p. 197 | Meir's general-$\alpha$ bound is the nearest in form; his arity is about $\frac12\log N$ and he has one table per node. Cook and Mertz use the same orders of arity and height, with one table per node and $\Theta$ constants. Neither gives a $(1-o(1))$ constant. Padding is in print in the ECCC report of Cook and Mertz (proof of Theorem 2 and Theorem 19, p. 15, text layer): $\mathrm{TreeEval}_{2,d,h}$ padded with $2^{(h+d)\log d}$ zeroes, the bound stated in the padded length $N$; there the padding serves the space bound, not the choice of $m,k$. The others treat one fixed hypothesis. No source found with N7's choice of $m,k$, the padding and the constant $1-o(1)$, after a search under: search R1 names 2 to 4; Q1 to Q3, Q9 |
| 4. $t(m)/\log m\to\infty$ gives $D(T_N)=\omega(\log N)$; $T\notin\mathsf{NC}^1/\mathrm{poly}$; $T$ in uniform $\mathsf{NC}^2$ | Meir 2020, Conj. 2.8 and Prop. 2.9 (p. 6), proof in App. A (pp. 12 to 13): per-step gain $\omega(\log n)$, $n$ the inner arity, gives $\omega(\log N)$ and $\mathsf P\not\subseteq\mathsf{NC}^1$. Meir 2020, Conj. 2.3 and 2.5 (p. 5): $\omega(\log n)$ for $f\diamond\mathrm{MUX}_n$. Cook, Mertz, cm25 p. 20: any weakening of Conj. 6.1 that gives superlogarithmic depth for $\mathrm{TreeEval}_{2,d,h}$ suffices (the ECCC report, pp. 3 to 4, asks for formula depth $\omega(\log n\cdot\log\log n)$; Section 1). KRW, journal p. 197 (K-02 row 4): the conclusion "a separation between non-uniform $\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$". KRW form E: $\omega(k\log n)$ for the direct sum. Meir 2025, p. 7: a phd bound for $KW_f\diamond\mathrm{MUX}_n$ transfers with loss $O(\log(m\cdot n))$ | Threshold of the same order, $\omega(\log(\text{arity}))$ per level, in Meir 2020. Differences: Meir's step adds inner functions at the bottom; N7 claim 7 adds $h$ at the top. Meir's hypothesis is $\forall f\,\forall n\,\exists g_1,\dots,g_m$; N7 fixes one $h$ per $m$. Meir concludes "a function in $\mathbf P$". The conclusion of claim 4, non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$, is KRW's (p. 197), drawn there from hypotheses C and D, not from a general $t$. Meir 2020 credits the implication to KRW and folklore (p. 6) |
| 5. $t(m)\ge C\log m$ gives $(C-o(1))\log N$, a polynomial bound only; passes the record when $C>3$ | EIRS, p. 2 (parity): $d$ levels of parity on $n$ bits have depth "roughly $2\log n^d=d(2\log n)$, $d$ times the depth of the function being composed"; "to gain via composition, we need to start with a function not in $NC$". The record: Chukhin and others, p. 26:1 (Håstad, $(3-o(1))\log n$); Meir 2025, p. 5: $3.04\cdot\log n$ would be a significant improvement after three decades, and not enough for the separation. Meir 2025, p. 6: [FMT21] reaches only $g$ with $D(g)\le2\log n$. EIRS, p. 4: a loss $2^{O(d)}$ per level gives at most $\Omega(\log n\log\log n)$ | EIRS p. 2 is the arithmetic of claim 5 for one family, $C=2$: $k$ levels at $C\log m$ each give $C\log(m^k)$. It is an estimate of the depth of a function in $\mathsf{NC}$ (an upper-bound remark), not the implication of claim 5 from a lower-bound hypothesis $t(m)\ge C\log m$. No source states that a per-level gain $C\log m$ yields $(C-o(1))\log N$ and no more, or the threshold $C>3$ for passing the record. No source found for those, after a search under: search R1 name 4; Q10, Q11, Q12 |
| 6. The full conjecture corresponds to $t(m)=m-o(m)$ | Meir 2025, Conj. 1.2, p. 3: gain $n-O(\log(m\cdot n))$. Meir 2020, Conj. 2.2, p. 5: $n-O(\log\log n)$ for $\mathrm{MUX}_n$; p. 3: $C(\mathrm{MUX}_n)\ge n-\log\log n+\Theta(1)$; p. 6: Conj. 2.8 follows from Conj. 1.1. EIRS, p. 2: random $k$-bit functions need $k-o(k)$, additivity gives about $dk$; p. 4, Thm 1.2: $dk-O(d^2(k\log k)^{1/2})$ for $\mathrm{UCR}_{d,k}$. GMWW rev. 11, p. 3: $\log n-o(\log n)$. Cook, Mertz, Lemma 6.3: $d/2-O(1)$ per level | The per-level gain near the arity is in print as a hypothesis, with explicit error terms, and proved for the universal relation (EIRS Thm 1.2). Cook and Mertz charge about half the arity per level. No source found that states the correspondence in N7's terms, with $H(t)$ and $t(m)=m-o(m)$, after a search under: search R1 names 1 and 4; Q10, Q11. Scout's remark: the loss in Meir 2025 depends on the outer arity, which grows in an iteration (Section 2.6) |
| 7. $H(t)$ from $D(h)\ge t(m)$ and $D(h\diamond g)\ge D(g)+t(m)$ for $g=h^{\diamond j}$ | KRW Thm 5.2 proof, journal p. 197: outer random $f_1$, inner $g=f_2\diamond\dots\diamond f_k$. KRW Thm 5.1, p. 197: hypothesis on $f\diamond f$ for every $f$, applied to iterates of one $f$. BKRVV, p. 64: random outer $f$, "any" inner $g$, applied with $g=f^{(d-1)}$. GMWW fn. 3, rev. 11 p. 2: form (i) for a random outer $g$. Mihajlin, Smal, p. 38:2: $D(f\diamond g)\ge\epsilon D(f)+D(g)$. Cook, Mertz, Lemma 6.3: every outer $g_1=f_1\circ\dots\circ f_{\ell-1}$, random inner $f_\ell$. Koroth, Meir, p. 48:5: the relaxation with outer random, inner arbitrary "seems farther from our reach" | KRW 5.2, BKRVV, GMWW (i) and Mihajlin, Smal use the same induction as claim 7, adding the hard function at the top, with a gain $\varepsilon D(f)$ asked for every inner $g$ (or, in BKRVV, applied to the iterate of the same $f$, with the order of the quantifiers left open). KRW 5.1 restricts the hypothesis to self-composition $f\diamond f$ (for every $f$) and applies it in the proof to iterates of one function, doubling the number of levels per step, with a factor $1+\varepsilon$. Cook and Mertz add at the bottom. No source states the hypothesis restricted to $g$ of the form $h^{\diamond j}$, adding one level at the top with an additive gain $t(m)$: no source found after a search under: search R1 names 1 and 3; Q4, Q5, Q6 |
| "In one line": each composition with a hard $m$-bit function must cost $\omega(\log m)$; trivial upper bound $m$; $C\log m$ gives only a polynomial | Trivial upper bound beside the sufficiency half: Meir 2020, p. 4: $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$ by "the same obvious protocol", and "It is therefore natural to conjecture that this obvious protocol is roughly optimal"; then Conj. 2.2 ($n-O(\log\log n)$) and, "for the purpose of separating", Conj. 2.3 ($\omega(\log n)$) on p. 5. Sufficiency: Meir 2020, Conj. 2.3, 2.5, 2.8 (pp. 5, 6) with App. A: $\omega(\log n)$ per step suffices; Cook, Mertz, cm25 p. 20 (the ECCC report, pp. 3 to 4, asks $\omega(\log n\cdot\log\log n)$). Necessity, for one family: EIRS, p. 2 (parity): a composition of functions in $\mathsf{NC}$ gains nothing, "to gain via composition, we need to start with a function not in $NC$". Meir 2025, p. 5: a gain short of the arity by $(1-\gamma)m$ would give $3.04\log n$ only. EIRS, p. 4 | The sufficiency half is in print (Meir 2020), for inner additions and per-node choices. The necessity half is in print as the EIRS observation on parity, $C=2$, as an estimate for one family, not as a statement about every $h$ with cost $O(\log m)$. Meir 2020 prints the trivial upper bound (about the arity $n$, for $f\diamond\mathrm{MUX}_n$) beside the sufficiency half (pp. 4 to 5). The two halves are not stated together as a dichotomy. No source found for the dichotomy as one statement, after a search under: search R1 names 1 and 4; Q10, Q11, Q12 |
| N8: gates computing $h$, fan-in $m$, depth charge $w=\lceil\log m\rceil$; a depth method that survives such gates of fan-in $\log N$ at cost $O(\log\log N)$ cannot prove $H(t)$ | Pich 2024, Theorem 3.13, p. 28 (informal: Theorem 1.1, p. 6): if $\rho_{d(2d+6)}(f,\mathcal M)\ge s$, then $f$ has no depth-$d$ circuit of size $s-\mathrm{poly}(kdn(2^{m/d}+1))$ over $\neg,\wedge_a,\vee_a$ with $k$ arbitrary oracles of arity $m$; an oracle is a gate and adds one to the depth (pp. 10 to 11); remark, pp. 6 and 28: such oracles can be replaced by DNFs of size $2^{O(m)}$, from depth $d/3$ to depth $d$; abstract, p. 1: one cannot derive an extremely strong constant-depth bound by the approximation method "and then magnify it to an $NC^1$ lower bound". Chen and others 2022 (version of record), Prop. 40 item A3$^O$, p. 25:28, with Lemma 42, p. 25:29: Majority has no depth-$d$ polynomial-size $(\mathsf{AC}^0[\oplus])^O$ circuit with oracle fan-in at most $O_i$ on level $i$, $\prod_iO_i\le\sqrt N/\omega(\log N)^d$; each oracle gate is one level. Chen and others, abstract and Thm 2 (pp. 25:1 to 25:2, 25:8): item B4$^O$ charges an oracle of fan-in $\beta$ as size $\beta^t$ and bounds oracles per path by $o(\log N/\log\log N)$. P. 25:9: Yao 1989, monotone KW bound extended to monotone oracles of bounded fan-in (Yao not opened) | Pich and Chen, Prop. 40, are depth lower-bound methods that survive oracle gates at a fixed depth charge: one level per oracle gate, the charge of one unbounded-fan-in gate. They differ from N8: the depth is a constant $d$ with unbounded fan-in ($\wedge_a,\vee_a$; $\mathsf{AC}^0[\oplus]$), the bounds are on size, the oracle fan-in is $m$ with a size loss $\mathrm{poly}(kdn2^{m/d})$ (Pich) or $O_i$ under a product bound (Chen), and neither speaks of fan-in-2 depth near $\log N$, of the charge $\lceil\log m\rceil$, of composition, or of $H(t)$. Pich's abstract draws a barrier of the same kind as N8 (a localizable method cannot give the lower bound that magnification needs), for the approximation method and $\mathsf{NC}^1$, not for composition. Chen's Thm 2 concerns size (formulas, Formula-XOR), MCSP and Inner Product, oracle fan-in $N^{\varepsilon}$; Yao's case is monotone. No source found for the oracle-gate reading of $H(t)$, after a search under: search R1 name 5; Q13, Q14, Q15. Of the three papers found by Q14, Pich was opened in run 3; arXiv 1704.06241 and 2503.24061 were not opened by me (Section 0). The formal definition belongs to M-06 and K-05 |

Scout's remarks for the builder (no ranking, no proof):

- Depth conventions differ. GMWW, Koroth and Meir: fan-in 2 with NOT gates. Meir 2020,
  Meir 2025, de Rezende and others: fan-in 2, gates not named. Mihajlin and Smal;
  Chukhin and others: De Morgan formulas. Cook and Mertz: fan-in two formulas with AND,
  OR, NOT. EIRS: basis $\wedge,\vee,\neg$. N7 uses the convention of `e2/STATE.md`
  (negations at the inputs). Whether the difference matters for N7 is for the builder.
- Meir 2020, Section 2.1, records a flaw in passing from $f\diamond\mathrm{MUX}$ (tables
  given to both players) to fixed inner functions. Scout's reading: N7 does not pass
  through $\mathrm{MUX}$; it fixes the tables by restriction (claim 2), as Meir's
  Appendix A, EIRS p. 2 and Cook, Mertz, Lemma 6.3 do. Whether the issue bears on N8 is
  for K-05.
- Meir 2020 names $\mathit{IMUX}$ the tree-evaluation function (p. 13); Cook and Mertz
  study $\mathrm{TreeEval}_{k,d,h}$ and derive $\mathrm{TreeEval}_{2,d,h}\notin
  \mathsf{NC}^1$ from Conj. 6.1 (Lemma 6.3). N17 and K-07 may want both.
- Where a source applies a hypothesis stated for random or generic functions to a
  composition built from them (BKRVV p. 64; the ECCC report of Cook and Mertz,
  Lemma 17), the order of quantifiers matters for claim 7. Cook and Mertz's journal
  version states it with "every $g_1$" and a fraction of $g_2$. Scout's remark only.

## 5. Abstract against full text

- Meir 2020: the abstract says a variant of the conjecture for $f\diamond\mathrm{MUX}$
  for every $f$ implies the separation. The full text: the variant shown to suffice is
  the alternating Conjecture 2.5; for the weak Conjecture 2.3 the implication is
  believed but not proved (p. 5).
- Meir 2025: the abstract announces a variant of the conjecture for strong composition.
  The full text: the gain is short of the arity by $(1-\gamma)m$ with $\gamma>0.04$,
  and strong composition gives no depth bound (p. 5).
- Chukhin and others: the abstract says the result "establishes a depth lower bound of
  $(3-o(1))\log n$" and, in the same paragraph, that bounds for strong composition do
  not translate directly to formula depth bounds. The full text (Corollary 2, p. 26:3)
  states the bound as $n^{3-o(1)}$ leaves of a protocol for the strong composition.
- Cook and Mertz (cm25): the abstract (p. 1) says the KRW conjecture implies
  $\mathsf L\not\subseteq\mathsf{NC}^1$. The full text states the conjecture in a
  specific form (Conjecture 6.1, with "every $g_1$" and a 2/3 fraction of $g_2$) and
  says weaker forms suffice (p. 20).
- EIRS and de Rezende and others: the abstracts agree with the pages read.

## 6. Not verified, and not opened

- Formulas taken from the text layer only: Meir 2020 pp. 1, 3, 4, 7, 8, 12; EIRS p. 1
  (abstract) and p. 3; GMWW journal pp. 114, 116 and 119; Mihajlin, Smal pp. 38:1,
  38:3, 38:4, 38:6, 38:7 and all of ECCC revision 2; Koroth, Meir all pages read; Meir
  2025 v5 pp. 1, 2, 4, 6, 7 and all of v1; de Rezende and others all pages read;
  Dinur, Meir all pages read; BKRVV p. 65; Chen and others all pages read and all
  versions compared, except pp. 25:28 and 25:29 of the version of record (page images);
  Pich pp. 1, 10 to 11 and arXiv v1; Wegener p. 78; Chukhin and others all pages read; Cook, Mertz cm25 pp. 1, 2, 20
  and the ECCC report; the two sets of slides; the Meir 2020 report and revision 1.
- Journal or book texts not opened (no open copy found, or behind a script check):
  Meir 2020 (computational complexity 29); Meir 2025 (SIAM J. Comput. 54); Dinur, Meir
  (computational complexity 27); EIRS (computational complexity 10); Cook, Mertz
  (SIAM J. Comput., printed); Pich (the publisher's PDF; an open copy of the published
  version on ORA was read); Wegener (printed 1987 book; the ECCC facsimile was read); BKRVV (book chapter,
  2024); Wigderson's book (printed). The de Rezende journal text has an open copy; run
  2 opened only its title page. Differences between those and the versions read: not
  determined. The numbering "Prop. 2.10" of [Mei20] cited by Meir 2025 v5: matches no
  ECCC version; the journal numbering is not determined.
- Conference versions not opened: EIRS (FOCS 1991); GMWW (STOC 2014); Meir 2025 (FOCS
  2023); de Rezende and others (FOCS 2020); Cook, Mertz (STOC 2024); Dinur, Meir (CCC
  2016). Intermediate versions not opened: GMWW ECCC report and revisions 1 to 10;
  Mihajlin, Smal ECCC report and revision 1; Meir 2025 arXiv v2 to v4 and the ECCC
  versions; Chukhin and others arXiv v1, v2; de Rezende and others arXiv v1, v2 and the
  ECCC versions; Dinur, Meir report and revision 1.
- Sources named by the opened ones and not opened: Håstad, Wigderson 1993
  (composition of the universal relation); Hoover, Impagliazzo, Mihajlin, Smal 2018
  (half-duplex); Filmus, Meir, Tal 2021; Wu (composition with a universal relation);
  Tardos, Zwick 1997; Yao 1989 (local computation; no open copy found in run 3, for
  the owner).
- Expositions: Jukna's book beyond its table of contents (not open); Wigderson's book
  beyond p. 53 (footnote 13 and Section 15.3.1 not read); the handwritten notes of
  Koroth's course (not found); Meir's talk slides (not opened in run 2).
- The circuit upper bounds: every source asserts membership of the whole function
  ($\mathsf{AC}^1$, $\mathsf{NC}^2$, $\mathbf P$, $\mathsf L$) without a circuit
  construction. Wegener constructs one selector (Lemma 5.1).
- All scout's remarks, and the whole of Section 4.
