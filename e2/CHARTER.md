# Charter of expedition 2

Text of `EXPEDITION-2.md`, section 3, copied at setup on 8 Dec 2026. The root
`CHARTER.md` is the charter of expedition 1 and is frozen.

Changed on 14 Dec 2026 by the chair, with the wording that the owner gave at gate E2-1
(`notes/gates/e2-owner-word-2026-12-14.md`): test 5, and the "Refuted by" cell of
hypothesis X2. Nothing else is changed.

## Purpose

A **bridge** has four parts, as in expedition 1.

1. **Code class and cost.** Circuits and size, formulas and depth, programs and time.
2. **Extension.** What a code denotes.
3. **Cost-to-structure lemma.** If the cost is at most $b$, the extension lies in a
   class $S_b$ defined without mentioning codes.
4. **Obstruction.** The target $f$ is not in $S_b$, by an invariant.

$$\mathrm{cost}(c)\le b \Rightarrow [\![c]\!]\in S_b,\qquad f\notin S_b,\qquad
\text{hence } \mathrm{cost}(c)>b \text{ for every code } c \text{ of } f.$$

Expedition 2 asks what a bridge for unrestricted code would have to be. It does not
try to separate complexity classes. It tries to state, in the sharpest form that the
literature and our own audits support, the weakest unproved lemma from which a named
separation follows; and then to say, from first principles, what any proof of that
lemma must do.

## The object of study

- **Amplification.** For some problems a bound slightly above a proved one implies a
  separation. The reason is a self-reduction or a compression: it turns a polynomial
  code into a nearly linear one.
- **The locality barrier.** The same self-reduction gives a small circuit once gates
  of small fan-in that compute arbitrary functions are allowed. A method that still
  works with such gates stops below the threshold.
- **The target.** $\mathsf{NC}^1$ against $\mathsf{P}$. Here the step from code to
  extension is exact: formula depth is the communication complexity of a relation
  defined by the function alone. What is missing is an obstruction. The form that
  amplification takes at this level is composition of functions.

## The lens

Two properties are pressed together.

- **Extensionality.** The object of a bound depends only on what a code computes.
- **Naturality.** The codes for different inputs, sizes or shapes are tied by maps:
  restriction, weakening, substitution, composition, self-reduction. The extension
  commutes with them.

A family with both is called **coordinated** here. So far coordination is used as an
upper bound: a self-reduction makes a code cheaper. A bridge needs it as a lower
bound: a cheap code cannot serve all the tied instances at once. The shape of the
ties is a parameter of the program: a category of shapes, a monoidal or operadic
composition, open instances with gluing, relations. The complexity class is a second
parameter. For $\mathsf{NC}^1$ against $\mathsf{P}$ the tie is composition and the
invariant is communication.

## The six tests for a bridge

Tests 1 to 4 are those of expedition 1 (root `CHARTER.md`): oracle, natural proofs,
unique witness, cost sensitivity. Two are added.

5. **Locality test.** Add gates of fan-in at most $n^{\beta}$ that compute arbitrary
   functions. Each gate may compute a function of its own. Say what such a gate costs:
   one unit, or the cost of an AND of the same fan-in. Record the bound that survives.
   If it is at least the size of such a circuit for the target, the lemma cannot prove
   the threshold that the circuit meets. State $\beta$, the cost convention, the class
   of gate functions and the loss.
6. **Composition test.** What does the lemma give for $f\diamond g$ beyond what it
   gives for $f$ and for $g$? "Nothing" is an answer. A lemma that says nothing under
   composition cannot use coordination across levels.

One field is added to every catalogue entry.

- **Analysis counterpart.** The best algorithm that reads the code, for the same class
  and size: satisfiability, counting, learning, derandomization. Does it come from
  the proof of the lemma?

## Hypotheses

Each names what would refute it.

| | Hypothesis | Refuted by |
| --- | --- | --- |
| X1 | Every amplification threshold in the ledger is met by a circuit of that size, in the same model, with oracle gates of small fan-in. In print as a thesis for the problems that Chen and others 2022 treat | A row of the ledger whose threshold has no such witness |
| X2 | Every proved cost-to-structure lemma stops at one of three walls, and the wall can be named: locality, naturalness, relativization. This is T2 of expedition 1 with locality added | A lemma whose reach none of the three limits; or a lemma that passes all three tests above linear size for general circuits (non-uniform, fan-in two, complete basis, unbounded depth, size in gates), or above cubic size for De Morgan formulas |
| X3 | Hardness survives composition, at least a little: for a hardest $h$ on $m$ bits, $D(h^{\diamond k})\ge k\,t(m)$ with $t(m)/\log m\to\infty$. A weak form of the conjecture of Karchmer, Raz and Wigderson. See N7 | Formulas for iterated composition whose depth per level is $O(\log m)$: for depth, what Cook and Mertz 2024 did for space |
| X4 | In each row of the ledger, an algorithm that reads the code beats black-box access up to the size where a bound is proved, and not beyond. This joins T7 with the black-box hypothesis of trail C6 | A class and size with a proved fast analysis algorithm and no bound of matching strength; or a proved bound with provably no analysis counterpart |

T1 to T8 of expedition 1 are not restated. Issue Z-20 writes what the record supports
for each.

## Standing positions

The teams are not asked for a verdict on these.

- **The owner's null hypothesis.** P versus NP is an instance of natural independence:
  true, of $\Pi_1$ type with an explicit bound, and not decided by ZFC. And feasibility
  by itself gives no regularity of the code.
- **The analysis session.** A few percent for independence. Restricted code classes
  have regularity theorems; for unrestricted code the universal claim contradicts the
  existence of pseudo-random functions.

## Targets

Proposed by the analysis session. The owner has not adopted them. They carry no dates.

- The threshold ledger: every cell sourced from full text in the latest version, and
  audited.
- The note "Bridge needed for $\mathsf{NC}^1$ against $\mathsf{P}$", for gate E2-1.
- The reach table: every proved lemma with the wall that stops it.
- The first-principles memo, for gate E2-2.
- In Lean: the theorem that formula depth equals the communication complexity of the
  Karchmer-Wigderson relation; the parameter lemma of N7 after its audit.
- A table of small cases of composition, computed.
- For trail C6: the analysis column of the ledger; statement sheets for Royer 1997 and
  Chapman and Williams 2021.

Separating $\mathsf{NC}^1$ from $\mathsf{P}$, or P from NP, is not a target.

## Conventions

- A Lean 4 formalization counts as a proof. "ZFC" means the standard foundations.
- A statement is recorded as known only with a source and its read depth.
- A threshold statement names the problem, the model, the basis, the size measure
  (gates, wires or leaves), the depth, and the uniformity.
- The owner decides at gates. Chairs prepare the evidence.
