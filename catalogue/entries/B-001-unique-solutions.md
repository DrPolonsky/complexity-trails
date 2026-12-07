# B-001: unique-solution linear systems against counting logic

| Field | Content |
| --- | --- |
| Setting | Solvability of linear systems over $\mathbb{F}_2$ with at most one solution; inside polynomial time |
| Code class and cost | Formulas of fixed-point logic with counting; cost is the number $k$ of variables of the equivalent formula of infinitary counting logic |
| Extension | A query on unordered structures that encode systems |
| Naturality | Invariance under isomorphism, forced by the model |
| Cost-to-structure lemma | A query definable with $k$ variables is invariant under $C^k$-equivalence |
| Structure class | Queries constant on $C^k$-equivalence classes |
| Obstruction | Over an odd, $2k$-meager hypergraph, the two feet of a segment of a multipede are $C^k$-equivalent, while the unique solution of the feet-system tells them apart |
| Status | derived on 6 Dec 2026; steps 2 and 3 computed; step 4 sourced in part; audit pending (T-01, T-03) |
| Oracle test | The lemma survives any oracle on the numeric sort: the structure is forced by the model |
| Natural-proofs test | not determined |
| Unique-witness test | Passes by construction. The solution set is a point or empty; the obstruction is the class of the right-hand side in the cokernel |
| Cost-sensitivity test | Holds for every $k$, with hypergraphs growing in $k$: a bound for the logic, not a no-go for the object. For square nonsingular systems the object is definable |
| Reach | None for unrestricted code: with an order, elimination solves the system |
| Codes for the synthesis | Structure: symmetry. Obstruction: twist in a cokernel. Cluster: symmetry |
| Lean statement | Blocked on library step L6 |
| Sources | Gurevich and Shelah 1996, doi 10.2307/2275675, arXiv math/9411236: definitions and Theorems 3.1, 4.1 through summaries of the full text; Lemma 4.2 without its first line. Dawar and others 2013, doi 10.2168/LMCS-9(4:12)2013: summary of the full text |
| Entered by, audited by | Planning session of 6 Dec 2026; not audited |

See `STATE.md`, item E2, for the argument, and `checks/unique_solution_check.py` for
the computation.
