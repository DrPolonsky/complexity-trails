# H-04. The open questions of Pago 2023, ranked for gate 1

Builder note, second run, 7 Dec 2026, after the failed first audit
(`ledger/2026-12-07-H-04-auditor-1.md`; changes listed at the end). Status claimed:
**derived**. A ranking is an argument, not a theorem. Nothing in this note is audited.

**What this note rests on.** Audited work of this repository, plus two Team A hand-ins
whose audits failed and whose reworks are running (A-07, A-08); their standing is stated
where they are used. No paper was read in this run. Statements about Pago 2023 (arXiv
2302.05426 v1; doi 10.4230/LIPIcs.MFCS.2023.73) come from the statement sheet
`notes/h/H-01-statement-sheet.md` at the read depth of its Section 9, with the spot checks
of the first H-04 audit (pp. 3, 4, 15, 19, 23, 38, 42). Statements about Dawar, Richerby,
Rossman 2008 (doi 10.1016/j.apal.2007.11.011) come from A-06. Statements about Pago's
dissertation (doi 10.18154/RWTH-2023-08153) come from H-02, H-05 and A-08.

Read in the two runs: H-01 (all); H-02 Parts 1.4, 2.3 (S3), 3, 4 and its second audit;
H-03 Sections 0, 4.3 to 7 and its second audit; H-05 Sections 0, 3 to 7 and its audit;
A-04 (all) and both audits; A-06 Sections 0, 4 to 9 and its audit; A-07 head and its audit
(in full); A-08 Sections 1, 2.4, 2.8 (a), 2.9, 4 and its first audit (in full); the first
H-04 audit; `STATE.md` E3, E4, Q4, Q5; `CHARTER.md`; `docs/reference/project-plan.md`
lines 140 to 211.

**Status labels.**

| Label | Meaning |
| --- | --- |
| [S: note] | sourced, at the read depth of the named note; no source reread here |
| [C: note] | computed; script and log in `checks/`, rerun by an auditor |
| [D: note] | derived in the named note; passed its audit as derived; stays derived |
| [D+: note] | derived; the audit's table says the chair may rule it proved; no ruling seen |
| [D-u: note] | derived; text written or corrected after the audit, or in a hand-in whose audit failed; not audited in this form |
| [D-here] | derived in this note; unaudited |
| [J] | conjectured; what would refute it is named |
| [O] | open |

**Scope word.** "The scheme" means the construction of A-04 written as the program of
A-07. "Case A": the scheme stands after the rework of A-07 and its audit. "Case B": it
fails there.

## 0. Answer in brief

- The paper's lower bounds concern CFI-symmetric programs (Def 17, Def 19) and symmetric
  XOR circuits. Whether the scheme is CFI-symmetric in the sense of Def 19 is **not
  known**: Def 17 fails for some of its objects, but Def 19 asks whether the program
  activates *some* CFI-symmetric set that is "necessary", and nobody has checked that for
  the scheme's activated sets. Whether its sets have symmetric bases (Def 56) is not
  checked either. So it is not known whether the paper's theorems apply to it.
- **Case A.** First: check Def 19's clause on the scheme's activated sets. If some
  activated set is CFI-symmetric with large CFI-support, Thm 21 turns it into circuits
  with the properties of Thm 67, and the gap of the paper cannot be closed (this needs
  the scheme also in Pago's convention, with the $e_0e_1$ edge; 5.1). Otherwise the
  thesis's conjecture that no CFI-symmetric algorithm decides the query stays open, and
  closing the gap would prove it, given F1 and F3. Second: symmetric bases (Def 56) and
  Thms 32, 33 for the same sets (the paper's S4).
- **Case B.** First: the fan-in question P2 restricted to circuits $C(\mu)$. Second: the
  polynomial-orbit question P1 for a root with one large part (R5).
- Both cases: two foundations decide what a gap result is worth. F1, the support lower
  bound (Thm 29; A-06). F2, the unaudited parts of the hypercube circuit lower bound
  (Section 2.6).
- **Recommendation (Section 6), for Case A:** gate 1 picks S1 with S4, tested on the
  scheme's activated sets (H-06, then H-07 of Case A). In Case B these two issues are moot,
  and Team H starts with P2 for $C(\mu)$.

## 1. The questions, restated exactly

### 1.1 The paper's own questions, and one from the thesis

From H-01 Section 7 (arXiv v1, Section 9, pp. 59 to 61, and pp. 4, 5, 23, 42, 43; MFCS
Section 7). Statements in my words, following the sheet. [S: H-01] for the text of each
question.

| ID | The question | Depends on (paper) | Repository's work on it |
| --- | --- | --- | --- |
| P1 | Lift the circuit lower bound from $\mathrm{Sym}_n$-orbit 1 (Thm 68 item 2) to orbit polynomial in $2^n$, i.e. $[\mathrm{Sym}_n:\mathrm{Stab}(C_n)]\le2^{O(n)}$. With several parts in $\mathrm{SP}_A$ of the root, the count of linear-size parts need not drop along a path | Thm 68, Lemma 80, Cor 81, Thm 78, Def 70, Thm 75; Thm 67 item 2 | Translation [D: H-02 §3.3; the first H-02 audit confirmed the step]: a root whose stabiliser contains a vertex stabiliser reduces to orbit 1, **provided** the orbit-wise degree bounds hold for the DAG automorphisms that realise elements of $\mathrm{Aut}(Q_n)$, not only of $\mathrm{Sym}_n$. Escaping roots (two parts of size $\ge\varepsilon n$ at every origin) exist at every orbit exponent $c>0$ [D: H-02]. Heuristic, unverified: escaping **while keeping the sensitivity of Thm 67** needs root orbit $N^{1/2-o(1)}$ [D: H-02, flagged] |
| P2 | Does fan-in dimension $O(\log N)$ imply $O(\log N)$ children per orbit (or conversely)? | Def 20, sets $\mathcal X(g)$, Thm 68 item 3, Thm 67 item 4 | The direction "fan-in dimension $O(n)$ ⇒ children per orbit $O(n)$" fails for arbitrary circuits, by padding (R1) [D+: H-03 §5]. The converse is untested. On H-03's nine families for $n\le5$: every child orbit larger than the fan-in dimension has all $\mathcal X=\emptyset$ or distinct but dependent sets [C: H-03] |
| P3 | Remove the $O(n)$ bound on parents per orbit (Thm 68 item 3) | Thm 78, Lemma 84 | None |
| P4 | Make the even-paths technique work for less restricted circuits, "perhaps even for all circuits" of Thm 67 | Thm 78, Lemma 77, Lemma 80 | None beyond P1 |
| P5 | Improve Thm 75; describe $\mathrm{SP}_A$ of subgroups of $\mathrm{Sym}_n$ of index $\le2^{nk}$ more finely | Def 70, Lemmas 71 to 74, Thm 75 | Thm 75 is too weak for its use in Lemma 80 [S: H-01 A3]. Theorem U (uniform form) follows from Lemma 74 as stated [D+: H-05; audit table: implication proved]. Shape sketch: all but $\delta n$ points in parts of size $\ge\varepsilon n$ [D: H-02 §3.1 item 4, flagged unverified]. Above the range of DM96 5.2B (which, in the full form quoted in Q3's proof, reaches $\binom n{\lfloor n/2\rfloor}$ with exceptions; H-02 audit 2 E1) and up to $2^{kn}$, the only sourced statements are Lemma 74 and Thm 75 [S: H-02, audit 2] |
| P6 | No tree-like circuit satisfies the conditions of Thm 67 (orbit $>1$, or fewer degree restrictions) | Thm 67, Thm 68, Lemma 77 | Trees whose root stabiliser contains a vertex stabiliser are covered after translation, with the proviso of P1 [D: H-02 §4]. A tree family over $Q_n$ fails only the orbit condition (orbit $n!$) [C: H-03, F7, $n\le5$; D for all $n$] |
| P7 | Apply the technique to symmetric arithmetic circuits under weaker symmetry groups | Def 70, Lemma 80 | Sources placed (DW18, DW20, DW21, DDPS26) [S: H-02 §4] |
| B | Belief: for polynomial-size circuits with hypercube symmetries a support theorem "in that strong form" fails | Def 70 | Three readings of "permutation domain": directions, vertices of $Q_n$, the CFI universe [D: H-02 §3.3; audit 2 E7]. Under directions B holds trivially; under vertices it is open |
| S1 | Is every CPT algorithm for the CFI query equivalent to a CFI-symmetric one? (p. 4) | Def 17, Def 19 | See 2.9 and 5.1. For hypercubes the thesis conjectures that no CFI-symmetric algorithm decides the query (p. 25) [S: A-08 §2.4; quotation checked by A-08 audit 1] |
| S2 | Is the symmetric-basis condition (Def 56) necessary for polynomial size of the general circuit? Do the spaces of Lemma 61 occur as $\mathrm{Stab}_E([y]\cap x)$ in a CPT-definable set? (pp. 23, 43) | Def 56, Thms 32, 33, Lemma 61 | None. Section 6 of the paper was read in its statements only [S: H-01 §9] |
| S3 | Does the approach apply to CPT with witnessed symmetric choice? (p. 5) | Def 19 | A-08 §2.9 argues that hypercubes meet the hypothesis of Lichter–Schweitzer Cor 64, so that CPT+WSC defines the query over hypercubes [D-u: A-08, second audit running; A-08 audit 1 calls it plausible, not checked] |
| S4 | "The most important question" (p. 42): are there CPT-definable objects that are neither CFI-symmetric nor have symmetric bases? A positive answer to "every CPT-definable object has symmetric bases" would let circuit lower bounds separate CPT from P | Def 17, Def 56, Lemma 59, Thms 32, 33, Lemma 61 | None yet. The scheme's activated sets are a test case (5.1a) |
| M1 to M4 | MFCS Section 7 only: close the gap; lift to all CPT algorithms; the symmetric-basis class is not all CPT-definable sets (an overstatement of the arXiv text, H-01 audit D3); an alternative route via the isomorphism problem of multipedes, "of particular interest" if the unordered CFI query turns out to be CPT-definable | as above | M4 is the one item of the paper that addresses Case A directly (5.3) |
| T1 | **From Pago's thesis, §4.4.1 (pp. 84 to 86):** does $\mathrm{Aut}(Q_n)$, acting on the $2^n$ vertices, have Rossman's $(k,r)$-support property? The thesis says this is not clear, and that CPT lower bounds on such structures would then follow from Rossman's results. The automorphism groups of CFI structures lack the property (thesis §5.2, not read) | Rossman 2010 Def 4.1, Prop 5.2 | [S: H-02 §2.3 S3, read in full there]. The groups $t_x\mathrm{Alt}_nt_x$ have index $2^{n+1}$ and no vertex support of size $k$ with $2^k<n$ [D: H-02 §3.3; audit 2 E3 corrects the orbit bound stated there]. Equating this property with B is the H-02 scout's step [H-02 audit 2 E6] |

### 1.2 Questions this repository raised

| ID | The question | Depends on | Status of what is known |
| --- | --- | --- | --- |
| R1 | **P2 restated.** Padding a circuit with all 3-subcube gates (each computes $\emptyset$) keeps the fan-in dimension $O(n)$ and the orbit, and creates child orbits of size $\ge\binom n3$. So P2 is meaningful only for a restricted class: circuits $C(\mu)$ of Thm 21, or gates whose children have nonzero, pairwise independent sets. Question: for $\mu$ CFI-symmetric, does a gate of $C(\mu)$ with fan-in dimension $O(n)$ have $O(n)$ children per orbit? | Thm 21, Lemma 26, Def 17 | Padding [D+: H-03 §5; two auditors read steps (a) to (d)]. Remark [D-here; the first H-04 audit checked it against Lemma 26, p. 19]: in $C(\mu)$ no child computes $\emptyset$. The row of $[y]$ in $M[x]$ is $\chi(\mathcal X[y])$ with kernel $\mathrm{Stab}_E([y]\cap x)$ (Lemma 26); $[y]\cap x\in\mathcal C(x)$ with $x\in\mathrm{tc}(\mu)$, so by Def 17 (2) it is a CFI-symmetric component, hence by (i) its flip orbit is 2; so the kernel is a proper hyperplane and $\mathcal X[y]\ne\emptyset$. So the first kind of padding cannot occur in $C(\mu)$; the second kind (distinct but dependent sets) is not excluded. The circuits of Thm 31 and Thm 67 are of the form $C(\mu_n)$ (H-01 §9), so the restriction loses nothing for the gap |
| R2 | **The homogeneity hypothesis of Thm 29 (and so of Thms 31, 67).** Pago reads types with constants, at level $\mathrm{tw}_n$. The repaired proof needs free-variable homogeneity at level $\mathrm{tw}_n$, or constant-reading homogeneity at level $\mathrm{tw}_n-2f(n)$. Does Lemma 63 (hypercube homogeneity) give it at the lower level? | Thm 29, Lemmas 63, 64 | [D-u: A-06 §4, added after the A-06 audit]; the audit's observation O1 is the origin. Lemma 63: main-text sketch and a draft proof in the TeX source read; appendix version not compared [S: H-01 §9] |
| R4 | **The gap in the support lower bound, and its repair.** DRR Thm 40's proof has two gaps: G1 (step (d) does not follow from Thm 33; a missing lemma of a routine kind) and G2 (the p. 46 homogeneity remark is false for pairs). Pago's Thm 29 inherits G1, avoids G2 (homogeneity is a hypothesis), and adds G3 (a one-sided support bound where both runs are needed). Does the repair go through (bridge step 2; Lemma S; re-reading for BGS logic; the level of R2)? | DRR Thm 33, Cor 21, Cor 31; Pago Thm 29 | G1 a gap [D+: A-06 audit table]; G2 counterexample [C: A-06, independent code]; G3 [D+: A-06 audit, thesis p. 110]; Lemma H [D+: A-06]. Repair, bridge step 2, Lemma S [D: A-06], conditional; bridge step 2 is where it could fail [A-06 audit] |
| R5 | **The block-parity case of P1** [D-here]. The scheme needs, for a set $E_j(S)$ of $2^d$ parallel edges, two canonical "points" (the parity classes of its labellings). It builds them with a union over all split directions, which is not an XOR gate. The XOR analogue: is there a circuit of size $\mathrm{poly}(2^n)$, extending every $\pi\in\mathrm{Sym}_n$ that fixes direction $j$, with $O(n)$ children and parents per orbit, sensitive to $\Omega(2^n/n^{1.5})$ edges of direction $j$? | Thm 68's method: Lemma 80, Cor 81, Lemma 84, Thm 78 | [J] No, by the method of Thm 68: the root's $\mathrm{SP}_A$ is $\{\{j\},[n]\setminus\{j\}\}$, one large part, while balanced input edges have two (H-02 table: "direction class: escapes no"). Refuted by such a circuit, or by a step of Lemma 84 or Thm 78 that needs all of $\mathrm{Sym}_n$ to extend |

## 2. What changed since kickoff

Kickoff text: `STATE.md` E4 and Q4, Q5. Where the audited notes differ, they win.

**2.1 Theorem 1 is the informal form.** The proved form is Thm 31, with two more
hypotheses: $\mathcal C^{\mathrm{tw}_n}$-homogeneity for tuples of length $\le2f(n)$, and
a bound $g(n)$ on the CFI-support gap. Over hypercubes (Thm 67) the sensitivity is
$\Omega(2^n/n^{1.5})=\Omega(\mathrm{tw}_n/n)$, not $\Omega(\mathrm{tw}_n)$. [S: H-01 §4, §5;
audit pass.] E4's list missed P1, the main part of P2, and S1 to S4. [S: H-01 §7.]

**2.2 Super-symmetry is redundant.** A nonempty CFI-symmetric set has flip orbit exactly
2. So it is super-symmetric in the sense of Def 9, and the super-symmetry hypothesis of
Thms 1, 67 and of Thm 31 item 5 is not needed. [D: H-01 §11 A1; the audit confirmed it,
with an exhaustive check over three edges.]

**2.3 Thm 21 item 2.** The inequality used in its proof is false in general
(counterexample on a path of length 2). It holds up to a factor $|\mathrm{Orb}_E(\mu)|$,
which is 2 for CFI-symmetric sets. So Thm 21 and Thm 31 item 2 stand for the sets they are
used on. [D: H-01 §11 A2, audit confirmed.]

**2.4 The support lower bound (Thm 29) is not proved as it stands.** It is "implicit in"
DRR Thm 40, whose proof has gaps G1 and G2; Pago's one-sided form adds G3 (R4). The repair
is derived, with one named step open. The list of what would be lost without it
[D-u: A-06 §4; the audit failed the first list (D1, D2), and the corrected list is not
audited]: Thm 31 item 3, Thm 1 item 3, Thm 33 item 3, Thm 67 item 3. For the hypercube
conclusion, A-06 §4 says that without Thm 29 the circuit lower bound "would no longer
exclude a super- and CFI-symmetric program; it would only exclude one whose CFI-symmetric
set has large support". H-01 (Def 19) records that the MFCS text builds this support size
into "necessary"; so in the MFCS reading of Def 19 little is lost, and in the informal
arXiv reading Thm 29 is what gives "necessary" its content. Not lost: Thm 21, Thm 32,
Thm 2, Thm 68 and its corollary (pure circuit statements), and Thm 31 items 1, 2, 4 and
the super-symmetric branch of item 5; for the second branch of item 5 the dependence was
not assessed.

**2.5 Thm 75 is too weak for Lemma 80; Theorem U replaces it.** Lemma 80 needs fewer
than $\epsilon n$ singleton parts for every gate at every large $n$. Thm 75 as stated
gives only $\liminf=0$, and padding with $\mathrm{Sym}_n$ does not repair it at that level.
The uniform form follows from Lemma 74 as stated, by padding at the level of Lemma 74.
[D+: H-05 §3, §4; audit pass, table: "proved (implication)".] Theorem U unconditionally
stays derived (2.6).

**2.6 What the lower bounds over hypercubes rest on.**

*The circuit lower bound (Thm 68, Cor 69, Thm 2).* Each item, with who has checked it.

| Step | Checked how far |
| --- | --- |
| Lemma 74, core: appendix Thm 85, Lemmas 86 to 88 | Read in full and checked step by step by H-05 and its audit [D: H-05 audit], **except** three inputs: Lemma 89 (Babai, Cameron, Pálfy 1982, Lemma 2.2), not read; Cameron and Maróti (behind Babai's Thm 3.2.1), not read; the fact L88-1b, derived by the H-05 auditor for $m\ge9$ from Bochert's theorem, read only in a secondary source |
| Thm 75 replaced by Theorem U | [D+: H-05], given Lemma 74 |
| Lemmas 71 to 73 (supporting partitions) | Proofs read by the H-01 scout; Lemma 71 checked by the H-05 auditor (exhaustive for 180 groups, $n\le6$) [S: H-01 §9; C: H-05 audit] |
| Lemma 79 ($\Omega(n^2)$ images of a partition) | Proof only sketched in the source [S: H-01 §9] |
| Lemma 80 (the key lemma) | Full proof read by H-05 for the uses of Thm 75; its other uniformity questions ($O(n)$ hypothesis; Lemma 79 applied to parts of size $\Theta(n)$) not examined [H-05 §7 item 7]; outside the H-05 audit's scope |
| Cor 81, Lemmas 76, 77, 82, 83, 84, Thm 78 | Proofs read once by the H-01 scout [S: H-01 §9]; **no audit has checked them step by step** |
| Thm 68 from these; Cor 69 (entropy bound) | Read by the H-01 scout; not audited step by step |

*The step from programs to circuits (Thm 31, Thm 67).*

| Step | Checked how far |
| --- | --- |
| Thm 21 and Lemmas 22 to 28 | Proofs read in full by the H-01 scout; item 2 repaired (2.3); not audited step by step |
| Thm 29 | Not proved in the paper; inherits G1, G3; repair derived (R4) |
| Lemma 62 (treewidth of $Q_n$) | Cited (Chandran and Kavitha), not read |
| Lemma 63 (homogeneity) | Sketch and TeX draft read; appendix not compared; level point R2 |
| Lemma 64, Lemma 65, Cor 66 | Read in full by the H-01 scout |

So, read strictly [D-here, confirmed as a reading of the record by the first H-04 audit]:
**no lower bound of the paper over hypercubes has a proof whose every step has been
checked here.** Thm 68 waits on the three unread or second-hand inputs of Lemma 74, on
Lemma 79, and on an audit of Lemma 80's remaining quantifiers and of Cor 81 to Thm 78.
Thm 67 item 3 waits on R4 and R2.

**2.7 Small-index subgroups.** For orbit $N^c$ with $c<\frac12$, DM96 5.2B in the form
Q3 (DDPS26 Thm A.1) forces one part of size $>n-r$, $r\approx H^{-1}(2c)n$; a second linear
part is still allowed [D: H-02 §3.1 item 2]. Of the five quotations of DM96 5.2B, Q5
(Babai 2015 Thm 8.4.2) is false as printed at $n=10$ [C: H-02 audit 2]; a sixth quotation,
Harman–Kalinov 2019 (arXiv 1901.05080), omits the same exception [S: H-02 audit 2 E4].
Escaping roots exist at every $c>0$ [D: H-02 §3.2 to 3.4].

**2.8 Small hypercubes.** For $n\le5$: orbit counts, the full lattice of invariant
subspaces, and nine circuit families (36 circuits, two groups) [C: H-03, confirmed by two
independent codes]. No family meets all four properties of Thm 67; that is expected and
decides nothing asymptotic (E3).

**2.9 The scheme of A-04 and its program A-07.**

*What it is.* A dynamic programme over the $3^n$ subcubes of $Q_n$, on the bare CFI graph.
Each subcube's boundary splits by direction into at most $n$ blocks of parallel edges. Each
block has exactly two canonical point objects, built from the atoms by halving along every
direction and taking the union over all directions. The entry of a subcube is the set of
tuples of block points with the right parity. Two halves share one block, and the join is
an equality test on its point. Accept iff the entry of $Q_n$ is nonempty. [A-04 §3.2.]

*Its standing, item by item.*

| Claim | Status, and the hand-in it rests on |
| --- | --- |
| Lemma A, Lemma B, the Theorem of A-04 §3.2, as statements about hereditarily finite objects | [D+: A-04 audit 1] Audit 1 checked the proofs line by line and says that, with the second audit, the chair may rule them proved. Audit 2 was scoped "implementation and computation, not the proofs"; it did not audit Lemmas A and B. No ruling seen |
| Independent implementation from the bare graph | [C: A-04 audit 2] $n=3$ all charges; $n=4$ to $7$ samples and systematic twists; $n=8$ one even and one odd charge, by audit 2's code only |
| Counts of objects | [C] formulas checked for $n\le7$; $n=8$ gives growth figures only |
| Preprocessing without choice or counting, $n\ge3$ | Lemmas 1 to 5 of A-07: proofs complete, "may be ruled proved" [D+: A-07 audit]. Lemma 6: statements true, checked by hand and by computation for $n=3..7$, proof not written [D: A-07 audit D3] |
| The program as a rule of BGS logic: every construct in the model, no choice, no counting | [D: A-07 audit, "derived (no defect found)"] |
| Lemma 7 (the run builds A-04's objects) | [D: A-07 audit] correct given Lemmas A, B; gap: consistency of the actions (D2) |
| The program accepts even and rejects odd total charge | [D: A-07 audit] no error found; rests on Lemmas 6 and 7 |
| Steps $5n+\lceil\log_2(n-1)\rceil+15\le N$; active objects $\le20N^2$ | [D: A-07 audit], resting on Lemma 7; [C] for $n=3..7$ |
| Work $O(N^{1.6})$ | Refuted as stated for the program as written [A-07 audit D1]. The model bounds only steps and active objects, so this does not touch the claim |
| Run of the program, $n=3..7$ | [C: A-07 audit; independent run agrees] |
| Scope | Uncoloured CFI graphs over $Q_n$, $n\ge3$, in the convention of `STATE.md` E1 (no $e^0e^1$ edge). Nothing is claimed for Pago's convention (A-07 audit D8) |

The A-07 audit failed the hand-in on the work bound. It found no error in the
definability claim. A rework (Lemma 6, the consistency in Lemma 7, the work bound) is
running. **So "the CFI query over $Q_n$, $n\ge3$, in the E1 convention, is definable in
choiceless polynomial time, without counting" is derived, and stays derived until that
rework passes its audit.**

*Relation to the paper's definitions* [what is known, and what is to be checked].
- Def 17 (1) fails for every block point of even dimension $d\ge2$ [C: A-04 check 7;
  confirmed by A-04 audit 1]. Condition (2) then fails for every entry of dimension
  $\ge3$ [D: A-04 §4].
- Def 19 calls a program CFI-symmetric if it activates a CFI-symmetric set that is
  "necessary" for the query (arXiv, informal; the thesis calls the clause "not very
  precise", p. 148); the MFCS text makes this a support condition [S: H-01 §3; A-08
  §2.4]. **Whether the program of A-07 activates some CFI-symmetric set of large support
  has not been checked** [A-04 §8; A-04 audit 1, Not verified]. Until it is, it is not
  known whether Thms 1, 31, 67 apply to the scheme.
- Symmetric bases (Def 56) and Thms 32, 33: not checked. The first H-04 audit sketches a
  pair of bases for block points that is fixed by a subgroup of index $2^d$, unaudited.
- Read as if it were an XOR circuit, the scheme's object graph would meet Thm 68's
  hypotheses (size, orbit 1, and, after the quotient by flips, $O(n)$ children and parents
  per orbit, item 3), and Thm 68 would make it insensitive to balanced edges; it is
  sensitive to every edge. This is consistent because the union over splits is not an XOR
  gate [D: A-04 §4; A-04 audit 1 D5 on the quotient].

*What the scheme would show, in Case A.* The CFI query over $Q_n$, $n\ge3$ (E1
convention), is CPT-definable without counting. Then the CFI query over hypercubes cannot
separate CPT from polynomial time [D-here, from the claim]. Other structures with
hypercube symmetry are not touched (T1).

*What it does not show.* It says nothing against any theorem of Pago 2023: those are
statements about a class of programs and about XOR circuits, and they are true or false
independently of the scheme. It says nothing about other base graphs, or about CPT
against polynomial time in general.

*What the literature says* [S: A-08 at its read depth; A-08's first audit failed (D1 to
D10), the note was reworked, and its second audit is running].
- The question is stated as open: Dawar and Pago, SIGLOG News 2024 (printed p. 54);
  the dissertation (pp. 3, 113).
- The author conjectures hardness for CPT without restriction (dissertation p. 97: "a
  particularly hard problem for CPT"), and non-definability by CFI-symmetric algorithms
  (p. 25).
- The thesis speculates (p. 149) that super-symmetric CFI algorithms are a subclass of
  the CFI-symmetric ones. Whether the scheme bears on this depends on the Def 19 check
  above [D-here].
- One device of the scheme is in print for another index family: two parity objects as a
  set over all decompositions, Pakusa, Schalthöfer, Selman 2016 (doi
  10.4230/LIPIcs.CSL.2016.19), Definition 4 and p. 19:11 (vertex sets, one-vertex splits,
  labelled cuts).
- For the subcube index family, the unlabelled blocks with two point objects, the halving
  splits and the equality join: no source found after the search of A-08 §4 (s3), under
  "subcube(s)", "sub-cube", "dynamic programming" with choiceless, "torsor", decompositions
  with choiceless or Cai-Fürer-Immerman, "union over all" splits, "halving", in arXiv
  metadata, the web, 41 local full texts, Zenodo, OpenAlex and DataCite.
- A Zenodo deposit of November 2026 (Liston, doi 10.5281/zenodo.24048226, p. 33) names
  "a different result of the program (the CFI query over hypercubes)" without stating it.
  Its direction is unknown.
- arXiv 2107.03778 (a CPT algorithm given a suitable XOR circuit) was withdrawn by its
  author [A-08 audit 1 D1].
- Unchecked: the theses of Pakusa, Schalthöfer and Lichter (bot checks), PSS TOCL 2018.

## 3. Criteria

Stated before the ranking. Each question gets a verdict on each criterion.

- **K1. Value for `STATE.md` Q4 and the charter.** Does an answer change what is known
  about CPT on the CFI query? Does it serve a charter target: a bridge for the catalogue,
  a machine-checkable lemma on Line 1, a theme test (T5, T8), or "a partial result on the
  main expedition, or a proof that a named technique cannot give one"?
- **K2. Reach of audited work.**
- **K3. Cost.** One or two runs, or a long push (many runs, an idea not yet in hand)?
- **K4. Risk of being moot.** Applied the same way to every question: in Case A, every
  pure circuit question (P1 to P4, P6, R1, R5) bounds only CFI-symmetric programs; a
  question about the scheme's objects is moot in Case B.
- **K5. Footing.** Does it rest on unrepaired or unaudited steps (R2, R4, 2.6)?

| ID | K1 value | K2 reach | K3 cost | K4 moot risk | K5 footing |
| --- | --- | --- | --- | --- | --- |
| P1 | High in Case B (the core of the gap); in Case A a bound for CFI-symmetric programs only | H-02 Part 3 | Long push; the method fails as stated for escaping roots | Case A: restricted class | Thm 68 chain (2.6) |
| P2 / R1 | Medium: one of three gap entries | H-03 §5; the $C(\mu)$ remark of R1 | One or two runs if the structure of $C(\mu)$ helps; else long | Case A: restricted class | Thm 21 (read in full; not audited step by step) |
| P3 | Medium: one gap entry | None | Unknown | Case A: restricted class | Thm 68 chain |
| P4 | High if done: P1 to P3 at once | None beyond P1 | Long push | Case A: restricted class | Thm 68 chain |
| P5 | Low by itself; a tool for P1 | H-05 Theorem U; H-02 §3.1 | One run for a sharper shape statement | Low | Lemma 74 inputs |
| P6 | Low: a narrow class | H-02; H-03 F7 | One or two runs | Case A: restricted class | Thm 68 chain |
| P7 | Low for Line 1 | Sources placed | Long, outside Line 1 | None | None |
| B / T1 | High: Rossman's results would give CPT lower bounds for structures on hypercubes | H-02 S3, examples | Long push; group theory | Low: the scheme does not touch it | None |
| S1 | High: the bridge from CPT to circuits needs it | Def 17 checks of A-04 | "Holds" side, first instance: one run (is the scheme itself CFI-symmetric under Def 19?). "Fails" side: needs a lower bound for CFI-symmetric programs, e.g. the gap closed; long push | The first-instance check is moot in Case B | The "fails" side via the gap rests on R4, R2 and 2.6 |
| S2 / S4 | High: the paper's route beyond CFI-symmetry | None, except the scheme as a test case | One or two runs on the scheme's sets; long in general | The test on the scheme is moot in Case B | Thm 33 needs Thm 29; Thm 32 does not |
| S3 | Low: A-08 argues CPT+WSC already defines the query | A-08 §2.9 (unaudited) | One run to check Cor 64 for $Q_n$ | Medium | A-08 rework |
| R2 | Foundation for Thm 67 item 3 | A-06 §4 | One run | None | — |
| R4 | Foundation for every program-to-circuit bound in the arXiv reading of Def 19 | A-06, audited | One or two runs (bridge step 2) | None | — |
| R5 | Medium: first case of P1 beyond translation | H-02 table; Thm 68 method | One or two runs | Case A: restricted class | Thm 68 chain |

## 4. The ranking

Foundations first, in both cases. They are not attack targets; they decide what an attack
result is worth.
- **F1 = R4** (Thm 29: bridge step 2 and Lemma S; Team A's A-06 follow-up). Without it,
  closing the gap still excludes CFI-symmetric programs whose CFI-symmetric set has large
  support (A-06 §4), which is the MFCS reading of Def 19; it does not give that the
  informal "necessary" set of the arXiv reading has large support.
- **F2 = the unaudited parts of the circuit lower bound** (2.6): the two unread inputs of
  Lemma 74 and the second-hand L88-1b; Lemma 79's proof; Lemma 80's remaining quantifiers;
  Cor 81, Lemmas 82 to 84, Thm 78 step by step.
- **F3 = R2** (the homogeneity level for Lemma 63). It can ride with F1.

### 4.1 Case A: the scheme stands after the rework of A-07 and its audit

| Rank | Question | Reason |
| --- | --- | --- |
| 1 | **S1, first instance: is the scheme CFI-symmetric under Def 19?** | One run. If some activated set is CFI-symmetric with CFI-support $\Omega(2^n/n^{1.5})$, Thm 21 gives circuits with the four properties of Thm 67 (the fan-in bound by 2.2), without Thm 29; then, by the H-01 scout's inference (P1 row of H-01 §7), not all of P1, P2 (for $C(\mu)$), P3 can be answered as the paper hopes, and the gap cannot be closed. If the scheme also holds in Pago's convention (5.1, caveat), the thesis's p. 25 conjecture fails in the MFCS reading of Def 19. If no such set exists, the conjecture stays open and the scheme activates no set of the kind Def 19 asks for in the MFCS reading. Either outcome changes the value of ranks 3 and 4 |
| 2 | **S4 / S2 on the scheme's sets** (Def 56, Thms 32, 33) | One or two runs. Either the scheme gives CPT-definable objects that are neither CFI-symmetric nor have symmetric bases (S4 answered for this case), or Thm 32 (no use of Thm 29) applies, and its circuits must be squared with Thm 68 |
| 3 | **Closing the gap: P2/R1 for $C(\mu)$, then R5, P1, P3 (or P4)** | If rank 1 finds no CFI-symmetric set: closing the gap would show, given F1 and F3, that no CFI-symmetric program decides the query, so the p. 25 conjecture holds, and S1 fails over hypercubes if the scheme also holds in Pago's convention (5.1). That is a proof that a named technique (Thm 1 with circuit lower bounds) cannot by itself separate CPT from P. Long push. P2/R1 first: its footing is Thm 21, against the Thm 68 chain for R5 |
| 4 | **Next test case** (5.3) | Q4 needs one if the scheme stands. Scoping first (5.3); the work is shared with Team A |
| 5 | **B / T1** | Untouched by the scheme. Long push |
| 6 | P5 | Tool for rank 3 |
| 7 | S3 | A-08 argues the query is in CPT+WSC; one run to check, low value for Line 1 |
| 8 | P6 | Narrow; restricted class |
| 9 | P7 | Off Line 1 |

**First two issues (Case A), as board rows.** Each fits one run.

| ID | Issue | The hand-in must contain | Needs |
| --- | --- | --- | --- |
| H-06 | Def 19 for the program of A-07 | Def 17, Def 19 (arXiv and MFCS texts) and the thesis's Def 8.2.4, read in full text with pages. For each row of A-07's table of active objects: is the object CFI-symmetric (Def 17, with the atom convention of H-01 §11 A6)? A proof for each kind, and a script that checks every activated set for $n=3,4$. A verdict: does the program activate a CFI-symmetric set, and what is the largest CFI-support among them? If one has CFI-support $\Omega(2^n/n^{1.5})$: the parameters of its circuit $C(\mu)$ (Thm 21). Bounded to the sets the program activates; other programs are out of scope | A-07 (reworked), H-01 |
| H-07 | Def 56 and Thms 32, 33 for the program of A-07 | Def 56, Lemma 59, Lemma 61, Thms 32, 33 read in full text (pp. 23, 38 to 43). For each kind of activated set: its flip stabiliser and a pair of bases as in Def 56 with the index of their joint stabiliser, or a proof that none of polynomial index exists. A script checking this for $n=3,4$. Which of Thms 32, 33 apply; if Thm 32 applies, the parameters of its circuit, set against the hypotheses of Thm 68 item by item | A-07 (reworked), H-06, H-01 |

### 4.2 Case B: the scheme fails at the rework of A-07

H-06 and H-07 of Case A are moot in this case: their objects would not be activated by
any program known here.

| Rank | Question | Reason |
| --- | --- | --- |
| 1 | **P2 / R1** for circuits $C(\mu)$ | One of three gap entries; the restriction removes the first kind of padding (R1); the footing is Thm 21. One or two runs if the structure of $C(\mu)$ helps; else a long push |
| 2 | **P1**, starting with **R5** | The core of the gap. R5 is the first case beyond translation; the escaping cases of H-02 come next. Long push overall |
| 3 | **P3** | The third gap entry; with 1 and 2 it would exclude the circuits of Thm 67 (H-01 §7, the scout's inference, audit D5) |
| 4 | **S4 / S2** | The route from "programs of the known kind" to all of CPT. Long push |
| 5 | **B / T1** | As in Case A |
| 6 | P5 | Tool for 2 |
| 7 | P4 | Same target as 1 to 3, by one method; no handle yet |
| 8 | P6 | Narrow |
| 9 | S1, S3, P7 | S1's "fails" side follows from 1 to 3 together with F1, F3; S3 and P7 are off the line |

**First two issues (Case B), as board rows.**

| ID | Issue | The hand-in must contain | Needs |
| --- | --- | --- | --- |
| H-06 | P2 for circuits $C(\mu)$ | The restated question R1 with its quantifiers. The remark of R1 (no child of $C(\mu)$ computes $\emptyset$) written as a lemma with a proof. Then one of: a proof that fan-in dimension $O(n)$ gives $O(n)$ children per orbit in $C(\mu)$; a CFI-symmetric $\mu$ over $Q_n$ with a superlinear child orbit, with a proof; or the exact point where both attempts stop. A script for $n\le4$ that builds small CFI-symmetric sets and their circuits; it tests instances only and settles nothing asymptotic | H-01, H-03 |
| H-07 | P1 beyond translation: a root with one large part | Every place in the proofs of Lemma 80, Cor 81, Lemma 84, Thm 78 and Thm 68 that uses "every $\pi\in\mathrm{Sym}_n$ extends", listed with page. For each: whether extension of $\mathrm{Stab}_{\mathrm{Sym}_n}(j)$ suffices. Then a proof of the analogue of Thm 68 for R5, or the exact step that fails | H-01, H-02, H-05 |

## 5. Case A in particular

All statements here are [D-here] or [J]. Each [J] names what would refute it.

### 5.1 Which questions become questions about a restricted class

- **Caveat on conventions.** The paper's CFI structures carry the $e_0e_1$ edge (H-01 §1);
  A-07 treats only the convention of `STATE.md` E1, without it, and "nothing may be said
  for Pago's convention" (A-07 audit, D8). Every comparison below between the scheme and
  the paper's theorems or the thesis's conjectures assumes the scheme also holds in
  Pago's convention. That is open; a proposed issue (hand-in) covers it. [D-here]
- **P1 to P4, P6, R1, R5** are pure circuit questions. Their answers do not change. What
  changes is what they buy: through Thm 67 (with F1, F3) they would exclude CFI-symmetric
  programs only. [D-here]
- **One implication, not an equivalence.** Given F1, F3, the scheme in Case A, and
  "equivalent" in S1 read as "decides the same query on the same inputs": if the gap closes
  (no circuits with the properties of Thm 67 exist), then no CFI-symmetric program decides
  the query over hypercubes, while the scheme does; so S1 fails over hypercubes. [D-here]
  The converse does not follow: S1 could fail while circuits with those properties exist
  without coming from any program. So S1 has routes that are not the gap. Its "holds"
  side starts with rank 1 (is the scheme itself CFI-symmetric?), and its "fails" side
  needs some lower bound for CFI-symmetric programs.
- **If rank 1 finds a CFI-symmetric set of large CFI-support** among the scheme's
  activated sets, Thm 21 gives circuits with the four properties of Thm 67, without
  Thm 29, and then P1 to P4 cannot all be answered as the paper hopes. [D-here; uses Thm 21
  and 2.2 only.]
- **Thm 2 and Thm 68** stay theorems about symmetric XOR circuits. They lose their role as
  evidence about CPT on the CFI query over hypercubes. [D-here]
- **S2 and S4** do not become restricted: they ask about all CPT-definable objects, and the
  scheme supplies a test case.
- **P5, P7, B, T1** are about permutation groups and circuits; unaffected.

### 5.1a What H-06 and H-07 of Case A could find

[D-here] From A-04 Lemma A and the orbit list of A-04 §3.2: a block point of $E_j(S)$ is
fixed by $\rho_F$ iff $|F\cap E_j(S)|$ is even; a tuple of $\nu_C$ is fixed iff $F$ meets
every block of $C$ evenly, so its stabiliser is the annihilator of the set of block
indicators $\chi(E_j(C))$; $\nu_C$ is fixed iff $|F\cap\delta(C)|$ is even, so its
stabiliser is the annihilator of their sum $\chi(\delta(C))$. The pairs inside split
elements have half-block stabilisers.

[J] The scheme's sets may have symmetric bases in the sense of Def 56. The first H-04
audit sketches, unaudited, a pair of bases for a block on a $d$-subcube fixed by the
$\mathrm{Sym}_d$ at one vertex, of index $2^d$ in $\mathrm{Aut}(Q_d)$. Refuted by an
activated set, deeper in the transitive closure, with no such pair of polynomial index.
Two outcomes, both informative:
- **No symmetric bases for some activated set.** Then, in Case A, a CPT-definable object
  that is neither CFI-symmetric (if H-06 so finds) nor has symmetric bases exists, and S4
  is answered for this case.
- **Symmetric bases throughout.** Then Thm 32 (which does not use Thm 29, A-06 §4) applies
  to the scheme's sets and yields circuits. Their parameters must be set against Thm 68:
  either they break one of its hypotheses (and H-07 says which), or a step in the chain
  fails.

### 5.2 Do hypercubes remain a test case for anything?

Yes, for four things, none of them the CFI query against CPT. [J for each "yes"; refuted
as named.]
1. **CFI-symmetric CPT against CPT** (S1 over hypercubes; the thesis's p. 25 conjecture).
   Refuted as a test case if H-06 finds a CFI-symmetric set of large CFI-support, or if
   the scheme can otherwise be made CFI-symmetric.
2. **Symmetric circuit lower bounds** (Thm 68, P1 to P4, R5) as a topic of their own: the
   bridge "CFI-symmetric set to XOR circuit" (Thm 21) is a bridge in the charter's sense.
   Refuted as interesting only if P1 to P4 turn out routine.
3. **The support property for $\mathrm{Aut}(Q_n)$** (T1): CPT lower bounds for other
   structures with hypercube symmetry. Untouched by the scheme. Refuted if the property is
   shown to fail through the alternating subgroups, as $\mathrm{Sym}_{kr+1}$ fails it
   (Rossman 2010, as read in H-02).
4. **Rank.** The scheme uses rank $\Theta(\log N)$ [D: A-04; A-04 audit 1 §5]. Whether
   smaller rank suffices over hypercubes is open here. A-04 places its rank above the DRR
   rank bound of A-01 §1.7, which I did not read. Refuted as a test case if a source
   settles rank over hypercubes.

### 5.3 The next test case, and the property that blocks a table of this kind

**What the scheme uses** [D-here, from A-04 §2, §3.2]. A family $\mathcal F$ of vertex sets
and, for each $C\in\mathcal F$, a partition of its edge boundary $\delta(C)$ into blocks,
with:
- (T1') $\mathcal F$ is invariant under $\mathrm{Aut}(G)$, has polynomially many members,
  and contains the singletons and $V$;
- (T2') every non-singleton $C\in\mathcal F$ splits into two members of $\mathcal F$ whose
  shared cut is one block (or a union of blocks) of both halves, and each block of $C$ is
  the union of one block of each half;
- (T3') the partition of $\delta(C)$ is invariant under the stabiliser of $C$ and has
  $k(C)=O(\log N)$ blocks, so that an entry ($2^{k(C)-1}$ tuples) is polynomial;
- (T4') every block $L$ carries an invariant family of subsets, of polynomial size, that
  contains its singletons and lets $L$ be halved recursively, so the two parity points of
  $L$ are objects of polynomial size.

**Conjecture P [J].** If a family of base graphs admits $\mathcal F$ with T1' to T4', the
CFI query over it is CPT-definable by the scheme. Refuted by such a family on which the
scheme fails, for instance because the union over splits is not unique or the gluing of
Lemma A needs a choice.

**What a next test case must have** [J]. Treewidth growing; no CPT-definable preorder with
small classes; not of linear degree; and **no** family $\mathcal F$ with T1' to T4'. The
blocking point is expected at T4' or T3':
- T4' fails if some block that every such recursion must handle is a set $L$ on which its
  stabiliser acts as a large alternating or symmetric group (degree superlogarithmic in
  $N$). In $Q_n$ the stabiliser of a block of $2^d$ parallel edges acts as
  $\mathrm{Aut}(Q_d)$, far below $\mathrm{Sym}(2^d)$.
- T3' fails if every invariant family through which singletons can be joined up to $V$
  contains a set whose boundary has no invariant partition into $O(\log N)$ blocks.

What would refute this: a CPT algorithm for a family with no such $\mathcal F$.

**Candidates** [J, none examined]: Hamming graphs $H(n,q)$, $q\ge3$ (sub-Hamming graphs;
I expect T1' to T4' to hold with a $q$-way split); Johnson graphs $J(n,k)$ (sets "contains
$A$, avoids $B$"; T4' unclear); Cayley graphs of $\mathbb F_2^n$ with $\Theta(n)$
generators that are not a basis (T2' may fail where spans overlap). Off the CFI query: the
isomorphism problem of multipedes, which the MFCS conclusion names as the alternative route
if the unordered CFI query is CPT-definable [S: H-01 §7]; this is `STATE.md` Q3 (A-03).
This item is too wide for one run; Section 7 splits it.

## 6. Recommendation (Case A)

1. Gate 1: Team H attacks **S1 with S4**, tested on the activated sets of the program of
   A-07: H-06 (Def 19), then H-07 (Def 56, Thms 32, 33). Each is one run, and together
   they decide whether the paper's theorems reach the scheme.
2. Then: if H-06 finds a CFI-symmetric set of large support, stop the gap questions; if
   not, the gap questions continue as a bound for CFI-symmetric programs, P2 for
   $C(\mu)$ first.
3. The chair keeps F1 and F2 running; F2 is needed for any use of Thm 68.
4. If the scheme fails at the rework of A-07 (Case B), H-06 and H-07 are moot, and Team H
   starts with P2 for $C(\mu)$ (Case B rows).

**Facts the owner should know.**
1. The program of A-07 was audited: no error was found in the definability claim (every
   construct in the model, no choice, no counting, the bounds on steps and active objects
   hold). The hand-in failed on a work bound the model does not ask for, and two proofs are
   to be completed. The claim stays derived, for uncoloured CFI graphs over $Q_n$, $n\ge3$,
   in the E1 convention, and for nothing else yet.
2. The literature states the question as open, and its author conjectures hardness for CPT
   without restriction; one device of the scheme is in print (PSS 2016, Def 4) for another
   index family; a deposit of November 2026 names a result on the same query without
   stating it (A-08, second audit running).
3. No lower bound of the paper over hypercubes has every step checked here (2.6); and it is
   not known whether the paper's theorems apply to the scheme (Def 19 clause, Def 56).

**Largest uncertainties.**
1. The rework of A-07 (Lemma 6; the consistency of actions in Lemma 7) and its audit;
   and the scheme is claimed only without the $e_0e_1$ edge, while the paper's theorems
   and the thesis's conjectures are stated for structures with it (5.1, caveat).
2. The outcome of H-06 and H-07: whether the scheme is CFI-symmetric or has symmetric bases.
3. The direction and content of the result named in the Zenodo deposit, and the second
   audit of A-08.

## 7. Not verified, and further issues

- Every ranking and criterion verdict is a judgement made here.
- The R1 remark rests on Lemma 26 and Def 17 as stated in the H-01 sheet and checked by the
  first H-04 audit on p. 19; I did not reread the source.
- 5.1: the implication assumes F1, F3, and a reading of "equivalent" in S1.
- Conjecture P and the candidates of 5.3 are not tested on any example. R5 is conjectured.
- Whether the chair has ruled on any status of A-04, A-06, A-07, H-03 or H-05 was not
  checked; the labels follow the audits.
- A-07 note: only its head and the audit were read; the program text was not read.
- A-08: Sections 1, 2.4, 2.8 (a), 2.9 and 4 read; its second audit is running.
- Open minor defects of earlier audits (H-02 audit 2 E1 to E8, H-03 audit 2 m1 to m7) were
  not fixed here; E1 and E3 are reflected where this note uses them.

**The next-test-case work, split into runs** (proposals, not part of gate 1):
- (i) State Conjecture P precisely and check T1' to T4' against A-04's proofs: which step
  of Lemmas A, B and of A-07 uses which property. One run.
- (ii) One candidate family, Hamming graphs $H(n,3)$: does a family $\mathcal F$ with T1' to
  T4' exist? A construction or the failing property; a script for small $n$. One run.

## Changes after the first audit

- D1: §0, §2.9 and §6 now give each claim about A-04 and A-07 the status of the record, in
  a table; audit 1 of A-04 checked the proofs, audit 2 the implementation; CPT-definability
  stays derived until the A-07 rework passes.
- D2: §5.1 states the one-way implication (closing the gap ⇒ S1 fails over hypercubes) and
  says the converse does not follow; §3 (S1 row), §4.1 ranks 1 and 3 and §4.2 rank 9 redone.
- D3: F1 and §2.4 corrected from A-06 §4 and its audit: without Thm 29 the bound still
  excludes CFI-symmetric programs whose set has large support (the MFCS reading of Def 19).
- D4: "outside the class" and "can only bound one class" removed; §0 and §2.9 say what is
  known (Def 17 failures) and what is to be checked (Def 19 clause, Def 56).
- D5: §2.6 now lists every step of Thm 68 and Thm 67 with how far it was checked, including
  Lemma 80's other quantifiers, Cor 81 to Thm 78, and the second-hand L88-1b.
- D6: the recommendation is given for Case A, with one sentence for Case B, where H-06 and
  H-07 are moot; the tie-break by judgement is removed.
- m1: §2.7: the use for $c<\frac12$ rests on Q3; Q5 is Babai Thm 8.4.2; the sixth quotation
  is Harman–Kalinov 2019.
- m2: P5 row: the range is stated as in H-02 audit 2 E1.
- m3: P1 and P6 rows carry the proviso of H-02 §3.3 on $\mathrm{Aut}(Q_n)$-realising
  automorphisms.
- m4: P1 row: the heuristic prices escaping while keeping Thm 67's sensitivity.
- m5: P2 row and §6: the computation covers H-03's nine families; only the direction "fan-in
  dimension ⇒ children per orbit" fails by padding; the converse is untested.
- m6: §2.9 table: $n=8$ by audit 2's code only; count formulas checked for $n\le7$.
- m7: §2.9 now reports the search of A-08, its audit status and findings.
- m8: Thm 68's orbit bound is item 3; Thm 67's items are 1 to 4; the tables are corrected.
- m9: label [D-u] introduced for text corrected after an audit; used for A-06 §4 (R2, 2.4).
- m10: §2.6 sentence labelled; "hypercubes cannot separate" narrowed to the CFI query over
  hypercubes and labelled; the sentence on "known algorithms" removed (m11).
- m11: the comparison with the paper's "currently known" algorithms is removed.
- m12: the support property moved to §1.1 as T1, attributed to the thesis; R1 remark cites
  Def 17 (2), hence (i).
- m13: K4 applied uniformly; in Case A, P2/R1 now comes before R5 inside rank 3.
- m14: Case A H-06 bounded to the program's activated sets; the old Case A H-07 (too wide)
  is replaced by the Def 56 issue, and the next-test-case work is split into two runs in
  §7; Case B H-06 says the script tests instances only; Case B rank 1 keeps K3's hedge.
- m15: §5.1a: the stabiliser of $\nu_C$ is the annihilator of the sum $\chi(\delta(C))$;
  half-block stabilisers of pairs noted.
- Added (from A-07 audit D8): the scheme is claimed only without the $e_0e_1$ edge; §0,
  §4.1 and §5.1 now say that every comparison with the paper needs it in Pago's
  convention.
