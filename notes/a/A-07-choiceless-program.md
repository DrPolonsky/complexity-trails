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
  - A PTime program is $(\Pi,p,q)$, with $p,q$ integer polynomials. On an input of
    size $n$ it runs for at most $p(n)$ steps and with at most $q(n)$ active objects.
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
- **TheUnique** is applied only to sets proved to be singletons (Lemmas 1 to 8). The
  script counts failures; there were none.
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
Here $\mathrm{Four}(x)$ says that $x$ has four pairwise distinct neighbours: an existential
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
- **Squaring.** $\mathrm{cl}_s(p)$ is the ball of radius $2^s$ in this graph. $\square$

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

*Proof.* Coordinates in $Q_n$, using Lemmas 4 and 5. $\square$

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
  - Leaves: Lemma 3. $\square$

**Theorem (derived).** Let $n\ge3$.
- The program of this part, run on $(U,R)\cong\mathfrak G^t$ over $Q_n$ in the convention
  of E1, halts after exactly $5n+\lceil\log_2(n-1)\rceil+15$ steps.
- It halts with Output true iff $\sum_vt(v)=0$.
- It uses no counting.
- With $p(N)=N$ and $q(N)=20N^2$, the triple $(\Pi,p,q)$ is a PTime program in the sense
  of BGS §5.1 (p. 17) that accepts $K_0$ and rejects $K_1$.
- Hence $(K_0,K_1)$ is $\widetilde{\mathrm{CPTime}}$ separable.

**Which parts are which.**

| Part | Status |
| --- | --- |
| Lemma A, Lemma B and the Theorem of A-04 §3.2 (the objects and accept iff even) | audited, pass, two audits; the chair may rule them proved |
| The gluing by quarter sets | in A-04 §3.2, confirmed by audit 1, §3 |
| Lemmas 1 to 7, the program text, the step count, the bounds of part 5, the range $n\ge3$ | added here, derived, not audited |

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

### 5.3 Work inside a step (D4 of audit 2; derived)

Count elementary operations: membership tests, equality tests of stored objects, and
formation of a set element. These are the "microsteps" of BGS p. 17, not part of their
definition.

- **The join (M14).** For a subcube of dimension $d$, each $m\in\mathrm{fr}(C)$, and
  both orientations of the halves, it examines $|\mathrm{nu}(H)|\,|\mathrm{nu}(H')|=4^{n-d}$
  pairs of tuples. In all,
  $$\sum_d\binom nd2^{n-d}\cdot2d\cdot4^{n-d}=2n\,9^{n-1}\ \text{pairs (computed equal, $n=3..6$)}.$$
  Each pair costs $O(n^2)$: $n+1$ comp lookups and $n-d$ prod lookups, each over at most
  $2d$ split elements. Total $O(n^39^n)$. Since $9^n=(4^n)^{\log_49}\le(2N)^{1.585}$,
  this is $O(N^{1.59}\log^3N)$.
- **halves (M12, M14).** A scan of SC for each subcube and direction: $O(n^29^n)$.
- **Gluing (M13b).** $(2d)^2$ pairs per block, each $O(d)$: $O(n^43^n)$.
- **M1.** Pairs of neighbours of each atom: $O(n^28^n)$.
- **M2.** Pairs of edge atoms: $O(n^34^n)$.
- **M6.** Pairs of base edges: $O(n^34^n)$.
- **M9.** Each step: locations $4^n$ times $|\bigcup A|\le n2^{n-1}$, so $O(n^28^n)$ over
  $n$ steps.

Total work $O(n^39^n)=O(N^{1.6})$, up to logarithmic factors.

## 6. Computation

`checks/A-07_bgs_program.py`, log `checks/A-07_bgs_program.log`, run with `python3 -I`.

- It executes the program of part 4 as a state machine, with the update semantics of
  §4.6: all updates of a step are computed on the old state, then fired.
- Its input is $(U,R)$ with fresh opaque atoms. It does not see coordinates or $n$.
- Two memo tables cache the pure terms ends and halves. They change no value.
- For each run it reports:
  - correctness;
  - agreement with the second auditor's independent procedure: Output, every
    $\mathrm{nu}(C)$ and every $\mathrm{pts}(\beta)$ equal as sets;
  - steps against $5n+\lceil\log_2(n-1)\rceil+15$;
  - active objects against $N^2$;
  - pairs examined by the join against $2n9^{n-1}$;
  - TheUnique applied to a non-singleton (0 expected).

| $n$ | $N$ | charges (both parities) | correct | agree with audit 2 | steps (= formula) | active objects | active$/N^2$ | join pairs ($=2n9^{n-1}$) | TheUnique failures |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 56 | 8 | 8 | 8 | 31 | 489 | 0.156 | 486 | 0 |
| 4 | 192 | 4 | 4 | 4 | 37 | 2259 | 0.061 | 5832 | 0 |
| 5 | 672 | 2 | 2 | 2 | 42 | 10103 | 0.022 | 65610 | 0 |
| 6 | 2432 | 2 | 2 | 2 | 48 | 44413 | 0.0075 | 708588 | 0 |
| 7 | 9088 | 2 | 2 | 2 | 53 | 190853 | 0.0023 | 7440174 | 0 |

(The $n=7$ row is in the separate log `checks/A-07_bgs_program_n7.log`, run with argument
`7`, about 8 minutes.)

"Active objects" counts the union over the run of the transitive closures of all stored
values and location arguments, atoms included (BGS §5.1). Mode constants are Python
strings in the script and are counted too. Run time about 30 s.

Small cases decide nothing asymptotic.

## 7. Not verified

- Lemmas 1 to 7, the program text and the bounds are derived here and unaudited.
- The program is written in a readable notation, with defined abbreviations (part 1). It
  is not in the literal concrete syntax of BGS §4.4 to §4.5. The expansions are routine
  but not written.
- The script is a state-machine reading of the program in Python. Python comprehensions
  stand for BGS terms. It was not produced from the program text mechanically.
- The step count was checked at $n=3,\dots,7$ only. Its proof is the round argument of
  5.1.
- Pago's convention (with the $e^0e^1$ edge) is not treated.
