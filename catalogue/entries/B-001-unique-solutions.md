# B-001: unique-solution linear systems against counting logic

Brought into the revised template on 7 Dec 2026 (Z-01, second run). No claim and no
status was changed. Fields that the original entry did not fill say so. Content that the
original entry did not contain is marked "added in run 2" or "added in run 3".

| Field | Content |
| --- | --- |
| Setting | Solvability of linear systems over $\mathbb{F}_2$ with at most one solution; inside polynomial time |
| Code class and cost | Formulas of fixed-point logic with counting; cost is the number $k$ of variables of the equivalent formula of infinitary counting logic |
| Extension | A query on unordered structures that encode systems. *Added in run 2, not recorded in the original entry; corrected in run 3:* the Setting names solvability, a decision. `STATE.md` E2 states Proposition U also for the solution ("Nor does one define the solution"), a selector, and the charter's T4 names that proposition as a selector candidate. The original entry does not say which form it records |
| Invariance or regularity | Invariance under isomorphism, forced by the model |
| Cost-to-structure lemma | A query definable with $k$ variables is invariant under $C^k$-equivalence |
| Source of the lemma | Not named in the original entry. *Added in run 2, corrected in run 3:* see B-002. There the invariance holds by the definition of $C^k$-equivalence, and Hella's theorem, as restated by Atserias, Bulatov and Dawar, characterizes that equivalence by the bijective pebble game |
| Structure class | Queries constant on $C^k$-equivalence classes. *Added in run 2, not recorded in the original entry:* free of codes when the equivalence is read through the bijective game (see B-002) |
| Obstruction | Over an odd, $2k$-meager hypergraph, the two feet of a segment of a multipede are $C^k$-equivalent, while the unique solution of the feet-system tells them apart |
| Source of the obstruction | Gurevich and Shelah 1996: definitions, Theorems 3.1 and 4.1 through summaries of the full text; Lemma 4.2 without its first line (from the Sources row). The feet-system and the argument: `STATE.md` E2, the project's own |
| Resulting bound | Proposition U, `STATE.md` E2 (the project's own) |
| Known upper bound | Not recorded |
| Status in the literature | The project's own, as recorded. Whether it is in print is open (`STATE.md` Q2; issue T-05) |
| Status in the project | derived on 6 Dec 2026; steps 2 and 3 computed; step 4 sourced in part; audit pending (T-01, T-03) |
| Oracle test | Reading (the project's reading; marked in run 3): an oracle on the numeric sort. Lemma: survives; "the structure is forced by the model". Obstruction: not recorded in the original entry |
| Natural-proofs test | not determined |
| Unique-witness test | (a) The solution set is a point or empty. Whether symmetry forces this: not recorded in the original entry. (b) The obstruction is the class of the right-hand side in the cokernel. (c) The instances are themselves the subfamily with at most one witness: passes by construction |
| Cost-sensitivity test | Holds for every $k$, with hypergraphs growing in $k$: a bound for the logic, not a no-go for the object. For square nonsingular systems the object is definable. The function $b(n)$: not recorded in the original entry |
| Reach | None for unrestricted code: with an order, elimination solves the system |
| Codes for the synthesis | Structure: symmetry. Obstruction: twist in a cokernel. Cluster: symmetry |
| Lean statement | Blocked on library step L6 |
| Unverified steps | Lemma 4.2 of Gurevich and Shelah: its first line was not read (`STATE.md` E2, audit point (a)). The variables that the interpretation adds (E2, audit point (b)). Dawar and others 2013: read through a summary. Whether Proposition U is known (E2, audit point (c)) |
| Sources | Gurevich and Shelah 1996, doi 10.2307/2275675, arXiv math/9411236: definitions and Theorems 3.1, 4.1 through summaries of the full text; Lemma 4.2 without its first line. Version read: not recorded in the original entry. (`STATE.md` E2 gives the arXiv identifier next to the definitions, and its audit point (a) speaks of "the copy that was read" without naming it; corrected in run 3.) Numbering: the source's. Dawar and others 2013, doi 10.2168/LMCS-9(4:12)2013: summary of the full text |
| Entered by, audited by | Planning session of 6 Dec 2026; not audited. Reformatted in `ledger/2026-12-07-Z-01-scout-2.md` |

See `STATE.md`, item E2, for the argument, and `checks/unique_solution_check.py` for
the computation.
