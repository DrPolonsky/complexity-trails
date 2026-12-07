# Intensional metatheory: a portfolio of bridges from code to extension

Project plan · Dec 6, 2026 · @Dr P

## Purpose and success criteria

The project accumulates theorems of one shape: a bound on the cost of a code forces structure on what the code computes, and the target is shown not to have that structure. It also records the obstacles and themes the bridges share.

A **bridge** has four parts.

1. **Code class and cost.** A class of codes with a cost measure: circuits and size, choiceless programs and their polynomial bounds, proofs and length, decision trees and queries.
2. **Extension.** A map from a code to what it computes: a function, a query on structures, a selector of solutions, an operation on solutions.
3. **Cost-to-structure lemma.** If the cost is at most b, the extension lies in a class S(b) defined without mentioning codes: low degree, small support, invariance under a group, continuity, naturality.
4. **Obstruction.** The target f is not in S(b). The proof uses an invariant: a degree, a rank, a count, a cohomology or homotopy class.

Parts 3 and 4 together bound every code for the target:

```latex
\mathrm{cost}(c)\le b \;\Longrightarrow\; [\![c]\!]\in S_b, \qquad f\notin S_b \quad\text{hence}\quad \mathrm{cost}(c)>b \ \text{ for every code } c \text{ with } [\![c]\!]=f .
```

The work has a main expedition and four lines.

| Part | Setting | Why it is in the portfolio |
| --- | --- | --- |
| Main expedition | Symmetric computation against linear algebra: the junction of Lines 1 and 3 | The open bridge has a missing lemma with a precise statement, and the proved bridges around it mark its exact boundary |
| Line 1 | Choiceless polynomial time against the CFI query | The open half of the expedition |
| Line 3 | SAT over contexts and symmetric solvers | The proved half of the expedition, and the home of the affine class |
| Line 2 | Topology of polymorphisms and promise colouring | The most developed dictionary between operations on solutions and complexity |
| Line 0 | Scouting: a meta-study of bridges | Fills the catalogue and tests the theme hypotheses |

The targets below are Claude's proposals. The project owner has not adopted them, and they carry no dates: the load profile sets the pace.

| Target, proposed by Claude | Evidence |
| --- | --- |
| A catalogue of 30 bridges in the template of the next section | Each entry has its key lemma read in full text |
| Three bridges formalized in Lean end to end, and one new machine-checked lemma on each of Lines 1 to 3 | Lean files with an axiom audit |
| A themes memo in which every theme hypothesis is confirmed, refuted or narrowed | The memo, with the catalogue entries it rests on |
| A partial result on the main expedition, or a proof that a named technique cannot give one | A note that has passed an independent audit |

Separating P from NP, or choiceless polynomial time from P, is not a target. The project grew out of the [analysis of whether ZFC decides P versus NP](https://claude.ai/artifact/B9Pf6Dzu2h1yuqSuqN6C9S) and does not test that question. It maps where cost forces structure and where known barriers say it cannot.

Two conventions hold throughout. A Lean 4 formalization counts as a proof. A statement is recorded as known only with a source and a note on how far that source was read.

## The bridge template and its four tests

Every bound in the portfolio is recorded in one template and put through four tests. Entries then compare column by column, and a shared obstacle shows up as a repeated value.

| Field | What is recorded |
| --- | --- |
| Setting | The class question and its complete or universal problem |
| Code class and cost | What counts as a code, the cost measure, the uniformity |
| Extension | What a code denotes: a function, a query, an operation, a selector |
| Naturality | The maps the extension must respect: a group, a category of contexts, substitutions |
| Cost-to-structure lemma | The exact statement, and the step of its proof that uses the cost bound |
| Structure class | The definition of S(b), free of codes |
| Obstruction | The invariant that excludes the target |
| Status | Proved, conditional on a named assumption, or open; machine-checked or not |
| Tests | The results of the four tests below |
| Reach | What the same argument gives for unrestricted code, and where it stops |
| Lean statement | The formal statement, or what blocks it |
| Sources | Each with a note on how far it was read |

### The four tests

1. **Oracle test.** Add an oracle on strings that makes the target cheap for unrestricted code, such as a PSPACE oracle for SAT. Record whether the cost-to-structure lemma still holds. Where it does, the structure is forced by the restriction of the model, and the bound measures that restriction. Support lemmas for symmetric models are of this kind. For unrestricted code no lemma survives, because with the oracle the object exists. A bridge for general code therefore needs a lemma that does not relativize.
2. **Natural-proofs test.** Record whether membership in S(b) is decidable in time polynomial in the size of a truth table, and whether most functions lie outside S(b). If both hold, the bridge cannot extend to a code class that contains pseudo-random functions ([Razborov and Rudich 1997](https://doi.org/10.1006/jcss.1997.1494), not read in full).
3. **Unique-witness test.** Restrict the instances to those with at most one witness. An obstruction read off the shape of a single solution set vanishes there. Yet the restricted problem is as hard as the original under randomized reductions ([Valiant and Vazirani 1986](https://doi.org/10.1016/0304-3975%2886%2990135-0), not read in full). An obstruction that survives lives in the family of instances.
4. **Cost-sensitivity test.** Record how the obstruction depends on b. If the target lies outside S(b) for every b, the result excludes the object and bounds nothing. The remedy is to change the object: from a selector to an operation, or to an invariant decision.

### Three ways a code hides its extension

Where no bridge exists for unrestricted code, codes hide what they compute from every analyst of bounded cost. Three mechanisms are known. Line 0 tests the hypothesis that there is no fourth.

| Hiding by | Mechanism | Source | How far read |
| --- | --- | --- | --- |
| Diagonalization | An oracle is built against each analyst in turn | [Baker, Gill, Solovay 1975](https://doi.org/10.1137/0204037) | Not read in full |
| One-wayness | Pseudo-random functions make hard codes look like random ones to efficient analysts | [Razborov and Rudich 1997](https://doi.org/10.1006/jcss.1997.1494); [Barak and others 2012](https://doi.org/10.1145/2160158.2160159), Theorem 5.3 | First: not read in full. Second: sections 5 and 9 and appendix A |
| Unprovability | No short proof in a fixed proof system shows that a simulator fails | [Ilango 2025](https://doi.org/10.1109/FOCS63196.2025.00058) | Full text, ePrint version 2025/1296 |

The third row is this project's reading of Ilango's theorem, not his wording. His theorem: assume non-interactive witness-indistinguishable proofs for SAT, and that no proof system is optimal infinitely often. Then every proof system L has a perfectly sound prover, with no interaction and no setup, that is effectively zero-knowledge to L.

Unprovability comes in two strengths, and the stronger one leans on the second row. Relative to one theory T, tautologies that are hard for T suffice, and the hiding ends when T is extended by the statement that they are tautologies ([Krajíček 2026](https://arxiv.org/abs/2607.13540), read in full). Against all proof systems at once, the known route goes through pseudo-randomness against nondeterministic certifiers: demi-bits ([Rudich 1997](https://doi.org/10.1007/3-540-63248-4_8), not read in full), or the conjecture that no NP-constructive natural property is useful against P/poly ([Ilango, ECCC report 190 of 2025](https://eccc.weizmann.ac.il/report/2025/190/), abstract only). So the three mechanisms are not independent: the natural-proofs barrier, in its nondeterministic form, yields unprovability.

An entry counts toward the targets when its cost-to-structure lemma has been read in the full text of its source and restated in the project's notation.

## The main expedition: symmetric computation against linear algebra

The expedition works where Lines 1 and 3 meet: on linear equations over finite fields, the one place inside polynomial time where symmetric and ordered computation are known to part. Six standard teams work on it in parallel, as a team of teams.

### Where the obstruction sits

Take a linear system Ax = b over the field of two elements, given as a structure with unordered variables and unordered equations. Two spaces decide what a symmetric solver can do. The kernel of A is the symmetry of the solution set. The cokernel of A is where a twist can live.

| Kernel | Cokernel | Example | FPC | CPT |
| --- | --- | --- | --- | --- |
| Trivial | Trivial | Square nonsingular systems | The solution is definable | Definable |
| Trivial | Non-trivial | Multipedes; overdetermined systems with at most one solution | Solvability is not definable, by the proposition below | Definable when the segments are linearly ordered; open for unordered systems |
| Non-trivial | Non-trivial | Tseitin systems, the CFI query | Not definable | Definable over ordered or finely preordered base graphs; open in general |
| Non-trivial | Trivial | Systems of full row rank | Always solvable; no single solution is definable in general, by symmetry | The same |

All four cases are in polynomial time by elimination. The sources, row by row:

- **Row 1.** The determinant and the inverse of a square matrix over a finite field are definable in FPC ([Dawar and others 2013](https://doi.org/10.2168/LMCS-9%284:12%292013), read through a summary of the full text, which cites results of 2002 and 2009). When rows and columns are indexed by different sets, multiply by the transpose first.
- **Row 2.** [Gurevich and Shelah 1996](https://doi.org/10.2307/2275675), read in part. For CPT: [Abu Zaid and others 2014](https://doi.org/10.1007/978-3-662-44522-8_5), not read in full.
- **Row 3.** The section on Line 1.
- **Row 4.** Immediate.

### The proposition on unique solutions

**Proposition (derived for this plan; audit pending).** No formula of fixed-point logic with counting decides solvability on the class of systems over the two-element field that have at most one solution. Nor does any formula define the solution when it exists.

The argument has four steps.

1. Take a 3-uniform hypergraph that is odd and 2k-meager, and the multipede over it in standard form. Such hypergraphs exist in every large size (Gurevich and Shelah 1996, Theorem 3.1). Oddness says that the incidence map from sets of segments to sets of hyperedges is injective.
2. The feet-system of the multipede has one variable for each foot. Its equations say that exactly one foot of each segment is chosen, and that each positive triple contains an odd number of chosen feet. The system is definable in the multipede without any choice. It has at most one solution, the orientation.
3. Adding the equation "foot f is chosen" leaves at most one solution. The new system is solvable exactly when f belongs to the orientation.
4. No formula with k variables of infinitary counting logic separates the two feet of one segment (Gurevich and Shelah 1996, Lemma 4.2). A formula that decided solvability would separate them, through step 3.

Status. Steps 2 and 3 were checked by computation on 400 random systems. Step 4 rests on the lemma as read through a summary of the full text, in which the first line of the lemma was cut off. Team T audits the lemma against the paper before anything is built on it. The proposition may well be known; a first search found no source for it.

Two consequences follow.

- **The proved bridge passes the unique-witness test.** With at most one solution the solution set is a point or empty. What a symmetric solver cannot see is the class of the right-hand side in the cokernel. The obstruction lives in the family of instances.
- **The test is sharp.** Without a cokernel there is no bound: for a square nonsingular system the solution is definable. The least-squares route does not extend to the overdetermined case, because over the two-element field the matrix of the normal equations can be singular. For every feet-system it is.

### Teams

| Team | Charge | First work items |
| --- | --- | --- |
| T, twist | The twist as a class: classification, cohomological form, the table above with full proofs, the audit of the proposition | T-01 to T-06 |
| H, hypercubes | Sets with polynomial orbit over hypercubes; the gap in Pago 2023 | H-01 to H-04 |
| A, algorithms | The positive side: what an order pays for, and a search for choiceless algorithms on unordered systems | A-01 to A-04 |
| S, solvers | SAT over contexts: Schaefer's classes, operations, the symmetric Rice question, name-parametric terms | S-01 to S-05 |
| L, Lean | The graded interface and library steps L1 and L2 | L-01 to L-04 |
| Z, scouting | Line 0 from the start, Line 2 after gate 2 | Z-01 to Z-06 |

The work items are on the board of the project repository. Team T starts first and is the last to pause under any load profile.

## Line 1, the starting line: the cohomological twist

Line 1 asks whether choiceless polynomial time (CPT) decides the CFI query on unordered base graphs such as hypercubes. A negative answer separates CPT from polynomial time. The question has been open since the model was defined ([Blass, Gurevich, Shelah 1999](https://doi.org/10.1016/S0168-0072%2899%2900005-6), not read in full). It was still listed as open in [lecture notes of 2025](https://www.cl.cam.ac.uk/~btp26/esslli/lecture5.pdf), and a search on 6 Dec 2026 found nothing newer.

CPT is first-order logic with terms that build hereditarily finite sets over the elements of the input. The terms are iterated polynomially often, the sets built are polynomially many, and counting is allowed. Every step is invariant under the automorphisms of the input. The line starts here because the bridge has all four parts and one lemma is missing.

### The twist as a class

Fix a connected graph G with vertex set V and edge set E, and a charge t(v) in Z₂ at each vertex. The CFI graph has two vertices e⁰ and e¹ for each edge e. For each vertex v it has one gadget vertex for each set S of edges at v whose size has the parity of t(v). That gadget vertex is joined to e¹ for the edges in S and to e⁰ for the other edges at v.

Flipping the pairs of a set F of edges carries the charge t to t + ∂F. Here ∂ sends a set of edges to the set of vertices that meet it an odd number of times.

```latex
\partial:\mathbb{Z}_2^{E}\to\mathbb{Z}_2^{V},\qquad \{\text{CFI graphs over }G\}/\!\cong\;=\;\operatorname{coker}\partial\;\cong\;\mathbb{Z}_2,\qquad \{\text{flips that are automorphisms}\}\;=\;\ker\partial\;=\;\text{the cycle space of }G .
```

The isomorphism type is the total charge, and the CFI query asks for it. The same data is the cohomology of the cover by vertex gadgets, with coefficients in the system A of local automorphism groups: even sets of edges at a vertex, and Z₂ on an edge pair.

```latex
H^{0}(G;\mathcal{A})\;=\;\text{the cycle space (automorphisms)},\qquad H^{1}(G;\mathcal{A})\;=\;\mathbb{Z}_2^{E}\big/\langle\text{even subsets of stars}\rangle\;\cong\;\mathbb{Z}_2\quad\text{(the twist)} .
```

Twisted and untwisted graphs agree locally. The charge equations of any proper subset of the vertices can be met by flips, and only all vertices together carry the class. Polynomial time reads the class by Gaussian elimination, which picks pivots, that is, makes choices.

Status of these statements. The classification is classical ([Cai, Fürer, Immerman 1992](https://doi.org/10.1007/BF01305232), not read in full). The cohomological form was derived for this plan. Both were checked by computation: ranks over the field of two elements for 11 graphs, and exhaustive isomorphism search over 64 charge vectors on K₄, K₃,₃ and Q₃, with no disagreement. Published cohomological treatments use another presheaf, that of local partial solutions ([Abramsky and others 2015](https://doi.org/10.4230/LIPIcs.CSL.2015.211); [Ó Conghaile 2022](https://doi.org/10.4230/LIPIcs.MFCS.2022.75); both not read in full).

### What is known

| Result | Source | How far read |
| --- | --- | --- |
| No formula of fixed-point logic with counting decides the CFI query on all base graphs | [Cai, Fürer, Immerman 1992](https://doi.org/10.1007/BF01305232) | Not read in full |
| CPT decides the query on linearly ordered base graphs, with sets of unbounded rank. Sets of bounded rank do not suffice | [Dawar, Richerby, Rossman 2008](https://doi.org/10.1016/j.apal.2007.11.011) | Not read in full |
| CPT decides it on preordered base graphs whose colour classes have logarithmic size | [Pakusa, Schalthöfer, Selman 2018](https://doi.org/10.1145/3154456) | Not read in full |
| CPT cannot define the dual of a finite vector space. This is a function problem, not a decision problem | [Rossman 2010](https://doi.org/10.1007/978-3-642-15025-8_28) | Not read in full |
| On hypercubes every preorder with colour classes of logarithmic size has a super-polynomial orbit | [Pago 2021](https://doi.org/10.4230/LIPIcs.CSL.2021.33) | Not read in full |
| A CPT program of the known kind yields symmetric XOR-circuits with four properties. A stricter family of such circuits does not exist over hypercubes | [Pago 2023](https://doi.org/10.4230/LIPIcs.MFCS.2023.73) | Definitions, both theorems and the open questions, through a summary of the full text. Proofs not read |
| What CPT distinguishes has polynomial-size proofs in a symmetric ideal proof system | [Dawar, Grädel, Kullmann, Pago 2025](https://arxiv.org/abs/2504.16820) | Not read in full |
| Rank logic does not capture polynomial time. Its separating query is in CPT | [Lichter 2023](https://doi.org/10.1145/3572918) | Not read in full |
| Cohomological k-consistency solves linear equations over finite rings, and cohomological Weisfeiler–Leman decides the CFI property on several classes | [Ó Conghaile 2022](https://doi.org/10.4230/LIPIcs.MFCS.2022.75) | Not read in full |

### The missing lemma

The cost-to-structure step has a proved half. A choiceless program that builds a set also builds all its images under automorphisms of the input, so every set it builds has an orbit of polynomial size. The open half is a structure theorem. What does a hereditarily finite set with a polynomial orbit over a CFI graph look like, and can such a set determine the class?

| Base | What a polynomial orbit allows |
| --- | --- |
| A set without structure | Only sets of bounded support (lecture notes of 2025, after Blass, Gurevich, Shelah) |
| A linearly ordered graph, or a preorder with colour classes of logarithmic size | Sets that determine the class |
| The hypercube Qₙ | Open |

On the hypercube the CFI graph has N = 2ⁿ(n + 2ⁿ⁻¹) vertices, and the symmetry group of the base has order 2ⁿ·n!. The group outgrows every power of N, but slowly: it passes N² near n = 18 and is still below N³ at n = 64. A polynomial orbit leaves a stabilizer whose index is at most a fixed power of 2ⁿ. Such a subgroup can preserve a partition of the n directions into a few large blocks, which is far from a small support. The appendix of Pago 2023 studies these supporting partitions, and states the belief that a strong support theorem fails for hypercubes.

The gap lies between the two theorems of Pago 2023.

- **Theorem 1.** A CPT program for the query that is super-symmetric and CFI-symmetric yields XOR-circuits over the base graph with four properties: polynomially many gates, polynomial orbit, sensitivity to a number of edges of the order of the treewidth, and fan-in dimension logarithmic in N.
- **Theorem 2.** Over hypercubes no family has polynomially many gates, orbit size exactly one, the same sensitivity, and logarithmic orbits of each gate under the stabilizer of each of its parents and children.

Closing the gap would cover programs of the known kind only. A bound for all of CPT needs a further argument.

### Work packages

| WP | Content | Output | Kind |
| --- | --- | --- | --- |
| 1.0 | Definitions: CPT as a logic, CFI graphs, flips, supports, the two symmetry conditions | A glossary of 6 to 10 pages, each definition ready for Lean | Known |
| 1.1 | The twist as a class: the classification, the cohomological form, and the bound for counting logic restated as "k pebbles cannot see the class when the treewidth is large against k" | A note with proofs; Lean statements (library step L1) | Known results, own exposition |
| 1.2 | Sets with polynomial orbit over hypercubes: subgroups whose index is a power of 2ⁿ, supporting partitions, and the submodules of the edge space under the hypercube group for n up to 6 | Tables and one precise conjecture | Partly new |
| 1.3 | One open question of Pago 2023: tree-like circuits with orbit size above one, or removal of the bound on parents per orbit | A bound, or a circuit that refutes it | New |
| 1.4 | The positive side: the algorithm for ordered base graphs read as a computation of the class by flip-invariant sets, and what exactly the order pays for | A note | Own exposition |
| 1.5 | Lean: the CFI construction and its classification | Checked proofs | Formalization |

The choice in 1.3 is made at the first gate, after Pago 2023 has been read in full. Two transfers out of CPT already exist and enter the catalogue as bridges: to symmetric XOR-circuits (Pago 2023) and to symmetric algebraic proofs (Dawar and others 2025).

## Line 2: topology of natural operations

Line 2 studies bridges whose extension is an operation on solutions, a polymorphism, and whose invariant is a homotopy class. Here the amended program of Round 20, to aim at natural operations and not at selectors, is already carried out in print.

The line gives no unconditional bound on general code. Its value for the portfolio is the form of its bridges: exact equivalences between a class of algorithms and a class of operations.

### Three kinds of bridge

| Kind | Statement | Status | Source, none read in full |
| --- | --- | --- | --- |
| Exact, for one algorithm class | Local consistency solves a template exactly when the template has weak near-unanimity polymorphisms of all but finitely many arities | Proved | [Barto and Kozik 2014](https://doi.org/10.1145/2556646) |
| Exact, for one algorithm class | The basic linear relaxation solves a promise template exactly when it has symmetric polymorphisms of all arities. The affine integer relaxation does so exactly when it has alternating polymorphisms of all odd arities | Proved | [Barto, Bulín, Krokhin, Opršal 2021](https://doi.org/10.1145/3457606) |
| Exact, for one logic | A template is definable in fixed-point logic with counting exactly when local consistency solves it | Proved | [Atserias, Bulatov, Dawar 2009](https://doi.org/10.1016/j.tcs.2008.12.049) with Barto and Kozik 2014 |
| Conditional, for all polynomial-time code | A template with a weak near-unanimity polymorphism is solvable in polynomial time; every other template is NP-complete | Proved. It bounds cost only if P ≠ NP | [Bulatov 2017](https://doi.org/10.1109/FOCS.2017.37); [Zhuk 2020](https://doi.org/10.1145/3402029) |
| Topological obstruction | A polymorphism induces a continuous map between spaces of homomorphisms, and its homotopy class limits what the operation can be | Proved for graph colouring with few colours and for Boolean templates | [Krokhin, Opršal, Wrochna, Živný 2023](https://doi.org/10.1137/20M1378223); [Meyer and Opršal 2025](https://doi.org/10.1137/1.9781611978322.154); [Schnider and Weber 2024](https://arxiv.org/abs/2307.03446); [Avvakumov and others 2025](https://doi.org/10.1145/3717823.3718154) |

The exact bridges run both ways: the algorithm class determines the operations and the operations determine the algorithm class. Most bridges in the seed list give one direction only.

### Work packages

| WP | Content | Output | Kind |
| --- | --- | --- | --- |
| 2.1 | Read in full and re-derive three proofs: Schnider and Weber, Meyer and Opršal, and the core of Krokhin and others | Three catalogue entries, each with its structure class and its invariant | Known |
| 2.2 | The Boolean case in the objects of Line 3: solution sets as cubical complexes over contexts, and the homotopy types that the tractable Schaefer classes admit | A statement extracted from Schnider and Weber; its easy half in Lean | Own exposition, formalization |
| 2.3 | The exact bridges: one entry per algorithm class with its polymorphism condition and its test results | Entries shared with Line 0 | Known |
| 2.4 | The frontier: is it NP-hard to colour a 3-colourable graph with 6 colours? | A scouting memo | Open problem |
| 2.5 | The meeting point with Line 1: affine relaxations fail on a tractable template built from Tseitin formulas, and the cohomological algorithm solves that template ([Lichter and Pago 2025](https://doi.org/10.4230/LIPIcs.ICALP.2025.166), not read in full) | A two-sided entry: what cohomology computes, and what it cannot | Known |

On 2.4. Five colours are known to be NP-hard (Barto and others 2021), and so is the case where both graphs of the promise are 4-colourable (Avvakumov and others 2025). The space attached to the complete graph on k vertices is a sphere of dimension k − 2, so the first homotopy invariant of the target moves up with k. Whether invariants of equivariant maps from tori to the 4-sphere can detect 3 against 6 is the question to scout. This reading is mine and unchecked.

## Line 3: SAT over contexts and symmetric solvers

Line 3 restates satisfiability with the variables of a formula forming a finite set, not a sequence, and asks which solvers respect that. In this setting one bridge is proved without assumptions: no formula of fixed-point logic with counting (FPC) decides satisfiability ([Atserias, Bulatov, Dawar 2009](https://doi.org/10.1016/j.tcs.2008.12.049), not read in full).

### The choice of contexts

A context is the set of variables of a formula. Two categories of contexts give two models of computation.

| Contexts | Maps | Model | Natural selector |
| --- | --- | --- | --- |
| Finite linear orders | Order-preserving maps | Ordinary computation: with an order, fixed-point logic captures polynomial time ([Immerman 1986](https://doi.org/10.1016/S0019-9958%2886%2980029-8), not read in full) | The least solution |
| Finite sets | Bijections, and all functions for substitution | Symmetric computation | None, see below |

### Schaefer's classes under symmetric solvers

| Constraints | Polynomial time | FPC | CPT |
| --- | --- | --- | --- |
| Horn, dual Horn, 2-SAT | Yes | Yes, by fixed points | Yes |
| Affine, that is XOR-SAT | Yes, by elimination | No | Open: the question of Line 1 for linear equations |
| All other classes | NP-complete ([Schaefer 1978](https://doi.org/10.1145/800133.804350), not read in full) | No, without assumptions | Unknown. A "no" in the affine row implies a "no" here |

The affine class is exactly where symmetric and ordered computation part inside polynomial time. Lines 1 and 3 meet there.

### No selector at any cost

A selector picks one solution of each satisfiable formula. Naturality under bijections forces the selected solution to be fixed by every automorphism of the formula. The formula x ⊕ y has the automorphism that swaps x and y, and neither solution is fixed. So no symmetric selector exists, whatever its cost.

By the cost-sensitivity test this excludes the object and bounds nothing. The monodromy lemma of Round 20 draws the same conclusion from the same example, for deletions of variables. The line therefore studies decisions and operations.

### The unique-witness test here

A unique solution is fixed by every automorphism, so the selector obstruction vanishes on formulas with one solution. The bound does not vanish: solvability of linear systems with at most one solution is not definable in FPC. The proposition and its proof sketch are in the section on the main expedition.

The obstruction then lives in the family, as test 3 demands. The solution set is a point or empty, and the class of the right-hand side in the cokernel decides which. For square nonsingular systems there is no cokernel, and the solution is definable in FPC.

Isolation by a random parity constraint is not open to a symmetric solver. A random set of variables breaks the symmetry.

### Work packages

| WP | Content | Output | Kind |
| --- | --- | --- | --- |
| 3.1 | "SAT as augmentation" written out: contexts, the solution functor, the adjoint triple, the augmented simplicial object and its extra degeneracy | A note in paper form; Lean definitions (library step L2) | Own, from the extended abstract of Round 19 |
| 3.2 | The table of Schaefer's classes as theorems in these objects, with proofs from the literature; the unique-witness question | Three catalogue entries; Team T audits the proposition on unique solutions | Known, plus one open question |
| 3.3 | Operations in place of selectors. Polymorphisms act on solution sets and commute with projection and substitution. Universal projection is preserved by surjective polymorphisms ([Börner and others 2009](https://doi.org/10.1016/j.ic.2009.05.003), not read in full) | A note; Lean statements (L5) | Known results, own exposition |
| 3.4 | A scaled-down Rice theorem for symmetric analysts | A precise formulation, then a proof or a counterexample | New and speculative |
| 3.5 | Structures filtered by size, where equivalent codes connect only through larger codes | Deferred until 3.1 to 3.3 exist | Open-ended, kept from Round 19 |

On 3.4. The analyst of the Black-Box Hypothesis sees only values of the function. A symmetric analyst cannot name an arbitrary assignment. Over n unordered variables it can name only assignments fixed by all permutations that fix a few variables: those of Hamming weight at most k or at least n − k. The question is whether looking inside the formula gives an FPC analyst anything beyond those values, for properties that depend on the function alone.

The Black-Box Hypothesis itself is conditional, and its refutation has been announced. For FPC the bound on satisfiability is proved. So a symmetric version may be provable outright, or false for a reason worth knowing.

**WP 3.6, name-parametric terms (added 6 Dec).** A term that is polymorphic in the type of variable names, with only an equality test on names, is natural under partial injections of names. That is a free theorem in the sense of [Wadler 1989](https://doi.org/10.1145/99370.99404), and database theory knows it as the link between genericity and parametricity ([Beeri, Milo, Ta-Shma 1996](https://doi.org/10.1145/237661.237689), not read in full). If formulas are given over an abstract type of finite sets, such a term is a symmetric solver by typing alone, and the no-selector argument becomes a free theorem.

The work package defines a small soft or light affine λ-calculus with a type of names and a type of finite sets ([Lafont 2004](https://doi.org/10.1016/j.tcs.2003.10.018); [Gaboardi and Ronchi Della Rocca 2007](https://doi.org/10.1007/978-3-540-74915-8_21); [Baillot and Terui 2009](https://doi.org/10.1016/j.ic.2008.08.005); none read in full). It proves the free theorem and compares the resulting class with CPT. Whether the two coincide is not known to me. Kind: new, and suited to formalization in Agda or Lean.

## Line 0: scouting the ground

Line 0 is a meta-study. It searches the literature for bridges, records each one in the template, and tests eight hypotheses about what the bridges share. It takes about one fifth of the runs in every stage.

### Protocol

1. **Unit.** One entry is one cost-to-structure lemma with its obstruction. A paper may hold several, and many papers hold none.
2. **Search.** Each cluster starts from two to five seed papers. References are followed backward and citations forward. A cluster is closed when two rounds in a row add no new kind of lemma.
3. **Inclusion.** The source proves a cost-to-structure lemma in the sense of the first section, or proves that one of a given kind cannot exist. Counting and diagonal arguments have no structure class; each is recorded once, as a contrast.
4. **Extraction.** The template is filled from the full text of the source. The read depth is recorded.
5. **Coding.** Each entry is coded by kind of structure, kind of obstruction, and the results of the four tests.
6. **Synthesis.** At every gate a memo of two pages reports the counts per code, the new themes, and the hypotheses confirmed, refuted or narrowed.

### Seed clusters

| Cluster | A cost-to-structure lemma of the cluster | Seeds |
| --- | --- | --- |
| Symmetry | A polynomial orbit forces a small support. A symmetric circuit becomes a formula with few variables | [Anderson and Dawar 2016](https://doi.org/10.1007/s00224-016-9692-2); [Dawar and Wilsenach 2020](https://arxiv.org/abs/2002.06451); Blass, Gurevich, Shelah 1999 |
| Continuity and topology | Few branchings force continuous sections over a small cover. A wait-free protocol is a simplicial map. A shallow decision tree forces a collapsible complex | [Smale 1987](https://doi.org/10.1016/0885-064X%2887%2990021-5); [Herlihy and Shavit 1999](https://doi.org/10.1145/331524.331529); [Kahn, Saks, Sturtevant 1984](https://doi.org/10.1007/BF02579140); [Björner, Lovász, Yao 1992](https://doi.org/10.1145/129712.129730); [Ben-Or 1983](https://doi.org/10.1145/800061.808735) |
| Degree and restriction | A small shallow circuit is close to a polynomial of low degree, and turns constant under a random restriction | [Smolensky 1987](https://doi.org/10.1145/28395.28404); [Håstad 1986](https://doi.org/10.1145/12130.12132) |
| Operations | An algorithm class solves a template exactly when the template has polymorphisms with given symmetries | Line 2 |
| Code against black box | An efficient analyst of an extensional property needs only queries. Conjectured; false if SAT is easy; refutation announced | [Barak and others 2012](https://doi.org/10.1145/2160158.2160159); [Impagliazzo and others 2017](https://doi.org/10.4230/LIPIcs.MFCS.2017.1); [Chapman and Williams 2021](https://doi.org/10.4230/LIPIcs.MFCS.2021.29); [Komargodski, Naor, Yogev 2019](https://doi.org/10.1145/3341106); [Ilango 2025](https://doi.org/10.1109/FOCS63196.2025.00058) |
| Proofs | A short proof yields a small circuit for an interpolant. No proof system is optimal, as a hypothesis | [Krajíček 1997](https://doi.org/10.2307/2275541); [Krajíček and Pudlák 1989](https://doi.org/10.2307/2274765); [Krajíček 2026](https://arxiv.org/abs/2607.13540) |
| Communication and lifting | A shallow formula is a short protocol. A protocol for a lifted function is a decision tree | [Karchmer and Wigderson 1990](https://doi.org/10.1137/0403021); [Raz and McKenzie 1999](https://doi.org/10.1007/s004930050062) |
| Types and semantics | A typing forces parametricity. Definability in a λ-calculus forces stability. A typing discipline forces polynomial time | [Wadler 1989](https://doi.org/10.1145/99370.99404); [Berry 1978](https://doi.org/10.1007/3-540-08860-1_7); [Girard 1998](https://doi.org/10.1006/inco.1998.2700); [Bellantoni and Cook 1992](https://doi.org/10.1007/BF01201998) |
| Resources as structure | A bound of k pebbles is a coalgebra for a comonad | [Abramsky, Dawar, Wang 2017](https://doi.org/10.1109/LICS.2017.8005129); [Abramsky 2022](https://doi.org/10.3233/FI-222116) |
| Barriers and reverse bridges | A bridge of a given kind cannot exist. Or: an analysis algorithm that beats black-box access yields a lower bound | [Baker, Gill, Solovay 1975](https://doi.org/10.1137/0204037); [Razborov and Rudich 1997](https://doi.org/10.1006/jcss.1997.1494); [Aaronson and Wigderson 2009](https://doi.org/10.1145/1490270.1490272); [Bürgisser, Ikenmeyer, Panova 2018](https://doi.org/10.1090/jams/908); [Williams 2014](https://doi.org/10.1145/2559903) |

The seeds of this table are cited from memory or from abstracts and are not read in full, with five exceptions. Ilango 2025 and Krajíček 2026 were read in full. Barak and others 2012, Impagliazzo and others 2017, and Chapman and Williams 2021 were read in the parts that Round 20 used.

Two more seeds join the Proofs cluster after the readings of 6 Dec: Ilango's report of November 2025 and Rudich 1997. The section on the template says how they connect to the natural-proofs barrier.

### Theme hypotheses

Each hypothesis names what would refute it. Two are expected to fail as stated; finding how they fail is the point.

|  | Hypothesis | Refuted by |
| --- | --- | --- |
| T1 Restriction | Every proved cost-to-structure lemma restricts the code class, or grants only black-box access | A proved lemma for general circuits with access to the code, beyond counting and diagonalization |
| T2 Three hidings | Where a bridge for general code is shown impossible, the reason is diagonalization, one-wayness or unprovability | A barrier of a fourth kind. Algebrization and the missing occurrence obstructions are the first to classify |
| T3 Family, not fibre | For problems with witnesses, a working obstruction is an invariant of the family of instances, not of one solution set | A proved bound that fails the unique-witness test and stands |
| T4 Operations, not selectors | Proved bounds on selectors all pass through black-box access; with access to code, proved bridges concern operations and decisions | A proved bound on a selector in a model that reads the code. Query bounds for total search problems show the first half is needed |
| T5 Price of order | Each bound for a symmetric model measures the lack of an order and vanishes when an order is given | A symmetric bound that survives a given linear order. For the logics this is a theorem; the test is on circuits with smaller symmetry groups |
| T6 Resource as grading | Each cost-to-structure lemma says that a cost bound is a structure for a graded comonad, as k pebbles are | A cost measure that resists such a form after a serious attempt. Circuit size is the likely case |
| T7 Reverse bridges | Where analysis of code beats black-box access for a circuit class, a lower bound for that class follows | A class with a fast analysis algorithm and no bound |

**T8, twists only (added 6 Dec).** Every proved bound for FPC and its extensions, for a problem in polynomial time, interprets a twisted linear system over an abelian group: CFI graphs, multipedes, systems over rings. Refuted by: a problem in polynomial time, proved undefinable in one of these logics, that interprets no twist.

**T4 already has a counterexample candidate.** The proposition on unique solutions bounds a selector, the unique solution, in a model that reads its input. If the audit confirms it, T4 falls as stated and narrows to instances with more than one solution.

### Deliverables

- The catalogue: one row per bridge, kept as a table next to this document.
- A memo at every gate.
- At gate 2, a map of the catalogue: clusters against kinds of obstruction, with the test results.

## Infrastructure: the Lean library

The library is written in Lean 4 on mathlib and on [Complexitylib](https://reservoir.lean-lang.org/@SamuelSchlesinger/complexitylib), and it grows in the order the lines need it. Statements are formalized first. Proofs follow for the lemmas a line depends on.

| Step | Content | Serves | Size, Claude's guess |
| --- | --- | --- | --- |
| L0 | The graded interface: a class of codes with a cost, a semantics, and the record of a bridge (structure class, lemma, obstruction) | All lines | 3 to 5 runs |
| L1 | Chains over Z₂ on a graph: boundary map, cycle space, Tseitin systems. The CFI construction and its classification by total charge | Main expedition | 6 to 10 runs |
| L2 | Contexts and solution sets: the solution functor, the adjoint triple of projection, substitution and universal projection, the augmented simplicial object, the monodromy lemma | Line 3 | 6 to 8 runs |
| L3 | Semantic functionals on circuits, the splicing lemma, the query model, the adversary bound | Line 0, code against black box | 3 to 5 runs |
| L4 | Group actions on hereditarily finite sets over atoms: orbits, supports, the orbit bound for choiceless programs | Main expedition | 10 to 15 runs |
| L5 | Polymorphisms, Schaefer's classes as closure conditions, invariance of solution sets under projection and substitution | Lines 2 and 3 | 6 to 10 runs |
| L6 | Counting logic with k variables, the bijective pebble game, equivalence of the twisted pair | Main expedition | 30 to 60 runs |
| L7 | A small soft or light affine λ-calculus with a type of names and a type of finite sets; the free theorem for name-parametric terms | Line 3, WP 3.6 | 15 to 30 runs |

A run is one builder session of at most 45 minutes, before audits. The sizes are Claude's guesses, and no rate was measured. The table reorders the five library steps of Round 20 of the analysis document and adds two: the interface L0 and the calculus L7.

Three rules apply to every step.

- **Statement review.** A second reader compares each formal statement with its source before a proof is attempted. A checked proof proves the statement as written, so a wrong definition is the main risk.
- **Axiom audit.** Every finished file ends with Lean's `#print axioms` on its main theorems.
- **Check before building.** What Complexitylib already contains is checked in its code before a step starts. Its package page of 2 Dec 2026 lists Turing machines, complexity classes, Cook–Levin, hierarchy theorems, PCP, circuits, Boolean analysis and descriptive complexity. It does not mention oracle machines, promise problems or query complexity. Only the page was read, not the code.

### Codes and costs: no single foundation

The library does not rest on a calculus of implicit complexity. Every proved bridge in the catalogue uses a code class whose cost is a syntactic parameter: the size of a circuit, the number of variables of a formula, the clock of a machine, the bounds of a choiceless program. Step L0 fixes that common interface, and a cost-to-structure lemma is then a map from graded codes to graded structures that respects composition.

A typed calculus enters as one instance, step L7, for the one thing it adds: naturality from parametricity, with cost from the typing. It gives induction over typing derivations. It gives no shortcut to bounds, because a calculus that is complete for polynomial time simulates clocked machines.

## Stages, gates and operations

The work runs in four stages, with a gate after each of the first three. Stages carry no dates. The load profile sets the pace, from one weekly allowance in a day down to half an allowance in a week.

&#91;embedded content: roadmap · 4 stages, 3 gates\]

Stage 1 belongs to the main expedition, with a thin strand of scouting. Each gate has criteria that can be checked from saved work, and the project owner decides at each gate.

### Standard team and team of teams

| Role | Model | Does | Does not |
| --- | --- | --- | --- |
| Chair | The strongest current model | Splits work into issues, assigns them, reads hand-ins, rules on disputes, writes checkpoints, guards the budget | Prove, or read sources at length |
| Builder | The strongest current worker model, at extra effort | One issue per run of at most 45 minutes, ending with a hand-in | Audit its own work |
| Auditor | The same, in a fresh context | Checks one hand-in against sources, by recomputation or in Lean, and gives a verdict with reasons | See the builder's reasoning before judging |
| Scout | The same | Obtains sources, reads lemmas in full text, fills catalogue entries, runs citation checks | Claim novelty |
| Formalizer | The same | Lean statements first, then proofs, with a build and an axiom audit | Change a statement without a statement review |

A standard team is one chair with builders, auditors, a scout and a formalizer as the work needs. The plan names no model versions. The role files of the repository name model families, so each role follows the current version of its family.

The main expedition is a team of teams: six standard teams, each with its own chair, its own branch and its own directory. One expedition chair keeps the board, rules between teams and prepares the gates. The twist as a class is a work item of its own, held by Team T.

### Load profiles

| Profile | Teams active | Builder and auditor runs | Stops when |
| --- | --- | --- | --- |
| Burst | All six | Up to 60 per block; one block is planned as one weekly allowance | The block's runs are spent, a gate is reached, or the owner says stop |
| Standard | Team T and two others in rotation | About 9 per day | The day's runs are spent |
| Capped | Team T and one other | Up to 30 per week, planned as half an allowance | The cap is reached |

The profile is one line in the file ops/LOAD.md of the repository, and changing that line is the whole dial. A burst block is meant for a day on which a full allowance may be spent. Each block ends at a checkpoint, so an unused block costs nothing and a cut block loses nothing.

The figures are a starting calibration, not a measurement of this project. They come from an earlier plan of the same owner, in which 13 runs and 80 minutes of chair time took about a fifth of a weekly allowance on one account. The first four runs recalibrate against the usage meter. The owner reads the meter; the chair cannot.

### Gates

| Gate | Decision by the owner | Evidence required |
| --- | --- | --- |
| 1 | Whether the proposition on unique solutions stands, and which open question of Pago 2023 Team H attacks | The twist note; the audit of the proposition; Pago 2023 read in full; the ranked list of open questions |
| 2 | Go or no-go on the circuit gap, and whether Line 2 starts | 30 catalogue entries; a proof sketch for a restricted class, or a reason there is none |
| 3 | Which single line gets the deep push | Three bridges in Lean; the new lemmas; the themes memo |

### Checkpoints

Every run ends with a hand-in in the ledger, and every block ends with a checkpoint: what was saved, what comes next, and where the budget stands. Work that is not in the ledger does not count.

## Risks and honest odds

The project is likely to succeed as a catalogue and unlikely to close the open problem of Line 1. The odds are Claude's judgments, not measurements, and they commit nobody.

| Outcome by gate 3 | Odds | Basis |
| --- | --- | --- |
| A catalogue of 30 or more bridges with a themes memo | 85 to 95% | Reading and extraction only |
| At least one theme hypothesis refuted | 60 to 80% | Eight hypotheses; one already has a counterexample candidate |
| One new machine-checked lemma on each of Lines 1 to 3 | 50 to 70% | The splicing lemma took one round; the candidates here are less certain |
| A publishable partial result on Line 1: a bound for a circuit class between Pago's two theorems, or a circuit that shows no such bound exists | 10 to 25% | Open since 2023 for the author of the method |
| A full answer on Line 1, in either direction | 1 to 2% | Open since 1999. Machine-found proofs raise the base rate, but this project's means are modest |

| Risk | Why it is real | Mitigation |
| --- | --- | --- |
| The portfolio stays a survey | Reading is easier than proving | Each line has a new-lemma deliverable and a gate |
| False novelty | In Round 19 a hypothesis was called new; a day later it was found in print as the Black-Box Hypothesis | Before any claim of novelty: search under three other names, then ask one expert |
| Statement infidelity in Lean | A checked proof proves the formal statement, not the intended one | Statement review by a second reader; axiom audit |
| Sources read too thinly | Most sources are known here from abstracts, lecture notes or memory | The read-depth column; an entry counts only after a full-text read of its lemma |
| Small cases mislead on Line 1 | The symmetry group of the hypercube passes N² only near n = 18 | Experiments measure structure, not orbit counts |
| The themes are already known | A related synthesis exists under the name Structure and Power ([Abramsky 2022](https://doi.org/10.3233/FI-222116), not read in full) | The first scouting memo positions the project against it |
| The ground moves | The announced refutation of the scaled-down Rice conjecture is unpublished. Lean-checked proofs of VP ≠ VNP appeared in November 2026 | A standing search at every gate on each line's key terms |
| Four lines at once | One owner's attention across many agents | The main expedition leads. Line 2 starts at gate 2. Line 0 has a fixed share of the runs |

## Sources and how far each was read

The document cites 66 works, each linked where it is used. Two were read in full and seven in part. The other 57 are cited from abstracts, lecture notes or memory, and are marked as not read in full where they appear.

| Work | What was read | Used for |
| --- | --- | --- |
| [Ilango 2025](https://doi.org/10.1109/FOCS63196.2025.00058), ePrint version 2025/1296 | The full text, 48 pages, from the PDF supplied by the owner | The third kind of hiding; the status of the scaled-down Rice conjecture |
| [Krajíček 2026](https://arxiv.org/abs/2607.13540) | The full text, 11 pages, from the PDF supplied by the owner | The two strengths of unprovability; the link to the natural-proofs barrier |
| [Gurevich and Shelah 1996](https://doi.org/10.2307/2275675), arXiv version math/9411236 | Definitions of meager and odd hypergraphs and of multipedes, Theorems 3.1 and 4.1, Lemma 4.1, and Lemma 4.2 without its first line, through summaries of the full text | The proposition on unique solutions |
| [Dawar and others 2013](https://doi.org/10.2168/LMCS-9%284:12%292013) | What FPC defines in linear algebra, through a summary of the full text | The table of kernels and cokernels, row 1 |
| [Pago 2023](https://doi.org/10.4230/LIPIcs.MFCS.2023.73), arXiv version 2302.05426 | Definitions, Theorems 1 and 2, and the open questions of the appendix, through a summary of the full text | Line 1: the gap |
| [Pago, lecture notes of 2025](https://www.cl.cam.ac.uk/~btp26/esslli/lecture5.pdf) | Lecture 5, through a summary of all slides | Line 1: the state of the art |
| [Barak and others 2012](https://doi.org/10.1145/2160158.2160159) | Sections 5 and 9, appendix A | The Black-Box Hypothesis |
| [Impagliazzo and others 2017](https://doi.org/10.4230/LIPIcs.MFCS.2017.1) | Hypothesis 3.1, Theorem 4.1, Lemma 4.2 | The Black-Box Hypothesis |
| [Chapman and Williams 2021](https://doi.org/10.4230/LIPIcs.MFCS.2021.29) | The main theorem | The Black-Box Hypothesis |

### What Ilango 2025 contains

The paper announces, in one sentence of its section 3.6, a follow-up that refutes the scaled-down Rice conjecture of Barak and others. The refutation and its assumptions are not in the paper. A search on 6 Dec 2026 found neither the follow-up nor the companion manuscript on proof complexity that the paper cites as in preparation.

The paper's own assumptions are two: non-interactive witness-indistinguishable proofs for SAT, and no proof system that is optimal infinitely often. The second implies NP ≠ coNP. So if the follow-up needs no more, the conjecture fails in a world where SAT is hard as well as in a world where it is easy. [Krajíček 2026](https://arxiv.org/abs/2607.13540) restates the construction in the language of proof complexity. From demi-bits and a shared random string it derives zero-knowledge in the usual sense. Ilango's report of November 2025 gets a non-uniform version from the conjecture that no NP-constructive natural property is useful against P/poly. The abstract of that report does not mention the scaled-down Rice conjecture.

### Checks

- **Citations, 6 Dec 2026.** Of the 60 DOIs cited, 53 are Crossref records whose title, first author and year match the citation. Three of them have a shortened title, and one carries no year. The other 7 are registered at DataCite, where the check shows only that the DOI exists. Their titles were confirmed from arXiv records, publisher pages or the papers themselves.
- **Notices.** No retraction notice was found for the 53. The 7 and the four works cited by arXiv record were not checked for notices.
- **Years.** Two works carry the year of their registry record, not of their journal issue: Anderson and Dawar 2016, and Bürgisser, Ikenmeyer, Panova 2018.
- **Not in a registry.** The lecture notes of 2025, the package page of Complexitylib and the page of Ilango's report are web pages.
- **Computation.** The checks are in the files line1\_twist\_check.py and unique\_solution\_check.py, each with its log. The citation records are project\_citation\_check.json and round22\_citation\_check.json.
