# A-04. CFI over hypercubes by dynamic programming over subcubes

Builder note, 7 Dec 2026.

**Status.**
- Two audits: `ledger/2026-12-07-A-04-auditor-1.md` (pass, defects D1 to D7) and
  `ledger/2026-12-07-A-04-auditor-2.md` (pass for $n\ge3$, defects D1 to D5).
- Everything here is **derived** unless marked otherwise.
- The defects were corrected on 7 Dec under A-07; corrected passages are marked
  **[A-07]**.
- The program, with preprocessing and bounds, is written out in
  `notes/a/A-07-choiceless-program.md`.
- Computations: `checks/A-04_hypercube_dp.py`, log `checks/A-04_hypercube_dp.log`. The
  reference implementation on the bare input is the second auditor's procedure (part 7).

**Range [A-07].** Everything below concerns $n\ge3$. For $n=2$ the uncoloured CFI graph
is 2-regular, and edge atoms cannot be told from gadget vertices without a choice (audit
2, D1).

**Outcome in one paragraph.** The first scheme one tries (the entries of Dawar, Richerby,
Rossman over subcubes, read out by labelling the cuts as Pakusa, Schalthöfer, Selman do)
stops at a precise point: a labelling of the cut of a $d$-dimensional subcube has orbit at
least $2^{2^{d-1}-1}$ (part 3.1; derived, confirmed by audit 1). A second scheme avoids labelling. It keeps
the boundary of each subcube unlabelled, but split by direction into at most $n$ blocks.
Each block is the parity torsor of a set of parallel edges, and it has two canonical
objects built from the atoms alone. Two halves of a subcube share one block, and the
contraction across the cut is an equality test. I find no step that fails. The
construction is argued in full in part 3.2, at the level of objects. The program is
written out in A-07 [A-07]. It computes the parity on $Q_3$ to $Q_7$ from coordinates,
and on $Q_2$ with the gadget partition given (computed). The second auditor's procedure
does the same on the bare input for $Q_3$ to $Q_8$. If it stands, it answers **the E1
version** of `STATE.md` Q4 (uncoloured, no $e^0e^1$ edge, input the bare graph, $n\ge3$).
The literature's version, posed for Pago's structures with the $e^0e^1$ edge (A-08, scope
paragraph), is not covered here or in A-07; it is the subject of A-10. (Scope corrected
after A-07 audit 1, D8; wording corrected after A-07 audit 2, A8.) The literature search
is issue A-08.

## 1. The problem, exactly

**Base graph.** $Q_n$: vertices $\{0,1\}^n$, edges $\{x,x+e_j\}$ of direction $j$.
$|V|=2^n$, $|E|=n2^{n-1}$, degree $n$. $\mathrm{Aut}(Q_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n$,
order $2^nn!$ (`STATE.md` E3).

**Input.** The unordered CFI graph $\mathfrak G^t$ of `STATE.md` E1 for a charge
$t:V\to\mathbb Z_2$: atoms $e^0,e^1$ per edge, and at each $v$ one gadget vertex per set
$X\subseteq E(v)$ with $|X|\equiv t(v)$. No order, no preorder, no colours. Size
$N=2^n(n+2^{n-1})$, so $\log_2N=2n+O(1)$ (E3). Following Pago 2023 (H-01 sheet §1,
audited), a gadget vertex is replaced by its neighbourhood, a set of $n$ atoms; write
$\tau_v^t$ for the set of these neighbourhoods at $v$.

**Automorphisms.** Flips $\rho_F$, $F\subseteq E$, act on atoms; $\rho_F$ maps
$\mathfrak G^t$ to $\mathfrak G^{t+\partial F}$ (E1). A cube automorphism $\pi$ lifts
canonically, $e^b\mapsto\pi(e)^b$, and maps $\mathfrak G^t$ to $\mathfrak G^{\pi t}$.
$\mathrm{Aut}(\mathfrak G^t)$ consists of the maps $\rho_F\hat\pi$ with
$\partial F=t+\pi t$. It contains $\ker\partial$ (the cycle space, order $2^{|E|-|V|+1}$)
and maps onto $\mathrm{Aut}(Q_n)$, because $t$ and $\pi t$ have the same total charge and
$Q_n$ is connected. (Sourced for the structure
$\mathrm{Aut}(\mathfrak G)\cong\mathrm{Aut}_{\mathrm{CFI}}\rtimes\mathrm{Aut}(G)$: H-01
sheet §1, from Pago 2023 Section 3. That no automorphism mixes gadget atoms with edge
atoms for $n\ge3$ follows from A-07 Lemma 1: the edge atoms are first-order definable
($\exists\forall$) in the convention of E1 [A-07]. Derived.)

**What a choiceless program may build.** A CPT program activates hereditarily finite sets
over the atoms. The set of activated objects is closed under $\mathrm{Aut}(\mathfrak G^t)$
(DRR p. 11, A-01 §1.2; Pago Prop 3, H-01 §2). The number of activated objects and the
number of steps are bounded by a polynomial in $N$. So every activated object has orbit
at most $\mathrm{poly}(N)=2^{O(n)}$. A family of $2^{O(n)}$ objects is allowed (E3). In
particular $2^n$ (subsets of directions), $3^n$ (subcubes) and $5^n$ are all polynomial
in $N$, since $N\ge 2^{2n-1}$ and $5^n\le(2N)^{\log_45}$, with $\log_45<1.17$. A family
indexed by subsets of $V$ ($2^{2^n}$ sets) is not allowed.

## 2. The scheme: index family and torsors

**Index family.** $\mathcal F$ = the subcubes of $Q_n$. A subcube $C$ is given by its
free set $D\subseteq[n]$ and the fixed values outside $D$. $|\mathcal F|=3^n$. It is
invariant under $\mathrm{Aut}(Q_n)$, and the orbit of a $d$-subcube has
$\binom nd2^{n-d}$ elements. Write $O(C)=[n]\setminus D$ and $k=|O(C)|=n-d$.
For $i\in D$ the split of $C$ along $i$ is the unordered pair of halves
$\{C_i^0,C_i^1\}$. (Other families were considered and not needed: Hamming balls and
weight layers give chains with no small cuts; all subsets of $V$ is too large.)

**Torsors** (the language of A-01 part 3, audited as a correct sketch).
- For an edge $e$: $\Lambda_e=\{e^0,e^1\}$.
- For a vertex $v$: $\Omega_v=\bigotimes_{e\ni v}\Lambda_e$. Its two points are the
  even and odd transversals of the star; the input picks $\tau^t_v$.
- For a subcube $C$ and $j\in O(C)$: $E_j(C)=\{\{x,x+e_j\}:x\in C\}$, $2^d$ parallel
  edges, and $P_{C,j}=\bigotimes_{e\in E_j(C)}\Lambda_e$. Note $E_j(C)=E_j(C+e_j)$: the
  block is shared by the two $j$-faces of the $(d+1)$-subcube $C\cup(C+e_j)$.
- The boundary of $C$ is $\delta(C)=\bigsqcup_{j\in O(C)}E_j(C)$, with $2^dk$ edges, and
  $\mathcal B_C=\bigotimes_{e\in\delta(C)}\Lambda_e=\bigotimes_{j\in O(C)}P_{C,j}$.
  **This splitting of the boundary into at most $n$ blocks, each a cube of parallel
  edges, is the property of $Q_n$ that the scheme uses.**

For $\mathbb Z_2$-torsors the canonical maps $\Lambda\otimes\Lambda\cong\mathbb Z_2$ and
the rebracketings commute, so
$\bigotimes_{v\in C}\Omega_v\cong\bigotimes_{e\in E[C]}(\Lambda_e\otimes\Lambda_e)\otimes\mathcal B_C\cong\mathcal B_C$,
and for $C=V$ the boundary is empty and $\mathcal B_V=\mathbb Z_2$. The image of the input
section in $\mathcal B_V$ is the CFI parity. The algorithm computes this image subcube by
subcube, without choosing a labelling.

## 3. Where the first scheme stops, and the scheme that works

### 3.1 First scheme: DRR entries over subcubes, read out by labelling the cuts

*Entries.* $\mu_C$ for each subcube, as the contracted product
$\{\{\mu_{C^0},\mu_{C^1}\},\{\tilde\mu_{C^0},\tilde\mu_{C^1}\}\}$ for a split, and the union
over all $i\in D$ to avoid choosing the split (the device of [PSS] Theorem 1, A-02 §2.1).
Unordered pairs suffice because the two halves are objects over different atoms. This
part works: it is the unlabelled half of the scheme of 3.2, and $\mu_V^t$ is invariant
under all flips with $\mu_V^s=\mu_V^t$ iff $|s|\equiv|t|$ (derived, by the induction of
[PSS] Lemma 5 and A-01 R1).

*Read-out.* DRR substitute edge by edge along an order on $E$ (A-01 O3). [PSS] label the
cut $(N,\{v\})$ of each step at once, by the $2^{\deg v}$ gadget vertices at $v$
(Lemma 7, A-02 §2.1 item 4). Over subcubes the cut of a split is
$L=E_i(C_i^0)$, a perfect matching of $2^{d-1}$ edges with no common vertex.

**Proposition 3.1 (derived; confirmed by audit 1).** Let $C$ be a $d$-subcube, $d\ge2$,
$i\in D$, and $L=E_i(C^0_i)$. Restriction maps $\ker\partial$ onto a subgroup of
$\mathbb Z_2^L$ that contains every even subset of $L$, and all of $\mathbb Z_2^L$ if
$d<n$. Hence every labelling of $L$ (a set with one atom of each $e\in L$) has orbit at
least $2^{2^{d-1}-1}$ under $\mathrm{Aut}(\mathfrak G^t)$.

**[A-07]** An earlier version added "and so does the family of all labellings of $L$".
That is false as an orbit statement (audit 1, D1). The family is fixed by every flip, and
its orbit is the orbit of the cut, which is polynomial. What is exponential is its
cardinality, $2^{|L|}$. The conclusion below uses only the orbit of one labelling.

*Proof.* For $x\in C^0_i$ and $m\in D\setminus\{i\}$ the 4-cycle
$x,\,x+e_i,\,x+e_i+e_m,\,x+e_m$ lies in $\ker\partial$ and meets $L$ in exactly the two
cut edges at $x$ and at $x+e_m$. $C^0_i$ is connected through the directions
$D\setminus\{i\}$, so these pairs generate all even subsets of $L$. If $d<n$, take
$m\notin D$: the 4-cycle meets $L$ in the single edge at $x$. A labelling $\lambda$ of
$L$ has flip stabiliser $\mathbb Z_2^{E\setminus L}$, so its $\ker\partial$-orbit has the
size of the image, at least $2^{|L|-1}$. $\square$

So a labelling of the cut is a polynomial object only when
$2^{d-1}-1\le c\log_2N\approx 2cn$, that is $d\le\log_2n+O(1)$. **This is where the
first scheme stops:** at the first split of a subcube of dimension about $\log_2n$, the
[PSS] labelling step has no polynomial analogue, and the DRR step needs an order on $E$.
(Proposition 3.1 excludes these two mechanisms. It does not exclude a read-out by other
means; 3.2 gives one.)

### 3.2 Second scheme: keep the boundary unlabelled, split by direction

**Edge-block points.** For each pair $(S,j)$, $S$ a $d$-subcube, $j\notin D(S)$, and each
labelling $\ell$ of $E_j(S)$, define the object $\mathrm{pt}_{S,j}(\ell)$:
- $d=0$, $E_j(S)=\{e\}$: the atom $\ell(e)$.
- $d\ge1$: $\mathrm{pt}_{S,j}(\ell)=\{x_i(\ell):i\in D(S)\}$ with
  $x_i(\ell)=\{\{a,b\},\{\bar a,\bar b\}\}$, where $a=\mathrm{pt}(\ell|_{E_j(S_i^0)})$,
  $b=\mathrm{pt}(\ell|_{E_j(S_i^1)})$ and the bar is the other point of the same block.

**Lemma A.** $\mathrm{pt}_{S,j}(\ell)=\mathrm{pt}_{S,j}(\ell')$ iff $\ell,\ell'$ differ on an
even number of edges. So each block $P_{S,j}$ has exactly two point objects. A flip acts by
$\rho_F\,\mathrm{pt}(\ell)=\mathrm{pt}(\ell+F)$, and a lifted cube automorphism maps the
points of $(S,j)$ to those of $(\pi S,\pi j)$.

*Proof.* Induction on $d$. $x_i(\ell)$ depends only on the parities of $\ell$ on the two
halves, and is unchanged when both change, so it depends only on the total parity. For
the other parity it is $\{\{a,\bar b\},\{\bar a,b\}\}$, which differs, because
$a\ne\bar a$, $b\ne\bar b$, and points of disjoint blocks are distinct (they have
disjoint nonempty atom supports). The two points have disjoint element sets. Equivariance
holds because the definition uses only set formation, membership and the cube structure,
with unordered pairs and a union over all split directions. $\square$

*Choiceless construction.* The program builds, by dimension, the 2-set of points of every
block. From the 2-sets of the halves, the split-$i$ elements are the two perfect matchings
between them: no choice. To glue the split-$i$ element with the split-$i'$ element of the
same parity, it compares them through the quarters: for $x_i$ it forms the set of 4-sets
$u\cup w$ with $\{h,h'\}\in x_i$, $u$ in the split-$i'$ element of $h$ and $w$ in the
split-$i'$ element of $h'$. This set is the set of the 8 transversals of the four
quarter blocks with the parity of $x_i$. Two split elements have the same parity iff
these sets are equal. This is a definable relation, so the two points are definable.
(Derived; the gluing is checked in every case of the script, check 3.)

**Entries.** For each subcube $C$ the entry $\nu_C$ is a set of *tuples*. A tuple is a
set $\{q_j:j\in O(C)\}$ with $q_j$ a point of $P_{C,j}$. Each $q_j$ names its direction
through its atom support, so no order on directions is used.
- Leaves: $\nu_{\{v\}}=\tau_v^t$. Here $P_{\{v\},j}=\Lambda_{\{v,v+e_j\}}$ and a tuple is
  a gadget neighbourhood.
- Split $i\in D$ with halves $C^0,C^1$. Both halves have outside set $O(C)\cup\{i\}$, and
  their $i$-blocks are the same block $L=E_i(C^0)=E_i(C^1)$, with the same two point
  objects. Define
  $$\nu_C^{(i)}=\Bigl\{\{q_j\}_{j\in O(C)}:\ \exists p\ \ \{p\}\cup\{a_j\}_j\in\nu_{C^0},\ \{p\}\cup\{b_j\}_j\in\nu_{C^1},\ q_j=a_j\cdot_i b_j\Bigr\},$$
  where $a_j\cdot_ib_j$ is the point of $P_{C,j}$ whose split-$i$ element contains the
  pair $\{a_j,b_j\}$. The same $p$ on both sides is an **equality test**: it realises
  $P_L\otimes P_L\cong\mathbb Z_2$ without a labelling.
- $\nu_C=\mathrm{TheUnique}\{\nu^{(i)}_C:i\in D\}$.
- Read-out: accept iff $\nu_V\neq\emptyset$.

**Lemma B.** Fix the reference labelling $e\mapsto e^0$, *for the proof only*, and let
$\mathrm{val}(q)\in\mathbb Z_2$ be the number of $e^1$ in any labelling of the block
that represents the point $q$ (well defined by Lemma A). Then for every subcube $C$ and
every split $i$:
$$\nu^{(i)}_C=\nu_C=\Bigl\{\{q_j\}_{j\in O(C)}:\ \textstyle\sum_j\mathrm{val}(q_j)=\sum_{v\in C}t(v)\Bigr\}.$$
So $|\nu_C|=2^{k-1}$ for $k\ge1$, and $\nu_V=\{\emptyset\}$ if $\sum_Vt=0$, $\nu_V=\emptyset$
otherwise.

*Proof.* Induction on $d$. For $d=0$ this is the definition of the gadget. Step: let
$\{p\}\cup\{a_j\}\in\nu_{C^0}$ and $\{p\}\cup\{b_j\}\in\nu_{C^1}$. By induction
$\mathrm{val}(p)+\sum_j\mathrm{val}(a_j)=\sum_{C^0}t$ and
$\mathrm{val}(p)+\sum_j\mathrm{val}(b_j)=\sum_{C^1}t$. By Lemma A,
$\mathrm{val}(a_j\cdot_ib_j)=\mathrm{val}(a_j)+\mathrm{val}(b_j)$. Adding the two equations,
$\sum_j\mathrm{val}(q_j)=\sum_Ct$. So $\nu^{(i)}_C$ lies in the right-hand side.
Conversely, for $k\ge1$, given $(q_j)$ of the right value, pick any $a_j$ in the
$C^0$-half block, let $b_j$ be the point with $a_j\cdot_ib_j=q_j$, and pick $p$ with
$\mathrm{val}(p)=\sum_{C^0}t+\sum_j\mathrm{val}(a_j)$. Then the first tuple lies in
$\nu_{C^0}$, and the second has value
$\mathrm{val}(p)+\sum_j\mathrm{val}(a_j)+\sum_j\mathrm{val}(q_j)=\sum_{C^0}t+\sum_Ct=\sum_{C^1}t$,
so it lies in $\nu_{C^1}$. For $k=0$ ($C=V$): $\nu_{C^0}=\{\{p_0\}\}$ and
$\nu_{C^1}=\{\{p_1\}\}$ with $\mathrm{val}(p_0)=\sum_{C^0}t$ and
$\mathrm{val}(p_1)=\sum_{C^1}t$. The join is $\{\emptyset\}$ iff $p_0=p_1$ iff
$\sum_Vt=0$. The right-hand side does not depend on $i$, so TheUnique succeeds. The
object does not depend on the reference labelling either: the construction never refers
to it. $\square$

**Theorem (derived; audited, pass, two audits).** For $n\ge3$ the objects above satisfy
$\nu_V\ne\emptyset$ iff $\sum_vt(v)=0$. The program that builds them is in A-07, with its
exact statement and hypotheses [A-07].

**Sizes (derived; the counts match the script exactly for $n\le7$).**
- Blocks: $n3^{n-1}$, each with 2 points, at most $2d$ split elements and $4d$ pairs.
- Entries: $3^n$. Non-leaf tuples: $\tfrac12(5^n-4^n-1)$, plus one if the input is even.
  Leaves: $2^n\cdot2^{n-1}$ neighbourhoods.
- Entries and points with their transitive closures: $O(5^n)=O(N^{1.17})$ objects.
  Measured ratio to $N$: 3.0, 4.9, 7.1, 9.3, 11.3, 13.0 for $n=2,\dots,7$.
  - **[A-07]** These counts cover only the entries, the point 2-sets and their closures
    (audit 2, D5).
  - The program also activates the preprocessing objects, the values of the iterated
    functions and the split-direction data. All active objects are counted in A-07 §5.2:
    at most $20n^25^n\le20N^2$; measured 489 to 44413 for $n=3..6$.
- Rank $O(n)=O(\log N)$, above the DRR bound $o(\log|V|/\log\log|V|)$ (A-01 §1.7).
- Stages: exactly $5n+\lceil\log_2(n-1)\rceil+15$ steps, preprocessing included (A-07 §5.1)
  [A-07].
- Work **[A-07, corrected after A-07 audit 1, D1]**.
  - The model bounds only steps and active objects (BGS §5.1, p. 17). Microsteps are
    polynomial for every PTime program (BGS §5.2, Theorem 1(2), p. 18).
  - The join examines $2n9^{n-1}$ pairs of tuples.
  - For the program text of A-07, evaluated naively as written, the total work is
    $\Theta(N^3\log N)$, dominated by the test Four in the preprocessing (A-07 §5.3).
  - The figure $O(N^{1.6})$ given earlier here was the cost of a memoizing script, not
    of the program as written. It is withdrawn.
- No counting is used: only membership, equality, pairing, comprehension, union and
  TheUnique. The preprocessing uses no choice and no counting. Its parts P1 to P3 and P7
  are first-order; P4 to P6 are iterations over several steps, not first-order (A-07 §3)
  [A-07, wording corrected after A-07 audit 1, D7].

**Orbits (derived from equivariance, which is computed).**
- $\nu_C$: flip orbit 2 for $C\ne V$, moved by $\rho_F$ iff $|F\cap\delta(C)|$ is odd
  (check 6). Fixed by $\ker\partial$. Orbit under $\mathrm{Aut}(\mathfrak G^t)$ equal to
  the orbit of $C$, $\binom nd2^{n-d}$.
- Block points: flip orbit 2. Orbit under $\mathrm{Aut}(\mathfrak G^t)$ at most
  $2n3^{n-1}$.
- **[A-07]** Entries and block points have flip orbit 2 (for $C\ne V$). Other objects
  have larger flip orbits (audit 1, D4):
  - gadget neighbourhoods: $2^n$;
  - tuples of $\nu_C$: $2^k$;
  - pairs in split elements: 4.
  
  An earlier version said "flip orbit at most 2" for all objects; that was false. Every
  flip orbit is at most $2^n\le N$, so all objects are still super-symmetric in the
  sense of Pago Def 9.

## 4. Against the lower bound (Pago 2023, H-01 gap table)

- **Hypotheses of Thm 1 / Thm 31 / Thm 67.** They need a **CFI-symmetric** program
  (Def 17, Def 19). This scheme is not one.
  - Check 7 (computed): condition (1) of Def 17 fails for every block point of even
    dimension $d\ge2$. A flip with odd intersection moves all $d$ split elements, an
    even number of components, and moves the point.
  - Derived: condition (2) then fails for every object whose transitive closure has such
    a point as an element of a pair. This holds for every entry $\nu_C$ with
    $\dim C\ge3$, and so for every object of large support when $n\ge4$. Within this
    scheme, no activated set is both CFI-symmetric and of large support, as far as I
    can tell. Not checked against the precise "necessary" clause of Def 19, which the
    source states informally.
- **Which kind of gate it uses.** Theorem 21 turns a CFI-symmetric set into an XOR
  circuit. Two kinds of node here are not XOR gates.
  - *Consensus.* A union over $d$ splits whose elements all flip together. As an XOR
    gate it would compute $d$ copies of the same parity, which is $0$ for even $d$. This
    is exactly where check 7 fails.
  - *Equality.* The join on a common cut point $p$.
  
  A symmetric XOR circuit cannot pick one split out of $d$ without breaking the
  $\mathrm{Sym}_n$ symmetry. The set union does not need to pick.
- **Gap table parameters, read informally on the object DAG.**
  - Size: $O(5^n)=\mathrm{poly}(2^n)$, inside the bound of both theorems.
  - Orbit of the whole construction under $\mathrm{Sym}_n$: 1. The full state is
    invariant, so it is not in the gap entry "polynomial orbit".
  - Children per node: at most $n$ (splits, tuple components) or $2^{k-1}$ (tuples of
    an entry). The tuples of one entry form one flip class, so after Pago's quotient by
    flips there is 1 child.
  - Parents per node **[A-07]** (audit 1, D5): on the object DAG this is not bounded by
    $n$. A point of $E_j(C)$ lies in $2^{k-1}$ tuples: $2^{k-2}$ of $\nu_C$ and
    $2^{k-2}$ of $\nu_{C+e_j}$. The bound $O(n)$ holds only after Pago's quotient by
    flips. An earlier version said "at most $n$" without that qualification.
  - So, after the quotient by flips, the DAG would meet items 1, 2 and 4 of Thm 68 if it
    were an XOR circuit (informal; not checked). As an
    XOR circuit it would then be sensitive only to unbalanced edges (Thm 68). The
    algorithm is sensitive to every edge. The two facts agree only because the DAG is
    not an XOR circuit. In my reading this is the mechanism by which the scheme lies
    outside the excluded class.
- **Thm 32 and Thm 33** (symmetric bases, Def 56) were not checked against this scheme.
- **Pago's dissertation** (RWTH Aachen, oral exam 12 July 2023, abstract and
  Definition 8.2.4 read in an extracted text).
  - **Identifier [A-07, after A-07 audit 1, D9]:** doi 10.18154/RWTH-2023-08153.
  - Resolved on 7 Dec 2026 through doi.org content negotiation: thesis "Limitations of
    choiceless computation", Benedikt Thomas Pago, RWTH Aachen University, 2023,
    contributors Grädel and Dawar.
  - Title, author, year and referees match the title page of the copy read.
  - The identifier was supplied by another run; I resolved it myself.
  
  The dissertation calls the algorithms of its Chapter 8
  "DRR-algorithms". Its abstract says these encompass all known algorithms, and that
  lifting the Chapter 9 bound "would show that no DRR-algorithm decides the CFI-query on
  unordered hypercubes". By the check above, this scheme is not CFI-symmetric. So such a
  bound would not cover it, as far as I can tell. Not verified against the full
  definitions of that chapter.

## 5. Preprocessing: what the program reads off the input

**[A-07]** This part is replaced by A-07 §3. It fixes the convention of E1 and $n\ge3$,
and gives definitions without choice and without counting, each with a proof (Lemmas 1
to 6). P1 to P3 and P7 are first-order; P4 to P6 are iterations (wording corrected after
A-07 audit 1, D7):
- (P1) edge atoms, without degrees;
- (P2) pairs, defined before gadgets;
- (P3) gadgets, through the pairs;
- (P4) directions;
- (P5) subsets of directions;
- (P6) subcubes;
- (P7) blocks and halves.

The earlier text below had three defects:
- It compared degrees ($n$ against $2^{n-1}$ or $2^{n-1}+1$). That is not first-order
  uniformly in $n$ without counting (audit 2, D2).
- In the convention of E1 it defined pairs through gadgets, and gadgets through pairs.
  That is circular (audit 1, D3; audit 2, D3).
- "No common neighbour" alone does not single out pairs.

The earlier text is kept for the record:

1. **Atoms, gadgets, pairs** (superseded).
   - In Pago's convention ($e_0e_1$ adjacent, H-01 §1): edge atoms are the vertices of
     degree $2^{n-1}+1$, and gadget vertices have degree $n$. These differ for $n\ge3$.
   - Pairs are adjacent edge atoms. Two gadget vertices lie in one gadget iff they touch
     the same $n$ pairs.
   - In the convention of E1 (no $e^0e^1$ edge): two edge atoms form a pair iff they
     have no common neighbour and touch the same two gadgets.
2. **Base graph and directions.**
   - The base graph $Q_n$ is first-order interpretable: gadgets are vertices, pairs are
     edges.
   - Directions: two edges are parallel iff they are opposite in a 4-cycle, closed
     transitively. In $Q_n$ this gives the $n$ direction classes. This is a fixed point.
3. **Subsets of directions.** The power set of the $n$ classes, $2^n$ objects, built
   in $n$ steps.
4. **Subcubes.** For each vertex and each $D$, the vertex set reachable through edges in
   $D$: $3^n$ objects.
5. **Blocks and splits.** From 4: the block $E_j(S)$, the halves of a split, and the
   block of each component of a tuple (by atom support).

**[A-07]** The program is now written out (A-07 §4). It has been run on the bare CFI
graph in two independent implementations: the second auditor's procedure and the A-07
script. They agree object by object.

## 6. Search for this construction in the literature

No source found that gives a CPT algorithm for the CFI query on unordered hypercubes, or
a dynamic programme over subcubes. Searches:
- Text search for "hypercube" and "subcube" in the extracted text of the local copies:
  Pago 2023 (arXiv 2302.05426v1); Pakusa, Schalthöfer, Selman 2016 (doi
  10.4230/LIPIcs.CSL.2016.19); Pago 2025 ESSLLI slides; Dawar, Dwivedi, Pago, Seppelt 2026 (arXiv 2611.23541); Gkantzounis
  2026 (arXiv 2611.26672); Chen, Flum, Liu 2025 (arXiv 2507.01459); Grohe, Lichter, Neuen,
  Schweitzer 2023 (arXiv 2308.11970); Blass, Gurevich, Shelah 2002 (arXiv math/0102059);
  Dawar, Grädel, Lichter 2019 (arXiv 1902.06648).
  - "hypercube" occurs only in Pago 2023 and, in another sense (hypercube sums), in
    Dawar, Dwivedi, Pago, Seppelt 2026.
  - "subcube" occurs nowhere.
- Pago's dissertation (doi 10.18154/RWTH-2023-08153; copy logic.rwth-aachen.de/pub/pago/diss.pdf, fetched 7 Dec 2026, text
  extracted): no occurrence of "subcube". The abstract states the unordered case open.
- Web searches: "Choiceless Polynomial Time CFI query hypercubes algorithm" and "CPT
  definable Cai-Fürer-Immerman hypercube base graph subcubes".
  - Results: Pago CSL 2021 (arXiv 2401.07147, abstract read): no CPT-definable preorder
    with logarithmic classes on hypercubes; "CFI on unordered hypercubes" not tackled by
    current techniques.
  - Pago arXiv 2107.03778 (abstract read, the listing says v2 is withdrawn): a CPT
    algorithm for CFI **given an XOR circuit with suitable properties as part of the
    input**; extends preorders to polylogarithmic classes; hypercubes not named.
  - Not read beyond the abstract. It should be compared with this scheme.
- Not searched: names other than these (for example "torsor", "contracted product",
  "consensus"), Google Scholar citations of Pago 2021 and 2023, and the journal version
  of PSS (TOCL 2018).

The novelty protocol of `ops/PROTOCOL.md` (three names, nearest sources) is **not**
complete. This section records searches only.

## 7. Small cases (computed)

**[A-07] What this script is (audit 1, D6).**
- `checks/A-04_hypercube_dp.py` builds its objects from cube coordinates, not from the
  input graph. In particular the block points come from atoms named by coordinates.
- So it tests the objects and Lemmas A and B. It does not test that the scheme runs on
  the bare graph.
- The **reference implementation** on the bare input $(U,R)$ is the second auditor's
  procedure, `checks/audit_A-04_impl_procedure.py` (run for $n=3..8$).
- A second input-only implementation, the program of A-07 run as a state machine
  (`checks/A-07_bgs_program.py`, $n=3..6$), agrees with it object by object.

`checks/A-04_hypercube_dp.py`: plain Python, seed fixed, run with `python3 -I`, about
40 s. Log `checks/A-04_hypercube_dp.log`. For $n=2,\dots,7$:

| $n$ | $N$ | charges tested | correct | subcubes | blocks | non-leaf tuples | $\lvert\mathrm{tc}\rvert$ of entries and point 2-sets [A-07] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 (from coordinates, gadget partition given; the bare input does not allow the preprocessing) | 16 | all 16 | 16 | 9 | 6 | 5 | 48 |
| 3 | 56 | all 256 | 256 | 27 | 27 | 31 | 273 |
| 4 | 192 | 12 random | 12 | 81 | 108 | 184 | 1365 |
| 5 | 672 | 4 random | 4 | 243 | 405 | 1050 | 6260 |
| 6 | 2432 | 2 (one even, one odd) | 2 | 729 | 1458 | 5764 | 27495 |
| 7 | 9088 | 2 (one even, one odd) | 2 | 2187 | 5103 | 30870 | 117794 |

(Tuples and $|\mathrm{tc}|$ are for the last charge tested.)

**[A-07]** The last column counts only the entries, the point 2-sets and their transitive
closures, atoms included (audit 2, D5). It omits the preprocessing objects, the
iterated values and the gluing data that the program also activates. For the count of
all active objects see A-07 §5.2 and §6.

- Gluing consistent and TheUnique a singleton at every subcube, in every run.
- Equivariance under random pairs of a flip (any $F\subseteq E$, not only automorphisms)
  and a cube automorphism holds for every entry and every block (6, 6, 6, 2, 1, 1
  pairs).
- Single-edge flips move $\nu_C$ iff the edge is in $\delta(C)$.
- Def 17 (1) fails exactly at the even dimensions $d\ge2$ (check 7).
- Lemma B holds as stated: each entry is exactly the set of all tuples of the right value,
  for every subcube of every run (check 8).
- Proposition 3.1: the 4-cycles restricted to each cut have rank $|L|$ for $d<n$ and
  $|L|-1$ for $d=n$, for $n\le4$ (check 9).

**Small cases decide nothing asymptotic** (E3). Correctness for all $n$ rests on Lemmas A
and B. The polynomial bound rests on the counts of part 3.2. The script checks
instances of both, not the statements.

## 8. Not verified

- **[A-07]** Lemmas A and B and the Theorem passed two audits. The chair rules on their
  status.
- **[A-07]** The program is written out in A-07, with its preprocessing (Lemmas 1 to 7)
  and bounds. That note is derived and not yet audited.
- That every automorphism of the unordered CFI graph over $Q_n$ preserves gadgets and
  pairs ($n\ge3$): it follows from A-07 Lemmas 1 to 3, which are derived.
- The comparison with Pago's Def 19 "necessary" clause, with Thms 32 and 33, and with the
  dissertation's Chapter 8: not done beyond the definition text.
- Pago arXiv 2107.03778: abstract only. It may contain related ideas.
- The novelty search is partial (part 6).
