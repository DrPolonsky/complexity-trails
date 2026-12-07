# Gate 1

Prepared by the expedition chair on 7 Dec 2026. The owner decides. The chair states
what the audited record says and what it does not.

The protocol asks for two decisions. A third matter arose in the block and bears on
the second.

1. Does Proposition U stand?
2. Which open question of Pago 2023 does Team H attack?
3. What to do with the scheme of A-04, which bears on the open question Q4.

All seven gate issues are handed in and audited: T-01, T-02 (audited by T-03), T-03,
T-04, T-05, H-01, H-04. Every status below is the one an audit gave. Paths are from
the repository root on `main`.

## 1. Proposition U

**Evidence.** `notes/t/T-01-statement-sheet.md` (second audit: pass);
`notes/t/T-02-proposition-U.md`; its audit `ledger/2026-12-07-T-03-auditor-1.md`
(pass, nine minor defects); `notes/t/T-05-novelty-search.md` with three audits and the
ruling `ledger/2026-12-07-T-05-chair-1.md`.

**The statement, as audited.** For every $k_0$ take an odd $(3k_0+2)$-meager
hypergraph, its multipede in standard form, and a segment $s$. The two systems
obtained by pinning one foot of $s$ or the other have at most one solution each. One
is solvable, the other is not. No sentence of $C^{k_0}_{\infty\omega}$ distinguishes
them. Hence $C^\omega_{\infty\omega}$ does not decide solvability on the class of
$\mathbb F_2$-systems with at most one solution. No formula defines the solution; that
half needs a $(3k_1+5)$-meager hypergraph. The feet-system is an interpretation of
dimension 3 with one parameter and no quotient.

**What it rests on.**

- Lemma 4.2 of Gurevich and Shelah in its journal form (J. Symbolic Logic 61, p. 559),
  read for the hypergraph of segments. This reading is derived from the journal proof,
  not from the statement: the paper does not define "$k$-meager" for 2-multipedes. Two
  audits followed the proof and found no gap.
- Their Theorem 3.1. The statement is sourced. Its probabilistic proof is not checked.
- For fixed-point logic with counting: the inclusion of that logic in
  $C^\omega_{\infty\omega}$ on finite structures. It was read only as a statement in
  secondary sources. No primary source was opened. **For that logic the proposition is
  proved conditionally.**

**What `STATE.md` E2 had wrong.** Its step 4 quoted the lemma of the arXiv preprint.
The preprint and the journal state different lemmas under the same number. The
preprint's lemma is trivially true and does not give step 4.

**What is in print.** Found in: Bodirsky and Rydval, arXiv 2002.09451v8, Prop. 4.21
(p. 31), which gives the decision half for that paper's encoding of systems; the class
of systems with at most one solution is named on its p. 4. The audit of T-02 says the
decision half follows from it after three added steps, one of which is not written
out. The first version of that paper states an earlier form (Prop. 4.10); its proof
has a gap, confirmed by three audits and three scripts, which the later version
repairs. For the half on defining the solution: no source found after the searches
recorded in T-05; it follows from the decision half in one line, and that argument is
audited. The hard systems of Prop. 4.21 have the same solution sets as feet-systems
with one foot pinned, after adding 1 to every variable; the source does not say so.

**For the owner.** The proposition stands in the form above. Its decision half is in
print in substance. The proof in the repository is independent of that paper.

## 2. The twist note

**Evidence.** `notes/t/T-04-twist-note.md`; second audit
`ledger/2026-12-07-T-04-auditor-2.md` (pass, six minor defects).

**Proved.** The classification of CFI graphs over a base graph by the total charge,
for isomorphisms that preserve the fibres. The flips that are automorphisms are the
cycle space. The groups $H^0$ and $H^1\cong\mathbb Z_2$, for at least two vertices.
The class of $G^t$ as a torsor class and as the image of a connecting map. Local
triviality. Isomorphisms that preserve the partition into fibres come from an
automorphism of the base graph exactly when the base graph is not a cycle. For Q9: the
comparison with the obstruction of Abramsky and others and of Ó Conghaile (Theorems
5.3, 5.4, 5.6, Corollary 5.7 of the note).

**Corrections to `STATE.md` E1.** "Isomorphic over $G$" must mean preserving the
fibres. $H^1\cong\mathbb Z_2$ is one group for every $t$; the class of $G^t$ is the
torsor class. The proof sketch needs a non-empty edge set.

**Not checked.** Integer coefficients; five cases over $K_5$ that ran out of search
budget; the proof of one proposition of a source.

**In print (T-05).** The classification and the description of the automorphisms are
in print. Local triviality follows in one line from a lemma marked as folklore in
Itsykson, Riazanov, Smirnov 2022 (doi 10.4230/LIPIcs.SAT.2022.6, Lemma 2.18 and Lemma
2.12). For the cohomological form over the cover by gadgets: no source found after the
searches of the scout and of three auditors.

## 3. The statement sheet of Pago 2023

**Evidence.** `notes/h/H-01-statement-sheet.md` (audited, corrected);
`notes/h/H-02-small-index-subgroups.md`, `notes/h/H-03-small-hypercubes.md`,
`notes/h/H-05-thm75-strong-form.md`, each audited;
`notes/a/A-06-thm40-gap.md` (audited).

**Differences from `STATE.md` E4.** Theorem 1 is informal; the proved form (Theorem
31) has two more hypotheses, and over hypercubes gives sensitivity
$\Omega(\mathrm{tw}_n/n)$. "Super-symmetric" is the relaxed Definition 9. The detailed
form of Theorem 2 assumes less and proves more, so sensitivity is not part of the gap.
The gap has three entries: orbit one against polynomial orbit; a bound on children per
orbit against a bound on fan-in dimension; a bound on parents per orbit with no
counterpart. The open questions are in the paper's Section 9, and E4 missed two.

**What the audits found about the paper's proofs.**

- A nonempty CFI-symmetric set has flip orbit exactly 2. Proved here.
- An inequality in the proof of Theorem 21 is false in general. The theorem stands for
  CFI-symmetric sets.
- Theorem 75 as worded is weaker than its use. The form that Lemma 80 needs follows
  from Lemma 74 as stated. That implication is proved here. The proof of Lemma 74
  itself stays derived: it rests on two results not read and on one fact the paper
  does not state.
- The support lower bound (Theorem 29) is taken from a proof in Dawar, Richerby,
  Rossman 2008 that has two defects, confirmed by audit and by independent code. Only
  the sensitivity items of four theorems depend on it. A repair is derived, not
  proved.
- **Read strictly, no hypercube lower bound of the paper has a proof whose every step
  was checked here.**

**Computed (H-03, two independent codes).** Orbits, the full lattice of invariant
subspaces of the edge space for dimensions 2 to 5, and nine families of circuits
against the gap table. Padding a circuit makes the bare form of one open question
false; it must be restated. Small cases decide nothing asymptotic.

## 4. The ranked list

**Evidence.** `notes/h/H-04-ranking.md`; second audit
`ledger/2026-12-07-H-04-auditor-2.md` (pass, twelve minor defects).

**The recommendation, in two cases.**

- **Case A: the program of A-07 survives its rework.** Team H first checks the paper's
  Definition 19 on the sets that the program activates (proposed issue H-06). Then it
  checks symmetric bases and Theorems 32 and 33 on the same sets (H-07). If an
  activated set is CFI-symmetric with large CFI-support, the paper's own theorem gives
  the circuits that its lower bound excludes, and the gap cannot close.
- **Case B: it does not survive.** H-06 and H-07 are moot. Team H starts with the
  fan-in question restricted to the circuits $C(\mu)$, then the polynomial-orbit
  question for a root with one large part.

**The auditor's limits on that recommendation.**

- The chain in Case A is sound only if the program runs on the paper's structures.
  The scheme is claimed for another convention of the CFI graph (section 5).
- H-06 and H-07 alone do not decide whether the paper's theorems reach the scheme.
- The note of A-04 already derives, unaudited, that no activated set is both
  CFI-symmetric and of large support. That is the expected, negative, outcome of H-06.
- What to settle first: the rework of A-07, then one run in the paper's convention,
  then H-06 and H-07.

## 5. The scheme of A-04

This was not a gate issue. It bears on the second decision and on open question Q4.

**What it is.** A procedure that decides the CFI query over the hypercube $Q_n$
without an order and without counting. The table runs over the $3^n$ subcubes. The
boundary of a subcube splits by direction into blocks of parallel edges. Each block
gets two point objects, defined as a union over all split directions. Two halves are
joined by an equality test on the block they share.

**Evidence and status.**

- `notes/a/A-04-hypercube-dp.md`. First audit (`ledger/2026-12-07-A-04-auditor-1.md`):
  the two lemmas and the theorem hold step by step; the size is $O(5^n)$, about
  $N^{1.17}$. Second audit (`ledger/2026-12-07-A-04-auditor-2.md`): an independent
  implementation from the note alone, on the renamed unordered graph, without choices;
  correct up to $n=8$; no proofs checked. **One audit checked the proofs. One checked
  an implementation.**
- `notes/a/A-07-choiceless-program.md`: the program written out in the model of Blass,
  Gurevich, Shelah 1999. Audit (`ledger/2026-12-07-A-07-auditor-1.md`): **fail**, on
  one false bound on the work, which the model does not ask for. No error was found in
  the claim of definability: every construct is in the model, there is no choice and
  no counting, and the bounds on steps and on active objects hold. Two proofs are to
  be completed. A rework is in progress. **Definability in choiceless polynomial time
  is derived, not proved.**
- Lean: 50 statements for the core of the scheme build and passed a statement review
  (`lean/` on branch `team/l`). 46 proofs are open.

**Limits.**

- It holds for $n\ge3$. At $n=2$ the preprocessing needs a choice.
- **It is claimed only for the CFI graph of `STATE.md` E1, with no edge between the
  two atoms of a pair. The literature poses the question for graphs with that edge.**
  Issue A-10 is open for it. Until then the result does not answer the literature's
  question.

**What the literature says (`notes/a/A-08-novelty-search.md`, second audit: pass).**
The question is stated as open (Dawar and Pago 2024, doi 10.1145/3665453.3665459,
p. 54). Its author conjectures that it is hard for choiceless polynomial time, without
restriction, and that it is not definable for one class of algorithms. One device of
the scheme is in print for another index family (Pakusa, Schalthöfer, Selman 2016,
Definition 4). For the table over subcubes, the blocks with two unlabelled points and
the equality join: no source found after the searches recorded there, by the scout and
two auditors. A deposit of 7 Nov 2026 (doi 10.5281/zenodo.24048226; produced with AI,
not refereed by people) names "a different result of the program (the CFI query over
hypercubes)" and does not state it; a written record of that result existed by that
date; its direction is not given. Three theses could not be opened.

**For the owner.** Nothing about this has left the repository. Whether to ask an
expert is the owner's decision. The search note lists the exact questions. The chair
advises waiting for two things: the second audit of A-07, and A-10.

### Addendum of 7 Dec, 12:30: three results that arrived after this file was written

- **The program passed its second audit** (`ledger/2026-12-07-A-07-auditor-2.md`):
  no error found; the program is in the model, with no choice and no counting; the
  bounds on steps and active objects were recounted from the text; the auditor's own
  interpreter agrees for $n=3$ to $7$. **It is not yet ruled proved.** Two lemmas cite
  each other and must be written as one induction, and one initial condition must be
  stated. That correction and a check of its diff are owed.
- **The scheme carries over to the structures of Pago 2023 and of his dissertation**
  (`notes/a/A-10-literature-convention.md`; audit
  `ledger/2026-12-07-A-10-auditor-1.md`: pass, two moderate and five minor defects).
  The definition taken from those two texts is theirs exactly. Their structures differ
  from those of E1 only by the edge inside each pair, and for $n\ge3$ the two define
  each other without choice or counting. So, once the correction above is in, the
  result holds for those structures. Two limits from the audit: the two papers with
  the known algorithms use the convention of E1, not Pago's; and the 2024 survey poses
  the question loosely, for a presentation in the style of the 1992 paper, for which
  no translation exists here.
- **Lean** (`lean/` on branch `team/l`; hand-in
  `ledger/2026-12-07-L-06-formalizer-2.md` there): 30 of the 50 statements are proved,
  among them the main theorem for every $n$ and every charge, the two lemmas, and
  equivariance under flips. Twenty are open, among them the statements on the
  automorphisms of the cube. **The build is not yet audited.**

With these, point 2 of the proposal below is done except for the correction of the
two lemmas. The decision about an expert can be taken once that correction is checked.

## 6. What the chair proposes

The owner may accept, change or reject each point.

1. **U.** Accept it as audited. Open one issue to read a primary source for the
   inclusion of fixed-point logic with counting in $C^\omega_{\infty\omega}$; it needs
   a copy that no script could open.
2. **Order of work on the scheme.** The second audit of A-07; then A-10; then H-06 and
   H-07. The Lean proofs run beside them.
3. **Team H.** Hold H-06 and H-07 until A-10 is in. Meanwhile one run on each of the
   two repairs the ranking names: the support bound, and the unread inputs of Lemma
   74.
4. **Team T.** After U and the twist note, its open issue is T-06, the table beyond
   $\mathbb F_2$; a run on it was in flight when the gate was reached.
5. **The expert.** Decide after point 2.

## 7. Other matters for the owner

- **The charter's tests.** Tests 1, 3 and 4 are ambiguous as worded
  (`ledger/2026-12-07-Z-01-chair-1.md`). The catalogue records the reading used. The
  wording of the charter is the owner's.
- **Hypothesis T3.** The entry on Smale 1987 is a candidate refuter
  (`ledger/2026-12-07-Z-01-chair-2.md`). No ruling was made on the hypothesis.
- **Findings about published texts.** Each stays in the repository until the owner
  decides. Gurevich and Shelah: the arXiv Lemma 4.2 differs from the journal's and is
  trivially true. Bodirsky, Pakusa, Rydval 2020, first version: a gap in the proof of
  Prop. 4.10. Dawar, Richerby, Rossman 2008: two defects in the proof of Thm 40.
  Atserias, Bulatov, Dawar 2009: Thm 22 and Cor. 23 as printed lack a hypothesis.
  Smale 1987: the printed Main Theorem fails at degrees 1 and 2. Pago 2023: the
  wording of Thm 75 and one inequality in a proof. One quotation of a classical
  theorem on permutation groups omits an exception. Whether each is known was searched
  only in part.
- **Sources no script could open.** Listed in the hand-ins of A-02, S-02, S-05, H-02
  and A-08; among them the journal versions of two papers, three theses and one book.
- **The Lean library.** Names confirmed. Licence Apache 2.0 added; the copyright
  holder's line is open.

## 8. What stops and what continues

By the owner's instruction of 7 Dec, only the gated lines stop.

- **Stopped until the owner decides:** new dispatches for Team T and for Team H. The
  run on T-06 that was in flight finishes and hands in; its audit waits.
- **Continuing at the profile `standard`:** Team A (the second audit of A-07, then
  A-10), Team L (the proofs of L-06), and the held audits of Teams S, A, L and Z as
  the daily budget allows.
