# Z-02: the symmetry cluster

Entries: `catalogue/entries/B-005-symmetric-circuits-fpc.md` (Anderson and Dawar) and
`catalogue/entries/B-006-symmetric-arithmetic-permanent.md` (Dawar and Wilsenach). Both main
sources were read in full.

Audited `ledger/2026-12-07-Z-02-auditor-1.md` (pass, corrections owed). This version carries
the corrections of `ledger/2026-12-07-Z-02-scout-2.md`. T3 is read under the refuter column
of `CHARTER.md` on `main`; the worktree copy is older.

## The shape the two bridges share

Both bridges go code $\to$ support $\to$ counting logic $\to$ a pair of CFI-type structures.

1. **Cost.** The largest orbit of a gate under the symmetry group, written $s$. It is at
   most the circuit size.
2. **Support theorem.** A small orbit forces every gate to be fixed by all permutations that
   fix a small set $\mathrm{sp}(g)$.
   - Anderson–Dawar, Theorem 4: $\lvert\mathrm{sp}(g)\rvert\le\frac{33}{\epsilon}\frac{\log s}{\log n}$
     for $s\le2^{n^{1-\epsilon}}$, $\epsilon\ge2/3$, $n>2^{96/\epsilon^2}$.
   - Dawar–Wilsenach (rank-logic paper, Theorem 4.8): $s<\binom nk$ gives
     $\lvert\mathrm{sp}(g)\rvert<k$ for $k\le n/4$, $n>8$. So $s=2^{o(n)}$ gives support
     $o(n)$.
3. **Translation.** A gate's value depends only on where its support goes (Anderson–Dawar,
   Lemma 10). So the circuit is evaluated by a formula whose number of variables depends on
   the support size: FPC (P-uniform) or $C^k_{\infty\omega}$ (non-uniform). For constant
   support this is Anderson–Dawar's Theorem 6, proved by a sketch. For support growing with
   $n$, as B-006 needs, no source read proves it.
4. **Obstruction.** CFI pairs over base graphs of large treewidth are $\equiv^k$-equivalent
   and differ by a twist over $\mathbb Z_2$ (`STATE.md` E1). Dawar and Wilsenach add
   balance vertices, so the twist changes the number of perfect matchings by
   $\pm2^{3m+1}$.

Only step 2 uses the cost. Steps 3 and 4 are the logic bridge of B-002.

## Answers to the board's questions

| Question | B-005 (Anderson–Dawar) | B-006 (Dawar–Wilsenach) |
| --- | --- | --- |
| Lemma, number, page | Support Theorem, Thm 4, p. 535 (v1 Thm 21, p. 10); translation Lemma 12, Thm 5, p. 546; Thm 6, p. 548 | Thm 11 (p. 11), Thm 14 (p. 15, from the rank-logic paper's Thm 4.8, read strictly), Thms 15, 16, Cor. 17 (p. 15). Thm 16 depends on step 3 above for growing support |
| Obstruction | Cited: CFI, Dawar 1998 (not read) | Thm 19 with Lemmas 20–26 (pp. 16–21), read; counts computed and confirmed by the audit |
| Bound | Cor. 2, p. 547: no polynomial-size symmetric majority circuits for Hamiltonicity or 3-colourability; FPC-undefinable properties have no P-uniform polynomial-size symmetric circuits | Thm 18, p. 16: square symmetric, characteristic 0, orbit $2^{o(n)}$ impossible for PERM, with the caveat on step 3; Thm 28, p. 22 (sketch): matrix symmetric, odd characteristic |
| Determinant | — | Thm 10, p. 10: polynomial-size circuits in characteristic 0. They are square symmetric; the transposition claim fails for the circuit built (slip 4 below). Positive characteristic: a conjecture. $\mathrm{Alt}_n\times\mathrm{Alt}_n$ symmetry forces $2^{\Omega(n)}$ (later paper, Thm 5.1; sections read) |
| Oracle test | lemma survives, obstruction survives (oracle in uniformity or advice) | threshold part (steps 2–4): lemma survives for fully symmetric Boolean oracle gates (cited, p. 8); arithmetic part (Thm 11): not determined; non-symmetric gates: not applicable; obstruction survives |
| Natural-proofs test | not determined | not determined |
| Unique-witness test | not determined for the cited targets | the obstruction does not survive the restriction to at most one perfect matching (derived); it lives in the family of instances |
| Cost-sensitivity | cost-sensitive; stated only for polynomial $s$ | cost-sensitive; tight up to the constant in the exponent (Ryser) |
| T3 (wording on `main`) | not a refuter | neither a refuter nor a candidate refuter |
| T5 | supports, does not refute: no proved bound survives a given order. CFI query: the bound disappears; Hamiltonicity, 3-colourability: open (P/poly) | supports, does not refute: under both readings of "a given order" no proved bound survives |

## On T5

Neither source gives a symmetric bound that survives a given order. The evidence for T5 is
of two kinds.

- **Explicit in the sources.** Anderson–Dawar, p. 523: invariant polynomial-size circuits
  decide the CFI query, so symmetry costs a super-polynomial factor. The determinant paper
  (context): $\mathrm{DET}\in\mathrm{VP}$ needs size $2^{\Omega(n)}$ under
  $\mathrm{Alt}_n\times\mathrm{Alt}_n$ symmetry. Both are bounds for functions that are easy
  without symmetry.
- **Derived here.** With a linear order in the input, the CFI obstruction (an
  $\equiv^k$-equivalent pair) fails, because non-isomorphic ordered structures are separated
  with a fixed number of variables. Not sourced. This covers the CFI query only. For
  Hamiltonicity and 3-colourability, symmetric polynomial-size majority circuits on ordered
  inputs decide exactly P/poly (Anderson–Dawar Theorem 5(3); derived). Whether their bound
  survives is therefore the open question whether they lie in P/poly.

One nuance. The permanent bound is not only about the missing order. The determinant has the
same symmetry, yet only it has polynomial-size square symmetric circuits (characteristic 0).
So within the symmetric model the bound tells two functions apart. T5's refuter column is not
met, but the memo should note this.

## On T3

The refuter column of T3 on `main` reads: a bound that stands and whose obstruction is an
invariant of one instance or one solution set, not of the family of instances. Failing the
unique-witness test does not refute.

B-006 fails the unique-witness test. On bipartite graphs with at most one perfect matching,
the parameter is the existence of a perfect matching, which has constant counting width
(cited by the source, not read). But its obstruction is a twist that separates an
$\equiv^k$-equivalent pair, which is an invariant of the family of instances. So **B-006 is
neither a refuter nor a candidate refuter of T3**. B-005's cited obstruction is of the same
kind; it is not a refuter either.

## Slips in the published texts (all four confirmed by the audit)

Each is recorded neutrally, with the computation or reading that shows it.

1. **Anderson–Dawar, Lemma 12(3) and Theorem 5(3)** (journal p. 546; v1 p. 19).
   - Lemma 12(3) as printed is about P-uniform standard-basis circuits and
     $\mathrm{FP}+\Upsilon$.
   - Theorem 5(3) is about non-uniform majority circuits and $\mathrm{FPC}+\Upsilon$.
   - The case Theorem 5(3) needs is stated only in the paragraph before the lemma.
   - Evidence: the text and the page image, confirmed in the audit, (3).
2. **Anderson–Dawar, Definition 5 and Proposition 1** (pp. 528, 537).
   - A six-gate circuit that is rigid in the printed sense has two automorphisms induced by
     the identity (computed: `checks/audit_Z-02_independent.py`, Part D).
   - The proofs use v1 Definition 8 (equal label, output marking and children), which the
     entry adopts.
3. **Dawar–Wilsenach, Theorem 14** (v3 p. 15).
   - "Bounded by $\binom nk$", read as "$\le$", fails at equality.
   - Witnesses: $n=12$, $k=3$ (`checks/Z-02_dw20_matchings.py`, Part B). The audit adds
     $n=9$, $k=1$ (`checks/audit_Z-02_independent.py`, Part B).
   - The cited source's arXiv text has "$<$". Theorems 15–18 are unaffected.
4. **Dawar–Wilsenach, Theorem 10** (v3 pp. 10–11).
   - The circuit built is square symmetric. The transposition does not extend to an
     automorphism for $n\ge3$ (computed: `checks/audit_Z-02_independent.py`, Part C2).
   - The uses in B-006 need only square symmetry.

A fifth point is a version difference, not a slip in the journal text. Anderson–Dawar v1
says that any $\sigma$ fixing $Q_i$ fixes $\sigma_ih_i$. That is not true for every $\sigma$.
The use made of it holds, and the journal rewrites the step (derived; the audit checked it by
hand).

## Other findings (derived or computed)

- **The weakest step of B-006** is step 3 for growing support. Anderson–Dawar state the
  translation only for constant support, by a sketch. Atserias–Dawar–Ochremiak 2019, Thm 1,
  is stated for circuit size up to $2^{n^{1-\epsilon}}$; Dawar–Wilsenach (p. 14) say its
  proof extends to orbit size. Even so it does not reach all orbit sizes $2^{o(n)}$.
- **§7.2 counts.** Gadget counts 4 and 2, Lemma 22, the uniform counts, Lemma 26 and the
  difference $2^{3m+1}$ all check on $K_4$, $K_{3,3}$, the prism and the Petersen graph
  (`checks/Z-02_dw20_matchings.py`). The audit adds the cube $Q_3$ by independent code.

## A third bridge

Not entered. The candidate is the determinant bound under $\mathrm{Alt}_n\times\mathrm{Alt}_n$
symmetry (arXiv 2107.10986v3, Theorem 5.1). It has its own support theorem (Theorem 4.11
there) and restricted bijection games. It was read only in sections, so an entry would not
meet the board's standard. Proposed as a follow-up.
