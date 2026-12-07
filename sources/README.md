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

Still not held: Dixon and Mortimer, Section 5.2 (H-02); Babai, Cameron, Pálfy 1982
(H-05); the theses of Pakusa and of Schalthöfer (A-08, T-05); Otto 1997 or another
primary source for the inclusion of fixed-point logic with counting in
$C^\omega_{\infty\omega}$ (T-02); the LICS 2020 text of Bodirsky, Pakusa, Rydval (T-05).

### Second delivery, 7 Dec 2026, about 16:15

| File in `sources/pdf/` | Work, as its first page states it | Serves |
| --- | --- | --- |
| `Schalthoefer-2019-PhD-thesis-choiceless-computation-and-logic-RWTH-780280.pdf` | Schalthöfer, dissertation, RWTH Aachen, examined 24 Jan 2019 | A-08 |
| `Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf` | Pakusa, dissertation, RWTH Aachen, examined 7 Dec 2015 | A-08, T-05, T-07 |
| `Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf` | Dixon, Mortimer, Permutation Groups; a scan with a text layer | H-08 |
| `Palfy-1982-polynomial-bound-orders-primitive-solvable-groups-JAlgebra77.pdf` | Pálfy, J. Algebra 77 (1982) 127–137. This is not Babai, Cameron, Pálfy 1982, which H-05 named | H-09 decides whether it serves |
