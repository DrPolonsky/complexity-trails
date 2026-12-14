# The owner's word of 14 Dec 2026, 05:38 EST: the gates, work package K2, the pace

Recorded by the chair at once, word for word, so that it does not live in a session
only. The chair acts on it after the reset of the usage window at 07:30. The first
part answers the chair's questions of the night; by the owner it was due before the
run of 02:30. The second part was written after the night run.

## Part 1, in full

"First, some comments that were due before the 2:30 run. Pushed. Overnight MO
confirmed. New file WP-K2 dropped, absorb. Answers to your questions follow."

The answers, as the owner gave them:

> 1. Does "circuits" in X2 mean general circuits only? Yes.
>
> The clause "above linear size for circuits, or above cubic size for De Morgan formulas" names the two frontiers of proved bounds in the two unrestricted models the charter had in view.
> So "circuits" means non-uniform circuits of fan-in two over a complete basis, unbounded depth, size in gates.
> Formulas fall under the cubic clause alone, so the side question (does a De Morgan bound above linear meet the first clause) disappears.
> Rows for other models (full-basis formulas, branching programs, bounded depth, threshold, uniform, monotone) are classed under the first kind of refuter only, since each has its own frontier.
>
> 2. Does test 5 let each oracle gate compute a function of its own? Yes.
>
> The text says gates that compute arbitrary functions. The table should record which of three grades a survival statement has:
> a function per gate;
> one oracle language, for every language;
> one named function, or oracles from a class.
> The second grade gives the first at a cost of ⌈log s⌉ in fan-in for s oracle gates: hardwire the gate's name into one universal function. This is my own short derivation, not audited; the cost is negligible at fan-in n^β.
> The third grade is weaker and should be recorded as such.
> For the wall at one threshold it is enough that the lemma survives the functions the witness's gates compute, so each witness should record what its gates compute.
>
> 3. Does a bound that survives with a loss count as surviving? Not as a yes or no.
>
> If the lemma gives bound s/ℓ against oracle circuits and the target has such a circuit of size u, the lemma cannot prove a plain bound above ℓ·u. The wall stands at witness size times loss.
> So a cell records the bound that survives, with β, the cost convention, the grade from question 2 and the loss.
> A lemma "survives at a threshold" exactly when the surviving bound is at least the size of the oracle circuit that meets that threshold.
> A loss of n^o(1) counts wherever the threshold has a polynomial margin. A loss that grows with fan-in, such as n^β for Nechiporuk with arbitrary gates, counts only for β below a value the cell should name.
>
> Not asked, but in the same audit trail
>
> "Passes a test" was meant as "is not stopped by it", as the builder read it.
> "Cost-to-structure lemma" was meant with a named target, so bare counting is not a row of X2.
>
> Wording you can adopt
>
> In X2: "above linear size for general circuits (non-uniform, fan-in two, complete basis, unbounded depth, size in gates)".
> In test 5, after the first sentence: "Each gate may compute a function of its own."
> In test 5, in place of the survival sentence: "Record the bound that survives. If it is at least the size of such a circuit for the target, the lemma cannot prove the threshold that the circuit meets."
> At the end of test 5: "State β, the cost convention, the class of gate functions and the loss."

## Part 2, in full

"Next part was written after your night run. Pushed. Agree on K13, K17, run first half
of K13. dropped the williams paper into sources/pdf. don't start anything new in this
window, after the next rest read WP-k2 and do what it says, also proceeding with the
queue."

## The chair's reading, to be applied after the reset

- **Pace.** The chair goes on across resets of the usage window, by night too, at the
  usual marks. Nothing new is started before 07:30.
- **Gate E2-K1: decided.** The first half of K-13 runs (the lower bounds of N25, with
  proofs). The rest of K-13 and all of K-17 stay.
- **Gate E2-1: decided in part.** The three questions on the charter are answered, and
  the owner offers wording for X2 and for test 5. Two side points are settled: what
  "passes a test" means, and that bare counting is not a row of X2. The derivation in
  answer 2 is marked by its writer as not audited. Not decided in this word: the
  working target, whether R-05 starts, which trail wakes. Those lines stay stopped.
- **Work package K2.** The chair reads `WP-K2.md` in full and acts as its section 0
  says. No share of the runs is named, so the file's own default holds: one round per
  block, after the gate work.
- **The queue** goes on, as Checkpoint 18 lists it.
- **A source arrived:** the paper of Williams, in `sources/pdf/`.
