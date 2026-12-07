# B-036: amortized circuit complexity equals the best formal complexity measure

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 8). Numbers are those of ECCC
TR21-035, revision 0; page numbers are the printed ones (PDF page minus 2).

| Field | Content |
| --- | --- |
| Setting | Lower bounds for circuit models through formal complexity measures |
| Code class and cost | A family $\mathcal F$ of Boolean circuits built from a finite gate set $G$; size: the number of copies of input literals (footnote 4, p. 4: the standard measure for models that cannot copy intermediate results: formulas, branching programs, comparator circuits). Amortized size $\tilde{\mathcal F}(f)=\lim_m\mathcal F(m\cdot f)/m$ |
| Extension | A Boolean function. Decision |
| Invariance or regularity | Monotonicity under the gates of $G$ |
| Cost-to-structure lemma | **Theorem 1.2** (p. 4): $\tilde{\mathcal F}(f)=\max_{\mu\in X_{\mathcal F}}\mu(f)$, where $X_{\mathcal F}$ are the functions $\mu\ge0$ with $\sum_i\mu(g_i)\le\sum_i\mu(f_i)$ for each gate taking $f_1,\dots,f_m$ to $g_1,\dots,g_n$, and $\mu(\ell)\le1$ for literals. Theorem 3.1 (p. 25) is the general form. Proof: linear programming duality (Theorem 3.4), a semigroup case of Strassen's duality; not read |
| Source of the lemma | Robere, Zuiddam, ECCC TR21-035; FOCS 2021, doi 10.1109/FOCS52979.2021.00079 (Crossref, proceedings dated 2022). Read depth: sections (pp. 1–6, 25) |
| Structure class | $S_b$: functions with $\max_\mu\mu(f)\le b$. Free of codes once the measures are given; the measures are defined by the gate set |
| Obstruction | None in the paper as a lower bound. The paper's consequence is a limit: **Theorem 1.3** (p. 5, Razborov 1992): every submodular measure is $O(n)$; hence **Corollary 1.4** (p. 6): amortized comparator circuit size is $O(n)$ for every $f$ |
| Source of the obstruction | Razborov 1992, as quoted (not opened) |
| Resulting bound | No lower bound. Corollary 1.4: an upper bound, $\widetilde{CC}(f)=O(n)$ |
| Known upper bound | Corollary 1.4 for comparator circuits; Potechin 2017 for branching programs (as cited, p. 6; not read) |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read; proofs not read) |
| Oracle test | Not applicable, because the models are fixed circuit families without oracle access |
| Natural-proofs test | Not determined. Membership in $S_b$ is the value of a linear program over all functions on $n$ bits; its size and the largeness of the complement were not examined |
| Unique-witness test | Not applicable: the extension is a Boolean function without witnesses |
| Cost-sensitivity test | Not a bound; an identity. For comparator circuits the amortized cost is $O(n)$ for every $f$, so measures of that model cannot exceed linear (Theorem 1.3) |
| Reach | Formulas: the identity is the classical one for formula size, and amortized formula size equals formula size (pp. 3, 5). Comparator circuits and branching programs: amortized size only. Circuits with fan-out: not determined in this run |
| Codes for the synthesis | Structure: a dual certificate (measure). Obstruction: none; the duality limits measures. Cluster: duality, asymptotic spectra |
| Lean statement | Not attempted. The formula case ($F(f)=\max_\mu\mu(f)$, by induction, p. 3) is short and looks formalizable |
| Unverified steps | The proofs of Theorems 1.2, 3.1, 3.5. Razborov's Theorem 1.3. Revision 1 of the report not compared |
| Sources | `sources/pdf/Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf` (revision 0, sections) |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; not audited |
