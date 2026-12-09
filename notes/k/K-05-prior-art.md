# K-05. Prior art for seed S-K' (N8) and seed N9

Scout run 1 of 8 Dec 2026. Scout run 2 of 9 Dec 2026, after the audit
`ledger/2026-12-09-K-05-auditor-1.md` (fail). Scout run 3 of 9 Dec 2026, after the audit
`ledger/2026-12-09-K-05-auditor-2.md` (fail) and the chair's ruling
`ledger/2026-12-09-K-05-chair-1.md`. Rule 2 of the rules added for expedition 2:
this note precedes the builder run of K-05. Status claimed: **sourced** for the statements
of Section 2, with the version read and the read depth per source in Section 1, except
Section 2.6 (Laplante, Lee, Szegedy): **sourced (version read: the preprint)**, arXiv v2;
the journal version was not opened, because the publisher's PDF answered with a client
challenge; it is listed for the owner (Section 7). The
tables of Sections 3 and 4 are **the scout's comparison; status derived**. Section 5.1 and
Section 5.2 list statements of sources only; Section 5.3 holds the scout's inference,
kept apart. Everything marked "scout's remark", "scout's reading" or "scout's inference"
is my own and is unaudited. No proofs. Nothing here says whether N8 or N9 is correct;
that is the builder's run. The defect-by-defect records are in
`ledger/2026-12-09-K-05-scout-2.md` (run 2) and `ledger/2026-12-09-K-05-scout-3.md` (run 3).

Audited sheets used as given, all at the repository root: `notes/m/M-01-allender-koucky-2010.md`
(M-01), `notes/m/M-06-chen-et-al-2022-locality.md` (M-06),
`notes/k/K-03a-composition-table-part-1.md` (K-03a), `notes/k/K-04-prior-art.md`
(K-04-prior-art), K-02. Unaudited notes used, and marked so at each use:
`notes/k/K-03b-composition-table-part-2.md` in the worktree (K-03b, in audit),
`notes/k/K-04-composition-form.md` (the K-04 builder note; status derived). Where a
passage of an audited sheet is used for a row, I reopened its source and read the
statement myself in run 2; Section 1 says which.

Letters. N8 and N9 as in `e2/STATE.md`: $h$ on $m$ bits, $k$ levels, $N$ the input length
of $T_{m,k}$ (K-04 builder note, Sections 1.3 to 1.5: $n(m,k)=k2^m+m^k$, $H(t)$, $H'(t)$).
$f\diamond g$ outer first. $L$ formula size in leaves, $D$ depth, as in `e2/STATE.md`. A
source's own letters are kept inside its statement and said where they clash.

## 0. The search

Names under which each statement was searched.

- N8 (oracle gates with a depth charge): (a) circuits whose gates compute arbitrary
  functions of bounded or medium fan-in; (b) local computation, local oracles, the
  locality barrier, localizability; (c) oracle gates charged by their fan-in in depth:
  relativized $\mathsf{NC}^1$, $\mathsf{NC}^1$ reducibility, $\mathsf{NC}^k$ reducibility;
  (d) Karchmer, Wigderson games and top-down lower bounds with oracle gates; (e) run 2:
  downward self-reducibility, pure reductions, self-reduction by a tree of oracle gates.
- N9 (what the proved bounds charge for): (a) the proof of the cubic bound for Andreev's
  function (restriction, shrinkage, counting); (b) adversary bounds for formula size and
  their behaviour under composition, run 2 also: the general (negative-weight) adversary
  bound; (c) composition with a random inner function, two random levels; (d)
  compositions with majority or parity, iterated compositions; (e) limits of formal
  complexity measures, the certificate complexity barrier.

Queries to a general web search engine, word for word. Run 1, 8 Dec 2026:

- S1. `"circuits with medium fan-in" Hrubeš Rao arbitrary gates fan-in k lower bound`
- S2. `"Circuits and local computation" Yao 1989 STOC pdf`
- S3. `depth lower bound circuits with oracle gates of small fan-in "depth" charge locality barrier Karchmer-Wigderson formula depth`
- S4. `Karchmer-Wigderson game "oracle gates" OR "local oracles" depth lower bound formula depth arbitrary functions of fan-in log n each counted depth`
- S5. `NC1 reducibility oracle gate fan-in m "depth" counted "log m" Cook 1985 "A taxonomy of problems with fast parallel algorithms" Wilson relativized circuit`
- S6. `adversary bound composition formula size lower bound Laplante Lee Szegedy "composition" ADV(f∘g) = ADV(f) ADV(g) quadratic barrier formula size`
- S7. `KRW conjecture composition "random inner function" OR "inner function is random" depth formula lower bound proved two levels random functions`
- S8. `Gál Tal Trejo Nuñez "Cubic formula size lower bounds based on compositions with majority" ECCC`
- S9. `Andreev function cubic lower bound proof random restriction shrinkage what the proof uses "hard function" counting "one level" composition limits of shrinkage n^3 barrier formula size`
- S10. `"On convex complexity measures" Hrubeš Jukna Kulikov Pudlák formula size quadratic limit submodular measures`

Run 2, 9 Dec 2026:

- T1. `Laplante Lee Szegedy "The quantum adversary method and classical formula size lower bounds" pdf`
- T2. `"NC1 reducibility" oracle gate depth "log" fan-in Wilson "Decomposability of NC and AC" composition of oracle gates depth`
- T3. `circuit with gates computing a fixed Boolean function h of fan-in m each charged depth log m iterated composition h^k depth lower bound`
- T4. `KRW conjecture "locality barrier" OR "local oracles" formula depth lower bounds composition oracle gates small fan-in`
- T5. `composition of two random functions formula depth lower bound KRW "random functions" both outer and inner random proved`
- T6. `"general adversary bound" formula size lower bound composition limitation quadratic "formula size" Reichardt ADV± composed function f∘g`
- T7. `Andreev function cubic lower bound "hard function" on log n bits replaced by oracle gate formula size n^2 localization shrinkage what the proof charges`
- T8. `"downward self-reducible" "pure reduction" oracle gates depth tree of oracle gates composition hard function depth lower bound`
- T9. `"self-reducibility" oracle gates "logarithm of its fan-in" depth NC1 Turing reduction composition`
- T10. `"two random levels" OR "one random level" formula depth KRW composition random function Andreev cubic lower bound`
- T11. `adversary bound limitation formula size composition "certificate complexity barrier" general adversary bound per level gain iterated composition formula lower bound`

Also, run 1: Crossref (`query.bibliographic` with the titles of Section 1; `works/<doi>`);
doi.org content negotiation for the LIPIcs DOIs; the arXiv API and abstract pages; the
reference lists and related-work paragraphs of every source opened. Earlier searches
recorded in K-04-prior-art (Q13, Q14, Q15) and in the second K-04 audit (its queries 1 and
3) are not repeated. Run 2: Crossref `works/<doi>` for 10.1007/s00037-006-0212-7 and
`query.bibliographic` for the titles of Laplante and others, of Høyer, Lee, Špalek 2007, of
Lee and others 2011 and of Wilson 1990; OpenAlex and Unpaywall for
10.1007/s00037-006-0212-7, 10.1007/s00037-015-0113-8 and the title of Gál, Tal, Trejo
Nuñez; Semantic Scholar for 10.1007/s00037-006-0212-7; arXiv abstract pages for
quant-ph/0611054, 1011.3020 and 2410.10189 (the arXiv API answered 429). In the
repository: the audited sheets named above, read for every passage that bears on a row
(list in the hand-in), and the text layers of the files of Section 1.

What the queries turned up, and what was done:

- Opened in full text, run 1 (Section 1): Pich 2024; Chen and others 2022; Aehlig, Cook,
  Nguyen; Hrubeš, Rao; Kardeş, Rossman; Laplante, Lee, Szegedy; Høyer, Lee, Špalek
  2005/06; Gál, Tal, Trejo Nuñez; Chukhin, Kulikov, Mihajlin.
- Opened in full text, run 2: Allender, Koucký 2010, published text (owner's copy, already
  in `sources/pdf/`); Tal 2014, revision 1 (in `sources/pdf/`); Edmonds, Impagliazzo,
  Rudich, Sgall, author copy (in `sources/pdf/`); Høyer, Lee, Špalek 2007 (T6, T11; saved);
  Lee, Mittal, Reichardt, Špalek, Szegedy 2011 (named by the audit; saved); Filmus, Meir,
  Tal, Theory of Computing 2023 and arXiv v3 (in `sources/pdf/`).
- Not opened, for the owner (Section 7): Yao 1989; Cook 1985; Wilson 1985; Wilson 1990
  (run 2: doi 10.1137/0219024, resolved); the journal version of Laplante and others (run
  2: open by the registry records, but the publisher's PDF answered with a client
  challenge); the journal version of Aehlig, Cook, Nguyen.
- Seen in search displays only, not opened, not used as sources: Grewal, Kumar, arXiv
  2408.16406; Kumar, CCC 2023; Krajíček, Oliveira, arXiv 1704.06241; Atserias, Müller,
  arXiv 2503.24061; Lecomte, Ramakrishnan, Tan, arXiv 2205.02374; Hrubeš, Jukna, Kulikov,
  Pudlák, TCS 411 (2010); run 2: Reichardt, arXiv 0904.2759 and ECCC TR10-075 (named in T6
  and T11 displays for the exact composition of the general adversary bound); Li, Shirley,
  arXiv 2104.06380 (survey); Ogihara, Regan, Toda (T9); a CWI repository record of
  Laplante and others (ir.cwi.nl/pub/16394; see Section 1).

## 1. Identification, versions, read depth

Every identifier below was resolved at Crossref, at doi.org (LIPIcs) or at arXiv. Title,
first author and year match unless said. A difference between versions is reported only
where I saw the passage in both files; otherwise "not determined".

| Source | Versions found (identifier; date; open copy; opened) | Version read; latest open? | Differences seen | Read depth |
| --- | --- | --- | --- | --- |
| **Pich**, "Localizability of the approximation method" | arXiv 2212.09285 v1, 19 Dec 2022, the only arXiv version; open; opened. Journal: comput. complex. 33 (2024), article 12, doi **10.1007/s00037-024-00257-0** (Crossref), online 5 Sep 2024; open (CC BY; Oxford repository copy in `sources/pdf/`); opened. File metadata (run 2): Creator Springer; CreationDate and ModDate 5 Sep 2024; `/doi`, `crossmark:DOI` and `prism:doi` all 10.1007/s00037-024-00257-0. So the file is the Springer version of record, and the doi printed on its p. 1, 10.1007/s00037-024-00255-2 (page image; Crossref resolves it to Kluge, "Combinatorial refinement on circulant graphs", article 9), is a misprint on the page (scout's reading of the metadata). "Manuscript received 11 December 2023" (p. 41). Author copy at `users.ox.ac.uk/~coml0742/papers/approxj.pdf`: not opened | Journal, the latest open version | v1 against journal (text layers): v1 Thm 1 and Thm 5 = journal Thm 1.1 and Thm 3.13, same content; "noncommutative" oracles in v1, "asymmetric" in the journal. The related-work sentence on Hrubeš and Rao (journal p. 8) is not in v1 Sect. 1.2. Other differences: not determined | Sections: pp. 1 to 12 (abstract, Sect. 1, Sect. 2 to Def. 2.1), Thm 3.7 (p. 20), Def. 3.9 to Thm 3.13 with its remark and footnote 9 (pp. 24 to 28), acknowledgements (p. 39). Pp. 1 and 28 on page images; the rest text layer |
| **Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam**, "Beyond natural proofs: hardness magnification and locality" | As M-06, Section 0.1 (audited): J. ACM 69 (4), article 25, doi 10.1145/3538391; version of record open on DSpace@MIT | Version of record, the latest open version | As M-06 | Pages: 25:9 to 25:10, 25:28 to 25:29, 25:32 to 25:34, 25:35 to 25:36. Page images: 25:10 (run 2), 25:32, 25:34; the rest text layer |
| **Allender, Koucký**, "Amplifying lower bounds by means of self-reducibility" (run 2) | As M-01, Section 0 (audited): ECCC TR08-038 original (4 Apr 2008), revision 1 (2 Dec 2008), revision 2 (26 Oct 2009); IM AS CR preprint 127 (May 2008); CCC 2008, doi 10.1109/CCC.2008.11 (no open copy); J. ACM 57 (3), article 14, March 2010, doi 10.1145/1706591.1706594; author copy J-a (Rutgers). M-01 read J-a; J was then not open. Run 2: J itself, the owner's copy `Allender-Koucky-2010-...-JACM-57-3-published-owner-copy.pdf`, footer "Journal of the ACM, Vol. 57, No. 3, Article 14, Publication date: March 2010"; opened | J, the published version (owner's copy; no open copy of J is known, M-01) | J against J-a, letters-only comparison of the text layers, for footnote 3 and Def. 3.2: the same words; the differences are sub- and superscript placement and the citation format. Props. 3.3 and Cor. 3.5: the same letters. Prop. 3.4: the same words, with the extraction placing subscripts elsewhere. M-01 records how E0, E1 differ from J-a (size of a reduction in gates in E0, E1; in wires in J-a) | Pages 14:5 (depth and size, text layer), 14:10 (footnote 3), 14:12 (Defs. 3.1, 3.2), 14:13 (Prop. 3.3 and proof), 14:14 (Prop. 3.4, Cor. 3.5 and proof): page images. References (Cook 1985, Wilson 1990): text layer |
| **Aehlig, Cook, Nguyen**, "Relativizing small complexity classes and their theories" | Conference: CSL 2007, LNCS, doi 10.1007/978-3-540-74915-8_29 (Crossref); not opened. arXiv 1204.5508 v1, 24 Apr 2012, the only arXiv version; open; opened. Journal: comput. complex. 25 (2016) 177 to 215, doi 10.1007/s00037-015-0113-8 (Crossref). Run 2: Unpaywall lists as open only the arXiv copy (submitted version); the audit found the same in OpenAlex. No open copy of the journal text found; not opened | arXiv v1. **The journal version is later; it has no open copy found; listed for the owner** | Not determined | Pp. 1 to 4, 9 to 10 (run 1); p. 4 reread in run 2 for the size convention. Text layer only |
| **Hrubeš, Rao**, "Circuits with medium fan-in" | ECCC TR14-020, original of 18 Feb 2014 and revision 1 of 5 Mar 2014 (dates as the audit read them on the ECCC page; in run 1 the server reset the connection; not opened by me); author copy, 17 Feb 2014, opened; CCC 2015, LIPIcs 33, pp. 381 to 391, doi 10.4230/LIPIcs.CCC.2015.381, metadata 19 May 2015, opened | LIPIcs, the latest version | Author copy against LIPIcs: the abstract differs on depth 2 (run 1). Theorems 1, 3 and Prop. 7 carry the same numbers. Other differences: not determined | LIPIcs: abstract, Sect. 1 (pp. 381 to 383), Sect. 4.1 (p. 388). Text layer only |
| **Kardeş, Rossman**, "On top-down and local lower bounds for $\mathsf{AC}^0$ circuits" | arXiv 2609.01759 v1, 1 Sep 2026, the only version; opened | arXiv v1 | n/a | Abstract and pp. 1 to 2. Not nearer (Section 2.5) |
| **Laplante, Lee, Szegedy**, "The quantum adversary method and classical formula size lower bounds" | arXiv quant-ph/0501057 v1, 12 Jan 2005; v2, 7 Jul 2005; v2 opened. Conference: CCC 2005, pp. 76 to 90, doi 10.1109/CCC.2005.29 (run 2, Crossref title search; Crossref gives no date); an author copy `irif.fr/~laplante/Papers/ccc05.pdf` appears in the display of T1; not opened. Journal: comput. complex. 15 (2) (June 2006) 163 to 196, doi 10.1007/s00037-006-0212-7 (Crossref). Run 2, open routes: Crossref licence CC BY-NC 2.0; OpenAlex and Unpaywall: "hybrid" open access, the publisher's PDF. The landing page (via a page-fetch tool) is open and shows the abstract, "Received 7 September 2005" and the issue date June 2006. The PDF URL answered a plain request with a JavaScript client challenge page, and the page-fetch tool with a cookie redirect loop. I did not go around either; a further attempt with stored cookies was refused by the permission system. **Not opened.** A CWI repository record (ir.cwi.nl/pub/16394) lists the paper as "Complexity, Wiley, pp. 76 to 90, 2005", with no file; scout's reading: that is the CCC 2005 version, mislabelled | arXiv v2. **Status: sourced (version read: the preprint).** The journal text is later, open by the registry records, and was not opened, because the publisher's PDF answered with a client challenge; listed for the owner (Section 7) | Journal abstract against v2: the abstract states that $\mathrm{sumPI}^2$ is a lower bound on formula size and that $\mathrm{maxPI}^2$ remains one, as v2 Thm 24 does (partial comparison from the landing page). Numbering and pages of the journal: not determined | v2 pages 5, 6, 8, 10, 11, 12 (run 1; pp. 6, 11, 12 page images; the audit read all six on page images); p. 9 (Sect. 5.3, Thm 30) on a page image in run 3 |
| **Høyer, Lee, Špalek 2005/06**, "Tight adversary bounds for composite functions" | arXiv quant-ph/0509067 v1, 9 Sep 2005; v2, 6 Sep 2006; v3, 11 Sep 2006; v3 opened. No conference or journal version found by a Crossref title search | arXiv v3 | Not determined | Pp. 1 to 3. Text layer only |
| **Høyer, Lee, Špalek 2007**, "Negative weights make adversaries stronger" (run 2) | arXiv quant-ph/0611054 v1, 5 Nov 2006; v2, 24 Apr 2007 (abstract page); v2 opened and saved. STOC 2007, pp. 526 to 535, doi 10.1145/1250790.1250867 (Crossref: title, Høyer, 11 Jun 2007); not opened (ACM) | arXiv v2, the latest open version | v2 against STOC: not determined (STOC not opened) | Pp. 2 to 3 (abstract, Sect. 1, Defs. 1, 2, Thms. 1, 2), 10 (Sect. 4, Thm 7), 14 to 15 (costs; Thms. 12, 13; Cor. 14), 25 (Sect. 7.2), 27 (Sect. 8): pp. 3, 10, 15, 25 on page images; pp. 2, 14, 27 text layer |
| **Lee, Mittal, Reichardt, Špalek, Szegedy**, "Quantum query complexity of state conversion" (run 2) | arXiv 1011.3020 v1, 12 Nov 2010; v2, 23 Aug 2011 (abstract page; journal reference FOCS 2011, pp. 344 to 353); v2 opened and saved. FOCS 2011, doi 10.1109/FOCS.2011.75 (Crossref: title, Lee, Oct 2011); not opened (IEEE) | arXiv v2, the latest open version | Not determined | Abstract and p. 2 (text layer); p. 5 (Def. 3.3, Thm 3.4) and p. 11 (Sect. 5, Lemmas 5.1, 5.2, Cor. 5.3): page images |
| **Filmus, Meir, Tal**, "Shrinkage under random projections, and cubic formula lower bounds for $\mathsf{AC}^0$" (run 2) | Files in `sources/pdf/` (K-03b, unaudited, lists the versions): arXiv 2012.02210 v1, v2; ITCS 2021 (doi 10.4230/LIPIcs.ITCS.2021.89, OpenAlex display); Theory of Computing 19 (7) (2023) pp. 1 to 51, doi 10.4086/toc.2023.v019a007 (Crossref: Filmus, 2023, vol. 19; Crossref holds no title), "Received February 19, 2021; Revised December 28, 2021; Published December 5, 2023"; arXiv v3, stamped 5 Dec 2024, which carries the ToC header. ToC and v3 opened in run 2; v1, v2, ITCS not opened by me | ToC and arXiv v3. v3 is later by date and carries the ToC text | Remarks 7.7 and 7.8: letters-only comparison of ToC and v3: equal up to ligatures and sub- and superscript letters. Thm 8.1: not compared | ToC p. 31 (Remarks 7.7, 7.8) and p. 33 (Thm 8.1 with proof): page images. Run 3: pp. 2, 3, 5, 36 (Sect. 1.1, 1.1.1, 1.2, Remark 8.6): page images; pp. 4, 6, 12, 14, 35 searched on the text layer |
| **Tal**, "Shrinkage of de Morgan formulae by spectral techniques" (run 2) | As K-03a, Sect. 0.2 (audited): ECCC TR14-048 original (10 Apr 2014), FOCS 2014, doi 10.1109/FOCS.2014.65 (no open copy found), ECCC revision 1 (19 Apr 2016). Lemma 7.1 is in revision 1 only among the open files (K-03a) | Revision 1, the latest open version | As K-03a: the original has no Lemma 7.1. FOCS text: not determined | Printed p. 12 (composition, Lemma 7.1, proof start): page image |
| **Edmonds, Impagliazzo, Rudich, Sgall**, "Communication complexity towards lower bounds on circuit depth" (run 2) | As K-04-prior-art, Section 1 (audited): FOCS 1991, doi 10.1109/SFCS.1991.185375 (not opened); author copy, title page "August 8, 2000", opened; journal comput. complex. 10 (2001) 210 to 246, doi 10.1007/s00037-001-8195-x (no open copy found) | Author copy, the latest open version | Not determined | P. 2: page image. P. 3: page image (run 3) |
| **Gál, Tal, Trejo Nuñez**, "Cubic formula size lower bounds based on compositions with majority" | ECCC TR18-160, original only, 12 Sep 2018 (the audit, from the ECCC page); not opened by me. ITCS 2019, LIPIcs 124, article 35, doi 10.4230/LIPIcs.ITCS.2019.35; opened. Run 2: an OpenAlex title search lists only the LIPIcs version; no journal version found | LIPIcs, the latest version found | Not determined | Pp. 35:1 to 35:3, 35:6, 35:9 to 35:10, 35:12. Page images: 35:6, 35:9, 35:10 (run 2), 35:2 (run 3) |
| **Chukhin, Kulikov, Mihajlin**, "Toward better depth lower bounds: strong composition of XOR and a random function" | arXiv 2410.10189 v1, 14 Oct 2024; v2, 13 Jan 2025; v3, 29 Jan 2025 (run 2, abstract page). STACS 2025, LIPIcs 327, doi 10.4230/LIPIcs.STACS.2025.26, published 24 Feb 2025 (K-04-prior-art, audited) | LIPIcs, the latest version | K-04-prior-art (audited) compared v3 and LIPIcs: the abstract, pp. 26:2 to 26:3 and Cor. 2 agree up to typesetting. v1, v2: not determined | Pp. 26:3 (page image), 26:6 to 26:7 and 26:9 (text layer) |

## 2. What the sources state

Statements in my words unless quoted. Numbers and pages of the version read.

### 2.1 Pich 2024 (journal)

- Model, Sect. 2 (pp. 10 to 11): a circuit is a directed acyclic graph whose vertices are
  constants, inputs, or symmetric connectives $\circ(y_1,\dots,y_m)$ of arity $m$. **Depth
  is "the number of edges on the longest path from the output to an input or to a
  constant"**; "The size of a circuit is the number of its gates" (p. 11). A formula is a
  tree over $\neg$, binary $\wedge$, $\vee$; its size is the number of leaves. Footnote 7
  (p. 20): asymmetric oracles need circuits that fix the order of inputs. Scout's reading:
  an oracle is a vertex like any other, so it adds 1 to the depth and 1 to the size, as
  an $\wedge_a$ or $\vee_a$ gate does. The source does not state the charge of an oracle
  separately.
- P. 4: "We refer to oracles with small fan-in as local oracles and to magnification
  theorems obtained by constructing oracle upper bounds as localizable magnifications."
- Theorem 3.7, item 1 (p. 20). Hypotheses: $\mathcal M$ a legitimate model of Boolean
  circuits over $\{\neg,\wedge_2,\vee_2\}$ with $\neg$ approximated by $\neg$; $f\in\mathcal
  F_n$; $\rho(f,\mathcal M)\ge s$. Conclusion: $f$ has no circuit of size $s-O(knm)$ over
  $\neg,\wedge_2,\vee_2$ with $k$ arbitrarily powerful, possibly different and asymmetric,
  oracles of arity $m$. Size only; no depth.
- Definition 3.9 (p. 24): $\rho_d(f,\mathcal M)$. Problem 3.12 (p. 27), open: is
  $\rho_d(f,\mathcal M)\le2^{n^{O(1/d)}}$ for each large $d$?
- **Theorem 3.13 (p. 28, page image).** Hypotheses: $\mathcal M$ a legitimate model of
  Boolean circuits over $\bigcup_{a\ge2}\{\neg,\wedge_a,\vee_a\}$ with $\neg$ approximated by
  $\neg$; $f\in\mathcal F_n$; $d\ge1$; $\rho_{d(2d+6)}(f,\mathcal M)\ge s$. Conclusion: $f$
  has no **depth-$d$** circuit of size $s-\mathrm{poly}(kdn(2^{m/d}+1))$ over
  $\neg,\wedge_a,\vee_a$ ($a\ge2$) with $k$ arbitrarily powerful, possibly different and
  asymmetric, oracles of arity $m$. The constants in $\mathrm{poly}$ are universal.
  Footnote 9: the same for Razborov's asymmetric $\rho$, for monotone oracles and
  negations at the bottom.
- Remark after Theorem 3.13 (p. 28, page image): a bound against $\mathrm{poly}(n2^m)$-size
  depth-$d$ circuits gives one against polynomial-size depth-$d/3$ circuits with oracles of
  arity $m$, "because we can replace such oracles by DNFs of size $2^{O(m)}$".
- Abstract (p. 1): one cannot use the approximation method to derive an extremely strong
  constant-depth circuit lower bound "and then magnify it to an $\mathsf{NC}^1$ lower
  bound for an explicit function".
- Sect. 1.2 (p. 8): Yao 1989 "observed that some concrete monotone circuit lower bounds
  such as the lower bound of Razborov (1985a) localize". Hrubeš and Rao 2015 "considered
  the model of circuits with oracle gates of restricted fan-in and showed that some known
  lower bounds such as Nechiporuk's lower bound for formulas localize." (The second
  sentence is in the journal only.)

### 2.2 Chen and others 2022 (version of record)

M-06 (audited) records Definition 11, the barrier in prose, Prop. 40, Lemma 42, Thm 53,
Thm 48, Thm 50, Prop. 64, and the p. 25:10 passage. I reread the passages below myself.

- Pp. 25:9 to 25:10 (text layer): "According to Yao, a local function is one that can be
  efficiently computed using only localized processing elements. In our terminology, this
  corresponds to circuits with oracles of small fan-in." [61] argues that Razborov's
  monotone circuit-size bound for $k$-Clique and Karchmer and Wigderson's monotone formula
  size bound for ST-CONN extend to Boolean devices with monotone oracles of bounded
  fan-in.
- **P. 25:10 (page image; run 2).** "We note, however, that not every lower-bound
  technique extends to circuits with small fan-in oracles." By [3] (Allender, Koucký)
  "(also a more recent work by Chen and Tell [14])", $\mathrm{Parity}_n$ "can be computed by
  a $\mathsf{TC}^0$ circuit of size $O(n)$ (number of wires) containing $\le n^{1-\varepsilon}$
  oracle gates of fan-in $\le n^{\varepsilon}$, provided that its depth $d=O(1/\varepsilon)$."
  It is known [28] that $\mathrm{Parity}_n\notin\mathsf{TC}^0_d[n^{1+c^{-d}}]$ for a constant
  $c>0$ (wires). Since that bound is superlinear for every $d$, "it cannot be extended to
  circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large
  enough depth $d$ that depends on $\varepsilon$." Footnote 13: whether a technique avoids
  the barrier "is relative to a particular magnification theorem". How an oracle gate
  counts in the depth $d$ here: not stated on the page.
- Prop. 40, item A3$^{\mathcal O}$ (p. 25:28). **Lemma 42 (p. 25:29, text layer):** if $C$
  is a depth-$d$ polynomial-size oracle $\mathsf{AC}^0[\oplus]$ circuit whose oracle gates on
  the $i$th level have fan-in at most $O_i$, then some $p\in\mathbb F_2[x_1,\dots,x_N]$ of
  degree $\le O(\log N)^d\cdot\prod_{i=1}^dO_i$ has $\Pr_x[p(x)\ne C(x)]<\frac14$. The proof
  sketch converts each level: gates of $\mathsf{AC}^0[\oplus]$ into probabilistic
  polynomials of degree $O(\log N)$; an oracle gate at level $i$ into its multilinear
  extension, of degree at most $O_i$.
- Sect. 5.2.1 (p. 25:35), Thm 53 (p. 25:36): $\mathsf{AC}^0_d[O_1,\dots,O_d]$, oracle gates
  on the $i$th level ("the gates whose distance from the inputs is $i$") of fan-in at
  most $O_i$. As M-06.
- **Theorem 48 (p. 25:32, page image).** (2) (D3$^{\mathcal O}$): for $0<\beta<\varepsilon<1$,
  $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^\beta}\text{-}
  \mathsf{Formula}[N^{3-\varepsilon}]$. Before the proof: "the classical $N^{3-o(1)}$-formula
  size lower bound for the Andreev's function [23, 56] localizes, even in the presence of a
  GapAND gate of bounded fan-in at the top of the formula." How oracle gates count in the
  size of such formulas: not stated in the source (M-06, Section 6).
- **Proof of item 2 (p. 25:33).** $m=N/2$; $x$ is cut into $\log m$ blocks of length
  $m/\log m$; the index is the vector of block parities; the output is $y_i$. Fix $y=w$;
  apply a random restriction "keeping exactly one variable from each block alive"; with
  probability 0.9 a $\mathsf{GapAND}_{O(N)}\text{-}\mathcal
  O_{N^\beta}\text{-}\mathsf{Formula}[N^{1-\varepsilon}\cdot\mathrm{polylog}(N)]$ formula
  computes $f_w$ on $\log m$ bits [56]. Then a count: at most
  $2^{N^{1-\varepsilon+\beta}\cdot\mathrm{polylog}(N)}$ such oracle formulas, $2^N$ choices of
  $w$, each formula 0.8-approximates only $2^{\alpha N}$ functions on $\log m$ bits
  ($\alpha<1$). The oracle $\mathcal O$ is fixed and does not depend on $w$.
- **Theorem 50 (p. 25:34, page image).** There is $L\in\mathsf E$ with
  $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all
  constants $\varepsilon>0$, but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$.
  "Therefore, this lower bound does not localize in the sense of Theorem 48."
- **Proof of Theorem 50 (p. 25:34, page image).** $m=\log N$. $f_{\mathrm{hard}}\colon
  \{0,1\}^m\to\{0,1\}$ cannot be 0.8-computed by formulas of size $N^{1-\varepsilon/2}$;
  "such a function exists by a simple counting argument". $L$ cuts $x$ into $m$ blocks of
  length $N/m$, forms $i=\mathrm{PARITY}(x_1)\circ\dots\circ\mathrm{PARITY}(x_m)$ and outputs
  $f_{\mathrm{hard}}(i)$. Lower bound: the restriction keeping one variable per block alive
  [56] leaves a formula of size $N^{1-\varepsilon}\cdot\mathrm{polylog}(N)$ for
  $f_{\mathrm{hard}}$. Upper bound: "it is easy to verify that $L\in\mathsf E$ and
  $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$". **No construction is printed,
  and how oracle gates count in the size is not stated.** Scout's reading, not stated in
  the source: $L=f_{\mathrm{hard}}\diamond\mathrm{PARITY}_{N/m}$, and the oracle formula is
  one oracle gate of fan-in $m=\log N$ over $m$ parity formulas.

### 2.3 Aehlig, Cook, Nguyen (arXiv v1)

- P. 2: "Following Cook [Coo85], the circuits accepting languages in relativized
  $\mathsf{NC}^1$ are those with logarithmic depth where the Boolean gates have bounded
  fanin and **an oracle gate of $m$ inputs contributes $\log(m)$ to the depths of its
  parents**."
- P. 4: "In [Coo85] the depth of an oracle gate with $m$ inputs is defined to be
  $\log(m)$." A circuit is an $\mathsf{NC}^k(\alpha)$-circuit if "it has polynomial size and
  the total depth of all gates along any path from the output gate to an input gate is
  $O((\log n)^k)$"; "if there is a mix of large and small oracle gates, the nested depth
  of oracle gates may not be $O((\log n)^{k-1})$". Definition 2 (p. 4) adds: nested depth
  of $\alpha$ gates $O((\log n)^{k-1})$, $\wedge,\vee$ of fan-in 2, uniform. How an oracle
  gate counts in the size: not stated in the pages read (the size bound is polynomial).
- P. 3: a uniform family with nesting depth of oracle gates at most $k$ cannot compute
  correctly the $(k+1)$-fold iterate $f(f(\dots f(0)\dots))$ for all oracle functions $f$;
  "(Clearly (2) can be computed correctly by a circuit with oracle gates having nesting
  depth $(k+1)$.)"
- **Theorem 14 (p. 10).** Let $C$ be any circuit of depth $d$ and size strictly less than
  $2^n$. If, for **every** oracle $\alpha$, $C(\alpha)$ computes the last bit of $f^\ell(0)$
  for the $f\colon\{0,1\}^n\to\{0,1\}^n$ with $\alpha^{[n]}=\alpha_f$, then $\ell\le d$. Here $d$
  is the depth of the whole circuit ("the circuit has $d$ levels", p. 9). The oracle is
  read through the bit graph of $f$, with $n+\log n$ inputs (Def. 13, p. 9). Remark after
  the proof (p. 10): the proof does not use what the non-oracle gates compute, as long as
  their value depends only on the input; it holds when subcircuits without oracle gates
  are taken as single gates. The bound on oracle nesting depth for uniform families is the
  form of p. 3 and of the corollaries; Thm 18 (p. 11) was not read.

### 2.4 Hrubeš, Rao (LIPIcs)

- Model (pp. 381 to 382): every gate has fan-in $k$ and computes an arbitrary function of
  its inputs; $C_k(f)$ is the least number of non-input gates, so every gate counts 1 in
  size. Depth is "the length of the longest path" (p. 381). No depth charge per gate is
  used in the results.
- Theorem 1 (p. 382): some $f\in\mathsf P$ has $C_{(1-\gamma)n}(f)\ge\Omega(\gamma\log^2n)$
  for every $\gamma>0$ and large $n$. Theorem 3 (p. 383): some $f\in\mathsf P$ has
  $L_k(f)=\Omega(n^2/(k\log n))$, $L_k$ the least number of leaves of a formula of fan-in at
  most $k$ (Nechiporuk's argument, extended).
- Proposition 7 (p. 388): if $f$ has a fan-in-2 circuit of linear size and logarithmic
  depth, then for every $\varepsilon>0$, $C_{n^\varepsilon}(f)<O(n\log(1/\varepsilon)/\log\log
  n)$.

### 2.5 Kardeş, Rossman (arXiv v1), not nearer

Abstract (p. 1): every depth-$d$, fan-in-$m$ circuit induces a $d$-round winning strategy
for Spoiler in their Chopping Game. P. 2: depth-$d$, fan-in-$m$ circuits "are precisely
characterized by $d$-round protocols in which each message takes at most $m$ possible
values". Their "$k$-local" games (Def. 4.1) concern Hamming balls, not oracle gates.

### 2.6 Laplante, Lee, Szegedy (arXiv v2)

Status of this section: **sourced (version read: the preprint)**, arXiv quant-ph/0501057
v2. The journal version, comput. complex. 15 (2006) 163 to 196, doi
10.1007/s00037-006-0212-7, was not opened: the publisher's PDF answered with a client
challenge, and nobody went around it (Section 1). It is listed for the owner (Section 7).
Numbers and pages below are those of the preprint. Every use of these statements in
Sections 4 and 5 carries this status.

- Lemma 14 (p. 5): if $\mathrm{sumPI}(g_j)\le a$ for all $j$ and $\mathrm{sumPI}(h)\le b$,
  then $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$. An upper bound, for sumPI only. P. 5
  introduces it: "sumPI behaves like most other complexity measures with respect to
  composition of functions".
- Lemma 16 (Ambainis) and **Corollary 17 (p. 6, page image)**:
  $\mathrm{sumPI}(f^d)=(\mathrm{sumPI}(f))^d$ for the $d$th iteration $f^d$ of any Boolean
  $f$. P. 6: what makes sumPI convenient "is that it dualizes"; maxPI is dualized only in
  part.
- **Theorem 24 (Main Theorem, p. 8):** $\mathrm{sumPI}^2(f)\le\mathrm{maxPI}^2(f)\le
  CD(R_f)\le L(f)$.
- Sect. 6.1 (p. 10): the bounds of Khrapchenko's method, Koutsoupias' method and Håstad's
  lemma are at most $s_0(f)s_1(f)$. P. 11: Schürfeld showed that Khrapchenko's method
  cannot prove bounds greater than $C_0(f)C_1(f)$.
- **Lemma 33 (p. 11, page image):** for total $f$, $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$;
  for partial $f$, $\le\min\{\sqrt{nC_0(f)},\sqrt{nC_1(f)}\}$. Corollary 34:
  $\mathrm{maxPI}(f)\le\mathrm{sumPI}^4(f)$ for total $f$.
- **Theorem 36 (p. 12, page image):** for recursive majority of three of height $h$,
  $L^\epsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\epsilon)4^h$. Lemma 35:
  $\mathrm{sumPI}=\mathrm{maxPI}=2^h$. Proposition 37: $L(f)\le s$ implies $L(f^d)\le s^d$.
  Proposition 38: $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$.
- No statement on how maxPI behaves under composition is in the pages read.
- **Sect. 5.3 (p. 9, page image; run 3).** "Determining the shrinkage exponent is important
  as Andreev [And87] defined a function $f$ whose formula size is $L(f)=n^{1+\gamma}$.
  Håstad [Hås98] shows the shrinkage exponent of Boolean formulae is 2 and thereby obtains
  an $n^3$ formula size lower bound (up to logarithmic factors)". Theorem 30 (p. 9) states
  Håstad's Lemma 4.1: $L(f)\ge\frac{\Pr[C|\Delta]^2}{\Pr[A|\Delta]\Pr[B|\Delta]}
  \left(\frac{1-p}{2p}\right)^2$, with $A$, $B$ the events that a random restriction in
  $R_p$ reduces $f$ to the constant 0, resp. 1, and $C$ that it reduces $f$ to a single
  literal; the paper proves that this lemma is a special case of sumPI (p. 9).

### 2.7 Høyer, Lee, Špalek 2005/06 (arXiv v3)

- Theorem 2 (p. 2), credited to [Amb03, LLS06]: $\mathrm{ADV}(f^d)=\mathrm{ADV}(f)^d$.
- Theorem 3 (p. 3): for $h=f\circ(g_1,\dots,g_k)$ and any cost vector $\alpha$,
  $\mathrm{ADV}_\alpha(h)=\mathrm{ADV}_\beta(f)$ with $\beta_i=\mathrm{ADV}_{\alpha^i}(g_i)$.
  Corollary 4 (p. 3): if $a\le\mathrm{ADV}(g_i)\le b$ for all $i$, then
  $a\cdot\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le b\cdot\mathrm{ADV}(f)$. The $g_i$ act on
  disjoint sets of inputs. ADV is the nonnegative adversary bound.

### 2.8 Gál, Tal, Trejo Nuñez (LIPIcs)

- P. 35:2 (page image; run 3): "Andreev [1] used random restrictions to prove an
  $\Omega(n^{2.5-o(1)})$ lower bound for a function obtained by composing parity with an
  arbitrary other function $f$ where $f$ is specified as part of the input." Also: [3, 12]
  "showed that parity in Andreev's function can be replaced with any good enough bit fixing
  extractor, and the resulting function still requires $n^3/\mathrm{polylog}(n)$ formula
  size."
- P. 35:2: "it is also known that Khrapchenko's method cannot give larger than quadratic
  lower bounds."
- **Theorem 3.1 (p. 35:6, page image):** for $b,m\in\mathbb N$ and non-constant
  $h\in\mathcal B_b$: $\mathcal L(h\circ\mathrm{Maj}_m)\ge\mathcal L(h)\cdot
  m^2/\mathrm{polylog}(b\cdot m)$. P. 35:6: the hardest functions on $b=\log n$ bits have
  formula complexity at least $\frac n{2\log\log n}$ [15]; the strategy "is standard when
  proving lower bounds for Andreev-type functions". The warm-up (p. 35:6) states the aim of
  the proof: "we wish to prove that there exists a restriction $\rho$ that leaves each
  $\mathrm{Maj}_m$ undetermined and the resulting formula shrinks by a factor of
  $\Omega(m^2/\mathrm{polylog}(bm))$".
- Theorem 3.2 (p. 35:9, page image): the same bound with $\mathrm{Maj}_m$ replaced by any
  $g_m$ that agrees with majority on the two middle slices.
- **Sect. 4.2 and Theorem 4.2 (p. 35:9, page image; proof p. 35:10, page image in run 2).**
  "Since the composed function 'Parity of Parities' is just Parity, considering iterated
  compositions in place of Parity ... did not give new functions." For $m=n/\log n=uv$,
  $u,v\ge2$, $f_u\in\mathcal G_u$, $g_v\in\mathcal G_v$: $\mathcal L(A_n^{f_u\circ g_v})\ge
  n^3/\mathrm{polylog}(n)$. The proof applies Theorem 3.1 twice, to $h$ of maximum formula
  complexity on $\log n$ bits and then to $h\circ f_u$ with $b'=b\cdot u$.
- **P. 35:10 (page image; run 2), after the proof of Thm 4.2:** "The argument extends to
  repeated iterations. As the proof shows, we lose a $\mathrm{polylog}(n)$ factor from the
  $n^3$ lower bound at each iteration." No further theorem or proof is printed for more than
  two levels.
- Sect. 5 (p. 35:12): the KRW conjecture "essentially states" $\mathcal L(h\circ g)\ge
  \Omega(\mathcal L(h)\cdot\mathcal L(g))$; it is verified for parity; their bound would
  verify it for majority if $\mathcal L(\mathrm{Maj}_n)=O(n^2)$; the best known upper bound
  is $O(n^{3.91})$.

### 2.9 Chukhin, Kulikov, Mihajlin (LIPIcs)

- **Corollary 2 (p. 26:3, page image):** with probability $1-o(1)$ over a random
  $f\colon\{0,1\}^{\log m}\to\{0,1\}$, every protocol for
  $KW_{\mathrm{XOR}_m}\circledast KW_f$ has at least $n^{3-o(1)}$ leaves, $n=m\log m$.
  Theorem 3 (p. 26:3): for every 0.49-balanced $f$ on $\log m$ bits, at least
  $n^{2-o(1)}\cdot L_{3/4}(f)$ leaves. Upper bound $3\log n$ (p. 26:3).
- P. 26:3: "it is still an open question to prove the KRW conjecture for
  $KW_{\mathrm{XOR}}\diamond KW_f$". "Many of the previous techniques work well in the regime
  where the outer function is hard and give no strong lower bounds when the outer function
  is easy". Random restrictions "do not seem to give meaningful lower bounds" for
  $KW_{\mathrm{XOR}_m}\circledast KW_f$, "as under a random restriction this composition turns
  into a XOR of a small number of variables which is easy to compute".
- P. 26:6 (text layer): by counting, a random $f\in\mathcal B_n$ has $L(f)=\Omega(2^n/\log n)$
  with probability $1-o(1)$.

### 2.10 Allender, Koucký 2010 (J, published; run 2)

- **Depth and size (p. 14:5, text layer).** "The depth of a circuit is the length of the
  longest path from an input node to an output node. The size of a circuit is the number
  of its wires". M-01, Sect. 1 (audited, J-a p. 17): the proof of Prop. 3.9 counts $O(m)$
  wires for each oracle gate for $\mathrm{BFE}_m$, so wires into oracle gates are counted.
- **Footnote 3 (p. 14:10, page image).** They do not use $\mathsf{NC}^1$-Turing
  reducibility; their definition would need modification to coincide with it "as studied
  by Cook [1985] and Wilson [1990] and others". "In defining $\mathsf{AC}^k$ reducibility,
  each oracle gate is considered to have depth 1, as in our definition, but in defining
  $\mathsf{NC}^k$ reducibility, Cook and Wilson felt that it was more in keeping with the
  flavor of bounded fan-in circuits to define the depth of an oracle gate to be the
  logarithm of its fan-in. Using their convention, an $\mathsf{NC}^0$-Turing reduction
  could have oracle gates of only bounded fan-in". Reference list: Wilson, C. 1990,
  "Decomposability of NC and AC", SIAM J. Comput. 19, 384 to 396 (Crossref: doi
  10.1137/0219024, "On the decomposability of NC and AC", April 1990).
- **Definition 3.2 (p. 14:12, page image).** Let $f\colon\{0,1\}^*\to\{0,1\}^*$; let
  $s(n),m(n)\colon\mathbb N\to\mathbb N$ with $m(n)<n$ for all $n$; let $d\ge1$ be an integer.
  $f_n$ is downward self-reducible to $f_{m(n)}$ by a pure reduction of depth $d$ and size
  $s(n)$ if there is $\{C_n\}_{n\ge1}$ such that for each $n$, $C_n$ computes $f_n$, has depth
  at most $d$ and size at most $s(n)$, and consists of fan-in-two AND and OR gates, unary
  NOT gates, and oracle gates "that compute function $f$ on inputs of size at most
  $m(n)$". P. 14:12: a pure self-reduction is an $\mathsf{NC}^0$ self-reduction whose only
  gates are oracle gates, bounded fan-in AND and OR gates and unary NOT gates.
- **Proposition 3.3 (p. 14:13, page image).** For any $0<\epsilon<1$, $\mathrm{AND}_n$ is
  downward self-reducible to $\mathrm{AND}_{n^\epsilon}$ by a Dlogtime-uniform pure reduction
  of depth $O(1/\epsilon)$ and size $O(n)$. Similarly for OR. Proof: "form a tree of depth
  $O(1/\epsilon)$ from $\mathrm{AND}_{n^\epsilon}$ gates and assign to each leaf one of the
  variables". The detailed construction takes $k$ with $2^{k-1}<1/\epsilon\le2^k$, the
  largest $\ell\ge1$ with $2^\ell\le n^{1/2^k}$, and builds the tree from
  $\mathrm{AND}_{2^\ell}$ gates, with constant-one gates for padding; for $n<4^{2^k}$ a tree of
  $\mathrm{AND}_2$ gates is used. Wires: at most $2n+\sqrt n(2+\log n)$ (p. 14:14).
- **Proposition 3.4 (p. 14:14, page image).** For any finite monoid $M$ and any
  $0<\epsilon<1$, $(W_M)_n$ is downward self-reducible to $(W_M)_{n^\epsilon}$ by a
  Dlogtime-uniform pure reduction of depth $O(1/\epsilon)$ and size $O(n)$.
- **Corollary 3.5 (p. 14:14, page image).** For any $0<\epsilon<1$, $(\text{MOD-}q)_n$ is
  downward self-reducible to $(\text{MOD-}q)_{n^\epsilon}$ by a Dlogtime-uniform pure
  reduction of depth $O(1/\epsilon)$ and size $O(n)$. The constants in $O(1/\epsilon)$ and
  $O(n)$: not stated in the source.

### 2.11 Tal 2014, revision 1 (run 2)

- **Composition and Lemma 7.1 (printed p. 12, page image).** For $f\colon\{0,1\}^n\to\{0,1\}$
  and $g\colon\{0,1\}^m\to\{0,1\}$, $(f\circ g)(x_{1,1},\dots,x_{n,m})=f(g(x_{1,1},\dots,
  x_{1,m}),\dots,g(x_{n,1},\dots,x_{n,m}))$: outer $f$, inner $g$ on disjoint blocks.
  Lemma 7.1: for any $h\colon\{0,1\}^r\to\{0,1\}$ and $f=h\circ\oplus_m$,
  $L(f)=\Theta(L(h)\cdot L(\oplus_m))=\Theta(L(h)\cdot m^2)$. The proof recalls
  $m^2\le L(\oplus_m)\le\frac98m^2$ (Fact 4.1 and Khrapchenko). Model and size measure as
  K-03a, row Ta-1: de Morgan formulae, leaves.

### 2.12 Edmonds, Impagliazzo, Rudich, Sgall, author copy (run 2)

- **P. 2 (page image).** "There are no known examples of functions where the depth of the
  composition is smaller than the sum of the depths." If all the functions are parity on
  $n$ bits, the composition of $d$ of them is parity on $n^d$ bits, whose depth "is then
  roughly $2\log n^d=d(2\log n)$, $d$ times the depth of the function being composed. This
  also shows that to gain via composition, we need to start with a function not in $NC$."
  "Proving that circuit depth is additive under composition seems extremely difficult,
  even for random functions." The depth estimate for parity is a remark; no theorem or
  proof is printed for it.
- **P. 3 (page image; run 3).** "The communication complexity of $R_f$ for a random
  function $f$ is almost the same as for the Universal Game: $k-o(k)$" (no proof on the
  page). The Universal Composition Relation "is obtained by applying this intuition in an
  analogous way to the Karchmer-Wigderson game for a composition of $d$ random functions
  $f_1,\dots,f_d$". The obvious protocol gives "an upper bound on the communication
  complexity of the game for the composition of any $d$ functions on $k$ bit inputs" of
  $kd+O(d)$.

### 2.13 Høyer, Lee, Špalek 2007 (arXiv v2; run 2)

- **Definitions 1, 2 and Theorems 1, 2 (p. 3, page image).** $\mathrm{ADV}(f)$ maximizes
  $\|\Gamma\|/\max_i\|\Gamma\circ D_i\|$ over nonnegative symmetric adversary matrices;
  $\mathrm{ADV}^\pm(f)$ drops the sign condition, so $\mathrm{ADV}^\pm(f)\ge\mathrm{ADV}(f)$.
  Theorem 2: for any function $f$,
  $Q_\epsilon(f)\ge\frac{1-2\sqrt{\epsilon(1-\epsilon)}-2\epsilon}2\mathrm{ADV}^\pm(f)$; if $f$ has
  Boolean output, $Q_\epsilon(f)\ge\frac{1-2\sqrt{\epsilon(1-\epsilon)}}2\mathrm{ADV}^\pm(f)$.
- P. 2 (text layer): the certificate complexity barrier, $\mathrm{ADV}(f)\le\sqrt{C_0(f)C_1(f)}$
  for total $f$ with Boolean output [Zha05, SS06].
- **Theorem 7 (p. 10, page image).** $L(f)\ge C^D(R_f)\ge(\mathrm{ADV}^\pm(f))^2$, where $L$
  counts the leaves of a smallest formula over AND, OR, NOT and $C^D(R_f)$ is the least size
  of a partition of $X\times Y$ into rectangles monochromatic for the Karchmer, Wigderson
  relation $R_f$. P. 10: this "implies a limitation of $\mathrm{ADV}^\pm(f)$—it is upper
  bounded by the square root of the formula size of $f$".
- **Costs (p. 14, text layer).** When all costs equal $a$, $\mathrm{ADV}^{(\pm)}_\alpha(f)$
  "reduces to $a\cdot\mathrm{ADV}^{(\pm)}(f)$".
- **Theorems 12, 13 and Corollary 14 (p. 15, page image).** Theorem 12: for any $h\colon
  S\to\{0,1\}$ of the form $h=f\circ(g_1,\dots,g_k)$, $S\subseteq\{0,1\}^n$, and any cost
  function $\alpha$, $\mathrm{ADV}_\alpha(h)=\mathrm{ADV}_\beta(f)$ with
  $\beta_i=\mathrm{ADV}_{\alpha^i}(g_i)$. Theorem 13: with $h,f,g_i$ as there,
  $\mathrm{ADV}^\pm_\alpha(h)\ge\mathrm{ADV}^\pm_\beta(f)$, $\beta_i=\mathrm{ADV}^\pm_{\alpha^i}(g_i)$.
  "We have not yet been able to show the upper bound in this theorem." Corollary 14: if
  $a\le\mathrm{ADV}(g_i)\le b$ for all $i$, then $a\cdot\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le
  b\cdot\mathrm{ADV}(f)$. The $g_i$ act on disjoint sets of input bits.
- **Sect. 7.2 (p. 25, page image at 250 dpi).** For a monotone total $g$ on six bits with
  $C_0(g)=C_1(g)=3$, so $C_0(g^d)=C_1(g^d)=3^d$: as printed, "Applying the composition
  theorem Theorem 13 we obtain $\mathrm{ADV}^\pm(g^d)\ge(C_0(g)C_1(g))^{0.549}$", and, since
  $\mathrm{ADV}(h)\le\sqrt{C_0(h)C_1(h)}$ for total $h$, "$\mathrm{ADV}^\pm(g^d)\ge
  \mathrm{ADV}(g^d)^{1.098}$". Scout's reading: the exponent $1.098=2\cdot0.549$ in the second
  sentence requires $C_0(g^d)C_1(g^d)$ in the first; the page prints $C_0(g)C_1(g)$. Either
  way, $\mathrm{ADV}^\pm$ is not bounded by the certificate barrier (section title,
  "Breaking the certificate complexity barrier").
- P. 27 (text layer): "The only limitation we are aware of is that the square of
  $\mathrm{ADV}^\pm$ is a lower bound on formula size."

### 2.14 Lee, Mittal, Reichardt, Špalek, Szegedy 2011 (arXiv v2; run 2)

- **Definition 3.3 and Theorem 3.4 (p. 5, page image).** $\mathrm{Adv}^\pm(f)$ is the SDP
  maximum of $\|\Gamma\|$ subject to $\|\Gamma\circ\Delta_j\|\le1$ for all $j$, over real
  symmetric $\Gamma$ with $\Gamma\circ F=0$. Theorem 3.4: for $f\colon\mathcal D\to E$,
  $\mathrm{Adv}^\pm(f)\le\gamma_2(J-F|\Delta)\le2(1-1/|E|)\mathrm{Adv}^\pm(f)$; the two are
  equal when $f$ has Boolean output.
- **Lemma 5.1 (p. 11, page image).** For $g\colon\mathcal C\to D$, $f\colon\mathcal D\to E$
  and $G=\{\delta_{g(x),g(y)}\}_{x,y}$: $\mathrm{Adv}^\pm(f\circ g^n)\le\mathrm{Adv}^\pm(f)\,
  \gamma_2(J-G|\Delta)$. Here $(f\circ g^n)(x)=f(g(x_1,\dots,x_m),\dots,g(x_{(n-1)m+1},\dots,
  x_{mn}))$: the same $g$ on $n$ disjoint blocks.
- P. 11: "In the case where all the functions $f$ and $g$ have boolean inputs and outputs,
  a matching lower bound to Lemma 5.1 has been shown by Høyer et al. [HLS07]."
  **Lemma 5.2 (p. 11, page image):** for $g\colon\mathcal C\to\{0,1\}$ and
  $f\colon\{0,1\}^n\to E$, $\mathrm{Adv}^\pm(f\circ g^n)\ge\mathrm{Adv}^\pm(f)\mathrm{Adv}^\pm(g)$.
- P. 2 (text layer): $\mathrm{Adv}^\pm$ of $f\circ(g,\dots,g)$ is
  $O(\mathrm{Adv}^\pm(f)\mathrm{Adv}^\pm(g))$; "Previously this was known in the boolean case
  [Rei09]".
- Scout's reading, unaudited: Lemma 5.1 with Theorem 3.4 (Boolean $g$), and Lemma 5.2,
  give $\mathrm{Adv}^\pm(f\circ g^n)=\mathrm{Adv}^\pm(f)\mathrm{Adv}^\pm(g)$ for Boolean $f,g$.
  The source states the two directions as separate lemmas.

### 2.15 Filmus, Meir, Tal (ToC 2023; runs 2 and 3)

- **Sect. 1.1 and 1.1.1 (p. 3, page image; run 3).** On the end of Sect. 1.1: "Andreev's
  idea is similar, though he manages to construct a function such that under a random
  restriction keeping only $\Theta(\log n)$ of the variables, the formula size should be at
  least $\tilde\Omega(n)$ (in expectation). This ultimately gives the nearly cubic lower
  bound." Sect. 1.1.1: the KRW conjecture holds "when either $f$ or $g$ is the AND or the
  OR function"; Håstad [23] and Tal [56] "show that the conjecture holds when the inner
  function $g$ is the Parity function and the outer function $f$ is any function. This
  gives an alternative explanation to the $n^{3-o(1)}$ lower bound for the Andreev
  function. Indeed, the Andreev function is at least as hard as the composition of a
  maximally hard function $f$ on $\log n$ bits and $g=\mathsf{Parity}_{n/\log n}$, where the
  formula size of $f$ is $\tilde\Omega(n)$ and the formula size of $\mathsf{Parity}_{n/\log n}$
  is $\Theta(n^2/\log^2n)$." Then the Andreev function has formula size at least
  $\tilde\Omega(n^3)$; "In other words, the state-of-the-art formula size lower bounds for
  explicit functions follow from a special case of the KRW conjecture — the case in which
  $g$ is the Parity function. Moreover, this special case follows from the shrinkage of
  formulas under $p$-random restrictions." Here the conjecture is the formula-size form
  $L(f\diamond g)\approx L(f)L(g)$ (p. 3); footnote 1 (p. 3): "the original KRW conjecture
  [31] concerns depth complexity rather than formula complexity". The passages are
  explanations in the introduction, with no theorem number.
- **P. 5 (page image; run 3).** Håstad's method for the case $g=$ Parity on $m$ variables:
  formulas shrink by a factor of roughly $p^2$ under $p$-random restrictions; "Choosing
  $p=1/m$ shrinks a formula for $f\diamond g$ by a factor of roughly $m^2$, which coincides
  with the formula complexity of $g$. On the other hand, on average each copy of $g$
  simplifies to a single input variable, and so $f\diamond g$ simplifies to $f$. This shows
  that $L(f\diamond g)\gtrsim L(f)\cdot L(g)$."
- ToC against arXiv v3 for the passages of pp. 3, 5 and 36: letters-only comparison of the
  text layers; equal up to ligatures and letters of formulas.

- **Remark 7.7 (p. 31, page image).** Laplante, Lee and Szegedy showed that the strong
  quantum adversary bound is a lower bound on formula complexity, "and they came up with an
  even stronger measure, $\mathsf{maxPI}^2$, that is still a lower bound on formula
  complexity, but no longer a lower bound on quantum query complexity." Høyer, Lee and
  Špalek's general adversary bound "is a lower bound both on quantum query complexity and
  (after squaring) on formula complexity". Reichardt showed that it "coincides with quantum
  query complexity (up to constant factors)".
- Remark 7.8 (p. 31, page image): $\mathrm{Adv}_s(f)\le n$ always (soft adversary).
- **Theorem 8.1 (p. 33, page image).** For non-constant $f\colon\{0,1\}^m\to\{0,1\}$ and
  $g\colon\{0,1\}^n\to\{0,1\}$: $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge
  \frac1{O(m^4)}\cdot L(f)\cdot\mathrm{Adv}_s^2(g)$. (K-03b row FMT-1, unaudited, has the
  same.)
- **Remark 8.6 (p. 36, page image; run 3).** "We note that our methods cannot prove formula
  lower bounds that are better than cubic. As explained in Remark 7.8, it holds that
  $\mathrm{Adv}_s^2(f)\le n^2$. Thus, one cannot expect to obtain a lower bound that is
  better than cubic by combining these measures with Andreev's argument."

### 2.16 Taken from the audited sheets (not reread unless said)

K-03a: Hå-1 (Håstad Thm 8.1, p. 16), Ta-2, DM-1 (Dinur, Meir Thm 1.2), GM-1, EI-1 (Edmonds
and others Thm 1.2: $CC(UCR_{d,k})\ge dk-O(d^2(k\log k)^{1/2})$), KM-1, KM-2; Section 3;
Section 4, including GMWW footnote 3 (p. 115) in both forms; Section 5.3 (seed check of
N9, first paragraph). Ta-1 was reread (Section 2.11). M-06: Sections 1.1, 1.2, 1.4, 6, and
the tables of Sections 3 and 4; Table 2B with Prop. 64 (p. 25:46: for BFE, $W_{S_5}$,
W5-STCONN and every $\beta>0$, $\Pi_n\in[O(n^{1-\beta}),n^\beta,O(1/\beta)]\text{–}
\mathsf{TC}^0[O(n)]$, "by inspection", no proof). M-01: Sections 0 and 1. K-04-prior-art:
Section 1 (versions of EIRS and of Chukhin and others), row 5 (EIRS p. 2, reread in Section
2.12).

### 2.17 How an oracle gate is charged, per source

| Source, place | Model | Size charge of an oracle gate | Depth charge of an oracle gate |
| --- | --- | --- | --- |
| Allender, Koucký, Def. 3.2, pp. 14:5, 14:12; fn. 3, p. 14:10 | fan-in-2 AND, OR, unary NOT, oracle gates for $f$ on inputs of size $\le m(n)$ | wires, those into oracle gates included (p. 14:5; M-01) | 1 ("each oracle gate is considered to have depth 1, as in our definition", fn. 3) |
| Cook 1985, Wilson 1990, as reported in Allender, Koucký fn. 3 and Aehlig, Cook, Nguyen pp. 2, 4 | $\mathsf{NC}^k$ reducibility; relativized $\mathsf{NC}^1$: bounded fan-in Boolean gates, oracle gates for a language | not stated in the pages read; the circuit has polynomial size | $\log$ of the fan-in ("$\log(m)$"); Cook and Wilson not opened, so whether rounded: not determined |
| Pich, Sect. 2, p. 11; Thm 3.13, p. 28 | depth-$d$ circuits over $\neg,\wedge_a,\vee_a$ with $k$ oracles of arity $m$ | size is the number of gates; that an oracle counts 1: scout's reading | depth counts edges; that an oracle adds 1: scout's reading |
| Chen and others, Def. 11, p. 25:13 | $[q,\ell,a]\text{–}\mathcal C$ | not stated in the source (M-06 1.1) | not stated in the source (M-06 1.1) |
| Chen and others, $\mathsf{AC}^0_d[O_1,\dots,O_d]$, Prop. 40, Lemma 42, Thm 53 | constant depth, oracle gates on levels | polynomial size; per-gate charge not stated (M-06 Sect. 6) | levels by distance from the inputs; one level per oracle gate: scout's reading (M-06 1.4) |
| Chen and others, p. 25:10 | $\mathsf{TC}^0$ circuit with oracle gates for $\mathrm{Parity}_n$; what the oracle gates compute is not stated on the page (scout's reading: parity on shorter inputs, as in Allender, Koucký Cor. 3.5) | wires ("number of wires") | not stated on the page |
| Chen and others, Thms 48, 50 | formulas with oracle gates (and a top GapAND) | not stated in the source: M-06 Sect. 6 for the class of Thm 48 (p. 25:32); for Thm 50, p. 25:34 (page image, run 2) gives no definition and no construction | no depth used |
| Chen and others, Thm 60 (M-06 Sect. 6) | oracle formulas | $\mathrm{SIZE}_t$: an oracle gate of fan-in $\beta$ multiplies the sizes below it by $\beta^{t-1}$, $t=3$ | no depth used |
| Hrubeš, Rao, pp. 381 to 382 | every gate arbitrary, fan-in $k$ | 1 per gate | none used |
| Aehlig, Cook, Nguyen, Thm 14, p. 10 | any circuit of size $<2^n$ with oracle gates | size $<2^n$ counts gates (scout's reading) | 1 level per gate (the circuit "has $d$ levels") |

## 3. Table A: N8 against what is in print

**Scout's comparison. Status: derived.** Every verdict is mine. "S", "T" name the queries
of Section 0; "K-04 search" names Q13 to Q15 of K-04-prior-art, Section 0. Charges of
oracle gates per source are in Section 2.17.

| Part of N8 | Nearest statements in print (source, number, page; model) | Oracle gate: size, depth | How they differ |
| --- | --- | --- | --- |
| A1. The model: besides fan-in-2 gates, gates computing $h$, fan-in $m$, each counted as depth $w$ | (a) Allender, Koucký, Def. 3.2, p. 14:12: circuits of depth at most $d$ and size at most $s(n)$ built from fan-in-two AND and OR gates, unary NOT gates and oracle gates "that compute function $f$ on inputs of size at most $m(n)$". (b) Allender, Koucký, fn. 3, p. 14:10: for $\mathsf{NC}^k$ reducibility, Cook [1985] and Wilson [1990] define "the depth of an oracle gate to be the logarithm of its fan-in". (c) Aehlig, Cook, Nguyen, pp. 2 and 4: relativized $\mathsf{NC}^1$ following Cook: bounded fan-in Boolean gates, "an oracle gate of $m$ inputs contributes $\log(m)$ to the depths of its parents"; polynomial size; Def. 2 bounds the nesting depth of oracle gates. (d) Pich, Sect. 2, pp. 10 to 11, Thm 3.13, p. 28: depth-$d$ circuits over $\neg,\wedge_a,\vee_a$ with oracles of arity $m$. (e) Chen and others, Def. 11, p. 25:13 (M-06 1.1); $\mathsf{AC}^0_d[O_1,\dots,O_d]$, p. 25:35. (f) Hrubeš, Rao, pp. 381 to 382: every gate an arbitrary function of fan-in $k$ | (a) wires; depth 1. (b) size not stated; depth $\log$ of the fan-in. (c) polynomial size, per-gate size not stated; depth $\log(m)$. (d) one gate (reading); depth 1 (reading). (e) Def. 11: not stated in the source; levels: one level (M-06's reading). (f) 1 per gate; no depth charge | (a) is the nearest in shape: fan-in-2 Boolean gates plus gates for one fixed function family, with depth counted. It differs from N8: the charge is 1, not $w=\lceil\log m\rceil$; the oracle is $f$ itself on every input length up to $m(n)$, not one $h$ of fan-in exactly $m$; size counts wires. (b) and (c) give N8's charge, the logarithm of the fan-in, with an oracle language in place of $h$. Cook's and Wilson's texts were not opened (Section 7), so whether the charge is $\log m$ or $\lceil\log m\rceil$ is not determined. Scout's reading, unaudited: an oracle language whose strings all have length $m$ and are exactly $h^{-1}(1)$ makes each oracle gate of fan-in $m$ an $h$-gate; with Cook's charge that is N8's model with $w=\log m$, inside a polynomial-size, $O(\log n)$-depth class. (d), (e): constant depth with unbounded fan-in AND and OR; an oracle gate costs the depth of one $\wedge_a$ gate (Pich, by his definition of depth; Chen and others, a reading). Scout's remark: that is N8's "price of an AND of $m$ bits" in a basis where such an AND has depth 1. (f) charges no depth. No source found that states N8's model with one fixed function $h$ of fan-in $m$ and charge $\lceil\log m\rceil$, after a search under: S1 to S5; T2, T3, T8, T9; K-04 search Q13 to Q15 |
| A2. $h^{\diamond k}$ has depth $kw$ in that model; with $w=\lceil\log m\rceil$ this is $\log(m^k)\le\log N$ | (a) Allender, Koucký, Prop. 3.3, p. 14:13: for any $0<\epsilon<1$, $\mathrm{AND}_n$ is downward self-reducible to $\mathrm{AND}_{n^\epsilon}$ by a Dlogtime-uniform pure reduction of depth $O(1/\epsilon)$ and size $O(n)$; proof: "form a tree of depth $O(1/\epsilon)$ from $\mathrm{AND}_{n^\epsilon}$ gates". The same for OR; for the word problem of any finite monoid (Prop. 3.4, p. 14:14); for MOD-$q$, so for parity (Cor. 3.5, p. 14:14). (b) Chen and others, p. 25:10, from [3] and [14]: $\mathrm{Parity}_n$ has a $\mathsf{TC}^0$ circuit of size $O(n)$ wires with $\le n^{1-\varepsilon}$ oracle gates of fan-in $\le n^\varepsilon$ at depth $d=O(1/\varepsilon)$. M-06 Table 2B: Prop. 64, p. 25:46, the same form for BFE, $W_{S_5}$, W5-STCONN, adaptivity $O(1/\beta)$, "by inspection", no proof. (c) Aehlig, Cook, Nguyen, p. 3: the $(k+1)$-fold iterate $f(f(\dots f(0)\dots))$ is computed "by a circuit with oracle gates having nesting depth $(k+1)$". (d) Chen and others, Thm 50, p. 25:34: the composed $L$ is in $\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$; no construction printed. (e) The inequality $m^k\le N$: K-04 builder note, Sect. 1.3 (derived, not a source) | (a) wires; depth 1. (b) wires; depth per oracle gate not stated on p. 25:10. (c) nesting depth counted. (d) not stated in the source | (a) is the statement of A2 for $h=\mathrm{AND}_{n^\epsilon}$ (also OR, $W_M$, MOD-$q$), with $w=1$ and $k=O(1/\epsilon)$ levels: depth $O(1/\epsilon)$, that is $k\cdot w$ up to a constant the source does not state. It differs: $h$ is an easy function (AND, a monoid word problem, MOD-$q$), not a hardest one; the charge is 1, not $\lceil\log m\rceil$; it is an upper bound inside a self-reduction, with gates of fan-in at most $n^\epsilon$ (the construction uses $\mathrm{AND}_{2^\ell}$, $2^\ell\le n^{1/2^k}$, and constant-one padding gates), not a statement on $D(h^{\diamond k})$. Scout's remark, unaudited: with the charge of fn. 3 (logarithm of the fan-in), the AND tree of Prop. 3.3 has depth $O(1/\epsilon)\cdot\epsilon\log n=O(\log n)$, which is A2's arithmetic for $h=\mathrm{AND}$; the source does not state this. (b) is parity, constant depth with majority gates, and does not state the oracle gate's depth. (c) iterates in sequence, not the tree composition, and counts nesting depth. (d) one level, size, no depth. No source found that states the depth $k\lceil\log m\rceil$ of $h^{\diamond k}$ for a general or hardest $h$ with the charge $\lceil\log m\rceil$, after a search under: S3 to S5; T2, T3, T8, T9 |
| A3. Under $H(t)$ with $t(m)/\log m\to\infty$: inside an iterated composition a hardest function of $m$ bits "cannot be had at the price of an AND of $m$ bits, not even up to a constant factor" | (a) Chen and others, Thm 50 with proof, p. 25:34: $L=f_{\mathrm{hard}}$ applied to the parities of $m=\log N$ blocks; $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all $\varepsilon>0$, by a restriction that leaves a formula of size $N^{1-\varepsilon}\mathrm{polylog}(N)$ for $f_{\mathrm{hard}}$ on $\log N$ bits; but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$, "easy to verify", no construction printed. (b) Pich, remark after Thm 3.13, p. 28: an oracle of arity $m$ is replaced by a DNF of size $2^{O(m)}$, and depth $d$ becomes $d/3$. (c) EIRS p. 2 (page image): $d$ levels of parity have depth "roughly $2\log n^d=d(2\log n)$"; "to gain via composition, we need to start with a function not in $NC$" (a remark). (d) Allender, Koucký, fn. 3, p. 14:10: under the Cook and Wilson charge, an $\mathsf{NC}^0$-Turing reduction "could have oracle gates of only bounded fan-in". (e) K-02: KRW hypotheses C and D. K-04-prior-art row 4: Meir 2020 asks $\omega(\log n)$ per composition step | (a) size measure of oracle formulas: not stated in the source (p. 25:34, page image; M-06 Sect. 6 for the class of Thm 48); no depth. (b) oracle replaced by a DNF; depth factor 3. (c) no oracle. (d) depth $\log$ of fan-in | (a) treats one level and formula size, with oracle fan-in $N^{o(1)}$. Its upper bound has no printed construction, and the size of an oracle formula is not defined in the source, so what the $N^2$ charges for is not stated. Scout's reading, not stated in the source: the oracle formula is one gate for $f_{\mathrm{hard}}$ over $m$ parity formulas, and then the excess of the lower bound over $N^2$ is the cost of $f_{\mathrm{hard}}$, which the oracle gate removes. Either way the source says nothing on depth, on iterated composition, or on a comparison with an AND gate. (b) prices an oracle against unbounded fan-in AND and OR in constant depth, not against an AND of $m$ bits in fan-in 2. (c) is a remark on parity, a function in $\mathsf{NC}^1$, with $C=2$ per level in the sense of N7 claim 5; it is not a statement on hardest functions. (d) is a remark on conventions. No source found that states $H(t)$, or any hypothesis on $D(h^{\diamond k})$, as a comparison with the price of an AND of $m$ bits, after a search under: S3 to S5, S7; T3, T4, T7; K-04 search Q13, Q14 |
| A4. Consequence: a depth lower-bound method that stays valid when arbitrary gates of fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for $t(m)/\log m\to\infty$ | (a) Chen and others, Sect. 1.3, pp. 25:7 to 25:8 (M-06 1.2): methods that handle oracles of small fan-in "regardless of the function computed by these oracles" cannot prove the bounds A1 to D1, since oracle circuits for those problems exist; fn. 13, p. 25:10: relative to a magnification theorem. (b) Pich, abstract, Thm 3.13, p. 28. (c) Chen and others, Prop. 40 A3$^{\mathcal O}$ with Lemma 42, pp. 25:28 to 25:29 (degree $\le O(\log N)^d\prod_iO_i$); Thm 53, p. 25:36. (d) Chen and others, Thm 48 (2), pp. 25:32 to 25:33: the cubic shrinkage bound for Andreev's function survives oracle gates of fan-in $N^\beta$, $\beta<\varepsilon$; Thm 50, p. 25:34: a variant that does not. (e) Yao 1989 as reported by Chen and others, p. 25:9, and Pich, p. 8 (Yao not opened). (f) Hrubeš, Rao, Thm 3, p. 383 (Pich p. 8 calls it a localization). (g) Aehlig, Cook, Nguyen, Thm 14, p. 10: for every circuit of depth $d$ and size below $2^n$ that computes $f^\ell(0)$ for all oracles, $\ell\le d$. (h) **Chen and others, p. 25:10 (page image):** the wire bound $\mathrm{Parity}_n\notin\mathsf{TC}^0_d[n^{1+c^{-d}}]$ [28] "cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$", because the oracle circuits of [3, 14] (row A2 (b)) exist | (a) Formula-XOR and others: as M-06 Sect. 6; (b) gates, depth 1 (readings); (c) polynomial size, one level (reading); (d) not stated; (g) gates; whole-circuit depth; (h) wires; depth not stated on the page | The logical form of (a), (b) and (h) is the form of N8's consequence: a method that is valid in the oracle model cannot prove a bound that the oracle model beats. (h) is the nearest in kind: a depth-$d$ lower bound stated not to survive oracle gates because the oracle circuits exist. They differ: (a) and (d) concern size (formulas, Formula-XOR, MCSP, Andreev), oracle fan-in $N^\varepsilon$ or $N^\beta$, and magnification frontiers, not $H(t)$; (b), (c) and (h) concern constant depth with unbounded fan-in or majority gates and charge an oracle as one level (by definition or by reading); none charges $O(\log\log N)$ for fan-in $\log N$ in fan-in-2 depth, and none speaks of iterated composition of a hard function. (e) is monotone; whether Yao charges depth, and how: not determined (not opened). (f) is size. (g) bounds the depth of the whole circuit, for sequential iteration and all oracles; its oracle-level form is the remark after the proof and p. 3. No source found that states the consequence for depth methods and $H(t)$, after a search under: S1 to S5; T2 to T4, T8, T9; K-04 search Q13 to Q15. Scout's remark: (c), (d), (h) are depth- and composition-adjacent instances the builder may cite |
| A5. Audit line of N8: "against the formal definition of the locality barrier (M-06)" | M-06, Section 1: "There is no formal definition of 'the locality barrier'". Definition 11 (p. 25:13) defines $[q,\ell,a]\text{–}\mathcal C$ with parameters quantity, locality, adaptivity; how an oracle gate counts in the size or depth of $E_n$ is "not stated in the source" (M-06, 1.1) | not stated in the source | Scout's remark, unaudited: N8's model is not an instance of Definition 11 as printed, because Definition 11 does not state the depth of an oracle gate; N8 fixes it to $w$. The charge $\log m$ is in print elsewhere (row A1 (b), (c)). Whether N8's model can be stated as $[q,\ell,a]\text{–}\mathcal C$ with a chosen $\mathcal C$ is for the builder |

## 4. Table B: N9 against what is in print

**Scout's comparison. Status: derived.** Every verdict is mine. K-03a (audited) gives
verdicts on sentences 1 to 4 against Håstad 1998; they are cited, not redone. Statements
of Laplante and others used in this table are sourced (version read: the preprint),
Section 2.6.

| Sentence of N9 | Nearest statements in print (source, number, page; model and measure) | How they differ |
| --- | --- | --- |
| B1. "The cubic bound for Andreev's function, which is $h\diamond\oplus$, charges for one random level." | **Nearest: Filmus, Meir, Tal, ToC 2023, Sect. 1.1.1, p. 3 (page image; run 3).** The KRW conjecture (formula-size form) holds when the inner function is Parity and the outer is any function (Håstad, Tal); "This gives an alternative explanation to the $n^{3-o(1)}$ lower bound for the Andreev function": it "is at least as hard as the composition of a maximally hard function $f$ on $\log n$ bits and $g=\mathsf{Parity}_{n/\log n}$, where the formula size of $f$ is $\tilde\Omega(n)$ and the formula size of $\mathsf{Parity}_{n/\log n}$ is $\Theta(n^2/\log^2n)$"; the bounds "follow from a special case of the KRW conjecture — the case in which $g$ is the Parity function", which "follows from the shrinkage of formulas under $p$-random restrictions". End of Sect. 1.1, p. 3: under "a random restriction keeping only $\Theta(\log n)$ of the variables, the formula size should be at least $\tilde\Omega(n)$ (in expectation)". P. 5: with $p=1/m$ a formula for $f\diamond g$ shrinks by about $m^2$, "the formula complexity of $g$", while "each copy of $g$ simplifies to a single input variable, and so $f\diamond g$ simplifies to $f$". No theorem number; explanations in the introduction. Also: Gál, Tal, Trejo Nuñez, p. 35:2 (page image): Andreev's function composes parity "with an arbitrary other function $f$ where $f$ is specified as part of the input"; parity can be replaced by "any good enough bit fixing extractor" [3, 12]. Laplante and others, Sect. 5.3, p. 9 (page image; preprint): Andreev's $f$ has $L(f)=n^{1+\gamma}$, $\gamma$ the shrinkage exponent; Håstad's $\gamma=2$ gives $n^3$ up to logarithmic factors. K-03a, 5.3: Part 1.1 confirmed as a reading (Hå Sect. 8, p. 16; DM p. 18 "is exactly" $f\diamond\oplus_{n/2m}$; Ta p. 13 $A_h=h\circ\oplus_m$); "charges for one random level" not found in Håstad. Tal, Lemma 7.1, p. 12 (page image): $L(h\circ\oplus_m)=\Theta(L(h)\cdot m^2)$ for every $h$; de Morgan formulas, leaves. Gál, Tal, Trejo Nuñez, Thm 3.1, p. 35:6: $\mathcal L(h\circ\mathrm{Maj}_m)\ge\mathcal L(h)m^2/\mathrm{polylog}(bm)$, with the hardest $h$ on $\log n$ bits supplying $\mathcal L(h)\ge n/(2\log\log n)$. Chen and others, proofs of Thm 48 (2), p. 25:33, and of Thm 50, p. 25:34: the bound comes from a formula of size $N^{1-\varepsilon}\mathrm{polylog}(N)$ for the hard function on $\log N$ bits and a count; Thm 50: the composed $L$ is in $\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$, no construction printed, size of oracle formulas not defined | Filmus, Meir, Tal p. 3 states the account of B1 in print: one composition step, a maximally hard outer function charged $\tilde\Omega(n)$, inner parity charged $\Theta(n^2/\log^2n)$, proved by shrinkage. It differs from B1 in three ways. (1) The outer function is "maximally hard", not "random"; the random object in the source is the restriction ($p$-random, or keeping $\Theta(\log n)$ variables), not a level. (2) It is formula size, not depth; footnote 1, p. 3, says the original KRW conjecture concerns depth. (3) It is an explanation in an introduction, with no theorem number; the theorems are Tal Lemma 7.1 and Gál, Tal, Trejo Nuñez Thm 3.1, which charge $L(h)$ for the outer function and $m^2$ for the inner parity or majority. None of the sources uses the words "one random level". Scout's reading: the "random level" of N9 corresponds to the outer $h$, which the sources call maximally hard and whose cost they obtain by counting. Scout's reading, resting on the unprinted construction of Thm 50: an oracle gate for $f_{\mathrm{hard}}$ removes that factor. No source found that names the outer level as the one random level charged, after a search under: S8, S9; T7, T10 |
| B2. "Random restrictions turn each parity block into a literal or a constant." | K-03a, 5.3 sentence 2: **corrected** there (Håstad keeps at least one live variable per group; Tal's distribution leaves one live variable per row). Tal, p. 12 (page image): "For each row ... we pick one variable uniformly, keep it alive, and fix all the rest uniformly". Chen and others, pp. 25:33, 25:34: a restriction "keeping exactly one variable from each block alive" [56]. Chukhin and others, p. 26:3. Filmus, Meir, Tal, p. 5 (page image; run 3): under $p$-random restrictions with $p=1/m$, "on average each copy of $g$ simplifies to a single input variable" | Scout's reading: under Tal's distribution each block becomes a literal and none a constant. Filmus, Meir, Tal say "on average" for $p$-random restrictions. K-03a's verdict concerns Håstad's own restriction; no verdict on the sentence is given here |
| B3. "Shrinkage bounds what is left of the formula." | K-03a, 5.3 sentence 3: **confirmed** (Håstad Thm 8.1, p. 16). Chen and others, p. 25:33: the remaining oracle formula has size $N^{1-\varepsilon}\mathrm{polylog}(N)$ with probability 0.9. Gál, Tal, Trejo Nuñez, p. 35:6, the warm-up of the proof of Thm 3.1: "we wish to prove that there exists a restriction $\rho$ that leaves each $\mathrm{Maj}_m$ undetermined and the resulting formula shrinks by a factor of $\Omega(m^2/\mathrm{polylog}(bm))$" (the aim of the proof, not a statement). Filmus, Meir, Tal, p. 5 (page image; run 3): formulas shrink by roughly $p^2$; with $p=1/m$ a formula for $f\diamond g$ shrinks by roughly $m^2$. Laplante and others, p. 9 (preprint): Håstad's shrinkage exponent 2 gives the $n^3$ bound | The sources state shrinkage of the restricted formula. Chen and others state it for formulas with oracle gates of fan-in $N^\beta$. No verdict on the sentence is given here |
| B4. "What is left must still compute a random function of about $\log N$ bits, and that costs by counting." | K-03a, 5.3 sentence 4: **corrected** (Håstad: "there is a function" of $\log n$ variables needing size $\Omega(n/\log\log n)$; not "random"). Chen and others, p. 25:33: a count over oracle formulas and the $2^N$ tables $w$; p. 25:34: $f_{\mathrm{hard}}$ exists "by a simple counting argument". Chukhin and others, p. 26:6: a random $f$ on $n$ bits has $L(f)=\Omega(2^n/\log n)$ with probability $1-o(1)$. Gál, Tal, Trejo Nuñez, p. 35:6. Filmus, Meir, Tal, p. 3 (page image; run 3): "a maximally hard function $f$ on $\log n$ bits", of formula size $\tilde\Omega(n)$ | The sources state a hard function ($f_{\mathrm{hard}}$; "maximally hard"). Chukhin and others state that a random function is hard with probability $1-o(1)$, by counting. K-03a's verdict concerns Håstad's text; no verdict on the sentence is given here |
| B5. "The analysis session knows no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ in which $g$ is a random function or a composition." | **Inner composed $g$.** (a) Tal, Lemma 7.1, p. 12 (page image): for every $h\colon\{0,1\}^r\to\{0,1\}$, $L(h\circ\oplus_m)=\Theta(L(h)\cdot m^2)$; two-sided; de Morgan formulas, leaves. With Gál, Tal, Trejo Nuñez, p. 35:9: "the composed function 'Parity of Parities' is just Parity", and EIRS p. 2: $d$ levels of parity have depth "roughly $d(2\log n)$" (a remark). (a') Filmus, Meir, Tal, p. 3 (page image; run 3): the KRW conjecture, in its formula-size form, "holds when either $f$ or $g$ is the AND or the OR function". (b) Gál, Tal, Trejo Nuñez, Thm 4.2, pp. 35:9 to 35:10: outer a hardest $h$ on $\log n$ bits, inner $f_u\circ g_v$ (majority-like), $\mathcal L\ge n^3/\mathrm{polylog}(n)$; p. 35:10: "The argument extends to repeated iterations. As the proof shows, we lose a $\mathrm{polylog}(n)$ factor from the $n^3$ lower bound at each iteration" (no theorem printed). (c) Laplante and others, Cor. 17, p. 6, and Thm 36, p. 12 (recursive majority, $L^\epsilon\ge(1-2\epsilon)4^h$). (d) Adversary composition: Høyer and others 2007, Thms 7, 13, pp. 10, 15; Lee and others 2011, Lemmas 5.1, 5.2, p. 11 (row B7). (e) K-03a, Section 4: multi-level bounds for universal relations (EI-1, KM-2). **Inner random $g$.** (f) Chukhin and others, Cor. 2, p. 26:3: outer $\mathrm{XOR}_m$, inner random $f$ on $\log m$ bits, strong composition, $n^{3-o(1)}$ protocol leaves. (g) K-03b, unaudited: Wu-4 (Wu Thm 4.2, p. 23): for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\sqrt m/n$, at least $2^{2^n}(1-2^{-2^{(1-\epsilon)n}})$ functions $f$ on $n$ bits satisfy $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$ (outer the universal relation $U_m$, deterministic communication). (h) Filmus, Meir, Tal, Thm 8.1, p. 33 (page image): every non-constant $f,g$, $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge L(f)\mathrm{Adv}_s^2(g)/O(m^4)$. Me-1 (K-03b, unaudited): strong composition only | (a) is the nearest for an inner composed $g$: a two-sided bound for every outer $h$, with inner parity, itself a composition of parities. It differs from N9's form: it is formula size, not depth; the inner function is parity, of depth about $2\log m$ (EIRS remark), so it is the regime "outer hard, inner easy"; whether parity counts as "a composition" in N9's sense is for the builder. Scout's remark, unaudited: Lemma 7.1, $D\ge\log_2L$, and the standard bound $D(\oplus_m)\le2\lceil\log m\rceil$ (not read in a source here) give $D(h\circ\oplus_m)\ge D(\oplus_m)+\log L(h)-O(1)$; for a hardest $h$ on $r$ bits, $\log L(h)\ge r-\log r-1$ by Gál, Tal, Trejo Nuñez p. 35:6 (hardest functions on $\log n$ bits have $\mathcal L\ge n/(2\log\log n)$; put $n=2^r$), a gain $\omega(\log r)$ over $D(g)$. Whether parity counts as a composition in N9's sense, and what this means for the sentence of this row (the first sentence of N9's second paragraph), is for the builder; no verdict is given here. (a') is the formula-size form of the conjecture, stated on p. 3 without a theorem number or a citation in that sentence; AND of ANDs is AND, so the same question arises as for parity (scout's remark). (b) is size, a hardest outer $h$, polylogarithmic loss per level, and more than two levels only as the p. 35:10 sentence. (c) is size for one iterated function. (d) bounds formula size through squares of adversary bounds: Thm 7 with Thm 13 gives, as a scout's reading (row B7), $L(h\diamond g)\ge(\mathrm{ADV}^\pm(h)\mathrm{ADV}^\pm(g))^2$; it measures the inner function by its adversary bound, not by $L(g)$ or $D(g)$, and says nothing on depth; Sect. 5.3 (scout's inference) limits what it can give per level to about $2\log m$. (e) are relations, not functions. (f) has outer XOR, strong composition, protocol leaves, and gains $2\log m$ over the inner $\log m$ bits (scout's remark, from the upper bound $3\log n$, p. 26:3). (g) has outer $U_m$, not a function $h$, and its conditions above. (h) measures the inner function by $\mathrm{Adv}_s^2(g)$, not by $L(g)$ or $D(g)$. No source found with an outer function $h$, an inner random $g$, and a proved depth gain $\omega(\log m)$ over $D(g)$, after a search under: S6 to S9; T5, T10; K-03a and K-03b sources. For an inner composed $g$, see (a) and the scout's remark |
| B6. "If that is right, the first open case, the atom, is two random levels." | K-03a, Section 3: Koroth, Meir, p. 48:5, name the relaxation with $g$ random, $f$ arbitrary, as sufficient and not proved, and the one with $f$ random, $g$ arbitrary, as "farther from our reach". K-03a, Section 4: GMWW footnote 3, p. 115: it would suffice to prove $D(g\diamond f)\ge\varepsilon D(g)+D(f)$ for a random outer $g$, **or** $D(g\diamond f)\ge D(g)+\varepsilon D(f)$ for a random inner $f$; stated as sufficient, not proved. Dinur, Meir, p. 50: Conj. 9.3 "might be possible to prove ... for the case where $g$ is a random function". EIRS p. 2 (page image): additivity "seems extremely difficult, even for random functions". EIRS p. 3 (page image; run 3): $R_f$ for a random $f$ on $k$ bits has communication complexity "almost the same as for the Universal Game: $k-o(k)$"; the Universal Composition Relation comes from "the Karchmer-Wigderson game for a composition of $d$ random functions $f_1,\dots,f_d$", with the upper bound $kd+O(d)$ for any $d$ functions. K-03b, Section 4 (unaudited): Meir 2025, p. 5, believes Thm 1.6 holds for a random $g$, "we did not verify it". K-04-prior-art, row 7: Cook, Mertz Conj. 6.1. K-02: KRW hypothesis D. Chukhin and others, p. 26:3: KRW for $KW_{\mathrm{XOR}}\diamond KW_f$ is "still an open question" | The sources name random-inner and random-outer relaxations, one random level each, as open or sufficient. EIRS p. 3 takes compositions of $d$ random functions as the motivating case for the Universal Composition Relation, with no statement that $d=2$ is the least open case. None names "two random levels" (random outer and random inner at once) as the least open case. No source found for that statement, after a search under: S7, S9; T5, T10; K-03a and K-03b sources |
| B7. Audit line of N9: "Say what adversary bounds for formula size give for $h\diamond g$." | **Formula-size bounds.** Laplante and others, Thm 24, p. 8: $\mathrm{sumPI}^2\le\mathrm{maxPI}^2\le CD(R_f)\le L(f)$. Høyer and others 2007, Thm 7, p. 10: $L(f)\ge C^D(R_f)\ge(\mathrm{ADV}^\pm(f))^2$. Filmus, Meir, Tal, Remark 7.7, p. 31: the general adversary bound is a lower bound on quantum query complexity "and (after squaring) on formula complexity"; $\mathrm{maxPI}^2$ is a formula bound "but no longer a lower bound on quantum query complexity". **Composition.** sumPI: Laplante and others, Lemma 14, p. 5 (upper, $\le ab$); Cor. 17, p. 6 (exact for iterates). ADV: Høyer and others 2005/06, Thms 2, 3, Cor. 4, pp. 2 to 3; Høyer and others 2007, Thm 12, Cor. 14, p. 15 (exact). $\mathrm{ADV}^\pm$: Høyer and others 2007, Thm 13, p. 15 (lower direction; "We have not yet been able to show the upper bound"), with p. 14 (equal costs $a$ give $a\cdot\mathrm{ADV}^{(\pm)}$); Lee and others 2011, Lemma 5.1 (upper, via $\gamma_2(J-G|\Delta)$), Thm 3.4 ($=\mathrm{Adv}^\pm(g)$ for Boolean output), Lemma 5.2 (lower, $g$ Boolean), pp. 5, 11. maxPI: no composition statement in the sources read. **Limits.** Laplante and others, Lemma 33, p. 11 ($\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$, total $f$); Høyer and others 2007, p. 2 ($\mathrm{ADV}\le\sqrt{C_0C_1}$) and Sect. 7.2, p. 25 ($\mathrm{ADV}^\pm$ breaks that barrier); p. 10 ($\mathrm{ADV}^\pm\le\sqrt{L}$). One worked case: Laplante and others, Thm 36, p. 12 ($4^h$ against $5^h$ from above, Prop. 38). Filmus, Meir, Tal, Thm 8.1, p. 33: soft adversary of the inner function times $L$ of the outer; Remark 8.6, p. 36 (page image; run 3): their methods "cannot prove formula lower bounds that are better than cubic", since $\mathrm{Adv}_s^2(f)\le n^2$. Laplante and others, p. 9 (preprint; page image, run 3): Håstad's Lemma 4.1 (their Thm 30) is a special case of sumPI | The sources state the pieces separately: the formula bounds (Thm 24; Thm 7), the composition laws (Lemma 14, Cor. 17; Thm 3, Cor. 4; Thm 12, Thm 13; Lemmas 5.1, 5.2), and the limits for one function. Scout's reading, not printed as one statement in the pages read: Thm 7 with Thm 13 (equal costs) gives $L(h\diamond g)\ge(\mathrm{ADV}^\pm(h)\,\mathrm{ADV}^\pm(g))^2$ for Boolean $h,g$; Thm 24 with Cor. 17 gives $L(f^d)\ge\mathrm{sumPI}(f)^{2d}$, printed only for recursive majority (Thm 36). No source found that states the bound for $h\diamond g$ with a general outer $h$, after a search under: S6; T6, T11. What these bounds can give per level is the scout's inference of Section 5.3, kept out of this column |

## 5. Lower-bound methods stated in print to compose, or not

### 5.1 Under composition $\diamond$ (statements of sources only)

Each item gives the source's bound for the measure the source names. Items from K-03b are
unaudited and marked. Items from Laplante and others are sourced (version read: the
preprint), Section 2.6.

1. **sumPI.** Laplante and others, Lemma 14, p. 5: if $\mathrm{sumPI}(g_j)\le a$ for all
   $j$ and $\mathrm{sumPI}(h)\le b$, then $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$ (an upper
   bound). Cor. 17, p. 6: $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$. Formula size: Thm 24,
   p. 8, $\mathrm{sumPI}^2(f)\le L(f)$.
2. **ADV, the nonnegative adversary bound.** Høyer and others 2005/06, Thm 2, p. 2:
   $\mathrm{ADV}(f^d)=\mathrm{ADV}(f)^d$; Thm 3, p. 3: $\mathrm{ADV}_\alpha(f\circ(g_1,\dots,
   g_k))=\mathrm{ADV}_\beta(f)$, $\beta_i=\mathrm{ADV}_{\alpha^i}(g_i)$, on disjoint inputs;
   Cor. 4, p. 3: $a\cdot\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le b\cdot\mathrm{ADV}(f)$ when
   $a\le\mathrm{ADV}(g_i)\le b$. The same as Thm 12 and Cor. 14 of Høyer and others 2007,
   p. 15. Formula size: Høyer and others 2007, p. 10, credit Laplante and others with
   $\mathrm{ADV}(f)^2\le L(f)$.
3. **$\mathrm{ADV}^\pm$, the general adversary bound.** Høyer and others 2007, Thm 13,
   p. 15: $\mathrm{ADV}^\pm_\alpha(h)\ge\mathrm{ADV}^\pm_\beta(f)$, $\beta_i=\mathrm{ADV}^\pm_{
   \alpha^i}(g_i)$, $h=f\circ(g_1,\dots,g_k)$ on disjoint inputs (lower direction only; the
   upper is "not yet" shown there). Lee and others 2011, Lemma 5.1, p. 11:
   $\mathrm{Adv}^\pm(f\circ g^n)\le\mathrm{Adv}^\pm(f)\gamma_2(J-G|\Delta)$; Thm 3.4, p. 5:
   $\mathrm{Adv}^\pm(g)\le\gamma_2(J-G|\Delta)\le2(1-1/|E|)\mathrm{Adv}^\pm(g)$, equal for
   Boolean output; Lemma 5.2, p. 11: $\mathrm{Adv}^\pm(f\circ g^n)\ge\mathrm{Adv}^\pm(f)
   \mathrm{Adv}^\pm(g)$ for $g$ with Boolean range. Formula size: Høyer and others 2007,
   Thm 7, p. 10: $(\mathrm{ADV}^\pm(f))^2\le C^D(R_f)\le L(f)$.
4. **maxPI.** Formula size: Laplante and others, Thm 24, p. 8, $\mathrm{maxPI}^2(f)\le
   L(f)$; Filmus, Meir, Tal, Remark 7.7, p. 31. No composition statement for maxPI in the
   sources read.
5. **Limits of adversary bounds for one function.** Laplante and others, Lemma 33, p. 11:
   $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$ for total $f$. Høyer and others 2007, p. 2:
   $\mathrm{ADV}(f)\le\sqrt{C_0(f)C_1(f)}$ for total Boolean $f$ [Zha05, SS06]; Sect. 7.2,
   p. 25: $\mathrm{ADV}^\pm(g^d)\ge\mathrm{ADV}(g^d)^{1.098}$ for a six-bit $g$, so the
   certificate barrier does not bound $\mathrm{ADV}^\pm$; p. 10: $\mathrm{ADV}^\pm(f)\le
   \sqrt{L(f)}$.
6. **Khrapchenko's method.** Limited to quadratic bounds: Gál, Tal, Trejo Nuñez, p. 35:2;
   Laplante and others, p. 11 (Schürfeld: at most $C_0(f)C_1(f)$) and Sect. 6.1, p. 10
   (with Koutsoupias' method and Håstad's lemma: at most $s_0(f)s_1(f)$). As an inner
   measure: FMT-3 (K-03b, unaudited; Filmus, Meir, Tal Cor. 8.3, p. 34):
   $L(f\diamond g)^{1+o(1)}\ge L(f)\,\mathrm{Khr}(g)/O(m^4)$.
7. **Soft adversary, inner level.** Filmus, Meir, Tal, Thm 8.1, p. 33: for non-constant
   $f$ on $m$ bits and $g$, $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge
   L(f)\,\mathrm{Adv}_s^2(g)/O(m^4)$. Remark 7.8, p. 31: $\mathrm{Adv}_s(f)\le n$. Remark
   8.6, p. 36: "our methods cannot prove formula lower bounds that are better than cubic";
   with $\mathrm{Adv}_s^2(f)\le n^2$, "one cannot expect to obtain a lower bound that is
   better than cubic by combining these measures with Andreev's argument".
8. **Shrinkage with parity inside.** Tal, Lemma 7.1, p. 12: $L(h\circ\oplus_m)=
   \Theta(L(h)\cdot m^2)$ for every $h$. Håstad, Thm 8.1 (Hå-1, K-03a). Dinur, Meir, Thm 1.2
   (DM-1, K-03a; communication). Gál, Tal, Trejo Nuñez, p. 35:9: iterating parity gives
   parity ("Parity of Parities" is Parity).
9. **Shrinkage with majority inside.** Gál, Tal, Trejo Nuñez, Thm 3.1, p. 35:6:
   $\mathcal L(h\circ\mathrm{Maj}_m)\ge\mathcal L(h)m^2/\mathrm{polylog}(bm)$ for every
   non-constant $h\in\mathcal B_b$; Thm 4.2, pp. 35:9 to 35:10: two majority-like levels,
   $n^3/\mathrm{polylog}(n)$; p. 35:10: the argument "extends to repeated iterations",
   losing a $\mathrm{polylog}(n)$ factor at each (no theorem printed).
10. **Random restrictions with an easy outer function.** Chukhin and others, p. 26:3: they
    "do not seem to give meaningful lower bounds" for $KW_{\mathrm{XOR}_m}\circledast KW_f$;
    their method gives $n^{2-o(1)}\cdot L_{3/4}(f)$ leaves (Thm 3) and, for random $f$,
    $n^{3-o(1)}$ (Cor. 2).
11. **Communication, universal relation.** Edmonds and others, Thm 1.2 (EI-1, K-03a):
    $CC(UCR_{d,k})\ge dk-O(d^2(k\log k)^{1/2})$. GMWW Thm 1.6 (GM-1), Koroth, Meir (KM-1,
    KM-2), K-03a. Wu-4 (K-03b, unaudited; Wu Thm 4.2, p. 23): for $m=\omega(\log^2n)$,
    $n=\omega(\sqrt m)$, all but a small set of $f$ on $n$ bits give $CC(U_m\diamond
    KW_f)\ge m+n-O(\sqrt m)$.

Not in this list: lifting and strong composition (de Rezende and others; Meir 2025), whose
statements are in K-03b (unaudited) and were not reread here.

### 5.2 Under oracle gates (statements of sources only)

1. **Approximation method.** Pich, Thm 3.7 item 1, p. 20 (size $s-O(knm)$, fan-in-2 basis);
   Thm 3.13, p. 28 (depth $d$, size $s-\mathrm{poly}(kdn(2^{m/d}+1))$, under
   $\rho_{d(2d+6)}\ge s$).
2. **Polynomial method.** Chen and others, Lemma 42, p. 25:29: a depth-$d$ polynomial-size
   oracle $\mathsf{AC}^0[\oplus]$ circuit with oracle fan-in at most $O_i$ on level $i$ is
   $\frac14$-approximated by a polynomial of degree $\le O(\log N)^d\prod_{i=1}^dO_i$; the
   per-level factor is in the proof sketch. Prop. 40 A3$^{\mathcal O}$, p. 25:28; Thm 53,
   p. 25:36.
3. **Shrinkage for Andreev's function.** Chen and others, Thm 48 (2), p. 25:32: survives
   oracle gates of fan-in $N^\beta$, $\beta<\varepsilon$, under a top GapAND. Thm 50,
   p. 25:34: a variant that "does not localize".
4. **Wire bound for parity in $\mathsf{TC}^0_d$.** Chen and others, p. 25:10: "cannot be
   extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$,
   for a large enough depth $d$".
5. **Nechiporuk's method.** Hrubeš, Rao, Thm 3, p. 383: $L_k(f)=\Omega(n^2/(k\log n))$ for
   formulas of fan-in $k$ with arbitrary gates.
6. **Oracle iteration.** Aehlig, Cook, Nguyen, Thm 14, p. 10: a circuit of depth $d$ and
   size below $2^n$ that computes $f^\ell(0)$ for all oracles has $\ell\le d$.
7. **Monotone bounds.** Yao 1989, as reported by Chen and others, p. 25:9, and by Pich,
   p. 8 (Yao not opened).

### 5.3 Scout's inference, not in print: what adversary bounds can give per level

Unaudited. My combination of the sourced statements above; no source states it in the
pages read. The statements of Laplante and others it uses are sourced (version read: the
preprint), Section 2.6. It replaces the remark of run 1, which the audit found too wide (it rested on
Lemma 33, which does not bound $\mathrm{ADV}^\pm$, and on Lemma 14, which is for sumPI only).

For $h$ on $m$ bits and $g$ Boolean, the bound that a measure $\mu$ gives through
$\mu^2\le L$ grows, from $g$ to $h\diamond g$, by a factor at most $c\,m^2$, $c$ a constant,
for these measures:

- **sumPI.** Rests on Laplante and others, Lemma 14 ($\mathrm{sumPI}(h\diamond g)\le
  \mathrm{sumPI}(h)\mathrm{sumPI}(g)$), Thm 24 ($\mathrm{sumPI}\le\mathrm{maxPI}$) and
  Lemma 33 ($\mathrm{maxPI}(h)\le\sqrt{C_0(h)C_1(h)}\le m$ for total $h$). Factor $m^2$.
- **$\mathrm{ADV}^\pm$.** Rests on Lee and others 2011, Lemma 5.1 with
  Thm 3.4 ($\mathrm{Adv}^\pm(h\diamond g)\le\mathrm{Adv}^\pm(h)\mathrm{Adv}^\pm(g)$ for Boolean
  $g$), and Høyer and others 2007, Thm 2 (Boolean output): $\mathrm{ADV}^\pm(h)\le
  2Q_\epsilon(h)/(1-2\sqrt{\epsilon(1-\epsilon)})$ for each fixed $\epsilon<\frac12$, with
  $Q_\epsilon(h)\le m$ (query every bit). That last step is standard and was not read in a
  source here. Factor $c_\epsilon m^2$.
- **ADV.** Rests on Høyer and others 2005/06, Cor. 4 (= Høyer and others 2007, Cor. 14):
  with all $g_i=g$, $\mathrm{ADV}(h\diamond g)\le\mathrm{ADV}(g)\cdot\mathrm{ADV}(h)$; and on
  $\mathrm{ADV}(h)\le\sqrt{C_0(h)C_1(h)}\le m$ for total Boolean $h$ (Høyer and others 2007,
  p. 2, [Zha05, SS06]), or on $\mathrm{ADV}(h)\le\mathrm{ADV}^\pm(h)$ (p. 3) with the bound of
  the previous item. Factor $m^2$, resp. $c_\epsilon m^2$. (Run 2 justified this item by
  $\mathrm{ADV}\le\mathrm{ADV}^\pm$ alone, which bounds $\mathrm{ADV}(h\diamond g)$ through
  $\mathrm{ADV}^\pm(g)$, not $\mathrm{ADV}(g)$; second audit, n2.)
- **Not covered.** maxPI: no composition statement in the sources read, so its growth per
  level is not determined here. The soft adversary $\mathrm{Adv}_s$: FMT Thm 8.1 uses
  $L(f)$ for the outer function, not $\mathrm{Adv}_s$, so the inference does not apply.
  Khrapchenko-type measures: quadratic for a single function (item 6), not a per-level
  statement.

Consequence, under the same marking: by induction on $k$, with
$h^{\diamond k}=h\diamond h^{\diamond(k-1)}$, each of these measures satisfies
$\mu(h^{\diamond k})^2\le(c\,m^2)^k$. So the lower bound $\mu^2\le L$ that it gives for
$L(h^{\diamond k})$ is at most $(c\,m^2)^k$, and through $D\ge\log_2L$ it gives depth at
most $2k\log m+k\log c$: at most $t(m)=2\log m+O(1)$ per level, that is $C=2$ in the sense
of N7 claim 5. Whether some other route gives more is not judged here.

## 6. Abstract against full text

- Pich: the abstract says the approximation method's bounds are "in many cases"
  localizable. The full text qualifies it: Thm 3.7 item 1 needs few oracles (loss
  $O(knm)$); Thm 3.13 needs $\rho_{d(2d+6)}$ and loses $\mathrm{poly}(kdn(2^{m/d}+1))$.
- Hrubeš, Rao: the abstract links the model to fan-in-2 circuits of linear size and
  logarithmic depth. Prop. 7 states it for $C_{n^\varepsilon}$ with bound
  $O(n\log(1/\varepsilon)/\log\log n)$.
- Aehlig, Cook, Nguyen: the abstract speaks of uniform circuits with nested oracle depth
  $k$. Thm 14 is stated for any circuit of size below $2^n$ and for all oracles, and bounds
  the depth of the whole circuit; the uniform form (Thm 18, p. 11) was not read.
- Gál, Tal, Trejo Nuñez: the abstract speaks of "iterated compositions of such functions".
  The theorem printed (Thm 4.2) treats two levels; p. 35:10 says the argument extends to
  repeated iterations with a $\mathrm{polylog}(n)$ loss at each, without a further theorem
  or proof.
- Chukhin and others: the abstract's depth bound $(3-o(1))\log n$ is stated in the full
  text as protocol leaves for strong composition (Cor. 2).
- Chen and others: Theorem 50's upper bound is stated without construction ("easy to
  verify").
- Høyer, Lee, Špalek 2007: the abstract says $\mathrm{ADV}^\pm$ "behaves well with respect
  to function composition". The full text proves the lower direction (Thm 13) and says
  the upper bound is not yet shown (p. 15).
- Lee and others 2011: the abstract says the query complexity of a composition is at most
  the product "up to a constant". Lemmas 5.1 and 5.2 state the two directions for
  $\mathrm{Adv}^\pm$, with $\gamma_2(J-G|\Delta)$ in the upper one.
- Laplante and others; Høyer and others 2005/06: abstracts not compared beyond the pages
  read.

## 7. Not verified, and not opened

- **For the owner (no open copy reached):** Yao, "Circuits and local computation", STOC
  1989, doi 10.1145/73007.73025 (ACM bot check). Cook, "A taxonomy of problems with fast
  parallel algorithms", Information and Control 64 (1985), doi
  10.1016/S0019-9958(85)80041-3 (ScienceDirect 403); the depth charge of rows A1 (b), (c)
  is cited through Allender, Koucký fn. 3 and Aehlig, Cook, Nguyen. Wilson, "Relativized
  circuit complexity", JCSS 31 (1985), doi 10.1016/0022-0000(85)90040-6: not opened.
  Wilson, "On the decomposability of NC and AC", SIAM J. Comput. 19 (1990) 384 to 396, doi
  10.1137/0219024 (Crossref; conference version doi 10.1109/SCT.1989.41818): not sought
  further, not opened; it is the second paper that Allender, Koucký fn. 3 names for the
  charge. **Laplante, Lee, Szegedy, journal version**, comput. complex. 15 (2006), doi
  10.1007/s00037-006-0212-7: open (CC BY-NC 2.0) by the registry records, but the
  publisher's PDF answered with a client challenge; a copy fetched by a person would settle
  the numbering and pages of Section 2.6. Aehlig, Cook, Nguyen, journal version: no open
  copy found. Høyer, Lee, Špalek 2007, STOC text; Lee and others 2011, FOCS text; Tal 2014,
  FOCS text: not opened (publisher sites).
- Section 2.6 (Laplante and others) is sourced (version read: the preprint), arXiv v2,
  which is earlier than the journal text. The journal text was not opened (client
  challenge); it is listed for the owner above. Numbers and pages in the journal: not
  determined.
- The printed doi on p. 1 of the Pich journal file differs from its metadata doi (Section
  1); my reading is a misprint on the page.
- Formulas from the text layer only: Pich pp. 4, 8, 10 to 11, 20, 24, 27; Chen and others
  pp. 25:9, 25:28 to 25:29 (Lemma 42), 25:33, 25:35 to 25:36; Aehlig, Cook, Nguyen all pages;
  Hrubeš, Rao all pages; Laplante and others pp. 5, 8, 10 (the audit read them on page
  images); Høyer and others 2005/06 all pages; Høyer and others 2007 pp. 2, 14, 27; Lee and
  others 2011 p. 2; Gál, Tal, Trejo Nuñez pp. 35:2, 35:12; Chukhin and others pp. 26:6,
  26:7; Allender, Koucký p. 14:5 (prose only).
- Statements taken from K-03b are unaudited (K-03b is in audit).
- The step $Q_\epsilon(h)\le m$ in Section 5.3, and $D(\oplus_m)\le2\lceil\log m\rceil$ in
  row B5, are standard facts not read in a source here.
- Every scout's remark, reading and inference, and the whole of Sections 3, 4 and 5.3.
- Not judged: whether N8 or N9 is correct.
