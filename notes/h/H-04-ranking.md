# H-04. The open questions of Pago 2023, ranked for gate 1

Builder run of 7 Dec 2026. Status claimed: **derived**. A ranking is an argument, not a
theorem. Nothing in this note is audited.

**What this note rests on.** Only audited work of this repository. No paper was read in
this run. Every statement about Pago 2023 (arXiv 2302.05426 v1; doi
10.4230/LIPIcs.MFCS.2023.73 for the conference version) is taken from the statement sheet
`notes/h/H-01-statement-sheet.md` at the read depth recorded there (its Section 9). Every
statement about Dawar, Richerby, Rossman 2008 (doi 10.1016/j.apal.2007.11.011) is taken
from Team A's notes A-01 and A-06 at their read depth. Read in this run: H-01 (all), H-02
Parts 1.4, 2.3 (S3), 3, 4 and both audits' verdicts, H-03 Sections 0, 4.3 to 7 and the
second audit, H-05 Sections 0, 3 to 7 and its audit, A-04 (all) and both audits, A-06
Sections 0, 4 to 9 and its audit, A-01 headings and Section 0; `STATE.md` E3, E4, Q4, Q5;
`CHARTER.md`; `docs/reference/project-plan.md` lines 140 to 211.

**Status labels used below.**

| Label | Meaning |
| --- | --- |
| [S: note] | sourced, at the read depth of the named audited note; no source reread here |
| [C: note] | computed; script and log in `checks/`, rerun by an auditor |
| [D: note] | derived in the named note; passed its audit *as derived*; the status stays derived |
| [D+: note] | derived; the audit's table says the chair may rule it proved; no ruling seen in this run |
| [D-here] | derived in this note; unaudited |
| [J] | conjectured; the refutation is named next to it |
| [O] | open |

## 0. Answer in brief

- The paper's lower-bound programme over hypercubes is a statement about one class of
  programs, the CFI-symmetric ones (Def 17, Def 19). A-04 is a procedure outside that
  class [C: A-04 check 7; D: A-04 §4]. If A-04 stands, CPT decides the CFI query over
  hypercubes of dimension at least 3 [D+: A-04, both audits], and every open question of
  the paper becomes a question about that restricted class, or about symmetric circuits
  alone.
- **Case A (A-04 stands).** First: test A-04 against the parts of the paper that go
  beyond CFI-symmetry (the "necessary" clause of Def 19, symmetric bases, Thms 32 and 33).
  This is the paper's own "most important question" (S4), now with a concrete object to
  test. Second: a next test case for `STATE.md` Q4, with the property that blocks a table
  of the A-04 kind.
- **Case B (A-04 fails).** First: the fan-in question P2 in its restated form, for
  circuits $C(\mu)$ of Thm 21. Second: the polynomial-orbit question P1, in its first case
  beyond translation (a root with exactly one large part, e.g. the stabiliser of one
  direction).
- In both cases two foundations must be repaired before any gap result is worth anything:
  the support lower bound (Thm 29, inherited gap of DRR Thm 40) and the unread inputs of
  Lemma 74. Both are named, short, and partly in Team A's hands.
- **Recommendation (Section 6):** gate 1 picks S4 with S2, tested first on A-04's objects.
  It ranks first in Case A, fourth in Case B, and its first issue does not wait for
  A-04's written program.

## 1. The questions, restated exactly

### 1.1 The paper's own questions

From H-01 Section 7 (arXiv v1, Section 9, pp. 59 to 61, and pp. 4, 5, 23, 42, 43; MFCS
Section 7). Statements in my words, following the sheet. [S: H-01] for the text of each
question; the "repository's work" column gives the status of what this repository added.

| ID | The question | Depends on (paper) | Repository's work on it |
| --- | --- | --- | --- |
| P1 | Lift the circuit lower bound from $\mathrm{Sym}_n$-orbit 1 (Thm 68 item 2) to orbit polynomial in $2^n$, i.e. $[\mathrm{Sym}_n:\mathrm{Stab}(C_n)]\le2^{O(n)}$. With several parts in $\mathrm{SP}_A$ of the root, the count of linear-size parts need not drop along a path | Thm 68, Lemma 80, Cor 81, Thm 78, Def 70, Thm 75; Thm 67 item 2 | H-02 §3.3: a root whose stabiliser contains a vertex stabiliser reduces to orbit 1 by translation [D: H-02; the first audit confirmed the step]. Roots whose stabiliser has two parts of size $\ge\varepsilon n$ at every origin escape the contradiction as stated, at every orbit exponent $c>0$ [D: H-02]. The $\beta$-heuristic (escaping costs orbit $N^{1/2-o(1)}$) is unverified [D: H-02, flagged] |
| P2 | Does fan-in dimension $O(\log N)$ imply $O(\log N)$ children per orbit (or conversely)? | Def 20, sets $\mathcal X(g)$, Thm 68 item 3, Thm 67 item 4 | Bare form false (see R1) [D+: H-03 §5]. Computed for $n\le5$: every child orbit larger than the fan-in dimension has all $\mathcal X=\emptyset$ or distinct but dependent sets [C: H-03] |
| P3 | Remove the $O(n)$ bound on parents per orbit (Thm 68 item 3) | Thm 78, Lemma 84 | None |
| P4 | Make the even-paths technique work for less restricted circuits, "perhaps even for all circuits" of Thm 67 | Thm 78, Lemma 77, Lemma 80 | None beyond P1 |
| P5 | Improve Thm 75; describe $\mathrm{SP}_A$ of subgroups of $\mathrm{Sym}_n$ of index $\le2^{nk}$ more finely | Def 70, Lemmas 71 to 74, Thm 75 | Thm 75 is too weak for its use in Lemma 80 [S: H-01 A3]. Theorem U (uniform form) follows from Lemma 74 as stated [D+: H-05; audit table: implication proved]. Shape sketch: all but $\delta n$ points in parts of size $\ge\varepsilon n$ [D: H-02 §3.1 item 4, flagged unverified]. For index between $\frac12\binom n{\lfloor n/2\rfloor}$ and $2^{kn}$ the only sourced statements are Lemma 74 and Thm 75 [S: H-02, audit 2] |
| P6 | No tree-like circuit satisfies the conditions of Thm 67 (orbit $>1$, or fewer degree restrictions) | Thm 67, Thm 68, Lemma 77 | Trees whose root stabiliser contains a vertex stabiliser are covered after translation [D: H-02 §4]. A tree family over $Q_n$ fails only the orbit condition (orbit $n!$) [C: H-03, F7, $n\le5$; D for all $n$] |
| P7 | Apply the technique to symmetric arithmetic circuits under weaker symmetry groups | Def 70, Lemma 80 | Sources placed (DW18, DW20, DW21, DDPS26) [S: H-02 §4] |
| B | Belief: for polynomial-size circuits with hypercube symmetries a support theorem "in that strong form" fails | Def 70 | Three readings of "permutation domain" (directions, vertices of $Q_n$, the CFI universe) [D: H-02 §3.3, audit 2 E7]. Under directions B holds trivially; under vertices it is open (see R3) |
| S1 | Is every CPT algorithm for the CFI query equivalent to a CFI-symmetric one? (p. 4) | Def 17, Def 19 | A-04 is not CFI-symmetric (see 2.9). It does not answer S1: an equivalent CFI-symmetric program is not excluded |
| S2 | Is the symmetric-basis condition (Def 56) necessary for polynomial size of the general circuit? Do the spaces of Lemma 61 occur as $\mathrm{Stab}_E([y]\cap x)$ in a CPT-definable set? (pp. 23, 43) | Def 56, Thms 32, 33, Lemma 61 | None. Section 6 of the paper was not read beyond statements [S: H-01 §9] |
| S3 | Does the approach apply to CPT with witnessed symmetric choice? (p. 5) | Def 19 | None |
| S4 | "The most important question" (p. 42): are there CPT-definable objects that are neither CFI-symmetric nor have symmetric bases? Positive answer to "every CPT-definable object has symmetric bases" would let circuit lower bounds separate CPT from P | Def 17, Def 56, Lemma 59, Thms 32, 33, Lemma 61 | None yet. A-04 supplies a concrete candidate object (see 2.9 and Section 5) |
| M1 to M4 | MFCS Section 7 only: close the gap; lift to all CPT algorithms; the symmetric-basis class is not all CPT-definable sets (an overstatement of the arXiv text, H-01 audit D3); an alternative route via the isomorphism problem of multipedes, "of particular interest" if the unordered CFI query turns out to be CPT-definable | as above | M4 is the one item of the paper that addresses Case A directly (Section 5.3) |

### 1.2 Questions this repository raised

| ID | The question | Depends on | Status of what is known |
| --- | --- | --- | --- |
| R1 | **P2 restated.** Padding a circuit with all 3-subcube gates (each computes $\emptyset$) keeps fan-in dimension $O(n)$ and the orbit, and creates child orbits of size $\ge\binom n3$. So P2 is meaningful only for a restricted class: circuits $C(\mu)$ of Thm 21, or gates whose children have nonzero, pairwise independent sets. Question: for $\mu$ CFI-symmetric, does a gate of $C(\mu)$ with fan-in dimension $O(n)$ have $O(n)$ children per orbit? | Thm 21, Lemma 26, Def 17 | Padding argument [D+: H-03 §5; two auditors read steps (a) to (d)]. Remark, [D-here]: in $C(\mu)$ no child computes $\emptyset$. By Lemma 26 a child $[y]$ of $[x]$ has row kernel $\mathrm{Stab}_E([y]\cap x)$, and by Def 17 (i) that component has flip orbit exactly 2, so the kernel is a proper hyperplane and $\mathcal X([y])\ne\emptyset$. So the first kind of padding is excluded in $C(\mu)$; the second kind (distinct but dependent sets) is not. Refuted if Lemma 26's kernel statement is about another object than the row of the child. The circuits of Thm 31 and Thm 67 are of the form $C(\mu_n)$ (H-01 §9), so this restriction loses nothing for the gap |
| R2 | **The homogeneity hypothesis of Thm 29 (and so of Thms 31, 67).** Pago reads types with constants, at level $\mathrm{tw}_n$. The repaired proof needs free-variable homogeneity at level $\mathrm{tw}_n$, or constant-reading homogeneity at level $\mathrm{tw}_n-2f(n)$. Does Lemma 63 (hypercube homogeneity, cops and robber) give it at the lower level? | Thm 29, Lemma 63, Lemma 64 | The level point is [D: A-06 §4, added after the audit, **not audited**]; the audit's observation O1 is the origin [D: A-06 audit]. Lemma 63: main-text sketch read, appendix version not compared [S: H-01 §9] |
| R3 | **The support property for $\mathrm{Aut}(Q_n)$.** Does $\mathrm{Aut}(Q_n)$, acting on the $2^n$ vertices, have Rossman's $(k,r)$-support property? Pago's thesis (§4.4.1, pp. 84 to 86) says this is not clear, and that CPT lower bounds on such structures would then follow from Rossman's results. The automorphism groups of CFI structures lack the property (thesis §5.2, not read) | Rossman 2010 Def 4.1, Prop 5.2 | [S: H-02 §2.3 S3, read in full there]. Index-$2^{n+1}$ subgroups $t_x\mathrm{Alt}_nt_x$ have no vertex support of size $k$ with $2^k<n$ [D: H-02 §3.3; orbit bound corrected by audit 2 E3]. Equating this property with belief B is the scout's step [D: H-02 audit 2 E6] |
| R4 | **The gap in the support lower bound, and its repair.** DRR Thm 40's proof has two gaps: G1 (step (d) does not follow from Thm 33; a missing lemma of routine kind) and G2 (the p. 46 homogeneity remark is false for pairs). Pago's Thm 29 inherits G1, avoids G2 (homogeneity is a hypothesis), and adds G3 (one-sided support bound, both runs needed). Question: does the repair go through (bridge step 2; Lemma S; re-reading for BGS logic; the level of R2)? | DRR Thm 33, Cor 21, Cor 31; Pago Thm 29 | G1, G2 real; G2 counterexample [C: A-06, independent code]; G3 confirmed in the thesis p. 110 [D+: A-06 audit table "proved (reading of the thesis, audited)"]. Lemma H [D+: A-06]. Repair, bridge step 2, Lemma S: [D: A-06], conditional. Bridge step 2 is where it could fail [A-06 audit] |
| R5 | **The block-parity miniature** [D-here]. A-04 needs, for a set $E_j(S)$ of $2^d$ parallel edges, two canonical "points" (the parity classes of its labellings), and builds them with a consensus union that is not an XOR gate. The XOR analogue: is there a circuit of size $\mathrm{poly}(2^n)$, extending every $\pi\in\mathrm{Sym}_n$ that fixes direction $j$, with $O(n)$ children and parents per orbit, sensitive to $\Omega(2^n/n^{1.5})$ edges of direction $j$? | Thm 68's method, Lemma 80, Cor 81, Thm 78 | [J] No such circuit exists, by the method of Thm 68: the root's $\mathrm{SP}_A$ is $\{\{j\},[n]\setminus\{j\}\}$, one large part, while balanced input edges have two (H-02 table: "direction class: escapes no"). Refuted by such a circuit, or by a step of Lemma 84 or Thm 78 that needs all of $\mathrm{Sym}_n$ to extend |

## 2. What changed since kickoff

Kickoff text: `STATE.md` E4 and Q4, Q5. Where the audited notes differ, they win.

**2.1 Theorem 1 is the informal form.** The proved form is Thm 31, with two more
hypotheses: $\mathcal C^{\mathrm{tw}_n}$-homogeneity for tuples of length $\le2f(n)$, and
a bound $g(n)$ on the CFI-support gap. Over hypercubes (Thm 67) the sensitivity is
$\Omega(2^n/n^{1.5})=\Omega(\mathrm{tw}_n/n)$, not $\Omega(\mathrm{tw}_n)$. [S: H-01 §4, §5;
audit pass.] E4's open-question list missed P1, the main part of P2, and S1 to S4. [S: H-01 §7.]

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
is derived, with one named step open. If the repair failed, these are lost: Thm 31 item 3,
Thm 1 item 3, Thm 33 item 3, Thm 67 item 3, and the hypercube conclusion that the circuits
of Thm 68 "are therefore ruled out". Not lost: Thm 21, Thm 32, Thm 2, Thm 68 and its
corollary (pure circuit statements), and Thm 31 items 1, 2, 4 and the super-symmetric
branch of item 5. [D: A-06 §4, corrected after the audit (D1, D2).] The level point of R2
was added after the audit and is not audited.

**2.5 Thm 75 is too weak for Lemma 80; Theorem U replaces it.** Lemma 80 needs fewer
than $\epsilon n$ singleton parts for every gate at every large $n$. Thm 75 as stated
gives only $\liminf=0$, and padding with $\mathrm{Sym}_n$ does not repair it at that level.
The uniform form follows from Lemma 74 as stated, by padding at the level of Lemma 74.
[D+: H-05 §3, §4; audit pass, table: "proved (implication)".] Theorem U unconditionally
stays derived: Lemma 74's proof rests on Babai, Cameron, Pálfy 1982 Lemma 2.2 and on
Cameron and Maróti, both unread, and on a fact (L88-1b) derived by the auditor for
$m\ge9$ from Bochert's theorem, read in a secondary source. [D: H-05 audit.]

**2.6 What stands on the lower-bound side, in one table.**

| Result | What it rests on | Standing |
| --- | --- | --- |
| Thm 21 (CFI-symmetric set to XOR circuit) | Lemmas 22 to 28, Prop 25, Lemma 26 | Proofs read in full by the H-01 scout; item 2 repaired by A2 [S: H-01 §9; D: A2] |
| Thm 29 (support lower bound) | DRR Thm 40 | Not proved in the paper; inherits G1, G3; repair derived [D: A-06] |
| Thm 31 / Thm 67 items 1, 2, 4, 5 (super-symmetric branch) | Thm 21 | Stand with Thm 21 [D: A-06 §4] |
| Thm 31 / Thm 67 item 3 (sensitivity) | Thm 29, Lemma 63 (homogeneity), Cor 66 | Rests on R4 and R2 [D: A-06] |
| Thm 68, Cor 69, Thm 2 | Lemma 74 (via Theorem U), Lemma 79, Lemmas 80 to 84, Thm 78 | Lemma 79: proof sketch only. Lemmas 80 to 84, Thm 78: proofs read once by the H-01 scout, not re-read by an audit step by step. Lemma 74: as in 2.5 [S: H-01 §9; D+: H-05] |

So, read strictly: **no lower bound of the paper over hypercubes has a proof whose every
step has been checked here.** The circuit theorem (Thm 68) is closest: it waits on two
unread group-theory inputs and one sketched lemma. The bridge from programs to circuits
waits on R4.

**2.7 Small-index subgroups.** For orbit $N^c$ with $c<\frac12$, DM96 5.2B (as quoted in
five sources) forces one part of size $>n-r$, $r\approx H^{-1}(2c)n$; a second linear part
is still allowed. For index up to $2^{kn}$ above that range only Lemma 74 and Thm 75 are
sourced. [S: H-02 §1.4, audit 2 pass; a sixth quotation of Babai 2015 Thm 8.4.2 is false as
printed at $n=10$, C: H-02 audit 2.] Escaping roots exist at every $c>0$ [D: H-02 §3.2 to
3.4].

**2.8 Small hypercubes.** For $n\le5$: orbit counts, the full lattice of invariant
subspaces, and nine circuit families (36 circuits, two groups) [C: H-03, confirmed by two
independent codes]. No family meets all four properties of Thm 67; that is expected and
decides nothing asymptotic (E3). P2's bare form fails by padding (R1).

**2.9 The procedure of A-04: what it is and what it does and does not show.**

*What it is.* A dynamic programme over the $3^n$ subcubes of $Q_n$, on the bare CFI graph
with no order or colours. Each subcube's boundary splits by direction into at most $n$
blocks of parallel edges. Each block has exactly two canonical point objects, built from
the atoms by halving along every direction and taking the union over all directions (the
consensus). The entry of a subcube is the set of tuples of block points with the right
parity. Two halves share one block, and the join is an equality test on its point. Accept
iff the entry of $Q_n$ is nonempty. [D+: A-04 §3.2; audit 1 checked Lemmas A, B and the
theorem line by line and says the chair may rule them proved after the second audit.]

*Its standing.*
- Correct on every input tried: $n=3$ all charges, $n=4$ to $8$ samples and systematic
  twists, by two independent codes, the second from the bare graph with renamed atoms
  [C: A-04, A-04 audit 2].
- Size $O(5^n)=O(N^{1.17})$ objects; work about $n9^n\approx N^{1.6}$; rank $\Theta(n)$;
  no counting used, given a first-order definition of edge atoms for $n\ge3$
  [D: A-04; counts C for $n\le8$; audit 2 D2, D4].
- Only for $n\ge3$. At $n=2$ the preprocessing needs a choice (audit 2 D1); the query
  there is trivial.
- **Not yet a CPT program.** The BGS terms and explicit polynomials are not written; that
  is a running issue. Until then "definable in CPT" is derived.
- Invariance tested on samples of the automorphism group, not proved for the whole group
  beyond the construction argument [C on samples; D in general].
- Novelty: no source found after the searches listed in A-04 §6 and A-04 audit 1 §8
  (terms "hypercube", "subcube", "tree-like", "union over", "consensus" in eight local
  texts; four web queries). The protocol of `ops/PROTOCOL.md` is not complete; a search is
  running. arXiv 2107.03778 §§6 and 7 (a CPT algorithm given an XOR circuit as input) were
  not read and may be close.

*What it shows, if it stands.* CPT decides the CFI query over the hypercubes $Q_n$, $n\ge3$.
That answers `STATE.md` Q4 positively for this family. Hypercubes then cannot separate CPT
from polynomial time.

*What it does not show.*
- It says nothing against any theorem of Pago 2023. Thm 1, 31, 67 are about CFI-symmetric
  programs; A-04 is not one [C: A-04 check 7, Def 17 (1) fails at every block point of even
  dimension $d\ge2$; D: condition (2) fails for every entry of dimension $\ge3$]. Thm 2 and
  Thm 68 are about XOR circuits; A-04's object graph is not an XOR circuit. It has
  consensus nodes (unions over splits that flip together) and equality nodes (the join).
- Read as if it were an XOR circuit, its object graph would meet items 1, 2 and 4 of Thm 68
  (size, orbit 1, $O(n)$ degrees after the quotient by flips), and Thm 68 would then make
  it insensitive to balanced edges. It is sensitive to every edge. The two facts are
  consistent only because the consensus node is not an XOR gate. [D: A-04 §4; audit 1 D5
  notes the degree bound holds only after the quotient.]
- Not checked: the "necessary" clause of Def 19 (does the program activate some other
  CFI-symmetric set of large support?); symmetric bases (Def 56) and Thms 32, 33; Pago's
  thesis Chapter 8 definitions [A-04 §8; audit 1].
- It is not a statement about other base graphs, and it says nothing on CPT against
  polynomial time in general.

*What it means for a lower bound over hypercubes.* If it stands, a lower bound over
hypercubes can only be a bound for a restricted class: CFI-symmetric programs, programs
whose sets have symmetric bases, programs of bounded rank, or circuits. The paper's own
framing already says so: "closing the gap covers programs of the known kind only"
(`STATE.md` E4). What changes is that the restricted class is now known (if A-04 stands)
to be strictly weaker than CPT **or** to contain an equivalent of A-04. Which of the two
holds is S1 over hypercubes, and it is equivalent to closing the gap (Section 5.1).

*Two side effects, if it stands.* It refutes the speculation of Pago's thesis (p. 148)
that super-symmetric CFI algorithms form a subclass of the CFI-symmetric ones [D: A-04
audit 1 §8]. And it is a known algorithm that is not CFI-symmetric, against the paper's
p. 3 remark that every known algorithm is, as far as the Def 19 clause allows.

## 3. Criteria

Stated before the ranking. Each question gets a short verdict on each criterion.

- **K1. Value for `STATE.md` Q4 and the charter.** Does an answer change what is known
  about CPT on the CFI query? Does it serve a charter target: a bridge for the catalogue,
  a machine-checkable lemma on Line 1, a theme test (T5: a symmetric bound measures the
  lack of an order; T8: bounds interpret a twist), or "a partial result on the main
  expedition, or a proof that a named technique cannot give one"?
- **K2. Reach of audited work.** How much of the way do H-01 to H-05, A-04 and A-06
  already go?
- **K3. Cost.** Settled in one or two runs, or a long push (many runs, an idea not yet in hand)?
- **K4. Risk of being moot.** Could the answer be made irrelevant by something else: by
  A-04, by a failed repair of Thm 29, or by an unread input of Lemma 74?
- **K5. Footing.** Does the question rest on unrepaired or unread steps (R2, R4,
  Lemma 74, Lemma 79)?

| ID | K1 value | K2 reach | K3 cost | K4 moot risk | K5 footing |
| --- | --- | --- | --- | --- | --- |
| P1 | High in Case B (the core of the gap); in Case A a restricted-class result | H-02 Part 3: reduction and escaping cases | Long push; the method fails as stated for escaping roots | Case A: restricted class only. Low otherwise | Thm 68 chain (2.6) |
| P2 / R1 | Medium: one of three gap entries | H-03 §5 and the $C(\mu)$ remark in R1 | One or two runs for $C(\mu)$, if the structure of $C(\mu)$ helps; else long | Low: a pure circuit question | Thm 21 only (sound) |
| P3 | Medium: one gap entry | None | Unknown; the paper's idea is rough | Low | Thm 68 chain |
| P4 | High if done; it is P1 to P3 at once | None beyond P1 | Long push | As P1 | Thm 68 chain |
| P5 | Low by itself; a tool for P1 | H-05 Theorem U; H-02 §3.1 | One run for a sharper shape statement | Low | Lemma 74 inputs |
| P6 | Low: trees are a narrow class; the paper suspects they are not symmetric enough | H-02 (vertex-stabiliser trees); H-03 F7 | One or two runs | Low | Thm 68 chain |
| P7 | Low for Line 1; for the catalogue only | Sources placed in H-02 | Long, outside Line 1 | None | None |
| B / R3 | High: Rossman's results would give CPT lower bounds for structures on hypercubes (R3) | H-02 S3, examples | Long push; a group-theory problem | Low; A-04 does not touch it, since CFI structures lack the property anyway | None |
| S1 | High: the bridge from CPT to circuits stands or falls with it | A-04 (one non-CFI-symmetric algorithm) | Long push in general; over hypercubes it is equivalent to the gap (5.1) | None | R4 |
| S2 / S4 | High: the paper's route beyond CFI-symmetry | None in this repository, except A-04 as a test object | One or two runs to test A-04 against Def 56 and Thms 32, 33; long in general | Low; A-04 makes it concrete | Thm 33 needs Thm 29 (R4); Thm 32 does not |
| S3 | Low | None | Unknown | Medium | None |
| R2 | Foundation for Thm 67 item 3 | A-06 §4 | One run (re-read Lemma 63 at a lower level) | None | — |
| R4 | Foundation for every program-to-circuit lower bound | A-06, audited | One or two runs (bridge step 2, written) | None | — |
| R5 | Medium: explains A-04's escape; first case of P1 beyond translation | H-02 table, Thm 68 method | One or two runs | Low | Thm 68 chain |

## 4. The ranking

Foundations first, in both cases. They are not attack targets; they decide whether any
attack result is worth anything.
- **F1 = R4** (Thm 29: write bridge step 2 and Lemma S; Team A's A-06 follow-up). Without
  it, closing the gap does not exclude a single program.
- **F2 = Lemma 74's inputs** (read BCP82 Lemma 2.2 and Cameron–Maróti, or find open
  copies; Lemma 79's proof). Without them Thm 68 is not proved.
- **F3 = R2** (the homogeneity level for Lemma 63). Small; it can ride with F1.

### 4.1 Case A: the procedure of A-04 stands once written out and audited

| Rank | Question | Reason |
| --- | --- | --- |
| 1 | **S4 / S2 tested on A-04**, with the Def 19 clause | The paper's "most important question" now has a concrete object. Either A-04's sets lack symmetric bases, and then a CPT-definable object outside both of the paper's classes exists (S4 answered for this case); or they have them, and Thm 32 (no use of Thm 29) turns them into circuits that must be squared with Thm 68. One or two runs. Low moot risk |
| 2 | **S1 over hypercubes = closing the gap (P1 + P2 + P3, or P4)** | With A-04 standing, closing the gap shows CFI-symmetric CPT is strictly weaker than CPT on hypercubes: a proof that this named technique cannot by itself separate CPT from P (charter target 4). Long push. First step R5 |
| 3 | **R5** (block parity) | A one- or two-run case of P1 beyond translation, and the XOR shadow of exactly the step where A-04 uses consensus |
| 4 | **B / R3** (support property for $\mathrm{Aut}(Q_n)$) | Untouched by A-04. If true, Rossman-type lower bounds for other structures on hypercubes. Long push |
| 5 | **P2 / R1** for $C(\mu)$ | Still one gap entry, but now of a restricted class only |
| 6 | P5 | Tool for 2 and 3 |
| 7 | P6 | Narrow; restricted class only |
| 8 | P3, P4 | Inside rank 2 |
| 9 | P7, S3 | Off Line 1 / unclear value |

**First two issues (Case A), as board rows.**

| ID | Issue | The hand-in must contain | Needs |
| --- | --- | --- | --- |
| H-06 | A-04 against the paper beyond CFI-symmetry | Def 19 (both versions), Def 56, Lemma 59, Lemma 61, Thms 32, 33 read in full text with page and read depth; for each kind of object of A-04 (block point, split element, tuple, entry, top) its flip stabiliser and a verdict on symmetric bases; whether any activated set, or any set with polynomial orbit definable from them, is CFI-symmetric with support $\Omega(\mathrm{tw}_n/n)$; which of Thms 21, 31, 32, 33 apply; if Thm 32 applies, the parameters of its circuit against Thm 68 | A-04 objects (audited), H-01; the written program only for the clause on definable sets |
| H-07 | A next test case after hypercubes | The property a family of base graphs must have so that no table of the A-04 kind exists (Section 5.3), stated precisely; three candidate families checked against it and against the known algorithms (ordered, preorders with small classes, linear degree, A-04); for each, a verdict with a script for small sizes, or a reason; the MFCS route via multipedes placed against `STATE.md` Q3 | H-06 started, A-04 audited, A-02 |

### 4.2 Case B: the procedure of A-04 fails when written out

| Rank | Question | Reason |
| --- | --- | --- |
| 1 | **P2 / R1** for circuits $C(\mu)$ | One of three gap entries; the restriction to $C(\mu)$ removes the first kind of padding (R1 remark); Thm 21 is sound, so the footing is good. One or two runs to a proof or a counterexample inside $C(\mu)$ |
| 2 | **P1**, starting with **R5** (one large part at the root) | The core of the gap. R5 is the first case beyond translation; the escaping cases of H-02 come next. Long push overall |
| 3 | **P3** | The third gap entry; with 1 and 2 it closes the gap (H-01 §7, my inference there, D5) |
| 4 | **S4 / S2** | The route from "programs of the known kind" to all of CPT. Long push. The failure point of A-04, if it is a failure of definability, is a candidate object for it |
| 5 | **B / R3** | As in Case A |
| 6 | P5 | Tool for 2 |
| 7 | P4 | Same target as 1 to 3, by one method; no handle yet |
| 8 | P6 | Narrow |
| 9 | S1, P7, S3 | S1 follows from 1 to 3 only together with 4; P7 and S3 off the line |

**First two issues (Case B), as board rows.**

| ID | Issue | The hand-in must contain | Needs |
| --- | --- | --- | --- |
| H-06 | P2 for circuits $C(\mu)$ | The restated question R1 with its quantifiers; the remark that no child of $C(\mu)$ computes $\emptyset$, proved or refuted; a proof that fan-in dimension $O(n)$ gives $O(n)$ children per orbit in $C(\mu)$, or a CFI-symmetric $\mu$ over $Q_n$ whose circuit has a superlinear child orbit; a script for $n\le5$ that builds small CFI-symmetric sets and their circuits | H-01, H-03 |
| H-07 | P1 beyond translation: a root with one large part | Lemma 80, Cor 81, Lemma 84 and Thm 78 rerun for a circuit in which only $\mathrm{Stab}_{\mathrm{Sym}_n}(j)$ must extend (R5); every place where the proof of Thm 68 uses all of $\mathrm{Sym}_n$; a proof of the analogue of Thm 68, or the exact step that fails | H-01, H-02, H-05 |

## 5. Case A in particular

All statements in this section are [D-here] or [J]. Each [J] names what would refute it.

### 5.1 Which questions become questions about a restricted class

- **P1, P2, P3, P4, P6** are pure circuit questions. Their answers do not change. What
  changes is what they buy: through Thm 67 (with R4 repaired) they would exclude
  CFI-symmetric programs only. [D-here]
- **Closing the gap is S1 over hypercubes.** Suppose R4 and R2 are repaired and A-04
  stands. If
  the gap closes (the circuits of Thm 67 do not exist), then no CFI-symmetric program
  decides the CFI query over hypercubes, while A-04 does; so S1 fails over hypercubes. If
  some CFI-symmetric program does decide it, then Thm 67 gives circuits with its four
  properties, so the gap cannot close. [D-here; it uses only Thm 67 and the definition of
  S1. It needs "equivalent" in S1 to mean "decides the same query on the same inputs".]
- **Thm 2 and Thm 68** stay theorems about symmetric XOR circuits. They lose their role as
  evidence about CPT on hypercubes. [D-here]
- **S2 and S4** do not become restricted. They ask about all CPT-definable objects, and
  A-04 supplies a test object. **S1** is restricted to the claim above.
- **P5, P7, B, R3** are about permutation groups and circuits; unaffected.

### 5.1a What H-06 of Case A could find

[D-here] From A-04 Lemma A and the orbit list of A-04 §3.2: a block point of $E_j(S)$ is
fixed by $\rho_F$ iff $|F\cap E_j(S)|$ is even; a tuple of $\nu_C$ is fixed iff $F$ meets
every block of $C$ evenly; $\nu_C$ is fixed iff $|F\cap\delta(C)|$ is even. So each flip
stabiliser is the annihilator of a set of block indicators $\chi(E_j(C))$, and the
stabiliser of $C$ permutes these indicators.

[J] So A-04's objects may well have symmetric bases in the sense of Def 56. Refuted by the
text of Def 56 (not read here), or by a component deeper in the transitive closure whose
stabiliser is not of this form. Two outcomes, both informative:
- **No symmetric bases.** Then, if A-04 stands, a CPT-definable object outside both of the
  paper's classes exists, and S4 has its answer for this case.
- **Symmetric bases.** Then Thm 32 (which does not use Thm 29, A-06 §4) applies to A-04's
  sets and yields circuits. Their parameters must be squared with Thm 68: either they break
  its orbit or degree hypotheses (and then show which hypothesis the consensus breaks), or
  something in the chain fails. Which of these holds is the content of H-06.

### 5.2 Do hypercubes remain a test case for anything?

Yes, for four things, none of them `STATE.md` Q4. [J for each "yes"; refuted as named.]
1. **CFI-symmetric CPT against CPT** (5.1). Refuted as a test case if A-04 can be made
   CFI-symmetric with polynomial bounds; then the gap cannot close.
2. **Symmetric circuit lower bounds** (Thm 68, P1 to P4, R5) as a topic of their own, for
   the catalogue: the bridge "CFI-symmetric set to XOR circuit" (Thm 21) is a bridge in the
   charter's sense. Refuted as interesting only if P1 to P4 turn out routine.
3. **The support property for $\mathrm{Aut}(Q_n)$** (R3): CPT lower bounds for other
   structures with hypercube symmetry. Unaffected by A-04, because the CFI structures lack
   the property anyway (thesis §5.2, not read). Refuted if the property is shown to fail
   through the alternating subgroups, as $\mathrm{Sym}_{kr+1}$ fails it (Rossman 2010, as
   read in H-02).
4. **Rank and counting.** A-04 uses rank $\Theta(\log N)$ and no counting [D: A-04].
   Whether rank $o(\log N)$ suffices over hypercubes is open here. A-04 places its rank
   above the DRR rank bound of A-01 §1.7; I did not read that section in this run.
   Refuted as a test case if a source settles rank over hypercubes.

### 5.3 The next test case, and the property that blocks a table of this kind

**What A-04 uses** [D-here, from A-04 §2, §3.2]. A family $\mathcal F$ of vertex sets and,
for each $C\in\mathcal F$, a partition of its edge boundary $\delta(C)$ into blocks, with:
- (T1) $\mathcal F$ is invariant under $\mathrm{Aut}(G)$, has polynomially many members,
  and contains the singletons and $V$;
- (T2) every non-singleton $C\in\mathcal F$ splits into two members of $\mathcal F$ whose
  shared cut is one block (or a union of blocks) of both halves, and each block of $C$ is
  the union of one block of each half;
- (T3) the partition of $\delta(C)$ is invariant under the stabiliser of $C$ and has
  $k(C)=O(\log N)$ blocks, so that an entry ($2^{k(C)-1}$ tuples) is polynomial;
- (T4) every block $L$ carries an invariant family of subsets, of polynomial size, that
  contains its singletons and lets $L$ be halved recursively (for $Q_n$: the subcubes of
  the block, halved along every direction, glued by consensus), so the two parity points
  of $L$ are objects of polynomial size.

**Conjecture P (the property) [J].** If a family of base graphs admits $\mathcal F$ with
T1 to T4, the CFI query over it is CPT-definable by the scheme of A-04. Refuted by such a
family on which the scheme fails, for instance because the union over splits is not
unique or the gluing of Lemma A needs a choice.

**What a next test case must have** [J]. A family of connected base graphs with treewidth
growing (so counting logic fails), no CPT-definable preorder with small classes (as
hypercubes, Pago 2021), not of linear degree, and with **no** family $\mathcal F$
satisfying T1 to T4. The blocking point we expect is T4 or T3:
- T4 fails if some block that every such recursion must handle is a set $L$ on which its
  stabiliser acts as a large alternating or symmetric group (degree superlogarithmic in
  $N$). Then an invariant halving of $L$ has orbit about $\binom{|L|}{|L|/2}$, and the
  parity points of $L$ have no polynomial representation of this kind. In $Q_n$ the
  stabiliser of a block of $2^d$ parallel edges acts as $\mathrm{Aut}(Q_d)$, of order
  $2^dd!$, far below $\mathrm{Sym}(2^d)$; that is what A-04 uses.
- T3 fails if every invariant family through which singletons can be joined up to $V$
  contains a set whose boundary has no invariant partition into $O(\log N)$ blocks.
  Expanding Cayley graphs with large automorphism groups are the first place to look.

What would refute this: a CPT algorithm for a family that has no such $\mathcal F$, or a
family with no such $\mathcal F$ on which the expected failure of T3 or T4 does not occur.

**Candidates to check in H-07** [J, none examined]. (a) Hamming graphs $H(n,q)$, $q\ge3$:
sub-Hamming graphs give $(q+1)^n$ sets and direction blocks; I expect T1 to T4 to hold with
a $q$-way split, so the scheme likely extends (refuted by a failure of the multi-way join).
(b) Johnson graphs $J(n,k)$: sets "contains $A$, avoids $B$" give $3^n$ members, with
blocks indexed by elements of $A\cup B$; T4 for these blocks is unclear. (c) Cayley graphs
of $\mathbb F_2^n$ with a generating set of $\Theta(n)$ vectors that is not a basis:
cosets of spans replace subcubes; T2 may fail where spans overlap. (d) Off the CFI query:
the MFCS conclusion names the isomorphism problem of multipedes as the alternative route
if the unordered CFI query is CPT-definable [S: H-01 §7]; this is `STATE.md` Q3 (A-03).

## 6. Recommendation

1. Gate 1: Team H attacks **S4 with S2** (symmetric bases), first on A-04's objects
   (H-06 of Case A). First in Case A, fourth in Case B. It needs Section 6 of the paper
   (read here only in statements) in both cases, and does not wait for A-04's program.
2. After A-04's program is audited: Case A, open H-07 (next test case); Case B, switch
   to P2 for $C(\mu)$, then P1 from R5.
3. No long push on P1 to P4 before that audit: in Case A they bound a restricted class.
4. The chair keeps F1 (Thm 29 repair) and F2 (Lemma 74's inputs) running in both cases.
5. My judgement, not evidence: Case A is more likely; the audits found no definability
   gap beyond $n=2$ and wording.

**Three facts the owner should know.**
1. If A-04 stands, CPT decides the CFI query over hypercubes ($n\ge3$), and the paper's
   lower-bound programme can only bound the CFI-symmetric class. Two audits passed the
   mathematics and an independent implementation from the bare graph agrees up to $n=8$.
2. No lower bound of the paper over hypercubes is fully proved here: the program-to-circuit
   step needs the support bound (Thm 29), whose source proof has a gap (A-06); the circuit
   theorem needs two unread group-theory inputs (H-05).
3. The fan-in question P2 is false in its bare form (padding, H-03); only restricted
   forms are worth attacking.

**Three largest uncertainties.**
1. Whether A-04 survives being written as a BGS program with explicit bounds; the
   definability of preprocessing and gluing is argued, not formalised.
2. Whether A-04 already falls under the paper's general theorems (the Def 19 clause,
   symmetric bases, Thms 32, 33). Nobody has checked; that is H-06 of Case A.
3. The standing of A-04 in the literature: the novelty search is not complete; arXiv
   2107.03778 §§6 and 7 have not been read. No claim leaves the repository before the
   owner decides.

## 7. Not verified

- Every ranking and criterion verdict in Sections 3 and 4 is a judgement made here.
- The R1 remark (no child of $C(\mu)$ computes $\emptyset$) rests on Lemma 26 and Def 17
  as stated in the H-01 sheet; I did not reread the source.
- The equivalence in 5.1 (closing the gap is S1 over hypercubes) assumes R4 repaired and
  a reading of "equivalent" in S1.
- Conjecture P and the candidate list of 5.3 are not tested on any example.
- R5 is conjectured; the proof of Thm 68 was not reread to see where it uses all of
  $\mathrm{Sym}_n$.
- I did not see the board of Team A's tree; whether the chair has ruled on A-04, A-06 or
  H-05 statuses was not checked. The labels above follow the audits only.
- Defects of earlier audits still open in the notes (H-02 audit 2 E1 to E8, H-03 audit 2
  m1 to m7) were not fixed here; none changes a ranking.
