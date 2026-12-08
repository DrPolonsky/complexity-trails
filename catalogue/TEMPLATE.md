# B-000: short name of the bridge

One entry is one cost-to-structure lemma with its obstruction.

| Field | Content |
| --- | --- |
| Setting | The question, and its complete or universal problem if there is one |
| Code class and cost | What counts as a code, the cost measure, the uniformity. If the codes analyse other codes, one more line: the objects they act on, with their cost |
| Extension | What a code denotes: function, query, operation, selector. Say: decision or selector |
| Invariance or regularity | What the extension must respect: a group, an equivalence relation, a category of contexts, substitutions, continuity on pieces |
| Cost-to-structure lemma | The exact statement with all parameters and thresholds, and the step of its proof that uses the cost bound |
| Source of the lemma | Who proves it: identifier, number, version read, read depth |
| Structure class | The definition of $S_b$: free of codes, or stated relative to the semantics map. Say which |
| Obstruction | The invariant that excludes the target. If it is conditional, on what |
| Source of the obstruction | Identifier, number, version read, read depth |
| Resulting bound | The composed statement, with its number in the source |
| Known upper bound | The best known cost, or "not recorded" |
| Status in the literature | Proved in print, conditional on (name the assumption), open, or the project's own |
| Status in the project | sourced (with read depth), derived, proved, computed, checked or conjectured |
| Oracle test | The reading used. Then two answers: does the lemma survive, does the obstruction survive. "Not applicable, because ..." is an answer |
| Natural-proofs test | As in the charter. "Not applicable, because ..." and "not determined" are different answers. For queries on structures the table may be read as the list over isomorphism types of size $n$; mark this as the project's reading |
| Unique-witness test | (a) The number of witnesses and whether symmetry forces it. (b) Where the obstruction lives: in one solution set, or in the family of instances. (c) The result on the subfamily with at most one witness, if there is one |
| Cost-sensitivity test | The bound as a function $b(n)$ of the input size. A no-go only if the target fails at some fixed size for every $b$ |
| Locality test | Add gates of fan-in at most $n^{\beta}$ that compute arbitrary functions. Say what such a gate costs: one unit, or the cost of an AND of the same fan-in. If the lemma survives, it cannot prove a bound at a threshold that such a circuit meets. State $\beta$ and the cost convention |
| Composition test | What does the lemma give for $f\diamond g$ beyond what it gives for $f$ and for $g$? "Nothing" is an answer. A lemma that says nothing under composition cannot use coordination across levels |
| Analysis counterpart | The best algorithm that reads the code, for the same class and size: satisfiability, counting, learning, derandomization. Does it come from the proof of the lemma? |
| Reach | What the same argument gives for unrestricted code, and where it stops |
| Codes for the synthesis | Kind of structure; kind of obstruction; cluster |
| Lean statement | The formal statement, or what blocks it |
| Unverified steps | One line each |
| Sources | Each with identifier, version read, the numbering used, read depth |
| Entered by, audited by | Ledger references |
