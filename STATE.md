# State of knowledge at kickoff (6 Dec 2026)

Each item carries a status and its audit points. Statuses: proved, checked,
computed, sourced, derived (argued in the planning session, not yet audited),
conjectured, open. "Read depth" says how far a source was actually read.

## E1. The twist as a class

**Status.** Classification: sourced (Cai, Fürer, Immerman 1992, not read in full).
Cohomological form: derived, and computed in `checks/line1_twist_check.py`.

Let $G=(V,E)$ be a connected graph with a charge $t\colon V\to\mathbb{Z}_2$. The
CFI graph $G^t$ has two vertices $e^0,e^1$ for each edge, and for each vertex $v$ one
gadget vertex for each set $S$ of edges at $v$ with $|S|\equiv t(v)$. The gadget
vertex $S$ is joined to $e^1$ for $e\in S$ and to $e^0$ for the other edges at $v$.

Flipping the pairs of a set $F\subseteq E$ maps $G^t$ to $G^{t+\partial F}$, where
$\partial\colon\mathbb{Z}_2^E\to\mathbb{Z}_2^V$ is the boundary map. Hence:

- Isomorphism types over $G$ are $\operatorname{coker}\partial\cong\mathbb{Z}_2$:
  the total charge. The CFI query asks for it.
- The flips that are automorphisms are $\ker\partial$, the cycle space.
- Cover $G^t$ by its vertex gadgets. Let $\mathcal{A}_v$ be the even subsets of the
  edges at $v$ and $\mathcal{A}_e=\mathbb{Z}_2$. With
  $\delta\colon\bigoplus_v\mathcal{A}_v\to\mathbb{Z}_2^E$,
  $H^0=\ker\delta\cong$ cycle space and
  $H^1=\mathbb{Z}_2^E/\langle\text{even subsets of stars}\rangle\cong\mathbb{Z}_2$.
- For every proper $U\subsetneq V$ the boundary map onto $\mathbb{Z}_2^U$ is
  surjective: twisted and untwisted graphs agree locally.

Proof sketch for $H^1$: pairs of edges at a common vertex generate all even-weight
vectors of $\mathbb{Z}_2^E$ because the line graph of a connected graph is connected.

**Audit points.** Compare with the 1992 paper in full. Compare with the presheaf of
local partial solutions (Abramsky and others 2015; Ó Conghaile 2022): is there a
comparison map between the two classes? Run the novelty protocol before any claim.

## E2. Kernel, cokernel, and the proposition on unique solutions

**Status.** Derived. Steps 2 and 3 computed in `checks/unique_solution_check.py`.
Step 4 sourced in part.

For a system $Ax=b$ over $\mathbb{F}_2$ given as a structure with unordered variables
and equations:

| Kernel | Cokernel | Example | FPC | CPT |
| --- | --- | --- | --- | --- |
| trivial | trivial | square nonsingular | solution definable | definable |
| trivial | non-trivial | multipedes; overdetermined, at most one solution | solvability not definable (Proposition U) | definable when segments are linearly ordered; open otherwise |
| non-trivial | non-trivial | Tseitin systems, CFI | not definable | definable over ordered or finely preordered bases; open in general |
| non-trivial | trivial | full row rank | always solvable; no single solution definable in general | the same |

Row 1: determinant and inverse of a square matrix over a finite field are
FPC-definable (Blass, Gurevich, Shelah 2002 and Dawar, Grohe, Holm, Laubner 2009, as
reported in Dawar and others 2013; that paper was read through a summary). For an
$I\times J$ matrix with $|I|=|J|$ use $x=(A^{\mathsf T}A)^{-1}A^{\mathsf T}b$:
$A^{\mathsf T}A$ is $J\times J$ and nonsingular when $A$ is.

**Definitions (Gurevich and Shelah 1996, arXiv math/9411236).** A 3-uniform
hypergraph is *odd* if every nonempty vertex set $X$ meets some hyperedge in an odd
number of points (Def. 2.3.1). A set $X$ is dense if $|X|\le 2[X]$, with $[X]$ the
number of hyperedges inside $X$; the hypergraph is *$l$-meager* if no set of size at
most $2l$ is dense (Def. 2.1.1). Odd $l$-meager hypergraphs of every large size exist
(Thm 3.1). A *2-multipede* has segments, two feet per segment, a hypergraph on the
segments, and for each segment hyperedge exactly four *positive* foot triples above
it, forming one class under swapping the feet of two segments (Defs 4.1 to 4.3). In
an odd 2-multipede an automorphism that fixes all segments fixes all feet (Lemma 4.1).

**Proposition U.** No formula of fixed-point logic with counting, and none of
infinitary counting logic with finitely many variables, decides solvability on the
class of $\mathbb{F}_2$-systems with at most one solution. Nor does one define the
solution.

1. Take an odd, $2k$-meager hypergraph and the multipede $M$ over it in standard
   form (feet $(s,0),(s,1)$; a triple is positive iff its bits sum to 0). Oddness
   makes the incidence map from segment sets to hyperedge sets injective.
2. The *feet-system* $\Sigma(M)$: one variable $z_f$ per foot; $z_f+z_{f'}=1$ for the
   two feet of each segment; $z_a+z_b+z_c=1$ for each positive triple. It is
   first-order interpretable in $M$ without choices. Its solutions are the
   orientations of $M$. There is at most one.
3. $\Sigma(M)+[z_f=1]$ has at most one solution and is solvable iff $f$ lies in the
   orientation.
4. Lemma 4.2 of Gurevich and Shelah, as read: for a $2k$-meager 2-multipede with
   constants for the segments, no sentence of $L^k_{\infty\omega}$ with counting
   distinguishes it from the multipede obtained by permuting the two feet of one
   segment. A formula deciding solvability would separate the two feet via step 3.

**Audit points.** (a) The first line of Lemma 4.2 was cut off in the copy that was
read: check the exact statement, the role of the constants, and the relation between
$k$ and the meagerness parameter. (b) Count the variables that the interpretation
adds. (c) The proposition may be known. Grädel and Pakusa 2019 name multipedes among
the classes whose isomorphism problem reduces to linear systems.

**Two consequences, if U stands.** The proved bridge passes the unique-witness test:
the solution set is a point or empty and the obstruction is the class of $b$ in the
cokernel. And the test is sharp, by row 1. Over $\mathbb{F}_2$ the matrix
$A^{\mathsf T}A$ of every feet-system is singular: the indicator of the two feet of a
segment lies in its kernel (computed).

## E3. Hypercubes: sizes, and a caution

**Status.** Computed. The CFI graph over $Q_n$ has $N=2^n(n+2^{n-1})$ vertices;
$|\mathrm{Aut}(Q_n)|=2^n n!$.

| $n$ | 8 | 16 | 20 | 32 | 64 |
| --- | --- | --- | --- | --- | --- |
| $\log_2\lvert\mathrm{Aut}\rvert / \log_2 N$ | 1.54 | 1.94 | 2.08 | 2.38 | 2.83 |

The group outgrows every power of $N$, but passes $N^2$ only near $n=18$. Small
cases cannot show the asymptotic obstruction. Experiments must measure structure
(supporting partitions, fan-in dimension), not orbit counts.

## E4. The gap in Pago 2023

**Status.** Sourced through a summary of the full text (arXiv 2302.05426). Proofs
not read.

- **Theorem 1.** A CPT program for the CFI query that is super-symmetric and
  CFI-symmetric yields XOR-circuits over the base graph with polynomially many
  gates, polynomial orbit, sensitivity to $\Omega(\mathrm{tw})$ edges, and fan-in
  dimension $O(\log N)$.
- **Theorem 2.** Over hypercubes no family has polynomially many gates, orbit size
  one, the same sensitivity, and logarithmic orbits of each gate under the
  stabilizer of each parent and child.
- **Open questions listed in its appendix:** tree-like circuits with orbit size
  above one; removal of the bound on parents per orbit; wider use of the even-path
  technique; a stronger form of its Theorem 75 on supporting partitions; reasoning
  about the sets $X(g)$ in an orbit; arithmetic circuits with weaker symmetry;
  the belief that a strong support theorem fails for hypercubes.

Closing the gap covers programs of the known kind only.

## E5. Schaefer's classes under symmetric solvers

**Status.** Sourced, not read in full (Atserias, Bulatov, Dawar 2009; Barto and
Kozik 2014).

| Constraints | Polynomial time | FPC | CPT |
| --- | --- | --- | --- |
| Horn, dual Horn, 2-SAT | yes | yes, by fixed points | yes |
| affine | yes | no | open |
| all others | NP-complete | no, unconditionally | unknown |

## E6. Selectors

**Status.** Proved here. A selector natural under bijections of the variables must
pick a solution fixed by every automorphism of the formula; $x\oplus y$ has none.
So no symmetric selector exists at any cost. This excludes the object and bounds
nothing (test 4). **Conjectural:** a term polymorphic in the type of names, with only
an equality test, is natural under partial injections by parametricity; with formulas
over an abstract type of finite sets such terms are symmetric solvers by typing.
Whether the class they define equals CPT is not known to us.

## E7. Three ways a code hides its extension

**Status.** A reading of the sources.

| Hiding by | Mechanism | Source, read depth |
| --- | --- | --- |
| Diagonalization | an oracle built against each analyst | Baker, Gill, Solovay 1975, not read |
| One-wayness | pseudo-random functions | Razborov, Rudich 1997, not read; Barak and others 2012, sections 5, 9, appendix A |
| Unprovability | no short proof that a simulator fails | Ilango 2025, full; Krajíček 2026, full |

Krajíček 2026 (arXiv 2607.13540): a prover is zero-knowledge relative to a theory
$T$ if $T$ has no short proofs that no small simulator exists (Def. 2.1). It exists
when a NIWI exists and a sequence of tautologies is hard for an extension $T^*$ of
$T$ (Thm 2.2). "Indistinguishable from true" follows (Thm 2.4). If $T$ adds the
axiom that the tautologies are tautologies, the property is lost. With demi-bits and
a shared random string one gets zero-knowledge in the usual sense (Section 3).
Ilango, ECCC TR25-190 (abstract only): from the conjecture that no NP-constructive
natural property is useful against P/poly, a single non-uniform proof complexity
generator hard for all proof systems. So unprovability against all proof systems is
obtained from the natural-proofs barrier in its nondeterministic form.

The refutation of the scaled-down Rice conjecture announced in Ilango 2025 was not
found as of 6 Dec 2026.

## E8. Code against black box

**Status.** From the analysis record, Rounds 19 and 20. The feasible form of the
Kreisel–Lacombe–Shoenfield theorem is the deterministic Black-Box Hypothesis
(Barak and others, Conjecture 5.1; Impagliazzo and others 2017). It fails if SAT is
easy. **Splicing lemma (derived there, computed):** let $A$ be an extensional
functional on circuits with $A(C)\ne A(C')$. Let $S_t$ compute $C'(x)$ for $x<t$ and
$C(x)$ otherwise. Binary search over $t$ finds, with $n+2$ calls to $A$, a point $t$
with $C(t)\ne C'(t)$.

## E9. Best bridges for unrestricted Boolean code

**Status.** From memory; sources not read in full. Issue Z-06 verifies the table.

| Bridge | Cost-to-structure lemma | Obstruction | Reach |
| --- | --- | --- | --- |
| Gate elimination | fewer than about $3.1n$ gates: constant on a large affine subspace | affine dispersers | linear bounds only (Li, Yang 2022) |
| Collapse | NP in P/poly: the hierarchy collapses to level 2 | diagonalization at level 2 | fixed polynomials, level 2 and above; relativizes (Karp, Lipton 1980; Kannan 1982) |
| Easy witnesses | NEXP in P/poly: witnesses have small circuits | a satisfiability algorithm that beats exhaustive search | lemma for all circuits; obstruction only up to ACC (Impagliazzo, Kabanets, Wigderson 2002; Williams 2014; Murray, Williams 2018) |
| Alternation trading | fast SAT in small space speeds up alternation | hierarchy theorems | time $n^{1.8}$ with small space (Williams 2008) |
| Proofs as codes | a short resolution refutation is narrow | expansion; Tseitin formulas, the twist again | resolution and relatives (Urquhart 1987; Ben-Sasson, Wigderson 2001) |
| Stable algorithms | low degree or locality gives stability under small changes of the instance | the overlap gap of random $k$-SAT; blind to linear algebra | average case (Gamarnik 2021; Bresler, Huang 2022) |
| Theories as codes | a proof in weak arithmetic yields a feasible witness | known hardness | theories near PV; nothing for ZFC (Krajíček, Oliveira 2017; Li, Oliveira 2023) |
| Formal complexity measures | amortized complexity equals the best formal measure | none yet | amortized models only (Robere, Zuiddam 2022) |

The arithmetic case differs in kind: an arithmetic circuit determines its
polynomial, a Boolean function has many representations, and testing equality of
arithmetic codes is easy with randomness. The proofs of VP ≠ VNP of November 2026
use the asymptotic spectrum, with invariants that exist by Zorn's lemma (analysis
record, status note of 23 Nov).

## Open questions

- Q1. Is Lemma 4.2 as stated in E2? (T-01)
- Q2. Is Proposition U in print? (T-05)
- Q3. Does CPT decide unique-solution systems without an order on the segments? (A-03)
- Q4. Does CPT decide the CFI query over hypercubes? The open problem. (H, A)
- Q5. Which open question of Pago 2023 first? (H-04, gate 1)
- Q6. The table of E2 over $\mathbb{Z}_p$, $\mathbb{Z}_{p^k}$ and finite abelian
  groups: where do rank logic and Lichter's example over $\mathbb{Z}_{2^i}$ sit? (T-06)
- Q7. A scaled-down Rice theorem for FPC analysts? (S-03)
- Q8. Name-parametric polytime terms against CPT. (S-05)
- Q9. A comparison map between the class of E1 and the Čech obstruction of the
  presheaf of local solutions. (T-04)
- Q10. A problem in polynomial time, undefinable in FPC, with no twist? (Z-04)

## Lessons already paid for

- A hypothesis was called new and was in print under another name (the Black-Box
  Hypothesis). Search under at least three names before any claim.
- A table listed a solved problem as open against the record's own earlier entry.
  Check the record before stating a status.
- An inference about what a refutation would contradict did not follow. State what
  the assumptions exclude, not what they suggest.
- A guessed DOI resolved to another paper. Every identifier is resolved and its
  title compared before it is used.

## Updates after block 1 (7 Dec 2026)

The items above are the kickoff text and are left as written. Where an audit has
since corrected or settled one, the audited note wins. Each line names the hand-in it
rests on. Details and limits are in `notes/gates/gate-1.md`.

- **E1.** Proved in `notes/t/T-04-twist-note.md` (second audit: pass). Corrections:
  "isomorphic over $G$" means preserving the fibres; the class of $G^t$ is a torsor
  class in one group $H^1\cong\mathbb Z_2$, for at least two vertices and a non-empty
  edge set. The classification is in print. Local triviality follows in one line from
  a lemma in print. For the cohomological form: no source found after the searches of
  T-05.
- **E2, Proposition U.** Audited (T-02, T-03): it stands for
  $C^\omega_{\infty\omega}$, with a $(3k_0+2)$-meager hypergraph for $k_0$ variables.
  For fixed-point logic with counting it is conditional on an inclusion not read in a
  primary source. Step 4 as written above quotes the lemma of the arXiv preprint,
  which differs from the journal's and does not give the step; the journal lemma does,
  in a reading derived from its proof. The decision half is in print in substance
  (Bodirsky and Rydval, arXiv 2002.09451v8, Prop. 4.21). Q1 and Q2 are answered.
- **E2, the table.** Its entry for choiceless polynomial time in row 2 is not audited
  (A-02, second audit pending).
- **E4.** Corrected by `notes/h/H-01-statement-sheet.md` (audited): five differences,
  among them that Theorem 1 is informal and that the gap has three entries. The
  paper's hypercube lower bound rests on steps not all checked here (H-05, A-06).
- **E5.** Corrections are proposed in `notes/s/S-02-schaefer-symmetric.md` on branch
  `team/s`; the first audit confirmed seven of them; the reworked note awaits its
  second audit.
- **E6.** The no-selector lemma needs a hypothesis of extensionality: on raw terms a
  selector natural under bijections exists (audit of S-01; the reworked proof awaits
  its second audit).
- **E8.** The status is derived, not computed: no script for it was in the
  repository. An audit script now tests the lemma for three variables.
- **Q4.** A procedure for the CFI query over hypercubes of dimension at least 3,
  without an order and without counting, passed two audits (A-04). Its program is
  written out (A-07); definability is derived, not proved; it is claimed for the
  convention of E1 only, not for the convention of the literature (A-10 is open).
- **Q9.** Answered in part by Theorems 5.3 to 5.6 of the twist note.

Lessons paid for in block 1:

- A preprint and its journal version can state different lemmas under one number.
  Read the version that is cited, and say which.
- A status of "computed" needs the script in the repository.
- A bound can match the script and not the program text. Count from the text.
- A novelty search is never complete. Three of four were failed by an auditor who
  found a nearer source.

## Updates after block 2 (7 Dec 2026, evening)

Each line names the ruling or hand-in it rests on. The audited notes win over the text
above.

- **E2, Proposition U.** Proved for $C^\omega_{\infty\omega}$ and for fixed-point logic
  with counting (inflationary or monotone least fixed points), with no condition
  (`ledger/2026-12-07-T-02-chair-2.md`): the existence theorem of Gurevich and Shelah
  (their Thm 3.1) is written out and audited in
  `notes/t/T-09-existence-of-meager-hypergraphs.md`. The lemma it rests on is written out in
  `notes/t/T-08-lemma-4-2-proof.md`. The inclusion is sourced from Otto 1997, Cor. 4.20.
- **E2, the table, row 2, CPT.** "Definable when segments are linearly ordered" stays
  derived; it needs counting and holds for multipede systems. "Open otherwise" is
  supported by no source read; read it as "not settled by the sources read" (second
  audit of A-02).
- **Q4.** For hypercubes of dimension at least 3 the CFI query is decided by a
  choiceless program without counting, in $5n+\lceil\log_2(n-1)\rceil+15$ steps and
  with at most $20N^2$ active objects: proved (`ledger/2026-12-07-A-07-chair-3.md`). "Proved" was first ruled, then suspended when a blind referee audit found that one lemma (the gluing of quarter sets) had no written proof, and restored when the lemma was written out and the referee passed the revision. It is a promise result. It
  holds for the structures of E1, of Pago 2023 and his dissertation, and of the two
  algorithm papers without their preorder (A-10, audited twice). The scheme's main
  theorem, its two lemmas, its sizes, the automorphism group of the input and the
  invariance of the table under it are checked in Lean (all statements). One
  building block is in print (Abu Zaid and others 2014); for the union over all halving
  splits, the gluing, the table over subcubes and the equality join: no source found
  after the searches of `notes/a/A-08-novelty-search.md`. Nothing has left the
  repository. No person has read the proof.
- **E4.** Lemma 74 of Pago 2023 is proved here in a uniform form with explicit
  thresholds, on three statements of Dixon and Mortimer (H-10). One bound in the paper's
  proof is unjustified in general and is replaced. The support lower bound still has
  only a derived repair (A-06).
- **Q6.** A conjectured table beyond $\mathbb F_2$ with audited marks per cell
  (`notes/t/T-06-table-beyond-F2.md`). Rank logic decides systems over a fixed group of
  squarefree exponent; the open case is $\mathbb Z_{p^e}$, $e\ge2$.
- **E8.** Splicing lemma. *Search and count:* if $A(C)\ne A(C')$, binary search over the splices $S_t$ returns
  $t$ with $C(t)\ne C'(t)$ using $n+2$ calls of $A$, and $n+1$ calls when $A(C)\ne A(C')$ is given, not checked.
  A written proof is in `notes/s/S-06-splicing-novelty.md` §3.1, steps 1–9, audited step by step in
  `ledger/2026-12-07-S-06-auditor-2.md`. It is tested by `checks/audit_S-06_splice.py` (exhaustive for $n\le 3$,
  sampled to $n=10$), `checks/S-06_specialization_check.py` and `checks/audit2_S-06_count.py`. Proved, by the
  chair's ruling of 7 Dec on that audit. *Size bound* $\lvert S_t\rvert=\lvert C\rvert+\lvert C'\rvert+O(n)$,
  and with it polynomial time: derived, not written out. *In print:* found in substance in the proof of Theorem 6.2
  of Boyle, Chung, Pass, full version, ePrint 2013/650, §6.1, pp. 31–36. The TCC 2014 version, doi
  10.1007/978-3-642-54242-8_3, pp. 66–69, has the overview only. The lemma follows by specialization: the
  obfuscator is the identity and $A$ is deterministic and extensional, so advantages are exact, one path is
  followed, and the bound on differing inputs is not used. Cite the argument, not Figure 2 or Lemma 6.3 as
  printed: the printed indices need repair. *What the statement here adds:* the exact case on its own, for every
  deterministic extensional functional with string values, with no bound on the number of differing points, one
  path and an exact count of calls. An exact binary search over a chain of hybrids appears earlier, in automata
  learning: Rivest, Schapire 1993, §4.5, doi 10.1006/inco.1993.1021.
- **E5, E6.** Entered below as audited.
- **E9.** Entered below as audited (second audit of Z-06: pass).
- **The open problem.** Two preprints of September 2026 with an organisation as author
  (doi 10.83295/w6f2-js7n and a second of the next day), not refereed by people, claim a
  problem in polynomial time that is not definable in choiceless polynomial time with
  counting. By the chair's ruling they are recorded as claims and change no status
  here. Issue A-13 reads the first in full against the scheme of A-04.

Lessons paid for in block 2:

- A passed audit is not a guarantee: an audited repair carried an unjustified bound
  that a later run found.
- Two printed forms of one game need not be equivalent. Cite the form that is used.
- A clock time is read from the clock, not estimated.

## E5 and E6 as audited (entered 7 Dec 2026)

This text replaces items E5 and E6 above. It was written by Team S, checked line by
line by an auditor (`ledger/2026-12-07-S-02-auditor-3.md` on branch `team/s`), and
entered by the chair with that audit's rewordings. Source file:
`notes/s/S-02-proposed-text-for-STATE-E5-E6.md`.

## E5. Schaefer's classes under symmetric solvers

**Status.** Cell by cell, as marked below. $\Gamma$ is a finite set of relations on
$\{0,1\}$; an instance is a finite structure in the signature of $\Gamma$, with the
variables unordered. The classes are taken in the polymorphism form (Chen 2006,
Thm 3.20). A language can lie in several classes; the first row that applies governs,
and the cells say so where it matters.

| Constraints | Polynomial time | FPC | CPT | Definable solution |
| --- | --- | --- | --- | --- |
| 0-valid or 1-valid | yes, trivially | yes, first-order | yes | yes: the constant assignment, first-order |
| Horn, dual Horn | yes | yes, in LFP without counting; complement in monadic Datalog | yes, even without counting | yes: the least (greatest) solution, in LFP |
| 2-SAT (bijunctive) | yes | yes, in LFP without counting; complement in Datalog | yes, even without counting | bijunctive and in no class above: no isomorphism-invariant selector, at any cost |
| affine, in no other class | yes | no; not even in $C^\omega_{\infty\omega}$ | open as far as the sources read show | affine and in no other class: no isomorphism-invariant selector, at any cost |
| all others (in none of the six classes) | NP-complete | no, unconditionally; not even in $C^\omega_{\infty\omega}$ | no if $\mathrm P\ne\mathrm{NP}$; without that assumption no source found | no isomorphism-invariant selector, at any cost |

Each line with its support. "Note" is `notes/s/S-02-schaefer-symmetric.md`.

- **Row 0-valid, 1-valid** (missing in the old table). If no
  relation of $\Gamma$ is empty, every instance is satisfied by the constant assignment
  and $\mathrm{CSP}$ is defined by $\top$. In general an instance is satisfiable iff no
  atom of an empty relation occurs, a first-order condition. The selector $y\ne y$ (for
  1-valid, $y=y$) defines a solution. Proved (Note 2.1, Proposition T) [S02], [S02-A2].
  "All others" excludes this row.
- **Horn, dual Horn, 2-SAT: polynomial time.** Sourced: Chen 2006 (arXiv cs/0611018),
  Thm 3.20, p. 12, statement [S02-A2].
- **Horn, dual Horn: FPC, definable solution.** Complement in monadic Datalog, class
  in LFP without counting, least solution in LFP. Proved for languages given by Horn
  CNFs (Note 2.2, Proposition H) [S02], [S02-A2]. For the polymorphism form it also
  needs the dictionary direction "$\wedge$ a polymorphism implies Horn CNF", not read
  (computed for arity $\le3$ by [S02-A2], part D).
- **2-SAT: FPC.** Complement in Datalog, class in LFP without counting. Derived,
  conditional on the criterion of Aspvall, Plass, Tarjan 1979, not
  read (Note 2.3, Proposition B) [S02], [S02-A2]. For the polymorphism form it also
  needs the dictionary direction "majority a polymorphism implies 2-CNF", not read
  (computed for arity $\le3$ by [S02-A2], part D).
- **First three rows: CPT.** LFP is contained in CPT without counting: sourced, Dawar,
  Richerby, Rossman 2008 (doi 10.1016/j.apal.2007.11.011), Thm 22, p. 43 [S02-A2].
  The CPT cells carry the conditions of the FPC lines above.
- **Bijunctive, affine and all others: definable solution.** For every $\Gamma$ with none of
  constant 0, constant 1, $\wedge$, $\vee$ as a polymorphism there is a satisfiable
  instance with an automorphism that fixes no solution; so no isomorphism-invariant
  selector exists (Note 2.7, Lemma Q, Proposition S). Proved; computed (Lemma Q for
  arity $\le4$; Proposition S on the 46 single relations of arity $\le3$ that meet the
  hypothesis, and on further languages by the audit's independent code) [S02],
  [S02-A2]. The qualifier "in no
  class above" is required: $\{x\le y\}$ and $\{x=y\}$ (bijunctive, 0-valid) and
  $x+y+z=0$ (affine, 0-valid) have a first-order selector ([S02-A2], defect E1;
  wording entered in [S02-3]).
- **Affine: polynomial time.** Sourced: Chen Thm 3.20, p. 12 [S02-A2].
- **Affine: FPC.** The old cell "no" is false as worded: affine languages that are
  also 0-valid, 1-valid or bijunctive (such as $\{x=y,\ x\ne y\}$) are definable. For
  affine languages in no other class: not definable in $C^\omega_{\infty\omega}$, hence
  not in FPC. Sourced for $E_{G,3}$: Atserias, Bulatov, Dawar 2009
  (doi 10.1016/j.tcs.2008.12.049), Thm 10, p. 1672. Proved for every such $\Gamma$
  (Note 2.4, Proposition A with Lemmas M, P) [S02], [S02-A2]. In the relational
  reading of the labels it also needs the unread dictionary direction.
- **Affine: CPT.** Open as far as the sources read show: DRR 2008, Section 9, p. 49;
  Pago 2023 (arXiv 2302.05426), Section 1, pp. 1 to 3; Bodirsky, Moorhead 2025
  (arXiv 2505.11395v1), Section 1, p. 3, for Maltsev CSPs as a class. These record
  that the question is open. Literature after May 2025 not checked [S02-A2].
- **All others: NP-complete.** Sourced: Chen Thm 3.20, p. 12, with its hardness proof,
  pp. 17 to 18 [S02-A2]. 0-valid and 1-valid languages are excluded.
- **All others: FPC.** "No, unconditionally" stands, and holds for
  $C^\omega_{\infty\omega}$. Proved (Note 2.5, Proposition N), from ABD Thms 10, 14,
  Lemma 19 and Chen Thm 5.1 [S02], [S02-A2].
- **All others: CPT.** No if $\mathrm P\ne\mathrm{NP}$: sourced pieces, DRR 2008,
  Section 4.4, p. 37, with Chen Thm 3.20. Without that assumption: no source found
  after the web search listed in Note 2.6 (not a systematic search; not repeated by
  the audit). A CPT(Card) lower bound for $E_{\mathbb Z_2,3}$ would transfer to every
  NP-complete Boolean language **if** CPT(Card) is closed under Datalog-reductions:
  derived, conditional on that closure, which has no source [S02], [S02-A2].
- **A caveat on a source.** ABD Thm 22 and Cor. 23 (p. 1682), ICALP 2007 Thm 15 and
  Cor. 16, and NI07002 Cor. 27 (p. 19) carry no core hypothesis as printed. The
  structure $(\{0,1\};x+y+z=0)$ refutes them: its CSP is defined by $\top$, and its
  algebra admits type 1 or 2. Proved, conditional on Hobby and McKenzie Thm 7.2 as
  quoted by ABD (Note 2.1) [S02], [S02-A2]; the corollaries named in [S02-A2], E2.
  For cores they are used as stated.
- **Not used by the table.** For a finite core $B$: $C^\omega_{\infty\omega}$-definable
  iff $\mathrm{var}(\mathbf B)$ omits types 1 and 2 iff bounded width iff complement in
  Datalog. Derived (Note 2.5): ABD Cor. 23 for cores; Barto and Kozik 2014, Conj. 4.3
  (p. 3:7) confirmed through Thm 6.6 (p. 3:10), sourced in this form; the link to a
  Datalog complement stated without proof by Barto and Kozik and by Barto, Krokhin,
  Willard 2017 [S02-A2]. The wording "no pp-construction of 3-LIN($p$)" is the
  survey's (Barto, Krokhin, Willard 2017, doi 10.4230/DFU.Vol7.15301.1, Thm 67,
  p. 31), not Barto and Kozik's.
- **Read depths.** ABD 2009, journal text, sections: pp. 1666 to 1672 in full; p. 1675;
  Thm 14 with proof (p. 1677); Thm 18 with proof; Lemma 19, statement and part of its
  proof (pp. 1679 to 1680); Section 6
  (pp. 1681 to 1682). Chen 2006: Section 5 in full, and the statements used. DRR 2008:
  Section 4.4, Thm 22 (statement), Section 9. Pago 2023 and Bodirsky, Moorhead 2025:
  Section 1. Barto, Krokhin, Willard 2017: Section 5.5 with Thm 67 (pp. 30 to 31).
  Barto and Kozik 2014 (doi 10.1145/2556646), sections: pp. 3:1 to 3:8 ([S02-A2]),
  statements on pp. 3:6, 3:7, 3:10 ([S02-3]); proofs of Sections 6 to 8 not read; not
  needed for the table. Not read: Aspvall, Plass, Tarjan 1979; Hobby, McKenzie 1988;
  Larose, Zádori 2007; Schaefer 1978 (used through Chen).

## E6. Selectors

**Status.** Proved, with the hypotheses stated below; the comparison with CPT (last
but one line) is derived and conditional. This excludes the object and bounds nothing
(test 4).

- **No-selector lemma, with its hypothesis.** A selector on formulas that is natural
  under bijections of the variables picks a solution fixed by every bijection that
  fixes the formula. This holds in any syntax (S-01 note, Lemma 7.10.1). If the
  selector is also **extensional**, that is, depends on a formula only through its
  solution set, it picks a solution fixed by every bijection that preserves the
  solution set. $\mathrm{Sat}(x\oplus y)=\{01,10\}$ is preserved by the swap of $x$
  and $y$, and neither solution is fixed. So no extensional selector natural under
  bijections exists, at any cost (S-01 note, 7.9.2 and Lemma 7.10.2). Proved [S01],
  [S01-A2].
- **The hypothesis is needed.** On raw terms over $(0,1,\neg,\wedge,\vee)$ no formula
  for $x\oplus y$ is fixed by the swap: a bijection fixes a raw term iff it fixes every
  variable that occurs in it (Lemma 7.10.4). The lex-least solution in the order of
  first occurrence of the variables is a selector natural under all bijections, and
  not extensional (Example 7.11). Proved; computed on all terms of size $\le6$ over
  three variables [S01], [S01-A2]. The step of the old text that fails is "$x\oplus y$
  has the swap as an automorphism", not the naturality step [S01-A2]. Naturality of
  this selector under partial injections, or its parametricity, is not proved
  ([S01-A2], n3).
- **What can replace extensionality.** A syntax in which some formula for $x\oplus y$
  is fixed by the swap: CNF as a set of clauses, each a set of literals, or a formula
  given as a structure (Lemma 7.10.3). Proved [S01], [S01-A2]. In the structure form,
  for every Boolean language with none of constant 0, constant 1, $\wedge$, $\vee$ as
  a polymorphism there is a satisfiable instance with an automorphism that fixes no
  solution, so no isomorphism-invariant selector exists (S-02 note, Proposition S;
  see E5) [S02], [S02-A2].
- **The free theorem, under a hypothesis on names.** Hypothesis (H): names are atoms,
  distinct from numbers, booleans, the unit value, formal pairs and sets. Under (H),
  in the first-order calculus $\mathcal N$ of `notes/s/S-05-name-parametric-terms.md`
  (a type of names, reached only by an equality test and,
  through finite sets, by a cardinality primitive and a singleton test; finite sets with
  big union, products, booleans, numbers, a while loop, an explicit polynomial clock),
  every program commutes with every injective partial map of names that is defined on
  the names of its input, with the same cost (S-05 note, Lemmas 1, 2 and the theorem of
  3.3). Consequences:
  equivariance, no invented names, genericity. Proved; computed on random terms
  [S05], [S05-A2].
- **Why partial injections, and why (H).** Partial injections are the largest class of
  relations that the equality test and the cardinality primitive preserve; under a
  clock no other relation works, even without them (S-05 note, 3.1). Without (H) the
  clocked theorem fails: a name that is also a number, a boolean, $()$, $\emptyset$ or
  a pair changes size under renaming. Proved by counterexample; computed [S05],
  [S05-A2].
- **The corollary for E6.** Under (H), every term of type $\mathsf{Cnf}\to\mathsf{Asg}$,
  with formulas as sets of clauses over names, is a natural (equivariant) map. For
  $x\oplus y$ its output is fixed by the swap, so it is not a model: no such term is a
  selector, at any cost (S-05 note, 3.4). Such terms are natural maps, not solvers:
  they need not solve anything. Not excluded: deciders, terms that return sets of
  models, selectors that succeed only on formulas without such symmetric pairs, and
  selectors given an order of the variables. Proved [S05], [S05-A2].
- **Against CPT.** $\mathcal N$ has types of bounded depth, so its polynomial-time
  queries form a class strictly inside CPT(Card): derived, conditional on three
  compilation steps G1 to G3 that are asserted and not written out, with Dawar,
  Richerby, Rossman 2008, Thm 17 and Cor. 41 (statements sourced). With an inductive
  type of hereditarily finite sets the class matches CPT(Card): derived sketch, gaps
  G1 to G4 (S-05 note, Section 4) [S05], [S05-A2].
- **Sources.** The free theorem uses the standard method of logical relations. Beeri,
  Milo, Ta-Shma 1996 (doi 10.1145/237661.237689, sections; published text compared by
  [S05-A2]) prove parametricity for list functions of the second-order
  $\lambda$-calculus and transfer it to sets for L-to-S types; the case with equality
  is stated there as an adaptation, without proof. Buneman, Naqvi, Tannen, Wong 1995
  (doi 10.1016/0304-3975(95)00024-Q), Thm 6.1, is naturality under morphisms of their
  language, for an algebra without equality, loop or clock. Neither covers
  $\mathcal N$. No claim is made that the theorem is not known in this or another form.

## E9 as audited (entered 7 Dec 2026)

This table replaces the table of item E9 above, which was written from memory. It is
the table of the second audit of Z-06 (`ledger/2026-12-07-Z-06-auditor-2.md` on branch
`team/z`), entered by the chair unchanged. Cells that rest on a derivation and not on
a source are marked there. Two derivations on row 1 were written by that auditor and
are not checked by a second reader. Not held: Kannan 1982; Karp and Lipton 1980 (the
1982 journal text is held). The catalogue entries are B-030 to B-037.

| Bridge | Cost-to-structure lemma | Obstruction | Reach | Status and sources |
| --- | --- | --- | --- | --- |
| Gate elimination | A $B_2$ circuit with fewer than $3.1n-26.1d-25.6$ gates computes a function that is constant on some affine subspace of $\mathbb F_2^n$ of dimension $d$, for every $d$, linear $d$ included [derived from Li–Yang Thm 4.1, Cor 3.8, Def 3.6 and the LP values; Thm 3.9 prints $n/2+d$ for $n/2+5d/2$, a slip]. The source's form: an affine disperser for sublinear dimension needs $3.1n-o(n)$ gates (Thm 1.1) | explicit affine dispersers for sublinear dimension, computable in polynomial time (cited by Li–Yang p. 7; constructions not read) | linear so far. Golovnev–Hirsch–Knop–Kulikov (Thms 3, 5, Cor 7) bound the gain per step of gate elimination with $m$ substitutions per step and a subadditive measure on gadget compositions $h\circ g$; Li–Yang (Remark, p. 4) cite this limit. Such a composition is constant on a coordinate subspace of dimension $nm$ out of $nk$ variables, and a restriction of a disperser for dimension $d$ to an rdq-source with $r$ free variables can be one only if $r<2dk/m$; so the limit constrains only the last $O(d)$ substitutions and does not bound this bridge [derived]. A natural-proofs limit conditional on subexponentially strong one-way functions (Golovnev et al. §4) | Thm 1.1 and the cited statements sourced (sections; Li–Yang §4.1 not read). The $d$-form and the application of the limit: derived, not independently audited. Li–Yang 2022, doi 10.1145/3519935.3519976 (ECCC TR21-023); Golovnev et al. 2016, doi 10.4230/LIPIcs.MFCS.2016.46; Lemma 3.7 confirmed for every $d$ in Find et al., doi 10.1007/s00037-023-00246-9 (ECCC TR15-166 rev. 2, Lemma 3.2.1) |
| Collapse | $\mathrm{NP}\subseteq\mathrm{P/poly}\Rightarrow\Sigma_2^p=\bigcup_i\Sigma_i^p$; level 2 is credited in the source to Sipser. The step: polynomial advice turns the recursive definition of the $\Pi_3^p$-complete set $A_3$ into one $\exists\forall$ formula | counting: the lexicographically first function on $O(\log n)$ bits of circuit complexity above $n^k$ is defined in $\Sigma_3$; then a win–win through the collapse | $\Sigma_2^p\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$ (Kannan); fixed polynomials only. Relativizes [derived] | Lemma sourced: Karp–Lipton 1982, Thm 6.1, Lemma 6.2, doi 10.5169/seals-52237 (printed pp. 204–206, full proofs). Obstruction and reach read only in an exposition: R. Tell, lecture notes 2025, lecture 3, Thms 2–4 (no identifier). Kannan 1982, doi 10.1016/S0019-9958(82)90382-5, not opened; his exact class and the year 1982 or 1984 unresolved. Karp–Lipton STOC 1980 not opened |
| Easy witnesses | $\mathrm{NEXP}\subset\mathrm{P/poly}\Rightarrow$ every yes-instance of an NEXP verifier has a witness that is the truth table of an $n^d$-size circuit (IKW Thm 31); $\mathrm{NP}\subset\mathrm{SIZE}[n^k]\Rightarrow$ NP witness circuits of size $n^{ck^3}$ (Murray–Williams Lemma 1.2) | a $\mathcal C$-SAT algorithm in time $O(2^n/n^k)$, or a nondeterministic GAP-$\mathcal C$-UNSAT algorithm, combined with the nondeterministic time hierarchy (Williams Thm 1.3, p. 8) | the lemma holds for unrestricted circuits; the obstruction is realized up to ACC∘THR (NQP: Murray–Williams; NEXP: Williams STOC 2014, cited there, not opened; later work not searched). Does not relativize: oracles with $\mathrm{NEXP}^A\subset\mathrm{ACC}^A$ exist (Williams 2014, p. 7, citing a personal communication) | sourced (statements; proofs not read). IKW 2002, doi 10.1016/S0022-0000(02)00024-7; Williams 2014, doi 10.1145/2559903; Murray–Williams 2018, doi 10.1145/3188745.3188910 |
| Alternation trading | if $\mathrm{NTIME}[n]\subseteq\mathrm{DTS}[n^c]$ with $c<2$, then $\mathrm{DTS}[n^d]\subseteq(\exists n^{1+o(1)})(\forall\log n)\mathrm{DTS}[n^{1+o(1)}]$ for every $d<c/(c-1)$ (Thm 11.1); with the unconditional speedup $\mathrm{DTISP}[T,S]\subseteq\Sigma_2\mathrm{TIME}[(TS)^{1/2}]$ (Thm 6.1) | the $\Sigma_2$ time hierarchy (Thm 7.1, folklore) | SAT is not solvable in time $n^c$ and space $n^{o(1)}$ on RAMs for any $c<2\cos(\pi/7)\approx1.8019$ (Thms 1.2, 7.3). The inference rules R0–R2 refute exactly for $c<2\cos(\pi/7)$ (Buss–Williams Thm 1.1, Thm 5.5). Relativization not determined | sourced (statements; the appendix induction not read). Williams 2008, doi 10.1007/s00037-008-0248-y (ECCC TR07-036); Buss–Williams 2015, doi 10.1007/s00037-015-0104-9 |
| Proofs as codes | $w(\mathcal F\vdash0)\le w(\mathcal F)+O(\sqrt{n\ln S(\mathcal F)})$; tree-like: $w(\mathcal F)+\log S_T(\mathcal F)$ (Ben-Sasson–Wigderson Thms 3.2, 3.1) | Tseitin formulas with odd total charge on a connected graph $G$: refutation width $\ge e(G)$ (Thm 4.1). The odd charge is the twist of E1 (the project's reading) | resolution: $S(\mathcal F)=\exp(\Omega((w(\mathcal F\vdash0)-w(\mathcal F))^2/n))$ (Cor 3.2), hence $2^{\Omega(\lvert\tau(G,f)\rvert)}$ on 3-regular expanders (Cor 4.1, credited to Urquhart 1987, not opened). Stronger systems not checked | sourced (statements; the proof of Thm 4.1 not read). Ben-Sasson–Wigderson 2001, doi 10.1145/375827.375835 (ECCC TR99-022) |
| Stable algorithms | a degree-$D$ polynomial is stable along resampling paths: $\sum_j\lambda_j\le4D/c$, and with probability $\ge(2n)^{-4Dk/c}$ no step is $c$-bad (Bresler–Huang Props 6.3, 6.2). Local algorithms: a separate theorem, by concentration (Thm 2.13) | the ensemble multi-overlap gap of random $k$-SAT at density $\kappa2^k\log k/k$, $\kappa>\kappa^*\approx4.911$, $k$ large (Props 4.6, 4.7) | average case: no random degree-$D$ polynomial with $D\le C_1n/(\gamma\log n)$ solves random $k$-SAT with failure probability $\le\exp(-C_2\gamma D\log n)$, for fixed small $\eta,\nu$ (Thm 2.6). Blind to linear algebra: on random $k$-XORSAT, the OGP rules out sequential local algorithms with certain local rules above $r_{\rm core}(k)$, yet Gaussian elimination solves every density (Yung 2024) | sourced (statements; proofs not read). Bresler–Huang, arXiv 2106.02129, doi 10.1109/FOCS52979.2021.00038; Gamarnik 2021, doi 10.1073/pnas.2108492118; Yung 2024, arXiv 2404.17775 (abstract, p. 6) |
| Theories as codes | witnessing for universal theories: a provable $\forall\exists$ sentence of PV has one polynomial-time witness (Herbrand's theorem, as used for KO Lemma 3.3); a provable $\forall\exists\forall$ sentence gives a KPT disjunction of $k$ terms (KO Thm 4.1); a provable bounded sentence of any complexity gives an $O(1)$-move strategy by terms in the tree exploration game (LO Thm 1.6) | KO: P has no P-uniform circuit families of size $O(n^k)$ (Santhanam–Williams, not read). LO: the technique of Krajíček and of Pich–Santhanam (not read) | two directions. PV, even with any true universal sentences added, does not prove for some language in P that it has circuits of size $cn^k$, for any $c$ (KO Thm 2.1, p. 2). $T^i_{PV}$ does not prove the strong lower bound $\mathrm{LB}^i(n^d,2^{n^\delta},2^n/n,n_0)$ (LO Thm 1.2), so APC$_1$ does not prove $\mathrm{LB}^3$ (Cor 1.4). Neither source mentions ZFC; "nothing for ZFC" is the project's remark | sourced (statements; proofs not read). Krajíček–Oliveira 2017, doi 10.23638/LMCS-13(1:4)2017 (arXiv 1605.00263); Li–Oliveira 2023, doi 10.1145/3564246.3585144 (arXiv 2305.15235) |
| Formal complexity measures | for circuits over a finite gate set, with size counted in copies of input literals: amortized size $=\max$ over the model's formal complexity measures (Robere–Zuiddam Thm 1.2; general form Thm 3.1) | none: the paper proves no lower bound | formulas: the classical identity $F(f)=\max_\mu\mu(f)$. Comparator circuits: submodular measures are $O(n)$ (Razborov 1992, as quoted), so amortized comparator size is $O(n)$ for every $f$ (Cor 1.4). Circuits with fan-out: amortized size is $0$ for every $f$ (printed p. 24), so nothing for unrestricted circuits | sourced (statements; proofs not read). Robere–Zuiddam, doi 10.1109/FOCS52979.2021.00079 (ECCC TR21-035 rev. 0) |
