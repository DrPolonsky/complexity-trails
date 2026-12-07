# B-030: gate elimination against affine dispersers ($B_2$ circuits, $3.1n-o(n)$)

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 1). Numbers are those of the
ECCC report TR21-023 (revision 0) and of the MFCS 2016 paper. "Derived" marks an argument
of this project.

| Field | Content |
| --- | --- |
| Setting | Lower bounds on the size of general Boolean circuits for an explicit function in P. No complete problem is used |
| Code class and cost | $B_2$ circuits: fan-in 2, each gate any function $\mathbb F_2^2\to\mathbb F_2$ (Li–Yang §1.1, p. 2). Cost: number of gates. Non-uniform |
| Extension | A Boolean function $\mathbb F_2^n\to\mathbb F_2$. Decision |
| Invariance or regularity | None imposed on the function. The proof uses closure of the class under substitutions (affine and read-once quadratic), i.e. restriction to rdq-sources (Definition 2.2, p. 8) |
| Cost-to-structure lemma | The project's reading, as the contrapositive of **Theorem 1.1** (p. 2): if a $B_2$ circuit for $f$ has fewer than $3.1n-o(n)$ gates, then $f$ is constant on some affine subspace of dimension $d$, for the sublinear $d$ of the disperser. The source proves: the measure $\mu=g+\alpha_Ii+\alpha_Qq+\alpha_\phi\Phi$ (Definition 3.6, p. 14) satisfies $\mu(C,P,\emptyset)\ge\delta(n-2d-2)$ (Theorem 4.1, p. 18), because while $f$ is non-constant on the current rdq-source one can make 1 to 3 substitutions with measure drop at least $\delta$ each. The potential is at most $n/2+5d/2$ (Corollary 3.8, p. 15, from Lemma 3.7 of Find et al.). Theorem 3.9 (p. 15) turns this into $\lvert C\rvert\ge(\delta-\alpha_\phi/2-\alpha_I)n-o(n)$; the LP on p. 19 gives $\delta=12.8$, $\alpha_I=9.6$, $\alpha_\phi=0.2$, hence $3.1n-o(n)$. Step that uses the cost: each substitution removes enough gates (measured by $\mu$); the number of substitutions is $n-2d-2$ (Proposition 2.4, p. 10) |
| Source of the lemma | Li, Yang, ECCC TR21-023 (2021); STOC 2022, doi 10.1145/3519935.3519976 (resolved). Read depth: sections (pp. 1–2, 7–10, 13–15, 18–19); the case analysis of §4.1 not read |
| Structure class | $S$: functions constant on some affine subspace of dimension $d$ of $\mathbb F_2^n$. Free of codes |
| Obstruction | An affine disperser for sublinear dimension (Definition 2.1, p. 7): not constant on any $d$-dimensional affine subspace. Explicit, polynomial-time constructions exist (p. 7, citing Li 2011, Ben-Sasson–Kopparty 2012, Li 2015; not read). Not conditional |
| Source of the obstruction | As cited on p. 7 of Li–Yang; the constructions were not read |
| Resulting bound | Theorem 1.1 (p. 2): size at least $3.1n-o(n)$ |
| Known upper bound | Not recorded for the dispersers used |
| Status in the literature | Proved in print |
| Status in the project | sourced (sections): Theorem 1.1, Definitions 2.1, 2.2, 3.6, Propositions 2.3, 2.4, Theorems 3.9, 4.1 read. The contrapositive form: derived (one line) |
| Oracle test | Reading (the project's): circuits may also use gates for a fixed oracle language $A$. Lemma: does not survive when $A$ computes the disperser (one gate suffices; derived). Obstruction: survives (a property of $f$ alone). Under this reading the bound measures the basis $B_2$ |
| Natural-proofs test | Not determined. Naive membership test for $S$ from the truth table enumerates affine subspaces of dimension $d$: about $N^{d+1}$ for $N=2^n$, not polynomial when $d$ grows (derived). Largeness not examined. Golovnev et al. 2016, §4 (p. 46:10): if subexponentially strong one-way functions exist, gate elimination with measures computable in time $2^{O(n)}$ and effectively enumerable substitutions proves at most $O(n)$ for large classes (read) |
| Unique-witness test | (a) Not applicable: the extension is a Boolean function, with no witnesses. (b) The obstruction lives in one function (one per $n$). (c) Not applicable |
| Cost-sensitivity test | $b(n)=3.1n-o(n)$. Not a no-go: every function has circuits of size $O(2^n/n)$ (from memory, not read here) |
| Reach | For unrestricted circuits: linear only. Golovnev, Hirsch, Knop, Kulikov 2016, Theorem 3 (p. 46:7), Theorem 5 (p. 46:8), Corollary 7 (p. 46:9): with $m$ substitutions per step and any subadditive measure, gate elimination proves only $O(n)$ for functions $h\circ g$ with suitable gadgets $g$. A limit of this formalization, not of every argument |
| Codes for the synthesis | Structure: restriction (constant on a subspace). Obstruction: pseudo-randomness of one explicit function (dispersers). Cluster: restriction method |
| Lean statement | Not attempted. The contrapositive is a statement about finite functions and circuits; the case analysis is long |
| Unverified steps | Lemma 3.7 (from Find et al. 2016, not read). The case analysis of §4.1. The constructions of dispersers. The source's proof of Theorem 4.1 cites "Lemma 2.3" for what is Proposition 2.4. A later $3.5n$ bound was reported by a secondary source and not found |
| Sources | Li, Yang, ECCC TR21-023, `sources/pdf/Li-Yang-2021-3.1n-circuit-lower-bounds-affine-dispersers-ECCC-TR21-023.pdf`, numbering of the report, sections. Golovnev, Hirsch, Knop, Kulikov, MFCS 2016, doi 10.4230/LIPIcs.MFCS.2016.46 (resolved at DataCite), `sources/pdf/Golovnev-Hirsch-Knop-Kulikov-2016-limits-gate-elimination-MFCS-LIPIcs.pdf`, sections (46:1–46:3, 46:6–46:10); journal version JCSS 96 (2018), doi 10.1016/j.jcss.2018.04.005, not opened |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; not audited |
