# The CFI query over unordered hypercubes, decided without choice and without counting

A-11. Builder note, 7 Dec 2026. A condensed account, for a reader who knows descriptive
complexity, of the results of `notes/a/A-04-hypercube-dp.md` (the scheme),
`notes/a/A-07-choiceless-program.md` (the program and its bounds) and
`notes/a/A-10-literature-convention.md` (the conventions). This note changes no
mathematics. Every statement points to the place where its full version is.

**Status of this note.** It is a summary, written in one run, and it is **not audited**.
Each statement below carries the status of its source in the repository:

| Tag | Meaning |
| --- | --- |
| **[proved]** | written proof in the repository, audited, ruled proved (`ledger/2026-12-07-A-07-chair-1.md`) |
| **[Lean]** | also checked in Lean (48 of 50 statements; build audited, `.wt/l/ledger/2026-12-07-L-06-auditor-3.md`) |
| **[computed, $n\le k$]** | script and log in `checks/`, for the range named; small cases decide nothing asymptotic |
| **[derived]** | argued in the repository, not audited, or audited but not ruled; named each time |
| **[sourced]** | a statement of a source, read in full text at the place cited, as recorded in the note named; **not re-read for this note** |

All checking so far was done by automated agents. No person has read the proof (§9).

---

## 1. Statement

**Input.** Let $Q_n$ be the hypercube: vertices $\{0,1\}^n$, edges $\{x,x+e_j\}$ of
direction $j$. For $S\subseteq\{0,1\}^n$, the CFI graph $\mathfrak G^S$ of Pago has:
- two atoms $e_0,e_1$ for each edge $e$ of $Q_n$;
- for each vertex $v$ and each set $X$ of edges at $v$ with $|X|\equiv[v\in S]\pmod 2$, one
  gadget vertex $v^X$;
- the edge $v^Xe_i$ iff $e\ni v$ and $i=[e\in X]$;
- the edge $e_0e_1$ for every $e$ (the **edge inside each pair**).

The structure is $(U,R')$: a set $U$ of atoms and one symmetric binary relation. There
is no order, no colour, no gadget partition. Its size is
$$N=|U|=n2^n+2^n\cdot2^{n-1}=2^n\,(n+2^{n-1}).$$
The convention of `STATE.md` E1 is the same graph **without** the edges $e_0e_1$, with the
charge written $t=1_S\colon V\to\mathbb Z_2$. [sourced: Pago 2023 §3, p. 8, and the
dissertation §5.1, p. 90; comparison row by row in A-10 §2, audited twice.]

**The model.** Blass, Gurevich, Shelah 1999 (arXiv math/9705225), §4 and §5.1, without
the counting function Card. A program is one rule over hereditarily finite sets over the
atoms. A PTime program is a triple $(\Pi,p,q)$; its run on an input of size $N$ is the
longest initial segment of the run of $\Pi$ with at most $p(N)$ steps and at most $q(N)$
active objects. An object is active if it lies in the transitive closure of an atom, of
$0$, $1$, or of a value or location argument of a dynamic function. A pair of classes
$(K_0,K_1)$ is separable if some PTime program accepts $K_0$ and rejects $K_1$.
[sourced: BGS §4.1–§4.8 and §5.1, pp. 11–17, read in full text by two auditors; summary
in A-07 §1.]

**Theorem 1 (Pago's convention).** Let $n\ge3$. There is a program $\Pi_{\mathrm{lit}}$
of BGS without counting such that, on every structure isomorphic to $\mathfrak G^S$ over
$Q_n$ (with the edge inside each pair):
1. it halts after exactly $5n+\lceil\log_2(n-1)\rceil+16$ steps, and every action is
   consistent;
2. its output is true iff $|S|$ is even;
3. at most $20N^2$ objects are active.

So with $p(N)=N$ and $q(N)=20N^2$ the triple $(\Pi_{\mathrm{lit}},p,q)$ accepts the even
and rejects the odd structures, and the two classes are separable in the sense of BGS
§5.1. **[proved]** (A-10 Theorem A, §4; ruling `ledger/2026-12-07-A-07-chair-1.md`.)

**Theorem 2 (convention without the edge inside each pair).** Let $n\ge3$. The program
$\Pi$ of A-07 §4, on every structure isomorphic to $\mathfrak G^t$ of E1 over $Q_n$
(bare graph, no edge $e^0e^1$), halts after exactly $5n+\lceil\log_2(n-1)\rceil+15$
steps, with every action consistent, with output true iff $\sum_vt(v)=0$, without
counting, and with at most $20n^25^n\le20N^2$ active objects. **[proved]** (A-07 §4
Theorem, restated in §8.)
- This graph is the unordered CFI graph of Pakusa, Schalthöfer, Selman 2018 [sourced: TOCL
  §3, pp. 7:6–7:7; A-10 §7.2]. It is that of Dawar, Richerby, Rossman 2008 without its
  preorder; this is a **reading** of DRR pp. 3 and 31, since DRR define only the
  preordered graph [A-10 §7.1; the second audit of A-10 found the reading correct].

**What is not claimed.**
- $n\le2$. In the convention of E1 at $n=2$ the graph is 2-regular and a rotation swaps
  edge atoms with gadget vertices (A-07 §2). For Pago's convention an extension to
  $n\ge2$, with $p(N)=N+25$, is A-10 Theorem B: **[derived]**; at $n=2$ it rests on a
  reading of the proofs that is marked unaudited (A-10 §3.7).
- Coloured or preordered inputs; the four-vertices-per-edge presentation of Cai, Fürer,
  Immerman 1992; the vector presentation of the 2024 survey (A-10 §6, §7.3).
- That Theorem 1 gives a sentence of CPT in Pago's form (with counting, one polynomial
  bounding steps and the total size of transitive closures). A program without Card is a
  program with Card, and both bounds are polynomial, but the transfer between the two
  forms of the model was **not verified** (A-10 §4, after Theorem A).

**Why the sizes are affordable.** The input has $N\ge2^{2n-1}$ elements. So every family
of size $c^n$ is polynomial in $N$: $c^n\le(2N)^{\log_4c}$. The construction uses three
such families.
- The table has one entry per subcube: $3^n\le(2N)^{0.80}$ entries.
- There are $n3^{n-1}$ blocks of parallel edges, each with two point objects.
- The entries hold $\tfrac12(5^n-4^n-1)$ non-leaf tuples, plus one for even input, and
  the closures of entries and points have $O(5^n)$ objects, with $5^n\le(2N)^{\log_45}$,
  $\log_45<1.17$.

What is not affordable is any family indexed by subsets of $V$ ($2^{2^n}$ members), and,
as §4.5 shows, any labelling of the cut between two halves of a large subcube. The tuple
count is **[Lean]** (`sum_card_entry`); the $O(5^n)$ bound on closures is **[derived]**
and computed for $n\le7$ (A-04 §3.2, Sizes); the count of all active objects is part of
the proved theorems (A-07 §5.2).

---

## 2. Background

**CFI graphs and the query.** Cai, Fürer, Immerman built, for a connected base graph $G$,
two graphs that agree locally and differ by a global parity (Combinatorica 12(4) (1992)
389–410, doi 10.1007/BF01305232) [sourced: §6, pp. 16–18 of the author copy; A-10 §1.3].
In the form used here (E1), flipping the two atoms of the edges in $F\subseteq E$ maps
$\mathfrak G^t$ to $\mathfrak G^{t+\partial F}$. So the isomorphism type is the total
charge $\sum_vt(v)\in\mathbb Z_2$, and the **CFI query** asks for it. The flips that are
automorphisms form the cycle space $\ker\partial$ (`STATE.md` E1, proved in
`notes/t/T-04-twist-note.md`).

**What is known in choiceless polynomial time** [sourced; read depths in A-08 §2, §10].
- Ordered base graphs: Dawar, Richerby, Rossman 2008 (APAL 152, doi
  10.1016/j.apal.2007.11.011); restated as Theorem 6.3 of the 2024 survey (printed p. 52).
- Preordered base graphs with colour classes of size at most $\log|V|$: Pakusa,
  Schalthöfer, Selman, CSL 2016 Theorem 1 (doi 10.4230/LIPIcs.CSL.2016.19, p. 19:7), TOCL
  2018 Theorem 5.1 (doi 10.1145/3154456, p. 7:8). Schalthöfer's dissertation, Theorem 5.1
  (doi 10.18154/rwth-2020-00549, p. 90), allows classes of size $c\log$ of the CFI graph.
- Base graphs with a vertex of degree at least $|V|/k$, for a fixed $k$: PSS TOCL Theorem
  6.1 (p. 7:11); Schalthöfer Theorem 5.15 (p. 98).
- These theorems are stated for CPT with counting (PSS p. 7:5).

**Why hypercubes fall outside.** $Q_n$ has degree $n=\log_2|V|$. A vertex of degree
$\ge|V|/k$ exists only for finitely many $n$. A preorder with small classes would have to
be in the input: $Q_n$ is vertex-transitive, so the only invariant preorder of $V$ is the
trivial one, with one class of size $2^n$. [derived, A-08 §10.5, audited with A-08.] For
the hypercube itself as input, Pago proves that no CPT program computes a total preorder
with classes of size $O(n)$ (arXiv 2401.07147, Corollary 3, p. 33:4); that the same holds
for the CFI graphs is a remark without proof (p. 33:5) [sourced, A-08 §11.1].

**Where the question is posed, and for which presentation** [sourced, A-08 §12].
- Pago, dissertation, doi 10.18154/RWTH-2023-08153: open (p. 113); conjecture that the
  query on $(\mathcal H^S_n)$ is "a particularly hard problem for CPT" (p. 97). The
  structures have the edge $e_0e_1$ (§5.1, p. 90).
- Pago, arXiv 2302.05426 (MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73): "we come close to
  showing" non-definability by the class of algorithms considered (p. 2); Theorem 67
  (p. 46). Same presentation, with the edge (p. 8).
- Pago, arXiv 2401.07147 (CSL 2021): "hard (and maybe even unsolvable) for CPT" (p. 6).
  No presentation is defined; the text refers to the 1992 construction (p. 33:5).
- Dawar, Pago, SIGLOG News 11(2) 2024, doi 10.1145/3665453.3665459: "Whether it beats CPT
  as a whole is unknown so far" (printed p. 54). For unordered base graphs no coding is
  given (printed p. 43).
- Pago, ESSLLI 2025 lecture 5 (slides, no identifier): "It seems plausible that CPT
  cannot distinguish unordered CFI graphs, e.g. over n-dimensional hypercubes" (slide 25).
- The idea to study hypercubes as a hard example is credited to Wied Pakusa
  (dissertation, p. 29).

Theorem 1 is stated for the structures of the dissertation and of 2302.05426. For
2401.07147 and the survey, which point to the 1992 construction without an uncoloured
coding, no fixed structure is given, so there is nothing to translate (A-10 §6).

---

## 3. The construction

Fix $n\ge3$ and a charge $t$. In this section and the next, the objects are described
as if the edges, vertices and directions of $Q_n$ were given. §5 shows how the program
reads them off the bare graph.

### 3.1 Subcubes and blocks

A **subcube** $C$ is given by its free set $D(C)\subseteq[n]$ and fixed values outside
$D(C)$. There are $3^n$. Write $d=|D(C)|$, $O(C)=[n]\setminus D(C)$, $k=|O(C)|$. For
$i\in D(C)$ the **split** along $i$ is the unordered pair of halves $\{C^0_i,C^1_i\}$.

For $j\in O(C)$ the **block** $E_j(C)=\{\{x,x+e_j\}:x\in C\}$ is a set of $2^d$ parallel
edges. The boundary of $C$ splits by direction:
$$\delta(C)=\bigsqcup_{j\in O(C)}E_j(C),\qquad\text{at most }n\text{ blocks}.$$
This is the property of $Q_n$ that the scheme uses. Two facts follow at once.
- $E_j(C)=E_j(C+e_j)$: a block is shared by the two $j$-faces of $C\cup(C+e_j)$. In
  particular the two halves of a split along $i$ share the block $E_i(C^0_i)=E_i(C^1_i)$,
  which is the cut between them.
- For $j\in O(C)$ and $i\in D(C)$, $E_j(C)=E_j(C^0_i)\sqcup E_j(C^1_i)$: the split of $C$
  splits each of its blocks into two half blocks.

A block $E_j(S)$ has dimension $d=|D(S)|$; its splits are along the directions of $D(S)$.
There are $n3^{n-1}$ blocks. **[Lean]** (`card_subcube`, `card_blocks`; A-04 §2.)

**Diagram 1.** $Q_3$, coordinates $x_1x_2x_3$. Edges are labelled by their direction.

```
   face x3 = 1 :    001 ---1--- 101
                     |           |
                     2           2
                     |           |
                    011 ---1--- 111

        direction 3:  f00 = {000,001}   f10 = {100,101}
                      f01 = {010,011}   f11 = {110,111}

   face x3 = 0 :    000 ---1--- 100
                     |           |
                     2           2
                     |           |
                    010 ---1--- 110
```

- The subcube $C=\{000,100\}$ has $D(C)=\{1\}$, $O(C)=\{2,3\}$. Its boundary has two
  blocks of dimension 1: $E_2(C)=\{\{000,010\},\{100,110\}\}$ and $E_3(C)=\{f_{00},f_{10}\}$.
- The face $B=\{x_3=0\}$ has $D(B)=\{1,2\}$ and one block, $L=E_3(B)=\{f_{00},f_{10},f_{01},f_{11}\}$,
  of dimension 2. $L$ is also the block of the top face $\{x_3=1\}$, and it is the cut of
  the split of $Q_3$ along 3.

### 3.2 Two point objects per block

For a block $\beta=E_j(S)$ and a labelling $\ell$ of $\beta$ (one atom $\ell(e)\in\{e^0,e^1\}$
per edge), define the object $\mathrm{pt}(\ell)$ by induction on $d=|D(S)|$:
- $d=0$, $\beta=\{e\}$: $\mathrm{pt}(\ell)=\ell(e)$, an atom;
- $d\ge1$:
  $$\mathrm{pt}(\ell)=\{x_i(\ell):i\in D(S)\},\qquad x_i(\ell)=\bigl\{\{a,b\},\{\bar a,\bar b\}\bigr\},$$
  where $a,b$ are the points of the restrictions of $\ell$ to the two half blocks along
  $i$, and $\bar a,\bar b$ are the other points of those half blocks.

$x_i(\ell)$ is the **split element** along $i$. The pairs are unordered, and the point is a
union over **all** split directions. No direction, no half and no labelling is chosen. By
Lemma A (§4.1) each block has exactly two points, one per parity of $\ell$. The program
never forms a labelling: it builds the 2-set of points from the 2-sets of the half blocks
(§3.3). **[proved]** (A-04 §3.2.)

**Diagram 2.** The block $L=E_3(\{x_3=0\})$ of Diagram 1, with its two splits.

```
   split along 1:   half {f00, f01}  |  half {f10, f11}        (cut by x1)
   split along 2:   half {f00, f10}  |  half {f01, f11}        (cut by x2)
   quarters:        {f00}, {f10}, {f01}, {f11}                 (single edges)

   point of {f00, f01} of parity c :  { { {f00^a, f01^b}, {f00^(1-a), f01^(1-b)} } },  a+b = c
   point of L of parity p          :  { x_1 , x_2 }
        x_1 = { {A, B}, {A', B'} }   A, A' the two points of {f00,f01};
                                     B, B' the two points of {f10,f11};
                                     val(A) + val(B) = p
        x_2 = { {C, D}, {C', D'} }   the same along 2
```

### 3.3 From halves to points: the split step and the gluing

Suppose the 2-sets of points of all half blocks of $\beta$ are known.
- **Split step.** For each $i\in D(S)$ the two split elements along $i$ are the two
  perfect matchings between the 2-set $\{a,\bar a\}$ of one half and $\{b,\bar b\}$ of the
  other: $\{\{a,b\},\{\bar a,\bar b\}\}$ and $\{\{a,\bar b\},\{\bar a,b\}\}$. This is
  symmetric in the halves and needs no choice.
- **Gluing.** A point is the set of split elements of one parity, one per direction. To
  group them without a labelling, compare two split elements $X$ (along $i$) and $Y$
  (along $i'\ne i$) through the four quarter blocks. The **quarter set**
  $$\mathrm Q(X,i')=\bigl\{u\cup w:\ \{h,h'\}\in X,\ u\in\mathrm{sp}(h,i'),\ w\in\mathrm{sp}(h',i')\bigr\},$$
  with $\mathrm{sp}(h,i')$ the split element of $h$ along $i'$, is a set of 4-sets of
  quarter points. $X$ and $Y$ belong to the same point iff $\mathrm Q(X,i')=\mathrm Q(Y,i)$
  (Gluing Lemma, §4.2).

For $d=1$ there is one split direction, and the point is $\{X\}$.

### 3.4 Entries and the join

A **tuple** of a subcube $C$ is a set $\{q_j:j\in O(C)\}$ with $q_j$ a point of
$E_j(C)$. Each $q_j$ names its block through its atoms, so no order on directions is used.
The entry $\nu_C$ is a set of tuples.
- **Leaves.** $\nu_{\{v\}}=\tau^t_v$, the set of neighbourhoods of the gadget vertices at
  $v$. Each neighbourhood $\{e^{[e\in X]}:e\ni v\}$ is a tuple: the blocks of $\{v\}$ are
  the single edges at $v$.
- **Join along $i\in D(C)$.** Both halves have outside set $O(C)\cup\{i\}$ and share the
  block $L=E_i(C^0_i)$, with the same two points. Set
  $$\nu^{(i)}_C=\Bigl\{\{a_j\cdot_ib_j\}_{j\in O(C)}:\ \exists p\ \ \{p\}\cup\{a_j\}_j\in\nu_{C^0_i},\ \{p\}\cup\{b_j\}_j\in\nu_{C^1_i}\Bigr\},$$
  where $a_j\cdot_ib_j$ is the point of $E_j(C)$ whose split element along $i$ contains
  the pair $\{a_j,b_j\}$. The same $p$ on both sides is an **equality test** on the
  shared block. The block $L$ is then dropped.
- $\nu_C=\mathrm{TheUnique}\{\nu^{(i)}_C:i\in D(C)\}$. Lemma B shows that all
  $\nu^{(i)}_C$ are equal, so no split is chosen.
- **Read-out.** Accept iff $\nu_V\neq\emptyset$.

**[proved]** (A-04 §3.2, "Entries".)

### 3.5 Worked example, $n=3$

$N=8\cdot7=56$: 24 edge atoms and 32 gadget vertices, four at each vertex. There are 27
subcubes and 27 blocks. Coordinates as in Diagram 1.

**One subcube and its blocks.** $C=\{000,100\}$, $D(C)=\{1\}$, $O(C)=\{2,3\}$, $k=2$. Its
blocks are $E_2(C)$ and $E_3(C)=\{f_{00},f_{10}\}$, both of dimension 1.

**The two points of a block.** $E_3(C)$ has one split, along 1, into $\{f_{00}\}$ and
$\{f_{10}\}$. Its points are
$$P^{+}=\Bigl\{\bigl\{\{f_{00}^0,f_{10}^0\},\{f_{00}^1,f_{10}^1\}\bigr\}\Bigr\},\qquad P^{-}=\Bigl\{\bigl\{\{f_{00}^0,f_{10}^1\},\{f_{00}^1,f_{10}^0\}\bigr\}\Bigr\}.$$
A flip of $f_{00}$ alone swaps them; a flip of both edges fixes each. Which one is
"even" is not visible in the input: the names $^0,^1$ are for the reader only.

**A split and a join.** Split $C$ along 1 into $\{000\}$ and $\{100\}$. The shared block is
the single edge $h=\{000,100\}$, with points $h^0,h^1$. The leaves are
$\nu_{\{000\}}=\tau_{000}$ and $\nu_{\{100\}}=\tau_{100}$. At a vertex $v$ of $C$, with
$g_v$ its edge of direction 2 and $f_v$ its edge of direction 3, the leaf is the set of the
four 3-sets $\{h^{b_1},g_v^{b_2},f_v^{b_3}\}$ with $b_1+b_2+b_3=t(v)$. The join keeps the pairs
of neighbourhoods that agree on $h$, drops $h$, and multiplies the other components: with
$f^{c}_{00}$ from $\tau_{000}$ and $f^{c'}_{10}$ from $\tau_{100}$, the product
$f_{00}^c\cdot_1f_{10}^{c'}$ is $P^+$ if $c=c'$ and $P^-$ otherwise. The result is
$\nu_C=\{\{q_2,q_3\}:\mathrm{val}(q_2)+\mathrm{val}(q_3)=t(000)+t(100)\}$, two tuples.

**The gluing on a block of dimension 2.** On $L$ of Diagram 2 the quarter set of a split
element $X$ along 1 of parity $p$, taken along 2, is the set of the 8 transversals
$\{f_{00}^{a},f_{10}^{b},f_{01}^{c},f_{11}^{d}\}$ with $a+b+c+d=p$. The quarter set of a
split element along 2, taken along 1, is the same kind of set. So $x_1$ and $x_2$ are
glued iff they have the same parity.

**The join at the top.** Split $Q_3$ along 3 (Diagram 3). Each half is a face, with one
outside direction, and its entry has one tuple, $\{p\}$ or $\{p'\}$, a point of the shared
block $L$.

**Diagram 3.** The last join.

```
   top face    x3 = 1 :  nu = { {p'} },  p' the point of L with val(p') = t(001)+t(101)+t(011)+t(111)
                              |
                 shared block L = E_3(bottom) = E_3(top) = {f00, f10, f01, f11}
                              |
   bottom face x3 = 0 :  nu = { {p} },   p  the point of L with val(p)  = t(000)+t(100)+t(010)+t(110)

   nu_V = { {} }  if p = p'    (total charge even: accept)
   nu_V = {}      if p != p'   (total charge odd: reject)
```

The run at $n=3$ takes 31 steps (32 in Pago's convention). It activates 480 or 486
objects (even or odd charge), against $20N^2=62720$. **[computed, $n=3..7$]**
(`checks/A-07_bgs_program.py`, log; A-07 §6.)

---

## 4. Proofs

Write $\mathrm{val}(q)\in\mathbb Z_2$ for the number of $e^1$ in a labelling that
represents the point $q$. This uses the names $e^0,e^1$ and serves **in the proofs only**;
the construction never refers to it. It is well defined by Lemma A.

### 4.1 Lemma A (two points per block)

**Lemma A.** For a block $\beta=E_j(S)$: $\mathrm{pt}(\ell)=\mathrm{pt}(\ell')$ iff $\ell$
and $\ell'$ differ on an even number of edges. So $\beta$ has exactly two points. A flip
acts by $\rho_F\,\mathrm{pt}(\ell)=\mathrm{pt}(\ell+F)$, and a lifted cube automorphism
$\hat\pi$ maps the points of $(S,j)$ to those of $(\pi S,\pi j)$. **[proved] [Lean]**

*Proof.* Induction on $d$. For $d=0$ the points are $e^0\ne e^1$. Let $d\ge1$.
1. Points of disjoint blocks are distinct: their atom supports are disjoint and nonempty
   (A-07 Fact S).
2. By induction, $a$ and $b$ depend only on the parities $p_0,p_1$ of $\ell$ on the two
   halves along $i$. Changing both parities swaps $a\leftrightarrow\bar a$ and
   $b\leftrightarrow\bar b$ and leaves $x_i(\ell)$ unchanged. So $x_i(\ell)$ depends only
   on $p_0+p_1$, the parity of $\ell$.
3. For the other parity, $x_i$ is $\{\{a,\bar b\},\{\bar a,b\}\}$. It differs from
   $\{\{a,b\},\{\bar a,\bar b\}\}$, since $a\ne\bar a$, $b\ne\bar b$, and $a\ne b$ by item 1.
4. Split elements along different directions are distinct: the supports of the elements
   of their pairs are different half blocks (Fact S(c)). So the two points have disjoint
   sets of split elements, and are distinct.
5. Equivariance: the definition uses only set formation, the cube structure, unordered
   pairs and a union over all split directions. $\square$

(A-04 §3.2; A-07 Fact S for items 1 and 4.)

### 4.2 Gluing Lemma

**Lemma (gluing).** Let $\beta$ have dimension $d\ge2$, let $i\ne i'$ in $D(S)$, and let
$X$, $Y$ be split elements along $i$ and $i'$. Then $\mathrm Q(X,i')$ is the set of the 8
transversals of the four quarter blocks (one point from each) whose values add up to the
parity of $X$. Hence $\mathrm Q(X,i')=\mathrm Q(Y,i)$ iff $X$ and $Y$ have the same parity.
**[proved]** (A-04 §3.2, "Choiceless construction"; confirmed by the first audit of A-04,
§3; checked in every case of `checks/A-04_hypercube_dp.py`, check 3.) Not in Lean: the
Lean objects are images over labellings, not 2-sets built by this step.

*Proof (written out here from the A-04 sketch).* Let $X$ have parity $p$. Its two pairs
$\{h,h'\}$ consist of a point $h$ of one $i$-half and a point $h'$ of the other, with
$\mathrm{val}(h)+\mathrm{val}(h')=p$. The half blocks have dimension $d-1\ge1$, and
$i'\in D$ of each. By Lemma A applied to $h$, $\mathrm{sp}(h,i')$ consists of the two pairs
$\{c,c'\}$ of points of the two quarters inside that half with
$\mathrm{val}(c)+\mathrm{val}(c')=\mathrm{val}(h)$; likewise for $h'$. So every $u\cup w$ is
a transversal of value $p$. Conversely, given a transversal of value $p$, let $q$ be the
value of its two quarter points inside the first $i$-half. The point $h$ of value $q$ and
the point $h'$ of value $p-q$ form a pair of $X$, and the transversal is $u\cup w$ for the
matching $u\in\mathrm{sp}(h,i')$ and $w\in\mathrm{sp}(h',i')$. The four quarter blocks of
$Y$ along $i$ are the same four blocks. The two parity classes of transversals are
disjoint and nonempty. $\square$

In the program, $\mathrm{Cls}(\beta,X)$ is the set of split elements $Y$ of $\beta$ with
$Y=X$ or with a different direction and an equal quarter set. By the lemma it is the set of
the $d$ split elements of the parity of $X$, which is a point.

### 4.3 Lemma B (the entries)

**Lemma B.** For every subcube $C$ and every split direction $i\in D(C)$:
$$\nu^{(i)}_C=\nu_C=\Bigl\{\{q_j\}_{j\in O(C)}:\ \sum_j\mathrm{val}(q_j)=\sum_{v\in C}t(v)\Bigr\}.$$
So $|\nu_C|=2^{k-1}$ for $k\ge1$; and $\nu_V=\{\emptyset\}$ if $\sum_Vt=0$, $\nu_V=\emptyset$
otherwise. **[proved] [Lean]** (A-04 §3.2.)

*Proof.* Induction on $d$. For $d=0$ it is the definition of the gadget.
- *Inclusion.* Let $\{p\}\cup\{a_j\}\in\nu_{C^0}$ and $\{p\}\cup\{b_j\}\in\nu_{C^1}$. By
  induction, $\mathrm{val}(p)+\sum_j\mathrm{val}(a_j)=\sum_{C^0}t$ and
  $\mathrm{val}(p)+\sum_j\mathrm{val}(b_j)=\sum_{C^1}t$. By Lemma A,
  $\mathrm{val}(a_j\cdot_ib_j)=\mathrm{val}(a_j)+\mathrm{val}(b_j)$. Add the two equations;
  $\mathrm{val}(p)$ cancels.
- *Converse, $k\ge1$.* Given $(q_j)$ of the right value, pick any $a_j$ in the $C^0$-half
  block, let $b_j$ be the point with $a_j\cdot_ib_j=q_j$, and pick $p$ with
  $\mathrm{val}(p)=\sum_{C^0}t+\sum_j\mathrm{val}(a_j)$. The first tuple lies in
  $\nu_{C^0}$. The second has value $\sum_{C^0}t+\sum_Ct=\sum_{C^1}t$, so it lies in
  $\nu_{C^1}$.
- *$k=0$, $C=V$.* $\nu_{C^0}=\{\{p_0\}\}$ and $\nu_{C^1}=\{\{p_1\}\}$ with
  $\mathrm{val}(p_0)=\sum_{C^0}t$, $\mathrm{val}(p_1)=\sum_{C^1}t$. The join is
  $\{\emptyset\}$ iff $p_0=p_1$ iff $\sum_Vt=0$.
- The right-hand side does not depend on $i$, so TheUnique applies to a singleton. It
  does not depend on the reference labelling either. $\square$

### 4.4 The theorem of the scheme

**Theorem (scheme).** For $n\ge3$ and every charge $t$, $\nu_V\neq\emptyset$ iff
$\sum_vt(v)=0$. **[proved] [Lean]** (`accepts_iff`; A-04 §3.2.) In Lean it holds for every
$n$ and every charge, for the objects built from coordinates.

*Proof.* Lemma B at $C=V$. $\square$

### 4.5 Why a labelling of the cut would not do

**Proposition 3.1.** Let $C$ be a $d$-subcube, $d\ge2$, and $L$ the cut of a split. Every
labelling of $L$ has orbit at least $2^{2^{d-1}-1}$ under $\mathrm{Aut}(\mathfrak G^t)$.
**[derived]**; confirmed by the first audit of A-04 as a statement about orbits; not part
of the ruling (A-04 §3.1).

*Proof.* For $x$ in one half and $m\in D\setminus\{i\}$, the 4-cycle
$x,x+e_i,x+e_i+e_m,x+e_m$ is in $\ker\partial$ and meets $L$ in two edges. These pairs
generate the even subsets of $L$. A labelling has flip stabiliser $\mathbb Z_2^{E\setminus L}$.
$\square$

So labelling the cut, as PSS do through a gadget vertex for one-vertex splits, is
polynomial only for $d\le\log_2n+O(1)$. This is why the scheme keeps the boundary
unlabelled and joins on equality of a point.

**Diagram 4.** Dependencies.

```
  Fact S --> Lemma A --> Lemma B --> Theorem of the scheme (objects; also in Lean)
               |            |                 |
               v            |                 |
         Gluing Lemma       |                 |
               |            |                 |
               v            v                 v
  Lemmas 1-6 (preprocessing) --> Lemmas 7, 8 (the run, one induction) --> Theorem 2 (E1)
                                                                              |
                          A-10 Lemmas L1, L2, L4 (translation) -------> Theorem 1 (Pago)
```

---

## 5. Choicelessness: reading the structure off the bare graph

The input is $(U,R)$ of E1, $n\ge3$. Write $N(x)$ for the neighbourhood. Every definition
below uses no choice and no counting. P1–P3 and P7 are first-order; P4–P6 are iterations
over several steps. Lemmas 1–6 are **[proved]** (A-07 §3, ruled with A-07).

- **(P1) Edge atoms.**
  $\mathrm{EA}=\{x:\mathrm{Four}(x)\wedge\exists y\ne z\in N(x)\ N(y)\cap N(z)=\{x\}\}$, where
  $\mathrm{Four}(x)$ says that $x$ has four distinct neighbours (an existential formula,
  not a count).
  *Lemma 1.* EA is the set of edge atoms. An edge atom $e^b$, $e=uv$, has degree
  $2^{n-1}\ge4$; a neighbour at $u$ and one at $v$ have only $e^b$ in common. A gadget
  vertex has degree $n$: for $n=3$ Four fails; for $n\ge4$, any two of its neighbours
  $e^b,f^c$ have $2^{n-3}\ge2$ common neighbours at $v$.
- **(P2) Pairs.** $M(x)=\bigcup\{N(g):g\in N(x)\}\setminus\{x\}$;
  $P=\{\{x,y\}\subseteq\mathrm{EA}:x\ne y,\ M(x)=M(y)\}$.
  *Lemma 2.* $P=\{\{e^0,e^1\}:e\in E\}$. $M(e^b)$ is the set of both atoms of every edge
  adjacent to $e$ (a third edge at $u$ adjusts the parity; this needs $n\ge3$), and holds
  no atom of $e$. If $M(e^b)=M(f^c)$ with $e\ne f$, then $\mathrm{adj}(e)=\mathrm{adj}(f)$
  for the sets of adjacent edges. If $f$ meets $e$, then $f\in\mathrm{adj}(e)=\mathrm{adj}(f)$,
  which is absurd. Otherwise the $n-1\ge2$ other edges at one end $u$ of $e$ all meet $f$,
  so $u$ is adjacent to both ends of $f$: a triangle, absent from $Q_n$.
- **(P3) Gadgets and base vertices.** $\mathrm{pr}(a)$ is the pair of $a$; the star of a
  gadget vertex $g$ is $\mathrm{st}(g)=\{\mathrm{pr}(a):a\in N(g)\}$; the stars represent
  the vertices of $Q_n$; $\tau(w)=\{N(g):\mathrm{st}(g)=w\}$ is the leaf $\tau^t_v$.
  *Lemma 3*: two vertices of $Q_n$ have different stars.
- **(P4) Directions.** Two pairs are $\mathrm{Opp}$ if their ends are disjoint and each
  end of one is adjacent to an end of the other. Close by squaring:
  $\mathrm{cl}_{s+1}(p)=\bigcup\{\mathrm{cl}_s(q):q\in\mathrm{cl}_s(p)\}$.
  *Lemma 4*: Opp means opposite in a 4-cycle; the Opp-graph on the edges of one direction
  is a copy of $Q_{n-1}$; $\mathrm{cl}_s$ is its ball of radius $2^s$, stable after exactly
  $\lceil\log_2(n-1)\rceil$ updates; there are $n$ classes.
- **(P5) Subsets of directions,** built in $n$ steps: $2^n$ sets.
- **(P6) Subcubes.** For a base vertex $w$ and a set $A$ of directions, the set reachable
  from $w$ through edges of directions in $A$, built in $|A|\le n$ steps. *Lemma 5*: this
  gives all $3^n$ subcubes and their free sets.
- **(P7) Blocks and halves.** $\mathrm{blk}(C,D)=\{p\in D:p\text{ meets }C\}$ for $D$ not
  free in $C$; the two halves of $C$ along $m$ are the subcubes inside $C$ with free set
  $\mathrm{fr}(C)\setminus\{m\}$. *Lemma 6*: these are $E_D(C)$ and the halves of §3.1; the
  two faces of a block give the same block and the same data.

**Why every object is invariant.** Nothing here picks an element. Each stored family (EA,
$P$, the stars, the directions, the subcubes, the blocks) is defined by a formula or an
iteration without parameters, so it is fixed by every automorphism of the input. Each
stored function (pr, st, cl, fr, blk, the 2-sets of points, the entries) is defined the
same way, so it commutes with the automorphisms. In BGS this is automatic: an automorphism
of the input maps the run to itself, so every state is invariant and the set of active
objects is closed under automorphisms (BGS §4; Pago 2023 Prop. 3, as recorded in A-04 §1;
not re-read here). Single objects are not fixed. A point is swapped with the other point
of its block by a flip with odd intersection with the block; a tuple of $\nu_C$ has flip
orbit $2^k$. What makes them affordable is that their orbits stay inside families of
polynomial size: the orbit of $\nu_C$ under $\mathrm{Aut}(\mathfrak G^t)$ is the orbit of
$C$, of size $\binom nd2^{n-d}$; the points of all blocks number $2n3^{n-1}$. [derived,
A-04 §3.2 "Orbits"; that $\mathrm{Aut}(\mathfrak G^t)$ maps onto $\mathrm{Aut}(Q_n)$ and
consists of the maps $\rho_F\hat\pi$ with $\partial F=t+\pi t$ is derived in A-04 §1 and
not in Lean (§9).] The correctness of the program does not depend on this description of
the automorphism group: Theorems 1 and 2 are proved by following the run (§6).

**Pago's convention.** The extra edges $e_0e_1$ are the edges between two edge atoms,
and the formula P1 still defines the edge atoms when they are present (A-10 Lemma L1). So
$\varphi(x,y):=R'(x,y)\wedge\neg(x\in\mathrm{EA}'\wedge y\in\mathrm{EA}')$ defines the E1
relation on the same universe (Lemma L2). Conversely, the E1 graph plus the pairs $P$ of
P2 is Pago's graph (Lemma L3). So the two structures define each other by first-order
formulas without parameters, and have the same automorphism group. **[proved]** for L1,
L2, L4 with Theorem A; L3 rests on A-07 Lemmas 1, 2 (A-10 §3).

---

## 6. The program in outline

The program $\Pi$ is one rule: a conditional on the nullary dynamic function `mode`. The
modes are the von Neumann ordinals $0,\dots,14$, with M1 $=0=\emptyset$, so that the run
starts in M1 from the empty initial state. The full text is A-07 §4, lines "M1" to "M14",
with the terms SE, sp, Q, Cls, comp, prod and the join $J$ defined after the code.

| Modes | What is stored | Steps |
| --- | --- | --- |
| M1–M6 | EA (P1); pairs, GV (P2); pr, st, stars, $\tau$ (P3); $\mathrm{cl}_0$ (P4) | 6 |
| M7 | squaring of cl until stable; then the $n$ directions | $\lceil\log_2(n-1)\rceil+1$ |
| M8 | subsets of directions (P5) | $n+1$ |
| M9 | reachability sets; then the $3^n$ subcubes (P6) | $n+1$ |
| M10–M12 | free sets; blocks; direction, extent and half blocks of each block (P7) | 3 |
| M13a/M13b | round $r$: blocks of dimension $r-1$ get their split elements (M13a), then their two points by gluing (M13b); a final test | $2n+1$ |
| M14 | round $k$: subcubes of dimension $k-1$ get their entry by the join, with TheUnique over splits; then Output and Halt | $n+2$ |

The total is $T=5n+\lceil\log_2(n-1)\rceil+15$ steps, at most $N$ for $n\ge3$ (31 against
56 at $n=3$).

**Proof structure** (A-07 §4). Lemmas 7 and 8 are proved together by one induction on
the step number $i$. The hypothesis is that steps $1,\dots,i-1$ were consistent and wrote
exactly the values of a schedule (a table that lists, for each step, the mode and the
writes). Lemma 8 shows that the action at step $i$ is the scheduled one and is consistent.
Its consistency part uses Fact S: a point or a split element determines its block and its
direction, so no location is written twice with different values. Every use of TheUnique
is on a proved singleton (table "Uses of TheUnique", A-07 §4). In one subterm of Cls,
TheUnique of $\emptyset$ is evaluated and its value is discarded (BGS has no
short-circuit). **[proved]**

**Active objects** (A-07 §5.2). A table of 17 kinds of objects, from atoms and the 15
mode constants to blocks ($6d+4$ objects each for dimension $d\ge1$), entries and tuples.
Each row is at most $n^25^n$, the per-block row at most $4n^23^n$. The sum is at most
$20n^25^n\le20N^2$ for $n\ge3$ ($22500\le62720$ at $n=3$; for $n\ge4$ by
$4n^2\le3.2^n$ and $N^2\ge16^n/4$). **[proved]**

**Work inside a step.** BGS bound only steps and active objects. The number of
microsteps is polynomial for every PTime program (BGS §5.2, Theorem 1(2), p. 18).
Evaluated naively as written, the program costs $\Theta(N^3\log N)$ microsteps, dominated
by Four in M1. **[derived]**, not part of either theorem (A-07 §5.3).

**$\Pi_{\mathrm{lit}}$ for Pago's convention** (A-10 §3.5). Prepend one mode M0 that stores
$\mathrm{EA0}=\mathrm{EA}'$, shift the mode constants by one, and replace the term $N(x)$
by $\{y:R'(x,y)\wedge\neg(x\in\mathrm{EA0}\wedge y\in\mathrm{EA0})\}$. In A-07 the input
relation occurs only inside $N(x)$ (read in A-07, not re-derived; A-10 §8). By Lemma L4
the run is that of $\Pi$ on the translated input, one step later. One more step; at most
one more active object. **[proved]**

---

## 7. Relation to known work

All sources below were read by the repository's scouts and auditors at the places named
(A-08 §5, §10, §11.2, with read depths there). The comparisons are **[derived]**. The
version of A-08 that passed its fourth audit already named AGGP as the nearest source and
listed the five differences below. The sixth run of A-08, **not audited**, added: the
reading of PSS as a union over caterpillar bracketings, the two near devices of AGGP in
items 4 and 5, and the paragraph on reading the scheme off a published theorem.

**Block points and the split step: the hyperterms of Abu Zaid, Grädel, Grohe, Pakusa
2014** (MFCS 2014, LNCS 8634, pp. 50–62, doi 10.1007/978-3-662-44522-8_5; read pp. 1–12 in
full text of an authors' copy, not the LNCS pages). Definition 8 defines hyperterms and
their addition $Q\oplus R=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=0\}$, with shifted
forms; Lemma 10 gives their behaviour under shifts.
- Over $\mathbb Z_2$, $Q\oplus R$ and $(Q\oplus R)^{+1}$ are the two perfect matchings
  between $\{Q,Q^{+1}\}$ and $\{R,R^{+1}\}$. That is the split step of §3.3, with ordered
  pairs. Values add, as in Lemma B. Neither construction is told by the input which of
  the two objects is which.
- If one split direction is fixed for each subcube, a block point is a hyperterm over
  $\mathbb Z_2$ for $\sum_{e\in\beta}x_e$, bracketed by the halving tree, with unordered
  pairs (confirmed by the fourth audit of A-08).
- AGGP 2014 is the **nearest published source found** for the block points and the split
  step. Pakusa's dissertation (RWTH 2015, no DOI found), §5.2, is its thesis version.

**The union over decompositions: Pakusa, Schalthöfer, Selman.** CSL 2016 Definition 4
(p. 19:8) defines $\mu_M=\{\mu_{N,w}:N\uplus\{w\}=M\}$, a set over all one-vertex
decompositions, and p. 19:11 says that $\mu_M$ "can be computed by simultaneously using all
these decompositions". Same device in TOCL 2018 (Def. 5.4, 6.4, p. 7:12) and in
Schalthöfer's dissertation (Def. 5.11, 5.18, p. 99). Over $\mathbb Z_2$ this is a union
over all one-vertex (caterpillar) bracketings, with the two objects named by the input
($\tau_w$ against $\tilde\tau_w$). PSS §6 also has the entry as the set of all
combinations of the right parity.

**Exactly what differs.**
1. *Unordered pairs.* AGGP pair in order, fixed by the preorder. Here the pairs are
   unordered; this works because the two halves lie over disjoint atoms.
2. *All halving bracketings at once.* AGGP fix one bracketing by a preorder. PSS take the
   union over one-vertex splits, with objects named by the input. Here the union is over
   all halving splits of a subcube by direction, with objects not named by the input. One
   split direction per subcube, chosen, has orbit $n!$ under $\mathrm{Sym}_n$ (fourth
   audit of A-08, `checks/audit4_A-08_orbit_check.py`), which is not polynomial in $N$.
3. *The gluing* through quarter blocks. Needed only because of item 2. AGGP compare
   nothing across bracketings; PSS need no gluing because the input names the objects.
4. *The table over subcubes*, a family of $3^n$ sets closed under $\mathrm{Aut}(Q_n)$. The
   nearest device seen is AGGP's linearly ordered family of sets of colour classes
   (Def. 4, p. 6), processed in order with one accumulated set, not closed under the
   automorphisms, with no entry formed from two smaller ones.
5. *The equality join.* It requires the same point of the shared block on both sides and
   projects it out ($\exists p$). The nearest device seen is AGGP's join of constraint
   sets by union of equation systems (Def. 5(ii), p. 11), which has no projection;
   variables leave only by Gaussian elimination along the order.

**Searches.** For the union over all halving splits by direction, the gluing, the table
over subcubes and the equality join: **no source found after a search under:**
subcube(s), sub-cube, "dynamic programming" with choiceless, torsor, decompositions with
choiceless or Cai-Fürer-Immerman, "union over all" splits, halving. Places: arXiv
metadata, web search, the full text of 41 local PDFs, Zenodo, OpenAlex (metadata and full
text), DataCite; the full text of PSS TOCL 2018 and of the dissertations of Schalthöfer and
Pakusa under the terms subcube, cube, dynamic programming, all decompositions, "for some
(all)", union over, torsor, halv, parallel edges, decomposition; and the full text of
AGGP 2014. (A-08 §4 (s3), §11.2.)

For a CPT algorithm for the CFI query over unordered hypercubes in any presentation: no
source found after a search under: "choiceless polynomial time" with hypercube(s),
Cai-Fürer-Immerman with hypercube, CFI with hypercube(s), "CFI query" with choiceless, in
the same places (A-08 §4 (s1)). A search is not a proof of absence.

**Can the scheme be read off a published theorem?** No route was found. The AGGP and PSS
theorems need a preorder in the input, with small classes or Abelian colours; the natural
candidates (an order of the edges, a preorder of directions or subcubes, one bracketing
per subcube) all have orbits that are not polynomial in $N$. This covers the natural
routes only, not all reductions. [derived in the fourth audit of A-08, item 2c; restated
in A-08 §11.2, not audited as part of A-08.]

**Further related items** [sourced, A-08 §2.9, §5].
- Lichter, Schweitzer (arXiv 2205.14003v3, Corollary 64, p. 74): CPT with witnessed
  symmetric choice defines the CFI query over every class of base graphs with
  CPT-distinguishable orbits. That $\{Q_n\}$ has this property is **[derived]** in A-08
  §2.9; the change of presentation is not checked. This concerns a stronger logic.
- Pago's withdrawn preprint arXiv 2107.03778v1, Theorem 5.4, decides the query given a
  suitable tree XOR circuit. The scheme uses no single tree. The theorem is not restated
  in the later works opened.

**An unreleased result named in a 2026 deposit.** M. Liston, "Choiceless polynomial time
on graphs of maximum degree three: finite-field linear algebra versus canonical towers",
Zenodo, November 2026, doi 10.5281/zenodo.24048226 (read pp. 1, 12, 30, 31, 33 in full
text, and the text files of its archive; A-08 §2.8(a)). Page 33 and its README refer to "a
different result of the program (the CFI query over hypercubes)". A check script of the
deposit cites a "Hypercube referee, Section 8.2" report and checks small uncoloured CFI
graphs over $Q_m$, $m\le3$, in a presentation with one pair per edge end. The result itself
is not in the deposit. Its statement, direction, logic and status are not given. The
deposit states that its proofs were produced by automated systems and that there has been
no refereeing by a person (p. 1).

---

## 8. Why the lower bounds of Pago 2023 do not apply

**This section is [derived] and unaudited.** It condenses
`.wt/h/notes/h/H-06-def19-on-the-program.md` (one run, not audited), which rests on the
proved objects and on Pago 2023 (arXiv 2302.05426v1) read in full text at §3.2, §4
(Def. 17, Def. 19), Thm 21 to Thm 31 with proofs, Lemma 65, Thm 67, and on the
dissertation, Def. 8.2.2 and 8.2.4, pp. 146–149.

**The hypothesis.** Theorems 1, 31 and 67 of Pago 2023 assume a **CFI-symmetric**
program: by Def. 19 it activates a CFI-symmetric set $\mu$ "(and this set $\mu$ is
necessary for deciding the CFI-query)". Theorems 1 and 67 also assume super-symmetry. The
proof of Thm 31 uses the clause as: some activated CFI-symmetric set has large support
(Thm 29); over hypercubes $\Omega(2^n/n^{1.5})$. The dissertation calls the clause "not
very precise" (p. 148).

**What H-06 finds.**
- Def. 17 holds, among the activated sets of $\Pi_{\mathrm{lit}}$, exactly for: $\emptyset$,
  edge atoms, the gadget sets $\tau_v$, the entries of 1-subcubes, the points of blocks of
  dimension at most 1, and the split elements of blocks of dimension 1 and 2. Their
  CFI-supports have at most $2(n-1)$ edges, so their supports in Pago's sense are at most
  $3n-2$ (Lemma 65).
- The mechanism: a point of a block of dimension $d$ is the union of its $d$ split
  elements, which all flip together. For even $d\ge2$ a flip with odd intersection moves
  an even number of components and moves the point, so condition (1) of Def. 17 fails.
  Every larger object contains such points. (A-04 §4, check 7, computed; H-06 §3.)
- So under the support reading the program is **not** CFI-symmetric. Every activated set
  of large support fails Def. 17, at every $n\ge3$; and the CFI-symmetric ones have
  support at most $3n-2=o(2^n/n^{1.5})$. The premise of Thm 31 fails, and the theorem
  says nothing about this program. There is no contradiction.
- Under the literal counterfactual reading ("could not succeed without $\mu$"), $\tau_v$
  might count as necessary. Then the proof of Thm 31 fails at its first sentence for this
  program, because no activated CFI-symmetric set has large support. This reading is not
  decided.
- Computed exactly for every active object, $n=3..7$, one even and one odd input each
  (`checks/H-06_def17_on_program.py`, logs), 0 mismatches with the table of H-06 §3.

**Corrections to the record, unaudited.** H-06 finds that condition (2) of Def. 17 fails
for entries already at dimension 2 (A-04 §4 says dimension 3). It also finds that the stored
set GV of all gadget vertices, read as a set of neighbourhoods, has flip orbit $2^{2^n-1}$;
A-04 §3.2 says every activated object has flip orbit at most $2^n$. Neither point touches
Theorems 1 and 2.

**Not checked.** The symmetric-basis class of Pago's Theorems 32 and 33; whether the
program is CFI-symmetric in the sense of the dissertation's Def. 8.2.4 under its
"necessary" clause; Pago's Corollary 3 concerns preorders, and the program builds none.

---

## 9. Evidence and its limits

**Audits** (files in `ledger/` of branch `team/a` unless named).
- A-04 (scheme): two audits, both pass. `2026-12-07-A-04-auditor-1.md` checked Lemma A,
  Lemma B and the theorem line by line and with its own graph-only implementation,
  $n=2..7$. `2026-12-07-A-04-auditor-2.md` wrote an independent procedure on the bare
  input (`checks/audit_A-04_impl_procedure.py`; run for $n=3..8$ as A-04 §7 records; the
  audit's own tests $n\le7$).
- A-07 (program and bounds): three audits. The first failed on a work bound that is not
  part of the theorem; the second and third passed. The second ran an independent
  interpreter with a strict clash rule, $n=3..7$ (`checks/audit2_A-07_interpreter.py`).
  The third checked the schedule, $n=3..7$, and the step tiling for $n\le400$. Chair's
  ruling: proved (`ledger/2026-12-07-A-07-chair-1.md`).
- A-10 (conventions): two audits, both pass, each with its own generators
  (`checks/audit_A-10_independent.py`: translation $n=2..8$, runs $n=3..7$;
  `checks/audit2_A-10_independent.py`: $n=3..6$). Theorem A ruled proved.
- A-08 (search): four audits (fail, pass, fail, pass). The sixth run, which restates §6
  and adds §14, is not audited.
- H-06 and A-09: not audited.

**Implementations.** The program has been run as a state machine on the bare input with
BGS semantics (all updates of a step computed on the old state and fired at once; an
inconsistent action refused): `checks/A-07_bgs_program.py`, $n=3..7$, both parities, step
counts equal to the formula, 0 clashes, 0 TheUnique failures, every entry and every point
equal set for set to the reference procedure. In Pago's convention:
`checks/A-10_literature_convention.py`, $n=3..6$ (and route (b) at $n=2$). The scheme
from coordinates: `checks/A-04_hypercube_dp.py`, $n=2..7$. The largest $n$ run on the bare
input is 8 (reference procedure) and 7 (the program). **[computed]** Small cases decide
nothing for all $n$; Lemmas A, B and 1–8 carry the theorems.

**Lean** (`.wt/l/ledger/2026-12-07-L-06-auditor-3.md`, pass; Lean 4.36.0, mathlib
v4.36.0). 48 of 50 statements are free of `sorry`, with axioms `propext`,
`Classical.choice`, `Quot.sound`.
- *Checked:* the objects of §3, built from cube coordinates and labellings; Lemma A in
  full (two points, the flip clause, the cube clause); Lemma B in full; the theorem of
  the scheme (`accepts_iff`) for every $n$ and every charge; the sizes (vertices, edges,
  atoms, $3^n$ subcubes, $n3^{n-1}$ blocks, $|\tau_v|=2^{n-1}$, $|\nu_C|=2^{k-1}$, the sum
  $5^n-4^n-1$); equivariance under every flip and every map $x\mapsto a+x\circ\sigma^{-1}$
  (the listed cube automorphisms); for every $\rho_F\hat\pi$ with $\partial F=t+\pi t$, that
  it fixes the input and maps $\nu^t_C$ to $\nu^t_{\pi C}$ for every $C$.
- *Not checked:* the choiceless program (preprocessing, the BGS rule, the 2-sets built
  without labellings, the gluing step); counts in the model (transitive closures, the
  $O(5^n)$ closure bound, active objects, steps, work); the automorphism group (that every
  automorphism of the input is some $\rho_F\hat\pi$, the open statement
  `exists_eq_flipAtom_comp_cubeAut`; that every automorphism of $Q_n$ is a listed one; the
  lift of every $\pi$); Pago's convention; Proposition 3.1.

**Limits.**
- All audits, implementations and formal proofs were made by automated agents of one
  kind. **No person has read the proof.**
- The program is written in a readable notation with defined abbreviations, not in the
  literal syntax of BGS §4.4–4.5. The expansions are routine but not written (A-07 §7).
- The transfer to Pago's form of CPT is not verified (§1).
- This note itself is a condensation, not audited (see the hand-in).

---

## 10. Questions for the reader

From A-08 §6, as restated in its sixth run (not audited).
1. **Relation to two published devices.** Do you read the block points as hyperterms over
   $\mathbb Z_2$ (AGGP 2014) formed over all halving bracketings at once? Is that a known
   variant? Is the gluing through quarter blocks known, or implied by a known lemma? Does
   the scheme follow from AGGP Theorem 14, Theorem 18 or Corollary 19, or from the
   theorems of PSS, by an argument you know?
2. **Correctness and resources.** Is the program of A-07 correct in the convention of E1
   for $n\ge3$, and within the step and object bounds of CPT without counting, including
   the preprocessing?
3. **Presentation.** Which presentation do you mean when you state the question open? Are
   the presentations (with the edge inside each pair; without it; the 1992 one) equivalent
   for CPT over unordered hypercubes, without counting, and by what reduction?
4. **Lower bounds.** Would the scheme contradict a known lower bound: Pago 2023 Theorems
   67 and 68; the support lower bound of DRR 2008 as used in the dissertation's Theorem
   6.2.7; Pago 2401.07147 Corollary 3 and its remark for CFI graphs? Is any object of the
   scheme a preorder with small classes in another form?
5. **Known or not.** Is this program, or another CPT algorithm for the CFI query over
   unordered hypercubes in any presentation, known to you, in print or not? (See the
   deposit of §7.)
6. **Class membership.** Is the program CFI-symmetric in the sense of the dissertation's
   Definition 8.2.4, given its "necessary" clause? Does it bear on the speculation of
   p. 149? Does it have the symmetric basis property of 2302.05426, Theorems 32 and 33?
7. **CPT with witnessed symmetric choice.** Do hypercubes satisfy the hypothesis of
   Lichter, Schweitzer, Corollary 64, and does it carry over to the presentation used?
8. **The withdrawn preprint.** Is the tree-circuit upper bound of arXiv 2107.03778v1,
   Theorem 5.4, still held to be correct, and where is it stated now?

---

## 11. Outlook (unaudited)

**[derived], not audited** (`notes/a/A-09-which-base-graphs.md`). A-09 abstracts the
properties of $Q_n$ that the scheme uses into a *split system*: an edge labelling and an
invariant family of vertex sets closed under halving, such that every boundary falls into
$O(\log N)$ label classes and the labels of a cut never occur on the boundary of the
parent, with a connectivity axiom in place of commuting splits. It states that the scheme
then runs on CFI graphs over any class of base graphs of minimum degree at least 3 (and
triangle-free or of minimum degree at least 4) that carries such a system definably. Its
generalized gluing is not written as program text.

---

## 12. Points for the referee

The writer of this note followed every proof step of §4 and §5 at the level of the notes
cited, and wrote out the gluing proof of §4.2 from the sketch in A-04. No step was found
that could not be followed. The following places rest on reading or on a remark rather
than on a written check, and deserve attention.
1. **The gluing proof** of §4.2 is written here in more detail than in A-04 §3.2, where it
   is one sentence ("This set is the set of the 8 transversals …") confirmed by the first
   audit and by computation. The version here is not audited.
2. **Concrete syntax.** The program is in a readable notation. That the input relation
   occurs only inside $N(x)$, which the translation to Pago's convention needs, was read
   in A-07, not re-derived from concrete BGS syntax (A-10 §8).
3. **Pago's form of CPT.** Theorem 1 is for BGS PTime programs without counting. That it
   gives a CPT sentence in Pago's form (one polynomial; total size of transitive
   closures; with counting) is plausible and not verified.
4. **The automorphism group.** The description $\mathrm{Aut}(\mathfrak G^t)=\{\rho_F\hat\pi:\partial F=t+\pi t\}$
   for $n\ge3$ is derived from A-07 Lemmas 1–3 and is not in Lean. Theorems 1 and 2 do not
   use it; the orbit statements of §5 and the comparison with Pago's definitions do.
5. **Two unaudited corrections of A-04 §3.2 and §4** by H-06 (§8): the flip orbit of the
   stored set GV, and the dimension at which Def. 17 (2) fails. They bear on the
   comparison with Pago's definitions only.
6. **Theorem B** ($n\ge2$ in Pago's convention) rests at $n=2$ on a reading that the proofs
   of A-07 Lemmas 3–8 and A-04 Lemmas A, B do not use $n\ge3$. It is not part of the
   ruling.
7. **Sources.** Every statement of a source in this note is relayed from A-08, A-10 and
   H-06, which record the read depths. None was re-read for this note.

---

## References

Read depths are those recorded in the notes named; none was re-read for this note.

- Abu Zaid, Grädel, Grohe, Pakusa, MFCS 2014, doi 10.1007/978-3-662-44522-8_5: pp. 1–12
  of an authors' copy, full text (A-08 §11.2).
- Blass, Gurevich, Shelah 1999, arXiv math/9705225: §2.4, §4.1–4.8, §5.1, §5.2 Thm 1,
  full text (A-07 §1, §5.3).
- Cai, Fürer, Immerman 1992, doi 10.1007/BF01305232: §6, author copy pp. 16–18 (A-10 §1.3).
- Dawar, Pago 2024, doi 10.1145/3665453.3665459: printed pp. 35, 39–44, 51–56 (A-10 §7.3;
  A-08 §2.5).
- Dawar, Richerby, Rossman 2008, doi 10.1016/j.apal.2007.11.011: author copy pp. 3, 6–7,
  12, 31–32 (A-10 §7.1).
- Lichter, Schweitzer, arXiv 2205.14003v3: pp. 1, 6, 16–17, 72–74, 78 (A-08 §2.9).
- Liston 2026, Zenodo doi 10.5281/zenodo.24048226: pp. 1, 12, 30, 31, 33 and archive text
  files (A-08 §2.8(a)).
- Pago, arXiv 2107.03778v1 (withdrawn): pp. 1–3, 11, 12, 15–17, 22, 24, 32 (A-08 §2.2).
- Pago 2021, arXiv 2401.07147 (CSL 2021, doi 10.4230/LIPIcs.CSL.2021.33): pp. 1–6,
  33:4–33:6 (A-08 §2.1, §11.1).
- Pago 2023, arXiv 2302.05426v1 (MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73): §3, §3.1,
  §3.2, §4, Thm 1, 2, 21–31, 65–67, pp. 47–48, 59–61 (A-10 §1.1; A-08 §2.3; H-06 §1).
- Pago 2023, dissertation, doi 10.18154/RWTH-2023-08153: pp. 3, 8, 21–25, 28–29, 89–92,
  96–97, 113–114, 136–137, 143, 146–149, 187–188, 210–212 (A-10 §1.2; A-08 §2.4; H-06 §1).
- Pago, ESSLLI 2025 slides (no identifier): lectures 1–5 (A-08 §2.6).
- Pakusa, dissertation, RWTH 2015 (no DOI found): the pages listed in A-08 §10.2.
- Pakusa, Schalthöfer, Selman, CSL 2016, doi 10.4230/LIPIcs.CSL.2016.19: pp. 19:1–19:11;
  TOCL 2018, doi 10.1145/3154456: pp. 7:1–7:14, 7:24–7:26 (A-08 §2.7, §10.2).
- Schalthöfer, dissertation, doi 10.18154/rwth-2020-00549: the pages listed in A-08 §10.2.
