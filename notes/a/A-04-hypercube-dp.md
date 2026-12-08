# A-04. CFI over hypercubes by dynamic programming over subcubes

Builder note, 7 Dec 2026.

**Status** (set to the third ruling, `ledger/2026-12-07-A-07-chair-3.md`).
- **The Theorem of part 3.2 is proved**, with the lemmas it rests on: the definition of
  points with Lemma A (one recursion), Lemma F, the facts (Q), (Q'), (sp), Lemma G (the
  gluing), Proposition C and Lemma B. They are written out in part 3.2.
- Audits of this note before the revision: `ledger/2026-12-07-A-04-auditor-1.md` (pass,
  defects D1 to D7) and `ledger/2026-12-07-A-04-auditor-2.md` (pass for $n\ge3$, defects
  D1 to D5).
- Rulings: `-chair-1.md` ruled the Theorem proved; `-chair-2.md` suspended "proved" for
  the missing written proof of the gluing lemma; `-chair-3.md` restored it, and its
  correction of 7 Dec, 23:20 corrected its statement of the audit record.

**Audit record** of the scheme, the program and the Theorem (corrected after the third
referee audit, E1, and the chair's correction of 23:20 in
`ledger/2026-12-07-A-07-chair-3.md`). The revision after A-12 is
`ledger/2026-12-07-A-04-builder-2.md`.

Verdicts:
- A-04 audits 1 and 2: pass, with defects;
- A-07 audit 1: fail, on the work bound; A-07 audits 2 and 3: pass, with defects;
- the blind referee A-12 (`ledger/2026-12-07-A-12-auditor-1.md`): pass, minor revision;
- its second audit, of the revision (`ledger/2026-12-07-A-12-auditor-2.md`): pass,
  accept;
- its third audit, of the editorial run (`ledger/2026-12-07-A-12-auditor-3.md`): fail, on
  the statement of this record only.

Defects found and closed, with the audit that found each. They are compiled from the change
logs: A-04 §3.1, §3.2, §5, §9 and §10; A-07 §9 to §13.
- Inside the proof of the Theorem, or in the program:
  - the first preprocessing defined pairs through gadgets and gadgets through pairs
    (circular), and compared degrees, which is not first-order without counting (A-04
    audit 1, D3; A-04 audit 2, D2, D3);
  - the range $n=2$ had to be excluded (A-04 audit 2, D1);
  - the consistency of the actions (no clashing updates) was not proved (A-07 audit 1,
    D2);
  - Lemma 6 had no written proof (A-07 audit 1, D3);
  - the definition of a PTime program was misstated (A-07 audit 1, D5);
  - Lemmas 7 and 8 cited each other (A-07 audit 2, A1);
  - TheUnique was said to be applied only to singletons, but one discarded subterm of Cls
    is TheUnique of $\emptyset$ (A-07 audit 2, A2);
  - the initial value of the mode was not stated (A-07 audit 2, A3);
  - one direction of the stability equivalence in M9 was missing, and the mode constants
    were not fixed (A-07 audit 3, B3, B5);
  - the gluing lemma had no written proof (A-12, D1);
  - face independence was used and never stated, and one clause of Lemma A was missing
    (A-12, D2, D3);
  - the program text had no closing marks; under its other reading M13a clashes (A-12,
    D6).
- Outside the Theorem:
  - a false bound on the work (A-07 audit 1, D1);
  - false orbit statements (A-04 audit 1, D1, D4; the super-symmetry sentence of "Orbits",
    corrected after A-12 from H-06);
  - size counts that covered only part of the active objects (A-04 audit 2, D5).
- Records, wording and citations: the remaining items of the logs (A-07 audit 1, D4,
  D6–D9; audit 2, A4–A8; audit 3, B1, B2, B4; A-12, D4, D5, D7, D8; second referee audit,
  N1–N6; third, E1, E2).

All are closed. Counted from this list, the defects inside the proof came from six audits
(A-04 audits 1 and 2, A-07 audits 1 to 3, and A-12), and statements outside the Theorem
other than the work bound were also corrected (orbits, counts). The ruling's sentence says
five audits and one error outside the Theorem. Both differences are flagged for the chair
in `ledger/2026-12-07-A-04-builder-4.md`. In the words of the chair's correction: "several
defects were found across five audits, one of them an error outside the theorem and the
rest gaps or omissions inside its proof; all are closed; the last audit found nothing used
without a written proof."

- Everything outside the lemmas named above is **derived** unless marked otherwise.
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
version** of `STATE.md` Q4 (uncoloured, no $e^0e^1$ edge, input the bare graph, $n\ge3$),
as a promise result: structures outside that class are not covered (A-12, D7).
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

**[Revised after A-12.]** This part, from "Blocks and labellings" to the end of
"Proposition C", replaces the earlier "Edge-block points", "Lemma A" and "Choiceless
construction". It writes out the gluing lemma (A-12, D1), the independence of the face
(D2), the clause of Lemma A on different directions (D3), and the definition of points
with Lemma A as one recursion (D4). No statement of the earlier text is weakened. Lemma A
is strengthened: (A2), (A3) and "the two points have no common element" in (A1) are new
clauses, all proved below (N2 of the second referee audit). Order of
proof: everything here is proved from the cube structure alone. Nothing here cites A-07.
A-07 cites this part (Fact S, Lemma 8).

**Blocks and labellings.**
- A *block* is $\beta=E_j(S)$, with $S$ a subcube and $j\notin D(S)$. Its dimension is
  $d=|D(S)|$, and $|\beta|=2^d$.
- Each edge of $\beta$ has exactly one end in $S$: its two ends differ in coordinate $j$,
  which is fixed on $S$. So for subcubes $T\subseteq S$ the map $T\mapsto E_j(T)$ is
  injective: $T$ is the set of the ends in $S$ of the edges of $E_j(T)$.
- For $i\in D(S)$ and $c\in\{0,1\}$ write $S^c_i=\{x\in S:x_i=c\}$ and
  $\beta^c_i=E_j(S^c_i)$. These are the two *half blocks* along $i$. They have dimension
  $d-1$, and $\beta=\beta^0_i\sqcup\beta^1_i$.
- A *labelling* $\ell$ of $\beta$ picks one atom $\ell(e)\in\{e^0,e^1\}$ for each edge.
  For the proofs only, $\mathrm{par}(\ell)\in\mathbb Z_2$ is the number of edges with
  $\ell(e)=e^1$, mod 2. Two labellings differ on an even number of edges iff they have the
  same par. $\ell+F$ is $\ell$ changed on the edges of $F\cap\beta$.
- The *support* $\mathrm{supp}(y)$ of an object $y$ is the set of edges $e$ such that $e^0$
  or $e^1$ is $y$ or lies in $\mathrm{TC}(y)$. The support of a set is the union of the
  supports of its elements.

**Definition of the points, and Lemma A: one recursion on $d$** (D4). For
$d=0,1,2,\dots$ in turn, we first define $\mathrm{pt}_{S,j}(\ell)$ for every block
$E_j(S)$ of dimension $d$ and every labelling. Then we prove the statement A($d$) of
Lemma A for these blocks. The definition at dimension $d\ge1$ uses A($d-1$). The proof of
A($d$) uses the definition at dimensions $\le d$ and A($d-1$) only. So the definition and
the lemma are one induction on $d$, with base $d=0$.

*Definition at dimension $d$.*
- $d=0$, $\beta=\{e\}$: $\mathrm{pt}_{S,j}(\ell)=\ell(e)$, an atom.
- $d\ge1$. For $i\in D(S)$ let $a=\mathrm{pt}_{S^0_i,j}(\ell|_{\beta^0_i})$ and
  $b=\mathrm{pt}_{S^1_i,j}(\ell|_{\beta^1_i})$. By A($d-1$), (A1), each half block has
  exactly two points. Let $\bar a$ and $\bar b$ be the other point of the same half block.
  Set
  $$x_i(\ell)=\bigl\{\{a,b\},\{\bar a,\bar b\}\bigr\},\qquad\mathrm{pt}_{S,j}(\ell)=\{x_i(\ell):i\in D(S)\}.$$
- $x_i(\ell)$ is the *split element along $i$*. Write
  $\mathrm{Pt}(S,j)=\{\mathrm{pt}_{S,j}(\ell):\ell\}$ and
  $\mathrm{Sp}(S,j,i)=\{x_i(\ell):\ell\}$.

**Lemma A.** Let $\beta=E_j(S)$ have dimension $d$.
- (A1) $\mathrm{pt}_{S,j}(\ell)=\mathrm{pt}_{S,j}(\ell')$ iff
  $\mathrm{par}(\ell)=\mathrm{par}(\ell')$, that is, iff $\ell,\ell'$ differ on an even
  number of edges. So each block has exactly two points. For $d\ge1$ the two points have
  no common element.
- (A2) Every point of $\beta$ has support $\beta$. For $d=0$ a point is an atom. For
  $d\ge1$ it is a nonempty set.
- (A3) Let $d\ge1$.
  - For each $i\in D(S)$: $x_i(\ell)=x_i(\ell')$ iff $\mathrm{par}(\ell)=\mathrm{par}(\ell')$.
    So $|\mathrm{Sp}(S,j,i)|=2$.
  - Each pair in $x_i(\ell)$ is a 2-set with one point of $\beta^0_i$ and one of
    $\beta^1_i$.
  - For $i\ne i'$ in $D(S)$ and all $\ell,\ell'$: $x_i(\ell)\ne x_{i'}(\ell')$.
- (A4) A flip acts by $\rho_F\,\mathrm{pt}_{S,j}(\ell)=\mathrm{pt}_{S,j}(\ell+F)$ and
  $\rho_F\,x_i(\ell)=x_i(\ell+F)$. A lifted cube automorphism maps the points of $(S,j)$
  to those of $(\pi S,\pi j)$.

For the proofs only, set $\mathrm{val}(\mathrm{pt}_{S,j}(\ell))=\mathrm{par}(\ell)$ and
$\mathrm{val}(x_i(\ell))=\mathrm{par}(\ell)$. These are well defined by (A1) and (A3).
For $d=0$, $\mathrm{val}(e^b)=b$.

*Proof of A($d$).*
- **Base, $d=0$.** $\beta=\{e\}$. The two labellings give the atoms $e^0\ne e^1$, of par
  0 and 1. So (A1) holds. (A2): $\mathrm{supp}(e^b)=\{e\}=\beta$. (A3) is empty. (A4) is
  the definition of $\rho_F$ and $\hat\pi$ on atoms.
- **Step, $d\ge1$, assuming A($d-1$).** Fix $i\in D(S)$ and write $\ell_c=\ell|_{\beta^c_i}$.
  Then $\mathrm{par}(\ell)=\mathrm{par}(\ell_0)+\mathrm{par}(\ell_1)$. By A($d-1$), (A1),
  $\mathrm{Pt}(S^0_i,j)=\{a_0,a_1\}$ and $\mathrm{Pt}(S^1_i,j)=\{b_0,b_1\}$, with
  $\mathrm{val}(a_r)=\mathrm{val}(b_r)=r$. Moreover $a=a_{\mathrm{par}(\ell_0)}$ and
  $b=b_{\mathrm{par}(\ell_1)}$.
  1. *The four points $a_0,a_1,b_0,b_1$ are pairwise distinct.* $a_0\ne a_1$ and
     $b_0\ne b_1$ by A($d-1$), (A1). $a_r\ne b_s$, because their supports are $\beta^0_i$
     and $\beta^1_i$ (A($d-1$), (A2)), and these are disjoint and nonempty.
  2. *$x_i(\ell)$ depends only on $\mathrm{par}(\ell)$.* With $p_c=\mathrm{par}(\ell_c)$,
     $x_i(\ell)=\{\{a_{p_0},b_{p_1}\},\{a_{1+p_0},b_{1+p_1}\}\}$. Changing both $p_0$ and
     $p_1$ exchanges the two pairs and leaves the set unchanged. So
     $x_i(\ell)=M^i_{\mathrm{par}(\ell)}$, where
     $M^i_\sigma=\{\{a_r,b_{r+\sigma}\}:r\in\mathbb Z_2\}$.
  3. *$M^i_0\ne M^i_1$.* $\{a_0,b_0\}\in M^i_0$. The pairs of $M^i_1$ are $\{a_0,b_1\}$ and
     $\{a_1,b_0\}$. By item 1 neither equals $\{a_0,b_0\}$. With item 2 this proves the
     first clause of (A3). By item 1 each pair $\{a_r,b_s\}$ is a 2-set with one point in
     each half block: the second clause.
  4. *Different directions* (the clause that the earlier text omitted; A-12, D3). Let
     $d\ge2$, $i\ne i'$, and suppose $x_i(\ell)=x_{i'}(\ell')$. Take a pair $\{a,b\}$ of
     $x_i(\ell)$ with $a\in\mathrm{Pt}(S^0_i,j)$. It is a pair of $x_{i'}(\ell')$. By item 3
     for $i'$, $\mathrm{supp}(a)=\beta^0_i$ is $\beta^0_{i'}$ or $\beta^1_{i'}$. By
     injectivity of $T\mapsto E_j(T)$, $S^0_i\in\{S^0_{i'},S^1_{i'}\}$. That is false:
     $i'\in D(S^0_i)$, so $S^0_i$ has vertices with both values of the coordinate $i'$.
     Hence $x_i(\ell)\ne x_{i'}(\ell')$. This uses (A2) at dimension $d-1$, proved in this
     induction. It does not use A-07 Fact S.
  5. *(A1).* If $\mathrm{par}(\ell)=\mathrm{par}(\ell')$, then $x_i(\ell)=x_i(\ell')$ for
     every $i$ (item 2), so the points are equal. If not, then $x_i(\ell)\ne x_i(\ell')$
     (item 3) and $x_i(\ell)\ne x_{i'}(\ell')$ for $i\ne i'$ (item 4). So the two points
     have no common element. Both are nonempty, since $D(S)\ne\emptyset$; so they differ.
     Labellings of both parities exist, so there are exactly two points.
  6. *(A2).* $\mathrm{supp}(x_i(\ell))=\mathrm{supp}(a_0)\cup\mathrm{supp}(a_1)\cup\mathrm{supp}(b_0)\cup\mathrm{supp}(b_1)=\beta^0_i\cup\beta^1_i=\beta$.
     So every point has support $\beta$.
  7. *(A4).* $\rho_F$ maps $e^b$ to $e^{b+[e\in F]}$ and commutes with set formation. By
     A($d-1$), (A4), $\rho_Fa=\mathrm{pt}(\ell_0+F)$, and $\rho_F$ is a bijection that maps
     the 2-set $\mathrm{Pt}(S^0_i,j)$ into itself. So $\rho_F\bar a$ is the other point of
     $\rho_Fa$. The same holds for $b$. So $\rho_Fx_i(\ell)=x_i(\ell+F)$, and the claim for
     the point follows. A lifted cube automorphism maps $S$ to $\pi S$, the unordered
     pair of halves of $S$ along $i$ to the pair of halves of $\pi S$ along $\pi(i)$, and
     $E_j(T)$ to $E_{\pi j}(\pi T)$. Since $x_i$ is symmetric in the two halves, the same
     induction applies. $\square$

**Lemma F (independence of the face; A-12, D2).** Let $\beta=E_j(S)$ and $S'=S+e_j$, the
other $j$-face of the subcube $S\cup(S+e_j)$. Then $E_j(S')=\beta$, and for every
labelling $\ell$ of $\beta$ and every $i\in D(S)$:
$$\mathrm{pt}_{S',j}(\ell)=\mathrm{pt}_{S,j}(\ell),\qquad x_i(\ell)\text{ computed from }S'=x_i(\ell)\text{ computed from }S.$$
So the points, the split elements and the half blocks depend on the block $\beta$ (a set
of edges) alone. From here on we write $\mathrm{Pt}(\beta)$, $\mathrm{Sp}(\beta,i)$ and
$\mathrm{Sp}(\beta)=\bigcup_{i\in D(S)}\mathrm{Sp}(\beta,i)$.

*Proof.* Induction on $d$. $E_j(S')=\{\{x+e_j,x\}:x\in S\}=\beta$.
- $d=0$: both points are $\ell(e)$.
- $d\ge1$: $D(S')=D(S)$, since $S'$ differs from $S$ only in the fixed coordinate $j$. For
  $i\in D(S)$, $S'^c_i=S^c_i+e_j$, because adding $e_j$ does not change the coordinate
  $i\ne j$. So $E_j(S'^c_i)=E_j(S^c_i)$: the half blocks are the same. By induction their
  points are the same functions of the labelling. So their 2-sets and "the other point"
  are the same, and the definition gives the same $x_i(\ell)$ and the same point.
  $\square$

Where it is used: "Entries" below (the two halves of a split share the block
$L=E_i(C^0)=E_i(C^1)$ with the same two points); the proof of Lemma B (the same $p$ on
both sides); the statement of Proposition C, which writes $\mathrm{Pt}(\beta)$ and
$\mathrm{Sp}(\beta,i)$ without a face (cited after the second referee audit, N4); A-07 §4,
Notation ($\mathrm{Pt}(\beta)$ through a face $S$). The gluing below
does not need it, because the quarter subcubes reached in the two orders are the same
subcube (item (Q) below).

**Quarter sets.** Let $\beta=E_j(S)$ have dimension $d\ge2$ and let $m\ne m'$ in $D(S)$.
For $c,c'\in\{0,1\}$:
- the half blocks along $m$ are $\beta^c_m=E_j(S^c_m)$, of dimension $d-1\ge1$; and
  $m'\in D(S^c_m)=D(S)\setminus\{m\}$;
- the *quarter blocks* are $\beta^{cc'}=E_j(S^{cc'})$, with
  $S^{cc'}=\{x\in S:x_m=c,\ x_{m'}=c'\}$, of dimension $d-2\ge0$.

Three facts.
- (Q) The half blocks of $\beta^c_m$ along $m'$ are $\beta^{c0}$ and $\beta^{c1}$. The half
  blocks of $\beta^{c'}_{m'}$ along $m$ are $\beta^{0c'}$ and $\beta^{1c'}$. Indeed
  $(S^c_m)^{c'}_{m'}=S^{cc'}=(S^{c'}_{m'})^c_m$ as sets of vertices. So the two orders
  reach the same four subcubes, hence the same four blocks with the same points.
- (Q') The four quarter blocks are pairwise disjoint and nonempty. Points of different
  quarter blocks are distinct by (A2), and the two points of one quarter block are
  distinct by (A1). So the eight points are pairwise distinct, and each point determines
  its quarter block as its support (by (A2)).
- (sp) Let $h$ be a point of $\beta^c_m$. By (A3) at dimension $d-1$, exactly one element
  of $h$ lies in $\mathrm{Sp}(\beta^c_m,m')$: if $h=\mathrm{pt}(\lambda)$, it is
  $x_{m'}(\lambda)$, and the other elements lie in $\mathrm{Sp}(\beta^c_m,i)$, $i\ne m'$,
  which are disjoint from it. Call it $\mathrm{sp}(h,m')$. (In A-07 it is
  $\mathrm{TheUnique}\{Y\in h:\mathrm{sd}(Y)=m'\}$.)

For $X\in\mathrm{Sp}(\beta,m)$ the *quarter set along $m'$* is
$$\mathrm Q(X,m')=\bigl\{u\cup w:\ \{h,h'\}\in X,\ u\in\mathrm{sp}(h,m'),\ w\in\mathrm{sp}(h',m')\bigr\}.$$
It is symmetric in $h$ and $h'$, since $u\cup w=w\cup u$. So no order of a pair is used.
The *transversals of value $\sigma$* are
$$T_\sigma=\Bigl\{\{q_{00},q_{01},q_{10},q_{11}\}:\ q_{cc'}\in\mathrm{Pt}(\beta^{cc'}),\ \textstyle\sum_{c,c'}\mathrm{val}(q_{cc'})=\sigma\Bigr\}.$$

**Lemma G (quarter-set gluing; written out after A-12, D1).** Let $\beta=E_j(S)$ be a
block of dimension $d$.
- (G1) Let $d\ge2$, $m\ne m'$ in $D(S)$, and $X\in\mathrm{Sp}(\beta,m)$. Then
  $\mathrm Q(X,m')=T_{\mathrm{val}(X)}$. Every element of it is a 4-set, and $|T_0|=|T_1|=8$.
- (G2) Let $d\ge2$, $m\ne m'$, $X\in\mathrm{Sp}(\beta,m)$ and $Y\in\mathrm{Sp}(\beta,m')$.
  Then $\mathrm Q(X,m')=\mathrm Q(Y,m)$ iff $\mathrm{val}(X)=\mathrm{val}(Y)$.
- (G3) Let $d\ge1$. For $X\in\mathrm{Sp}(\beta)$ let $\mathrm{dir}(X)$ be the $i$ with
  $X\in\mathrm{Sp}(\beta,i)$; it is unique by (A3). Let $X\approx Y$ iff $X=Y$, or
  $\mathrm{dir}(X)\ne\mathrm{dir}(Y)$ and $\mathrm Q(X,\mathrm{dir}(Y))=\mathrm Q(Y,\mathrm{dir}(X))$.
  Then for $X,Y\in\mathrm{Sp}(\beta)$, $X\approx Y$ iff $\mathrm{val}(X)=\mathrm{val}(Y)$.
  So the class
  $$\mathrm{Cls}(\beta,X)=\{Y\in\mathrm{Sp}(\beta):Y\approx X\}$$
  is the point of $\beta$ of value $\mathrm{val}(X)$, and
  $\mathrm{Pt}(\beta)=\{\mathrm{Cls}(\beta,X):X\in\mathrm{Sp}(\beta)\}$. The points
  obtained from different split directions agree.

*Hypotheses.* (G1) and (G2) need $d\ge2$, because only then are there two directions.
Nothing else is assumed: any $n\ge d+1$, any block, any charge (the charge does not
enter). The parity of $d$ plays no role. For $d=2$ the quarter blocks are single edges,
the quarter points are atoms, and $u\cup w$ is a 4-set of atoms. For $d\ge3$ the quarter
points are sets. The proof below covers both at once.

*Proof.*
- **Two descriptions.** (i) Let $h$ be a point of $\beta^c_m$. Then $\mathrm{sp}(h,m')$ is
  the set of the two pairs $\{q_0,q_1\}$ with $q_{c'}\in\mathrm{Pt}(\beta^{cc'})$ and
  $\mathrm{val}(q_0)+\mathrm{val}(q_1)=\mathrm{val}(h)$. Indeed, write $h=\mathrm{pt}(\lambda)$
  with $\mathrm{par}(\lambda)=\mathrm{val}(h)$. By (Q) the halves of $\beta^c_m$ along $m'$
  are $\beta^{c0},\beta^{c1}$. By items 2 and 3 of the proof of Lemma A (at dimension
  $d-1$), $\mathrm{sp}(h,m')=x_{m'}(\lambda)=M^{m'}_{\mathrm{par}(\lambda)}$, the set of
  the two pairs of points of $\beta^{c0}$ and $\beta^{c1}$ whose values add to
  $\mathrm{par}(\lambda)$. There are exactly two such pairs: $q_0$ can be either point,
  and $q_1$ is then determined. (ii) In the same way, $X\in\mathrm{Sp}(\beta,m)$ of value
  $\sigma$ is $M^m_\sigma$: the set of the two pairs $\{h,h'\}$ with
  $h\in\mathrm{Pt}(\beta^0_m)$, $h'\in\mathrm{Pt}(\beta^1_m)$ and
  $\mathrm{val}(h)+\mathrm{val}(h')=\sigma$.
- **(G1), inclusion $\subseteq$.** Let $\sigma=\mathrm{val}(X)$. Take $\{h,h'\}\in X$, with
  $h$ in $\beta^0_m$ and $h'$ in $\beta^1_m$ ((A3), second clause), and
  $u\in\mathrm{sp}(h,m')$, $w\in\mathrm{sp}(h',m')$. By (i), $u=\{q_{00},q_{01}\}$ with
  values adding to $\mathrm{val}(h)$, and $w=\{q_{10},q_{11}\}$ with values adding to
  $\mathrm{val}(h')$, where $q_{cc'}\in\mathrm{Pt}(\beta^{cc'})$. So
  $u\cup w=\{q_{00},q_{01},q_{10},q_{11}\}$, with total value
  $\mathrm{val}(h)+\mathrm{val}(h')=\sigma$ by (ii). By (Q') the four points are distinct,
  so $u\cup w$ is a 4-set, and it lies in $T_\sigma$.
- **(G1), inclusion $\supseteq$.** Let $\tau=\{q_{00},q_{01},q_{10},q_{11}\}\in T_\sigma$,
  and let $r=\mathrm{val}(q_{00})+\mathrm{val}(q_{01})$. Let $h$ be the point of
  $\beta^0_m$ of value $r$, and $h'$ the point of $\beta^1_m$ of value $\sigma+r$. Then
  $\mathrm{val}(h)+\mathrm{val}(h')=\sigma$, so $\{h,h'\}\in X$ by (ii). Also
  $\mathrm{val}(q_{10})+\mathrm{val}(q_{11})=\sigma+r$. By (i),
  $u=\{q_{00},q_{01}\}\in\mathrm{sp}(h,m')$ and $w=\{q_{10},q_{11}\}\in\mathrm{sp}(h',m')$.
  So $\tau=u\cup w\in\mathrm Q(X,m')$.
- **(G1), count.** By (Q') a 4-set in $T_\sigma$ determines each $q_{cc'}$ as its unique
  element with support $\beta^{cc'}$. So $T_\sigma$ is in bijection with the choices of
  $(q_{cc'})$ of total value $\sigma$: $q_{00},q_{01},q_{10}$ are free and $q_{11}$ is then
  determined. Hence $|T_\sigma|=8$. Also $T_0\cap T_1=\emptyset$, because the value is a
  function of the 4-set.
- **(G2).** By (G1), $\mathrm Q(X,m')=T_{\mathrm{val}(X)}$. Apply (G1) to $Y$ with $m$ and
  $m'$ exchanged. It gives the transversals of value $\mathrm{val}(Y)$ of the quarter
  blocks of $\beta$ along $m'$ and then $m$. By (Q) these are the same four blocks with
  the same points. So $\mathrm Q(Y,m)=T_{\mathrm{val}(Y)}$, with the same $T$. Since $T_0$
  and $T_1$ are nonempty and disjoint, $T_{\mathrm{val}(X)}=T_{\mathrm{val}(Y)}$ iff
  $\mathrm{val}(X)=\mathrm{val}(Y)$.
- **(G3).** Let $X,Y\in\mathrm{Sp}(\beta)$.
  - If $X=Y$, both sides hold.
  - If $X\ne Y$ and $\mathrm{dir}(X)=\mathrm{dir}(Y)$, then $X\not\approx Y$ by definition.
    $X$ and $Y$ are the two elements of $\mathrm{Sp}(\beta,\mathrm{dir}(X))$, so they have
    different values (A3).
  - If $\mathrm{dir}(X)\ne\mathrm{dir}(Y)$ (so $d\ge2$), then $X\approx Y$ iff
    $\mathrm{val}(X)=\mathrm{val}(Y)$, by (G2).

  So $\approx$ is "same value". The point of value $\sigma$ is $\mathrm{pt}(\ell)$ with
  $\mathrm{par}(\ell)=\sigma$, and $\mathrm{pt}(\ell)=\{x_i(\ell):i\in D(S)\}$. Each
  $x_i(\ell)$ has value $\sigma$, and $\mathrm{Sp}(\beta,i)$ has exactly one element of
  each value (A3). So $\mathrm{pt}(\ell)$ is the set of all split elements of value
  $\sigma$, one per direction, and $\mathrm{Cls}(\beta,X)$ is the point of value
  $\mathrm{val}(X)$. For $d=1$ this reads $\mathrm{Cls}(\beta,X)=\{X\}=\mathrm{pt}(\ell)$.
  $\square$

**Definition of $\mathrm P$ and Proposition C: one recursion on $d$** (the choiceless
construction; presented as one recursion after the second referee audit, N5). As for
Lemma A, for $d=0,1,2,\dots$ in turn we first define $\mathrm P(\beta)$,
$\mathrm{SE}(\beta,i)$ and the labels for every block of dimension $d$, from the atoms
alone. Then we prove the statement C($d$) below for these blocks. The definition at
dimension $d\ge1$ uses C($d-1$): the bar needs $\mathrm P(\beta^c_i)$ to be a 2-set, and
"the unique element of $h$ with label $i'$" needs the labels at dimension $d-1$ to be well
defined and each $h\in\mathrm P(\beta^c_m)$ to have exactly one element with each label.
The proof of C($d$) uses the definition at dimensions $\le d$ and C($d-1$) only. Inside
$\mathrm{Cls}$ at dimension $d$, the label $\mathrm{dir}$ is also used for elements of
$\mathrm{SE}(\beta)$ at dimension $d$. That this label is well defined is (C1) and (C2) at
dimension $d$. Both follow from C($d-1$) and Lemma A (items 2, 3, 4 and 6 of its proof)
before $\mathrm P(\beta)$ is formed, so there is no circularity (added after the third
referee audit, O1).

*Definition at dimension $d$.*
- $d=0$, $\beta=\{e\}$: $\mathrm P(\beta)=\{e^0,e^1\}$, the pair $e^*$.
- $d\ge1$: for $i\in D(S)$ let $\mathrm{SE}(\beta,i)$ be the set of the two perfect
  matchings between $\mathrm P(\beta^0_i)$ and $\mathrm P(\beta^1_i)$, that is
  $\{\{\{a,b\},\{\bar a,\bar b\}\}:a\in\mathrm P(\beta^0_i),\ b\in\mathrm P(\beta^1_i)\}$,
  with the bar taken in $\mathrm P(\cdot)$, a 2-set by C($d-1$). Let
  $\mathrm{SE}(\beta)=\bigcup_i\mathrm{SE}(\beta,i)$, and give $X\in\mathrm{SE}(\beta,i)$
  the label $\mathrm{dir}(X)=i$. For $h\in\mathrm P(\beta^c_m)$ and $i'\in D(S^c_m)$ let
  $\mathrm{sp}(h,i')$ be the unique element of $h$ with label $i'$; it exists and is
  unique by C($d-1$) and (sp). Form $\mathrm Q$ and $\mathrm{Cls}$ as above with
  $\mathrm{SE}(\beta)$ in place of $\mathrm{Sp}(\beta)$. Set
  $\mathrm P(\beta)=\{\mathrm{Cls}(\beta,X):X\in\mathrm{SE}(\beta)\}$.

**Proposition C.** For every block $\beta=E_j(S)$ of dimension $d$:
- (C1) for $d\ge1$ and $i\in D(S)$: $\mathrm{SE}(\beta,i)=\mathrm{Sp}(\beta,i)$;
- (C2) for $d\ge1$: an element of $\mathrm{SE}(\beta)$ lies in $\mathrm{Sp}(\beta',i)$ for
  one pair $(\beta',i)$ only, so its label is well defined;
- (C3) $\mathrm P(\beta)=\mathrm{Pt}(\beta)$.

The construction uses no labelling, no order of the halves (a matching is symmetric in
them), no order of the directions (a union over all of them) and no anchor direction. It
is what A-07 computes in M13a and M13b (A-07 Lemma 8). (C1) and (C3) are the statement of
the earlier text. (C2) states as a clause what the earlier proof showed in its bullet "The
labels are well defined".

*Proof of C($d$).*
- **Base, $d=0$.** $\mathrm P(\beta)=\{e^0,e^1\}=\mathrm{Pt}(\beta)$. (C1) and (C2) are
  empty.
- **Step, $d\ge1$, assuming C($d-1$).** By C($d-1$), (C3),
  $\mathrm P(\beta^c_i)=\mathrm{Pt}(\beta^c_i)$. So
  $\mathrm{SE}(\beta,i)=\{M^i_0,M^i_1\}=\mathrm{Sp}(\beta,i)$ (proof of Lemma A, items 2
  and 3). This is (C1).
  - (C2). An object lies in $\mathrm{Sp}(\beta,i)$ for one pair $(\beta,i)$ only. Its
    support is $\beta$ (item 6), and the supports of the elements of its pairs are
    $\beta^0_i,\beta^1_i$, which determine $i$ (item 4).
  - (C3), $d=1$. $\mathrm{Cls}(\beta,X)=\{X\}$, and $\mathrm P(\beta)=\mathrm{Pt}(\beta)$.
  - (C3), $d\ge2$. Let $h\in\mathrm P(\beta^c_m)=\mathrm{Pt}(\beta^c_m)$. The elements of
    $h$ lie in $\mathrm{SE}(\beta^c_m)=\mathrm{Sp}(\beta^c_m)$ by C($d-1$), (C1), with the
    labels given at dimension $d-1$, well defined by C($d-1$), (C2). So $\mathrm{sp}(h,m')$
    is that of (sp), and $\mathrm Q$ and $\mathrm{Cls}$ are those of Lemma G. By (G3),
    $\mathrm P(\beta)=\mathrm{Pt}(\beta)$. $\square$

*Evidence besides the proof* (computed; a sanity check, not part of the proof).
`checks/A-04_gluing_check.py`, log `checks/A-04_gluing_check.log`, builds the objects of
the definition from coordinates. It checks Lemma A over all labellings for every block of
dimension $\le3$ in $Q_4$ and every block of dimension 4 in $Q_5$. For every block of
$Q_n$, $n\le7$, it checks Lemma F, (G1), (G2), (G3) and Proposition C. The proof above
does not rest on it.

**Entries.** For each subcube $C$ the entry $\nu_C$ is a set of *tuples*. A tuple is a
set $\{q_j:j\in O(C)\}$ with $q_j$ a point of $P_{C,j}$. Each $q_j$ names its direction
through its atom support, so no order on directions is used.
- Leaves: $\nu_{\{v\}}=\tau_v^t$. Here $P_{\{v\},j}=\Lambda_{\{v,v+e_j\}}$ and a tuple is
  a gadget neighbourhood.
- Split $i\in D$ with halves $C^0,C^1$. Both halves have outside set $O(C)\cup\{i\}$, and
  their $i$-blocks are the same block $L=E_i(C^0)=E_i(C^1)$, with the same two point
  objects (Lemma F: $C^1=C^0+e_i$). Define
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
$\{p\}\cup\{a_j\}\in\nu_{C^0}$ and $\{p\}\cup\{b_j\}\in\nu_{C^1}$. Here $p$ ranges over
$\mathrm{Pt}(L)$, the same 2-set for both halves by Lemma F, so $\mathrm{val}(p)$ is the
same number on both sides. By induction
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

**Theorem (proved: third ruling, `ledger/2026-12-07-A-07-chair-3.md`; audit record in the
header).** For $n\ge3$ the
objects above satisfy $\nu_V\ne\emptyset$ iff $\sum_vt(v)=0$. The program that builds
them is in A-07, with its exact statement and hypotheses [A-07]. *This is a promise
result (A-12, D7): the objects and the program are claimed to behave so only on CFI
graphs $\mathfrak G^t$ over $Q_n$ in the convention of E1. Nothing is claimed for other
structures, and the referee's run shows that on a corrupted input (one adjacency moved,
outside the class) the program of A-07 may halt and accept
(`checks/audit_A-12_corrupt.log`).*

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
  object of the scheme listed here (entries, points, split elements, pairs, tuples,
  neighbourhoods) has flip orbit at most $2^n\le N$.
- **[Corrected after A-12, from H-06]** The earlier sentence said that "all objects" are
  therefore super-symmetric in the sense of Pago Def 9. That is restricted here to the
  objects of the scheme. The program of A-07 also stores the set GV of all gadget
  vertices. Read through neighbourhoods (as in §1, following Pago), GV is
  $\bigcup_v\tau^t_v$. A flip $\rho_F$ maps it to $\bigcup_v\tau_v^{t(v)+|F\cap E(v)|}$, so
  it fixes GV iff $\partial F=0$. Its flip orbit is therefore $|\mathrm{im}\,\partial|=2^{2^n-1}$
  ($Q_n$ is connected, so $\mathrm{im}\,\partial$ is the set of even vectors in
  $\mathbb F_2^V$). This exceeds $N$. The correction is proposed in
  `notes/h/H-06-def19-on-the-program.md` §0 and row G (worktree h). I checked the
  argument above; the rank $2^n-1$ is also computed for $n\le7$ in
  `checks/A-04_gluing_check.log`. Def 9 itself was not read in this run, so whether the
  program as a whole is super-symmetric is not decided here.

## 4. Against the lower bound (Pago 2023, H-01 gap table)

- **Hypotheses of Thm 1 / Thm 31 / Thm 67.** They need a **CFI-symmetric** program
  (Def 17, Def 19). **[Weakened after A-12, D8]** What is shown here concerns Def 17 on
  the objects of the scheme: the items below. Def 19 adds a "necessary" clause that the
  source states informally. Under the reading of that clause that the proof of Thm 31
  uses (some activated CFI-symmetric set has large support),
  `notes/h/H-06-def19-on-the-program.md` §4 argues that the program of A-07 is not
  CFI-symmetric. That note is audited: `ledger/2026-12-07-H-06-auditor-1.md`, pass (five
  minor and five trivial defects). I did not re-check its argument (wording corrected
  after the third referee audit).
  - Check 7 (computed): condition (1) of Def 17 fails for every block point of even
    dimension $d\ge2$. A flip with odd intersection moves all $d$ split elements, an
    even number of components, and moves the point.
  - Derived: condition (2) then fails for every object whose transitive closure has such
    a point as an element of a pair, or as an element of a tuple. **[Corrected after
    A-12, from H-06]** This holds for every entry $\nu_C$ with $2\le\dim C\le n-1$. The
    earlier text said $\dim C\ge3$. It missed $\dim C=2$, and it wrongly included $C=V$.
    - $\dim C=2$: a tuple $\{q_j\}$ of $\nu_C$ has the component $\{q_j\}$, where $q_j$
      is a point of the 2-dimensional block $\beta=E_j(C)$. The flip of one edge of
      $\beta$ moves $q_j$, and it moves both components $\{x_m\},\{x_{m'}\}$ of $q_j$
      (Lemma A, (A4); the two split elements lie in different flip orbits by (A3), since
      flips keep supports). Two is even, so the parity rule of Def 17 fails at
      $\{q_j\}$.
    - $C=V$: $\nu_V$ is $\{\emptyset\}$ or $\emptyset$ and contains no point.
    - This correction is proposed in `notes/h/H-06-def19-on-the-program.md` §0 and row E
      (worktree h). I checked the case $\dim C=2$ by the argument above, and computed the
      flip behaviour for every 2-dimensional block, $n\le7$
      (`checks/A-04_gluing_check.log`). The argument uses the components
      $C(x)=\{[z]_{\sim_E}\cap x:z\in x\}$, with $x\sim_Ex'$ iff $x'=\rho_F(x)$ for some
      flip, and Def 17 with all flips $\rho_F$, $F\subseteq E$. I read both in Pago 2023,
      arXiv 2302.05426v1, pp. XX:13–15, and the definition of the flip group in §3.1,
      full text of those passages. H-06 also says that (2) holds for $\dim C\le1$; that
      was not checked here.
  - So (2) fails for every entry of dimension $2,\dots,n-1$, and so for every object of
    large support when $n\ge4$. Within this scheme, no activated set is both
    CFI-symmetric and of large support, as far as I can tell. Not checked against the
    precise "necessary" clause of Def 19, which the source states informally.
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
  unordered hypercubes".
  - **[Weakened after A-12, D8]** An earlier sentence inferred that such a bound would not
    cover this scheme, because the scheme is not CFI-symmetric. That does not follow as
    written. It needs that the bound concerns only CFI-symmetric programs, or that every
    DRR-algorithm is CFI-symmetric, and this note shows neither.
  - What is shown: condition (1) of Def 17 fails at the points of even dimension $\ge2$
    (check 7), and (2) fails for the entries of dimension $2,\dots,n-1$ (above). H-06 §4
    (audited, pass: `ledger/2026-12-07-H-06-auditor-1.md`) argues that the program is not CFI-symmetric in the support reading
    of Def 19.
  - Not decided: whether this scheme is a DRR-algorithm in the sense of Chapter 8, and
    whether a lifted Chapter 9 bound would apply to it. If it is a DRR-algorithm and such
    a bound covers all DRR-algorithms, the bound and the Theorem of part 3.2 could not
    both hold. Chapter 8 was read only at Definition 8.2.4 and the abstract.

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

- **[Set to the third ruling]** The Theorem of part 3.2 and the lemmas it rests on are
  **proved** (`ledger/2026-12-07-A-07-chair-3.md`). The audit record, with every defect
  found and closed and the audit that found it, is in the header (corrected after the
  third referee audit, E1). The revised part 3.2 passed the referee's second audit
  (`ledger/2026-12-07-A-12-auditor-2.md`). In the words of the chair's correction:
  "several defects were found across five audits, one of them an error outside the
  theorem and the rest gaps or omissions inside its proof; all are closed; the last
  audit found nothing used without a written proof."
- **[Set to the third ruling]** The program is written out in A-07, with its
  preprocessing (Lemmas 1 to 6) and bounds. Its Theorem is proved by the same ruling.
- The Theorem is a promise result (part 3.2, after Lemma B). Behaviour outside the class
  is not claimed.
- The corrections taken from H-06 (part 3.2, "Orbits"; part 4) rest on H-06, which is
  audited (`ledger/2026-12-07-H-06-auditor-1.md`, pass), and on my check of the argument;
  the referee's second audit checked both and found them right.
  H-06's claim that Def 17 (2) holds for $\dim C\le1$ was checked by neither.
- That every automorphism of the unordered CFI graph over $Q_n$ preserves gadgets and
  pairs ($n\ge3$): it follows from A-07 Lemmas 1 to 3, which are proved with the Theorem
  of A-07; the inference to the automorphism group is derived. No Theorem uses it.
- The comparison with Pago's Def 19 "necessary" clause, with Thms 32 and 33, and with the
  dissertation's Chapter 8: not done beyond the definition text.
- Pago arXiv 2107.03778: abstract only. It may contain related ideas.
- The novelty search is partial (part 6).

## 9. Revision after the referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-1.md` (pass, minor revision, defects D1 to D8).
Ruling: `ledger/2026-12-07-A-07-chair-2.md`. No statement of a lemma or theorem was
weakened or otherwise changed, with two exceptions: the added sentence on the promise, and
Lemma A, which was strengthened by the new clauses (A2), (A3) and "the two points have no
common element" in (A1), all proved (sentence corrected after the second referee audit,
N2). Also corrected, as the rows below say: the super-symmetry sentence of "Orbits" and the
claims of §4 on Def 17 (2) and on DRR-algorithms. No program text was changed here.

| Defect | Change | Location |
| --- | --- | --- |
| D1 (gluing lemma has no written proof) | Lemma G stated with all hypotheses and proved: (G1) the quarter set is the set of the 8 transversals of its value; (G2) equal quarter sets iff equal value; (G3) the classes are the two points. Proposition C: the construction by matchings and classes gives the points, by induction on $d$ with base $d=0$; cases $d=1$ and $d\ge2$ | §3.2, "Quarter sets", "Lemma G", "Proposition C" |
| D2 (face independence used, not stated) | Lemma F stated and proved; cited in "Entries" and in the proof of Lemma B | §3.2, "Lemma F"; "Entries"; proof of Lemma B |
| D3 (clause $x_i(\ell)\ne x_{i'}(\ell')$ missing) | Added as the third clause of (A3), proved in item 4 from (A2) at dimension $d-1$; no citation of A-07 Fact S, so there is no circular citation | §3.2, Lemma A, (A3) and item 4 |
| D4 (definition and Lemma A one recursion) | Restated as one induction on $d$: the definition at $d$ uses A($d-1$), the proof of A($d$) uses the definition at $\le d$ and A($d-1$) | §3.2, "Definition of the points, and Lemma A" |
| D5 (stale status) | Header and §8 updated with all audits and both rulings | header; §8 |
| D7 (promise result) | One sentence added after the Theorem | §3.2, "Theorem" |
| D8 (DRR remark not shown) | Weakened to what is shown; the open points named | §4, last item; first item of §4 |
| H-06, GV | The super-symmetry sentence restricted to the objects of the scheme; GV has flip orbit $2^{2^n-1}$, with proof | §3.2, "Orbits" |
| H-06, Def 17 (2) | (2) fails for entries of dimension $2,\dots,n-1$; the old "$\ge3$" missed 2 and included $V$ | §4, first item |
| Check | `checks/A-04_gluing_check.py` and log: Lemma A over all labellings for dimension $\le4$; Lemma F, G1–G3 and Proposition C for every block, $n\le7$. Evidence, not proof | §3.2, after Proposition C |

D6 concerns A-07 only; see A-07 §12.

## 10. Editorial corrections after the second referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-2.md` (pass, accept; editorial defects N1 to N6).
Ruling: `ledger/2026-12-07-A-07-chair-3.md` ("proved" restored). No statement and no proof
step was changed, with two exceptions, both under N5: the presentation of Proposition C,
whose statement gained (C2) as a clause (a fact the earlier proof already showed); and the
citation step of (Q'), which now cites (A1) as well as (A2) (sentence corrected after the
third referee audit, E2).

| Defect | Change | Location |
| --- | --- | --- |
| N1 (broken formula in §9, row D3) | The formula $x_i(\ell)\ne x_{i'}(\ell')$ restored; the row is one row again | §9, row D3 |
| N2 (change log said no statement changed) | The logs now say that Lemma A was strengthened by (A2), (A3) and "no common element" | §3.2, first paragraph of the revision; §9, first paragraph; A-07 §12 |
| N3 ("no error found", "audited four times") | Replaced by the audit record as the third ruling states it | header; Theorem of §3.2; §8 |
| N4 (Lemma F, where used) | Proposition C added | §3.2, after Lemma F |
| N5 (Proposition C not one recursion; (Q') citation) | The definition of $\mathrm P$ and Proposition C presented as one recursion on $d$, with clauses (C1)–(C3); the proof steps are those of the earlier text. (Q') now cites (A1) for the two points of one quarter block | §3.2, "Definition of $\mathrm P$ and Proposition C"; (Q') |
| N6 | Concerns A-07; see A-07 §13 | A-07 §4, table "Uses of TheUnique", row prod |
| Status | Header and §8 set to the third ruling | header; §8 |

## 11. Corrections after the third referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-3.md` (fail on the audit record only, E1; E2; O1).
Chair: the correction of 23:20 in `ledger/2026-12-07-A-07-chair-3.md`. No statement, no
proof step and no program text was changed.

| Item | Change | Location |
| --- | --- | --- |
| E1 (audit record) | The record lists every defect found and closed, with the audit that found each, and ends with the chair's corrected sentence | header, "Audit record"; §8, first bullet |
| E2 | The sentence of §10 names the (Q') citation and the clause (C2) | §10, first paragraph |
| O1 | The definition paragraph of Proposition C says that $\mathrm{dir}$ at dimension $d$ uses (C1), (C2) at $d$, which follow from C($d-1$) and Lemma A | §3.2, "Definition of $\mathrm P$ and Proposition C" |
| H-06 | Cited as audited (`ledger/2026-12-07-H-06-auditor-1.md`, pass) | §4, first and last items; §8 |

