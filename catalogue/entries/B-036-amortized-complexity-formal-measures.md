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
| Source of the lemma | Robere, Zuiddam, ECCC TR21-035; FOCS 2021, doi 10.1109/FOCS52979.2021.00079 (matched in run 2; proceedings dated 2022). Read depth: sections (printed pp. 1–6, 24, 25) |
| Structure class | $S_b$: functions with $\max_\mu\mu(f)\le b$. Free of codes once the measures are given; the measures are defined by the gate set |
| Obstruction | None: the paper proves no lower bound ("none yet" in E9 stands). *Run 2 (audit defect 4):* the linear upper bound below belongs in Reach, not here |
| Source of the obstruction | Not applicable (no obstruction) |
| Resulting bound | No lower bound |
| Known upper bound | Corollary 1.4 for comparator circuits; Potechin 2017 for branching programs (as cited, p. 6; not read) |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read; proofs not read) |
| Oracle test | *Revised in run 2 (audit defect 8).* Reading as in B-030: the gate set may contain a gate for a fixed oracle function. Lemma: survives: Theorem 1.2 holds for any finite gate set (derived from its statement, printed p. 4). Obstruction: not applicable (there is none) |
| Natural-proofs test | Not determined. Membership in $S_b$ is the value of a linear program over all functions on $n$ bits; its size and the largeness of the complement were not examined |
| Unique-witness test | *Revised in run 2 (audit defect 9).* (a) Not applicable: the extension is a Boolean function, with no witnesses. (b) There is no obstruction. (c) Not applicable |
| Cost-sensitivity test | Not a bound; an identity. For comparator circuits the amortized cost is $O(n)$ for every $f$, so measures of that model cannot exceed linear (Theorem 1.3) |
| Reach | *Rewritten in run 2 (audit defect 4).* Formulas: $F(f)=\max_\mu\mu(f)$, the classical identity, and amortized formula size equals formula size (printed pp. 3, 5). Comparator circuits: every submodular measure is $O(n)$ (Theorem 1.3, printed p. 5, Razborov 1992), so amortized comparator circuit size is $O(n)$ (Corollary 1.4, printed p. 6). Circuits with fan-out (**printed p. 24**): in the Boolean circuit model with AND and OR gates of fan-out two "the asymptotic rank becomes trivial": results can be copied at low cost, so $\tilde R(f)=0$ for every $f$. Nothing for unrestricted circuits |
| Codes for the synthesis | Structure: a dual certificate (measure). Obstruction: none; the duality limits measures. Cluster: duality, asymptotic spectra |
| Lean statement | Not attempted. The formula case ($F(f)=\max_\mu\mu(f)$, by induction, p. 3) is short and looks formalizable |
| Unverified steps | The proofs of Theorems 1.2, 3.1, 3.5. Razborov's Theorem 1.3. Revision 1 of the report not compared |
| Sources | `sources/pdf/Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf` (revision 0, sections) |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; failed `ledger/2026-12-07-Z-06-auditor-1.md` (defects 4, 8, 9); revised `ledger/2026-12-07-Z-06-scout-2.md`; not audited since |
