# Sources

PDFs go in `sources/pdf/`, which git ignores. The full list of 66 cited works, with
links, is in the project plan (`docs/reference/project-plan.md`). The sources below
come first.

| Source | Identifier | Read depth at kickoff | Needed by |
| --- | --- | --- | --- |
| Gurevich, Shelah, On finite rigid structures, 1996 | doi 10.2307/2275675; arXiv math/9411236 | definitions, Thms 3.1 and 4.1, Lemma 4.1; Lemma 4.2 without its first line; through summaries | T-01 |
| Pago, Lower bounds for choiceless polynomial time via symmetric XOR-circuits, 2023 | doi 10.4230/LIPIcs.MFCS.2023.73; arXiv 2302.05426 | definitions, Thms 1 and 2, open questions; through a summary | H-01 |
| Dawar, Richerby, Rossman, Choiceless polynomial time, counting and the CFI graphs, 2008 | doi 10.1016/j.apal.2007.11.011 | not read in full | A-01 |
| Pakusa, Schalthöfer, Selman, Definability of CFI problems in choiceless polynomial time, 2018 | doi 10.1145/3154456 | not read in full | A-02 |
| Abu Zaid, Grädel, Grohe, Pakusa, CPT on structures with small Abelian colour classes, 2014 | doi 10.1007/978-3-662-44522-8_5 | not read in full | A-02 |
| Cai, Fürer, Immerman, An optimal lower bound on the number of variables for graph identification, 1992 | doi 10.1007/BF01305232 | not read in full | T-04 |
| Atserias, Bulatov, Dawar, Affine systems of equations and counting infinitary logic, 2009 | doi 10.1016/j.tcs.2008.12.049 | not read in full | S-02 |
| Dawar, Grädel, Holm, Kopczyński, Pakusa, Definability of linear equation systems over groups and rings, 2013 | doi 10.2168/LMCS-9(4:12)2013 | summary of the full text | T-05, T-06 |
| Lichter, Separating rank logic from polynomial time, 2023 | doi 10.1145/3572918 | not read in full | T-06 |
| Abramsky and others, Contextuality, cohomology and paradox, 2015 | doi 10.4230/LIPIcs.CSL.2015.211; arXiv 1502.03097 | not read in full | T-04 |
| Ó Conghaile, Cohomology in constraint satisfaction and structure isomorphism, 2022 | doi 10.4230/LIPIcs.MFCS.2022.75; arXiv 2206.15253 | abstract | T-04 |
| Pago, lecture notes on choiceless polynomial time, 2025 | https://www.cl.cam.ac.uk/~btp26/esslli/lecture5.pdf | summary of all slides | H, A |
| Ilango, Gödel in cryptography, 2025 | doi 10.1109/FOCS63196.2025.00058; ePrint 2025/1296 | full text | Z-03 |
| Krajíček, A proof complexity perspective on effectively zero-knowledge proofs, 2026 | arXiv 2607.13540 | full text | Z-03 |
| Ilango, The oracle derandomization hypothesis is false (and more) assuming no natural proofs, 2025 | https://eccc.weizmann.ac.il/report/2025/190/ | abstract | Z-03 |
| Rudich, Super-bits, demi-bits, and NP/qpoly-natural proofs, 1997 | doi 10.1007/3-540-63248-4_8 | not read in full | Z-03 |
| Beeri, Milo, Ta-Shma, On genericity and parametricity, 1996 | doi 10.1145/237661.237689 | not read in full | S-05 |
| Complexitylib, a Lean 4 library | https://reservoir.lean-lang.org/@SamuelSchlesinger/complexitylib | package page of 2 Dec 2026, not the code | L-01 |

Citation records of the planning session: `checks/project_citation_check.json` and
`checks/round22_citation_check.json`.

## Received from the owner, 7 Dec 2026 (after checkpoint 3)

Six files, renamed by the chair. Identified from the first page only; not read. Each
identifier is still to be resolved and compared by the scout who uses the file.

| File in `sources/pdf/` | Work, as its first page states it | Asked for by | Serves |
| --- | --- | --- | --- |
| `Hella-1996-logical-hierarchies-in-PTIME-InfComput129-published.pdf` | Hella, Logical hierarchies in PTIME, Inf. Comput. 129 (1996), article no. 0070 | Z-01 | Z-07 |
| `Pakusa-Schalthoefer-Selman-2018-definability-CFI-CPT-TOCL19-published-ACM.pdf` | Pakusa, Schalthöfer, Selman, journal version (doi 10.1145/3154456) | A-02 | second audit of A-02; A-05; the limit named by the audit of A-10 |
| `AbuZaid-Graedel-Grohe-Pakusa-2014-CPT-small-abelian-colour-classes-owner-copy-abugragropak14.pdf` | Abu Zaid, Grädel, Grohe, Pakusa 2014; differs in bytes from the author copy already held | A-02 | second audit of A-02 |
| `Beeri-Milo-TaShma-1996-genericity-parametricity-PODS96-published-ACM.pdf` | Beeri, Milo, Ta-Shma, extended abstract (doi 10.1145/237661.237689) | S-05 | second audit of S-05 |
| `Barto-Kozik-2014-CSPs-solvable-by-local-consistency-JACM61-published.pdf` | Barto, Kozik, J. ACM 61(1), article 3 (doi 10.1145/2556646) | S-02 | second audit of S-02 |
| `Barto-Brady-Bulatov-Kozik-Zhuk-2024-minimal-Taylor-algebras-TheoretiCS-arXiv2104.11808v6.pdf` | Barto, Brady, Bulatov, Kozik, Zhuk, TheoretiCS 3 (2024), article 14 | no hand-in found that asks for it | S-04 or Line 2, to be decided |

The list of sources not held that stood here on 7 Dec is out of date: several of them
were found by later runs and are in the table "Files downloaded by scouts" below (for
example Otto 1997, run 84). The current list is in the last entry of
`ledger/CHECKPOINTS.md`.

### Second delivery, 7 Dec 2026, about 16:15

| File in `sources/pdf/` | Work, as its first page states it | Serves |
| --- | --- | --- |
| `Schalthoefer-2019-PhD-thesis-choiceless-computation-and-logic-RWTH-780280.pdf` | Schalthöfer, dissertation, RWTH Aachen, examined 24 Jan 2019 | A-08 |
| `Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf` | Pakusa, dissertation, RWTH Aachen, examined 7 Dec 2015 | A-08, T-05, T-07 |
| `Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf` | Dixon, Mortimer, Permutation Groups; a scan with a text layer | H-08 |
| `Palfy-1982-polynomial-bound-orders-primitive-solvable-groups-JAlgebra77.pdf` | Pálfy, J. Algebra 77 (1982) 127–137. This is not Babai, Cameron, Pálfy 1982, which H-05 named | H-09 decides whether it serves |

## Files downloaded by scouts

Compiled on 8 Dec 2026 (`ledger/2026-12-08-Z-04-scout-4.md`). The table lists the 135
files in `sources/pdf/` that the tables above do not name. Several hold works of the
kickoff table; this table names the files.

- **Saved by.** Taken from the hand-ins in `ledger/`. The run number is the one in the
  run table of `BOARD.md`. Builders and auditors saved files too, not only scouts. The
  owner added three files. No hand-in names four files; they are marked "not recorded".
- **Work.** Authors, year, title and identifier as the citing note or hand-in records
  them, or as page 1 of the file states them (Ghostscript text; a page image where the
  file has no text layer). No identifier was resolved again for this table.
- **Duplicates.** Four pairs are byte-identical (SHA-256, checked on 8 Dec): the two
  copies of Pago, CSL 2021; the two of Dawar, Grädel, Holm, Kopczyński, Pakusa 2013; the
  two of Gamarnik 2021; and `Pakusa-et-al-cptcan-RWTH-author-copy.pdf` with the MFCS
  author copy of Abu Zaid, Grädel, Grohe, Pakusa.
- **Not sources.** `Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-publications-567588.pdf`
  is a 248-byte HTML page. `sources/.DS_Store` is Finder metadata.

| File in `sources/pdf/` | Work | Saved by |
| --- | --- | --- |
| `Abramsky-2022-presheaf-cohomological-k-consistency-arXiv2206.12156.pdf` | Abramsky, 2022, *Notes on presheaf representations of strategies and cohomological refinements of $k$-consistency and $k$-equivalence*, arXiv 2206.12156 | T-05 scout (run 10) |
| `Abramsky-et-al-2015-arXiv1502.03097-source.tar.gz` | TeX source of arXiv 1502.03097 (next row) | T-04 builder (run 9) |
| `Abramsky-et-al-2015-contextuality-cohomology-paradox-arXiv1502.03097.pdf` | Abramsky, Barbosa, Kishida, Lal, Mansfield, 2015, *Contextuality, cohomology and paradox*, arXiv 1502.03097; CSL 2015, doi 10.4230/LIPIcs.CSL.2015.211 | T-04 builder (run 9); T-05 scout (run 10) also lists it |
| `AbuZaid-Graedel-Grohe-Pakusa-2014-CPT-small-abelian-colour-classes-MFCS-authorcopy-RWTH.pdf` | Abu Zaid, Grädel, Grohe, Pakusa, 2014, *Choiceless polynomial time on structures with small Abelian colour classes*, MFCS 2014, doi 10.1007/978-3-662-44522-8_5; author copy (`cptcan.pdf`, RWTH) | A-02 scout (run 11) |
| `Achlioptas-Molloy-2015-solution-space-geometry-random-linear-equations-arXiv1107.5550v2.pdf` | Achlioptas, Molloy, 2015, *The solution space geometry of random linear equations*, arXiv 1107.5550v2 | Z-04 scout (run 115) |
| `Anderson-Bertelli-ODorney-2024-Galois-reciprocal-polynomials-arXiv2406.18970.pdf` | Anderson, Bertelli, O'Dorney, 2024, *Galois groups of reciprocal polynomials and the van der Waerden–Bhargava theorem*, arXiv 2406.18970 | H-02 scout, second run (run 53) |
| `Anderson-Dawar-2014-symmetric-circuits-fixed-point-logics-arXiv1401.1125v1.pdf` | Anderson, Dawar, 2014, *On symmetric circuits and fixed-point logics*, arXiv 1401.1125v1 | H-02 scout (run 19) |
| `arxiv-abs-1204.3022.html` | the arXiv abstract page of 1204.3022 (Dawar, Grädel, Holm, Kopczyński, Pakusa), saved as HTML | T-05 scout (run 10) |
| `arxiv-abs-1503.05423.html` | the arXiv abstract page of 1503.05423 (Grädel, Pakusa), saved as HTML | T-05 scout (run 10) |
| `atserias et al -- affine systems of equations and counting infinitary logic.pdf` | Atserias, Bulatov, Dawar, 2009, *Affine systems of equations and counting infinitary logic*, Theoret. Comput. Sci. 410, 1666–1683, doi 10.1016/j.tcs.2008.12.049; the journal text | the owner, after the Z-01 scout run (`2026-12-07-Z-01-auditor-1.md`, run 8) |
| `Atserias-Bulatov-Dawar-2007-affine-systems-ICALP-author-copy.pdf` | the same authors and title, ICALP 2007, doi 10.1007/978-3-540-73420-8_49; author copy | Z-01 scout (run 4) |
| `Atserias-Bulatov-Dawar-2007-affine-systems-Newton-preprint-NI07002.pdf` | the same authors and title, preprint of 9 Feb 2007, Isaac Newton Institute NI07002 (the PDF carries no such label); journal doi 10.1016/j.tcs.2008.12.049 | Z-01 scout (run 4) |
| `Atserias-Dawar-Ochremiak-2019-symmetric-linear-programs-arXiv1901.07825v1.pdf` | Atserias, Dawar, Ochremiak, 2019, *On the power of symmetric linear programs*, arXiv 1901.07825v1 | H-02 scout (run 19) |
| `Atserias-Ochremiak-2019-proof-complexity-meets-algebra-arXiv1711.07320v2.pdf` | Atserias, Ochremiak, 2019, *Proof complexity meets algebra*, arXiv 1711.07320v2 | Z-04 scout (run 115) |
| `Babai-2015-graph-isomorphism-quasipolynomial-arXiv1512.03547v2.pdf` | Babai, 2015, *Graph isomorphism in quasipolynomial time*, arXiv 1512.03547v2 | H-02 scout (run 19) |
| `Barak-et-al-2010-07-18-impossibility-obfuscating-programs-authorcopy-boazbarak.pdf` | Barak and six others, *On the (im)possibility of obfuscating programs*, author copy of 18 Jul 2010; J. ACM 59 (2012), doi 10.1145/2160158.2160159 | S-06 scout (run 117) |
| `Barto-Krokhin-Willard-2017-polymorphisms-how-to-use-them-DFU-Vol7.pdf` | Barto, Krokhin, Willard, 2017, *Polymorphisms, and how to use them*, Dagstuhl Follow-Ups 7, doi 10.4230/DFU.Vol7.15301.1 | S-02 scout (run 13) |
| `Beeri-Milo-TaShma-1996-genericity-parametricity.pdf` | Beeri, Milo, Ta-Shma, 1996, *On genericity and parametricity*, extended abstract, pre-proceedings copy of 1 Mar 1996; PODS 1996, doi 10.1145/237661.237689 | S-05 builder (run 14), "saved by a helper search" |
| `Beeri-Milo-TaShma-1998-towards-language-fully-generic-queries-DBPL97-preprint.pdf` | Beeri, Milo, Ta-Shma, 1998, *Towards a language for the fully generic queries*, DBPL 1997, doi 10.1007/3-540-64823-2_14; preprint | S-05 builder (run 14) |
| `Ben-Sasson-Wigderson-1999-short-proofs-are-narrow-ECCC-TR99-022.pdf` | Ben-Sasson, Wigderson, 1999, *Short proofs are narrow — resolution made simple*, ECCC TR99-022 (title from the page image); J. ACM doi 10.1145/375827.375835; no text layer | Z-06 scout (run 116) |
| `Blass-Gurevich-Shelah-1999-choiceless-polynomial-time-arXiv-math9705225.pdf` | Blass, Gurevich, Shelah, 1999, *Choiceless polynomial time*, arXiv math/9705225; Ann. Pure Appl. Logic 100, doi 10.1016/S0168-0072(99)00005-6 | T-05 scout (run 10) |
| `Blass-Gurevich-Shelah-2002-polytime-unordered-structures-arXiv-math0102059.pdf` | Blass, Gurevich, Shelah, 2002, *On polynomial time computation over unordered structures*, arXiv math/0102059; J. Symb. Logic 67, doi 10.2178/jsl/1190150152 | T-05 scout (run 10) |
| `Bodirsky-Moorhead-2025-conservative-Maltsev-CSPs-arXiv2505.11395v1.pdf` | Bodirsky, Moorhead, 2025, *Conservative Maltsev constraint satisfaction problems*, arXiv 2505.11395v1 | S-02 scout, second run (run 40) |
| `Bodirsky-Pakusa-Rydval-2020-temporal-CSP-fixed-point-logic-arXiv2002.09451v1.pdf` | Bodirsky, Pakusa, Rydval, 2020, *Temporal constraint satisfaction problems in fixed-point logic*, arXiv 2002.09451v1 | T-05 auditor (run 29) |
| `Bodirsky-Rydval-2020-temporal-CSP-descriptive-complexity-arXiv2002.09451.pdf` | Bodirsky, Rydval, *On the descriptive complexity of temporal constraint satisfaction problems*, arXiv 2002.09451 (the notes read v8); J. ACM doi 10.1145/3566051 | T-05 scout (run 10) |
| `Bojanczyk-Klin-Lasota-Torunczyk-2013-Turing-machines-with-atoms-LICS-authorcopy-Klin-Oxford.pdf` | Bojańczyk, Klin, Lasota, Toruńczyk, 2013, *Turing machines with atoms*, LICS 2013, doi 10.1109/LICS.2013.24; author copy | S-05 builder (run 14) |
| `Bonacina-Bonet-Levy-2023-polynomial-calculus-MaxSAT-SAT2023-LIPIcs.pdf` | Bonacina, Bonet, Levy, 2023, *Polynomial calculus for MaxSAT*, SAT 2023, doi 10.4230/LIPIcs.SAT.2023.5 | T-05 auditor, second audit (run 57) |
| `Borchert-Stephan-1996-analogue-Rice-theorem-ECCC-TR96-060.pdf` | Borchert, Stephan, 1996, *Looking for an analogue of Rice's theorem in circuit complexity theory*, ECCC TR96-060 | S-06 scout (run 117) |
| `Boyle-Chung-Pass-2014-extractability-obfuscation-full-version-2014-04-16-authorcopy-Chung-page.pdf` | Boyle, Chung, Pass, *On extractability (a.k.a. differing-inputs) obfuscation*, full version of 16 Apr 2014, ePrint 2013/650; author copy | S-06 scout (run 117) |
| `Boyle-Chung-Pass-2014-extractability-obfuscation-TCC2014-LNCS8349-publisher-rd.springer.pdf` | Boyle, Chung, Pass, 2014, *On extractability obfuscation*, TCC 2014, LNCS 8349, doi 10.1007/978-3-642-54242-8_3 | S-06 scout, second run (run 140) |
| `Bresler-Huang-2021-random-kSAT-low-degree-polynomials-arXiv2106.02129v3.pdf` | Bresler, Huang, 2021, *The algorithmic phase transition of random $k$-SAT for low degree polynomials*, arXiv 2106.02129v3 | Z-06 scout (run 116) |
| `Buneman-Naqvi-Tannen-Wong-1995-complex-objects-collection-types-preprint-Jan95-Wong-NUS.pdf` | Buneman, Naqvi, Tannen, Wong, 1995, *Principles of programming with complex objects and collection types*, Theoret. Comput. Sci., doi 10.1016/0304-3975(95)00024-Q; scanned preprint of Jan 1995 | S-05 builder (run 14) |
| `Buss-Williams-2015-limits-alternation-trading-proofs-journal-preprint-Buss-page.pdf` | Buss, Williams, 2015, *Limits on alternation-trading proofs for time-space lower bounds*, Comput. Complexity 24, doi 10.1007/s00037-015-0104-9; journal preprint | Z-06 scout (run 116) |
| `Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf` | Cai, Fürer, Immerman, 1992, *An optimal lower bound on the number of variables for graph identification*, Combinatorica 12, doi 10.1007/BF01305232; author copy | T-04 builder (run 9) |
| `Can-She-Speyer-2020-strong-Gelfand-subgroups-wreath-arXiv2005.11200.pdf` | Can, She, Speyer, 2020, *Strong Gelfand subgroups of $F\wr S_n$*, arXiv 2005.11200 | H-02 scout, second run (run 53) |
| `Chapman-Williams-2021-black-box-hypotheses-lower-bounds-MFCS-LIPIcs.pdf` | Chapman, Williams, 2021, *Black-box hypotheses and lower bounds*, MFCS 2021, doi 10.4230/LIPIcs.MFCS.2021.29 | S-06 scout (run 117) |
| `Chen-2006-rendezvous-logic-complexity-algebra-arXiv-cs0611018.pdf` | Chen, 2006, *A rendezvous of logic, complexity, and algebra* (SIGACT News Logic Column 17), arXiv cs/0611018 | S-02 scout (run 13) |
| `Chen-Flum-Liu-2025-uncolored-CFI-arXiv2507.01459.pdf` | Chen, Flum, Liu, 2025, *Some remarks on the uncolored versions of the original CFI-graphs*, arXiv 2507.01459 | T-05 scout (run 10) |
| `dawar et al -- choiceless ptime, counting etc..pdf` | Dawar, Richerby, Rossman, 2008, *Choiceless polynomial time, counting and the Cai–Fürer–Immerman graphs*, Ann. Pure Appl. Logic 152, 31–50, doi 10.1016/j.apal.2007.11.011; the journal text | the owner, "in a browser" (`2026-12-07-A-01-auditor-1.md`, run 7) |
| `Dawar-Dwivedi-Pago-Seppelt-2026-depth-hierarchies-symmetric-algebraic-circuits-arXiv2611.23541v1.pdf` | Dawar, Dwivedi, Pago, Seppelt, 2026, *Depth hierarchies for symmetric algebraic circuits*, arXiv 2611.23541v1 | H-02 scout (run 19) |
| `Dawar-Gradel-Kullmann-Pago-2025-symmetric-proofs-IPS-arXiv2504.16820v1.pdf` | Dawar, Grädel, Kullmann, Pago, 2025, *Symmetric proofs in the ideal proof system*, arXiv 2504.16820v1 | A-08 scout (run 61) |
| `Dawar-Gradel-Lichter-2021-limitations-invertible-map-arXiv2109.07218.pdf` | Dawar, Grädel, Lichter, 2021, *Limitations of the invertible-map equivalences*, arXiv 2109.07218 | T-05 scout (run 10) |
| `Dawar-Gradel-Pakusa-2019-approximations-isomorphism-arXiv1902.06648.pdf` | Dawar, Grädel, Pakusa, 2019, *Approximations of isomorphism and logics with linear-algebraic operators*, arXiv 1902.06648 | T-05 scout (run 10), under the name `Dawar-Gradel-Lichter-2019-…`; renamed by T-05 scout, second run (run 46) |
| `Dawar-Graedel-Holm-Kopczynski-Pakusa-2013-linear-equations-groups-rings-arXiv1204.3022.pdf` | Dawar, Grädel, Holm, Kopczyński, Pakusa, 2013, *Definability of linear equation systems over groups and rings*, arXiv 1204.3022 = doi 10.2168/LMCS-9(4:12)2013; byte-identical to the next row | S-02 scout (run 13) |
| `Dawar-Kopczynski-Holm-Gradel-Pakusa-2013-linear-systems-groups-rings-arXiv1204.3022.pdf` | **deleted on 8 Dec 2026 at the owner's word**; it was the same paper; byte-identical to the previous row. Notes and hand-ins that cite this name mean that file | T-05 scout (run 10) |
| `Dawar-Richerby-Rossman-2008-CPT-CFI-authorcopy.pdf` | Dawar, Richerby, Rossman, *Choiceless polynomial time, counting and the Cai–Fürer–Immerman graphs*, authors' preprint of 13 Aug 2007; doi 10.1016/j.apal.2007.11.011 | A-01 scout (run 3) |
| `Dawar-talk-beroun4-slides.pdf` | Dawar, *Finite model theory and graph isomorphism. IV*, talk slides, Beroun, 14 Dec 2013; no identifier | T-05 scout (run 10) |
| `Dawar-Wang-2017-Lasserre-lower-bounds-definability-SDP-arXiv1602.05409v2.pdf` | Dawar, Wang, 2017, *Lasserre lower bounds and definability of semidefinite programming*, arXiv 1602.05409v2 | Z-04 scout (run 115) |
| `Dawar-Wilsenach-2018-symmetric-circuits-rank-logic-arXiv1804.02939v2.pdf` | Dawar, Wilsenach, 2018, *Symmetric circuits for rank logic*, arXiv 1804.02939v2 | H-02 scout (run 19) |
| `Dawar-Wilsenach-2020-symmetric-arithmetic-circuits-arXiv2002.06451v3.pdf` | Dawar, Wilsenach, 2020, *Symmetric arithmetic circuits*, arXiv 2002.06451v3 | H-02 scout (run 19) |
| `Dawar-Wilsenach-2021-symmetric-circuits-determinant-arXiv2107.10986v3.pdf` | Dawar, Wilsenach, 2021, *Lower bounds for symmetric circuits for the determinant*, arXiv 2107.10986v3 | H-02 scout (run 19) |
| `Gaevoy-2026-power-of-small-symmetries-MFCS2026-LIPIcs-97.pdf` | Gaevoy, 2026, *The power of small symmetries*, MFCS 2026, doi 10.4230/LIPIcs.MFCS.2026.97 | A-08 scout (run 61) |
| `Gamarnik-2021-overlap-gap-property-geometric-barrier-arXiv2109.14409v1.pdf` | Gamarnik, 2021, *The overlap gap property: a topological barrier to optimizing over random structures*, arXiv 2109.14409v1; PNAS, doi 10.1073/pnas.2108492118; byte-identical to the next row | Z-06 scout (run 116) |
| `Gamarnik-2021-overlap-gap-property-PNAS-arXiv2109.14409v1.pdf` | **deleted on 8 Dec 2026 at the owner's word**; it was the same paper; byte-identical to the previous row. Notes and hand-ins that cite this name mean that file | Z-04 scout (run 115) |
| `Gamarnik-Jagannath-Wein-2020-hardness-random-optimization-circuits-low-degree-Langevin-arXiv2004.12063v1.pdf` | Gamarnik, Jagannath, Wein, 2020, *Low-degree hardness of random optimization problems*, arXiv 2004.12063v1; recorded as not read | Z-06 scout (run 116) |
| `Gkantzounis-2026-cohomological-k-equivalence-arXiv2611.26672.pdf` | Gkantzounis, 2026, *Cohomological $k$-equivalence does not capture graph isomorphism*, arXiv 2611.26672 (the Z-04 note cites v1) | T-05 scout (run 10) |
| `Golovnev-Hirsch-Knop-Kulikov-2016-limits-gate-elimination-MFCS-LIPIcs.pdf` | Golovnev, Hirsch, Knop, Kulikov, 2016, *On the limits of gate elimination*, MFCS 2016, doi 10.4230/LIPIcs.MFCS.2016.46 | Z-06 scout (run 116) |
| `Gradel-2010-AMT-lecture-notes-ch4-RWTH.pdf` | Grädel, *Algorithmic model theory*, lecture notes, RWTH Aachen, summer 2010, chapter 4 (chapter title not recorded); no identifier | T-07 scout (run 84) |
| `Gradel-2010-AMT-lecture-notes-ch6-FPC-RWTH.pdf` | the same lecture notes, chapter 6; no identifier | T-07 scout (run 84) |
| `Gradel-Grohe-Pago-Pakusa-2018-FMT-proof-complexity-arXiv1802.09377.pdf` | Grädel, Grohe, Pago, Pakusa, 2018, *A finite-model-theoretic view on propositional proof complexity*, arXiv 1802.09377 (page 1: LMCS 15(1), 2019) | T-05 scout (run 10) |
| `Gradel-Otto-1993-inductive-definability-counting-CSL92-preprint-Otto-page-gs-converted.pdf` | Ghostscript conversion of the next row | T-07 scout (run 84) |
| `Gradel-Otto-1993-inductive-definability-counting-CSL92-preprint-Otto-page.ps` | Grädel, Otto, 1993, *Inductive definability with counting on finite structures*, CSL '92, doi 10.1007/3-540-56992-8_15; preprint (PostScript) from Otto's page | T-07 scout (run 84) |
| `Gradel-Pakusa-2015-rank-logic-is-dead-arXiv1503.05423v1.pdf` | Grädel, Pakusa, 2015, *Rank logic is dead, long live rank logic!*, arXiv 1503.05423v1 | T-05 scout (run 10) |
| `Gradel-Pakusa-2015-rank-logic-is-dead-CSL2015-LIPIcs.pdf` | the same, CSL 2015, doi 10.4230/LIPIcs.CSL.2015.390 | T-05 scout, second run (run 46) |
| `Grohe-Lichter-Neuen-Schweitzer-2023-compressing-CFI-arXiv2308.11970.pdf` | Grohe, Lichter, Neuen, Schweitzer, 2023, *Compressing CFI graphs and lower bounds for the Weisfeiler–Leman refinements*, arXiv 2308.11970 | T-05 scout (run 10) |
| `Gurevich-Shelah-1996-finite-rigid-structures-arXiv-math9411236-source.tex` | TeX source of arXiv math/9411236 (next row) | T-01 scout (run 1) |
| `Gurevich-Shelah-1996-finite-rigid-structures-arXiv-math9411236.pdf` | Gurevich, Shelah, 1996, *On finite rigid structures*, arXiv math/9411236 | T-01 scout (run 1) |
| `Gurevich-Shelah-1996-finite-rigid-structures-JSL-published-ShelahArchive.pdf` | the same, J. Symb. Logic 61 (1996) 549–562, doi 10.2307/2275675; the published version, from the Shelah archive (Sh:526) | T-01 scout (run 1) |
| `Gurevich-Shelah-1996-finite-rigid-structures-ShelahArchive-version-1994-11-04.pdf` | the same, Shelah archive version of 4 Nov 1994 (Sh:526); identified only | T-01 scout (run 1) |
| `Harman-Kalinov-2019-simple-algebras-Deligne-Rep-St-arXiv1901.05080.pdf` | Harman, Kalinov, 2019, *Classification of simple algebras in the Deligne category $\mathrm{Rep}(S_t)$*, arXiv 1901.05080 | H-02 auditor, second audit (run 59) |
| `Helfgott-Seress-2011-diameter-permutation-groups-arXiv1109.3550.pdf` | Helfgott, Seress, 2011, *On the diameter of permutation groups*, arXiv 1109.3550 | H-02 scout, second run (run 53) |
| `Hemaspaandra-Rothe-2000-second-step-Rice-analogs-arXiv-cs9907038v1.pdf` | Hemaspaandra, Rothe, 2000, *A second step towards complexity-theoretic analogs of Rice's theorem*, arXiv cs/9907038v1 | S-06 scout (run 117) |
| `Holm-2010-PhD-thesis-descriptive-complexity-linear-algebra-Cambridge-Dawar-page.pdf` | Holm, 2010, *Descriptive complexity of linear algebra*, PhD thesis, University of Cambridge; no DOI or arXiv identifier | T-05 scout (run 10) |
| `Ilango -- godel in cryptography.pdf` | Ilango, *Gödel in cryptography: effectively zero-knowledge proofs for NP with no interaction, no setup, and perfect soundness* (page 1). The kickoff table lists the work (doi 10.1109/FOCS63196.2025.00058; ePrint 2025/1296). Which version this file is: not determined | not recorded; the file is dated 6 Dec 2026, before run 1 |
| `Immerman-Lander-1990-describing-graphs-canonization-author-copy-Immerman-page.pdf` | Immerman, Lander, 1990, *Describing graphs: a first-order approach to graph canonization*, doi 10.1007/978-1-4612-4478-3_5; author copy | T-07 scout (run 84) |
| `Impagliazzo-Kabanets-Kolokolova-McKenzie-Romani-2017-looking-inside-circuit-MFCS-LIPIcs.pdf` | Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani, 2017, *Does looking inside a circuit help?*, MFCS 2017, doi 10.4230/LIPIcs.MFCS.2017.1 | S-06 scout (run 117) |
| `Impagliazzo-Kabanets-Wigderson-2002-easy-witness-JCSS-authorcopy-Kabanets-page.pdf` | Impagliazzo, Kabanets, Wigderson, 2002, *In search of an easy witness: exponential time vs. probabilistic polynomial time*, J. Comput. Syst. Sci. 65, doi 10.1016/S0022-0000(02)00024-7; author copy | Z-06 scout (run 116) |
| `Itsykson-Riazanov-Smirnov-2022-tight-bounds-Tseitin-SAT2022-LIPIcs.pdf` | Itsykson, Riazanov, Smirnov, 2022, *Tight bounds for Tseitin formulas*, SAT 2022, doi 10.4230/LIPIcs.SAT.2022.6 | T-05 auditor, second audit (run 57) |
| `Jackson-2003-strong-symmetric-genus-hyperoctahedral-arXiv-math0309388v2.pdf` | Jackson, 2003, *The strong symmetric genus of the hyperoctahedral groups*, arXiv math/0309388v2 | H-02 scout, second run (run 53) |
| `Karp-Lipton-1982-Turing-machines-that-take-advice-EnseignMath28-e-periodica-doi10.5169-seals-52237.pdf` | Karp, Lipton, 1982, *Turing machines that take advice*, L'Enseignement Mathématique 28, doi 10.5169/seals-52237; the journal version, from e-periodica | Z-06 auditor (run 129) |
| `Krajicek -- proof complexity of ZK proofs.pdf` | Krajíček, *A proof complexity perspective on effectively zero-knowledge proofs*, arXiv 2607.13540v1 (page 1). The kickoff table lists the work | not recorded; the file is dated 6 Dec 2026, before run 1 |
| `Krajicek-Oliveira-2017-unprovability-circuit-upper-bounds-PV-arXiv1605.00263v3.pdf` | Krajíček, Oliveira, 2017, *Unprovability of circuit upper bounds in Cook's theory PV*, arXiv 1605.00263v3; LMCS 13(1:4), doi 10.23638/LMCS-13(1:4)2017 | Z-06 scout (run 116) |
| `Li-Oliveira-2023-unprovability-strong-lower-bounds-bounded-arithmetic-arXiv2305.15235v1.pdf` | Li, Oliveira, 2023, *Unprovability of strong complexity lower bounds in bounded arithmetic*, arXiv 2305.15235v1; STOC 2023, doi 10.1145/3564246.3585144 | Z-06 scout (run 116) |
| `Li-Yang-2021-3.1n-circuit-lower-bounds-affine-dispersers-ECCC-TR21-023.pdf` | Li, Yang, 2021, *$3.1n-o(n)$ circuit lower bounds for explicit functions*, ECCC TR21-023; STOC 2022, doi 10.1145/3519935.3519976 | Z-06 scout (run 116) |
| `Lichter-2021-separating-rank-logic-arXiv2104.12999.pdf` | Lichter, 2021, *Separating rank logic from polynomial time*, arXiv 2104.12999 | T-05 scout (run 10) |
| `Lichter-2022-witnessed-symmetric-choice-interpretations-FPC-arXiv2210.07869.pdf` | Lichter, 2022, *Witnessed symmetric choice and interpretations in fixed-point logic with counting*, arXiv 2210.07869 | A-08 scout (run 61) |
| `Lichter-Schweitzer-2022-CPT-witnessed-symmetric-choice-arXiv2205.14003v3.pdf` | Lichter, Schweitzer, 2022, *Choiceless polynomial time with witnessed symmetric choice*, arXiv 2205.14003v3 | A-08 scout (run 61) |
| `Liston-2026-A-group-dichotomy-CPT-bounded-colour-classes-zenodo24025833.pdf` | Liston, 2026, *The A-group dichotomy for choiceless polynomial time on bounded colour classes*, version 1 of 6 Nov 2026, doi 10.5281/zenodo.24025833; not refereed | Z-04 scout, third run (run 155) |
| `Liston-2026-CPT-max-degree-three-towers.pdf` | Liston, 2026, *Choiceless polynomial time on graphs of maximum degree three: finite-field linear algebra versus canonical towers*, version 1 of 7 Nov 2026, doi 10.5281/zenodo.24048227; not refereed | A-08 auditor (run 65), "saved by the search agent" |
| `mathlib4_AlgebraicTopology_ExtraDegeneracy.lean` | the mathlib4 file `Mathlib/AlgebraicTopology/ExtraDegeneracy.lean` (author Joël Riou, per its header), master as fetched on 7 Dec 2026; no identifier | S-01 builder (run 12) |
| `Murray-Williams-2018-NQP-easy-witness-lemma-ECCC-TR17-188.pdf` | Murray, Williams, 2018, *Circuit lower bounds for nondeterministic quasi-polytime: an easy witness lemma for NP and NQP*, ECCC TR17-188; STOC 2018, doi 10.1145/3188745.3188910 | Z-06 scout (run 116) |
| `Neuen-2023-homomorphism-distinguishing-closedness-arXiv2304.07011.pdf` | Neuen, 2023, *Homomorphism-distinguishing closedness for graphs of bounded tree-width*, arXiv 2304.07011 | T-05 scout, second run (run 46) |
| `Neuen-Schweitzer-2017-benchmark-graphs-arXiv1705.03686.pdf` | Neuen, Schweitzer, 2017, *Benchmark graphs for practical graph isomorphism*, arXiv 1705.03686 | T-05 scout (run 10) |
| `Nishimaki-Wichs-Zhandry-2016-anonymous-traitor-tracing-slides-Zhandry-page.pdf` | Zhandry, *Anonymous traitor tracing*, talk slides (joint work with Nishimaki, Wichs); the paper is Eurocrypt 2016, doi 10.1007/978-3-662-49896-5_14 | S-06 scout (run 117) |
| `OConghaile-2022-arXiv2206.15253-source.tar.gz` | TeX source of arXiv 2206.15253 (next row) | T-04 builder (run 9) |
| `OConghaile-2022-cohomology-CSP-SI-arXiv2206.15253.pdf` | Ó Conghaile, 2022, *Cohomology in constraint satisfaction and structure isomorphism*, arXiv 2206.15253; MFCS 2022, doi 10.4230/LIPIcs.MFCS.2022.75 | T-04 builder (run 9) |
| `OpenAI-2026-CPT-with-counting-does-not-capture-P-preprint-doi10.83295-w6f2-js7n.pdf` | OpenAI, 23 Sep 2026, *Choiceless polynomial time with counting does not capture polynomial time*, doi 10.83295/w6f2-js7n; preprint, not refereed | Z-04 scout, second run (run 142); A-13 scout (run 141) deleted its byte-identical copy |
| `OpenAI-2026-witnessed-symmetric-choice-stronger-than-CPT-preprint.pdf` | OpenAI, 24 Sep 2026, *Witnessed symmetric choice is strictly stronger than choiceless polynomial time with counting*, doi 10.83295/pybe-sguw; preprint, not refereed | Z-04 scout, second run (run 142); A-13 scout (run 141) deleted its byte-identical copy |
| `Otto-1997-bounded-variable-logics-and-counting-LNL9-author-copy-TU-Darmstadt.pdf` | Otto, 1997, *Bounded variable logics and counting: a study in finite models*, Lecture Notes in Logic 9, doi 10.1007/978-3-662-21676-7; author copy (title page dated 6 Nov 1996) | T-07 scout (run 84) |
| `Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf` | Pago, *Choiceless computation and symmetry: limitations of definability*, CSL 2021, doi 10.4230/LIPIcs.CSL.2021.33 = arXiv 2401.07147v1 | H-02 scout (run 19) |
| `Pago-2021-CPT-symmetric-circuits-CFI-arXiv2107.03778v1.pdf` | Pago, 2021, *Choiceless polynomial time, symmetric circuits and Cai–Fürer–Immerman graphs*, arXiv 2107.03778v1 | A-08 scout (run 61) |
| `Pago-2021-CSL-handout-RWTH.pdf` | Pago, *Limitations of choiceless definability*, handout of 27 May 2021 ("the CSL 2021 handout" in the hand-in); no identifier | A-08 scout (run 61) |
| `Pago-2022-FMT-proof-complexity-revisited-CPT-EPC-arXiv2206.05086v3.pdf` | Pago, 2022, *Finite model theory and proof complexity revisited: distinguishing graphs in choiceless polynomial time and the extended polynomial calculus*, arXiv 2206.05086v3 | A-08 scout (run 61) |
| `Pago-2023-Highlights-slides-RWTH.pdf` | Pago, *Lower bounds for choiceless polynomial time via symmetric XOR-circuits*, slides, Highlights 2023; no identifier | A-08 scout (run 61) |
| `Pago-2024-choiceless-computation-symmetry-limitations-arXiv2401.07147.pdf` | **deleted on 8 Dec 2026 at the owner's word**; it was byte-identical to `Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf`. Notes and hand-ins that cite this name mean that file | A-06 builder (run 27) |
| `Pago-2025-ESSLLI-lecture1-slides.pdf` | Pago, ESSLLI 2025 (Bochum), lecture 1, *The quest for a logic for Ptime*, slides; no identifier | A-08 scout (run 61) |
| `Pago-2025-ESSLLI-lecture3-slides.pdf` | the same course, lecture 3, *The Cai–Fürer–Immerman construction*, from `https://www.cl.cam.ac.uk/~btp26/esslli/lecture3.pdf` | T-05 scout, second run (run 46) |
| `Pago-2025-ESSLLI-lecture4-slides.pdf` | the same course, lecture 4, *Linear-algebraic logics* | T-05 scout (run 10) |
| `Pago-2025-ESSLLI-lecture5-CPT-slides.pdf` | the same course, lecture 5, *Choiceless polynomial time*; the kickoff table gives its URL | A-08 scout (run 61) |
| `Pago-2026-optimal-lower-bounds-symmetric-modular-circuits-arXiv2604.04760.pdf` | Pago, 2026, *Optimal lower bounds for symmetric modular circuits*, arXiv 2604.04760 (page 1 is dated 14 Oct 2026) | H-02 auditor, second audit (run 59) |
| `Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf` | Pago, *Limitations of choiceless computation*, dissertation, RWTH Aachen, 2023; no DOI found | H-02 scout (run 19) |
| `Pago2023-arXiv2302.05426v1-source.tar.gz` | TeX source of arXiv 2302.05426v1 (next row) | H-01 scout (run 2) |
| `Pago2023-arXiv2302.05426v1.pdf` | Pago, 2023, *Lower bounds for choiceless polynomial time via symmetric XOR-circuits*, arXiv 2302.05426v1 | H-01 scout (run 2) |
| `Pago2023-MFCS-LIPIcs.MFCS.2023.73.pdf` | the same, MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73 | H-01 scout (run 2) |
| `Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-publications-567588.pdf` | not a source: a 248-byte HTML bot-check page of the RWTH publication server (record 567588), under a PDF name (`2026-12-07-A-08-auditor-1.md`, `2026-12-07-T-06-auditor-1.md`). The thesis is `Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf`, above | not recorded |
| `Pakusa-et-al-cptcan-RWTH-author-copy.pdf` | **deleted on 8 Dec 2026 at the owner's word**; it was byte-identical to `AbuZaid-Graedel-Grohe-Pakusa-2014-CPT-small-abelian-colour-classes-MFCS-authorcopy-RWTH.pdf`. Notes and hand-ins that cite this name mean that file | T-05 scout (run 10) |
| `Pakusa-Schalthoefer-Selman-2016-CFI-CPT-CSL-LIPIcs.CSL.2016.19.pdf` | Pakusa, Schalthöfer, Selman, 2016, *Definability of Cai–Fürer–Immerman problems in choiceless polynomial time*, CSL 2016, doi 10.4230/LIPIcs.CSL.2016.19 | A-02 scout (run 11) |
| `Pinsker-Rydval-Schoebi-Spiess-Winkler-2025-arXiv2502.06621v4.pdf` | Pinsker, Rydval, Schöbi, Spiess, Winkler, 2025, *Three fundamental questions in infinite-domain constraint satisfaction*, arXiv 2502.06621v4 | T-05 auditor (run 29) |
| `Rivest-Schapire-1993-inference-finite-automata-homing-sequences-InfComput103-scan-Rivest-page.pdf` | Rivest, Schapire, 1993, *Inference of finite automata using homing sequences*, Inf. Comput. 103, doi 10.1006/inco.1993.1021; a scan | S-06 scout, second run (run 140) |
| `Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf` | Robere, Zuiddam, 2021, *Amortized circuit complexity, formal complexity measures, and catalytic algorithms*, ECCC TR21-035 | Z-06 scout (run 116) |
| `Roberson-2022-oddomorphisms-arXiv2206.10321.pdf` | Roberson, 2022, *Oddomorphisms and homomorphism indistinguishability over graphs of bounded degree*, arXiv 2206.10321 | T-05 scout, second run (run 46) |
| `Rossman-2010-choiceless-computation-symmetry-author-page-yg70.pdf` | Rossman, 2010, *Choiceless computation and symmetry*, in *Fields of Logic and Computation*, LNCS 6300, doi 10.1007/978-3-642-15025-8_28; author copy | H-02 scout, second run (run 53) |
| `Rossman-2019-subspace-invariant-AC0-formulas-arXiv1806.04831v4.pdf` | Rossman, 2019, *Subspace-invariant AC$^0$ formulas*, arXiv 1806.04831v4 (page 1: LMCS 15(3), 2019) | A-08 scout, second run (run 69) |
| `royer -- semantics vs syntax vs computations.pdf` | Royer, 1997, *Semantics vs syntax vs computations: machine models for type-2 polynomial-time bounded functionals*, J. Comput. Syst. Sci. 54, 424–436 (page 1); doi 10.1006/jcss.1997.1487 as `2026-12-07-S-06-scout-1.md` records it, not resolved here | not recorded; the file is dated 8 Dec 2026, 09:13, after checkpoint 5, which lists Royer 1997 as not held |
| `Schweitzer-Seebach-2021-resolution-symmetry-linear-equations-arXiv2101.05142.pdf` | Schweitzer, Seebach, 2021, *Resolution with symmetry rule applied to linear equations*, arXiv 2101.05142 | T-05 scout (run 10) |
| `SIGLOG-News-11-2-April-2024-issue-with-Dawar-Pago-logic-for-P.pdf` | ACM SIGLOG News 11(2), April 2024, the whole issue. It contains Dawar, Pago, *A logic for P: are we nearly there yet?*, doi 10.1145/3665453.3665459 | A-08 scout (run 61) |
| `smale -- on the topology of algorithms.pdf` | Smale, 1987, *On the topology of algorithms, I*, J. Complexity 3, 81–89, doi 10.1016/0885-064X(87)90021-5. Its bytes differ from the next row; its pages render identically | the owner, after the Z-01 scout run (`2026-12-07-Z-01-auditor-1.md`, run 8) |
| `Smale-1987-topology-of-algorithms-I-JComplexity-scan-course-page.pdf` | the same paper; the publisher's scan, from a course page | Z-01 scout (run 4) |
| `Tell-2025-lecture-notes-algorithmic-lower-bounds-lecture3-Kannan-Karp-Lipton-Toronto-exposition.pdf` | Tell, *Algorithmic approaches to lower bounds*, lecture 3, University of Toronto, fall 2025; an exposition of Karp–Lipton and Kannan; no identifier | Z-06 auditor (run 129) |
| `Thapper-Zivny-2017-limits-SDP-relaxations-valued-CSPs-arXiv1612.01147v3.pdf` | Thapper, Živný, 2017, *The limits of SDP relaxations for general-valued CSPs*, arXiv 1612.01147v3 | Z-04 scout (run 115) |
| `Trevisan-2010-CS254-handout6-Karp-Lipton-Kannan-Stanford-exposition.pdf` | Trevisan, Stanford CS254, handout 6, 14 Apr 2010; an exposition of Karp–Lipton and Kannan; no identifier | Z-06 auditor (run 129) |
| `Williams-2007-time-space-tradeoffs-counting-NP-modulo-integers-ECCC-TR07-036.pdf` | Williams, 2007, *Time-space tradeoffs for counting NP solutions modulo integers*, ECCC TR07-036; doi 10.1007/s00037-008-0248-y | Z-06 scout (run 116) |
| `Williams-2010-alternation-trading-proofs-LP-arXiv1001.0746.pdf` | Williams, 2010, *Alternation-trading proofs, linear programming, and lower bounds*, STACS 2010, arXiv 1001.0746; recorded as not read | Z-06 scout (run 116) |
| `Williams-2014-nonuniform-ACC-lower-bounds-JACM-authorcopy-Williams-page.pdf` | Williams, 2014, *Nonuniform ACC circuit lower bounds*, J. ACM 61(1), doi 10.1145/2559903; author copy | Z-06 scout (run 116) |
| `Yung-2024-limits-sequential-local-algorithms-random-kXORSAT-ICALP-arXiv2404.17775v2.pdf` | Yung, 2024, *Limits of sequential local algorithms on the random $k$-XORSAT problem*, arXiv 2404.17775v2; ICALP 2024, doi 10.4230/LIPIcs.ICALP.2024.123 | Z-04 scout (run 115) |

## Files saved by scouts, expedition 2 (from 8 Dec 2026)

Written by the chair from the "Produced" sections of the hand-ins. Each file is
identified as the scout that saved it states. The copies read for M-01, M-02, M-03 and
K-02 were checked by the audits of those issues. The other rows are not audited yet.
This list has 40 files, saved up to checkpoint 9.

| File in `sources/pdf/` | Work and version, as the hand-in states it | Saved by |
| --- | --- | --- |
| `Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-original.pdf` | Allender, Koucký, ECCC TR08-038, the original of 4 Apr 2008 | M-01 scout (run 176) |
| `Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev1.pdf` | the same report, revision 1 | M-01 scout (run 176) |
| `Allender-Koucky-2009-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev2.pdf` | the same report, revision 2 | M-01 scout (run 176) |
| `Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-authorcopy-Rutgers.pdf` | author copy of the journal version, doi 10.1145/1706591.1706594; the copy read for M-01 | M-01 scout (run 176) |
| `Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-IM-ASCR-preprint-127-InternetArchive-20081015.pdf` | the institute preprint of May 2008, an archived copy | M-01 scout, second run (run 184) |
| `Chen-Tell-2018-bootstrapping-threshold-circuits-ECCC-TR18-199.pdf` | Chen, Tell, ECCC TR18-199, the report version of doi 10.1145/3313276.3316333; the copy read for M-02 | M-02 scout (run 177) |
| `Impagliazzo-Paturi-Saks-1997-size-depth-tradeoffs-threshold-SICOMP-authorcopy-Paturi-page.pdf` | Impagliazzo, Paturi, Saks 1997, doi 10.1137/S0097539792282965, a copy on an author's page; read for M-02 | M-02 scout (run 177) |
| `Impagliazzo-Paturi-Saks-1993-size-depth-tradeoffs-threshold-STOC-authorcopy-Paturi-page.pdf` | the conference version of 1993, doi 10.1145/167088.167233, a copy on an author's page | M-02 scout (run 177) |
| `Lipton-Williams-2013-amplifying-circuit-lower-bounds-journal-rev-authorcopy-Williams-page.pdf` | the authors' copy of the journal version, doi 10.1007/s00037-013-0069-5; the copy read for M-03 | M-03 scout (run 178) |
| `Karchmer-Raz-Wigderson-1995-direct-sum-depth-journal-author-copy-IAS-krw91.ps` | an author copy in the journal's style, doi 10.1007/BF01206317; the copy read for K-02 | K-02 scout (run 179) |
| `Karchmer-Raz-Wigderson-1995-direct-sum-depth-journal-author-copy-IAS-krw91-converted.pdf` | the file above converted to PDF; not a separate source | K-02 scout (run 179) |
| `Karchmer-Raz-Wigderson-1995-direct-sum-depth-abstract-only-IAS-krw95.pdf` | one page, the abstract only | K-02 scout (run 179) |
| `Chen-Hirahara-Oliveira-Pich-Rajgopal-Santhanam-2022-beyond-natural-proofs-JACM-accepted-WRAP-170343.pdf` | the accepted manuscript of the journal version, doi 10.1145/3538391, from an institutional repository; the copy read for M-06 | M-06 scout (run 191) |
| `Chen-Hirahara-Oliveira-Pich-Rajgopal-Santhanam-2019-beyond-natural-proofs-arXiv1911.08297v1.pdf` | arXiv 1911.08297v1 | M-06 scout (run 191) |
| `Chen-Hirahara-Oliveira-Pich-Rajgopal-Santhanam-2019-beyond-natural-proofs-ECCC-TR19-168.pdf` | ECCC TR19-168 | M-06 scout (run 191) |
| `Chen-Hirahara-Oliveira-Pich-Rajgopal-Santhanam-2020-beyond-natural-proofs-ITCS-LIPIcs.ITCS.2020.70.pdf` | the conference version, doi 10.4230/LIPIcs.ITCS.2020.70 | M-06 scout (run 191) |
| `Hastad-1998-shrinkage-exponent-2-authorcopy-KTH-shrinkgeneral.pdf` | Håstad 1998, doi 10.1137/S0097539794261556, an author copy | K-03a scout (run 195) |
| `Tal-2014-shrinkage-spectral-ECCC-TR14-048-original.pdf` | Tal, ECCC TR14-048, the original | K-03a scout (run 195) |
| `Tal-2014-shrinkage-spectral-ECCC-TR14-048-rev1.pdf` | the same report, revision 1 | K-03a scout (run 195) |
| `Dinur-Meir-2016-KRW-cubic-ECCC-TR16-035-original.pdf` | Dinur, Meir, ECCC TR16-035, the original | K-03a scout (run 195) |
| `Dinur-Meir-2017-KRW-cubic-ECCC-TR16-035-rev2.pdf` | the same report, revision 2 | K-03a scout (run 195) |
| `Dinur-Meir-2016-KRW-cubic-CCC2016-LIPIcs.pdf` | the conference version of 2016 | K-03a scout (run 195) |
| `Gavinsky-Meir-Weinstein-Wigderson-2017-universal-relation-SICOMP-IAS-copy.pdf` | Gavinsky, Meir, Weinstein, Wigderson 2017, doi 10.1137/15M1018319, the journal's typeset text on an institute page | K-03a scout (run 195) |
| `Gavinsky-Meir-Weinstein-Wigderson-2013-universal-relation-ECCC-TR13-190-original.pdf` | ECCC TR13-190, the original | K-03a scout (run 195) |
| `Gavinsky-Meir-Weinstein-Wigderson-2017-universal-relation-ECCC-TR13-190-rev11.pdf` | the same report, revision 11 | K-03a scout (run 195) |
| `Edmonds-Impagliazzo-Rudich-Sgall-2001-communication-circuit-depth-journal-authorcopy-York.pdf` | Edmonds, Impagliazzo, Rudich, Sgall 2001, doi 10.1007/s00037-001-8195-x, an author copy | K-03a scout (run 195) |
| `Koroth-Meir-2018-improved-composition-APPROX-RANDOM-LIPIcs.pdf` | Koroth, Meir 2018, doi 10.4230/LIPIcs.APPROX-RANDOM.2018.48 | K-03a scout (run 195) |
| `Oliveira-Santhanam-2018-hardness-magnification-natural-problems-ECCC-TR18-139.pdf` | Oliveira, Santhanam, ECCC TR18-139, the report version of doi 10.1109/FOCS.2018.00016 | M-04 scout (run 196) |
| `Oliveira-Santhanam-2018-hardness-magnification-natural-problems-FOCS-accepted-WRAP-129369.pdf` | the accepted manuscript of the conference paper, from an institutional repository | M-04 scout (run 196) |
| `Oliveira-Pich-Santhanam-2018-hardness-magnification-near-state-of-the-art-authorpage-users.ox.ac.uk-coml0742-hm.pdf` | Oliveira, Pich, Santhanam, a copy of Sep 2018 on a user page; the owner of the page is not determined | M-04 scout (run 196) |
| `Oliveira-Pich-Santhanam-2018-hardness-magnification-near-state-of-the-art-ECCC-TR18-158-original.pdf` | ECCC TR18-158, the original | M-04 scout (run 196) |
| `Oliveira-Pich-Santhanam-2018-hardness-magnification-near-state-of-the-art-ECCC-TR18-158-rev1.pdf` | the same report, revision 1 | M-04 scout (run 196) |
| `Oliveira-Pich-Santhanam-2019-hardness-magnification-near-state-of-the-art-CCC-LIPIcs.CCC.2019.27.pdf` | the conference version, doi 10.4230/LIPIcs.CCC.2019.27 | M-04 scout (run 196) |
| `Oliveira-Pich-Santhanam-2021-hardness-magnification-near-state-of-the-art-ToC-v017a011.pdf` | the journal version, doi 10.4086/toc.2021.v017a011; the copy read for M-04 | M-04 scout (run 196) |
| `Meir-2020-multiplexor-relation-ECCC-TR19-120-rev2.pdf` | Meir, ECCC TR19-120, revision 2 | K-04 scout (run 197) |
| `Meir-2023-KRW-like-theorem-strong-composition-arXiv2306.00615v5.pdf` | Meir, arXiv 2306.00615v5; the journal version is doi 10.1137/23M158615X | K-04 scout (run 197) |
| `deRezende-Meir-Nordstrom-Pitassi-Robere-2020-KRW-composition-via-lifting-arXiv2007.02740v3.pdf` | de Rezende, Meir, Nordström, Pitassi, Robere, arXiv 2007.02740v3 | K-04 scout (run 197) |
| `Mihajlin-Smal-2021-XOR-KRW-conjecture-CCC-LIPIcs.pdf` | Mihajlin, Smal 2021, doi 10.4230/LIPIcs.CCC.2021.38 | K-04 scout (run 197) |
| `Barak-Kalai-Raz-Vadhan-Vishnoi-2023-works-of-Wigderson-arXiv2307.09524v1.pdf` | Barak, Kalai, Raz, Vadhan, Vishnoi, arXiv 2307.09524v1, an exposition | K-04 scout (run 197) |
| `Chukhin-Kulikov-Mihajlin-2025-STACS-LIPIcs.STACS.2025.26.pdf` | Chukhin, Kulikov, Mihajlin 2025, doi 10.4230/LIPIcs.STACS.2025.26 | K-04 scout (run 197) |

## Received from the owner, 8 Dec 2026 (after checkpoint 9)

Four files, placed in `sources/pdf/` by the owner at about 19:56 and renamed by the
chair. Identified from the first page only; not read. They are the latest versions that
the ruling `ledger/2026-12-08-M-03-chair-1.md` lists as owed. Each identifier is still
to be resolved and compared by the scout who uses the file.

| File in `sources/pdf/` | Name as received | Work, as its first page states it | Serves |
| --- | --- | --- | --- |
| `Chen-Tell-2019-bootstrapping-threshold-circuits-STOC-published-owner-copy.pdf` | `3313276.3316333.pdf` | Chen, Tell, "Bootstrapping results for threshold circuits 'just beyond' known lower bounds", STOC 2019 proceedings text, doi 10.1145/3313276.3316333; 8 pages | the comparison owed for M-02 |
| `Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-57-3-published-owner-copy.pdf` | `1706591.1706594.pdf` | Allender, Koucký, "Amplifying lower bounds by means of self-reducibility", J. ACM, article 14, the published text, doi 10.1145/1706591.1706594; 36 pages | the comparison owed for M-01 |
| `Lipton-Williams-2013-amplifying-circuit-lower-bounds-computational-complexity-22-published-owner-copy.pdf` | `s00037-013-0069-5.pdf` | Lipton, Williams, "Amplifying circuit lower bounds against polynomial time, with applications", comput. complex. 22 (2013), 311 to 343, the published text, doi 10.1007/s00037-013-0069-5; 33 pages | the comparison owed for M-03 |
| `Karchmer-Raz-Wigderson-1995-direct-sum-depth-computational-complexity-5-published-owner-copy.pdf` | `BF01206317.pdf` | Karchmer, Raz, Wigderson, "Super-logarithmic depth lower bounds via the direct sum in communication complexity", comput. complexity 5 (1995), 191 to 204, the printed text (a scan), doi 10.1007/BF01206317; 14 pages | the comparison owed for K-02 |
