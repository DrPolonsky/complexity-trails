# M-08. Prior art for seeds S-D and S-pad (`e2/STATE.md`, N15)

Scout runs of 9 Dec 2026: run 1; run 2 (after audit 1,
`ledger/2026-12-09-M-08-auditor-1.md`); run 3 (this revision, after audit 2,
`ledger/2026-12-09-M-08-auditor-2.md`, limited by the chair's ruling
`ledger/2026-12-09-M-08-chair-1.md` to its major defect M1, the version check of the
run-2 sources, and its minor defects m1 to m7). A search for what is in print, before
the builder run of M-08 (rule 2 of the rules added for expedition 2). Nothing here is
audited.

Status claimed. "Sourced" for the statements of Sections 2 to 4 that are read in the
full text of a paper, with the version read and the read depth per source in Section 0.
"Slides" for what is read on posted talk slides (Viola 2019); a slide is not a paper,
and nothing read only there is sourced as a theorem. Not sourced: every row marked
"abstract only", "as the paper reports", or "search display"; Section 7 lists them.
"Derived" for the comparison table of Section 5.

Conventions. "Scout's remark", "scout's reading" or "scout's arithmetic" marks a
reading of a scout of this sheet; it is unaudited, and it is marked at each place
where it is used. Quotation marks stand only around a source's own words, taken from
the files in `sources/pdf/` unless the place says otherwise. A statement that a source
makes about another paper is marked "as the paper reports". "Image" means the formula
was read on a page image; "text" means it was read in extracted text only (Section 7).
"Unrefereed" marks a preprint with no refereed version found; it is written at each use.

Abbreviations, used only in this sheet:

- **Hå86**: Håstad, "Almost optimal lower bounds for small depth circuits".
- **HåT**: Håstad, "Computational limitations for small depth circuits" (thesis / book).
- **OS18**: Oliveira, Santhanam 2018, "Hardness magnification for natural problems".
- **AHM08**: Allender, Hellerstein, McCabe, Pitassi, Saks 2008, "Minimizing disjunctive
  normal form formulas and $AC^0$ circuits given a truth table".
- **IMP11**: Impagliazzo, Matthews, Paturi, "A satisfiability algorithm for $AC^0$".
- **Te20**: Tell 2020, "On implications of better sub-exponential lower bounds for AC0"
  (an exposition).
- **LSTU26**: Loff, Sherif, Talebanfard, Ugazio 2026, "The Switching Lemma shows what the
  Switching Lemma cannot prove: an unconditional natural-proofs barrier". Unrefereed.
- **CLMZ26**: Chukhin, Li, Mihajlin, Zhong 2026, "Breaking the parity barrier for
  constant-depth circuits". Unrefereed.
- **LZ26**: Li, Zhong 2026, "Short point lists for CNFs and stronger constant-depth
  circuit hardness". Unrefereed. CLMZ26 Revision 1 says it "merges the two works" (its
  authors' and LZ26); see Section 0.
- **GKW**: Golovnev, Kulikov, Williams, "Circuit depth reductions".
- **Vi09**: Viola 2009, "On the power of small-depth computation" (a survey).
- **We87**: Wegener 1987, "The complexity of Boolean functions" (book).
- **CJW19**: Chen, Jin, Williams 2019, "Hardness magnification for all sparse NP
  languages".
- **Vio13**: Viola, "Challenges in computational lower bounds" (arXiv and ECCC, 2013).
- **Vio17**: Viola, "Selected challenges in computational lower bounds" (SIGACT News
  open problems column, 2017). Vio13 and Vio17 carry the same two maps (Section 0).
- **Vio19**: Viola, "Why do lower bounds stop 'just before' proving major results?",
  talk slides, September 2019. Kind: slides.
- **FPS**: Filmus, Pitassi, Santhanam, "Exponential lower bounds for AC0-Frege imply
  superpolynomial Frege lower bounds".
- **GW13**: Goldreich, Wigderson, "On the size of depth-three Boolean circuits for
  computing multilinear functions". Its Appendix A is held only by the ECCC report and
  the authors' revisions up to November 2015; unrefereed as read (Section 0, run 3).
- **AM25**: Atserias, Müller 2025, "Simple general magnification of circuit lower
  bounds". Unrefereed (arXiv; no refereed version found in this run).
- **Ly22**: Lyu 2022, "Improved pseudorandom generators for $\mathrm{AC}^0$ circuits".
- As in the audited sheets: **AK10** Allender, Koucký 2010; **LW13** Lipton, Williams
  2013; **MMW19** McKay, Murray, Williams 2019; **CJW20** Chen, Jin, Williams 2020;
  **OPS21** Oliveira, Pich, Santhanam 2021; **CHOPRS22** Chen, Hirahara, Oliveira, Pich,
  Rajgopal, Santhanam 2022.

## 0. Identification and versions

Every identifier below was resolved on 9 Dec 2026 at its registry (Crossref API, arXiv
abstract page, ECCC landing page). Title, first author and year were compared and match
unless the row says otherwise. Rows marked "(run 2)" were added in run 2; the others
were resolved in run 1 and corrected in run 2 where the audit found a slip.

| Source | Identifier and what it resolves to | Versions found | Version read | Read depth |
| --- | --- | --- | --- | --- |
| Hå86 | doi 10.1145/12130.12132: Crossref "Almost optimal lower bounds for small depth circuits", J Hastad, Proc. 18th STOC (STOC '86), pp. 6-20, 1986. The seed identifier of Appendix D resolves and matches | (1) STOC 1986, pp. 6-20: ACM Digital Library; not opened (the audit reports HTTP 403). (2) A later text: Adv. Comput. Res. 5:143-170, 1989, as CLMZ26's reference [Hås89] reports; no identifier found; not opened. GW13's reference lists give the same and link it to (1) (run 3, text): "Advances in Computing Research: a research annual, Vol. 5 (Randomness and Computation, S. Micali, ed.), pages 143–170, 1989. Extended abstract in 18th STOC, 1986" ([8] in ECCC Rev. 1 and `R3`, [12] in `R4`). (3) Author copy on the KTH page, `people.kth.se/~johanh/largesmalldepth.pdf`, 19 pp.; file metadata CreationDate 2011-01-05 (date of the PDF, not of the text). It says on p. 1: "Essentially this paper has been published in Advances for Computing", and on p. 3 that "An earlier version of this paper appeared in [H1]", [H1] being STOC 1986, pp. 6-20 | (3), the KTH author copy. Scout's reading: it is the text of version (2), by its own p. 1 and p. 3; not compared with (2), which was not opened | sections: §1 (pp. 1-3), §2.1, §4 (pp. 10-11: Theorems 1-3, Remark 6, Corollary), §6 and the references; §3 and §5 not read |
| HåT | MIT DSpace handle 1721.1/150504: "Computational limitations for small depth circuits", Ph.D. thesis, MIT, Department of Mathematics, 1986 (as a search display showed the record; the record page and its 17 MB scan were not opened). Book: MIT Press, 1987, as Te20 [Hås87] and Vio13 [Hås87] report; Hå86 [H2] gives "MIT Press, 1986" | (1) MIT thesis 1986 (DSpace scan): not opened. (2) MIT Press book 1987: no open copy found; not opened. (3) Author copy `www.csc.kth.se/~johanh/thesis.pdf`, 83 pp., no title page, metadata CreationDate 2011-01-05 | (3). Run 2: the file is a text later than the thesis as submitted. Its Appendix (printed p. 78, image) opens "After the thesis was submitted the conjecture in Chapter 9 was proved by Razborov [R2]". The file never names the MIT Press book; whether it reproduces version (2): not determined | sections: Ch. 1 opening, Ch. 2 §2.1-2.4 (pp. 11-15; pp. 11-12 image in run 2), Ch. 5 §5.1-5.3 (pp. 35-38; p. 38 image in run 2), Appendix (p. 78, image) |
| OS18 | As in sheet `notes/m/M-04-magnification-sheet-1.md`, Section 0.1 (doi 10.1109/FOCS.2018.00016; ECCC TR18-139) | as M-04 records. The FOCS accepted manuscript (WRAP 129369) has no Lemma 14 (the audit reports this; run 2 did not recheck it) and has the padding footnote as footnote 4 (run 2, PDF p. 8, text) | ECCC TR18-139, held at `sources/pdf/` | Lemma 14 (p. 13, image); Theorem 18 with its proof sketch (pp. 16-17, text); run 2: §1.3 and "Terminology", pp. 11-12 (images) |
| AHM08 | doi 10.1137/060664537: Crossref "Minimizing Disjunctive Normal Form Formulas and $AC^0$ Circuits Given a Truth Table", Allender, Hellerstein, McCabe, Pitassi, Saks, SIAM J. Comput. 38, pp. 63-84, Jan 2008 | (1) ECCC TR05-126, posted 5 Nov 2005. The landing page lists four authors, without Pitassi; the file's title page (p. 1, image) lists five, Pitassi included, dated "November 4, 2005"; 21 pp. The landing page carries two comments by Allender of 25 Jul 2021: a correction to the statement of Lemma 14 of TR05-126, and a note that a LaTeX error made comment #1 unreadable. Opened in run 2: it contains the lemma as Lemma 21 (p. 17, image), see Section 2.2. (2) CCC 2006, doi 10.1109/CCC.2006.27 (Crossref, pp. 237-251); not opened. (3) SICOMP 2008; publisher text not opened. (4) Author copy `www.cs.toronto.edu/~toni/Papers/mindnf.pdf`, 21 pp., five authors, SICOMP-style running heads and AMS classification | (4). Scout's reading: a preprint of (3); not compared with (3) | Section 8 opening and Lemma 8.1 with its proof (p. 16, image); TR05-126 p. 1 and p. 17 (images) |
| IMP11 | arXiv 1107.3127: "A Satisfiability Algorithm for AC$^0$", Impagliazzo, Matthews, Paturi; v1 15 Jul 2011, the only version listed. Conference: doi 10.1137/1.9781611973099.77, Crossref, Proc. 23rd SODA, pp. 961-972, 17 Jan 2012 | arXiv v1 (title page dated "January 2011"); SODA 2012 not opened | arXiv v1 | p. 1 abstract (image, run 2); p. 4 (text, run 2); p. 14 (text, run 2); p. 15, the last paragraphs of Section 4 (image) |
| Te20 | No DOI and no arXiv identifier. Listed on the author's expositions page `sites.google.com/site/roeitell/Expositions` as "ac0.pdf", dated 2020.04.10, served from Google Drive; also listed as Oded Goldreich's choice Nr. 286 (`wisdom.weizmann.ac.il/~oded/MC/286.html`) | one version found; file metadata CreationDate 2020-04-10 | the Google Drive file, 9 pp. (run 1 wrote 6 pp.; the file has 9), dated "April 10, 2020" on p. 1 | run 1: §1 and §2 up to the proof of Theorem 6 (pp. 1-6). Run 2: Corollary 7 with its proof and footnote 4 (p. 6), §3 with Theorem 8 (p. 7), acknowledgements and references (pp. 8-9). So the whole file over the two runs. Pp. 3-4 on images; the rest text |
| LSTU26 | arXiv 2606.12631: title as above; Loff, Sherif, Talebanfard, Ugazio; v1 10 Jun 2026, the only version listed | arXiv v1; no other version found. Unrefereed | arXiv v1 | PDF abstract, p. 1 (text, run 2); §1, p. 3 (image); Corollary 31 (text, run 2) |
| CLMZ26 | ECCC TR26-248, Revision 1, 2 Dec 2026: "Breaking the Parity Barrier for Constant-Depth Circuits", Chukhin, Li, Mihajlin, Zhong. Unrefereed | (1) TR26-248 as posted before Revision 1, cited in Revision 1 as [Chu26] with N. Chukhin as sole author; per Revision 1 §1.5 it proved Theorem 1.1 with the exponent $(n\log n/\log\log n)^{1/(d-1)}$; not opened. (2) Revision 1; opened. Revision 1 §1.5 (PDF p. 11, text): the decomposition behind the exponent $(n\log n)^{1/(d-1)}$ "was found independently by Chukhin and Mihajlin and by Li and Zhong [LZ26], and this paper merges the two works" | Revision 1 | abstract; §1.1-1.2 (pp. 1-4; p. 4 = printed p. 2, image); §1.5 (text). Unrefereed |
| LZ26 | arXiv 2610.27127: "Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness", Li, Zhong; v1 19 Oct 2026, the only version listed on arXiv. Unrefereed | (1) arXiv v1, PDF dated "October 18, 2026"; opened. (2) ECCC TR26-261, "Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness", Li, Zhong, 19 Oct 2026 (run 2, landing page; CLMZ26 cites LZ26 as this report); not opened; revisions not determined. (3) Merged into CLMZ26 Revision 1, as CLMZ26 says | arXiv v1 | PDF abstract (p. 1, text, run 2); Theorem 1.1 (PDF p. 4, text); Theorem 1.3 (PDF p. 5, text) |
| Korten 2026 | arXiv 2609.38677: "Top-Down Lower Bounds for All Depths", Oliver Korten; v1 30 Sep 2026 | v1 only. Unrefereed | none | abstract only |
| Kardeş, Rossman 2026 | arXiv 2609.01759: "On Top-Down and Local Lower Bounds for AC$^0$ Circuits"; v1 1 Sep 2026 | v1 only. Unrefereed | none | abstract only |
| Wesonga 2026 | arXiv 2609.24188: "Formalizing PARITY Circuit Lower Bounds in Lean"; v1 21 Sep 2026 | v1 only. Unrefereed | none | abstract only |
| GKW | arXiv 1811.04828: "Circuit Depth Reductions", Golovnev, Kulikov, Williams; v1 12 Nov 2018, v2 13 Dec 2018, v3 10 Apr 2019, v4 7 Dec 2020. Conference version (ITCS 2021, as CLMZ26 [GKW21] reports): identifier not resolved | v1 to v4; only v4 opened | v4 | Section 2.6, Theorem 2.1 (printed p. 8, image) |
| Valiant 1977 | doi 10.1007/3-540-08353-7_135: Crossref "Graph-theoretic arguments in low-level complexity", Valiant, MFCS 1977, LNCS 53, pp. 162-176, 1977. This resolves the "to locate" item of Appendix D | one version | not opened (Springer; no open copy found) | none; reported only through GKW, CLMZ26, LSTU26, Te20, Vi09 |
| Vi09 | doi 10.1561/0400000033: Crossref (run 2) "On the Power of Small-Depth Computation", Viola, Foundations and Trends in Theoretical Computer Science 5(1), pp. 1-72, issued 24 Nov 2009 | (1) FnTTCS 2009, publisher text not opened. (2) Author copy `www.ccs.neu.edu/~viola/papers/shallow.pdf`, 59 pp., dated "November 12, 2009" with "Very slight updates to Chapter 1 made on: May 24, 2016" | (2). Whether the Chapter 1 passage below is in (1): not determined | Chapter 1, p. 6 (image); Chapter 3 opening and Theorem 25 (pp. 32-33, text); reference list (text, run 2) |
| We87 | held at `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (Wegener's book as served by ECCC) | one | the held file | Ch. 11: §11.1 DEFINITION 1.1 (printed p. 320, text, run 2); §11.2-11.3 (printed pp. 321-326; pp. 324 and 325 images in run 2) |
| CJW19 | As in sheet `notes/m/M-05-magnification-sheet-2.md`, Section 0 (doi 10.1109/FOCS.2019.00077; ECCC TR19-118) | as M-05 records | FOCS 2019 published text (IEEE CS open copy), held | p. 1248, "Reminder of Theorem I.1" and its proof, the Circuit case (image); the same passage in ECCC TR19-118 (text) |
| Vio13 (run 2) | arXiv 1311.5467: "Challenges in computational lower bounds", Viola, Emanuele; v1 21 Nov 2013, the only version listed (rechecked in run 3). ECCC TR13-119: same title and author, posted 2 Sep 2013 (run 3 could not reload the landing page: the host refused). Unrefereed; its later text is Vio17 | (1) ECCC TR13-119, 7 pp., CreationDate 2013-09-02; downloaded, not read. (2) arXiv v1, 7 pp.; p. 1 prints the date "September 4, 2018" and CreationDate is 2018-09-04 (scout's reading: a recompilation date of the arXiv file, not the date of the text). (3) Vio17 below, the later text. Vi09 p. 6 cites "[Vio13]" as "Available at http://www.ccs.neu.edu/home/viola/, 2013"; scout's reading: the same work by title, author and year; not compared with a file at that address | (2), and (3) as the latest open version | arXiv v1: §2, map 2 (PDF p. 4 = printed p. 3, image) and its text (PDF p. 5 = printed p. 4, image); §1 opening (text); references (text) |
| Vio17 (run 2) | doi 10.1145/3061640.3061648: Crossref "Selected challenges in computational lower bounds", Viola, ACM SIGACT News 48(1), pp. 39-45, issued 10 Mar 2017. Te20 [Vio17] gives the same title and "ACM SIGACT News 48.1 (2017), pp. 39-45" | (1) ACM text: not opened. (2) Open copy on the column editor's page, `www.cs.umd.edu/~gasarch/open/map-column.pdf`, 8 pp., headed "Open Problems Column, Edited by William Gasarch", title "Selected challenges in computational lower bounds", dated "January 12, 2017", CreationDate 2017-01-12. Whether (2) is the text printed in (1): not determined. (3) Run 3: the author's homepage lists "Challenges in computational lower bounds", "SIGACT News, Open Problems Column, vol. 48, num. 1, 2017", with the file `papers/map.pdf`; opened: 7 pp., "August 29, 2013" on p. 1, CreationDate 2013-08-29; its opening sentence is Vio13's ("We draw two incomplete, biased maps"). So it is the 2013 text, and (2) remains the latest open text | (2) | p. 1 (text); §4, map 2 (PDF p. 5 = printed p. 3, image) and its text (PDF p. 6 = printed p. 4, image). Differences seen in both (2) and Vio13 arXiv v1: Vio13's Section 2 is Vio17's Section 4, and the challenges (2.1)-(2.8) are numbered (4.1)-(4.8); Vio13's opening sentence "We draw two incomplete, biased maps" reads "We draw two maps" in Vio17, which adds "We do not attempt to be exhaustive." The map 2 and its two paragraphs read in both are otherwise the same on the images |
| Vio19 (run 2) | No identifier. Kind: slides. Te20 [Vio19] p. 9: "Why do lower bounds stop "just before" proving major results? Accessed at http://www.ccs.neu.edu/home/viola/talks/lower-bounds-201909.pdf, April 6, 2020. 2019." Fetched from that address on 9 Dec 2026 | (1) The September 2019 slides, 55 pp.; slide 1: title, "Emanuele Viola, Northeastern University, September 2019". (2) Slides of May 2021, linked from the author's homepage as `talks/lower-bounds-202105.pdf` (`www.khoury.northeastern.edu/home/viola/`); opened in run 3: 62 pp.; slide 1 has the same title and "Emanuele Viola, Northeastern University", no date (the date is from the file name). Its slide 19 (image) is the counterpart of slide 23 of (1); it differs: in place of "Folklore: $NC^1$ has circuits of size $2^{n^{O(\frac1d)}}$" and "⇒ 80's bounds are best without proving major (false?) results" it reads "Logarithmic space (L) has circuits of size $2^{n^{O(\frac1d)}}$", "⇒ 80's bounds are best without proving **major result** ($P\neq L$)", and adds "Improvement for $d=3$ already implies new results for space". The lines "Depth-d, And-Or-Not circuits ($AC^0$)" and "$2^{n^{\Omega(\frac1d)}}$ lower bounds [80's: Furst Saxe Sipser, Ajtai, Yao, Hastad,…]" are the same. Slide 18 is an earlier build (text) | (1) for the $NC^1$ line, the latest slides that show it; (2) for what replaced it | (1): slide 23 (image; rechecked in run 3); slides 21-25 (images of 23 and 25; text of the others); slide 1 (text). (2): slides 1 and 19 (images), slides 1-30 (text) |
| FPS (run 2) | doi 10.1007/978-3-642-22006-7_52: Crossref "Exponential Lower Bounds for AC0-Frege Imply Superpolynomial Frege Lower Bounds", Filmus, Pitassi, Santhanam, ICALP 2011, LNCS, pp. 618-629. doi 10.1145/2656209: Crossref, same title and authors, ACM Transactions on Computation Theory 7(2), pp. 1-16, issued 11 May 2015 | (1) ICALP 2011: not opened. A copy at `core.ac.uk/download/28962897.pdf`, described by a search display as the ICALP 2011 paper, returned an HTML page, not a PDF; not opened. (2) ToCT 2015: publisher text not opened. (3) Author copy `www.cs.toronto.edu/~toni/Papers/yuval-rahul.pdf`, 17 pp., ToCT preprint layout ("Article A", "Publication date: January YYYY"; ACM reference format "2013"), CreationDate 2014-04-05. Scout's reading: a preprint of (2); not compared with (2). Run 3: Filmus's page `yuvalfilmus.cs.technion.ac.il/publications/papers/?id=934` lists "paper" `Papers/FPS.pdf` and "conference" `Papers/FPS-ICALP.pdf`, and says "The proceedings version contains several small mistakes, corrected in the preprint version." `FPS.pdf` is byte-identical to (3). `FPS-ICALP.pdf` (19 pp., CreationDate 2011-06-22) is an author copy of (1); in it the sentence of Section 3.0c, the credit to AHM08, and the circuit analogue with the parity remark (there §5.1) read the same (text); the theorem numbers differ. No ECCC version found (run 3 search, Section 5a) | (3), the latest open version | abstract and §1, pp. A:1-A:2 (A:2 image); §3 opening, Theorem 3.1, Corollary 3.2, §3.1 and Theorem 3.3 statement, p. A:5 (image) |
| GW13 (run 2; versions redone in run 3) | ECCC TR13-043: "On the Size of Depth-Three Boolean Circuits for Computing Multilinear Functions", Goldreich, Wigderson, posted 25 Mar 2013; Revision 1, 25 Feb 2014, the only revision on the ECCC landing page (run 3, 9 Dec 2026). Authors' page `www.wisdom.weizmann.ac.il/~oded/p_kk.html`: "First version posted: March 2013. Revisions: Feb. 2014, July 2014, Feb. 2015, Sept. 2019 (major)", files `VO`, `R1`, `R2`, `R3`, `R4` `/kk.pdf`. Refereed version: doi 10.1007/978-3-030-43662-9_6, Crossref (run 3): same title, Goldreich and Wigderson, LNCS (vol. 12050, "Computational Complexity and Property Testing"), pp. 41-86, published online 4 Apr 2020 | Run 3, all opened (provenance in the hand-in): (1) `VO`, 42 pp., "March 25, 2013" on p. 1, CreationDate 2013-03-25. (2) ECCC Revision 1, 42 pp., "February 25, 2014" (held since run 2); `R1`, the same date, CreationDate 2014-02-25. (3) `R2`, 42 pp., "July 14, 2014", CreationDate 2014-07-14. (4) `R3`, 43 pp., "November 30, 2015", CreationDate 2015-11-30; the page lists it as "Feb. 2015". (5) `R4`, 39 pp., "September 29, 2019", CreationDate 2019-09-29. (6) LNCS 2020: chapter not opened (the publisher sells it); its open landing page was read (abstract, footnotes, references). ECCC TR13-043 as posted (25 Mar 2013): not opened, since the host refused this run's download; `VO`, of the same date, was read in its place, and the two were not compared. **Appendix A, version by version** (images: `VO` printed p. 28 = PDF p. 30; `R1` and `R2` printed p. 29 = PDF p. 32; `R3` printed p. 30 = PDF p. 33). Theorem A.1, its proof and the paragraph after Corollary A.2 read the same in all four; the extracted texts differ only in line breaks and reference numbers. Corollary A.2 concludes "$\mathcal{NL}$ is not contained in $\mathcal C$" in `VO`, ECCC Rev. 1, `R1` and `R2`, and "$\mathcal C$ is not contained in $\mathcal{NL}$" in `R3`. `R3` gives no note of the change (text search for "correct", "erratum", "revision", "typo"). `R4` p. 1 (image): "the appendices were omitted"; p. 2 (image): "separating $\mathcal{NL}$ from $\mathcal P$ (see, e.g., [11, Apdx A])", [11] = "ECCC, TR13-043, 2013" (reference list, text), the version with the reversed form. LNCS landing page: the abstract opens as `R4`'s does; footnote 11 "See ECCC TR13-043, March 2013" and footnote 6 "(see [11, Apdx C])" read as in `R4`. Whether the chapter holds Appendix A: not determined (scout's reading: its footnotes point to the 2013 report for the appendices, as `R4`'s do) | `R3` (Nov 2015) for Appendix A, the latest version that holds it. `R4` for §1.1. Unrefereed: an authors' revision; the refereed chapter of 2020 was not opened | `R3`: "Appendices" opening and Appendix A, printed p. 30 (image); reference list (text). `VO`, `R1`, `R2`: Appendix A (images), §1 opening (text). `R4`: pp. 1-2 (images); reference list (text). Run 2 read ECCC Rev. 1: abstract, §1 opening (text), p. 29 (image) |
| AM25 (run 2) | arXiv 2503.24061: "Simple general magnification of circuit lower bounds", Atserias, Müller; v1 31 Mar 2025, v2 21 Jun 2025 (abstract page; rechecked in run 3, no later version, no journal reference) | v1, v2; held as `sources/pdf/Atserias-Mueller-2025-...-arXiv2503.24061v2.pdf`. Run 3: an author copy from the UPC page is held (`...-authorcopy-UPC-page.pdf`, 24 pp., "June 21, 2025" on p. 1, CreationDate 2025-06-21); its §1.4 reads as v2's (text). Unrefereed (no refereed version found in runs 2 and 3) | v2 | §1.4 "Distinguishers", printed p. 4 (text); run 3: reference [27] (text) |
| Ly22 (run 2; versions run 3) | ECCC TR22-021: "Improved Pseudorandom Generators for $\mathrm{AC}^0$ Circuits", Xin Lyu, posted 19 Feb 2022. Run 3: doi 10.4230/LIPIcs.CCC.2022.34, DataCite: same title, Lyu, Xin, 2022, Schloss Dagstuhl (CCC 2022, LIPIcs 234). arXiv 2301.10102: same title and author, v1 24 Jan 2023, the only version; comment "The conference version appeared in CCC2022" | (1) ECCC TR22-021 (CreationDate 2022-02-19). (2) CCC 2022, LIPIcs, open (CC-BY 4.0), 25 pp.; opened in run 3. (3) arXiv v1 (CreationDate 2023-01-24); opened in run 3. (4) A Berkeley EECS technical report UCB/EECS-2024-212 of the same title, seen in a search display only; not opened | (1) in run 2; (2) and (3) in run 3. The two sentences of Section 3.5 read the same in (1), (2) and (3) (text), with other labels: [GW13] is [8] in (2), an entry for ECCC TR13-043, 2013; [TX13, ST19, Kel21] is [27, 25, 18]; [Has89] is [14], "Adv. Comput. Res., 5:143-170, 1989" | §1, PDF pp. 1-2 of each (text) |
| AK10 | As in sheet `notes/m/M-01-allender-koucky-2010.md` (JACM 57(3), art. 14, 2010). M-01 reads the Rutgers author copy | as M-01 records | run 2: the JACM published text held as `...JACM-57-3-published-owner-copy.pdf` | p. 14:4 (image), one paragraph |

## 1. Passages that bear on each row (step 2 of the dispatch)

Gone through: the audited sheets `notes/m/M-01` to `M-06` and
`notes/k/K-03a-composition-table-part-1.md` (pattern in Section 5a); this sheet's own
sections; the reference lists and the citations on the pages read of OS18, AHM08,
TR05-126, IMP11, Te20, Vi09, GKW, LSTU26, CLMZ26, LZ26, Vio13, Vio17, FPS, GW13, Ly22.

### 1.1 Audited sheets

| Sheet, place | Passage as the sheet records it | Row it bears on |
| --- | --- | --- |
| M-01, Section 5, row "PARITY, $\mathsf{AC}^0$" | Allender, Koucký report (p. 3 of the Rutgers copy) for PARITY in $\mathsf{AC}^0$, depth $d$: $2^{\omega(n^{1/(d-1)})}$, "nearly optimal", citing Håstad 1988 (MIT Press); basis, size measure and uniformity not stated | S-D (c). Run 2 checked the JACM text: p. 14:4 (image) prints "the parity function requires depth $d$ $\mathrm{AC}^0$ circuits of size $2^{\omega(n^{1/(d-1)})}$, and this is nearly optimal [Håstad 1988]". So M-01's record of $\omega$ is the paper's. Scout's remark: Hå86 Theorem 1 as read here (Section 4.1) prints a bound with a constant factor in the exponent, not $\omega$ |
| M-01, "Limits" (Theorem 5.1, Corollary 5.2, p. 25 of the Rutgers copy) | Corollary 5.2: every problem in $\mathsf{NC}^1$ has $\mathsf{CC}^0[q]$ circuits of size $2^{n^\delta}$, for every $\delta>0$ and every $q$ with at least two distinct prime factors | S-D (a): a simulation of $\mathsf{NC}^1$ in subexponential size, for $\mathsf{CC}^0[q]$, not for $\mathsf{AC}^0$; the depth is not tied to $\delta$ in M-01's record |
| M-01, "Converse" and p. 3; JACM p. 14:4 (image, run 2) | "In order to separate $\mathrm{TC}^0$ from $\mathrm{NC}^1$, it would suffice to improve this to a lower bound of size $n^{1+\epsilon}$ where $\epsilon$ does *not* depend on $d$" | S-D (b): a threshold of the same kind (an exponent that does not degrade with $d$), for $\mathsf{TC}^0$ and size $n^{1+\epsilon}$, obtained by self-reduction (scout's remark) |
| M-03, "What the paper says on small depth" | LW13 p. 1 report AK10: an $n^{1+\varepsilon}$ lower bound against a constant-depth class implies every polynomial lower bound against that class (as the paper reports) | S-pad, the reading only: an amplification of the same shape, obtained by self-reduction, not by padding (scout's remark) |
| M-04, row OS-5 | OS18 Thm 2 = Thm 18: there is $k\ge1$ such that if for every $d\ge1$ some $\varepsilon_d>0$ gives $(1,1-\delta)$-MCSP$[n^k]\notin\mathsf{AC}^0_d[N^{1+\varepsilon_d}]$, $\delta=n^{-k}$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | S-D (b): a consequence for $\mathsf{NC}^1$ drawn from constant-depth lower bounds. Its proof sketch uses OS18 Lemma 14 (Section 2.1 below), which M-04 does not record |
| M-04, row OS-16 | OS18 Thm 7 = Thm 33: $k$-Vertex-Cover, $\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$ for every $d$ implies $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | S-D (b), as for OS-5 |
| M-04 | Does not record OS18 §1.3 ("Artificial Constructions") or its footnote 5 | S-pad, the reading (Section 4.2 below) |
| M-05, Section 13, seed row "$\mathsf{NC}^1$ against $\mathsf P$; any function in $\mathsf P$; unbounded fan-in depth $d$, size" | "not found in the three papers" (MMW19, CJW19, CJW20) | S-D (b): a search of three papers, not of the literature |
| M-05, Section 10, bullets J-1 to J-7 and J-8, J-9 | J-1 to J-7 (CJW19 Thm I.1): M-05 quotes "Moreover, the converse of each item above also holds, except for the last two" (p. 1242, image). J-8, J-9 (Thm I.2): "Moreover, the converse of each item above also holds" (p. 1242) | S-pad, both rows. Run 1 wrote that M-05 does not record the converse sentence; that was false (audit, major defect 4). M-05 does not record the proof of the converse by padding (CJW19 p. 1248; Section 4.2 below) |
| M-06, row E | (E1, p. 25:4) if $(n-k)$-Clique $\notin\mathsf{AC}^0[m^{1.01}]$ for some $k=(\log n)^C$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$; Proposition 31 (p. 25:24) with "for every depth $d\ge1$" and one $\varepsilon$ | S-D (b), as for OS-5 and OS-16 |
| K-03a | Håstad 1998 and the composition rows: formula size, not depth | none of the rows (searched; Section 5a) |

### 1.2 This sheet's own sections

Section 2 (S-D (a)), Section 3 (S-D (b)), Section 4 (S-D (c), S-pad). Run 1 grepped OS18
for padding and the pattern matched p. 12 (footnote 5); run 1 did not list it. It is in
Section 4.2 now.

### 1.3 Works cited on the pages read, by row

| Row | Cited work, where it is cited | What was done |
| --- | --- | --- |
| S-D (a) | OS18 Lemma 14 (p. 13): "[AHM+08, Lemma 8.1]" | opened: AHM08 and TR05-126 (Section 2.2) |
| S-D (a) | AHM08 p. 16: Nepomnjaščiĭ [5, 33]; TR05-126 p. 17: "Nepomnascii's Theorem [3, 23]"; Vi09 p. 6, Vio13/Vio17 p. 4: [Nep70] | not located (Section 6) |
| S-D (a) | Te20 pp. 4-5: Barrington [Bar89]; Vio13/Vio17 map 2: "[Bar89]" | not opened; reported only |
| S-D (a), (b) | Te20 p. 1: "related results of similar spirit were discussed in [Vio17; Vio19]" | opened: Vio17 (Section 3.0a), Vio19 (Section 3.0, slides). Run 1 did not open them |
| S-D (a), (b) | Vi09 p. 6: "[Vio13]" | opened: Vio13 (Section 3.0a). Run 1 did not open it |
| S-D (a) | GKW Thm 2.1: [Val77, Cal08, Vio09]; Vi09 Thm 25: [Val77, Val83]; Vio13/Vio17: [Val77] | Valiant 1977 not opened; Calabro 2008 and Valiant 1983 not opened |
| S-D (a) | FPS p. A:2: "$NC^1$ can be simulated by bounded-depth circuits with subexponential size [Allender et al. 2008]" (= AHM08 by FPS's reference list, text) | AHM08 opened (Section 2.2) |
| S-D (a) | GW13 `R3` p. 30 (Rev. 1 p. 29): "van Melkebeek describes this result and its proof in terms of alternating time; cf. [16, Sec. 3.2]"; [16] = D. van Melkebeek, "A Survey of Lower Bounds for Satisfiability and Related Problems", Foundations and Trends in Theoretical Computer Science, Vol. 2, pages 197-303, 2007 (`R3` reference list, text; [13] in `VO`) | not opened (Section 6) |
| S-D (b) | Ly22 p. 2: "(see, e.g., [GW13, Appendix A])", and "[TX13, ST19, Kel21]" | GW13 opened (Section 3.0b); TX13, ST19, Kel21 not opened |
| S-D (c) | credits of the parity bound: Hå86 itself; HåT; We87 "Håstad (86)"; Vi09, Te20, Vio13, Vio17 "[Hås87]"; FPS "[Håstad 1987]"; AK10 "[Håstad 1988]"; LSTU26 "[25]" = STOC 1986; CLMZ26 and LZ26 "Håstad (1989)" = [Hås89], Adv. Comput. Res. 5 (1989); Ly22 "[Has89]"; Vio19 slide 23 "Hastad" among "80's"; GW13 §1 "[30, 8] and [22, 25]" in ECCC Rev. 1 and `R3` ("[34, 12] and [26, 29]" in `R4`, "[27, 6] and [19, 22]" in `VO`), where [8] (= [12], [6]) is Håstad, Adv. Comput. Res. 5:143-170, 1989, "Extended abstract in 18th STOC, 1986", [30] is Yao, 26th FOCS 1985, [22] is Razborov 1987, [25] is Smolensky, 19th STOC 1987 (reference lists, text; run 3) | recorded in Section 4.1 |
| S-pad | OS18 §1.3 footnote 5: "a padding argument and assuming ETH"; no citation | Section 4.2 |
| S-pad | AM25 §1.4 cites "[27]" for "derandomize this construction in an elementary but careful way", in quotation marks | run 3: [27] = "I. C. Oliveira, R. Santhanam. Hardness magnification for natural problems. 59th Symposium on Foundations of Computer Science (FOCS18), pp. 65-76, 2018" (AM25 v2 reference list, text), that is OS18. The words are OS18's: ECCC PDF p. 6 (text), "we derandomize this construction in an elementary but careful way using non-uniform formulas"; the same sentence is in the FOCS manuscript (text). So AM25 quotes OS18 there (Section 4.2) |

## 2. S-D (a): depth reduction from depth $c\log n$ to constant depth

### 2.1 OS18, Lemma 14 (ECCC p. 13, image)

Credited by the paper as "Folklore; cf. [AHM+08, Lemma 8.1]". No proof is given.

- Hypotheses: $\{C_n\}_{n\in\mathbb N}$ a sequence of Boolean circuits of fan-in two over
  $n$ input variables, of depth $D=O(\log n)$; $d\ge2$ a constant.
- Conclusion: there is a sequence $\{D_n\}$ of depth-$d$ $\mathsf{AC}^0$ circuits of size
  $2^{n^{O(1/(d-1))}}$ such that $D_n$ computes the same function as $C_n$ for each $n$.
- Model (p. 13): size is the number of gates. Basis of the fan-in-two circuits, and
  whether negations count in depth: not stated in the source. Uniformity: not stated in
  the source.
- Where the constant in $O(1/(d-1))$ depends on the constant in $D=O(\log n)$: not stated
  in the source.
- Use: Theorem 18 (p. 16, text): "Take $d'\in\mathbb N$ large enough so that each
  $F'_m$ can be computed by a depth-$d'$ circuit of size, say, $2^{O(\sqrt n)}$ (Lemma 14)";
  p. 22 (text; image in run 3), proof of Corollary 29: "by Lemma 14, if
  $\mathsf{NP}\subseteq\mathsf{NC}^1$ then for every language $L\in\mathsf{NP}$ and
  $\varepsilon>0$ there exists $d\in\mathbb N$ such that $L$ can be computed by
  depth-$d$ circuits of size at most $O(2^{n^\varepsilon})$"; p. 25 (text): "by Lemma 14,
  $E_\ell$ can be computed by depth-$d$ circuits of size at most
  $\exp(\ell^{O(1/(d-1))})$".

### 2.2 AHM08, Lemma 8.1 (author copy p. 16, image), and TR05-126, Lemma 21 (p. 17, image)

- AHM08 Lemma 8.1: for every language $\mathcal L$ in $\mathsf{NL}$ and every
  $\varepsilon$ there is a $d$ such that there are $\mathsf{AC}^0_d$ circuits of size
  $2^{n^\varepsilon}$ that recognize $\mathcal L$. Quantifiers: $\forall\mathcal L\in
  \mathsf{NL}\ \forall\varepsilon\ \exists d$. The range of $\varepsilon$
  ($\varepsilon>0$) is not stated in the source. Size measure, basis and uniformity:
  not stated in the lemma.
- Proof as printed: guess checkpoints of an $\mathsf{NL}$ computation; a depth-3
  circuit of size $2^{O(\sqrt m\log m)}$, a depth-5 circuit of size
  $2^{O(m^{1/3}\log m)}$, and iteration. The proof says: "(The depth can be optimized
  somewhat, using closure under complement and merging adjacent layers – but we ignore
  such issues for now.)" No formula for $d$ in terms of $\varepsilon$ is printed in the
  lemma or its proof.
- The sentence "We have not computed the relationship between $d$ and $\delta$" stands
  in the opening of Section 8 (p. 16). It concerns the depth $d$ and the exponent
  $\delta$ of factoring Blum integers in time $2^{n^\delta}$, not Lemma 8.1. Run 1 used it
  for Lemma 8.1; that use was the scout's inference, and it is withdrawn.
- Credit: "This is basically a strengthening of Nepomnjaščiĭ's Theorem [5, 33]". The
  paper adds that the same claim holds for nondeterministic polynomial time with space
  $n^{o(1)}$, in particular $\mathsf{LogCFL}$.
- ECCC TR05-126 (the 2005 report), Lemma 21, §7 "Hardness of Min-$AC^0_d$" (p. 17,
  image): the same statement. Its proof is a "(Proof sketch)": $\sqrt m$ checkpoints, "a
  DNF formula of size roughly $2^{\sqrt m}$", then iteration; credit "Nepomnascii's
  Theorem [3, 23]". The depth-3 and depth-5 sizes and the $n^{o(1)}$-space and
  $\mathsf{LogCFL}$ remark are not in TR05-126; the §7 opening reads "We have not yet
  computed the relationship between $d$ and $\delta$". Differences seen in both files.
- Difference from S-D (a), scout's remark: the hypothesis is a language of
  $\mathsf{NL}$, not a circuit of fan-in 2 and depth $c\log n$; the size is
  $2^{n^\varepsilon}$ with $d$ depending on $\varepsilon$, and no depth formula like
  $r+1$ is printed.

### 2.3 IMP11, end of Section 4 (arXiv v1, p. 15, image)

Unnumbered paragraph. Credit: "the following construction which seems to be considered
folklore".

- Statement: any $\mathsf{NC}^1$ circuit $C$ with $n$ inputs can be converted to an
  equivalent depth-$d$ $\mathsf{AC}^0$ circuit of size $2^{n^{O(1/(d-1))}}$.
- Construction as printed: let $D=O(\lg n)$ be the depth of $C$; divide its layers into
  $d-1$ groups of $D/(d-1)$ consecutive layers; replace each group by depth-two circuits
  of size $\mathrm{poly}(n)\,2^{2^{D/(d-1)}}$, alternating between ANDs of ORs and ORs of
  ANDs; then combine layers of the same type of gates.
- Size measure (run 2). The abstract (p. 1, image): "Let $d$ denote the depth of the
  circuit and $cn$ denote the number of gates", and "$|C|$ is the size of the circuit".
  Section 2 (p. 4, text): circuits are parameterized "by $m=cn$, the maximum number of
  gates in a layer and $d$, the number of layers", called $(n,m,d)$-circuits. Which of
  the two the size $2^{n^{O(1/(d-1))}}$ on p. 15 counts: not stated on p. 15.
- Model: fan-in of $C$ is not restated on p. 15 (the term $\mathsf{NC}^1$ is used);
  whether negations count in depth: not stated in the source. Uniformity: not stated.
- Use, as printed: a satisfiability algorithm for size-$m$ depth-$d$ $\mathsf{AC}^0$ in
  time $2^{n(1-1/O(\lg m)^{o(d)})}$ would give $\mathsf{NEXP}\not\subseteq\mathsf{NC}^1$
  through Williams' results.
- Also (p. 14, text): "Parity on $\ell$ inputs can be computed by depth $d$ size
  $O(\ell2^{\ell^{1/(d-1)}})$ circuits with either an $\wedge$ or an $\vee$ output gate"
  (S-D (c), the upper bound).

### 2.4 Te20, Proposition 3 and Theorem 4 (pp. 4-5, image for p. 4). Exposition, unrefereed

- Proposition 3 (p. 4): for a semigroup $\Sigma$ with $\ell=\log|\Sigma|$ and $f(x)=
  h(\prod_{i\in[n]}x_i)$, $x_i\in\Sigma$: for every constant integer $d\ge3$, $f$ has a
  circuit of depth $d$ and size $2^{O(n^{1/(d-1)}\cdot\ell)}$, with a bottom layer of OR
  gates, and one with a bottom layer of AND gates.
- Theorem 4 (p. 4), "parametrized version of Theorem 2": for any $d_0:\mathbb N\to
  \mathbb N$ and any constant $d\ge3$: if $f:\{0,1\}^n\to\{0,1\}$ cannot be computed by
  $n$-bit $\mathsf{AC}^0$ circuits of depth $d$ and size $2^{O(2^{2d_0(n)/(d-1)})}$, then
  $f$ cannot be computed by circuits with fan-in two of depth $d_0(n)$.
- Proof as printed (p. 5, text): Barrington's theorem gives a local map of $x$ to $m=
  4^{d_0}$ permutations of $S_5$; Proposition 3 then gives depth $d$ and size
  $2^{O(m^{1/(d-1)})}=2^{O(2^{2d_0/(d-1)})}$. Footnote 3 (p. 5) proves the locality of
  Barrington's reduction, saying no explicit proof of it was found.
- Model: footnote 4 (p. 6, text): "In this text I assume that all AC0 circuits are
  layered". Size unit of $\mathsf{AC}^0$ circuits: not stated in the source.
- Credit: "the (known) fact"; "related results of similar spirit were discussed in
  [Vio17; Vio19]" (p. 1). Barrington 1989 for the reduction.
- Scout's remark on parameters, arithmetic only: with $d_0=c\log n$ the size reads
  $2^{O(n^{2c/(d-1)})}$ at depth $d$. The seed's form reads $2^{O(n^{c/r})}\cdot
  \mathrm{poly}$ at depth $r+1$, that is $2^{O(n^{c/(d-1)})}$ at depth $d$. The exponents
  differ by the factor 2 that Barrington's length $4^{d_0}$ brings. Which bound holds for
  which model is for the builder.
- Also in Te20 (pp. 2, 6, text): Theorem 1 and Theorem 6 for $\mathsf{AC}^0[\mathrm{Sym}]$,
  Corollary 7 for LTF circuits, with sizes $2^{\tilde O(n^{c_{k,d_0}/(d-1)})}$ for
  infinitely many $d$; §3, Theorem 8 (p. 7, text), for LTF circuits with $n^{1+c^{-d}}$
  wires. Analogues for other classes; not the seed's class.

### 2.4a Vi09, Chapter 1 (author copy p. 6, image; 2016 update of Chapter 1)

- "via a guess-and-verify construction usually credited to [Nep70], one can show that
  any function $f\in\mathsf{NL}$ has $\mathsf{AC}^0$ circuits of depth $d$ and size
  $\exp(n^{c/d})$ where $c$ depends only on $f$." No proof and no number.
- Difference from S-D (a), scout's remark: the hypothesis is $f\in\mathsf{NL}$, as in
  AHM08; the exponent is printed as $c/d$, not $c/(d-1)$; no polynomial factor.

### 2.4b GW13, Appendix A, Theorem A.1 (`R3`, Nov 2015, printed p. 30 = PDF p. 33, image) (run 2; redone in run 3). Unrefereed

- Version (Section 0): read in `R3`, the latest version that holds Appendix A. Theorem
  A.1 reads the same in `VO` (printed p. 28), ECCC Rev. 1, `R1` and `R2` (printed
  p. 29), all on images. The 2019 revision omits the appendices; the LNCS 2020 chapter
  was not opened.
- Theorem A.1, called "a folklore result regarding the circuit complexity of
  $\mathcal{NL}$": "Every set in $\mathcal{NL}$ has constant-depth Boolean circuits of
  sub-exponential size. That is, for every set $S\in\mathcal{NL}$, there exists a
  constant $c$ such that for any constant $d>c$, the set $S$ has depth-$d$ circuits of
  $\exp(n^{c/d})$ size." Quantifiers: $\forall S\in\mathsf{NL}\ \exists c\ \forall d>c$.
- Proof as printed: directed st-connectivity by depth-$d$ circuits of size
  $\exp(\tilde O(n^{2/d}))$, $n$ the number of vertices, "factors that depend on $d$ are
  hidden in the $\tilde O$-notation"; a Savitch-type recursion with $m=n^{2/d}$
  midpoints, recursing for $d/2$ steps; existential quantifiers become
  $2^{m\log_2 n}$-way OR gates, universal ones $(m+1)$-way AND gates.
- Model (p. 30, "Appendices" opening): "by circuits we mean Boolean circuits"; "the
  difference between formulas and circuits is immaterial here", and so is "the
  difference between the maximal fan-in of gates in the circuit (or formula) and the
  total size". Basis, depth convention and uniformity: not stated in the source.
- Credit: folklore, proved "by a natural generalization of the well-known idea
  underlying Savitch's Theorem [23]"; "van Melkebeek describes this result and its proof
  in terms of alternating time; cf. [16, Sec. 3.2]" ([16]: Section 1.3; not opened).
- Difference from S-D (a), scout's remark: the hypothesis is a set in $\mathsf{NL}$, not
  a fan-in-2 circuit of depth $c\log n$; the exponent is $c/d$ with $c$ depending on $S$,
  for $d>c$; no polynomial factor; no "for every $r$" with depth $r+1$.

### 2.4c FPS, §3.1 (p. A:5, image) and Theorem 3.1 (p. A:5, image) (run 2)

- §3.1, as printed: "The result analogous to Corollary 3.2 for circuit complexity shows
  that any function computable by a polynomial-size formula can be computed by depth $d$
  circuits of size $\exp(n^{O(1/d)})$. This result is tight, since Håstad's theorem
  [Håstad 1987] proves that the parity function on $n$ Boolean variables requires
  $\mathrm{AC}^0_d$ circuits of size $\exp(n^{1/d})$." No proof and no number for the
  circuit statement there. P. A:2 (image) credits the circuit result "that $NC^1$ can be
  simulated by bounded-depth circuits with subexponential size" to [Allender et al. 2008].
- Theorem 3.1 (proof complexity, not circuits): "Let $\varphi$ be a formula provable in
  Frege in size $s$, satisfying $\mathrm{ldp}(\varphi)\le C\log s$. For every $k\ge1$
  there is an $\mathrm{AC}^0_{k+4}$-Frege proof of $\varphi$ of size
  $2^{O(ks^{O(C/k)})}$." The paper adds: if depth is defined without counting negations,
  the depth is $k+3$.
- Difference from S-D (a), scout's remark: the circuit statement is for
  polynomial-size formulas, depth $d$, exponent $O(1/d)$, no constant $c$ shown. The
  form with the log-depth constant in the exponent ($s^{O(C/k)}$ at depth $k+4$) is
  printed only for Frege proofs.

### 2.5 LSTU26, Section 1 (p. 3, image). Unrefereed

- "a standard simulation of $\mathsf{NC}_1$ by depth-$d$ circuits, which implies that
  $\mathsf{NC}_1$-PRFs of depth $c\log n$ can also be computed by depth-$d$ circuits of
  size $2^{n^{c/(d-1)}}$". No proof, number or citation is given for the simulation.
- Model (p. 3): "$\mathsf{AC}_0$" circuits, unbounded fan-in AND and OR gates with NOT
  gates. Fan-in of the $\mathsf{NC}_1$ circuits and the size measure: not stated on p. 3.
- Difference from S-D (a), scout's remark: the printed size has no $O(\cdot)$ in the
  exponent and no polynomial factor; the depth is $d$ with $d-1$ in the exponent, which
  matches the seed with $r=d-1$.

### 2.5a Vio19, slide 23 (image). Kind: slides (run 2)

"Folklore: $NC^1$ has circuits of size $2^{n^{O(\frac1d)}}$", under the heading
"$AC^0$ circuits" and the line "Depth-d, And-Or-Not circuits ($AC^0$)". No proof, no
constant, no size unit. A slide, not a paper; not sourced as a theorem. Run 3: the May
2021 slides (slide 19, image) replace this line by "Logarithmic space (L) has circuits
of size $2^{n^{O(\frac1d)}}$" (Section 0).

### 2.6 Valiant's depth reduction, as GKW state it (Theorem 2.1, printed p. 8, image)

Credited to [Val77, Cal08, Vio09]. For every $c\ge1$ and $\varepsilon>0$ there is
$\delta>0$ such that every circuit $C$ of size $cn$ and depth $c\log n$ can be computed
as (1) an $\mathrm{OR}_{2^{\delta n/\log\log n}}\circ\mathrm{AND}\circ\mathrm{OR}_{n^\varepsilon}$
circuit and (2) an $\mathrm{OR}_{2^{\varepsilon n}}\circ\mathrm{AND}\circ
\mathrm{OR}_{2^{(\log n)^{1-\delta}}}$ circuit. For series-parallel circuits of size $cn$
and any depth: an $\mathrm{OR}_{2^{\varepsilon n}}\circ\mathrm{AND}\circ\mathrm{OR}_k$
circuit. Basis and fan-in of $C$: section 2 of GKW, not read. Scout's remark: this is a
reduction of linear-size circuits to depth 3; it is not the seed's reduction of
polynomial-size depth-$c\log n$ circuits to depth $r+1$. Valiant 1977 itself was not
opened.

## 3. S-D (b): constant-depth lower bounds that would separate a class from $\mathsf{NC}^1$

### 3.0 Vio19, slide 23 (image). Kind: slides (run 2)

The slide, in full: "$AC^0$ circuits". "Depth-d, And-Or-Not circuits ($AC^0$)", with a
drawing of depth $d=3$. "$2^{n^{\Omega(\frac1d)}}$ lower bounds [80's: Furst Saxe
Sipser, Ajtai, Yao, Hastad,…]". "Why not stronger bounds?". "Folklore: $NC^1$ has
circuits of size $2^{n^{O(\frac1d)}}$". "⇒ 80's bounds are best without proving major
(false?) results". Slide 22 is an earlier build of slide 23 (text).

- Difference from S-D (b), scout's reading: the slide's threshold is an exponent beyond
  $O(1/d)$; read as a condition on $\varepsilon_d$, that is $d\varepsilon_d\to\infty$
  (the reading is the auditor's and this scout's; the slide does not print a
  condition). No class for the hard function, no constants, no size unit, no proof.
  The "major result" is not named on the slide; by the line before it, it is a lower
  bound for $NC^1$ (scout's reading). Slides, not a paper.
- Later slides (run 3): slide 19 of the May 2021 slides (image) names the class and
  the result. It reads "Logarithmic space (L) has circuits of size
  $2^{n^{O(\frac1d)}}$", "⇒ 80's bounds are best without proving **major result**
  ($P\neq L$)", and "Improvement for $d=3$ already implies new results for space". So
  the later slides state the consequence for $\mathsf L$ and $\mathsf P\neq\mathsf L$,
  not for $NC^1$; the reading above concerns the 2019 slide only. Slides, not a paper.

### 3.0a Vio17 §4, map 2 (column copy PDF pp. 5-6, images); the same in Vio13 §2 (arXiv v1 PDF pp. 4-5, images; unrefereed) (run 2)

- Nodes, as printed in Vio17: "(4.1) $\bigcap_{\epsilon=\Omega(1)}$ depth-$O(1)$ size
  $2^{n^\epsilon}$ circuit"; "(4.5) poly($n$)-size program"; "(4.6) poly($n$)-length
  width-$O(1)$ program = [Bar89] $O(\log n)$-depth circuit (NC$^1$)". Arrows:
  (4.1)$\to$(4.5) "guess-recurse"; (4.5)$\to$(4.6) "obvious"; (4.6)$\to$(4.8)
  "obvious". In Vio13 these are (2.1), (2.5), (2.6), (2.8).
- Meaning of a node and an arrow (p. 1): "Each node in the maps represents the
  challenge of proving that there exists an explicit boolean function that cannot be
  computed with the resources labeling that node. We take explicit to mean NP". "An
  arrow from node A to B means that resources A can simulate resources B, and so solving
  A implies solving B."
- Text (printed p. 4): "Challenge (4.1) asks to exhibit an $\epsilon>0$ such that for
  every $d$ a lower bound $2^{n^\epsilon}$ holds." "The arrows (4.1)–(4.5) and
  (4.4)–(4.7), labeled "guess-recurse," are obtained via a technique attributed to
  Nepomnjaščiĭ [Nep70]. The arrow (4.1)–(4.5) continues to hold if (4.5) is replaced
  with the functions that for every $\epsilon>0$ are computable by non-deterministic
  branching programs of length poly($n$) and width $2^{n^\epsilon}$, a class containing
  NL." Branching programs: layered, width $w$, length $t$, size $w\cdot t$ (printed p. 3).
- Model (printed pp. 3-4): "All circuits are over the basis And, Or, and Not, with
  negations at the input level only. For circuits of depth $O(1)$ the fan-in of Or and
  And gates is unbounded; for circuits of depth $\Omega(\log n)$ the fan-in of these
  gates is 2. The size of a circuit is its number of edges." Uniformity: not stated in
  the source.
- Difference from S-D (b), scout's reading: the hypothesis is one $\epsilon$ for all
  depths, which implies $d\varepsilon_d\to\infty$ but is not implied by it; the hard
  function is in $\mathsf{NP}$, not $\mathsf P$; the conclusion is that it has no
  poly-size branching programs, hence (arrow to (4.6)) no $\mathsf{NC}^1$ circuits; no
  constants, and the arrow (4.1)$\to$(4.5) is given without proof (the proof is given
  for (4.4)$\to$(4.7), Claim 4.9). The simulation behind it is of branching programs,
  not of fan-in-2 circuits of depth $c\log n$.

### 3.0b GW13, Corollary A.2 and the paragraph after it (`R3`, Nov 2015, printed p. 30 = PDF p. 33, image) (run 2; redone in run 3). Unrefereed

- Corollary A.2 as printed in `R3`, the latest version that holds it: "If there is a
  function in the class $\mathcal C$ that has no constant-depth circuits of
  subexponential size, then $\mathcal C$ is not contained in $\mathcal{NL}$."
- Earlier versions print the converse inclusion: "... then $\mathcal{NL}$ is not
  contained in $\mathcal C$" in `VO` (printed p. 28), ECCC Rev. 1, `R1` and `R2`
  (printed p. 29), all on images. Run 2 recorded this earlier form from Rev. 1; that
  record is withdrawn. Scout's remark: only the `R3` form follows from Theorem A.1 (a
  function with no constant-depth circuits of subexponential size is not in
  $\mathsf{NL}$); with the appendix's own class $\mathcal C=\mathcal P$, the earlier
  form would assert $\mathsf{NL}\not\subseteq\mathsf P$, against the known inclusion
  $\mathsf{NL}\subseteq\mathsf P$. `R3` gives no note of the change.
- Later versions: `R4` (Sept 2019) omits the appendices (p. 1, image) and refers to
  "[11, Apdx A]", [11] = ECCC TR13-043, 2013, the version with the earlier form (p. 2,
  image). The LNCS 2020 chapter was not opened; whether it holds Appendix A: not
  determined (Section 0). So the corrected statement is printed only in an authors'
  revision, unrefereed.
- The class (run 3). The appendix is headed "Appendix A: On separating $\mathcal{NL}$
  from $\mathcal P$" (p. 30, image) and opens: "This appendix provides details for a
  comment made in the introduction regarding the effect of exponential lower bounds on
  the size of depth-three Boolean circuits on separating $\mathcal{NL}$ from
  $\mathcal P$." The introduction says "Two notable examples are separating NL from P
  (see Appendix A)" (§1, text; `R4` p. 2, image, cites "[11, Apdx A]" instead). So the
  application the source names is $\mathcal C=\mathcal P$, the seed's class. The
  corollary itself is stated for "the class $\mathcal C$", with no condition on it.
- The next paragraph, the same in all four versions that hold the appendix: "Indeed,
  the same argument can be applied whenever the lower bound on the size of depth-$d$
  circuits (for the function in $\mathcal C$) is higher than $\exp(n^{O(1/d)})$. A
  simple case is when the lower bound is oblivious of the constant depth (or rather
  holds uniformly over all constant depths). In general, the lower bound may have the
  form $L_d(n)$, and in such a case it suffices that for every $c$ there exists a $d$
  such that for sufficiently large $n$ it holds that $L_d(n)>\exp(n^{c/d})$."
- Model: as in Section 2.4b. Uniformity: $\mathcal{NL}$ is a uniform class; the
  uniformity of the depth-$d$ circuits: not stated in the source.
- Difference from S-D (b), scout's reading: the conclusion is $\mathcal C\not\subseteq
  \mathsf{NL}$ (`R3`), with $\mathcal C=\mathsf P$ in the source's application, not
  $f\notin\mathsf{NC}^1/\mathrm{poly}$; $\mathsf{NL}$ is uniform, $\mathsf{NC}^1/
  \mathrm{poly}$ is not. The simulation used is Theorem A.1 for $\mathsf{NL}$, not one
  for fan-in-2 circuits of depth $c\log n$. With $L_d(n)=\exp(n^{\varepsilon_d})$ the
  printed condition reads: for every $c$ some $d$ has $d\varepsilon_d>c$, that is
  $\sup_d d\varepsilon_d=\infty$ (scout's arithmetic); the seed's
  $d\varepsilon_d\to\infty$ implies it, and it is weaker. The sentence is informal ("the
  same argument can be applied"); it has no number.
- How it bears on S-D (b) now (run 3, scout's reading). Run 2 gave the earlier form,
  "$\mathcal{NL}\not\subseteq\mathcal C$", as the nearest printed statement. As printed
  in `R3`, the corollary still bears on S-D (b), but not as run 2 said: it runs in the
  seed's direction (a constant-depth lower bound for a function of the class puts the
  class outside a class with a subexponential constant-depth simulation), with
  $\mathsf{NL}$ in place of $\mathsf{NC}^1/\mathrm{poly}$. Its versions disagree, and
  the corrected form is unrefereed. The next nearest statements that this note records
  in a paper, with $\mathsf{NC}^1$ in the conclusion: Vio17 §4, map 2 (Section 3.0a),
  and OS18 p. 22, proof of Corollary 29 (Section 2.1; image in run 3); both assume one
  $\epsilon$ for all depths.

### 3.0c FPS, p. A:2 (image): the analogue in proof complexity (run 2)

"we show that even a $2^{n^{\omega(1/d)}}$ proof size lower bound for proving CNF
tautologies in depth $d$ Frege would translate to a superpolynomial proof size lower
bound for Frege." The paper says the proof is "inspired by a result in circuit
complexity": "$NC^1$ can be simulated by bounded-depth circuits with subexponential size
[Allender et al. 2008]". Difference from S-D (b), scout's reading: proof size in depth-$d$
Frege and Frege, not circuit size in depth $d$ and $\mathsf{NC}^1/\mathrm{poly}$; the
condition is printed as "$\omega(1/d)$" in the exponent, which in the seed's notation is
$d\varepsilon_d\to\infty$ (scout's reading); the statement behind it, by this scout's
reading, is Corollary 3.2 (p. A:5, image):
for a formula of size $s$ and logical depth at most $C\log s$ with a Frege proof of size
$O(s^\ell)$, for every $k\ge1$ an $\mathrm{AC}^0_{k+4}$-Frege proof of size
$2^{O(ks^{O_\ell(C/k)})}$.

### 3.1 Te20, Theorem 2 (p. 3, image) and Theorem 4 (p. 4, image). Exposition, unrefereed

- Theorem 2: "Lower bounds for $\mathcal{AC}^0$ circuits of constant depth $d\ge6$ and
  size $2^{\Omega(n^{4/(d-1)})}$ would imply lower bounds against circuits with fan-in
  two and depth $2\cdot\log(n)$." Parametrized form: Theorem 4 (Section 2.4 above).
- Explicitness: footnote 1 (p. 1) calls a function explicit, for circuits of arbitrary
  polynomial size, if it is computable in $\mathsf{EXP}^{\mathsf{NP}}$. Theorem 2 and
  Theorem 4 are stated for any function $f$; no class such as $\mathsf P$ is assumed.
- Model: $\mathcal{NC}^1$ is "circuits with fan-in two and depth $O(\log(n))$"
  (p. 3); footnote 2 gives formulas of depth $O(\log n)$ as an alternative definition.
  Size of $\mathsf{AC}^0$ circuits: unit not stated in the source.
- Te20 states, p. 3: "As far as I am aware, we currently do not know of lower bounds for
  this class even when the depth is only $2\cdot\log(n)$."
- Difference from S-D (b), scout's remark: Te20 fixes the depth $d_0(n)$ of the
  fan-in-two circuit and one constant depth $d$. The seed quantifies over all $d$ with
  $d\,\varepsilon_d\to\infty$ and concludes $f\notin\mathsf{NC}^1/\mathrm{poly}$. The
  seed's form is not printed in Te20 in those words.

### 3.1a Vi09, Chapter 1 (p. 6, image)

- Open problem as printed: "to exhibit an explicit function that requires
  $\mathsf{AC}^0$ circuits of depth $d$ and size $s\ge\exp(n^\epsilon)$ for some
  $\epsilon\gg1/d$ (current lower bounds give $\epsilon=O(1/d)$, see [Hås87])". After
  the $\mathsf{NL}$ simulation of Section 2.4a: "This means that a strong enough progress
  on this problem would separate NP from NL."
- Chapter 3 (p. 32, text): Valiant's result read as "a $2^{\Omega(n)}$ bound for these
  depth-3 circuits implies a superlinear lower bound for log-depth circuits (with fan-in
  2)". Theorem 25 (p. 33, text), credited [Val77, Val83]: a circuit of size $c\cdot n$,
  depth $c\cdot\log n$ and fan-in 2 has an unbounded fan-in circuit of size
  $2^{c'\cdot n/\log\log n}$ and depth 3 with inputs $x_i,\bar x_i$, $c'$ depending only
  on $c$. Vi09 adds that it is "unaware of a source where the proof of the result appears
  in full". Model (p. 32): inputs are variables and their negations; every other gate is
  $\wedge$ or $\vee$; size is the number of edges (p. 32, for Claim 24).
- Difference from S-D (b), scout's remark: Vi09 concludes a separation of $\mathsf{NP}$
  from $\mathsf{NL}$ from an explicit function, the condition is written informally as
  $\epsilon\gg1/d$ ("strong enough progress"), and the class is $\mathsf{NL}$, not
  $\mathsf{NC}^1/\mathrm{poly}$; the seed's condition $d\varepsilon_d\to\infty$ with
  $f\in\mathsf P$ is not printed.

### 3.2 IMP11, p. 15 (image)

A satisfiability consequence, not a lower-bound consequence: an algorithm deciding
satisfiability of size-$m$ depth-$d$ $\mathsf{AC}^0$ circuits in time
$2^{n(1-1/O(\lg m)^{o(d)})}$ would give $\mathsf{NEXP}\not\subseteq\mathsf{NC}^1$, by
running it on the circuits of Section 2.3 and using Williams' results (as the paper
reports). Size measure: Section 2.3.

### 3.3 LSTU26, p. 3 (image) and p. 1 (text). Unrefereed

- P. 3: conditional on $\mathsf{NC}_1$-computable pseudo-random functions, "there is a
  constant $c$ such that no natural proof can prove depth-$d$ lower bounds above
  $2^{n^{c/(d-1)}}$". A barrier statement, not a separation.
- PDF abstract (p. 1, text): "it can be shown that under a suitable cryptographic
  assumption, natural proofs cannot prove a significantly better lower bound, such as of
  $2^{n^{c/d}}$ for some large constant $c$"; the paper constructs "a pseudorandom
  function computable by depth-$d$ circuits of size $2^{n^{O(1/d)}}$, that
  unconditionally fools AC0 distinguishers of arbitrary constant depth", and "no
  AC0-natural proof can prove a lower bound greater than $2^{n^{7/(d-5)}}$ against
  depth-$d$ circuits". Corollary 31 (text) states the last for $d\ge7$.

### 3.4 OS18, Theorem 18 (p. 16, text; M-04 row OS-5)

From MCSP lower bounds $N^{1+\varepsilon_d}$ for every depth $d$ to $\mathsf{NP}\not
\subseteq\mathsf{NC}^1$; the step from $\mathsf{NC}^1$ to constant depth is Lemma 14.
Scout's remark: the lower bound assumed is of size $N^{1+\varepsilon_d}$ on inputs of
length $N=2^n$ for a magnification problem, not of size $\exp(n^{\varepsilon_d})$.

### 3.5 Ly22, §1 (PDF pp. 1-2, text): the analogue for pseudorandom generators (run 2)

As the paper reports: "any PRG for $\mathrm{AC}^0_d[m(n)]$ with seed length
$\log^{o(d)}(m)$ would give a non-trivial PRG for $\mathrm{NC}^1$ and imply that
$\mathrm{NP}\not\subseteq\mathrm{NC}^1$ (see, e.g., [GW13, Appendix A])"; and "if there
is an explicit pseudorandom generator with seed length $o(\log^d(m/\varepsilon))$ for
$\mathrm{AC}^0_d[m(n)]$, then there is an explicit function that requires
$\mathrm{AC}^0_d$-circuits of size $2^{\omega(n^{1/(d-1)})}$ to compute, improving
Håstad's lower bound [Has89]" (credited to [TX13, ST19, Kel21]). Not sourced here: the
statements are the paper's reports of other works, read in text only. Scout's remark:
the threshold "$o(d)$" in the exponent of the seed length has the shape of the seed's
condition, for generators, not lower bounds.

### 3.6 AK10, JACM p. 14:4 (image) (run 2)

"In order to separate $\mathrm{TC}^0$ from $\mathrm{NC}^1$, it would suffice to improve
this to a lower bound of size $n^{1+\epsilon}$ where $\epsilon$ does *not* depend on
$d$." Scout's remark: a threshold of the same kind for $\mathsf{TC}^0$ (wires, by M-01)
and the $\mathsf{NC}^1$-complete problem BFE; obtained by self-reduction, not by a
depth reduction.

## 4. S-D (c) and S-pad

### 4.1 S-D (c): the exponent at depth $d$

**Hå86, Theorem 1 (KTH copy p. 10, image).** There are no depth-$k$ parity circuits of
size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$, for some absolute constant $n_0$.
Quantifiers as printed: $\exists n_0\ \forall k\ \forall n>n_0^k$. Range of $k$: not
stated in the theorem; the proof of Theorem 2 starts the induction at $k=2$.
Model (§2.1, p. 3): unbounded fan-in AND, OR; negations moved to the inputs (at most
doubling size); depth is the length of the longest path from an input to the output;
size is the number of AND and OR gates. Uniformity: non-uniform (circuits per $n$;
scout's reading). Remark 6: parity has depth-$k$ circuits of size $n2^{n^{1/(k-1)}}$;
the best earlier bounds were $\Omega(2^{n^{1/(4k)}})$ by Yao. Corollary (p. 11, text):
polynomial-size parity circuits need depth at least $\log n/(c+\log\log n)$ for some
constant $c$. Theorem 3 (p. 11, text): the same form for majority; constants as printed
not checked on an image.

**HåT, Theorem 5.1 (p. 35, image).** The same statement as Hå86 Theorem 1, with the same
constant $(1/10)^{k/(k-1)}$ and $n>n_0^k$. Model, §2.2 "Computational Model" (pp. 11-12,
images): "unbounded fanin circuits of small depth"; negations "occur only as negated
input variables", moving them down by De Morgan's laws "at most doubles the size";
"Depth is defined as the length of the longest path from an input to the output";
"Size is defined to be the total number of AND/OR gates". Remark 5 says that by Theorem
2.2 parity has depth-$k$ circuits of size $n2^{n^{1/(k-1)}}$; Theorem 2.2 itself (p. 13,
image) prints size $O(n^{\frac{k-2}{k-1}}2^{n^{1/(k-1)}})$ and depth $k$, with either an
AND or an OR output gate, and calls the construction folklore. Theorem 5.5 (p. 38,
image): parity cannot be computed by a depth-$k$ circuit containing at most
$2^{.1437n^{1/(k-1)}}$ subcircuits of depth at least 2 and bottom fanin at most
$.1136n^{1/(k-1)}$, for $n>n_0^k$; then "we can get theorem 5.1 with the $c_k$ tending
towards .1437". Section 2.4 (p. 15, text): $\mathsf{NC}^i$ and $\mathsf{AC}^i$ defined as
uniform classes; HåT states no simulation of $\mathsf{NC}^1$ in constant depth in the
pages read.

**We87, Chapter 11, THEOREM 3.1 (printed p. 325, image).** "For some constant $n_0$ and
$n\ge n_0^k$ $\Sigma_k$- and $\Pi_k$-circuits for the parity function $x_1\oplus\cdots
\oplus x_n$ have more than $2^{c(k)n^{1/(k-1)}}$ gates, $c(k)=(1/10)^{k/(k-1)}\approx
1/10$." Credited in the text before it to "Håstad (86)". Model, DEFINITION 1.1 (printed
p. 320, text): a $\Sigma_k$-circuit ($\Pi_k$-circuit) has $k$ logical levels; inputs
of gates on level $l$ are outputs of gates on level $l-1$; level 0 holds the literals;
$\wedge$- and $\vee$-gates of unbounded fan-in; the levels $k,k-2,\dots$ are
$\vee$-gates ($\wedge$-gates). Size measure: gates (THEOREM 3.1). THEOREM 2.3 (printed
p. 324, image): i) PAR has $\Sigma_k$- and $\Pi_k$-circuits of size
$O(n2^{n^{1/(k-1)}})$. Corollaries 3.1-3.2 (p. 325, image): PAR is not in SIZE-DEPTH(poly,
const); polynomial-size parity circuits must have depth at least $\log n/(c+\log\log n)$.
Run 1 numbered these "Theorem 11.3.1" and "Theorem 11.2.3"; the book prints THEOREM 3.1
and THEOREM 2.3 within Chapter 11.

**Later statements of the bound, as each source states it, with its credit.**

| Source, place | As printed | Model as printed | Credit for the parity bound | Refereed? |
| --- | --- | --- | --- | --- |
| AK10, JACM p. 14:4 (image) | parity "requires depth $d$ $\mathrm{AC}^0$ circuits of size $2^{\omega(n^{1/(d-1)})}$, and this is nearly optimal" | $\mathsf{AC}^0$; basis and size unit at p. 14:4: not stated in the source | [Håstad 1988] | refereed (JACM) |
| Vi09 p. 6 (image) | "current lower bounds give $\epsilon=O(1/d)$, see [Hås87]", for depth $d$ and size $\exp(n^\epsilon)$ | $\mathsf{AC}^0$ | [Hås87] | refereed (FnTTCS); the passage is in the 2016 update of the author copy, see Section 0 |
| Vio13, Vio17 printed p. 4 (image) | "for every constant $d$ the state-of-the-art lower bounds are of the form $\ge2^{cn^{1/(d-1)}}$ for a constant $c$, see e.g. [Hås87]"; "for $d=3$ the state-of-the-art gives $2^{c\sqrt n}$" | And, Or, Not; negations at the inputs; size = edges | [Hås87] | Vio17: SIGACT News open problems column, refereeing not determined; Vio13: arXiv and ECCC, unrefereed |
| GW13 `R4` (Sept 2019), §1.1 p. 2 (image); the same sentence in ECCC Rev. 1 and `R3` §1 p. 1 (text) | "These quite tight bounds are all of the form $\exp(n^{1/(d-1)})$, where $n$ denote the input length and $d$ the circuit depth" | "constant-depth Boolean circuits"; size measure not stated in the sentence | "(cf., e.g., [34, 12] and [26, 29])" in `R4`; "[30, 8] and [22, 25]" in Rev. 1 and `R3`. [12] = [8] = Håstad, Adv. Comput. Res. 5:143-170, 1989, "Extended abstract in 18th STOC, 1986"; [34] = [30] = Yao, 26th FOCS 1985; [26] = [22] = Razborov 1987; [29] = [25] = Smolensky, 19th STOC 1987 (reference lists, text; run 3) | authors' revision and ECCC report, unrefereed; LNCS 2020 chapter not opened |
| FPS p. A:5 (image) | "the parity function on $n$ Boolean variables requires $\mathrm{AC}^0_d$ circuits of size $\exp(n^{1/d})$" | $\mathrm{AC}^0_d$ | [Håstad 1987] | refereed versions exist (ICALP 2011, ToCT 2015); the author copy read |
| Te20 p. 1 (text) | best known lower bounds for $\mathsf{AC}^0$ against explicit functions: depth $d\ge2$ requires size $2^{\Omega(n^{1/(d-1)})}$ for parity | $\mathsf{AC}^0$; unit not stated | [Hås87] | exposition, unrefereed |
| Vio19 slide 23 (image); the same line on slide 19 of the May 2021 slides (image, run 3) | "$2^{n^{\Omega(\frac1d)}}$ lower bounds" | "Depth-d, And-Or-Not circuits ($AC^0$)" | "[80's: Furst Saxe Sipser, Ajtai, Yao, Hastad,…]" | slides |
| LSTU26 p. 3 (image) | the Switching Lemma gives $2^{\Omega(n^{1/(d-1)})}$ for parity, "tight for Parity"; "The challenge is to prove a stronger lower bound for some other explicit function" | unbounded fan-in AND, OR, with NOT | [25] = Håstad, STOC 1986 (reference list, text) | unrefereed |
| LSTU26 PDF abstract (p. 1, text) | "Håstad's celebrated Switching Lemma gives a sharp lower bound of $2^{\Omega(n^{1/(d-1)})}$ for depth-$d$ circuits with gates of unbounded fan-in that compute the Parity function. This remains the best known lower bound against $AC^0$ for any explicit function." Run 1 quoted the arXiv web abstract instead; it differs | as above | as above | unrefereed |
| Ly22 p. 2 (text) | an explicit PRG with seed length $o(\log^d(m/\varepsilon))$ would give an explicit function needing $2^{\omega(n^{1/(d-1)})}$, "improving Håstad's lower bound [Has89]" (as the paper reports) | $\mathrm{AC}^0_d[m(n)]$: depth $d$, size $m$ | [Has89] | ECCC report; other versions not searched |
| CLMZ26 Rev. 1, Theorem 1.1 (printed p. 2, image) | for every fixed $d\ge3$, every depth-$d$ circuit computing $f_n(x,y,a)=\sum_{i,j}a_{i+j}x_iy_j\bmod2$, $x,y\in\{0,1\}^n$, $a\in\{0,1\}^{2n-1}$, has $2^{\Omega((n\log n)^{1/(d-1)})}$ gates | AND, OR of unbounded fan-in reading input literals; size = gates. The constant in $\Omega$ may depend on $d$ (not stated on p. 2) | abstract (p. 1, text): "The classical lower bound of Håstad (1989)"; [Hås89] = Adv. Comput. Res. 5:143-170, 1989 | unrefereed |
| CLMZ26 Rev. 1, Theorem 1.2 (text) | the same bound for inverse trace $I_n(x)=\mathrm{Tr}(x^{-1})$, $x\in\mathbb F_{2^n}$ | as above | as above | unrefereed |
| CLMZ26 Rev. 1, p. 2 (image) | the paper says that, to its authors' knowledge, before Theorem 1.1 no explicit function was known to need depth-$d$ circuits of size $2^{\omega(n^{1/(d-1)})}$ for a fixed $d\ge4$; for $d=3$ it reports [Ope26] (a September 2026 preprint by OpenAI, as cited) with OR-AND-OR size $2^{\omega(\sqrt n)}$, implicitly $2^{\Omega(\sqrt{n\log\log n/\log\log\log n})}$ (as the paper reports) | as above | as above | unrefereed; [Ope26] as cited, not opened |
| CLMZ26 Rev. 1, p. 1 (text) | before these, the strongest depth-3 bound for an explicit function was $2^{(\pi/\sqrt6)\sqrt n-o(\sqrt n)}$ (Paturi, Pudlák, Saks, Zane 2005, as the paper reports) | depth 3 | | unrefereed; the reported result not opened |
| LZ26 v1, Theorem 1.1 (PDF p. 4, text) | for every fixed $d\ge3$, three polynomial-time families (the padded inverse-trace family, the Goldreich-Tal trilinear function [GT18], the polynomial evaluator of OpenAI [OAI26]) require depth-at-most-$d$ circuits of size $2^{\Omega_d((n\log n)^{1/(d-1)})}$, "where $n$ counts all input bits"; at depth three, $2^{\Omega(\sqrt{n\log n})}$. Run 1 quoted "All parameter bits count as inputs" from the arXiv web abstract; the PDF abstract lacks it | abstract (p. 1, text): "constant depth circuits with unbounded fan-in AND and OR gates" | abstract: "The celebrated result of Håstad (1989)"; PDF p. 3 "Håstad [Hås89]", whose reference entry begins "Johan Håstad. Almost optimal lower bounds for small depth circuits. In Randomness and" (text) | unrefereed; merged into CLMZ26 Rev. 1 (Section 0) |
| LZ26 v1, Theorem 1.3 (PDF p. 5, text) | eq. (1.5): "for every fixed integer $h\ge1$", $\mathrm{size}_{4h+1}(I_N)\le2^{O_h(\min\{N,N^{1/h}\log N\})}$; eq. (1.4): $\mathrm{size}_8(I_N)\le2^{O(N^{2/3})}$, $\mathrm{size}_9(I_N)\le2^{O(\sqrt{N\log N})}$. The PDF abstract (p. 1) says "for every fixed integer $h\ge2$" with size $2^{O_h(n^{1/h}\log n)}$ at depth $4h+1$. Run 1 gave $h\ge2$ for Theorem 1.3; the theorem prints $h\ge1$ | "in any fixed binary basis"; "The same estimates hold when wires are counted" | | unrefereed |
| Korten 2026, abstract only | parity: top-down lower bounds $\exp(n^{3^{-d}})$, $\exp(\varepsilon_dn^{1/(2d-2)})$ and $\exp(\varepsilon_dn^{1/(d-1)})$ | De Morgan circuits of constant depth | not read | unrefereed; abstract only, not sourced |
| Wesonga 2026, abstract only | Lean formalization: for every fixed $d\ge2$, formulas and circuits of depth at most $d$ computing parity need size $\exp(\Omega_d(n^{1/(d-1)}))$ | as stated in the abstract | not read | unrefereed; abstract only, not sourced |

Scout's remark, arithmetic only: $(n\log n)^{1/(d-1)}=n^{1/(d-1)+o(1)}$, so for these
bounds the exponent of $n$ in the sense of the seed's $\varepsilon_d$ is still
$1/(d-1)+o(1)$. Whether the seed's sentence "the best proved exponent is
$\varepsilon_d=1/(d-1)$" should be corrected is for the builder. The CLMZ26 and LZ26
results are unrefereed preprints of Oct to Dec 2026, and CLMZ26 Revision 1 merges LZ26;
they are not two independent confirmations (scout's remark).

### 4.2 S-pad

**CJW19, p. 1248 (image), proof of Theorem I.1, Circuit case, direction "$\Leftarrow$".**
The theorem (restated p. 1248): for a class $\mathcal C$ with $\exists\cdot\mathcal C=
\mathcal C$, if some $\varepsilon>0$ and a family $\{L_\beta\}$ of $2^{n^\beta}$-sparse
languages in $\mathcal C$ satisfy, for all $\beta$, $L_\beta\notin\mathsf{Circuit}
[n^{1+\varepsilon}]$, then $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$; items
2 to 7 for other models, among them $U_2$-$\mathsf{Formula}[n^{3+\varepsilon}]$ and
$B_2$-$\mathsf{Formula}[n^{2+\varepsilon}]$; "Moreover, the converse of each item above
also holds, except for the last two." (M-05 Section 10 records this sentence at p. 1242,
image.) The converse is proved by "a simple padding argument": with $\varepsilon=1$ and
$\beta\in(0,1)$, take $L_\beta\in\mathsf{NP}$ without $n^{2/\beta}$-size circuits and
set $L'_\beta=\{x10^{(|x|^{1/\beta}-|x|-1)}:x\in L_\beta\}$; then $L'_\beta$ has no
$n^{1+\varepsilon}=n^2$ size circuits and is $2^{n^\beta}$-sparse. "This padding
argument also works for other computational models (except the last two items in the
theorem statement)." The same passage is in ECCC TR19-118 (text).

Differences from S-pad, scout's remarks:
- CJW19 transfers a lower bound from $L_\beta$ to $L'_\beta$; the seed states an upper
  bound $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$ on the padded language.
- CJW19's languages are in $\mathsf{NP}$ (or $\mathcal C$), not $\mathsf P$; the models
  are circuits and the formula classes of items 2-4, not $L(\cdot)$ of De Morgan
  formulas with leaves; the padding is $x10^{\dots}$ to length $|x|^{1/\beta}$, that is
  $C=1/\beta$ in the seed's notation.
- CJW19 does not print the seed's inequality.

**OS18 §1.3, "Artificial Constructions" (ECCC pp. 11-12, images) (run 2).** "The
magnification theorems presented in the previous section hold for several *natural*
problems. We note that in the deterministic worst-case setting more dramatic
magnification theorems can be established for problems that are defined in an
artificial way. In particular, under plausible hardness assumptions, there are explicit
problems over $n$-bit inputs that are not in $\mathsf P$, but showing that they require
circuits of size $(1+\varepsilon)n$ in the worst-case implies $\mathsf{NP}\not\subseteq
\mathsf{SIZE}[2^{n^{o(1)}}]$." Footnote 5 (p. 12): "This can be shown, for instance,
using a padding argument and assuming ETH (Exponential Time Hypothesis)." Then:
"Unfortunately, this does not offer a better approach to lower bounds. We are not aware
of a magnification result from $C\cdot n$ size lower bounds for problems of practical or
theoretical interest, where $C$ is a constant (in the deterministic worst-case
setting)." The FOCS accepted manuscript (WRAP 129369) has the footnote as footnote 4
(PDF p. 8, text). No proof is given.

Also OS18 p. 12, "Terminology" (image): "Hardness magnification is in particular
different from standard hardness "amplification" results such as the well-known XOR
Lemma and its variants (where average-case hardness is amplified, but size bounds
slightly decrease)."

Differences from S-pad, scout's remarks: OS18's problems are "not in $\mathsf P$"; the
seed's $A$ is in $\mathsf P$. The model is circuits of size $(1+\varepsilon)n$, not
formula leaves $N^{1+\varepsilon}$. ETH is assumed. The conclusion is
$\mathsf{NP}\not\subseteq\mathsf{SIZE}[2^{n^{o(1)}}]$, not a superpolynomial bound for
$A$. No inequality is printed; the padding is named, not given. The judgment "does not
offer a better approach to lower bounds" is, in this scout's reading, the seed's
"restatement, not an amplification" for the case of padding; this reading is unaudited.

**AM25 §1.4, "Distinguishers" (v2, printed p. 4, text) (run 2). Unrefereed.** "The
proof idea for a magnification result is as follows. Assume NP has small circuits and
construct a tiny circuit for a given problem $Q\in$ NP. The crucial step is an
efficient hash of YES instances of $Q$ to very short fingerprints, a set in NP. ...
Thus, the core of magnification is compression." The elided sentences end with words
that AM25 quotes from OS18 ([27] in AM25's reference list; run 3, text): "Finally,
"derandomize this construction in an elementary but careful way" [27]." OS18 ECCC
p. 6 (text) has "we derandomize this construction in an elementary but careful way
using non-uniform formulas". Scout's remark: this bears on the
seed's last sentence ("a compression that the weak model can compute"). It is not a
statement about padding, and AM25 does not compare magnification with padding on this
page.

**Other padding passages seen.** Text only, not bearing on formula size: MMW19 footnote
4 ("it follows easily from padding", of a result of another paper); Murray, Williams 2017
("a standard padding argument" for $\mathsf{TISP}\subseteq\mathsf{SIZE}$ inclusions);
LW13 ("a standard padding/translation argument", for time classes); LZ26 v1 PDF p. 4
("at other lengths we pad from the largest such $N$", to define the padded inverse-trace
family of Theorem 1.1); AM25 Lemma 14 (padding with 0's inside a code construction).
None states a padding bound for formula size. The run-2 audit of these sentences: not
done (Section 7).

## 5. The scouts' comparison (status: derived)

One row per part. "Nearest" means nearest among the passages read in runs 1 and 2 and in
the audited sheets, by this scout's judgment. Every cell is the scout's comparison and
is unaudited.

| Part | Nearest statements in print (source, number, page) | How each differs from the seed, parameters included |
| --- | --- | --- |
| S-D (a): fan-in 2, depth $c\log n$ to depth $r+1$, size $2^{O(n^{c/r})}\cdot\mathrm{poly}$ | (1) IMP11 arXiv v1 p. 15, unnumbered, "folklore": $\mathsf{NC}^1$ circuit of depth $D=O(\lg n)$ to depth $d$, size $2^{n^{O(1/(d-1))}}$, via $d-1$ groups of $D/(d-1)$ layers each replaced by depth-two circuits of size $\mathrm{poly}(n)2^{2^{D/(d-1)}}$; size in gates (p. 1, p. 4). (2) OS18 Lemma 14 p. 13 ("Folklore"): same parameters for fan-in-two depth-$O(\log n)$ circuits, $d\ge2$; gates. (3) LSTU26 p. 3 (unrefereed): depth $c\log n$ to depth $d$, size $2^{n^{c/(d-1)}}$, no proof. (4) Te20 Thm 4 p. 4 (exposition, unrefereed), via Barrington, size $2^{O(2^{2d_0/(d-1)})}$, $d\ge3$. (5) FPS p. A:5: polynomial-size formulas to depth $d$, size $\exp(n^{O(1/d)})$, no proof; for Frege proofs, Thm 3.1: depth $k+4$, size $2^{O(ks^{O(C/k)})}$ for logical depth $\le C\log s$. (6) $\mathsf{NL}$ forms: AHM08 Lemma 8.1 p. 16 ($\mathsf{AC}^0_d$ size $2^{n^\varepsilon}$, $d$ depending on $\varepsilon$); GW13 Thm A.1, `R3` p. 30 (unrefereed; the same in the earlier versions; omitted from the 2019 revision) (depth $d>c$, size $\exp(n^{c/d})$); Vi09 p. 6 (depth $d$, $\exp(n^{c/d})$). (7) Vio19 slide 23 (slides): "Folklore: $NC^1$ has circuits of size $2^{n^{O(1/d)}}$"; slide 19 of the May 2021 slides states it for "Logarithmic space (L)" instead (run 3) | With $r=d-1$ the seed's depth $r+1$ is IMP11's and OS18's depth $d$. IMP11 and OS18 print the exponent as $O(1/(d-1))$, without $c$; IMP11's construction prints the block bound $\mathrm{poly}(n)2^{2^{D/(d-1)}}$, which with $D=c\log n$ reads $\mathrm{poly}(n)2^{n^{c/(d-1)}}$ (scout's arithmetic). LSTU26 prints $2^{n^{c/(d-1)}}$ with no $O$ and no polynomial factor. Te20's route gives the exponent $2c/(d-1)$ (with $d_0=c\log n$, scout's arithmetic). FPS prints $O(1/d)$ for formulas; the $C$-dependence is printed only for proofs, with depth $k+4$ (or $k+3$ without negations) and exponent $O(C/k)$. The $\mathsf{NL}$ forms print $c/d$ with $c$ depending on the language, or do not compute the depth. The seed's form, "for every $r$" with depth $r+1$ and $2^{O(n^{c/r})}\cdot\mathrm{poly}$, in these words: no source found after a search under: `circuit of fan-in two depth c log n computed by unbounded fan-in circuit depth r+1 size 2^{O(n^{c/r})} divide layers into blocks DNF CNF`; `"NC1" "can be simulated by" "depth-d" AC0 circuits "subexponential size" "2^{n^{O(1/d)}}" folklore proof lecture notes`; `log-depth formula to constant depth circuit "exp(n^{O(1/d)})" simulation tight parity Håstad depth reduction`; and run 1's query 1 (Section 5a). Whether depth counts negations, and the basis of the fan-in-2 circuit: not stated in any of them, except FPS for proofs |
| S-D (b): $f\in\mathsf P$ needing depth-$d$ size $\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ is outside $\mathsf{NC}^1/\mathrm{poly}$ | (1) GW13 `R3` (Nov 2015; authors' revision, unrefereed), Corollary A.2 and the paragraph after it, printed p. 30 (image): it suffices that "for every $c$ there exists a $d$ such that for sufficiently large $n$ it holds that $L_d(n)>\exp(n^{c/d})$", conclusion "$\mathcal C$ is not contained in $\mathcal{NL}$"; the appendix names $\mathcal C=\mathcal P$ ("On separating $\mathcal{NL}$ from $\mathcal P$"). The earlier versions (Mar 2013 to Jul 2014, ECCC Rev. 1 among them) print the converse inclusion, "$\mathcal{NL}$ is not contained in $\mathcal C$"; the Sept 2019 revision omits the appendix and points to the 2013 report (Section 3.0b). (2) Vio17 §4 map 2 (column copy pp. 3-4; = Vio13 §2, unrefereed): Challenge (4.1), one $\epsilon>0$ with $2^{n^\epsilon}$ for every $d$, for an $\mathsf{NP}$ function; arrows to (4.5) poly-size branching programs and (4.6) $\mathsf{NC}^1$. (3) Vio19 slide 23 (slides): $2^{n^{\Omega(1/d)}}$ known; "Folklore: $NC^1$ has circuits of size $2^{n^{O(1/d)}}$"; "⇒ 80's bounds are best without proving major (false?) results". The May 2021 slides, slide 19 (slides; run 3), read instead "Logarithmic space (L) has circuits of size $2^{n^{O(1/d)}}$" and "⇒ 80's bounds are best without proving major result ($P\neq L$)". (4) FPS p. A:2 (proof complexity): "a $2^{n^{\omega(1/d)}}$ proof size lower bound ... in depth $d$ Frege would translate to a superpolynomial proof size lower bound for Frege". (5) Te20 Thms 2 and 4 (pp. 3-4; exposition, unrefereed): $2^{\Omega(n^{4/(d-1)})}$, $d\ge6$, against fan-in-two depth $2\log n$; parametrized $2^{O(2^{2d_0(n)/(d-1)})}$ against depth $d_0(n)$. (6) Vi09 p. 6: "$\epsilon\gg1/d$" separates $\mathsf{NP}$ from $\mathsf{NL}$. (7) OS18 ECCC p. 22, proof of Corollary 29 (image, run 3): "by Lemma 14, if NP $\subseteq$ NC$^1$ then for every language $L\in$ NP and $\varepsilon>0$ there exists $d\in\mathbb N$ such that $L$ can be computed by depth-$d$ circuits of size at most $O(2^{n^\varepsilon})$". (8) Also: OS18 Thm 18 (M-04 OS-5), M-06 row E, AK10 p. 14:4 ($\mathsf{TC}^0$), IMP11 p. 15 (satisfiability), LSTU26 p. 3 (unrefereed; conditional barrier at $2^{n^{c/(d-1)}}$), Ly22 p. 2 (PRGs, as the paper reports) | GW13 (`R3`): conclusion $\mathcal C\not\subseteq\mathsf{NL}$, about $\mathsf{NL}$ (uniform), not $\mathsf{NC}^1/\mathrm{poly}$; stated for any class $\mathcal C$, applied by the source to $\mathcal C=\mathsf P$, the seed's class; condition "for every $c$ some $d$", which for $L_d=\exp(n^{\varepsilon_d})$ is $\sup_d d\varepsilon_d=\infty$, implied by $d\varepsilon_d\to\infty$ and weaker (scout's arithmetic); informal, unnumbered; unrefereed, and its versions disagree on the inclusion. Scout's reading (run 3): run 2 gave the reversed form as the nearest statement; the corrected form still bears on the row, in the seed's direction, with $\mathsf{NL}$ in place of $\mathsf{NC}^1/\mathrm{poly}$. The next nearest in a paper with $\mathsf{NC}^1$ in the conclusion are Vio17 and OS18 p. 22. Vio17/Vio13: hypothesis one $\epsilon$ for all $d$, which implies $d\varepsilon_d\to\infty$ and is not implied by it (scout's reading); $f\in\mathsf{NP}$; conclusion via branching programs to $\mathsf{NC}^1$ ("$O(\log n)$-depth circuit"); size in edges; no proof of the arrow (4.1)$\to$(4.5). OS18 p. 22: the same one-$\epsilon$ hypothesis, for a language of $\mathsf{NP}$, contrapositive form, inside a proof, unnumbered; size $O(2^{n^\varepsilon})$, unit as in OS18 Lemma 14 (gates); not nearer than Vio17 (scout's reading). Vio19: slides; the threshold is implicit (beyond $O(1/d)$); no class for $f$, no constants; the 2021 slides name $\mathsf L$ and $\mathsf P\neq\mathsf L$, not $NC^1$. FPS: Frege proofs, not circuits; its "$\omega(1/d)$" has the shape of $d\varepsilon_d\to\infty$ (scout's reading). Te20: one fixed $d$ and fixed $d_0$, any $f$. Vi09: $\mathsf{NL}$, informal. The seed's statement with $f\in\mathsf P$, every $d$, $d\varepsilon_d\to\infty$ and the conclusion $f\notin\mathsf{NC}^1/\mathrm{poly}$, in these words: no source found after a search under: `"NC^1" "AC^0" lower bound "2^{n^{\omega(1/d)}}" explicit function implies NC1 lower bound`; `depth-d AC0 lower bound exp(n^{epsilon_d}) with d epsilon_d tending to infinity implies function not in NC1`; `"just beyond" known AC0 lower bounds "2^{n^{O(1/d)}}" NC1 simulation consequences "better than Håstad"`; and run 1's query 4 (Section 5a) |
| S-D (c): best proved $\varepsilon_d=1/(d-1)$, Håstad 1986 | Hå86 Theorem 1 (KTH copy p. 10) and HåT Theorem 5.1 (p. 35): no depth-$k$ parity circuits of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$; upper bound $n2^{n^{1/(k-1)}}$; gates, negations at the inputs. We87 THEOREM 3.1 (Ch. 11, p. 325) restates it for $\Sigma_k$, $\Pi_k$-circuits, credited "Håstad (86)". Later: CLMZ26 Rev. 1 Thms 1.1-1.2 and LZ26 v1 Thm 1.1 (unrefereed; CLMZ26 merges LZ26): $2^{\Omega((n\log n)^{1/(d-1)})}$ for explicit functions in $\mathsf P$, $d\ge3$ | The printed theorem is for parity, with the constant $(1/10)^{k/(k-1)}$ and the range $n>n_0^k$; the seed gives only the exponent. Hå86 as read is the KTH copy of the later text (Adv. Comput. Res. 1989, as CLMZ26 reports), not the STOC 1986 text, which was not opened. Credits differ by source: STOC 1986 (LSTU26 [25]), "Håstad (86)" (We87), [Hås87] the book (Vi09, Te20, Vio13/Vio17), [Håstad 1987] (FPS), [Håstad 1988] (AK10), Håstad (1989) (CLMZ26, LZ26, Ly22), and Adv. Comput. Res. 5, 1989, "Extended abstract in 18th STOC, 1986" (GW13 [8] in Rev. 1 and `R3`, [12] in `R4`; with Yao 1985, Razborov 1987, Smolensky 1987). AK10 p. 14:4 prints $2^{\omega(n^{1/(d-1)})}$, FPS p. A:5 prints $\exp(n^{1/d})$ for $\mathrm{AC}^0_d$, Vio19 slide 23 prints $2^{n^{\Omega(1/d)}}$. The 2026 preprints print bounds above $2^{O(n^{1/(d-1)})}$ for explicit functions; the exponent of $n$ is $1/(d-1)+o(1)$ (scout's arithmetic). Whether the seed's "best proved exponent" stands in the sense the seed intends: for the builder. Searches: Section 5a, S-D (c) |
| S-pad, the inequality $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$ | CJW19 p. 1248, proof of the converse of Theorem I.1 by padding: $L'_\beta=\{x10^{(\lvert x\rvert^{1/\beta}-\lvert x\rvert-1)}:x\in L_\beta\}$. OS18 §1.3 footnote 5 names "a padding argument" without details | CJW19 transfers a lower bound (no $n^{2/\beta}$-size circuits for $L_\beta$ gives no $n^2$-size circuits for $L'_\beta$); it prints no upper bound of the seed's form, no additive $N$, and no formula-leaf measure; its classes are $\mathsf{NP}$ (or $\mathcal C$), not $\mathsf P$; $C=1/\beta$ (scout's arithmetic). OS18 prints no inequality. The seed's inequality: no source found after a search under: `padding argument formula size L(f) padded function N + L(f, N^{1/C}) lower bound n^{1+epsilon} for padded problem equivalent superpolynomial`; run 1's queries 6, 8 and 9 (Section 5a) |
| S-pad, the reading "a bound $N^{1+\varepsilon}$ for every $C$ is a superpolynomial bound in disguise ... a restatement, not an amplification ... a compression that the weak model can compute" | (1) OS18 §1.3 with footnote 5 (pp. 11-12): for artificial explicit problems not in $\mathsf P$, "under plausible hardness assumptions" (footnote 5: "This can be shown, for instance, using a padding argument and assuming ETH"), a $(1+\varepsilon)n$ circuit lower bound implies $\mathsf{NP}\not\subseteq\mathsf{SIZE}[2^{n^{o(1)}}]$; "Unfortunately, this does not offer a better approach to lower bounds." (2) CJW19 Theorem I.1 with "Moreover, the converse of each item above also holds" (p. 1248; M-05 §10 at p. 1242): for $2^{n^\beta}$-sparse languages, $n^{1+\varepsilon}$-type lower bounds for all $\beta$ and $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$ are equivalent, one direction by magnification, the other by padding. (3) AM25 §1.4 (unrefereed): "the core of magnification is compression". (4) Related in shape: AK10 as M-03 reports, by self-reduction | OS18 is in the seed's direction (a weak bound on a padded problem gives a strong bound) and states the seed's moral in its own words, by this scout's reading; but the problems are not in $\mathsf P$, a hardness assumption is made (ETH in the footnote's instance), the model is circuits of size $(1+\varepsilon)n$, and the conclusion is about $\mathsf{NP}$ against size $2^{n^{o(1)}}$. CJW19's padding direction goes from a high polynomial bound to $n^{1+\varepsilon}$, the opposite of the seed's reading, for sparse languages in $\mathcal C$. AM25 states the compression view of magnification, not a comparison with padding. The words "in disguise", and the observation for padded languages of $\mathsf P$ with $L(\cdot)$: no source found after a search under: `hardness magnification padding "restatement" superlinear lower bound padded language superpolynomial "in disguise"`; `"padding" "(1+\varepsilon)n" circuit lower bound implies superpolynomial lower bound ETH artificial problem magnification "does not offer a better approach"`; run 1's queries 6 and 9 (Section 5a). The search engine did not return OS18 for the second of these; OS18 was found by reading |

## 5a. Search log, word for word

**Run 1.** Web searches (a general search engine), 9 Dec 2026, in order:

1. `NC^1 circuits depth d AC^0 size 2^{n^{O(1/d)}} depth reduction log depth constant depth subexponential` (S-D (a), (c))
2. `Håstad thesis "Computational limitations of small-depth circuits" pdf` (S-D (c); locates a known work)
3. `Allender Hellerstein McCabe Pitassi Saks "Minimizing DNF formulas and AC0 circuits given a truth table" ECCC` (S-D (a); locates OS18's citation)
4. `lower bound "2^{n^{\omega(1/d)}}" depth-d AC0 circuits would imply NC1 lower bound explicit function` (S-D (b), (c))
5. `arXiv 2610.27127 Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness` (S-D (c); identifies a hit of search 1)
6. `padding argument formula size lower bound n^{1+epsilon} padded language superpolynomial "padding" hardness magnification trivial` (S-pad)
7. `Roei Tell "On implications of better sub-exponential lower bounds for AC0" pdf exposition` (S-D (b); locates a hit of search 4)
8. `"padded" language lower bound "n^{1+\epsilon}" equivalent superpolynomial lower bound original language formula size translation argument` (S-pad)
9. `hardness magnification versus padding "padding argument" sparse language n^{1+eps} lower bound equivalent NP not in P/poly` (S-pad)
10. `Viola "On the power of small-depth computation" pdf ccs.neu.edu` (locates a source cited by GKW and CLMZ26)

**Run 2.** Web searches (a general search engine), 9 Dec 2026, in order:

- R2-1. `"NC^1" "AC^0" lower bound "2^{n^{\omega(1/d)}}" explicit function implies NC1 lower bound` (S-D (b))
- R2-2. `depth-d AC0 lower bound exp(n^{epsilon_d}) with d epsilon_d tending to infinity implies function not in NC1` (S-D (b))
- R2-3. `"just beyond" known AC0 lower bounds "2^{n^{O(1/d)}}" NC1 simulation consequences "better than Håstad"` (S-D (b); its results included FPS, opened)
- R2-4. `padding argument formula size L(f) padded function N + L(f, N^{1/C}) lower bound n^{1+epsilon} for padded problem equivalent superpolynomial` (S-pad, inequality)
- R2-5. `hardness magnification padding "restatement" superlinear lower bound padded language superpolynomial "in disguise"` (S-pad, reading; its results included AM25)
- R2-6. `"padding" "(1+\varepsilon)n" circuit lower bound implies superpolynomial lower bound ETH artificial problem magnification "does not offer a better approach"` (S-pad, reading)
- R2-7. `circuit of fan-in two depth c log n computed by unbounded fan-in circuit depth r+1 size 2^{O(n^{c/r})} divide layers into blocks DNF CNF` (S-D (a))
- R2-8. `"NC1" "can be simulated by" "depth-d" AC0 circuits "subexponential size" "2^{n^{O(1/d)}}" folklore proof lecture notes` (S-D (a))
- R2-9. `log-depth formula to constant depth circuit "exp(n^{O(1/d)})" simulation tight parity Håstad depth reduction` (S-D (a), (c))
- R2-10. `Viola "Selected challenges in computational lower bounds" SIGACT News 2017 pdf` (locates [Vio17] of Te20)
- R2-11. `explicit function requires depth-d AC0 circuits of size 2^{omega(n^{1/(d-1)})} improving Håstad parity bound constant depth 2026` (S-D (c); its results included Ly22, opened)
- R2-12. `best known lower bound constant-depth circuits explicit function "n^{1/(d-1)}" beyond parity barrier depth d` (S-D (c))

Registry lookups, run 1: Crossref bibliographic queries `Minimizing disjunctive normal
form formulas and AC0 circuits given a truth table`; `Graph-theoretic arguments in
low-level complexity Valiant`; `A satisfiability algorithm for AC0 Impagliazzo Matthews
Paturi`; `Circuit depth reductions Golovnev Kulikov Williams` (no match for the ITCS
version). Run 2: Crossref bibliographic queries `Exponential lower bounds for AC0-Frege
imply superpolynomial Frege lower bounds`; `Viola Selected challenges in computational
lower bounds SIGACT News`; `Viola Challenges in computational lower bounds 2013`;
`Goldreich Wigderson On the size of depth-three Boolean circuits for computing
multilinear functions`; Crossref DOI 10.1561/0400000033. arXiv abstract pages 1311.5467,
2503.24061. ECCC landing pages TR05-126, TR13-043, TR13-119, TR22-021, TR26-261. One
ECCC probe, TR11-031, made to look for an ECCC version of FPS, resolved to another paper
(Buss, Williams); it was discarded and is not cited.

**Run 3** (version checks only; no further search for the seed's statements). Web
searches (a general search engine), 9 Dec 2026, in order:

- R3-1. `Atserias Müller "Simple general magnification of circuit lower bounds"` (AM25
  versions; found arXiv v1, v2 and slides by the second author; no refereed version)
- R3-2. `Filmus Pitassi Santhanam "Exponential lower bounds for AC0-Frege imply superpolynomial Frege lower bounds" ECCC`
  (FPS versions; found Filmus's page and the Technion record; no ECCC report)
- R3-3. `Xin Lyu "Improved Pseudorandom Generators for AC0 Circuits" CCC 2022 LIPIcs`
  (Ly22 versions; found LIPIcs, arXiv 2301.10102 and a Berkeley report)

Pages and files fetched in run 3: ECCC landing page TR13-043 (one revision listed);
Crossref DOI 10.1007/978-3-030-43662-9_6; the Springer landing page of that chapter;
DataCite DOI 10.4230/LIPIcs.CCC.2022.34; arXiv abstract pages 1311.5467, 2503.24061,
2301.10102; Viola's homepage and `papers/map.pdf`; Viola's slides of May 2021; Filmus's
publication page and `Papers/FPS.pdf`, `Papers/FPS-ICALP.pdf`; LIPIcs and arXiv PDFs of
Ly22. Refused by the host in run 3: the GW13 authors' page and its PDFs, the ECCC
downloads of TR13-043 and the ECCC landing page of TR13-119 (the hand-in says which
copies were used instead). Word searches in held texts, run 3: the five GW13 versions
for `Corollary A.2`, `Appendix A`, `folklore result regarding`, `omitted`, `Apdx`,
`correct|erratum|revision|typo`, `quite tight bounds`; Ly22 (three versions) for
`would give a non-trivial PRG`, `Appendix A`, `improving H`; FPS ICALP copy for
`translate`, `inspired by a result`, `analogous`, `Allender`, `requires AC`; AM25 (v2 and
the UPC copy) for `derandomize this construction`, `[27]`; OS18 (ECCC, FOCS
manuscript) for `elementary but careful`; Viola's 2021 slides, slides 1-30, by text dump.

Word searches in held texts. Run 1: the audited sheets for `håstad`, `hastad`, `valiant`,
`pad`, `padd`, `depth reduction`, `constant depth`, `switching`, `1/(d-1)`,
`subexponential`, `unbounded fan-in`; the held texts of OS18, OPS21, CHOPRS22, CJW19
(ECCC and FOCS), CJW20, MMW19, AK10, LW13, AM25, Murray-Williams 2017, Chen-Tell 2018 for
the pattern `[Pp]ad(d|s|\b)`; We87 for `bounded-depth`, `constant depth`, `Valiant`,
`Håstad`, `padding`. Run 2: the audited sheets M-01 to M-06 and K-03a for
`pad|håstad|hastad|valiant|barrington|folklore|nepom|viola|converse|1/\(d-1\)|n\^\{1/d|exp\(n\^|2\^\{n\^|depth reduction|constant depth|constant-depth|\\mathsf\{AC\}\^0_d|in disguise|restatement`;
LSTU26, CLMZ26, LZ26, GKW, IMP11 for
`Vio1[0-9]|Viola|challenges|NC ?1|NC_1|NC1|log-depth|logarithmic depth|folklore|Nep|Barrington`;
Vi09 for `Vio13|Nep70|NC1|NC 1|\[Val77|\[Val83|AHM|Cal08`; OS18 for
`artificial|padding|footnote|ETH`; AM25 for `compress|padd|\bpad\b|trivial|almost known`;
FPS for `theorem 1|NC1|NC 1|circuit|2\^|folklore|depth d|O\(1/d\)|analog`; GW13 for
`appendix|NC1|NC 1|NC\^1|log-depth|logarithmic depth|n\^\{?O\(1/d\)|exp\(n`; Vio19 for
`NC|folklore|pad|depth|2019|sept|magnif`; Te20 references.

Genuine queries per row (each names the statement; queries that only locate a known
title are not counted): S-D (a): run 1 no. 1; R2-7, R2-8, R2-9. S-D (b): run 1 no. 4;
R2-1, R2-2, R2-3. S-D (c): run 1 nos. 1, 4; R2-9, R2-11, R2-12. S-pad, inequality: run 1
nos. 6, 8, 9; R2-4. S-pad, reading: run 1 nos. 6, 9; R2-5, R2-6. A search reports what
it found; it does not show that a statement is absent.

## 6. For the owner: sources not opened

- Håstad, STOC 1986, pp. 6-20 (doi 10.1145/12130.12132): ACM Digital Library refused
  automated access (as the audit reports); the text read is the KTH copy of the later
  version.
- Håstad, Adv. Comput. Res. 5:143-170, 1989 (as CLMZ26 reports): no identifier, no open
  copy found.
- Håstad, MIT thesis 1986 (DSpace 1721.1/150504, a 17 MB scan, open but not opened) and
  the MIT Press book 1987 (no open copy).
- Valiant 1977, doi 10.1007/3-540-08353-7_135 (Springer): no open copy found.
- AHM08, SICOMP text (doi 10.1137/060664537) and CCC 2006 text (doi
  10.1109/CCC.2006.27).
- IMP11, SODA 2012 text (doi 10.1137/1.9781611973099.77).
- Viola 2009, FnTTCS publisher text (doi 10.1561/0400000033).
- Vio17, the ACM text (doi 10.1145/3061640.3061648); the column editor's copy was read.
- FPS, ICALP 2011 text (doi 10.1007/978-3-642-22006-7_52) and ToCT 2015 text (doi
  10.1145/2656209); the CORE copy returned HTML.
- GW13, LNCS 2020 chapter (doi 10.1007/978-3-030-43662-9_6; Springer sells it; its
  open landing page was read): whether it holds Appendix A, and which form of Corollary
  A.2, is not determined. ECCC TR13-043 as posted on 25 Mar 2013: the host refused this
  run's download; the authors' earliest version `VO` (25 Mar 2013) was read instead.
- Lyu's Berkeley report UCB/EECS-2024-212 (seen in a search display): not opened.
- van Melkebeek's survey on lower bounds for satisfiability, cited by GW13 as [16, Sec.
  3.2]: not located in this run.
- Nepomnjaščiĭ 1970 ([Nep70] in Vi09, Vio13, Vio17; [33] in AHM08; [23] in TR05-126),
  credited for the guess-and-verify simulation of $\mathsf{NL}$: not located.
- Barrington 1989 ([Bar89]): not opened.
- TR26-248 as posted before Revision 1 [Chu26]; [Ope26] = [OAI26] (as CLMZ26 and LZ26
  cite it); ECCC TR26-261 (LZ26).
- Jukna 2012, "Boolean Function Complexity": only the table of contents is held; not
  searched.
- Seen in a search display only, not opened: arXiv 2609.34029, "Optimal Shallow Circuits
  for Majority" (2026; the display says it states Håstad's bound remains the best known
  for explicit functions); lecture notes of courses (Toronto 2025 lecture 5, IISc,
  Buffalo) returned by R2-8 and R2-2.

## 7. Not verified

- Pages read from extracted text only, formulas not checked on an image: OS18 pp. 16-17
  (Theorem 18 and its proof sketch), pp. 22 and 25 (later uses of Lemma 14); OS18 FOCS
  manuscript p. 8 (footnote 4); Hå86 pp. 1-3 and 11 (Corollary, Theorem 3); HåT pp.
  14-15 (Section 2.4); Te20 pp. 1, 2, 5, 6, 7, 8, 9; Vi09 pp. 32-33 (Theorem 25) and its
  references; CLMZ26 pp. 1, 3, 11 (§1.5) and the references (Theorem 1.2, the PPSZ bound,
  the exponent of [Chu26], the merge sentence, the credit "Håstad (1989)"); LZ26 all
  statements, PDF pp. 1, 4, 5; LSTU26 p. 1 (PDF abstract) and Corollary 31; We87 p. 320
  (DEFINITION 1.1); IMP11 pp. 4 and 14; GW13 §1 p. 1 of Rev. 1 and `R3` (the `R4`
  sentence was read on an image), the GW13 reference lists, and the `R3` and `VO`
  search for a note of correction; AM25 p. 4 (v2 and the UPC copy) and its reference
  [27]; OS18 ECCC p. 6; Ly22 pp. 1-2 in all three versions and the LIPIcs reference
  list; FPS ICALP author copy; Viola's homepage copy `map.pdf` p. 1; Vio13
  arXiv p. 1 and references; Vio17 p. 1; Vio19 slides 1, 21, 22, 24; CJW19 ECCC
  TR19-118 passage; MMW19, Murray-Williams 2017 and LW13 padding sentences.
- Abstract only: Korten 2026, Kardeş-Rossman 2026, Wesonga 2026. Their statements are
  not sourced.
- "As the paper reports" (not sourced here): Ly22's statements on PRGs; CLMZ26's reports
  of [Ope26] and of Paturi, Pudlák, Saks, Zane 2005; IMP11's report of Williams' results;
  OS18 Theorem 18 as M-04 records it.
- Slides (Vio19): not a paper; nothing read only there is sourced as a theorem.
- The identification of the KTH file `largesmalldepth.pdf` with the 1989 text: from the
  file's own words; not compared. The KTH `thesis.pdf` postdates the submitted thesis
  (its Appendix, p. 78); whether it is the MIT Press text: not determined.
- AHM08: the author copy was not compared with the SICOMP text.
- Vio17: the column copy was not compared with the ACM text. Vio13: the ECCC file was
  downloaded but not compared with the arXiv file.
- FPS: the author copy read is byte-identical to Filmus's "paper" file (run
  3); it was not compared with the ToCT text. GW13: the five open versions were compared
  at Appendix A (images) and at §1 (text, `R4` on an image); not compared with the LNCS
  2020 chapter beyond its open landing page.
- GW13 copies (run 3): the authors' host refused this run's requests. The five files
  read were downloaded from `www.wisdom.weizmann.ac.il/~oded/{VO,R1,R2,R3,R4}/kk.pdf`
  at 15:23-15:24 on 9 Dec 2026 by the auditor of run 252, together with the page
  `p_kk.html`, and copied from that scratch folder. Their identity rests on their own
  p. 1 (title, authors, date) and metadata, checked by this scout; this scout did not
  fetch them.
- The bibliographic data of Håstad 1989, [Chu26], [Ope26] are as CLMZ26 reports them;
  not resolved.
- CLMZ26 and LZ26 are unrefereed preprints of Oct to Dec 2026; CLMZ26 Revision 1 merges
  LZ26. LSTU26 (Jun 2026) and AM25 (2025) are unrefereed arXiv preprints. CLMZ26 has a
  section titled "AI Methodology and Story of This Paper" (pp. 32-33; read in text only
  for the merge).
- The readings that Vio19's slide 23 and FPS's "$\omega(1/d)$" correspond to the
  seed's $d\varepsilon_d\to\infty$ are the scout's (and, for Vio19, the auditor's);
  unaudited. GW13's "for every $c$ there exists a $d$" is, by the scout's arithmetic,
  $\sup_d d\varepsilon_d=\infty$: implied by $d\varepsilon_d\to\infty$, and weaker
  (Sections 3.0b and 5); unaudited.
- GW13 Corollary A.2: the corrected form is printed only in `R3`, an authors' revision
  without a refereed counterpart that was opened; the earlier versions print the
  converse inclusion. The scout's remark that only the `R3` form follows from Theorem
  A.1 is unaudited.
