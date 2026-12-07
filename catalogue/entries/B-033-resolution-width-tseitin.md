# B-033: short resolution refutations are narrow; Tseitin formulas on expanders

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 5). Numbers are those of ECCC
TR99-022 (1999); the JACM 2001 numbering was not compared.

| Field | Content |
| --- | --- |
| Setting | Lower bounds on the length of resolution refutations of unsatisfiable CNF formulas |
| Code class and cost | Resolution refutations (general and tree-like); cost: number of clauses $S$ (or $S_T$). The refutation is a code of the fact "$\mathcal F$ is unsatisfiable" |
| Extension | The refuted formula: a proof of unsatisfiability. Decision (of the co-NP question, on one instance) |
| Invariance or regularity | Closure under restriction: setting a literal maps a refutation of $\mathcal F$ to one of $\mathcal F\restriction_\rho$ (used in Lemma 3.2, p. 8) |
| Cost-to-structure lemma | **Theorem 3.2** (p. 8): $w(\mathcal F\vdash0)\le w(\mathcal F)+O(\sqrt{n\ln S(\mathcal F)})$, $n$ the number of variables. **Theorem 3.1** (p. 8): $w(\mathcal F\vdash0)\le w(\mathcal F)+\log S_T(\mathcal F)$. Step that uses the cost: with $d=\lceil\sqrt{2n\ln S}\rceil$, some literal lies in at least a $d/2n$ fraction of the clauses of width above $d$; restricting by it kills them, and induction on their number and on $n$, with Lemma 3.2, bounds the width |
| Source of the lemma | Ben-Sasson, Wigderson, J. ACM 48 (2001) 149–169, doi 10.1145/375827.375835 (resolved); ECCC TR99-022 read, pp. 1, 3, 4, 7–10 (images) |
| Structure class | $S_b$: formulas with a refutation of width at most $w(\mathcal F)+O(\sqrt{n\ln b})$. Stated relative to refutations, not free of codes |
| Obstruction | **Theorem 4.1** (p. 10): for a connected graph $G$ and an odd-weight charge $f$, $w(\tau(G,f)\vdash0)\ge e(G)$, the least number of edges leaving a set of between $\lvert V\rvert/3$ and $2\lvert V\rvert/3$ vertices (Definition 4.2). The invariant: the odd total charge, which makes $\tau(G,f)$ unsatisfiable (Definition 4.1, p. 9); the project's reading: the class of the charge in the cokernel of the boundary map (`STATE.md` E1). Not conditional |
| Source of the obstruction | The same paper, Theorem 4.1; proof in §6.1, not read |
| Resulting bound | **Corollary 3.2** (p. 9): $S(\mathcal F)=\exp(\Omega((w(\mathcal F\vdash0)-w(\mathcal F))^2/n))$. **Corollary 4.1** (p. 10, credited to Urquhart 1987): for a 3-regular connected expander, $S(\tau(G,f))=2^{\Omega(\lvert\tau(G,f)\rvert)}$ (run 1 wrote $\lvert V(G)\rvert$; equivalent for 3-regular graphs, since $\lvert V\rvert\le\lvert\tau(G,f)\rvert\le4\lvert V\rvert$ by Lemma 4.1, but not the source's form) |
| Known upper bound | Not recorded |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read in full text; the proof of Theorem 4.1 not read) |
| Oracle test | Not applicable, because the codes are refutations in a fixed proof system, not machines with oracle access |
| Natural-proofs test | Not applicable, because the object is a CNF formula and its refutations, not a function given by a truth table |
| Unique-witness test | (a) $\tau(G,f)$ with odd charge has no satisfying assignment; with even charge it has $2^{\lvert E\rvert-\lvert V\rvert+1}$, the cycle space (derived from E1, not from this source). (b) The obstruction lives in the family: the total charge, a cokernel class. (c) On the subfamily with at most one witness (odd charge, zero witnesses) the bound stands, since all instances of Corollary 4.1 are of that kind; the test is uninformative here |
| Cost-sensitivity test | $b(n)=2^{\Omega(n)}$ for Tseitin formulas on expanders. Not a no-go: exhaustive tree-like refutations have size $2^{O(n)}$ (derived) |
| Reach | Resolution only, as read. Stronger proof systems: not read. For unrestricted proof systems no analogue is known to the sources read |
| Codes for the synthesis | Structure: width (locality of clauses). Obstruction: expansion of the graph; twist in a cokernel. Cluster: proof complexity; the twist |
| Lean statement | Not attempted. Theorem 3.1 (tree-like) is a short induction and looks formalizable |
| Unverified steps | §6.1 (proof of Theorem 4.1). Urquhart 1987 not opened. The JACM numbering. The count of witnesses for even charge (derived) |
| Sources | `sources/pdf/Ben-Sasson-Wigderson-1999-short-proofs-are-narrow-ECCC-TR99-022.pdf`, no text layer, pages read as images. Urquhart, J. ACM 34 (1987) 209–219, doi 10.1145/7531.8928 (resolved), not opened |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; audit `ledger/2026-12-07-Z-06-auditor-1.md` (defect 12); revised `ledger/2026-12-07-Z-06-scout-2.md`; not audited since |
