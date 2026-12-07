# B-034: low degree polynomials are stable; the multi-OGP of random $k$-SAT

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 6). Numbers are those of
arXiv 2106.02129v3; pages are PDF pages.

| Field | Content |
| --- | --- |
| Setting | Finding a satisfying assignment of a uniformly random $k$-SAT formula with $n$ variables and $m=\lfloor\alpha n\rfloor$ clauses. Average case |
| Code class and cost | Random polynomials $f\colon\mathbb R^N\times\Omega\to\mathbb R^n$ of degree $D$ in the one-hot encoding of the formula ($N=2kmn$), with $E\lVert f\rVert^2\le\gamma n$; output rounded coordinate-wise ($\ge1$ true, $\le-1$ false, else error). Cost: degree $D$ |
| Extension | A map from formulas to assignments. Selector (of a near-satisfying assignment) |
| Invariance or regularity | Stability along the interpolation path: resampling one literal at a time |
| Cost-to-structure lemma | **Proposition 6.3** (p. 26): for a deterministic degree-$D$ polynomial, $\sum_{j=1}^{km}\lambda_j\le4D/c$, where $\lambda_j$ is the probability that resampling the $j$-th literal is a $c$-bad step. **Proposition 6.2** (p. 26): with probability at least $(2n)^{-4Dk/c}$ no step of the path is $c$-bad. The text after Theorem 2.6 (p. 7): this smoothness is the only property of low degree used. Step that uses the cost: the bound $4D/c$ comes from the degree through the orthogonal decomposition of functions on product measures (p. 26, citing O'Donnell's book, ch. 8.3); proof not read |
| Source of the lemma | Bresler, Huang, arXiv 2106.02129v3 (resolved); FOCS 2021, doi 10.1109/FOCS52979.2021.00038. Read depth: sections (pp. 1, 6–8, 16, 26); proofs of §6 not read |
| Structure class | $S_D$: maps from formulas to assignments that are stable along interpolation paths in the sense of Proposition 6.2. Stated relative to the input distribution; free of codes |
| Obstruction | The ensemble multi-overlap gap property: Proposition 4.7(c) (p. 16) holds with probability $1-\exp(-\Omega(n))$, and Proposition 4.6 (p. 16): the events valid, consecutive, independent and OGP cannot hold together. Not conditional |
| Source of the obstruction | The same paper, Propositions 4.6, 4.7; proofs in §§4.5, 5, not read. The general mechanism: Gamarnik, PNAS 118 (2021), doi 10.1073/pnas.2108492118 (resolved), arXiv 2109.14409v1 pp. 11–12 (informal) |
| Resulting bound | **Theorem 2.6** (p. 7): for $\kappa>\kappa^*\approx4.911$, $\alpha=\kappa2^k\log k/k$, $k\ge k^*(\kappa)$, $n\ge n^*$, $D\le C_1n/(\gamma\log n)$ and $\delta\le\exp(-C_2\gamma D\log n)$, no random degree-$D$ polynomial $(\delta,\gamma,\eta,\nu)$-solves random $k$-SAT (Definition 2.5, p. 6) |
| Known upper bound | Theorem 2.14 (p. 8, statement seen): at density $(1-\varepsilon)2^k\log k/k$ low degree polynomials and local algorithms succeed (simulating Fix). Not read in full |
| Status in the literature | Proved in print |
| Status in the project | sourced (statements read; proofs not read) |
| Oracle test | Not applicable, because the codes are polynomials of bounded degree, not machines with oracle access |
| Natural-proofs test | Not applicable, because the target is a search problem on a distribution, not a function given by a truth table |
| Unique-witness test | (a) At these densities a random formula has many satisfying assignments w.h.p. (the abstract: they exist up to density $2^k\log2-O(1)$); symmetry does not force the number. (b) The obstruction lives in the geometry of solution sets across correlated instances (the ensemble), so in the family. (c) Not determined |
| Cost-sensitivity test | $b(n)$: degree up to $C_1n/(\gamma\log n)$, success probability at least $1-\exp(-C_2\gamma D\log n)$. Not a no-go: the authors note (p. 7) that the theorem rules out only very high success probability |
| Reach | Average case only. Low degree polynomials; local algorithms by a separate theorem (Theorem 2.13, p. 8). Neither source read mentions XOR-SAT, Gaussian elimination or linear algebra: E9's "blind to linear algebra" is unsourced here |
| Codes for the synthesis | Structure: stability (Lipschitz-like). Obstruction: overlap gap (geometry of solutions). Cluster: average case |
| Lean statement | Not attempted |
| Unverified steps | §§5–6 proofs; Lemma 4.1 (random to deterministic); the value $\kappa^*\approx4.911$ (Appendix A, not read) |
| Sources | `sources/pdf/Bresler-Huang-2021-random-kSAT-low-degree-polynomials-arXiv2106.02129v3.pdf` (sections). `sources/pdf/Gamarnik-2021-overlap-gap-property-geometric-barrier-arXiv2109.14409v1.pdf` (pp. 11–12, and a text search). Gamarnik, Jagannath, Wein, arXiv 2004.12063 (resolved; title *Hardness of random optimization problems for Boolean circuits, low-degree polynomials, and Langevin dynamics*), saved, not read |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; not audited |
