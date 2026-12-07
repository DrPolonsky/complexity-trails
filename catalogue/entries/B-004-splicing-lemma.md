# B-004: the splicing lemma (extensional analysts of circuits find differences)

**Origin.** Derived in the planning session of this project: analysis record, Round 19,
§7 (`docs/reference/analysis-record.md`, lines 2754 to 2770), and `STATE.md` E8. It is
not from a published source. Its status stays **derived**. No source was found in
Round 20 (record, line 2837: "not found; IKKMR has no such lemma"); the search terms
of that search are not recorded.

| Field | Content |
| --- | --- |
| Setting | Code against black box. The deterministic Black-Box Hypothesis (FKLS in the record): every extensional functional on circuits computable in polynomial time is computable from the size bound and queries to the function. The universal problem is Circuit-SAT: an analyst that decides it is extensional, and no query algorithm decides it (record §7, adversary argument) |
| Code class and cost | Two classes. The codes analysed: Boolean circuits $C$ with $n$ inputs and one output, cost $\lvert C\rvert$. The analysts: deterministic algorithms $A$ that take a circuit and return a string, cost the running time, polynomial in $\lvert C\rvert$. Uniform |
| Extension | Of a circuit: its function $[C]\colon\{0,1\}^n\to\{0,1\}$. Of an analyst: the functional $C\mapsto A(C)$ |
| Naturality | Extensionality: $[C]=[C']\Rightarrow A(C)=A(C')$, for circuits with the same $n$. Invariance under an equivalence relation, not under a group |
| Cost-to-structure lemma | **The splicing lemma** (record, line 2756). *Assumptions on the functional:* $A$ is defined on every circuit (total: no promise), deterministic, extensional, and computable in time polynomial in the circuit size. *Assumptions on the circuits:* $C$ and $C'$ have the same number $n$ of inputs; inputs are read as numbers $0\le x<2^n$. *Construction:* for $0\le t\le 2^n$ the splice $S_t$ computes $C'(x)$ if $x<t$ and $C(x)$ otherwise; $\lvert S_t\rvert=\lvert C\rvert+\lvert C'\rvert+O(n)$. *Conclusion:* there is $W$, computable in polynomial time, such that $A(C)\ne A(C')$ implies $C(t)\ne C'(t)$ for $t=W(C,C')$. $W$ calls $A$ $n+2$ times, on splices only. *Proof:* $[S_0]=[C]$ and $[S_{2^n}]=[C']$, so by extensionality $A$ differs at the two ends. Binary search keeps an interval $[\ell,h]$ with $A(S_\ell)\ne A(S_h)$; the midpoint differs from at least one end. After $n$ halvings $h=\ell+1$. $S_\ell$ and $S_{\ell+1}$ agree except at $x=\ell$, where they give $C(\ell)$ and $C'(\ell)$; since $A$ separates them and is extensional, $C(\ell)\ne C'(\ell)$. *Step that uses the cost bound:* the splices stay within $\lvert C\rvert+\lvert C'\rvert+O(n)$, so each call of $A$ is polynomial |
| Structure class | $S$: extensional functionals that admit a polynomial-time difference finder. Not free of codes: the class is a property of the functional relative to the map $C\mapsto[C]$. The lemma says every polynomial-time extensional functional is in $S$ |
| Obstruction | Not part of the lemma. Record, Corollary 2 (line 2766), derived, conditional: if injective one-way functions exist, then for every polynomial-time extensional $A$ and every polynomial-time family of base circuits $B_n$, the fraction of points $a$ with $A(B_n\oplus\delta_a)\ne A(B_n)$ is negligible. Proof: given $y=f(a)$, the circuit $x\mapsto B_n(x)\oplus[f(x)=y]$ differs from $B_n$ exactly at $a$, and $W$ would return $a$, inverting $f$. The invariant: single-point changes of the extension, hidden by one-wayness. Corollary 1 (line 2764) is the same under "USAT is hard" |
| Status | **derived** (planning session, Round 19); not audited. The record (line 3351, seen in a search, outside the passages this run was asked to read) says the search logic was checked on all pairs of functions of 3 variables for seven functionals, and Checkpoint 24 names `round19_checks.zip`. No script or log is in `checks/`, so the lemma is not **computed** in the sense of `ops/PROTOCOL.md`. Corollaries 1 and 2: derived, each conditional on its assumption. Not machine-checked |
| Oracle test | The lemma survives every oracle: the proof uses $A$ only through its values on splices. Corollary 2 does not: relative to a PSPACE-complete oracle, one-way functions do not exist, and Circuit-SAT (for plain circuits) is an extensional functional computable in polynomial time that separates $0$ from every $\delta_a$. The lemma measures nothing about hardness; hardness enters only through the assumption |
| Natural-proofs test | not determined. $S$ is a class of functionals on codes, not of Boolean functions, so the test does not apply as written |
| Unique-witness test | Passes by construction, in this sense: Corollary 2 uses pairs of circuits that differ at exactly one point, and the hidden point is the unique witness. The obstruction lives in the family of point functions $\{\delta_a\}$, at every simple base (record, §6 and §7) |
| Cost-sensitivity test | The lemma holds for every polynomial bound, with $n+2$ calls. Corollary 2 holds against every polynomial bound for as long as the one-way function is secure against it. If Circuit-SAT is in P, the obstruction vanishes. Not a no-go: Circuit-SAT is an extensional functional at exponential cost |
| Reach | Already about unrestricted circuits and unrestricted polynomial-time analysts. It stops where blindness must become few queries (record, line 2791: "open in general"). FKLS itself implies P $\ne$ NP and cannot relativize (record, line 2805) |
| Codes for the synthesis | Structure: extensionality (continuity in measure). Obstruction: hiding by one-wayness, conditional. Cluster: code against black box |
| Lean statement | Not blocked in principle. Round 20 named it the first item for the library (record, line 2875). A cost-free core: for every extensional $A$ and circuits $C,C'$ with $n$ inputs, if $A(C)\ne A(C')$ then $C(W)\ne C'(W)$, where $W$ is the binary search over splices; plus a count of $n+2$ calls and a size bound on splices. Needs circuits, evaluation and size; depends on L-01 |
| Sources | Analysis record (`docs/reference/analysis-record.md`), Round 19 §7, lines 2730 to 2808, read in full; Round 20, lines 2837, 2875 and 2923, read. Related work named there, **not read in this run**: Barak and others, *On the (im)possibility of obfuscating programs*, doi 10.1145/2160158.2160159 (Crossref record in `checks/project_citation_check.json` matches title, first author, 2012), Conjecture 5.1; Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani, *Does looking inside a circuit help?*, doi 10.4230/LIPIcs.MFCS.2017.1 (resolved by DOI content negotiation in this run: title, first author, 2017 match), Lemma 4.2 and Theorem 4.1 |
| Entered by, audited by | `ledger/2026-12-07-Z-01-scout-1.md`; not audited |

## Notes

- **Against `STATE.md` E8.** E8 states the lemma without three of its assumptions:
  that $A$ is computable in polynomial time, that $A$ is total (the record, line 2760:
  "The splices leave any promise"), and that $C$ and $C'$ have the same number of
  inputs. It omits the size bound on splices, which is what makes $W$ polynomial. Its
  call count, $n+2$, agrees with the proof. E8 also says "computed", for which no script
  or log is in `checks/`.
- **Without extensionality** (record, line 2761): the same search returns either a
  point of difference or two neighbouring splices that compute one function and receive
  different values. So every failure of extensionality shows on an elementary pair.
- **Novelty.** Not examined in this run. The record calls the lemma elementary and
  "close to the usual reduction of search to decision", possibly folklore (line 3351).
  The splices are the hybrids of a hybrid argument, one point per step. Proposed search
  terms for a novelty run: "hybrid argument" with "binary search"; "search to decision"
  for circuit properties; "distinguisher to difference point"; "Rice theorem" with
  "witness"; "black-box hypothesis" with "counterexample finding".
- **Version of Barak and others.** E8 and the record cite Conjecture 5.1 of "Barak and
  others 2001"; the identifier above is the 2012 journal version. Whether the number is
  the same in both versions was not checked.
