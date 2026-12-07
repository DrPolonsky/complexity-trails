# B-031: the easy witness lemma with circuit-analysis algorithms (NEXP, NQP against ACC∘THR)

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 3). Numbers are those of the
copies read: the IKW author copy, the Williams author copy, the Murray–Williams ECCC report.

| Field | Content |
| --- | --- |
| Setting | Lower bounds for non-uniform circuits against nondeterministic exponential or quasi-polynomial time |
| Code class and cost | Hypothesis side: unrestricted Boolean circuits deciding a NEXP (or NP, NQP) language; cost: size, polynomial ($n^k$ for NP). Obstruction side: circuits of a class $\mathcal C$ (ACC, ACC∘THR); the analysing codes are satisfiability (or gap-UNSAT) algorithms acting on $\mathcal C$-circuits, cost: running time against $2^n$ |
| Extension | A language (decision); the lemma speaks of its witnesses (search) |
| Invariance or regularity | None |
| Cost-to-structure lemma | IKW **Theorem 31** (author copy, p. 14): if $\mathrm{NEXP}\subset\mathrm{P/poly}$ then for every language $L$ [printed "EXP"; the text before it says NEXP] there is $d$ such that every sufficiently large $x\in L$ has a witness that is the truth table of a Boolean circuit of size $n^d$. Murray–Williams **Lemma 1.2** (p. 3): there is $c$ such that if $\mathrm{NP}\subset\mathrm{SIZE}[n^k]$ then every $L\in\mathrm{NP}$ has witness circuits of size $n^{ck^3}$; Lemma 1.3, the analogue for NQP. Step that uses the cost: the proofs go through $\mathrm{NEXP}=\mathrm{MA}$ (IKW Theorem 23) and hardness–randomness; not read |
| Source of the lemma | IKW, JCSS 65 (2002), doi 10.1016/S0022-0000(02)00024-7 (resolved); author copy, pp. 13–14 read as images. Murray–Williams, ECCC TR17-188; STOC 2018, doi 10.1145/3188745.3188910; pp. 1–3 read |
| Structure class | $S$: classes of languages all of whose verifiers have witnesses of small circuit complexity ("small witness circuits"). A property of a class; stated relative to circuits, so not free of codes |
| Obstruction | A faster-than-exhaustive algorithm for $\mathcal C$-SAT (or a nondeterministic algorithm for GAP-$\mathcal C$-UNSAT) together with the nondeterministic time hierarchy. Williams **Theorem 1.3** (p. 5): if $\mathcal C$-SAT on $n$ variables and size $n^c$ runs in $O(2^n/n^k)$ for every $c$, then $\mathrm{NTIME}[2^n]$ lacks polynomial-size $\mathcal C$-circuits. Williams **Theorem 4.5** (p. 17): depth-$d$ ACC SAT in $2^{n-\Omega(n^\delta)}$ for size $2^{n^\varepsilon}$ |
| Source of the obstruction | Williams, J. ACM 61(1) (2014), doi 10.1145/2559903 (resolved); author copy, statements on pp. 5, 8, 17, 19 read; proofs not read |
| Resulting bound | Williams Theorem 1.1 (p. 5): $\mathrm{NTIME}[2^n]$ has no polynomial-size ACC circuits. Murray–Williams (abstract): for every $k$, NQP has no $n^{\log^k n}$-size ACC∘THR circuits |
| Known upper bound | Not recorded |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read in full text; proofs not read) |
| Oracle test | Not determined: whether the lemma and the composed argument relativize was not checked in the sources read |
| Natural-proofs test | Not applicable to the lemma, because $S$ is a property of a class of languages, not of one function's truth table. Whether the composed lower bound is natural was not examined |
| Unique-witness test | (a) Witnesses are central; their number is not fixed. (b) The lemma is about every yes-instance of every verifier, so about the family. (c) Not determined: no unique-witness form was read |
| Cost-sensitivity test | $b(n)$: polynomial (Williams), $n^{\log^k n}$ (Murray–Williams). Not a no-go: at each input length $n$ every language has circuits of size $O(2^n/n)$ (from memory, not read here) |
| Reach | The lemma holds for unrestricted circuits. The obstruction is available up to ACC∘THR. A SAT algorithm beating $2^n$ by a superpolynomial factor for general circuits would give NEXP $\not\subset$ P/poly (Williams Theorem 1.3 with $\mathcal C$ = all circuits) |
| Codes for the synthesis | Structure: compressibility of witnesses. Obstruction: algorithm plus diagonalization (hierarchy). Cluster: algorithms to lower bounds |
| Lean statement | Not attempted; needs a formal theory of NEXP, MA and circuits |
| Unverified steps | IKW Theorems 12, 13, 23, Lemma 17, Corollary 9. The "EXP" in Theorem 31 of the author copy; journal text not checked. Williams' SAT algorithm and Theorem 3.2's proof. The ACC∘THR SAT algorithm (Williams STOC 2014), not opened |
| Sources | IKW author copy `sources/pdf/Impagliazzo-Kabanets-Wigderson-2002-easy-witness-JCSS-authorcopy-Kabanets-page.pdf` (pp. 13–14, images). Williams author copy `sources/pdf/Williams-2014-nonuniform-ACC-lower-bounds-JACM-authorcopy-Williams-page.pdf` (sections). Murray–Williams `sources/pdf/Murray-Williams-2018-NQP-easy-witness-lemma-ECCC-TR17-188.pdf` (pp. 1–3); SICOMP 2020 version doi 10.1137/18M1195887, not opened |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; not audited |
