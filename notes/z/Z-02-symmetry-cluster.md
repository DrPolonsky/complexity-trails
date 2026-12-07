# Z-02: the symmetry cluster

Entries: `catalogue/entries/B-005-symmetric-circuits-fpc.md` (Anderson and Dawar) and
`catalogue/entries/B-006-symmetric-arithmetic-permanent.md` (Dawar and Wilsenach). Both main
sources were read in full. Nothing here is audited.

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
3. **Translation.** A gate's value depends only on where its support goes (Lemma 10 of
   Anderson–Dawar). So the circuit is evaluated by a formula whose number of variables is
   bounded by the support size: FPC (P-uniform) or $C^k_{\infty\omega}$ (non-uniform).
4. **Obstruction.** CFI pairs over base graphs of large treewidth are $\equiv^k$-equivalent
   and differ by a twist over $\mathbb Z_2$ (`STATE.md` E1). Dawar and Wilsenach add
   balance vertices, so the twist changes the number of perfect matchings by
   $\pm2^{3m+1}$.

Only step 2 uses the cost. Steps 3 and 4 are the logic bridge of B-002.

## Answers to the board's questions

| Question | B-005 (Anderson–Dawar) | B-006 (Dawar–Wilsenach) |
| --- | --- | --- |
| Lemma, number, page | Support Theorem, Thm 4, p. 535 (v1 Thm 21, p. 10); translation Lemma 12, Thm 5, p. 546; Thm 6, p. 548 | Thm 11 (p. 11), Thm 14 (p. 15, from the rank-logic paper's Thm 4.8), Thms 15, 16, Cor. 17 (p. 15) |
| Obstruction | Cited: CFI, Dawar 1998 (not read) | Thm 19 with Lemmas 20–26 (pp. 16–21), read; counts computed |
| Bound | Cor. 2, p. 547: no polynomial-size symmetric majority circuits for Hamiltonicity or 3-colourability; FPC-undefinable properties not P-uniform poly-size | Thm 18, p. 16: square symmetric, char 0, orbit $2^{o(n)}$ impossible for PERM; Thm 28, p. 22 (sketch): matrix symmetric, odd char |
| Determinant | — | Thm 10, p. 10: transpose symmetric circuits of size $O(n^4)$ in char 0; positive char a conjecture; $\mathrm{Alt}_n\times\mathrm{Alt}_n$ symmetry forces $2^{\Omega(n)}$ (later paper, Thm 5.1; sections read) |
| Oracle test | lemma survives, obstruction survives (oracle in uniformity or advice) | lemma survives for fully symmetric oracle gates (cited, p. 8), not applicable otherwise; obstruction survives |
| Natural-proofs test | not determined | not determined |
| Unique-witness test | not determined for the cited targets | the obstruction does not survive the restriction to at most one perfect matching (derived) |
| Cost-sensitivity | cost-sensitive; stated only for polynomial $s$ | cost-sensitive; tight up to the constant in the exponent (Ryser) |
| T5 | supports: with an order in the vocabulary the bound disappears (derived) | supports, does not refute: under both readings of "a given order" no proved bound survives (derived) |

## On T5

Neither source gives a symmetric bound that survives a given order. The evidence for T5 is
of two kinds.

- **Explicit in the sources.** Anderson–Dawar, p. 523: invariant polynomial-size circuits
  decide the CFI query, so symmetry costs a super-polynomial factor. The determinant paper
  (context): $\mathrm{DET}\in\mathrm{VP}$ needs size $2^{\Omega(n)}$ under
  $\mathrm{Alt}_n\times\mathrm{Alt}_n$ symmetry. Both are bounds for functions that are easy
  without symmetry.
- **Derived here.** With a linear order in the input, the obstruction (an
  $\equiv^k$-equivalent CFI pair) fails, because non-isomorphic ordered structures are
  separated with a fixed number of variables. Not sourced; the auditor should check it or
  ask for a source.

One nuance. The permanent bound is not only about the missing order. The determinant has the
same symmetry and polynomial-size square symmetric circuits (char 0). So within the
symmetric model the bound tells two functions apart. T5's refuter column is not met, but the
memo should note this.

## On T3

B-006 meets the charter's refuter column for T3 as worded: the bound stands, and its
obstruction does not survive the restriction to at most one witness. On bipartite graphs with
at most one perfect matching, the parameter is the existence of a perfect matching, which
has constant counting width (cited by the source, not read). Its obstruction does live in
the family of instances. Under the reading proposed in audit run 89 it is therefore not a
refuter. The chair rules.

## Findings on the sources (derived or computed, not audited)

1. **Anderson–Dawar, versions.** The journal text changes the support threshold from
   $2^{56/\epsilon^2}$ to $2^{96/\epsilon^2}$ and enlarges the sets $Q_i$ in the proof. The
   v1 sentence "any $\sigma$ fixing $Q_i$ fixes $\sigma_ih_i$" is not true for every
   $\sigma$. The use v1 makes of it still holds, because $\sigma_j$ fixes $S_i$ pointwise.
2. **Anderson–Dawar, Lemma 12(3)** (and v1 Lemma 29(3)) as printed does not match Theorem 5(3);
   the advice case for majority circuits rests on the running text.
3. **Dawar–Wilsenach, Theorem 14** says "bounded by $\binom nk$". Read as "$\le$" it fails
   at equality: $n=12$, $k=3$, a rigid square symmetric circuit with
   $\mathrm{ORB}=\binom{12}3$ and a gate of minimal support 3 (computed). The rank-logic
   paper's Theorem 4.8 has the strict "$<$". Theorems 15–18 are not affected.
4. **Dawar–Wilsenach, step to counting width.** For orbit $2^{o(n)}$ the source needs
   "support $k$ gives $O(k)$ variables" for $k$ growing with $n$. It takes this from the proof
   of Anderson–Dawar's Theorem 6, which is stated for constant support and proved by a
   sketch. Atserias–Dawar–Ochremiak 2019 cover orbit size up to $2^{n^{1-\epsilon}}$ only.
   This is the least supported step of B-006.
5. **§7.2 counts.** Gadget counts 4 and 2, Lemma 22, the uniform counts, Lemma 26 and the
   difference $2^{3m+1}$ all check on $K_4$, $K_{3,3}$, the prism and the Petersen graph.
   The Le Verrier recurrence checks on 30 random matrices. The script is
   `checks/Z-02_dw20_matchings.py` and its log is `checks/Z-02_dw20_matchings.log`.

## A third bridge

Not entered. The candidate is the determinant bound under $\mathrm{Alt}_n\times\mathrm{Alt}_n$
symmetry (arXiv 2107.10986v3, Theorem 5.1). It has its own support theorem (Theorem 4.11
there) and restricted bijection games. It was read only in sections, so an entry would not
meet the board's standard. Proposed as a follow-up.
