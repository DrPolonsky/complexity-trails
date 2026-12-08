# Charter

## Purpose

The project accumulates theorems of one shape. A **bridge** has four parts.

1. **Code class and cost.** Circuits and size, formulas and number of variables,
   choiceless programs and their polynomial bounds, proofs and length.
2. **Extension.** What a code denotes: a function, a query on structures, an
   operation on solutions, a selector of solutions.
3. **Cost-to-structure lemma.** If the cost is at most $b$, the extension lies in a
   class $S_b$ defined without mentioning codes.
4. **Obstruction.** The target $f$ is not in $S_b$, by an invariant.

$$\mathrm{cost}(c)\le b \Rightarrow [\![c]\!]\in S_b,\qquad f\notin S_b,\qquad
\text{hence } \mathrm{cost}(c)>b \text{ for every code } c \text{ of } f.$$

The project also records the obstacles and themes that bridges share.

## The main expedition

Linear equations over finite fields under symmetric computation. Inside polynomial
time this is the one place where symmetric and ordered computation are known to part.

- The proved half: fixed-point logic with counting (FPC) cannot decide solvability.
- The open half: can choiceless polynomial time (CPT)? The test case is the CFI query
  over unordered base graphs such as hypercubes. A "no" separates CPT from polynomial
  time, open since 1999.
- The organizing fact: what a symmetric solver cannot see is a class in the cokernel
  of the system, the twist. See `STATE.md`, items E1 and E2.

Six teams work on it: T (twist), H (hypercubes), A (algorithms), S (solvers),
L (Lean), Z (scouting). Their work items are in `BOARD.md`.

## The lines

| Line | Setting | Teams |
| --- | --- | --- |
| 1 | CPT against the CFI query | T, H, A, L |
| 3 | SAT over contexts and symmetric solvers | S, L |
| 2 | Topology of polymorphisms and promise colouring; starts after gate 2 | Z, then its own team |
| 0 | Scouting: a catalogue of bridges and eight theme hypotheses | Z |

## Targets

These targets were proposed by Claude. The owner has not adopted them. They carry no
dates; `ops/LOAD.md` sets the pace.

- A catalogue of 30 bridges, each with its key lemma read in full text.
- Three bridges formalized in Lean, and one new machine-checked lemma on each of
  Lines 1 to 3.
- A themes memo in which every hypothesis is confirmed, refuted or narrowed.
- A partial result on the main expedition, or a proof that a named technique cannot
  give one.

Separating P from NP, or CPT from polynomial time, is not a target.

## The four tests for a bridge

1. **Oracle test.** Add an oracle on strings that makes the target cheap for
   unrestricted code. If the lemma survives, it measures the restriction of the
   model. A bridge for general code needs a lemma that does not relativize.
2. **Natural-proofs test.** Is membership in $S_b$ decidable in time polynomial in a
   truth table, and are most functions outside? Then the bridge cannot reach code
   classes that contain pseudo-random functions.
3. **Unique-witness test.** Restrict to instances with at most one witness. An
   obstruction that survives lives in the family of instances, not in one solution
   set.
4. **Cost-sensitivity test.** If the target is outside $S_b$ for every $b$, the
   result excludes the object and bounds nothing.

## Theme hypotheses

Each names what would refute it.

| | Hypothesis | Refuted by |
| --- | --- | --- |
| T1 | Every proved cost-to-structure lemma restricts the code class or grants only black-box access | A proved lemma for general circuits that read the code, beyond counting and diagonalization |
| T2 | A bridge for general code is blocked by diagonalization, one-wayness or unprovability | A barrier of a fourth kind |
| T3 | Working obstructions for problems with witnesses are invariants of the family of instances | A bound that stands and whose obstruction is an invariant of one instance or one solution set, not of the family of instances. Failing the unique-witness test does not refute: the test is sufficient for living in the family, not necessary |
| T4 | Proved bounds on selectors pass through black-box access | A bound on a selector in a model that reads its input. Candidate: the proposition on unique solutions |
| T5 | A bound for a symmetric model measures the lack of an order | A symmetric bound that survives a given order |
| T6 | A cost-to-structure lemma is a graded map from codes to structures that respects composition | A cost measure that resists this form. Circuit size is the likely case |
| T7 | Where analysis of code beats black-box access for a circuit class, a lower bound follows | A class with a fast analysis algorithm and no bound |
| T8 | Every proved bound for a decision problem in polynomial time against fixed-point logic with counting, or against a logic that contains it, rests on hard instances that are, or interpret, a twist over a finite abelian group: two structures on one base whose charges, or right-hand sides, differ by a non-zero cokernel class that vanishes on every part of bounded size. In substance, for FPC and as a statement about reductions, this hypothesis is in print: Pakusa (dissertation, RWTH Aachen 2015, p. 69; p. 73 for rank logic against FPC) writes that most known separating examples reduce to linear equation systems over finite fields. Bodirsky and Rydval (arXiv 2002.09451v8, p. 2) write that all known such decision problems are at least as hard as solvability over a fixed non-trivial finite abelian group. It is stated here for the hard instances, because no such reduction is known for their own Theorem 4.23 (p. 4) | A decision problem in polynomial time, proved undefinable in a logic that contains FPC, whose hard instances interpret no such twist. "Proved" means proved in refereed print or in this repository; unrefereed claims are recorded and do not count. Problems that are not decision problems are outside T8: Rossman 2010, Thm 6.1 (the hyperplanes of a vector space), and Pago, CSL 2021 (a preorder with classes of logarithmic size on hypercubes), are bounds for choiceless polynomial time with counting with no twist |

## Conventions

- A Lean 4 formalization counts as a proof.
- "ZFC" means the standard foundations.
- A statement is recorded as known only with a source and its read depth.
- The owner decides at gates. Chairs prepare the evidence.

## Origin

The project follows an analysis of whether ZFC decides P versus NP, with natural
independence as the null hypothesis. It does not test that question. It maps where
cost forces structure and where known barriers say it cannot.
