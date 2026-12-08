# B-032: alternation trading against SAT in small space ($c<2\cos(\pi/7)$)

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 4). Numbers are those of
ECCC TR07-036 and of the Buss–Williams journal preprint.

| Field | Content |
| --- | --- |
| Setting | Time-space lower bounds for SAT (NP-complete) on deterministic machines |
| Code class and cost | Deterministic random-access machines; cost: time $n^c$ with space $n^{o(1)}$ (the class $\mathrm{DTS}[n^c]$). Uniform |
| Extension | The language SAT (also MOD$_p$-SAT). Decision |
| Invariance or regularity | None |
| Cost-to-structure lemma | Speedup, **Theorem 6.1** (p. 9; credited to Nepomnjaščiĭ 1970, Kannan 1984): $\mathrm{DTISP}[T,S]\subseteq\Sigma_2\mathrm{TIME}[(TS)^{1/2}]$, and $\mathrm{DTISP}[T,S]\subseteq(\exists BS)(\forall\log(BS))\mathrm{DTISP}[T/B,S]$. Conditional Speedup, **Theorem 11.1** (p. 23, from Williams 2005): if $\mathrm{NTIME}[n]\subseteq\mathrm{DTS}[n^c]$ with $c<2$, then for $d<c/(c-1)$, $\mathrm{DTS}[n^d]\subseteq(\exists n^{1+o(1)})(\forall\log n)\mathrm{DTS}[n^{1+o(1)}]$ and dually. Step that uses the cost: the hypothesis removes one quantifier at the price $n^{bc}$ (Quantifier Removal, p. 17); small space keeps the guessed configurations short |
| Source of the lemma | Williams, ECCC TR07-036; Comput. Complexity 17 (2008) 179–219, doi 10.1007/s00037-008-0248-y (resolved). Read depth: sections (pp. 1–3, 9, 16–19, 23) |
| Structure class | $S$: languages whose time-space bounded computations admit the alternating speedups above. Stated relative to machines, not free of codes |
| Obstruction | A time hierarchy for $\Sigma_2$ (Theorem 7.1, p. 18, folklore): the hypothesis would give $\Sigma_2\mathrm{TIME}[n^k]\subseteq\Sigma_2\mathrm{TIME}[n^{k-\delta}]$ |
| Source of the obstruction | Williams, Theorem 7.1 (p. 18), stated as folklore, no proof given there |
| Resulting bound | **Theorem 7.3** (p. 19): $\mathrm{NTIME}[n]\not\subseteq\mathrm{DTS}[n^c]$ for every $c\ge1$ with $c^3-c^2-2c+1<0$. **Theorem 1.2** (p. 3): SAT needs time $\Omega(n^c)$ on RAMs with space $n^{o(1)}$, for those $c$; the bound is $n^{1.8019\ldots}$. Buss–Williams (p. 4): equivalently $c<2\cos(\pi/7)$ |
| Known upper bound | Not recorded |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read; the appendix induction not read) |
| Oracle test | *Revised in run 2 (audit defect 8).* Reading: relativization in the standard sense, machines with access to an oracle $A$ (time and space as before, queries on a query tape). Lemma (Theorem 6.1, Theorem 11.1): not determined; no source read discusses it, and whether the query tape fits the space bound $n^{o(1)}$ is the point that would need checking. Obstruction (the $\Sigma_2$ hierarchy, Theorem 7.1): not determined in a source read |
| Natural-proofs test | Not applicable, because the codes are uniform machines and the structure class is not a property of a truth table |
| Unique-witness test | (a) SAT instances have any number of witnesses. (b) The obstruction is a diagonalization over the whole language. (c) Not determined. Theorem 1.2 covers MOD$_p$-SAT for all primes but at most one, via parsimonious reductions (p. 3); a unique-SAT form was not read |
| Cost-sensitivity test | $b(n)=n^c$, $c<2\cos(\pi/7)\approx1.8019$, space $n^{o(1)}$. Not a no-go |
| Reach | Buss–Williams **Theorem 1.1** (p. 5): the inference rules R0–R2, which formalize all known alternation-trading proofs of this type, derive a contradiction only for $c<2\cos(\pi/7)$; Theorem 5.5 (p. 31): a refutation exists iff $c<2\cos(\pi/7)$. The method stops there for space $n^{o(1)}$ |
| Codes for the synthesis | Structure: speedup by alternation. Obstruction: diagonalization (hierarchy). Cluster: indirect diagonalization |
| Lean statement | Not attempted |
| Unverified steps | The induction in the appendix of TR07-036. Theorem 7.1's proof. The journal numbering of Williams 2008. Theorems 3.25, 5.5 of Buss–Williams: statements located, proofs not read |
| Sources | `sources/pdf/Williams-2007-time-space-tradeoffs-counting-NP-modulo-integers-ECCC-TR07-036.pdf` (sections). Buss, Williams, Comput. Complexity 24 (2015) 533–600, doi 10.1007/s00037-015-0104-9 (resolved); journal preprint from Buss' page, `sources/pdf/Buss-Williams-2015-limits-alternation-trading-proofs-journal-preprint-Buss-page.pdf` (pp. 1–5; Theorem 1.1 on p. 5). Williams, *Alternation-trading proofs, linear programming, and lower bounds*, arXiv 1001.0746 (resolved), saved, not read |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; audit `ledger/2026-12-07-Z-06-auditor-1.md` (defects 8, 11); revised `ledger/2026-12-07-Z-06-scout-2.md`; not audited since |
