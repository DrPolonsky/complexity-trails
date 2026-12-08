# M-01. Statement sheet: Allender, Koucký 2010

Scout run of 8 Dec 2026. Status claimed: sourced, with the read depth given per item
in Section 9. Everything marked "scout's remark" is my own reading. It is unaudited.
No proofs are reproduced. Page numbers are those of the copy named "J-a" below.

## 0. Identification and versions

| Tag | Version | Identifier | Date | Opened |
| --- | --- | --- | --- | --- |
| E0 | ECCC report TR08-038, original | eccc.weizmann.ac.il/report/2008/038 | posted 4 Apr 2008; title page "April 4, 2008"; 14 pp. | yes, full text |
| C | Proc. 23rd IEEE Conference on Computational Complexity (CCC 2008), pp. 31 to 40 | doi 10.1109/CCC.2008.11 | June 2008 (conference 23 to 26 June 2008, College Park) | **no** (IEEE Xplore; no open copy found) |
| E1 | ECCC TR08-038, revision 1 | same report page | posted 2 Dec 2008; title page "August 26, 2008"; 18 pp. | yes, statements and Sections 3, 4, 6 |
| E2 | ECCC TR08-038, revision 2 | same report page | posted 26 Oct 2009; title page "October 22, 2009" | yes, statements; Sections 3, 4, 8 compared with J-a |
| J | Journal of the ACM 57(3), pp. 1 to 36 (Crossref) | doi 10.1145/1706591.1706594 | March 2010; online 29 Mar 2010 | **no** (ACM DL returned HTTP 403; Unpaywall: not open access) |
| J-a | Author copy of J on Allender's page at Rutgers, JACM layout, placeholders "Vol. V, No. N, Month 20YY", 35 pp. | people.cs.rutgers.edu/~allender/papers/amplifying.pdf | file dated 2020-06-29 on the server | yes, full text |

Copies in the shared folder `sources/pdf/`:
`Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-original.pdf` (E0),
`Allender-Koucky-2008-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev1.pdf` (E1),
`Allender-Koucky-2009-amplifying-lower-bounds-self-reducibility-ECCC-TR08-038-rev2.pdf` (E2),
`Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-authorcopy-Rutgers.pdf` (J-a).

Identifier checks. doi 10.1145/1706591.1706594 resolves (Crossref) to "Amplifying lower
bounds by means of self-reducibility", Allender and Koucký, Journal of the ACM 57(3),
2010. Title, first author and year match the citation in `EXPEDITION-2.md` Appendix D.
doi 10.1109/CCC.2008.11 resolves to the same title and authors, CCC 2008, pp. 31 to 40.
J-a says on p. 1 that a preliminary version appeared at the 23rd IEEE CCC.

Corrections. None found (one web search for erratum, corrigendum, correction). Not
checked on the ACM page, which I could not open.

Other items met, not versions: a Prague preprint "pre-127" of the Institute of
Mathematics of the Czech Academy (web-archive copy, HTTP 403; whether it is this paper is
unverified). Koucký 2009, "Circuit complexity of regular languages", Theory Comput.
Syst. 45(4), cited in J-a p. 3 footnote 1 as containing a special case (regular sets).

**Version read.** Every statement below is read in J-a, the latest open version. The
published J was not opened. J-a's abstract agrees word for word with the abstract that
Crossref holds for J. Whether J-a's body equals J is **unverified**.

**E2 against J-a.** I compared Sections 3, 4 and 8 mechanically (letters only, case
folded, layout lines removed; script outside the repository). No difference longer than
25 letters appeared other than reflowed lines. Shorter differences were not inspected.
E2 numbers all items with one counter; J-a numbers by section. Concordance:

| J-a | E2 | E1 | E0 |
| --- | --- | --- | --- |
| Def 3.1, Def 3.2 | Def 4, Def 5 | Def 1 (one definition) | unnumbered paragraph, Section 3 |
| Prop 3.3 (AND) | Prop 6 | Prop 2 | Prop 1 |
| Thm 3.8 (MAJ) | Thm 11 | Prop 7 | Prop 6 |
| Prop 3.9 (BFE) | Prop 12 | Prop 8 | Prop 7 |
| Thm 4.2 (main) | Thm 16 | Thm 12 | Thm 11 |
| Cor 4.3 | Cor 17 | Cor 13 | Cor 12 |
| Cor 4.4 | Cor 18 | Cor 14 | Cor 13 |
| Thm 5.1 | Thm 22 | Thm 18 | Thm 16 |
| Thm 7.3 (SAT) | Thm 31 | Thm 26 | Thm 20 |
| Section 8 (natural proofs) | Section 8 | Section 6 | Section 6 |

**How E0 and E1 differ from J-a in the statements of this sheet.**

- Size of a reduction. E0 and E1 count the size $s(n)$ of a pure reduction in
  **gates**. J-a counts **wires** (Def 3.1, Def 3.2; size of a circuit = number of
  wires, p. 5).
- Sizes of the self-reductions. E0: AND, $W_M$, MOD-$q$, W5-STCONN of size
  $O(n^{1-\varepsilon})$ gates; MAJ of size $O(n\log n)$ gates; BFE $O(n)$ gates, with a
  two-line layering proof and no encoding fixed. E1 keeps MAJ at $O(n\log n)$. J-a: AND,
  $W_M$, MOD-$q$, W5-STCONN, BFE of size $O(n)$ wires; MAJ of size $O(n^{1+\varepsilon})$
  wires with $O(n)$ gates; BFE with a fixed encoding and a well-formedness check.
- Main theorem. E0 Thm 11 and E1 Thm 12 assume the self-reduction for **every**
  $\varepsilon>0$ with one size bound $s(n)$, and $f\in\mathcal C$. J-a Thm 4.2 assumes
  it for every $\varepsilon\in(0,\varepsilon_0]$ with size $O(s(n))$. E0 adds: "for most
  of our arguments, $s(n)=O(n\log n)$". J-a: "$s(n)=n$ or $s(n)=n^{1+\varepsilon_0}$".
- Corollary 4.3. E0 and E1, items (2) and (3), say "wires (gates)". J-a says wires.
- Limits (Thm 5.1). E0 has two parts: $\mathsf{TC}^0$ self-reductions give $f\in\mathsf{NC}$
  and $\mathsf{TC}^0$ size $2^{n^\delta}$; polynomial-time self-reductions give $f\in\mathsf P$.
  J-a adds part (1), pure self-reductions give $\mathsf{CC}^0[q]$ size $2^{n^\delta}$, and
  Cor 5.2.
- SAT bound. E0 Thm 20 says "Dlogtime-uniform". J-a Thm 7.3 says "strongly-uniform".
- Natural proofs. The sentence on natural proofs is absent from the abstract of E0. It
  is in the abstracts of E1, E2 (PDF) and J-a. The ECCC web page shows the abstract of
  E2 without that sentence. E0 Section 6 already contains the argument of J-a Section 8,
  in shorter form, without the two-part outline and without the remark that Razborov
  and Rudich need one property useful against size $n^k$ for every $k$.

## 1. The self-reducibility property

Notation of the paper. $f:\{0,1\}^*\to\{0,1\}^*$; $f_n$ is $f$ on inputs of length $n$.
Over an alphabet $\Sigma$, symbols are coded by a fixed-length map
$\mathrm{Bin}:\Sigma\to\{0,1\}^k$, and the input size is the number $n$ of symbols, not
$kn$ (pp. 5 to 6). Size of a circuit = number of wires, that is of edges of the
multigraph (p. 5); so wires into oracle gates count. An oracle gate counts depth 1 (footnote 3,
p. 10). $\le_T^{\mathcal C}$: a **polynomial-size** circuit family of class
$\mathcal C$ with oracle gates (p. 10).

- **$\mathcal C$ self-reduction** (unnumbered, p. 11). A family of oracle circuits
  witnessing $f\le_T^{\mathcal C}f$, where on input $x$ no oracle gate receives $x$.
- **Definition 3.1** (p. 11). Let $\mathcal C$ be a class of circuits and
  $s,m:\mathbb N\to\mathbb N$ with $m(n)<n$ for all $n$. $f_n$ is *downward
  self-reducible to $f_{m(n)}$ by a $\mathcal C$ reduction of size $s(n)$* if there is
  a family $\{C_n\}_{n\ge1}$ of $\mathcal C$ oracle circuits computing $f$ such that for
  each $n$, $C_n$ queries $f$ only on inputs of size at most $m(n)$ and has at most
  $s(n)$ wires.
- **Pure self-reduction** (unnumbered, p. 11). An $\mathsf{NC}^0$ self-reduction: its
  only gates are oracle gates, bounded fan-in AND and OR gates, and unary NOT gates.
- **Definition 3.2** (p. 12). Let $s,m$ be as above and $d\ge1$ an integer. $f_n$ is
  *downward self-reducible to $f_{m(n)}$ by a pure reduction of depth $d$ and size
  $s(n)$* if there is $\{C_n\}_{n\ge1}$ such that for each $n$: $C_n$ computes $f_n$, has
  depth at most $d$, size at most $s(n)$, and consists of fan-in-2 AND and OR gates,
  unary NOT gates, and oracle gates computing $f$ on inputs of size at most $m(n)$.
- **Strongly downward self-reducible** (unnumbered, p. 12). $f$ is downward
  self-reducible to $f_{n^\varepsilon}$ by a pure reduction, for some $\varepsilon>0$.
  "$\mathcal C$ strongly downward self-reducible": the same with a $\mathcal C$
  reduction. The paper calls this essentially the notion of "strong downward
  self-reducibility" of Goldwasser, Gutfreund, Healy, Kaufman, Rothblum (STOC 2007).

Scout's remark. The strong notion fixes no size and no depth in Def 3.2 itself.
Polynomial size and constant depth come in through "pure = $\mathsf{NC}^0$ self-reduction",
that is $\le_T^{\mathsf{NC}^0}$, which is polynomial size and constant depth by p. 6 and
p. 10. The proof of Thm 5.1 (p. 24) indeed starts from a self-reduction "of depth $d$ and
size $n^k$". The amplification theorem (Section 2) needs much more than the strong
notion: a self-reduction for **every** small $\varepsilon$, of depth $O(1/\varepsilon)$
and size $O(s(n))$ with $s(n)$ near linear.

## 2. The main theorem

**Theorem 4.2** (p. 21). Let $\mathcal C$ be one of $\mathsf{AC}^0$, $\mathsf{ACC}^0$,
$\mathsf{CC}^0$, $\mathsf{TC}^0$, $\mathsf{NC}^1$ (the classes "considered above", p. 20),
and $f$ a function. Suppose

1. there are $\varepsilon_0>0$ and $s:\mathbb N\to\mathbb N$ such that for every
   $\varepsilon$ with $0<\varepsilon\le\varepsilon_0$, $f_n$ is downward self-reducible
   to $f_{n^\varepsilon}$ by a pure reduction of depth $O(1/\varepsilon)$ and size
   $O(s(n))$; and
2. $f$ has polynomial-size circuits of type $\mathcal C$.

Then for every $\varepsilon'>0$, $f$ has circuits of type $\mathcal C$ of size
$O(s(n)\,n^{\varepsilon'})$.

In order: $\exists\varepsilon_0\,\exists s\,\forall\varepsilon\in(0,\varepsilon_0]$
[self-reduction], and [$f\in\mathcal C$], imply $\forall\varepsilon'>0$ [circuits of
size $O(s(n)n^{\varepsilon'})$]. The paper does not say whether the constants in
$O(1/\varepsilon)$ and $O(s(n))$ may depend on $\varepsilon$.

- **Model.** Classes as defined on p. 6. $\mathsf{TC}^0$: polynomial size, constant
  depth, unbounded fan-in MAJ gates and unary NOT gates. $\mathsf{AC}^0$: unbounded
  fan-in AND, OR, unary NOT. $\mathsf{CC}^0[q]$: unbounded fan-in MOD-$q$ gates only.
  $\mathsf{AC}^0[q]$: AND, OR, NOT and MOD-$q$. $\mathsf{NC}^1$: fan-in-2 AND, OR, unary
  NOT, depth $O(\log n)$. Bounded fan-in gates of the pure reduction are simulated by
  constant-size $\mathcal C$ circuits (proof, p. 21).
- **Size measure.** Wires (p. 5; the proof counts wires).
- **Depth.** Remark after the proof (p. 21): if $\mathcal C$ is a class of bounded depth,
  the circuits obtained have depth $O(1/\varepsilon')$ and $O(s(n)n^{\varepsilon'})$
  wires. So the depth grows as the exponent $1+\varepsilon'$ approaches 1. Scout's
  remark, from the proof: the reduction is built with $\varepsilon=\min(\varepsilon'/k,
  \varepsilon_0)$, where $n^k+k$ bounds the wires of the given circuits; each oracle
  gate is replaced by a given circuit of some depth $d_0$. The $O(1/\varepsilon')$ thus
  hides the factors $k$ and $d_0$. For $\mathsf{NC}^1$ the paper states no depth.
- **Exponents.** In the applications $s(n)=n$, or $s(n)=n^{1+\varepsilon_0}$ for any
  $\varepsilon_0<1$ (p. 21). With $s(n)=n$ the conclusion is $O(n^{1+\varepsilon'})$
  wires for every $\varepsilon'>0$.
- **Uniformity.** The theorem is stated for the non-uniform classes (p. 6: "as
  presented, these classes are nonuniform"). All self-reductions of Section 3 are
  Dlogtime-uniform. Remark (p. 21): if BFE is in Dlogtime-uniform $\mathsf{TC}^0$, then it
  has $\mathsf{TC}^0$ circuits with $O(n^{1+\varepsilon})$ wires whose uniformity machine
  runs in time $K\log n$, for a constant $K$ the authors did not compute (they expect
  $K=4$). This uniform variant is a remark, not a numbered result.
- **Converse.** Size $O(n^{1+\varepsilon'})$ is polynomial, so the "if and only if" of
  the abstract is immediate in the other direction.

**Corollary 4.3** (p. 21). Size in wires. "Requires $\mathcal C$ circuits" is read as:
every circuit family of the class, of any constant depth, with one $\varepsilon$. This
reading is supported by p. 3 ("$\varepsilon$ does not depend on $d$") and by the
abstract ("independent of the depth $d$").

1. If for some $\varepsilon>0$, W5-STCONN requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{NC}^1$. The same with
   $\mathsf{ACC}^0$ or $\mathsf{TC}^0$ in place of $\mathsf{CC}^0$, and with BFE or
   $W_{S_5}$ in place of W5-STCONN.
2. If for some $\varepsilon>0$, MAJ requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{TC}^0$. The same with
   $\mathsf{ACC}^0$.
3. If for some $\varepsilon>0$, AND requires $\mathsf{CC}^0$ circuits with
   $\Omega(n^{1+\varepsilon})$ wires, then $\mathsf{CC}^0\ne\mathsf{ACC}^0$.

The paper adds (p. 21) that these are equivalences, by completeness: W5-STCONN for
$\mathsf{NC}^1$ under $\le_m^{\mathsf{AC}^0}$, MAJ for $\mathsf{TC}^0$ under
$\le_T^{\mathsf{NC}^0}$, AND for $\mathsf{ACC}^0$ under $\le_T^{\mathsf{CC}^0}$. The intro
(p. 3) states the BFE case with $\mathsf{TC}^0$ and says $\varepsilon$ must not depend on
the depth $d$.

**Corollary 4.4** (p. 22). Let $f$ be computable by $\mathsf{NC}^1$ circuits of depth
$d(n)$. If $f$ has no $\mathsf{TC}^0$ circuits of size $O(3^{d(n)})$, then
$\mathsf{TC}^0\ne\mathsf{NC}^1$. The same with $\mathsf{ACC}^0$ or $\mathsf{CC}^0$ in place
of $\mathsf{TC}^0$. (The proof goes through a balanced formula of size $2^{d(n)}$ and an
instance of BFE.) Scout's remark: with $d(n)=D(f_n)$ of `e2/STATE.md` this reads in our
notation; the paper's $\mathsf{NC}^1$ circuits allow NOT gates anywhere, and whether NOT
gates count toward depth is not said.

## 3. Formula evaluation, and the other problems

**The problem BFE** (pp. 8 to 9). Balanced formulas only: the formula is a complete
binary tree of depth $d$. Alphabet $\Sigma=\{0,1,\wedge,\vee,\oplus\}$. A well-formed
instance is a string $vx$ with $x\in\{0,1\}^{2^d}$ (the values at the leaves) and
$v\in\{\wedge,\vee,\oplus\}^{2^d-1}$ (the labels of the internal nodes). The labels are
listed in a fixed recursive order: for $d=2c-1$ or $d=2c$, first the top subtree of depth
$c$, then the $2^c$ subtrees below it, each in the order for its own depth. BFE is the set
of well-formed instances that evaluate to 1. Instances have length $n=2^{d+1}-1$ symbols.
$\oplus$ is included so that PARITY reduces to BFE in linear size.

- **Proposition 2.1** (p. 9; Barrington 1989, Buss 1987): $W_{S_5}$, BFE and W5-STCONN
  are complete for $\mathsf{NC}^1$ under $\le_m^{\mathsf{NC}^0}$ reductions. For BFE in
  this restricted form the paper points to the proof of Lemma 7.2 of Barrington,
  Immerman, Straubing 1990.
- **Proposition 3.9** (p. 17). For every $0<\varepsilon<1$, $\mathrm{BFE}_n$ is downward
  self-reducible to $\mathrm{BFE}_{n^\varepsilon}$ by a Dlogtime-uniform pure reduction
  of depth $O(1/\varepsilon)$ and size $O(n)$ (wires). Attributed to a remark of
  M. Szegedy.
- **What the encoding costs** (p. 9). The authors say the choice of encoding is crucial
  to some extent. Formulas given as an unsorted list of gates and edges make evaluation
  complete for $\mathsf L$. General (unbalanced) formula evaluation is in $\mathsf{NC}^1$
  (Buss 1987) and reduces to their BFE by $\le_m^{\mathsf{AC}^0}$ reductions, but the
  known reductions do not appear to be computable by linear-size $\mathsf{AC}^0$ circuits.
  They say this is one reason they do not know linear-size strong downward
  self-reductions for general formula evaluation.

**Other problems with a self-reduction** (Section 3). All are Dlogtime-uniform and pure
unless said; depth $O(1/\varepsilon)$; reduction to inputs of size $n^\varepsilon$;
$0<\varepsilon<1$.

| Problem | Item, page | Size (wires) |
| --- | --- | --- |
| $\mathrm{AND}_n$, $\mathrm{OR}_n$ | Prop 3.3, p. 12 | $O(n)$ |
| word problem $W_M$, any finite monoid $M$ | Prop 3.4, p. 13 | $O(n)$ |
| MOD-$q$ | Cor 3.5, p. 13 | $O(n)$ |
| W5-STCONN (width-5 $s$-$t$ connectivity, as a product of $5\times5$ Boolean matrices) | Prop 3.6, p. 14 | $O(n)$ |
| $\mathrm{MAJ}_n$ | Thm 3.8, p. 15 | $O(n^{1+\varepsilon})$, with $O(n)$ gates |
| BFE | Prop 3.9, p. 17 | $O(n)$ |
| $\mathrm{mIMM}_{n,d,q}$ (iterated $d\times d$ matrix product mod $q$) | Prop 3.10, p. 19 | $O(nd^2\log q)$, $O(n)$ oracle gates for $\mathrm{mIMM}_{\ell,d,q}$, $n^\varepsilon/2\le\ell\le n^\varepsilon$ |
| $\mathrm{BIMM}_{n,d}$ (Boolean) | Prop 3.10, p. 19 | $O(nd^2)$, $O(n)$ oracle gates |
| $\mathrm{IMM}_{n,d(n),n}$, $d(n)\le n$ | Lemma 3.11, p. 19 | a $\mathsf{TC}^0$ reduction (not pure) to $\mathrm{IMM}_{n^\varepsilon,d(n),n^\varepsilon}$, size $O(d(n)^2n^{3+2c_{CRR}})$, $O(n^3)$ oracle gates; $c_{CRR}$ a constant from Hesse, Allender, Barrington 2002, estimated $<10$ |

**Applications of Theorem 4.2 beyond Cor 4.3.**

- Cor 4.4 (p. 22), above.
- Remark (p. 22): if $f\in\mathsf{TC}^0$ with size $O(n^k)$ and
  $\mathsf{TC}^0=\mathsf{ACC}^0$, then for every $\varepsilon>0$, $f$ has $\mathsf{ACC}^0$
  circuits with $O(n^{k(1+\varepsilon)})$ wires.
- **Theorem 4.5** (p. 22). If $\mathsf{NL}\subseteq\mathsf{NC}^1$ then for every
  $\varepsilon>0$, $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ has $\mathsf{NC}^1$ circuits of
  size $O(n^{1+\varepsilon})$. The same with $\mathsf{CC}^0$, $\mathsf{ACC}^0$,
  $\mathsf{TC}^0$. Only an implication; the paper notes it concerns circuit size, not
  formula size.
- **Theorem 4.6** (p. 23). If $\#\mathsf L\subseteq\mathsf{TC}^0$ then
  $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$ has $\mathsf{TC}^0$ circuits of size
  $O(n^{2c_{CRR}+4})$. The same with $\mathsf{NC}^1$.
- **Theorem 4.7** (p. 23). $\mathsf{GapNC}^1\subseteq\mathsf{TC}^0$ if and only if
  $\mathrm{IMM}_{n,3,n}$ has $\mathsf{TC}^0$ circuits of size $O(n^{2c_{CRR}+3})$. The same
  with $\mathsf{NC}^1$.
- **Proposition 5.3** (p. 25). For a constant-depth class $\mathcal C$: if $f\equiv g$
  under $\le_T^{\mathcal C}$ and $f$ is $\mathcal C$ strongly downward self-reducible, so
  is $g$; the size is determined by the sizes of the reductions.

**Limits** (Section 5). **Theorem 5.1** (p. 24). Let $\delta>0$. (1) If $f$ is strongly
downward self-reducible, then $f\in\mathsf{NC}$ and $f$ has $\mathsf{CC}^0[q]$ circuits of
size $2^{n^\delta}$ for every $q\ge2$ with at least two distinct prime factors. (2) If $f$
is $\mathsf{TC}^0$ strongly downward self-reducible, then $f\in\mathsf{NC}$ and $f$ has
$\mathsf{TC}^0$ circuits of size $2^{n^\delta}$. (3) If $f$ is strongly downward
self-reducible via polynomial-time Turing reductions, then $f\in\mathsf P$. **Corollary
5.2** (p. 25): every problem in $\mathsf{NC}^1$ has $\mathsf{CC}^0[q]$ circuits of size
$2^{n^\delta}$, for every $\delta>0$ and every such $q$. The paper concludes that a
self-reduction of this kind for SAT would first need an efficient algorithm for SAT.

**Lower bounds proved in the paper** (Section 7). **Theorem 7.3** (p. 29). For every
$d\ge1$ there is $\varepsilon_d>0$ such that SAT has no strongly-uniform depth-$d$
$\mathsf{TC}^0$ circuits of size $O(n^{1+\varepsilon_d})$. The same with
$\mathsf{AC}^0[q]$ or $\mathsf{CC}^0[q]$. "Strongly uniform" (p. 28): Dlogtime-uniform,
and the $i$-th input of a gate is computable in time $\log^{O(1)}n$. The proof uses a
time-space simulation (Thm 7.1, p. 29) and van Melkebeek's time-space lower bound for
SAT (Thm 7.2, p. 29). Not obtained from self-reducibility.

Section 6 (MAX-CLIQUE, after Srinivasan) uses a related technique. I read only the
statement of Thm 6.1 (p. 26): if MAX-CLIQUE has $\mathsf{AC}^0[q]$ circuits of size
$O(n^k)$, $k>1$, then an $n^{1-\varepsilon(n)}$-approximation has $\mathsf{AC}^0[q]$
circuits of size $O(n^{1+(k-1)\varepsilon(n)})$, for $\varepsilon(n)=
\omega(\log\log n/\log n)$; the same with $\mathsf{TC}^0$, $\mathsf{NC}^1$; non-uniform.

## 4. Natural proofs

Section 8, pp. 30 to 32. Also intro p. 3, and abstract.

- The paper takes the Razborov, Rudich barrier as serious for $\mathsf{TC}^0$, because of
  the Naor, Reingold generator, and as less clear for $\mathsf{ACC}^0$ (p. 30).
- It calls it premature to argue strongly that it has found a way around. Its only
  lower bound (Section 7) rests on diagonalization and is for uniform circuits (p. 30).
- The argument offered is one of plausibility (p. 30). A proof of
  $\mathsf{NC}^1\ne\mathsf{TC}^0$ could have two parts: (1) a natural proof that BFE needs
  $\mathsf{TC}^0$ circuits of size $n^{1.5}$; (2) Corollary 4.3. The whole would not be
  natural. Strong downward self-reducibility holds for a vanishing fraction of functions;
  strictly it is not a combinatorial property, but such functions have truth tables of
  small Kolmogorov complexity (pp. 30 to 31).
- Natural proofs of bounds $n^k$ for fixed $k$ exist already: Impagliazzo, Paturi, Saks
  for BFE in depth-$d$ $\mathsf{TC}^0$; Håstad's nearly cubic formula bound (p. 31).
- The Razborov, Rudich argument needs one natural property useful against size $n^k$
  for **every** $k$. Fixed-polynomial lower bounds give only uninformative bounds against
  pseudo-random function generators (p. 31).
- An example property (p. 31): $T_n$ is the set of $f_n$ with no circuit of depth
  $\log^*n$ and size $n^2$ made of MAJ and NOT gates. The paper calls it "a trivial
  exercise" that $T$ is QuasiP-natural and useful against $\mathsf{TC}^0$ circuits of size
  $O(n^{1.5})$. No proof is given. The authors cannot show BFE $\in T$.
- Their conclusion, in one quotation (Allender, Koucký, J-a p. 30): "it is at least
  plausible that a natural proof could form the basis for a proof that
  $\mathsf{NC}^1\ne\mathsf{TC}^0$".
- Section 9 (p. 32) suggests, after Razborov 1995, trying to show that $S^1_2$ or a
  similar system cannot prove that BFE needs $\mathsf{TC}^0$ circuits of size
  $n^{1+\varepsilon}$.

## 5. Bounds the paper reports as known

| Problem | Model, basis | Size measure | Depth | Uniformity | Bound | Citation in the paper | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PARITY, hence BFE by a linear-size reduction | $\mathsf{TC}^0$ (paper's basis: MAJ, NOT) | wires | $d$ | non-uniform | $n^{1+\varepsilon_d}$, $\varepsilon_d=\Omega(1/(2.5)^d)$ | Impagliazzo, Paturi, Saks, SIAM J. Comput. 26 (1997) 693 to 707 | 3; again 28, 31 |
| PARITY | $\mathsf{AC}^0$ | size | $d$ | non-uniform | $2^{\omega(n^{1/(d-1)})}$, nearly optimal | Håstad 1988 (thesis, MIT Press) | 3 |
| $k$-clique | $\mathsf{AC}^0$ | gates | any constant | non-uniform | $\omega(n^{k/4})$, independent of depth | Rossman, STOC 2008 | 3 |
| a certain function | formulas | size | — | non-uniform | nearly cubic | Håstad, SIAM J. Comput. 27 (1998) | 3, 31 |
| SAT | logspace-uniform $\mathsf{NC}^1$ | size | $O(\log n)$ | logspace-uniform | not of size $n^{1+o(1)}$ | Fortnow, JCSS 60 (2000); van Melkebeek 2004 Thm 1.5 | 4 |
| BFE | $\mathsf{CC}^0[q]$, $q$ with two distinct primes | — | $d$ | — | no superlinear bound known | (statement of the authors) | 4 |
| explicit function | width-5 branching programs | length | — | — | nothing better than $\Omega(n^2/\log n)$ known | Nečiporuk 1966; Razborov 1991 | 32 |

Open problem stated (p. 32): prove $\Omega(n^{1+1/\sqrt d})$ for depth-$d$
$\mathsf{CC}^0[6]$ or $\mathsf{TC}^0$ circuits for an explicit function.

Scout's remark. The gap in the paper's own terms: for BFE in $\mathsf{TC}^0$ the proved
exponent is $1+\varepsilon_d$ with $\varepsilon_d\to0$ as $d$ grows; Cor 4.3 needs
$1+\varepsilon$ with $\varepsilon$ independent of $d$. The model of the Impagliazzo,
Paturi, Saks bound (MAJ gates or general threshold gates) and its exact exponent were
not checked here; the paper writes $(2.5)^d$. That belongs to M-02.

## 6. Seed check

`e2/STATE.md` N10, sentence by sentence.

1. "For a problem with a certain self-reducibility property, polynomial-size
   $\mathsf{TC}^0$ circuits exist iff $\mathsf{TC}^0$ circuits of size
   $n^{1+\varepsilon}$ exist for every $\varepsilon>0$, size counted in wires."
   **Confirmed, with qualifications** (Thm 4.2 and remark, p. 21). (a) The property is
   not bare strong downward self-reducibility. It is: for every small $\varepsilon$, a
   pure self-reduction to size $n^\varepsilon$ of depth $O(1/\varepsilon)$ and $O(n)$
   wires (BFE, AND, $W_M$, MOD-$q$, W5-STCONN), or $O(n^{1+\varepsilon_0})$ wires (MAJ,
   giving every exponent above 1). (b) The $n^{1+\varepsilon}$ circuits have depth
   $O(1/\varepsilon)$; the depth is not fixed. (c) The theorem holds for $\mathsf{AC}^0$,
   $\mathsf{ACC}^0$, $\mathsf{CC}^0$, $\mathsf{NC}^1$ as well. (d) Non-uniform.
2. "Formula evaluation has the property." **Corrected.** The problem is BFE: balanced
   formulas over $\{\wedge,\vee,\oplus\}$, leaf values given as constants, labels in a
   fixed recursive order (pp. 8 to 9; Prop 3.9, p. 17). It is not De Morgan formula
   evaluation, and not general formula evaluation. The paper says it does not know
   linear-size strong downward self-reductions for general formula evaluation (p. 9).
3. "The proved bound for it at depth $d$ is $n^{1+\varepsilon_d}$." **Confirmed as a
   citation** (p. 3). It is the Impagliazzo, Paturi, Saks bound for PARITY in depth-$d$
   $\mathsf{TC}^0$, in wires, with $\varepsilon_d=\Omega(1/(2.5)^d)$, carried to BFE by a
   trivial linear-size reduction. Not proved in this paper.
4. "A bound $n^{1+\varepsilon}$ with one $\varepsilon$ for all depths would give
   $\mathsf{TC}^0\ne\mathsf{NC}^1$." **Confirmed.** Cor 4.3(1) with BFE, p. 21; intro
   corollary p. 3. The bound is $\Omega(n^{1+\varepsilon})$ wires for every
   $\mathsf{TC}^0$ family of any constant depth. The paper notes the converse also holds
   (p. 21).
5. "The abstract says that bounds of this form are not ruled out by the natural-proofs
   framework." **Confirmed for the abstracts of J-a, J (Crossref), E1 and E2 (PDF).**
   Absent from the abstract of E0. In the full text it is a plausibility argument (see
   Section 7 below).

`e2/STATE.md` N14, last paragraph: "the self-reduction to instances of size
$n^{\varepsilon}$ is itself a nearly linear circuit with oracle gates of fan-in
$n^{\varepsilon}$ (derived)". **Consistent with the paper, not stated in it.** Prop 3.9
(p. 17) gives for BFE a pure circuit of $O(n)$ wires whose oracle gates take inputs of
size at most $n^\varepsilon$; the non-oracle gates have fan-in at most 2. Thm 3.8
(p. 15) gives $O(n^{1+\varepsilon})$ wires for MAJ. The paper counts wires into oracle
gates in the size. It says nothing on locality, nor on lower-bound methods that survive
oracle gates. The "reason" of N14 stays derived.

## 7. Abstract against full text

- "Polynomial size iff size $n^{1+\varepsilon}$ for every $\varepsilon$": the
  $n^{1+\varepsilon}$ circuits have depth $O(1/\varepsilon)$, growing as
  $\varepsilon\to0$ (p. 21).
- "BFE, which is complete for $\mathsf{NC}^1$": a balanced, specially encoded version
  with $\oplus$ gates (pp. 8 to 9).
- "Not ruled out by the Natural Proof framework": the full text calls it premature to
  argue this strongly and gives a plausibility argument; the usefulness of its example
  property is left as "a trivial exercise" (pp. 30 to 31).
- "SAT requires uniform depth $d$ ... circuits of size $n^{1+c}$": the theorem is for
  strongly-uniform circuits (p. 28, Thm 7.3, p. 29).

## 8. Not verified

- That J-a equals the published J. J was not opened. J-a's abstract matches the abstract
  that Crossref holds for J.
- The conference version C. Not opened. Its relation to E0 is not known.
- Differences between E2 and J-a shorter than 25 letters, and Sections 1, 2, 5, 6, 7, 9
  of E2 against J-a, beyond the statements listed in the concordance.
- Proofs. None was checked. In particular the "trivial exercise" on the property $T$
  (p. 31) and the Dlogtime-uniformity claims, which the paper calls routine.
- The Impagliazzo, Paturi, Saks bound as stated by the paper (model, exponent). M-02.
- Whether the Prague preprint "pre-127" is a version of this paper.
- Text extraction loses $\varepsilon$, sub- and superscripts. Every formula above was
  checked against a page image of J-a for pp. 3, 9, 11, 12, 15, 17, 19, 21 to 24 and 29.
  Pp. 13, 14, 26, 28, 30 to 32 were read from extracted text only; their symbols were
  reconstructed from context.

## 9. Read depth

| Item | Version | Depth |
| --- | --- | --- |
| Definitions 3.1, 3.2, strong notion | J-a pp. 10 to 12 | full text, page images |
| Thm 4.2, its remark, Cor 4.3, Cor 4.4 | J-a pp. 20 to 22 | full text, page images |
| BFE definition, Prop 2.1, Prop 3.9 | J-a pp. 8 to 9, 17 to 18 | full text, page images |
| Other self-reductions (Section 3) | J-a pp. 12 to 20 | statements in full; proofs skimmed |
| Thms 4.5 to 4.7, Section 5 | J-a pp. 22 to 25 | statements in full; proofs skimmed |
| Section 6 | J-a pp. 25 to 28 | statement of Thm 6.1 and Lemma 6.2 only |
| Section 7 | J-a pp. 28 to 30 | full text |
| Section 8, Section 9 | J-a pp. 30 to 33 | full text (extracted text) |
| Sections 1, 2 | J-a pp. 1 to 11 | full text |
| References | J-a pp. 33 to 35 | entries cited above only |
| E0 | Sections 2 to 6 and Thm 20 | full text of those sections |
| E1 | statements, abstract | statements only |
| E2 | statements, abstract; Sections 3, 4, 8 | statements; mechanical comparison |
