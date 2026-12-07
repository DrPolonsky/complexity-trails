# Final text, after the check of 7 Dec (run 137)

Proposed text for STATE.md, items E5 and E6.

Scout, issue S-02, third run, 7 Dec 2026. For the chair to enter into `STATE.md`; this
file does not edit `STATE.md`. Each status below is the one that the named audit
supports. It takes effect only on the chair's ruling. The wording changes of the third
run (the qualifier "in no class above", the Barto and Kozik paragraph) were asked for by
the second audits and are not audited themselves; they need a diff check.

Hand-ins cited, with short names:

- [S02] `ledger/2026-12-07-S-02-scout-2.md`, audited by
  [S02-A2] `ledger/2026-12-07-S-02-auditor-2.md` (pass). Note:
  `notes/s/S-02-schaefer-symmetric.md`.
- [S01] `ledger/2026-12-07-S-01-builder-2.md`, audited by
  [S01-A2] `ledger/2026-12-07-S-01-auditor-2.md` (pass). Note:
  `notes/s/S-01-sat-as-augmentation.md`.
- [S05] `ledger/2026-12-07-S-05-builder-2.md`, audited by
  [S05-A2] `ledger/2026-12-07-S-05-auditor-2.md` (pass). Note:
  `notes/s/S-05-name-parametric-terms.md`.
- [S02-3] `ledger/2026-12-07-S-02-scout-3.md`: this run, the corrections E1 to E6 of
  [S02-A2]; not audited.

---

## Replacement for E5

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

---

## Replacement for E6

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
