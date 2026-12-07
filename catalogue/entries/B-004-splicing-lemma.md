# B-004: the splicing lemma (extensional analysts of circuits find differences)

**Origin.** Derived in the planning session of this project: analysis record, Round 19,
§7 (`docs/reference/analysis-record.md`, lines 2730 to 2808), and `STATE.md` E8. It is
not from a published source. Its status stays **derived**. Round 20 found no source
(record, line 2837: "not found; IKKMR has no such lemma"); the search terms of that
search are not recorded. Line numbers below are those of the record.

| Field | Content |
| --- | --- |
| Setting | Code against black box. The question: the deterministic Black-Box Hypothesis, FKLS in the record (lines 2734–2736). A functional $A$ is *polynomially continuous* if an oracle machine $M$, **in time polynomial in $n+s$**, computes $A(C)$ from $1^n$, $1^s$ and queries to $[C]$, for every $C$ with $\lvert C\rvert\le s$. FKLS: every extensional $A$ computable in polynomial time is polynomially continuous. The universal problem is Circuit-SAT. It is extensional, and an oracle machine that makes **fewer than $2^n$ queries** cannot decide it on circuits of size $cn$: run it with all answers 0; some point $a$ is never asked, so it answers alike on $0$ and on $\delta_a$ (line 2772). So if Circuit-SAT is in P, FKLS fails |
| Code class and cost | The analysts: deterministic algorithms $A$ that take a circuit and return a string; cost: running time, polynomial in the circuit size. Uniform. *The objects they act on:* Boolean circuits $C$ with $n$ inputs and one output; cost: size $\lvert C\rvert$ |
| Extension | Of a circuit: its function $[C]\colon\{0,1\}^n\to\{0,1\}$. Of an analyst: the functional $C\mapsto A(C)$. The lemma's output $W$ is a **selector**: it returns one point of difference. The functional $A$ may be a decision or return any string |
| Invariance or regularity | An equivalence relation: extensionality, $[C]=[C']\Rightarrow A(C)=A(C')$, for circuits with the same $n$ (line 2734) |
| Cost-to-structure lemma | **The splicing lemma** (line 2756). *Assumptions on the functional:* $A$ is defined on every circuit (total; line 2760: "The splices leave any promise"), deterministic, extensional, and computable in time polynomial in the circuit size. *Assumptions on the circuits:* $C$ and $C'$ have the same number $n$ of inputs; inputs are read as numbers $0\le x<2^n$. *Construction:* for $0\le t\le 2^n$ the splice $S_t$ computes $C'(x)$ if $x<t$ and $C(x)$ otherwise; $\lvert S_t\rvert=\lvert C\rvert+\lvert C'\rvert+O(n)$. *Conclusion:* there is $W$, computable in polynomial time, such that $A(C)\ne A(C')$ implies $C(t)\ne C'(t)$ for $t=W(C,C')$. $W$ calls $A$ exactly $n+2$ times, on splices only. *Proof (line 2758, restated):* $[S_0]=[C]$ and $[S_{2^n}]=[C']$, so by extensionality $A$ differs at the two ends. Binary search keeps an interval $[\ell,h]$ with $A(S_\ell)\ne A(S_h)$; the midpoint differs from at least one end. After $n$ halvings $h=\ell+1$. $S_\ell$ and $S_{\ell+1}$ agree except at $x=\ell$, where they give $C(\ell)$ and $C'(\ell)$; since $A$ separates them and is extensional, $C(\ell)\ne C'(\ell)$. *Step that uses the cost bound:* the splices stay within $\lvert C\rvert+\lvert C'\rvert+O(n)$, so each call of $A$ is polynomial. The call count $n+2$ needs neither bound |
| Source of the lemma | The project's own: analysis record, Round 19, §7, line 2756 (statement), line 2758 (proof), lines 2760–2762 (remarks). Read in full |
| Structure class | $S$: extensional functionals that admit a polynomial-time difference finder. **Stated relative to the semantics map** $C\mapsto[C]$; it cannot be free of codes. The lemma says every polynomial-time extensional functional is in $S$ |
| Obstruction | Not part of the lemma. **Corollary 2** (line 2766), derived, **conditional on injective one-way functions**: for every polynomial-time extensional $A$ and every polynomial-time family of base circuits $B_n$, the fraction of points $a$ with $A(B_n\oplus\delta_a)\ne A(B_n)$ is negligible. Proof (line 2768): given $y=f(a)$, the circuit $x\mapsto B_n(x)\oplus[f(x)=y]$ differs from $B_n$ exactly at $a$, and $W$ would return $a$, inverting $f$. The invariant: single-point changes of the extension, hidden by one-wayness. **Corollary 1** (line 2764), derived, **conditional on USAT being hard**: no polynomial-time extensional $A$ is sensitive, along a polynomial-time family of base circuits, to switching on each single point of a subcube of polynomial dimension. The two corollaries differ in hypothesis and in conclusion. As properties of one set of sensitive points, neither conclusion implies the other: a negligible set can contain a subcube of dimension $n/2$, and a set with no full subcube need not be negligible (derived). Whether the two conclusions, each quantified over all polynomial-time $A$ and all polynomial-time bases, imply each other was not examined (wording corrected in run 3) |
| Source of the obstruction | The project's own: analysis record, Round 19, §7, lines 2764–2770. Read in full |
| Resulting bound | No numbered bound. From the lemma and Corollary 2 together: if injective one-way functions exist, every polynomial-time extensional functional is blind to almost every single point at every polynomial-time base (record, line 2770: "continuity in measure"; derived) |
| Known upper bound | Not recorded. The lemma uses $n+2$ calls of $A$; whether fewer suffice was not examined |
| Status in the literature | The project's own. No source found in Round 20 (line 2837); the record calls it elementary and possibly folklore |
| Status in the project | **derived** (planning session, Round 19); not audited as a lemma. The audit's script `checks/audit_Z-01_splicing.py` tests it at $n=3$ (ten extensional functionals, all 65,280 ordered pairs of distinct functions, no failure, exactly $n+2=5$ calls). That is a test at one size, not a computation of the lemma. The record's own check (`round19_checks.zip`) is not in the repository. Corollaries 1 and 2: derived, each conditional on its assumption. Not machine-checked |
| Oracle test | Reading: an oracle on strings, added to the analysts and, where needed, as oracle gates to the circuits (the project's reading). Lemma: survives; the proof uses $A$ only through its values on splices. Obstruction (Corollary 2): the implication relativizes; relative to an oracle that makes satisfiability easy, its hypothesis, injective one-way functions, fails (the audit's reading, defect 6). The lemma measures nothing about hardness; hardness enters through the hypothesis |
| Natural-proofs test | Not applicable, because the structure class is a property of functionals on codes and has no truth table |
| Unique-witness test | (a) A witness here is a point of difference. Corollary 2 uses pairs that differ at exactly one point, so exactly one witness; symmetry does not force it. (b) The obstruction lives in the family of point functions $\{\delta_a\}$ at a base, not in one pair (record, §§6–7). (c) The construction is already on the one-witness subfamily: the obstruction stands there, conditionally |
| Cost-sensitivity test | The lemma: $n+2$ calls for every polynomial bound on $A$. Corollary 2: for every polynomial bound $b$, for as long as the one-way function is secure against time polynomial in $b$ (derived; not in the record). If Circuit-SAT is in P, the obstruction vanishes. Not a no-go: Circuit-SAT is extensional and computable in exponential time |
| Reach | Already about unrestricted circuits and unrestricted polynomial-time analysts. It stops where blindness must become few queries (line 2791: "open in general"). FKLS implies P $\ne$ NP, and no proof of FKLS can relativize (line 2805); FKLS for circuits is false relative to an oracle (line 2748) |
| Codes for the synthesis | Structure: extensionality (continuity in measure). Obstruction: hiding by one-wayness, conditional. Cluster: code against black box |
| Lean statement | Not blocked in principle. Round 20 named it the first library item (line 2875). A cost-free core: for every extensional $A$ and circuits $C,C'$ with $n$ inputs, if $A(C)\ne A(C')$ then $C(W)\ne C'(W)$, where $W$ is the binary search over splices; plus the count of $n+2$ calls and the size bound on splices. Needs circuits, evaluation and size; depends on L-01 |
| Unverified steps | The lemma and both corollaries: derived, not audited as such (the audit checked the proof step by step and tested $n=3$). The claim that neither corollary's conclusion implies the other: derived here. That the record's search for prior work was thorough: its terms are not recorded. The oracle-test answers: the project's and the audit's reading |
| Sources | Analysis record, `docs/reference/analysis-record.md`, Round 19 §7, lines 2730–2808, read in full; Round 20, lines 2826–2845, 2868–2880, 2915–2926, read. Version: the file at the repository's current commit. Related work named there, **not read**: Barak and others, *On the (im)possibility of obfuscating programs*, doi 10.1145/2160158.2160159 (Crossref: title, first author, 2012 match), Conjecture 5.1; Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani, *Does looking inside a circuit help?*, doi 10.4230/LIPIcs.MFCS.2017.1 (DOI content negotiation: title, first author, 2017 match), Lemma 4.2 and Theorem 4.1 |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-01-scout-1.md`; audited `ledger/2026-12-07-Z-01-auditor-1.md` (fail on defects 4 and 5); reworked `ledger/2026-12-07-Z-01-scout-2.md`; not yet re-audited |

## Notes

- **Against `STATE.md` E8.** E8 states only that the search finds a point with $n+2$
  calls. That claim needs neither polynomial time for $A$ nor the size bound on splices.
  Of the assumptions above that E8 leaves out, two bear on it: $A$ is total, and $C$,
  $C'$ have the same number of inputs. E8's "functional on circuits" can be read as
  total. The claim also needs extensionality, which E8 states, and determinism, implicit
  in "functional" (corrected in run 3). E8's status
  "computed" has no script or log in `checks/`; by `ops/PROTOCOL.md` it is derived (the
  chair's ruling says the chair corrects E8).
- **Without extensionality** (line 2761): the same search returns either a point of
  difference or two neighbouring splices that compute one function and receive
  different values. The audit's script found exactly these two outcomes for a
  non-extensional control.
- **Novelty.** Not examined in this run. The record calls the lemma elementary and close
  to the usual reduction of search to decision. The splices are the hybrids of a hybrid
  argument, one point per step. Proposed terms for a novelty run: "hybrid argument" with
  "binary search"; "search to decision" for circuit properties; "distinguisher to
  difference point"; "Rice theorem" with "witness"; "black-box hypothesis" with
  "counterexample finding".
- **Version of Barak and others.** E8 cites Conjecture 5.1 of Barak and others without
  a year; the record (line 2740) says "Barak and others 2001" (corrected in run 3). The
  identifier above is the 2012 journal version. Whether the number is
  the same in both versions was not checked.
