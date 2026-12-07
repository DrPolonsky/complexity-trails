# A-07. The choiceless program for the scheme of A-04

Builder note, 7 Dec 2026. Status: **derived** throughout; an audit decides. The objects
and their correctness are those of `notes/a/A-04-hypercube-dp.md` (Lemmas A and B and the
Theorem of its part 3.2). Two audits passed them:
`ledger/2026-12-07-A-04-auditor-1.md` and `ledger/2026-12-07-A-04-auditor-2.md`. This note
adds four things:
- the model;
- the input convention and range;
- a preprocessing without choices and without counting, with proofs;
- the program as a rule of the model, with bounds on steps, active objects and work.

A run of the program as a state machine on the bare input is in
`checks/A-07_bgs_program.py`, log `checks/A-07_bgs_program.log`.

## 1. The model (Blass, Gurevich, Shelah 1999)

Source: arXiv math/9705225, local copy
`sources/pdf/Blass-Gurevich-Shelah-1999-choiceless-polynomial-time-arXiv-math9705225.pdf`.
Read in full text: §2.4 (p. 7), §4.1 to §4.8 (pp. 11–16) and §5.1 (pp. 16–17). Page
numbers are those printed in the copy.

- **Vocabulary (§4.1, p. 11).** It has four parts:
  - logic names: $=$, true, false, the Boolean operations;
  - set-theoretic names: $\in$, $\emptyset$, Atoms, $\bigcup$, TheUnique, Pair;
  - input names, all relational and static;
  - dynamic names, including the nullary predicates Halt and Output.
- **States (§4.2, pp. 11–12).** The base set is $\mathrm{HF}(X)$ over a finite set $X$ of
  atoms.
  - $\bigcup$ of a set is the union of its set elements.
  - TheUnique$(a)$ is the element of $a$ if $a$ is a singleton, and $\emptyset$
    otherwise.
  - $\mathrm{Pair}(a,b)=\{a,b\}$.
  - Input predicates hold of atoms only.
  - A dynamic function has finite extent: the set of tuples where its value is not
    $\emptyset$.
- **Terms (§4.4, p. 13).** Variables and function applications are terms. So is the
  comprehension $\{t(v):v\in r:g(v)\}$, with $g$ Boolean and $v$ not free in $r$.
- **Rules (§4.5, pp. 13–14).** Skip; update $f(\bar t):=t_0$; conditional; do-forall
  $v\in r$. Parallel composition $R_0;R_1$ is an abbreviation.
- **Semantics (§4.6, pp. 14–15).** A rule denotes a set of updates, evaluated in the
  current state. A consistent set is fired all at once; an inconsistent set does
  nothing.
- **Runs (§4.7, pp. 15–16).** A program is a rule without free variables. A run
  iterates the rule from the initial state, where every dynamic function is empty, until
  Halt holds.
- **Counting (§4.8, p. 16).** Card is an extension. **It is not used here**: the program
  is a program of $\widetilde{\mathrm{CPT}}$ without counting.
- **Choiceless PTime (§5.1, pp. 16–17).**
  - An object is *critical* at a state if it is one of the following: an atom, $0$ or
    $1$, a value of a dynamic function, or a component of a location where a dynamic
    function is not $\emptyset$.
  - It is *active* if it lies in $\mathrm{TC}$ of a critical object.
  - **PTime program (p. 17, as the source has it, in my words).**
    - A PTime (bounded) program is a triple $\bar\Pi=(\Pi,p(n),q(n))$: a program $\Pi$
      and two integer polynomials $p,q$.
    - The run of $\bar\Pi$ on an input structure $I$ of size $n$ is the longest initial
      segment $\rho$ of the run of $\Pi$ on $I$ whose length is at most $p(n)$ and in
      which the number of active objects is at most $q(n)$.
    - $\bar\Pi$ accepts (rejects) $I$ if this segment halts with Output true (false) in
      its final state.
    - So the bounds do not abort an otherwise correct run. They cut the run, and a cut
      run that has not halted neither accepts nor rejects.
    - For the Theorem below it suffices that the full run of $\Pi$ on every input in
      $K_0\cup K_1$ halts within both bounds. Then the segment is the whole run.
  - A pair $(K_1,K_2)$ of disjoint classes is $\widetilde{\mathrm{CPTime}}$ separable if
    some PTime program accepts every structure in $K_1$ and rejects every structure in
    $K_2$ (p. 17).
  - Values of terms that are never stored are not active. BGS bound "macrosteps" only
    (p. 17). Part 5.3 below also bounds the work inside a step, because audit 2 (D4)
    asked for it.

**Abbreviations used below (derived; each expands to a term of §4.4).**
- $\exists v\in r\,g(v)$ abbreviates $\{v:v\in r:g(v)\}\ne\emptyset$, and $\forall$ is
  its dual.
- $x\cup y=\bigcup\mathrm{Pair}(x,y)$; $\{x\}=\mathrm{Pair}(x,x)$;
  $x\cap y=\{z:z\in x:z\in y\}$; $x\setminus y=\{z:z\in x:\neg z\in y\}$;
  $x\subseteq y$ is $\forall z\in x\,(z\in y)$.
- A comprehension over two variables is $\bigcup$ of a comprehension of comprehensions.
- **TheUnique** is applied only to sets proved to be singletons. The proof for each use
  is in the table "Uses of TheUnique" after Lemma 8 (§4). Some rest on A-04 Lemmas A and
  B, not on the lemmas of this note. The script counts failures; there were none.
- Modes are distinct constants built from $\emptyset$ ($0,1,\{1\},\dots$). The program
  is one rule, a conditional on the nullary dynamic function `mode`.

## 2. Input and range

**Input convention.** The CFI graph of `STATE.md` E1, as a structure $(U,R)$:
- $U$ is a set of atoms;
- $R$ is one symmetric binary input relation;
- there is no edge between $e^0$ and $e^1$, and there are no colours, no order and no
  gadget partition.

Pago's convention (with the $e^0e^1$ edge) is not treated here.

**Size.** $N=|U|=2^n(n+2^{n-1})$; $|E|=n2^{n-1}$ edges, $2^{2n-1}$ gadget vertices.

**Range: $n\ge3$.**
- For $n=2$ the uncoloured graph is 2-regular: one 16-cycle or two 8-cycles. A rotation
  swaps edge atoms and gadget vertices, so no choiceless definition separates them.
  (Audit 2, D1: confirmed by reading; the query at $n=2$ is connectivity.)
- $n=1$ is excluded too. There the atom degrees depend on $t$.

**Classes.** $K_0$ is the class of structures isomorphic to $\mathfrak G^t$ over $Q_n$,
$n\ge3$, with $\sum_vt(v)=0$; $K_1$ is the same with $\sum_vt(v)=1$.

## 3. Preprocessing: definitions and proofs

**Kind of definition** (wording corrected after the first audit, D7).
- (P1), (P2), (P3) and (P7) are first-order formulas or terms over the stored data.
- (P4), (P5) and (P6) are **iterations** over several steps: a fixed point by squaring,
  the power set of the directions ($2^n$ new sets), and reachability.
- All seven use no choice and no counting. P4 to P6 are not first-order.

Write $N(x)=\{y:y\in\mathrm{Atoms}:R(x,y)\}$.

Facts about $\mathfrak G^t$ used below, all from E1:
- The graph is bipartite: edge atoms on one side, gadget vertices on the other.
- A gadget vertex $v^X$ has exactly one neighbour in each pair $e^*$, $e\in E(v)$, so
  degree $n$.
- An edge atom $e^b$, $e=uv$, is adjacent to the gadget vertices $u^X$ and $v^Y$ with
  $[e\in X]=[e\in Y]=b$. For $n\ge2$ there are $2^{n-2}$ at each end, so the degree is
  $2^{n-1}$.
- $Q_n$ is simple, triangle-free and $n$-regular.

**(P1) Edge atoms.**
$\mathrm{EA}=\{x\in\mathrm{Atoms}:\ \mathrm{Four}(x)\wedge\exists y,z\in N(x)\,(y\ne z\wedge N(y)\cap N(z)=\{x\})\}$.
(Wording corrected after the first audit, D7: the formula is $\exists\forall$, because the
equation $N(y)\cap N(z)=\{x\}$ contains a universal quantifier. It is first-order and uses
no counting.) Here $\mathrm{Four}(x)$ says that $x$ has four pairwise distinct
neighbours: an existential
formula, not a count.

*Lemma 1 ($n\ge3$).* $\mathrm{EA}$ is the set of edge atoms.

*Proof.*
- Let $x=e^b$ with $e=uv$. Its degree is $2^{n-1}\ge4$. Take a neighbour $y$ of the form
  $u^X$ and a neighbour $z$ of the form $v^Y$. $N(y)$ holds atoms of edges at $u$, and
  $N(z)$ atoms of edges at $v$. The only common edge is $e$, and both are adjacent to
  $e^b$ only. So $N(y)\cap N(z)=\{x\}$.
- Let $x=v^X$. For $n=3$ its degree is $3$, so Four fails. For $n\ge4$ take two
  neighbours $y=e^b$ and $z=f^c$, which are distinct, so $e\ne f$ and both are at $v$.
  - Every $v^{X'}$ with $[e\in X']=b$, $[f\in X']=c$ and $|X'|\equiv t(v)$ is a common
    neighbour. There are $2^{n-3}\ge2$ of them.
  - So $N(y)\cap N(z)\ne\{x\}$. $\square$

**(P2) Pairs.** Let $M(x)=\bigcup\{N(g):g\in N(x)\}\setminus\{x\}$, and
$P=\{\{x,y\}:x,y\in\mathrm{EA},\ x\ne y,\ M(x)=M(y)\}$.

*Lemma 2 ($n\ge3$).* $P=\{e^*:e\in E\}$.

*Proof.*
- **The set $M(e^b)$**, for $e=uv$:
  - It is the set of atoms of the edges in
    $\mathrm{adj}(e)=(E(u)\cup E(v))\setminus\{e\}$.
  - For $f\in E(u)\setminus\{e\}$ both atoms of $f$ occur. Fix $[e\in X]=b$ and choose
    $[f\in X]$ freely. The parity is then adjusted on a third edge at $u$, which exists
    because $n\ge3$.
  - Neither atom of $e$ occurs: $e^{1-b}$ is not adjacent to any neighbour of $e^b$.
- **So $M(e^0)=M(e^1)$.**
- **Conversely, let $e\ne f$**, and suppose $M(e^b)=M(f^c)$. Then
  $\mathrm{adj}(e)=\mathrm{adj}(f)$, since both are read off as the edges with both atoms
  present.
  - If $f$ is adjacent to $e$, then $f\in\mathrm{adj}(e)=\mathrm{adj}(f)$. This is
    impossible.
  - Otherwise all $n-1\ge2$ edges $uw$, $w\ne v$, meet $f=u'v'$, so each $w\in\{u',v'\}$.
    Then $u$ is adjacent to both $u'$ and $v'$, and $u,u',v'$ is a triangle. This is
    impossible.
- So distinct edges give distinct sets. $\square$

**(P3) Pair of an atom, stars, base vertices, gadgets.**
- $\mathrm{pr}(a)=\mathrm{TheUnique}\{p\in P:a\in p\}$ for $a\in\bigcup P$.
- $\mathrm{GV}=\mathrm{Atoms}\setminus\mathrm{EA}$.
- $\mathrm{st}(g)=\{\mathrm{pr}(a):a\in N(g)\}$ for $g\in\mathrm{GV}$.
- $V_b=\{\mathrm{st}(g):g\in\mathrm{GV}\}$.
- $\tau(w)=\{N(g):g\in\mathrm{GV}:\mathrm{st}(g)=w\}$ for $w\in V_b$.

*Lemma 3.*
- $\mathrm{st}(v^X)=\{e^*:e\in E(v)\}$, the star of $v$.
- $v\mapsto\mathrm{star}(v)$ is injective, because two vertices of $Q_n$ ($n\ge2$) do not
  have the same set of incident edges.
- So $V_b$ represents $V(Q_n)$, and $\tau(\mathrm{star}(v))$ is the set of neighbourhoods
  of the gadget vertices at $v$. This is the leaf $\tau_v^t$ of A-04.

*Proof.* Immediate from P1, P2 and the facts above. $\square$

**(P4) Base edges, ends, directions.**
- Base edges are the pairs $p\in P$, with $\mathrm{ends}(p)=\{w\in V_b:p\in w\}$ (two
  elements).
- Base adjacency: $w\sim w'$ iff $w\ne w'$ and $w\cap w'\ne\emptyset$.
- $\mathrm{Opp}(p,q)$ iff $\mathrm{ends}(p)\cap\mathrm{ends}(q)=\emptyset$ and every
  $a\in\mathrm{ends}(p)$ is adjacent to some $c\in\mathrm{ends}(q)$.
- Directions: $\mathrm{cl}_0(p)=\{p\}\cup\{q\in P:\mathrm{Opp}(p,q)\}$ and
  $\mathrm{cl}_{s+1}(p)=\bigcup\{\mathrm{cl}_s(q):q\in\mathrm{cl}_s(p)\}$, until stable.
  Then $\mathrm{Dirs}=\{\mathrm{cl}(p):p\in P\}$.

*Lemma 4 ($n\ge2$).*
- $\mathrm{Opp}(p,q)$ iff $p,q$ are opposite edges of a 4-cycle.
- The stable value $\mathrm{cl}(p)$ is the set of edges with the direction of $p$.
- It is reached after at most $\lceil\log_2(n-1)\rceil$ squaring steps.
- $|\mathrm{Dirs}|=n$.

*Proof.*
- **Opp.** Let $p=ab$ and $q$ be disjoint, with $a\sim c$ and $b\sim c'$ for some
  $c,c'\in\mathrm{ends}(q)$. If $c=c'$, then $a,b,c$ is a triangle, so $c\neq c'$, and
  $a,b,c',c$ is a 4-cycle. Conversely, opposite edges of a 4-cycle satisfy Opp.
- **4-cycles of $Q_n$.** They are exactly $x,x+e_j,x+e_j+e_m,x+e_m$. So opposite edges
  have the same direction.
- **The Opp-graph on the $j$-edges.** It is isomorphic to $Q_{n-1}$: the edge at $x$ is
  joined to the edge at $x+e_m$, $m\ne j$. It is connected, of diameter $n-1$.
- **Squaring.** $\mathrm{cl}_s(p)$ is the ball of radius $2^s$ in this graph.
- **Exact count** (added after the first audit). Every vertex of $Q_{n-1}$ has
  eccentricity $n-1$, attained at its antipode. So a ball of radius $r<n-1$ is never the
  whole graph, and $\mathrm{cl}_{s+1}\ne\mathrm{cl}_s$ as long as $2^s<n-1$.
  Stability comes exactly after $\lceil\log_2(n-1)\rceil$ updates. $\square$

**(P5) Subsets of directions.** $\mathrm{PD}_0=\{\emptyset\}$ and
$\mathrm{PD}_{s+1}=\mathrm{PD}_s\cup\{A\cup\{D\}:A\in\mathrm{PD}_s,D\in\mathrm{Dirs}\}$,
until stable. $\mathrm{PD}_s$ is the set of subsets of size at most $s$. It is stable at
$s=n$, with $2^n$ elements.

**(P6) Subcubes.**
- $R_0(w,A)=\{w\}$ and
  $R_{s+1}(w,A)=R_s(w,A)\cup\bigcup\{\mathrm{ends}(p):p\in\bigcup A:\mathrm{ends}(p)\cap R_s(w,A)\ne\emptyset\}$,
  until stable.
- $\mathrm{SC}=\{R(w,A):w\in V_b,A\in\mathrm{PD}\}$.
- $\mathrm{fr}(C)=\{D\in\mathrm{Dirs}:\exists p\in D\ \mathrm{ends}(p)\subseteq C\}$.

*Lemma 5.*
- $R(w,A)$ is the subcube through $w$ with free set $A$. It is stable after at most
  $|A|\le n$ steps (its diameter).
- $\mathrm{SC}$ is the set of all $3^n$ subcubes.
- $\mathrm{fr}(C)$ is the free set of $C$: an edge of direction $D$ inside $C$ exists iff
  $D$ is free.

*Proof.* Reachability within the edges of the directions in $A$; a subcube with free set
$A$ has diameter $|A|$. $\square$

**(P7) Blocks, extents, halves.**
- For $C\in\mathrm{SC}$, $D\in\mathrm{Dirs}\setminus\mathrm{fr}(C)$:
  $\mathrm{blk}(C,D)=\{p\in D:\mathrm{ends}(p)\cap C\ne\emptyset\}$. This is $E_D(C)$ of
  A-04.
- $\mathrm{BL}=\{\mathrm{blk}(C,D)\}$.
- For $\beta\in\mathrm{BL}$:
  - $\mathrm{dr}(\beta)=\mathrm{TheUnique}\{D\in\mathrm{Dirs}:\beta\subseteq D\}$;
  - $K(\beta)=\bigcup\{\mathrm{ends}(p):p\in\beta\}$;
  - $\mathrm{ex}(\beta)=\mathrm{fr}(K(\beta))\setminus\{\mathrm{dr}(\beta)\}$.
- For $C\in\mathrm{SC}$ and $m\in\mathrm{fr}(C)$:
  $\mathrm{halves}(C,m)=\{H\in\mathrm{SC}:H\subseteq C,\ \mathrm{fr}(H)=\mathrm{fr}(C)\setminus\{m\}\}$.
- For $m\in\mathrm{ex}(\beta)$:
  $\mathrm{hv}(\beta,m)=\{\{p\in\beta:\mathrm{ends}(p)\subseteq H\}:H\in\mathrm{halves}(K(\beta),m)\}$.

*Lemma 6.*
- $K(\beta)$ is the $(d+1)$-subcube $C\cup(C+e_D)$, so it lies in SC.
- $\mathrm{ex}(\beta)$ is the free set $D(C)$ of either face.
- $\mathrm{halves}(C,m)$ has exactly two elements, the halves of $C$ along $m$.
- $\mathrm{hv}(\beta,m)$ is the 2-set of the half blocks of $\beta$ along $m$.
- $\mathrm{blk}(C,D)=\mathrm{blk}(C+e_D,D)$. The two faces give the same block, with
  the same data.

*Proof* (written out after the first audit, D3).

*Coordinates.* By Lemmas 3, 4 and 5, identify:
- $V_b$ with $\{0,1\}^n$, and the pairs with the edges $\{x,x+e_j\}$;
- the direction $j$ with $\{\{x,x+e_j\}:x\in\{0,1\}^n\}$;
- each $C\in\mathrm{SC}$ with $S(a,A)=\{x:x_i=a_i\text{ for }i\notin A\}$, where
  $\mathrm{fr}(S(a,A))=A$;
- $\mathrm{ends}(\{x,x+e_j\})$ with $\{x,x+e_j\}$.

Let $C=S(a,A)$, $j\notin A$, $\beta=\mathrm{blk}(C,j)$, $d=|A|$.

1. **$\beta=E_j(C)$.** An edge $\{y,y+e_j\}$ meets $C$ iff $y\in C$ or $y+e_j\in C$. Since
   $j\notin A$, the two ends differ in a coordinate outside $A$, so exactly one end lies
   in $C$. Hence $\beta=\{\{x,x+e_j\}:x\in C\}=E_j(C)$, and $|\beta|=2^d$.
2. **$\mathrm{blk}(C+e_j,j)=\beta$.** The map $x\mapsto x+e_j$ is a bijection
   $C\to C+e_j$, and $\{x,x+e_j\}=\{y,y+e_j\}$ with $y=x+e_j$. Everything else (dr, $K$,
   ex, hv) is defined from $\beta$ alone. So the two faces give the same data.
3. **$\mathrm{dr}(\beta)=j$.** We have $\beta\subseteq j$. Direction classes are disjoint
   and $\beta\ne\emptyset$, so no other direction contains $\beta$. The set under
   TheUnique is $\{j\}$.
4. **$K(\beta)$.** $K(\beta)=\bigcup_{x\in C}\{x,x+e_j\}=C\cup(C+e_j)=S(a,A\cup\{j\})$,
   a subcube. So $K(\beta)\in\mathrm{SC}$ by Lemma 5, and $\mathrm{fr}(K(\beta))=A\cup\{j\}$.
5. **$\mathrm{ex}(\beta)=A$.** $\mathrm{ex}(\beta)=(A\cup\{j\})\setminus\{j\}=A$, since
   $j\notin A$. This is the free set of either face, and $|\mathrm{ex}(\beta)|=d$.
6. **$\mathrm{halves}(C',m)$ has two elements.** Take $C'=S(a',A')$ and $m\in A'$.
   - An $H\in\mathrm{SC}$ with $\mathrm{fr}(H)=A'\setminus\{m\}$ is $S(b,A'\setminus\{m\})$.
   - It lies in $C'$ iff $b_i=a'_i$ for $i\notin A'$.
   - So $H$ is determined by $b_m\in\{0,1\}$:
     $H=C'^{c}_m=\{x\in C':x_m=c\}$, $c=0,1$. These are two distinct subcubes.
   - So $\mathrm{halves}(C',m)=\{C'^0_m,C'^1_m\}$.
7. **$\mathrm{hv}(\beta,m)$, for $m\in\mathrm{ex}(\beta)=A$.**
   - Apply 6 to $C'=K(\beta)$: its halves are $K^c=\{x\in K(\beta):x_m=c\}$.
   - Since $m\ne j$, both ends of an edge $\{x,x+e_j\}$ have the same $m$-coordinate.
     So $\{p\in\beta:\mathrm{ends}(p)\subseteq K^c\}=\{\{x,x+e_j\}:x\in C,\ x_m=c\}$.
   - This is $E_j(C^c_m)$, the block of the $m$-half $C^c_m=S(a^c,A\setminus\{m\})$ of
     $C$.
   - Both are blocks in BL, namely $\mathrm{blk}(C^c_m,j)$, of dimension $d-1$.
   - So $\mathrm{hv}(\beta,m)=\{E_j(C^0_m),E_j(C^1_m)\}$: the half blocks of A-04 along
     $m$, two distinct sets.
8. **Dimension zero.** For $d=0$, $\mathrm{ex}(\beta)=\emptyset$ and $\beta=\{\{x,x+e_j\}\}$
   is a single pair. So TheUnique$(\beta)$ in M13a is that pair. $\square$

## 4. The program

One rule. The dynamic functions are:
- nullary: `mode`, Halt, Output, EA, P, GV, Vb, Dirs, PD, SC, BL;
- unary: pr, st, tau, cl, fr, dr, ex, se, sd, pb, pts, nu, done;
- binary: R4, hv.

The rule is `if mode = M1 then … elseif mode = M2 then … endif`. "Ready" conditions are
terms. Every do-forall ranges over a stored set.

The terms N, Four, M, Opp, ends, blk, K, halves and HV are those of §3 (P1 to P7); HV is
the right-hand side of the definition of hv in P7. The rule uses them as abbreviations.
SE, sp, Q, Cls, comp, prod and J are defined after the code.

```
M1   EA := {x ∈ Atoms : Four(x) ∧ ∃y,z ∈ N(x) (y ≠ z ∧ N(y) ∩ N(z) = {x})};   mode := M2
M2   P  := ⋃{ {Pair(x,y) : y ∈ EA : y ≠ x ∧ M(x) = M(y)} : x ∈ EA };
     GV := Atoms \ EA;                                                        mode := M3
M3   do forall a ∈ ⋃P:  pr(a) := TheUnique{p ∈ P : a ∈ p};                   mode := M4
M4   do forall g ∈ GV:  st(g) := {pr(a) : a ∈ N(g)};                          mode := M5
M5   Vb := {st(g) : g ∈ GV};
     do forall g ∈ GV:  tau(st(g)) := {N(g') : g' ∈ GV : st(g') = st(g)};     mode := M6
M6   do forall p ∈ P:   cl(p) := {p} ∪ {q ∈ P : Opp(p,q)};                    mode := M7
M7   if ∀p ∈ P  ⋃{cl(q) : q ∈ cl(p)} = cl(p)
       then Dirs := {cl(p) : p ∈ P};  PD := {∅};                              mode := M8
       else do forall p ∈ P:  cl(p) := ⋃{cl(q) : q ∈ cl(p)}
M8   if PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs} = PD
       then do forall w ∈ Vb, A ∈ PD:  R4(w,A) := {w};                       mode := M9
       else PD := PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs}
M9   if ∀w ∈ Vb ∀A ∈ PD  Step(w,A) = R4(w,A)
       then SC := {R4(w,A) : w ∈ Vb, A ∈ PD};                                 mode := M10
       else do forall w ∈ Vb, A ∈ PD:  R4(w,A) := Step(w,A)
     where Step(w,A) = R4(w,A) ∪ ⋃{ends(p) : p ∈ ⋃A : ends(p) ∩ R4(w,A) ≠ ∅}
M10  do forall C ∈ SC:  fr(C) := {D ∈ Dirs : ∃p ∈ D  ends(p) ⊆ C};           mode := M11
M11  BL := ⋃{ {blk(C,D) : D ∈ Dirs \ fr(C)} : C ∈ SC };                      mode := M12
M12  do forall β ∈ BL:
       dr(β) := TheUnique{D ∈ Dirs : β ⊆ D};
       ex(β) := fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}};
       do forall m ∈ fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}}:  hv(β,m) := HV(β,m)
                                                                               mode := M13a
M13a if ∀β ∈ BL  pts(β) ≠ ∅  then mode := M14
     else  do forall β ∈ BL:
             if pts(β) = ∅ ∧ se(β) = ∅ ∧ ∀m ∈ ex(β) ∀β' ∈ hv(β,m)  pts(β') ≠ ∅ then
               if ex(β) = ∅ then
                 pts(β) := TheUnique(β);
                 do forall a ∈ TheUnique(β):  pb(a) := β
               else
                 se(β) := ⋃{SE(β,m) : m ∈ ex(β)};
                 do forall m ∈ ex(β):  do forall X ∈ SE(β,m):  sd(X) := m
           mode := M13b
M13b do forall β ∈ BL:
       if pts(β) = ∅ ∧ se(β) ≠ ∅ then
         pts(β) := {Cls(β,X) : X ∈ se(β)};
         do forall X ∈ se(β):  pb(Cls(β,X)) := β
     mode := M13a
M14  if ∀C ∈ SC  done(C) ≠ ∅ then
       Output := (nu(TheUnique{C ∈ SC : fr(C) = Dirs}) ≠ ∅);  Halt := true
     else do forall C ∈ SC:
       if done(C) = ∅ ∧ ∀m ∈ fr(C) ∀H ∈ halves(C,m)  done(H) ≠ ∅ then
         done(C) := true;
         if fr(C) = ∅ then nu(C) := tau(TheUnique(C))
         else nu(C) := TheUnique{J(C,m) : m ∈ fr(C)}
```

**Terms of the main part.**
- $\mathrm{SE}(\beta,m)$, the split elements along $m$:
  $$\mathrm{SE}(\beta,m)=\bigcup_{H\in\mathrm{hv}(\beta,m)}\ \bigcup_{a\in\mathrm{pts}(H)}\Bigl\{\bigl\{\{a,b\},\{\bar a,\bar b\}\bigr\}:b\in\mathrm{pts}(H')\Bigr\},$$
  with $H'=\mathrm{TheUnique}(\mathrm{hv}(\beta,m)\setminus\{H\})$,
  $\bar a=\mathrm{TheUnique}(\mathrm{pts}(H)\setminus\{a\})$, and likewise $\bar b$.
  - It is symmetric in the two halves, so no half is chosen.
  - It has exactly two elements, the two perfect matchings.
- $\mathrm{sp}(h,m)=\mathrm{TheUnique}\{Y\in h:\mathrm{sd}(Y)=m\}$, the split-$m$ element
  of a point $h$.
- $\mathrm{Q}(X,m')=\{u\cup w:\{h,h'\}\in X,\ u\in\mathrm{sp}(h,m'),\ w\in\mathrm{sp}(h',m')\}$,
  the quarter set. (Formally a $\bigcup$ over the pairs of $X$, then over $h$ and its
  partner, as in SE.)
- $\mathrm{Cls}(\beta,X)$, the gluing class of $X$:
  $$\mathrm{Cls}(\beta,X)=\{Y\in\mathrm{se}(\beta):\ Y=X\ \vee\ (\mathrm{sd}(Y)\ne\mathrm{sd}(X)\wedge \mathrm{Q}(X,\mathrm{sd}(Y))=\mathrm{Q}(Y,\mathrm{sd}(X)))\}.$$
  No split direction serves as an anchor.
- $\mathrm{comp}(T,D)=\mathrm{TheUnique}\{q\in T:\mathrm{dr}(\mathrm{pb}(q))=D\}$, the
  component of a tuple in direction $D$.
- $\mathrm{prod}(\beta,a,b)=\mathrm{TheUnique}\{q\in\mathrm{pts}(\beta):\exists X\in q\ \ \mathrm{Pair}(a,b)\in X\}$.
- The join:
  $$J(C,m)=\bigcup_{H\in\mathrm{halves}(C,m)}\ \bigcup_{A\in\mathrm{nu}(H)}\Bigl\{\{\mathrm{prod}(\mathrm{blk}(C,D),\mathrm{comp}(A,D),\mathrm{comp}(B,D)):D\in\mathrm{Dirs}\setminus\mathrm{fr}(C)\}\ :\ B\in\mathrm{nu}(H'):\ \mathrm{comp}(A,m)=\mathrm{comp}(B,m)\Bigr\}.$$
  - It is symmetric in the halves.
  - The test $\mathrm{comp}(A,m)=\mathrm{comp}(B,m)$ is the equality test on the shared
    cut block.

**Lemma 7 (the program builds the objects of A-04).** At the end of M13,
$\mathrm{pts}(\beta)$ is the 2-set of points $\{\mathrm{pt}_{S,j}(\ell)\}$ of A-04
Lemma A for the block $\beta=E_j(S)$, for $d\ge1$; for $d=0$ it is the pair $e^*$.
$\mathrm{sd}$ and $\mathrm{pb}$ are the split direction and the block of each element. At
the end of M14, $\mathrm{nu}(C)=\nu_C$ of A-04 for every subcube $C$.

*Proof.*
- **Points.** Induction on the round.
  - A block of dimension $d$ becomes ready in round $d+1$, when both half blocks along
    every $m\in\mathrm{ex}(\beta)$ have their points.
  - SE gives the two split elements per direction, by A-04 Lemma A.
  - $\mathrm{sp}(h,m')$ is defined because the elements of $h$ received $\mathrm{sd}$ in
    an earlier round.
  - The quarter set of $x_m(\ell)$ along $m'$ is the set of the 8 transversals, of parity
    $\mathrm{par}(\ell)$, of the four quarter blocks. This is A-04 §3.2, confirmed by
    audit 1, §3.
  - So $\mathrm{Cls}(\beta,X)$ is the set of split elements of the parity of $X$, one per
    direction: the point of A-04 Lemma A.
  - For $d=1$ the class is $\{X\}$, also the point of Lemma A, since then $D(S)$ has one
    element.
- **Entries.** Induction on $\dim C$.
  - $C$ becomes ready in round $\dim C+1$.
  - $J(C,m)=\nu_C^{(m)}$, the join of A-04 §3.2. The component in direction $D$ is
    recovered by $\mathrm{dr}\circ\mathrm{pb}$, and the product point by prod, which is
    unique by Lemma A.
  - By A-04 Lemma B every $J(C,m)$ equals $\nu_C$, so TheUnique returns it.
  - Leaves: Lemma 3.
- **Every step fires.** The induction above assumes that each step's action is
  performed. By BGS §4.6 an inconsistent action does nothing. Lemma 8 shows that no
  action of the run is inconsistent. (Added after the first audit, D2.) $\square$

**Fact S (supports).** For an object $x$ let $\mathrm{supp}(x)$ be the set of pairs
$e^*$ that have an atom in $\mathrm{TC}(x)$.
- (a) Every point of a block $\beta$ has support $\beta$, and every split element of
  $\beta$ has support $\beta$.
- (b) Points of distinct blocks are distinct objects. A point of dimension $\ge1$ is a
  set, while atoms (the points of dimension 0) are not sets.
- (c) A split element $X$ of $\beta$ along $m$ has the form $\{\{a,b\},\{\bar a,\bar b\}\}$.
  The supports of $a$ and $b$ are the two half blocks $\mathrm{hv}(\beta,m)$. For
  $m\ne m'$ the 2-sets $\mathrm{hv}(\beta,m)$ and $\mathrm{hv}(\beta,m')$ differ (Lemma 6,
  item 7: the halves are cut along different coordinates). So $X$ determines $\beta$
  (its support) and $m$ (the supports of the elements of its pairs).

*Proof.*
- (a) Induction on $d$.
  - For $d=0$ the points are the atoms $e^0,e^1$ of the single pair $e^*=\beta$.
  - For $d\ge1$ a split element along $m$ consists of pairs of points of the two half
    blocks. By induction its support is the union of the two half blocks, which is
    $\beta$ (Lemma 6, item 7). A point is a nonempty set of split elements of $\beta$.
- (b) Distinct blocks are distinct nonempty sets of pairs. So their points have
  distinct supports, by (a).
- (c) By (a) applied to $a$ and $b$, and Lemma 6, item 7. $\square$

**Lemma 8 (every action of the run is consistent).** For $n\ge3$ and every input in
$K_0\cup K_1$, no step of the run contains two updates of the same location with
different values. (Added after the first audit, D2.)

*Proof.*
- **Shape of a step.**
  - The rule is a conditional on `mode`, so in each step exactly one mode's rule fires.
  - Within a mode, every conditional chooses one branch for each value of the bound
    variables.
  - So the only possible clashes are between the instances of one do-forall, or
    between distinct update rules of the fired mode that write the same function.
- **Distinct functions.** Distinct update rules of one mode write distinct dynamic
  functions, with two exceptions:
  - `mode` is written once per step;
  - in M13a, pts and pb are written by the leaf branch and se and sd by the other
    branch, for disjoint sets of blocks.
  
  So it suffices to look at each do-forall.
- **The instances, mode by mode.**
  - **Nullary updates** (EA, P, GV, Vb, Dirs, PD, SC, BL, Output, Halt): one instance
    each.
  - **M3, pr(a); M4, st(g); M6 and M7, cl(p); M8 and M9, R4(w,A); M10, fr(C); M12, dr(β),
    ex(β), hv(β,m); M14, done(C), nu(C).** The location's argument is the bound
    variable (or the pair of bound variables) itself. Distinct instances write distinct
    locations.
  - **M5, tau(st(g)).** Two instances $g,g'$ with $\mathrm{st}(g)=\mathrm{st}(g')$ write
    the same location. The value $\{N(g''):g''\in\mathrm{GV}:\mathrm{st}(g'')=\mathrm{st}(g)\}$
    depends on $g$ only through $\mathrm{st}(g)$, so the values are equal.
  - **M13a, leaf branch.** It writes pts(β) for β the bound variable, and pb(a) for the
    two atoms $a$ of the pair $\mathrm{TheUnique}(\beta)$.
    - The leaf blocks are the singletons $\{p\}$ (Lemma 6, item 8), so distinct leaf
      blocks have disjoint pairs.
    - So each atom is written by exactly one instance, with the value its own leaf
      block.
  - **M13a, other branch.** It writes se(β) for β the bound variable, and sd(X) := m for
    $X\in\mathrm{SE}(\beta,m)$.
    - By Fact S(c), $X$ determines $\beta$ and $m$.
    - So two instances $(\beta,m,X)$ and $(\beta',m',X')$ with $X=X'$ have $\beta=\beta'$
      and $m=m'$, and write the same value.
    - Within one round, split elements of different blocks are distinct.
  - **M13b.** It writes pts(β) for β the bound variable, and pb(Cls(β,X)) := β for
    $X\in\mathrm{se}(\beta)$.
    - By Lemma 7, Cls(β,X) is a point of β of dimension $\ge1$, a set.
    - By Fact S(b), points of distinct blocks are distinct. So equal locations come from
      the same β and carry the same value β.
    - These locations are sets, never atoms, so they never coincide with the locations
      pb(a) written by the leaf branch of M13a (which in any case fire in another step).
- **Updates that repeat a value.** Some locations are rewritten in later steps (cl, PD,
  R4, mode). That is not a clash: a clash is within one action (§4.6).
- So every action is consistent, and every step fires its full action. $\square$

**Computed.** The script now refuses an inconsistent action, as BGS §4.6 says, and counts
it. The count is 0 in every run (§6).

**Uses of TheUnique** (replaces the reference "Lemmas 1 to 8" of the first version, D4).

| Use | Why the set is a singleton |
| --- | --- |
| pr(a), M3 | Lemma 2: each edge atom lies in exactly one pair |
| dr(β), M12; inside ex(β) and the M12 range | Lemma 6, item 3 |
| TheUnique(β), M13a, for $\mathrm{ex}(\beta)=\emptyset$ | Lemma 6, item 8 |
| $H'$ in SE and in J | Lemma 6, items 6 and 7: two halves |
| $\bar a,\bar b$ in SE | A-04 Lemma A: each block has exactly two points |
| sp(h,m') in Q | A-04 Lemma A and Lemma 7: a point has exactly one split element per direction of its extent |
| comp(T,D) in J | A-04 Lemma B: a tuple has one point in each outside block; Fact S(a) and Lemma 6, item 3: dr∘pb identifies the direction |
| prod(β,a,b) in J | A-04 Lemma A: the pair $\{a,b\}$ lies in a split element of exactly one of the two points |
| nu(C) := TheUnique{J(C,m)}, M14 | A-04 Lemma B: all $J(C,m)$ are equal |
| tau(TheUnique(C)) at leaves, M14 | Lemma 5: a subcube with empty free set has one vertex |
| top subcube, M14 | Lemma 5: exactly one subcube has free set Dirs |

**Theorem (derived).** Let $n\ge3$.
- The program of this part, run on $(U,R)\cong\mathfrak G^t$ over $Q_n$ in the convention
  of E1, halts after exactly $5n+\lceil\log_2(n-1)\rceil+15$ steps.
- It halts with Output true iff $\sum_vt(v)=0$.
- It uses no counting.
- With $p(N)=N$ and $q(N)=20N^2$, the triple $(\Pi,p,q)$ is a PTime program in the sense
  of BGS §5.1 (p. 17) that accepts $K_0$ and rejects $K_1$.
- Hence $(K_0,K_1)$ is $\widetilde{\mathrm{CPTime}}$ separable.

*Proof.* Lemmas 1 to 6 and Fact S give the preprocessing. Lemma 7 gives the objects, and
Lemma 8 says every step fires. A-04 Lemma B at $C=V$ gives the output. §5.1 counts the
steps and §5.2 the active objects. The full run halts within both bounds, so the run of
$(\Pi,p,q)$ in the sense of BGS p. 17 is the full run. $\square$

**Which parts are which.**

| Part | Status |
| --- | --- |
| Lemma A, Lemma B and the Theorem of A-04 §3.2 (the objects and accept iff even) | audited, pass, two audits; the chair may rule them proved |
| The gluing by quarter sets | in A-04 §3.2, confirmed by A-04 audit 1, §3 |
| Lemmas 1 to 5 | added in A-07; A-07 audit 1: proofs complete, "may be ruled proved" |
| Lemma 4, exact count | eccentricity sentence added after A-07 audit 1; derived |
| Lemma 6 | proof written after A-07 audit 1 (D3); derived |
| Lemma 7 | A-07 audit 1: correct given Lemmas A, B, with gap D2; the gap is closed by Lemma 8; derived |
| Fact S, Lemma 8 | added after A-07 audit 1 (D2); derived |
| Program text | A-07 audit 1: legal, no choice, no counting; derived |
| Steps, active objects | A-07 audit 1: correct, recounted; derived (they rest on Lemmas 7 and 8); computed for $n=3..7$ |
| Work under $W$ (§5.3) | rewritten after A-07 audit 1 (D1); derived; not part of the Theorem |

## 5. Bounds

### 5.1 Steps (derived; computed equal for $n=3,\dots,7$)

| Modes | Steps |
| --- | --- |
| M1–M6 | 6 |
| M7 | $\lceil\log_2(n-1)\rceil$ updates and 1 test (Lemma 4) |
| M8 | $n$ updates and 1 test |
| M9 | $n$ updates and 1 test (Lemma 5; the top subcube has diameter $n$) |
| M10–M12 | 3 |
| M13 | $n$ rounds of 2 steps (block dimensions $0..n-1$) and 1 final test |
| M14 | $n+1$ rounds (dimensions $0..n$) and 1 output step |

Total $5n+\lceil\log_2(n-1)\rceil+15\le N$ for $n\ge3$ (31 at $n=3$, against $N=56$).

### 5.2 Active objects (derived; computed below $q$)

The critical objects are all values and location arguments ever stored. Over the whole
run, the active objects are:

| Objects | Number |
| --- | --- |
| atoms | $N$ |
| constants and modes | $O(1)$ |
| EA, GV, P, Vb, Dirs, SC, BL (the stored sets) | $O(1)$ |
| pairs | $n2^{n-1}$ |
| stars | $2^n$ |
| neighbourhoods $N(g)$ (the leaf tuples) | $2^{2n-1}$ |
| gadget sets $\tau$ | $2^n$ |
| values of cl over the run | at most $n2^{n-1}(\lceil\log_2(n-1)\rceil+1)$ |
| values of PD over the run | $n+1$ |
| subsets of directions | $2^n$ |
| values of R4 (balls of radius $\le n$ in subcubes) | at most $(n+1)4^n$ |
| subcubes | $3^n$ |
| blocks | $n3^{n-1}$ |
| half-block 2-sets $\mathrm{hv}$ | at most $n\cdot n3^{n-1}$ |
| per block of dimension $d\ge1$: se, $2d$ split elements, $4d$ pairs of points, 2 points, pts | $7d+3$ |
| entries | $3^n$ |
| non-leaf tuples | $\tfrac12(5^n-4^n-1)$, plus 1 if even |

The table has 17 rows. Each row is at most $n^25^n$ for $n\ge3$, except the per-block
row, which is at most $(7n+3)n3^{n-1}\le4n^23^n$. So the sum is at most $20n^25^n$.

Since $N^2\ge16^n/4$, we have $20n^25^n\le20N^2$ for $n\ge3$:
- at $n=3$: $22500\le62720$;
- for $n\ge4$: $4n^2\le3.2^n$ gives $n^25^n\le N^2$.

Every active object has $|\mathrm{TC}|\le$ the number of active objects. Audit 1 gives
the sharper bound $|\mathrm{TC}(\nu_C)|=O(2^k+k\,d\,3^d)$ for one entry.

### 5.3 Work inside a step (D4 of audit 2; rewritten after the first audit of A-07)

**What the model asks.**
- BGS bound only two things: the number of steps and the number of active objects (§5.1,
  p. 17).
- The cost of evaluating a term inside one step is not part of the definition of a
  PTime program, and the Theorem of §4 does not depend on it.
- Polynomiality of that cost is automatic. BGS §5.2, Theorem 1(2) (p. 18, read in full
  text): for every PTime program there is a polynomial $r$ such that the number of
  microsteps of every run on an input of size $n$ is at most $r(n)$. The proof is by
  induction on the rule.

**The earlier bound is withdrawn.** The first version of this section stated total work
$O(n^39^n)=O(N^{1.6})$. That is false for the program as written (A-07 audit 1, D1).
- It was the cost of the script, which stores adjacency lists and memoizes ends and
  halves: an evaluator that shares subterm values.
- The program text recomputes these terms inside comprehensions.

**A cost model.** $W$ counts the microsteps of a naive evaluator. It evaluates every term
exactly as written, with every abbreviation of §1 expanded, with no sharing of values
between evaluations and no short-circuit.
- **Primitives.** An application of a primitive costs 1: $=$, $\in$, Pair, TheUnique, a
  Boolean operation, the input relation $R$, or a lookup of a dynamic function.
- **Union.** $\bigcup x$ costs $1+\sum_{z\in x}|z|$.
- **Comprehension.** $\{t(v):v\in r:g(v)\}$ costs
  $$W(r)+\sum_{a\in\mathrm{Val}(r)}\bigl(1+W(g(a))+[g(a)]\,W(t(a))\bigr).$$
- **Rules.** A do-forall costs $W(r)$ plus the cost of each instance. An update costs the
  cost of its terms plus 1. A conditional costs its guard plus the branch taken.
- **Consequences of expanding the abbreviations.**
  - $N(x)=\{y:y\in\mathrm{Atoms}:R(x,y)\}$ costs about $2N$.
  - In $x\cap y$, $x\setminus y$ and $x\subseteq y$ the term $y$ is re-evaluated for each
    element of $x$.

**Count, mode by mode** (derived; upper bounds for the whole run, constants dropped).

| Mode | Dominant term | Bound |
| --- | --- | --- |
| M1 | Four$(x)$ over edge atoms: $N(x)$ is re-evaluated at each of the four nested quantifier levels, $(1+d+d^2+d^3)$ times at cost $2N$, with $d=2^{n-1}$ | $\Theta(n2^{4n}N)=\Theta(nN^3)$ |
| M1 | second clause: $d^2$ pairs, each $N(y)\cap N(z)$ costing $\deg(y)\cdot2N$ | $O(n^28^nN)$ |
| M2 | $\lvert\mathrm{EA}\rvert^2$ pairs, each evaluating $M(x),M(y)$ at $\approx2^nN$ | $O(n^28^nN)$ |
| M3 | $\lvert\bigcup P\rvert\cdot\lvert P\rvert$ | $O(n^24^n)$ |
| M4 | $\lvert\mathrm{GV}\rvert$ evaluations of $N(g)$ | $O(4^nN)$ |
| M5 | for each $g$: a scan of GV, and $2^{n-1}$ evaluations of $N(g')$ | $O(8^nN)$ |
| M6 | $\lvert P\rvert^2$ evaluations of Opp, each $O(2^n)$ | $O(n^28^n)$ |
| M7 | $O(\log n)$ steps, each $\sum_p\sum_{q\in\mathrm{cl}(p)}\lvert\mathrm{cl}(q)\rvert$ | $O(n\log n\,8^n)$ |
| M8 | $n+1$ steps, each $O(n^22^n)$ | $O(n^32^n)$ |
| M9 | $2n+1$ evaluations of Step at $4^n$ locations, each $\lvert\bigcup A\rvert\cdot2^{n+1}\le n4^n$ | $O(n^216^n)$ |
| M10, M11 | fr and blk: $O(4^n)$ per subcube and direction | $O(n12^n)$ |
| M12 | HV: halves$(K(\beta),m)$ re-evaluates $K(\beta)$ (cost $2^{n+d}$) for each vertex of each $H\in\mathrm{SC}$; $\sum_\beta\sum_m 2^{3n+d}=n(n-1)2^{5n-3}$ | $O(n^232^n)$ |
| M13a, M13b | $O(d^3)$ per block, plus a scan of BL per round | $O(n^43^n)$ |
| M14 | ready tests: halves$(C,m)$ at $4^n+n3^n$, for $n3^{n-1}$ pairs $(C,m)$, in $n+2$ rounds | $O(n^212^n)$ |
| M14 | ranges of $J$: halves re-evaluated for each $(C,m,H,A)$, $\sum=2n5^{n-1}$ | $O(n20^n)$ |
| M14 | pairs of tuples in $J$: $2n9^{n-1}$ pairs (computed equal, $n=3..7$), each recomputing blk$(C,D)$ at $\approx4^n/2$ for each of at most $n$ directions $D$ | $O(n^236^n)$ |

**Total (derived).** $W=\Theta(n\,2^{4n}N)=\Theta(N^3\log N)$. The dominant term is Four in
M1.
- Lower bound: the edge-atom part of Four alone costs at least
  $n2^n\cdot2^{3(n-1)}\cdot N\ge nN^3/16$, since $N^3\le64^n$.
- Upper bound: every other row is $o(nN^3)$. Use $2^{2n-1}\le N\le4^n$ for $n\ge3$:
  - $16^n\le4N^2$;
  - $32^n\le\sqrt{32}\,N^{2.5}$;
  - $36^n\le(2N)^{\log_436}$, with $\log_436<2.59$.
- This bound concerns the program as written and $W$. A program that stores $N(x)$,
  ends, halves and blk as dynamic functions (as the script effectively does) would cost
  less. That version is not claimed here.

## 6. Computation

`checks/A-07_bgs_program.py`, logs `checks/A-07_bgs_program.log` ($n=3..6$, about 30 s)
and `checks/A-07_bgs_program_n7.log` ($n=7$, about 10 minutes). Run with `python3 -I`.
Rerun after the first audit.

**What the script does.**
- It executes the program of part 4 as a state machine, with the semantics of BGS §4.6.
  All updates of a step are computed on the old state, then fired as one action.
- An inconsistent action is refused: nothing changes, and the clash is counted. A
  self-test checks this rule on a dummy action.
- Modes are von Neumann ordinals and Booleans are $0=\emptyset$, $1=\{\emptyset\}$
  (BGS §4.2), so all are HF sets.
- Active objects are counted as in BGS §5.1:
  - atoms, 0 and 1;
  - every non-empty value ever stored and the arguments of its location;
  - their transitive closures, as the union over the run.
- Four is tested as "there are four distinct neighbours".
- Its input is $(U,R)$ with fresh opaque atoms. It does not see coordinates or $n$.
- Two memo tables cache the pure terms ends and halves. They change no value, but they
  make the script's work smaller than the cost $W$ of §5.3.

**What it reports, per $n$, over all runs.**
- Correctness: the run halted, with the right output.
- Agreement with the second A-04 auditor's procedure: Output, every $\mathrm{nu}(C)$ and
  every $\mathrm{pts}(\beta)$ equal as sets.
- The set of step counts, against $5n+\lceil\log_2(n-1)\rceil+15$.
- The active objects of each run.
- The join pairs, against $2n9^{n-1}$.
- The totals of TheUnique failures and of clashes.

| $n$ | $N$ | charges (both parities) | correct | agree with audit 2 | steps (= formula) | active objects (even, odd) | max active$/N^2$ | join pairs ($=2n9^{n-1}$) | TheUnique failures | clashes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 56 | 8 | 8 | 8 | 31 | 480, 486 | 0.155 | 486 | 0 | 0 |
| 4 | 192 | 4 | 4 | 4 | 37 | 2248, 2256 | 0.061 | 5832 | 0 | 0 |
| 5 | 672 | 2 | 2 | 2 | 42 | 10090, 10100 | 0.022 | 65610 | 0 | 0 |
| 6 | 2432 | 2 | 2 | 2 | 48 | 44398, 44410 | 0.0075 | 708588 | 0 | 0 |
| 7 | 9088 | 2 | 2 | 2 | 53 | 190836, 190850 | 0.0023 | 7440174 | 0 | 0 |

**Comparison with the auditor's count.** The A-07 auditor counted 482/488, 2250/2258,
10092/10102, 44400/44412 and 190838/190852 (even/odd) for $n=3..7$. Mine are smaller by
exactly 2 in every case. The likely cause is the HF encoding of the 15 mode constants, which differs
between the two state machines; this was not checked. The first version of the script
counted one more than the auditor, because it stored modes as strings and marked
arguments of locations with value $\emptyset$.

Small cases decide nothing asymptotic.

## 7. Not verified

- Lemma 6 (written proof), Fact S, Lemma 8, the exact-count sentence of Lemma 4 and the
  cost count of §5.3 were added after the first audit and are unaudited.
- The program is written in a readable notation, with defined abbreviations (part 1). It
  is not in the literal concrete syntax of BGS §4.4 to §4.5. The expansions are routine
  but not written.
- The script is a state-machine reading of the program in Python. Python comprehensions
  stand for BGS terms. It was not produced from the program text mechanically.
- The script's two memo tables make its own work smaller than $W$. The cost count of
  §5.3 is derived by hand, not measured, except for the join pairs, which are counted.
- The step count was checked at $n=3,\dots,7$ only. Its proof is the round argument of
  5.1.
- Pago's convention (with the $e^0e^1$ edge) is not treated.

## 8. Exact claim

**What is claimed** (derived; to be decided by an audit).
- **Structures.** $K$ is the class of finite structures $(U,R)$, with $U$ a set of atoms
  and $R$ one symmetric binary relation, that are isomorphic to the CFI graph
  $\mathfrak G^t$ of `STATE.md` E1:
  - over the hypercube $Q_n$, for some $n\ge3$ and some charge $t$;
  - uncoloured, with no edge between $e^0$ and $e^1$, and nothing else given.
- **Classes.** $K_0\subseteq K$ holds the structures with $\sum_vt(v)=0$, and $K_1$ those
  with $\sum_vt(v)=1$.
- **Claim.** The program $\Pi$ of §4 is a rule of the model of BGS §4, without the
  counting function. With $p(N)=N$ and $q(N)=20N^2$, where $N=|U|=2^n(n+2^{n-1})$, the
  triple $(\Pi,p,q)$ accepts every structure in $K_0$ and rejects every structure in
  $K_1$, in the sense of BGS §5.1 (p. 17). So $(K_0,K_1)$ is
  $\widetilde{\mathrm{CPTime}}$ separable.
- **Run.** It halts after exactly $5n+\lceil\log_2(n-1)\rceil+15$ steps. Every action is
  consistent. At most $20n^25^n\le20N^2$ objects are active.
- **Work.** No bound on microsteps is part of the claim. Under the naive cost $W$ of
  §5.3 the work is $\Theta(N^3\log N)$. BGS §5.2, Theorem 1(2), gives polynomiality in
  general.
- **Not claimed:**
  - $n\le2$;
  - Pago's convention with the $e^0e^1$ edge;
  - coloured or preordered versions;
  - structures outside $K$.
- **What it rests on.** A-04 Lemmas A and B and the quarter-set gluing (audited twice),
  and Lemmas 1 to 8 and Fact S of this note.
- Whether the result is known is for A-08.

## 9. Changes after the first audit

Audit: `ledger/2026-12-07-A-07-auditor-1.md`. Lemma numbers 1 to 7 are unchanged; Fact S
and Lemma 8 are new.

- **D1 (work bound).** §5.3 rewritten.
  - The model bounds only steps and active objects (BGS p. 17), and BGS §5.2 Theorem
    1(2) gives polynomial microsteps.
  - The old $O(N^{1.6})$ is withdrawn.
  - A cost model $W$ and a mode-by-mode count give $\Theta(N^3\log N)$ for the program
    as written.
  - The same correction is made in A-04 §3.2 Sizes and in the hand-in.
- **D2 (consistency).** Fact S and Lemma 8 prove that every action is consistent, mode
  by mode. Lemma 7 and the Theorem cite them. The script refuses inconsistent actions.
- **D3 (Lemma 6).** The proof is written out in eight items.
- **D4 (reference "Lemmas 1 to 8").** Replaced by the table "Uses of TheUnique", which
  names A-04 Lemmas A and B where they are used.
- **D5 (PTime program).** Restated as the source has it (p. 17): the run is the longest
  initial segment within both bounds.
- **D6 (script).**
  - `fire` refuses an inconsistent action, counts it, and passes a self-test.
  - Four is tested existentially, by four distinct neighbours.
  - Modes and Booleans are HF sets.
  - Only locations with a non-empty value make their arguments critical.
  - Rerun; logs replaced.
- **D7 ("first-order").** P1–P3 and P7 are called first-order, and the EA formula
  $\exists\forall$. P4–P6 are called iterations. Corrected here and in A-04 §3.2 and §5.
- **D8 (scope in A-04).** The Q4 sentence is limited to the convention of E1 and $n\ge3$.
- **D9 (identifier).** doi 10.18154/RWTH-2023-08153, resolved and compared, is entered
  in A-04 §4 and §6.
