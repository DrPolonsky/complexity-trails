# A-07. The choiceless program for the scheme of A-04

Builder note, 7 Dec 2026. **Status** (set to the third ruling,
`ledger/2026-12-07-A-07-chair-3.md`): **the Theorem of §4 is proved**, with Lemmas 1 to 8
and Fact S of this note and the lemmas of A-04 §3.2 that it cites. Rulings: `-chair-1.md`
ruled it proved; `-chair-2.md` suspended "proved" for the missing written proof of the
gluing lemma; `-chair-3.md` restored it, and its correction of 7 Dec, 23:20 corrected its
statement of the audit record. Parts not named in the Theorem (§5.3) stay derived. The
objects and their correctness are those of `notes/a/A-04-hypercube-dp.md`
(Lemmas A, F, G, B, Proposition C and the Theorem of its part 3.2). Two A-04 audits passed
Lemmas A and B: `ledger/2026-12-07-A-04-auditor-1.md` and
`ledger/2026-12-07-A-04-auditor-2.md`. The Theorem below is a promise result (§4, §8).

**Audit record** (corrected after the third referee audit,
`ledger/2026-12-07-A-12-auditor-3.md`, E1, and the chair's correction of 23:20 in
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

This note adds four things:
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
- **TheUnique** is applied to a set proved to be a singleton wherever its value is used
  (wording corrected after the second audit, A2). The proof for each use is in the table
  "Uses of TheUnique" after Lemma 8 (§4). Some rest on A-04 Lemmas A and B, not on the
  lemmas of this note. The script counts failures; there were none. Under a full
  evaluation of every subterm, one subterm of Cls is TheUnique of $\emptyset$, and its
  value is discarded (remark after the table).
- Modes are 15 distinct constants built from $\emptyset$. **The program uses the von
  Neumann ordinals $0,\dots,14$ as its mode constants, in the order of the code:
  M1 $=0=\emptyset$, M2 $=1$, …, M12 $=11$, M13a $=12$, M13b $=13$, M14 $=14$.**
  (Fixed after the third audit, B5; the script uses the same constants.) M1 must be
  $\emptyset$ (added after the second audit, A3). In the initial state every dynamic
  function has empty extent (BGS §4.3, p. 12), so `mode` $=\emptyset$ there, and the run
  starts in M1 only because M1 $=\emptyset$. The 15 ordinals $0,\dots,14$ are closed under
  elements, so the mode constants and their transitive closures are 15 objects (§5.2, row
  "constants and modes"). The program is one rule, a conditional on the nullary dynamic
  function `mode`.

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
terms. Every do-forall ranges over a term, as BGS §4.5 (p. 14) allows. Most range over a
stored set. The ranges $\bigcup P$ (M3), $\mathrm{fr}(K(\beta))\setminus\{\dots\}$ (M12),
$\mathrm{TheUnique}(\beta)$ and $\mathrm{SE}(\beta,m)$ (M13a) are terms built from stored
values. (Wording corrected after the second audit, A6.)

**Initial condition** (added after the second audit, A3). In the initial state `mode`
$=\emptyset=$ M1 (§1). So step 1 fires the branch M1.

The terms N, Four, M, Opp, ends, blk, K, halves and HV are those of §3 (P1 to P7); HV is
the right-hand side of the definition of hv in P7. The rule uses them as abbreviations.
SE, sp, Q, Cls, comp, prod and J are defined after the code.

**Bracketing convention** (added after the referee audit A-12, D6). The program text has
exactly one reading:
- every `if … then … else … endif` and every `if … then … endif` is closed by `endif`;
- every `do forall v ∈ r … enddo` is closed by `enddo`; a do-forall over two variables
  is two nested do-foralls, and is closed by one `enddo` for each;
- the rules listed one per line between an opening word (`then`, `else`, `elseif …
  then`, `do forall … `) and its closing word are composed in parallel (BGS §4.5, $R_0;R_1$),
  and form the body of that construct, nothing more;
- the outer rule is one conditional on `mode`, with one `elseif` branch per mode and one
  final `endif`.

The update rules are those of the earlier text; only the closing marks were added and
the line breaks moved. In particular the scope of every `mode :=` is now explicit:
- in M7, M8 and M9, `mode :=` lies in the then-branch;
- in M13a, `mode := M14` lies in the then-branch, and `mode := M13b` lies in the
  else-branch, after the `enddo` of the do-forall over $\beta$;
- in M3 to M6, M10, M12 and M13b, `mode :=` lies after the `enddo`, at the level of the
  mode's branch, and so is written once;
- M14 does not write `mode`.

This is the reading that the three interpreters implement: `checks/A-07_bgs_program.py`
(the step function, from line 199), `checks/audit2_A-07_interpreter.py` (from line 141)
and `checks/audit_A-12_independent.py` (from line 304). I compared the placement of every
`mode` update in the three scripts with the text below, mode by mode; they agree. One
harmless difference: in M9 `checks/A-07_bgs_program.py` writes R4 only where the value
changes, which gives the same next state.

The abbreviation $\mathrm{Step}(w,A)=\mathrm{R4}(w,A)\cup\bigcup\{\mathrm{ends}(p):p\in\bigcup A:\mathrm{ends}(p)\cap\mathrm{R4}(w,A)\ne\emptyset\}$
is used in M9 (it was a "where" line inside the code before).

```
if mode = M1 then
    EA := {x ∈ Atoms : Four(x) ∧ ∃y,z ∈ N(x) (y ≠ z ∧ N(y) ∩ N(z) = {x})}
    mode := M2
elseif mode = M2 then
    P  := ⋃{ {Pair(x,y) : y ∈ EA : y ≠ x ∧ M(x) = M(y)} : x ∈ EA }
    GV := Atoms \ EA
    mode := M3
elseif mode = M3 then
    do forall a ∈ ⋃P
        pr(a) := TheUnique{p ∈ P : a ∈ p}
    enddo
    mode := M4
elseif mode = M4 then
    do forall g ∈ GV
        st(g) := {pr(a) : a ∈ N(g)}
    enddo
    mode := M5
elseif mode = M5 then
    Vb := {st(g) : g ∈ GV}
    do forall g ∈ GV
        tau(st(g)) := {N(g') : g' ∈ GV : st(g') = st(g)}
    enddo
    mode := M6
elseif mode = M6 then
    do forall p ∈ P
        cl(p) := {p} ∪ {q ∈ P : Opp(p,q)}
    enddo
    mode := M7
elseif mode = M7 then
    if ∀p ∈ P  ⋃{cl(q) : q ∈ cl(p)} = cl(p) then
        Dirs := {cl(p) : p ∈ P}
        PD := {∅}
        mode := M8
    else
        do forall p ∈ P
            cl(p) := ⋃{cl(q) : q ∈ cl(p)}
        enddo
    endif
elseif mode = M8 then
    if PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs} = PD then
        do forall w ∈ Vb
            do forall A ∈ PD
                R4(w,A) := {w}
            enddo
        enddo
        mode := M9
    else
        PD := PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs}
    endif
elseif mode = M9 then
    if ∀w ∈ Vb ∀A ∈ PD  Step(w,A) = R4(w,A) then
        SC := {R4(w,A) : w ∈ Vb, A ∈ PD}
        mode := M10
    else
        do forall w ∈ Vb
            do forall A ∈ PD
                R4(w,A) := Step(w,A)
            enddo
        enddo
    endif
elseif mode = M10 then
    do forall C ∈ SC
        fr(C) := {D ∈ Dirs : ∃p ∈ D  ends(p) ⊆ C}
    enddo
    mode := M11
elseif mode = M11 then
    BL := ⋃{ {blk(C,D) : D ∈ Dirs \ fr(C)} : C ∈ SC }
    mode := M12
elseif mode = M12 then
    do forall β ∈ BL
        dr(β) := TheUnique{D ∈ Dirs : β ⊆ D}
        ex(β) := fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}}
        do forall m ∈ fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}}
            hv(β,m) := HV(β,m)
        enddo
    enddo
    mode := M13a
elseif mode = M13a then
    if ∀β ∈ BL  pts(β) ≠ ∅ then
        mode := M14
    else
        do forall β ∈ BL
            if pts(β) = ∅ ∧ se(β) = ∅ ∧ ∀m ∈ ex(β) ∀β' ∈ hv(β,m)  pts(β') ≠ ∅ then
                if ex(β) = ∅ then
                    pts(β) := TheUnique(β)
                    do forall a ∈ TheUnique(β)
                        pb(a) := β
                    enddo
                else
                    se(β) := ⋃{SE(β,m) : m ∈ ex(β)}
                    do forall m ∈ ex(β)
                        do forall X ∈ SE(β,m)
                            sd(X) := m
                        enddo
                    enddo
                endif
            endif
        enddo
        mode := M13b
    endif
elseif mode = M13b then
    do forall β ∈ BL
        if pts(β) = ∅ ∧ se(β) ≠ ∅ then
            pts(β) := {Cls(β,X) : X ∈ se(β)}
            do forall X ∈ se(β)
                pb(Cls(β,X)) := β
            enddo
        endif
    enddo
    mode := M13a
elseif mode = M14 then
    if ∀C ∈ SC  done(C) ≠ ∅ then
        Output := (nu(TheUnique{C ∈ SC : fr(C) = Dirs}) ≠ ∅)
        Halt := true
    else
        do forall C ∈ SC
            if done(C) = ∅ ∧ ∀m ∈ fr(C) ∀H ∈ halves(C,m)  done(H) ≠ ∅ then
                done(C) := true
                if fr(C) = ∅ then
                    nu(C) := tau(TheUnique(C))
                else
                    nu(C) := TheUnique{J(C,m) : m ∈ fr(C)}
                endif
            endif
        enddo
    endif
endif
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
  No split direction serves as an anchor. Q is the quarter set and Cls the class of A-04
  §3.2; by A-04 Lemma G, (G3), Cls$(\beta,X)$ is the point of $\beta$ that contains $X$
  (cited after A-12, D1).
- $\mathrm{comp}(T,D)=\mathrm{TheUnique}\{q\in T:\mathrm{dr}(\mathrm{pb}(q))=D\}$, the
  component of a tuple in direction $D$.
- $\mathrm{prod}(\beta,a,b)=\mathrm{TheUnique}\{q\in\mathrm{pts}(\beta):\exists X\in q\ \ \mathrm{Pair}(a,b)\in X\}$.
- The join:
  $$J(C,m)=\bigcup_{H\in\mathrm{halves}(C,m)}\ \bigcup_{A\in\mathrm{nu}(H)}\Bigl\{\{\mathrm{prod}(\mathrm{blk}(C,D),\mathrm{comp}(A,D),\mathrm{comp}(B,D)):D\in\mathrm{Dirs}\setminus\mathrm{fr}(C)\}\ :\ B\in\mathrm{nu}(H'):\ \mathrm{comp}(A,m)=\mathrm{comp}(B,m)\Bigr\}.$$
  - It is symmetric in the halves.
  - The test $\mathrm{comp}(A,m)=\mathrm{comp}(B,m)$ is the equality test on the shared
    cut block.

**Lemmas 7 and 8: one induction on the step number** (rewritten after the second audit,
A1). In the version read by the second audit, Lemma 7 cited Lemma 8 for the firing of
every step, and Lemma 8 cited Lemma 7 for the objects of the current state. They are now
proved together, by one induction on the step number $i$: if steps $1,\dots,i-1$ were
consistent and produced the objects of the schedule below, then step $i$ is consistent
and produces the objects of the schedule. Lemma 8 is the inductive step; Lemma 7 is the
induction. The mathematical content is that of the earlier proofs. Fact S concerns the
objects of A-04 only and does not use the run.

**Notation.**
- $L=\lceil\log_2(n-1)\rceil$, $t_0=12+L+2n$ and $T=t_0+3n+3=5n+L+15$.
- $S_0$ is the initial state. $S_i$ is the state after step $i$: the sequel of $S_{i-1}$
  under the action of the rule at $S_{i-1}$ (BGS §4.6, §4.7).
- For a block $\beta=E_j(S)$ of dimension $d=|D(S)|$, $\mathrm{Pt}(\beta)$ is its 2-set
  of points $\{\mathrm{pt}_{S,j}(\ell)\}$ (A-04 Lemma A). It does not depend on which of
  the two faces $S$, $S+e_j$ is used (A-04 Lemma F; cited after A-12, D2). For $d=0$, $\beta=\{e^*\}$ and
  $\mathrm{Pt}(\beta)=e^*$.
- For $d\ge1$ and $m\in D(S)$, $\mathrm{Sp}(\beta,m)$ is the 2-set of split elements
  $x_m(\ell)$ of $\beta$ along $m$ (A-04 §3.2; one for each parity of $\ell$), and
  $\mathrm{Sp}(\beta)=\bigcup_{m\in D(S)}\mathrm{Sp}(\beta,m)$.
- The dimension of a subcube $C$ is $|\mathrm{fr}(C)|$.

**Schedule of the run.** The column "writes" is the action of step $i$. The values are
those of the lemmas named.

| Step $i$ | Mode in $S_{i-1}$ | Writes of step $i$ |
| --- | --- | --- |
| $1$ | M1 $=\emptyset$ | EA := the edge atoms (Lemma 1); mode := M2 |
| $2$ | M2 | P := $\{e^*:e\in E\}$ (Lemma 2); GV := the gadget vertices; mode := M3 |
| $3$ | M3 | pr$(a)$ := the pair of $a$, for every edge atom $a$ (Lemma 2); mode := M4 |
| $4$ | M4 | st$(v^X)$ := star$(v)$, for every gadget vertex $v^X\in$ GV (Lemma 3); mode := M5 |
| $5$ | M5 | Vb := the stars; tau(star$(v)$) := $\tau^t_v$, for every vertex $v$ of $Q_n$ (Lemma 3); mode := M6 |
| $6$ | M6 | cl$(p)$ := cl$_0(p)$, for $p\in P$ (Lemma 4, Opp); mode := M7 |
| $6+s$, $1\le s\le L$ | M7 | cl$(p)$ := cl$_s(p)$, for $p\in P$ |
| $7+L$ | M7 | Dirs := the $n$ directions (Lemma 4); PD := $\{\emptyset\}$; mode := M8 |
| $7+L+s$, $1\le s\le n$ | M8 | PD := PD$_s$ (P5) |
| $8+L+n$ | M8 | R4$(w,A)$ := $\{w\}$ for $w\in$ Vb, $A\in$ PD$_n$; mode := M9 |
| $8+L+n+s$, $1\le s\le n$ | M9 | R4$(w,A)$ := $R_s(w,A)$, for $w\in$ Vb, $A\in$ PD$_n$ (P6) |
| $9+L+2n$ | M9 | SC := the $3^n$ subcubes (Lemma 5); mode := M10 |
| $10+L+2n$ | M10 | fr$(C)$ := the free set of $C$, for $C\in$ SC (Lemma 5); mode := M11 |
| $11+L+2n$ | M11 | BL := the blocks $E_j(S)$ (Lemma 6, items 1, 2); mode := M12 |
| $t_0$ | M12 | for $\beta=E_j(S)\in$ BL: dr$(\beta)$ := $j$, ex$(\beta)$ := $D(S)$, and hv$(\beta,m)$ := the two half blocks along $m$, for $m\in\mathrm{ex}(\beta)$ (Lemma 6, items 3 to 7); mode := M13a |
| $t_0+1$ | M13a | for each block $\beta$ of dimension $0$: pts$(\beta)$ := $\mathrm{Pt}(\beta)$, pb$(a)$ := $\beta$ for $a\in\mathrm{Pt}(\beta)$; mode := M13b |
| $t_0+2$ | M13b | mode := M13a |
| $t_0+2r-1$, $2\le r\le n$ | M13a | for each block $\beta$ of dimension $r-1$: se$(\beta)$ := $\mathrm{Sp}(\beta)$, sd$(X)$ := $m$ for $X\in\mathrm{Sp}(\beta,m)$; mode := M13b |
| $t_0+2r$, $2\le r\le n$ | M13b | for each block $\beta$ of dimension $r-1$: pts$(\beta)$ := $\mathrm{Pt}(\beta)$, pb$(q)$ := $\beta$ for $q\in\mathrm{Pt}(\beta)$; mode := M13a |
| $t_0+2n+1$ | M13a | mode := M14 |
| $t_0+2n+1+k$, $1\le k\le n+1$ | M14 | for each subcube $C$ of dimension $k-1$: done$(C)$ := $1$, nu$(C)$ := $\nu_C$ |
| $T$ | M14 | Output := $[\nu_V\ne\emptyset]$; Halt := $1$ |

**Round timing.**
- **M13.** Round $r$, $1\le r\le n$, is the pair of steps $t_0+2r-1$ (M13a) and
  $t_0+2r$ (M13b). A block of dimension $d$ is ready in round $d+1$.
  - A block of dimension $0$ receives pts and pb at step $t_0+1$.
  - A block of dimension $d\ge1$ receives se and sd at step $t_0+2d+1$, and pts and pb
    at step $t_0+2d+2$.
  - Block dimensions run over $0,\dots,n-1$. Step $t_0+2n+1$ is the final test.
- **M14.** Round $k$, $1\le k\le n+1$, is the single step $t_0+2n+1+k$. A subcube of
  dimension $c$ receives done and nu in round $c+1$. Subcube dimensions run over
  $0,\dots,n$. Step $T$ writes the output.
- So M13 takes $2n+1$ steps and M14 takes $n+2$, as in §5.1.

**The induction hypothesis.** For $0\le i\le T$:
- (C$_i$) the actions of steps $1,\dots,i$ are consistent;
- (O$_i$) in $S_i$ every dynamic function has, at every location, the value of the last
  write to that location among the writes that the schedule lists for steps
  $1,\dots,i$, and $\emptyset$ where there is none.

Under (O$_i$) with $i<T$, `mode` in $S_i$ is the mode listed for step $i+1$, and Halt is
$\emptyset$ in $S_i$.

**Lemma 7 (the program builds the objects of A-04).** Let $n\ge3$ and let the input be in
$K_0\cup K_1$. Then (C$_i$) and (O$_i$) hold for every $i$ with $0\le i\le T$. In
particular:
- after step $t_0+2n+1$ (end of M13), $\mathrm{pts}(\beta)=\mathrm{Pt}(\beta)$ for every
  block: the 2-set of points $\{\mathrm{pt}_{S,j}(\ell)\}$ of A-04 Lemma A for
  $\beta=E_j(S)$, $d\ge1$, and the pair $e^*$ for $d=0$; $\mathrm{sd}$ and $\mathrm{pb}$
  are the split direction and the block of each element;
- after step $T-1$ (end of the M14 rounds), $\mathrm{nu}(C)=\nu_C$ of A-04 for every
  subcube $C$;
- Halt fails at $S_i$ for $i<T$ and holds at $S_T$. So the run has length $T$ and every
  action of it is consistent.

*Proof.* By induction on $i$, after Fact S and Lemma 8 below.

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

Fact S is about the objects of A-04 Lemma A, which are defined from the input alone. Its
proof uses neither the run nor Lemma 7 nor Lemma 8. (Sentence added after the second
audit, A1.)

*Order of proof between the two notes* (added after A-12, D3). A-04 §3.2 proves Lemma A
(with the support clause (A2) and the different-directions clause of (A3)), Lemma F,
Lemma G and Proposition C from the cube structure alone, without citing this note. Fact S
restates (A2) and the support part of (A3) in the names of the program (hv, Lemma 6), and
its proof above is independent of A-04's. So A-04 is proved first, and there is no
circular citation.

**Lemma 8 (one step: its action is the scheduled one, and it is consistent).** Let
$n\ge3$, let the input be in $K_0\cup K_1$, and let $1\le i\le T$. Assume (C$_{i-1}$) and
(O$_{i-1}$). Then the action of the rule at $S_{i-1}$ is the set of writes that the
schedule lists for step $i$, and no two of its updates have the same location and
different values. (Added after the first audit, D2. Restated after the second audit, A1:
its hypothesis is the state before step $i$, not Lemma 7.)

*Proof.* (a) gives the action, (b) its consistency. Both use only (O$_{i-1}$), Lemmas 1
to 6, Fact S and A-04.

(a) **The action of step $i$.** By (O$_{i-1}$), `mode` in $S_{i-1}$ is the mode listed for
step $i$. A conditional denotes the action of the branch taken (BGS §4.6), so only that
mode's rule contributes. Its terms are evaluated in $S_{i-1}$, where every stored value is
the one (O$_{i-1}$) gives. Every TheUnique whose value is used is applied to a singleton,
by the table "Uses of TheUnique" below, whose reasons refer to these stored values.
- **Steps 1 to 6 (M1 to M6).** Step 1 fires M1 because `mode` $=\emptyset=$ M1 in $S_0$
  (A3). The stored EA, P, GV, pr, st and Vb are those of Lemmas 1 to 3. So the terms of
  M1 to M6 have the values of Lemmas 1 to 3 and of Opp (Lemma 4).
- **M7, steps $7,\dots,7+L$.** In $S_{6+s}$, $0\le s\le L$, cl $=$ cl$_s$, the ball of
  radius $2^s$ (Lemma 4). The guard says cl$_{s+1}=$ cl$_s$. By the exact count of
  Lemma 4 it fails iff $s<L$. So steps $7,\dots,6+L$ write cl$_{s+1}$. Step $7+L$ takes
  the then-branch; there cl$(p)$ is the direction class of $p$, so Dirs is the set of
  the $n$ directions.
- **M8, steps $8+L,\dots,8+L+n$.** In $S_{7+L+s}$, $0\le s\le n$, PD $=$ PD$_s$. By P5,
  PD$_{s+1}=$ PD$_s$ iff $s\ge n$. So steps $8+L,\dots,7+L+n$ write PD$_{s+1}$, and step
  $8+L+n$ takes the then-branch and writes $R_0$.
- **M9, steps $9+L+n,\dots,9+L+2n$.** In $S_{8+L+n+s}$, $0\le s\le n$, R4 $=R_s$ on
  Vb $\times$ PD$_n$. By Lemma 5 and its proof, $R_s(w,A)$ is the ball of radius $s$
  around $w$ in a subcube of diameter $|A|$, so it is stable iff $s\ge|A|$; and $|A|=n$
  for $A=$ Dirs. Both directions (written out after the third audit, B3):
  - if $s\ge|A|$, the ball of radius $s$ is the whole subcube, so
    $R_{s+1}(w,A)=R_s(w,A)$;
  - if $s<|A|$, the subcube is a copy of $Q_{|A|}$, in which $w$ has eccentricity
    $|A|$ (as in the proof of Lemma 4). So some vertex $x$ of the subcube is at
    distance exactly $s+1\le|A|$ from $w$, and $x\in R_{s+1}(w,A)\setminus R_s(w,A)$.

  So the guard fails iff $s<n$, and step $9+L+2n$ writes SC, the set of all subcubes.
- **M10 to M12.** Lemma 5 gives fr. Lemma 6, items 1 and 2, gives BL. Items 3 to 7 give
  dr, ex and hv; item 4 puts $K(\beta)$ in SC, where fr is stored.
- **M13a, round $r$, step $t_0+2r-1$, $1\le r\le n$.** By (O$_{i-1}$):
  - for each block $\beta$ of dimension $\le r-2$: pts$(\beta)=\mathrm{Pt}(\beta)$, and
    pb$(q)=\beta$ for $q\in\mathrm{Pt}(\beta)$;
  - for each block $\beta$ of dimension $1,\dots,r-2$: se$(\beta)=\mathrm{Sp}(\beta)$, and
    sd$(X)=m$ for $X\in\mathrm{Sp}(\beta,m)$;
  - pts, se, sd and pb are $\emptyset$ at all other locations (everywhere, if $r=1$).
  - (O$_{i-1}$) gives the *last* scheduled write to a location. For pb and sd it is the
    only one, because the schedule writes no location of pb or sd twice over the run
    (citations added after the third audit, B2):
    - an atom lies in exactly one pair (Lemma 2), so pb$(a)$ is scheduled once, at step
      $t_0+1$, for the leaf block of that pair;
    - a point of dimension $\ge1$ is a set and lies in $\mathrm{Pt}(\beta)$ for one block
      $\beta$ only (Fact S(b)), so pb$(q)$ is scheduled once, for that block;
    - a split element lies in $\mathrm{Sp}(\beta,m)$ for one pair $(\beta,m)$ only (Fact
      S(c)), so sd$(X)$ is scheduled once, with that $m$.
  - The guard $\forall\beta\ \mathrm{pts}(\beta)\ne\emptyset$ fails: blocks of dimension
    $r-1\le n-1$ exist and have pts $=\emptyset$.
  - Exactly the blocks of dimension $r-1$ are ready. A block of dimension $\le r-2$ has
    pts $\ne\emptyset$. A block of dimension $d\ge r$ has $\mathrm{ex}(\beta)\ne\emptyset$,
    and for $m\in\mathrm{ex}(\beta)$ its half blocks have dimension $d-1\ge r-1$
    (Lemma 6, item 7) and pts $=\emptyset$. A block of dimension $r-1$ has pts $=$ se
    $=\emptyset$, and all its half blocks, of dimension $r-2$, have their points.
  - $r=1$. The ready blocks are the leaf blocks $\{p\}$, with $\mathrm{ex}=\emptyset$
    (Lemma 6, item 8). The leaf branch writes pts$(\beta)$ := $p=\mathrm{Pt}(\beta)$ and
    pb$(a)$ := $\beta$ for the two atoms $a\in p$.
  - $r\ge2$. Let $\beta$ be ready, of dimension $d=r-1\ge1$, and $m\in\mathrm{ex}(\beta)$.
    Then hv$(\beta,m)$ is the 2-set of half blocks along $m$, and their pts are their
    2-sets of points. So SE$(\beta,m)$ is the set of the two perfect matchings between
    these 2-sets. By the definition of $x_m(\ell)$ and the proof of A-04 Lemma A (items 2
    and 3; Proposition C), these are the two split elements of $\beta$ along $m$, $\{\{a,b\},\{\bar a,\bar b\}\}$ and
    $\{\{a,\bar b\},\{\bar a,b\}\}$. So SE$(\beta,m)=\mathrm{Sp}(\beta,m)$, and the step
    writes se$(\beta)$ := $\mathrm{Sp}(\beta)$ and sd$(X)$ := $m$ for
    $X\in\mathrm{Sp}(\beta,m)$.
- **M13b, round $r$, step $t_0+2r$, $1\le r\le n$.** $S_{i-1}$ holds in addition the
  writes of step $t_0+2r-1$.
  - $r=1$. se is $\emptyset$ everywhere, so no block has pts $=\emptyset$ and
    se $\ne\emptyset$. Only mode is written.
  - $r\ge2$. The blocks with pts $=\emptyset$ and se $\ne\emptyset$ are those of
    dimension $d=r-1$. Let $\beta$ be one, and $X\in\mathrm{Sp}(\beta,m)$.
    - Let $m'\in\mathrm{ex}(\beta)\setminus\{m\}$; such $m'$ exist only if $d\ge2$. A
      point $h$ of a half block along $m$ has dimension $d-1\ge1$. It consists of one
      split element per direction of
      $\mathrm{ex}(\beta)\setminus\{m\}$, and each of them received sd at step
      $t_0+2d-1$, in round $d$. No other write to these locations is scheduled (Fact
      S(c); see the M13a item; citation added after the third audit, B2). So
      sp$(h,m')$ is the split element of $h$ along $m'$, that is $\mathrm{sp}(h,m')$ of
      A-04 §3.2, item (sp), and Q$(X,m')$ is the quarter set of $X$ along $m'$ of A-04
      §3.2.
    - By A-04 §3.2, **Lemma G (G2)** (the quarter-set gluing, written out with its proof
      after the referee audit A-12, D1), two split elements of $\beta$ along different
      directions have equal quarter sets iff they have the same value.
    - So, by **A-04 Lemma G (G3)**, Cls$(\beta,X)$ is the set of the $d$ split elements of
      $\beta$ of the value of $X$, one per direction. This is the point
      $\mathrm{pt}_{S,j}(\ell)\in\mathrm{Pt}(\beta)$ that contains $X$. For $d=1$ the
      class is $\{X\}$, which is also that point, since $D(S)$ has one element ((G3) covers
      $d\ge1$). Rounds $1,\dots,r$ of M13 compute exactly the 2-sets of A-04
      **Proposition C**, by dimension.
    - So the step writes pts$(\beta)$ := $\mathrm{Pt}(\beta)$ and pb$(q)$ := $\beta$ for
      $q\in\mathrm{Pt}(\beta)$.
- **Step $t_0+2n+1$.** Every block has dimension $\le n-1$, so every block has
  pts $\ne\emptyset$. The guard holds, and only mode := M14 is written.
- **M14, round $k$, step $t_0+2n+1+k$, $1\le k\le n+1$.** By (O$_{i-1}$): done $=1$ and
  nu $=\nu$ on the subcubes of dimension $\le k-2$, and $\emptyset$ elsewhere; pts, sd
  and pb as at the end of M13.
  - The guard fails: the subcubes of dimension $k-1$ have done $=\emptyset$. As for
    blocks, exactly the subcubes of dimension $k-1$ are ready; their halves along each
    $m\in\mathrm{fr}(C)$ are the two halves of Lemma 6, item 6.
  - $k=1$. $C=\{w\}$ with $w=\mathrm{star}(v)$, and nu$(C)$ := tau$(w)=\tau^t_v=\nu_{\{v\}}$
    (Lemma 3; the leaves of A-04).
  - $k\ge2$. For $m\in\mathrm{fr}(C)$ the halves $H,H'$ have nu $=\nu_H,\nu_{H'}$. For a
    tuple $A\in\nu_H$ and a direction $D\notin\mathrm{fr}(H)$, pb of the component of $A$
    in direction $D$ is its block, whose dr is $D$. This is the only write to that
    location (Fact S(b), and Lemma 2 for atoms; see the M13a item; citation added after
    the third audit, B2). So comp$(A,D)$ is that component.
    prod$(\mathrm{blk}(C,D),a,b)$ is $a\cdot_mb$ of A-04, unique by Lemma A. So
    $J(C,m)=\nu^{(m)}_C$. By A-04 Lemma B all $J(C,m)$ equal $\nu_C$, and the step writes
    done$(C)$ := $1$ and nu$(C)$ := $\nu_C$.
- **Step $T$.** All subcubes are done, so the guard holds. The top subcube is $V$
  (Lemma 5). The step writes Output := $[\nu_V\ne\emptyset]$ and Halt := $1$.

(b) **Consistency.**
- **Shape of a step.**
  - Only the rule of one mode contributes, by (a).
  - Within it, every conditional chooses one branch for each value of the bound
    variables.
  - So two updates can clash only if they are instances of one do-forall, or come from
    distinct update rules of that mode that write the same function.
- **Distinct functions** (wording corrected after the second audit, A6, and after the
  third audit, B1). Two distinct update rules of one mode that write the same function
  lie in the two branches of one conditional. This happens only for `mode` in M13a
  (M14 or M13b) and for nu in M14 (leaf or join). Only one branch fires for each value
  of the bound variables. For `mode` (rewritten after A-12, D6): by the bracketing
  convention of the program text, every `mode :=` stands outside every do-forall, after
  its `enddo`, at the level of a branch. So `mode` is written at most once in each step.
  The M14 rounds do not write `mode`. So it suffices to look at the instances of each
  do-forall.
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
  - **M13a, leaf branch (step $t_0+1$).** It writes pts(β) for β the bound variable, and
    pb(a) for the two atoms $a$ of the pair $\mathrm{TheUnique}(\beta)$.
    - By (a), the leaf blocks are the singletons $\{p\}$ (Lemma 6, item 8). Distinct leaf
      blocks have distinct pairs, and distinct pairs are disjoint (Lemma 2).
    - So each atom is written by exactly one instance, with the value its own leaf
      block.
  - **M13a, other branch (steps $t_0+2r-1$, $r\ge2$).** It writes se(β) for β the bound
    variable, and sd(X) := m for $X\in\mathrm{SE}(\beta,m)$.
    - By (a), $\mathrm{SE}(\beta,m)=\mathrm{Sp}(\beta,m)$: split elements of $\beta$
      along $m$ in the sense of A-04. By Fact S(c), such an $X$ determines $\beta$ and
      $m$.
    - So two instances $(\beta,m,X)$ and $(\beta',m',X')$ with $X=X'$ have $\beta=\beta'$
      and $m=m'$, and write the same value.
  - **M13b (steps $t_0+2r$, $r\ge2$).** It writes pts(β) for β the bound variable, and
    pb(Cls(β,X)) := β for $X\in\mathrm{se}(\beta)$.
    - By (a), Cls(β,X) $\in\mathrm{Pt}(\beta)$, a point of dimension $d\ge1$, a set.
    - By Fact S(b), points of distinct blocks are distinct. So equal locations come from
      the same β and carry the same value β.
    - The locations pb(a) of the leaf branch are atoms, written at step $t_0+1$, another
      step.
- **Updates that repeat a location.** Some locations are rewritten in later steps (cl,
  PD, R4, mode). That is not a clash: a clash is within one action (BGS §4.6).
- So the action of step $i$ is consistent. $\square$

*Proof of Lemma 7.* Induction on $i$.
- **$i=0$.** (C$_0$) says nothing. $S_0$ is the initial state: every dynamic function
  has empty extent (BGS §4.3, p. 12), and the schedule lists no writes for steps $\le0$.
  So (O$_0$) holds. In particular `mode` $=\emptyset=$ M1 in $S_0$ (§1, A3), and Halt
  fails.
- **From $i-1$ to $i$, $1\le i\le T$.** Assume (C$_{i-1}$) and (O$_{i-1}$). Halt fails
  at $S_{i-1}$, so the run goes on to step $i$ (BGS §4.7). By Lemma 8, the action of the
  rule at $S_{i-1}$ is the set of writes of step $i$, and it is consistent. By BGS §4.6
  a consistent action fires all its updates at once, and all other locations keep their
  values. So $S_i$ is as (O$_i$) says, and (C$_i$) holds.
- **The particular statements** are read off (O$_{t_0+2n+1}$), (O$_{T-1}$) and (O$_T$).
  Halt is written only at step $T$, with the value $1$. So the run stops at $S_T$ (BGS
  §4.7). $\square$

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
| sp(h,m') in Q, where its value is used ($m'\ne\mathrm{sd}(X)$) | A-04 Lemma A (A3) and §3.2 item (sp), and (O$_{i-1}$) in Lemma 8 (a) for the stored sd: a point has exactly one split element per direction of its extent (corrected after the second audit, A1, A2; citation sharpened after A-12) |
| partner $h'=\mathrm{TheUnique}(\pi\setminus\{h\})$ in Q, for a pair $\pi\in X$ | Fact S(b): the two points of $\pi$ lie in distinct half blocks, so they are distinct (row added after the second audit, A2) |
| comp(T,D) in J | A-04 Lemma B: a tuple has one point in each outside block; Fact S(a) and Lemma 6, item 3: dr∘pb identifies the direction |
| prod(β,a,b) in J | A-04 §3.2, proof of Lemma A, items 2 to 4, and (A1): along the split direction the pair $\{a,b\}$ lies in exactly one of the two split elements $M^i_0,M^i_1$ (items 2, 3); split elements along other directions contain no pair of points of these half blocks (item 4); the two points have no common element (A1). So exactly one point qualifies (citation sharpened after the second referee audit, N6) |
| nu(C) := TheUnique{J(C,m)}, M14 | A-04 Lemma B: all $J(C,m)$ are equal |
| tau(TheUnique(C)) at leaves, M14 | Lemma 5: a subcube with empty free set has one vertex |
| top subcube, M14 | Lemma 5: exactly one subcube has free set Dirs |

**TheUnique of $\emptyset$ inside Cls, value discarded** (added after the second audit,
A2).
- Under BGS semantics every subterm has a value. The Boolean connectives are functions
  of the values of their arguments, so no short-circuit is defined (§4.2, pp. 11–12,
  reread in full text in this run).
- In $\mathrm{Cls}(\beta,X)$ the term $\mathrm{Q}(X,\mathrm{sd}(Y))$ also has a value
  when $\mathrm{sd}(Y)=\mathrm{sd}(X)=m$. Then $\mathrm{sp}(h,m)$ is TheUnique of
  $\emptyset$: no split element of $h$ has direction $m$. For $d=1$, $h$ is an atom and
  $\{Y'\in h:\dots\}=\emptyset$.
- The value is $\emptyset$ (§4.2). It is discarded, because the conjunct
  $\mathrm{sd}(Y)\ne\mathrm{sd}(X)$ is false.
- Computed by the second audit, which evaluates every subterm of the guard of Cls: 1152,
  6912 and 34560 such evaluations per run at $n=3,4,5$, with the same objects and output
  (`checks/audit2_A-07_interpreter.log`, last column). It found no other TheUnique of a
  non-singleton.

**Theorem (proved: third ruling, `ledger/2026-12-07-A-07-chair-3.md`).** Let $n\ge3$.
- The program of this part, run on $(U,R)\cong\mathfrak G^t$ over $Q_n$ in the convention
  of E1, halts after exactly $5n+\lceil\log_2(n-1)\rceil+15$ steps.
- It halts with Output true iff $\sum_vt(v)=0$.
- It uses no counting.
- With $p(N)=N$ and $q(N)=20N^2$, the triple $(\Pi,p,q)$ is a PTime program in the sense
  of BGS §5.1 (p. 17) that accepts $K_0$ and rejects $K_1$.
- Hence $(K_0,K_1)$ is $\widetilde{\mathrm{CPTime}}$ separable.
- *This is a promise result* (added after A-12, D7). Nothing is claimed about the run on
  structures outside $K_0\cup K_1$. The referee's run shows that on a corrupted input
  (one adjacency moved; outside the class) the program may halt and accept, whatever the
  parity of the uncorrupted graph (`checks/audit_A-12_corrupt.log`). BGS p. 17 allows
  this. So the Theorem must not be quoted as "the program decides whether a graph is an
  even CFI graph"; it separates $K_0$ from $K_1$, or decides parity under the promise
  that the input lies in $K_0\cup K_1$.

*Proof.* Lemmas 1 to 6 and Fact S give the preprocessing. Lemma 7, proved with Lemma 8 by
one induction on the step number, gives the objects, that every step is consistent and
fires, and that the run halts at step $T$ (corrected after the second audit, A1). Lemma 8
uses A-04 Lemma G and Proposition C at M13b (cited after A-12, D1). The run
starts in M1 because M1 $=\emptyset$ (§1, A3). A-04 Lemma B at $C=V$ gives the output.
§5.1 counts the steps and §5.2 the active objects. The full run halts within both bounds, so the run of
$(\Pi,p,q)$ in the sense of BGS p. 17 is the full run. $\square$

**Which parts are which.**

Set to the third ruling, `ledger/2026-12-07-A-07-chair-3.md`: the Theorem and every part
it rests on are **proved**. The audit record, with every defect found and closed and the
audit that found it, is in the header (corrected after the third referee audit, E1).
In the words of the chair's correction: "several defects were found across five audits, one of them an error outside the theorem and the rest gaps or omissions inside its
proof; all are closed; the last audit found nothing used without a written proof."

| Part | Status |
| --- | --- |
| Lemma A, Lemma B and the Theorem of A-04 §3.2 (the objects and accept iff even) | proved (third ruling). Two A-04 audits, A-07 audits 2 and 3, A-12: pass. Lemma A restated in A-04 as one recursion with the definition after A-12 (D3, D4), and strengthened; the referee's second audit: pass |
| A-04 Lemma F (face independence) | proved (third ruling). Stated and proved after A-12 (D2); the referee's second audit: pass |
| The gluing by quarter sets: A-04 Lemma G and Proposition C | proved (third ruling). Written out with its proof after A-12 (D1), which found it missing; the referee's second audit: pass. Before that it was checked by implementation only |
| Lemmas 1 to 5 | added in A-07; A-07 audit 1: proofs complete, "may be ruled proved"; proved (third ruling) |
| Lemma 4, exact count | eccentricity sentence added after A-07 audit 1; audited by A-07 audits 2, 3 and A-12 |
| Lemma 6 | proof written after A-07 audit 1 (D3); audited by A-07 audits 2, 3 and A-12 |
| Lemma 7 | A-07 audit 1: correct given Lemmas A, B, with gap D2; the gap is closed by Lemma 8. A-07 audit 2: complete given Lemmas A, B, but circular with Lemma 8 (A1). Restated after audit 2 as one induction on the step number, with a schedule of the run. A-07 audit 3 and A-12: pass |
| Fact S, Lemma 8 | added after A-07 audit 1 (D2). A-07 audit 2: correct for every function and mode, circular citation of Lemma 7 (A1). Lemma 8 restated after audit 2 as the inductive step. A-07 audit 3 (B1–B3 corrected) and A-12: pass. After A-12: Lemma 8 (a), M13b, cites A-04 Lemma G and Proposition C; Lemma 8 (b), remark on `mode`, rewritten for the bracketing (D6); the referee's second audit: pass. Proved (third ruling) |
| Program text | A-07 audit 1: legal, no choice, no counting. A-12: checked construct by construct. After A-12: closing marks `endif`, `enddo` added, no update rule changed (D6); the referee's second audit compared it rule by rule with the old text and with its own interpreter: pass |
| Steps, active objects | A-07 audit 1: correct, recounted. A-12: recounted, equal for $n=3..7$; they rest on Lemmas 7 and 8; computed for $n=3..7$ |
| Work under $W$ (§5.3) | rewritten after A-07 audit 1 (D1); derived; not part of the Theorem |

## 5. Bounds

### 5.1 Steps (derived; computed equal for $n=3,\dots,7$)

The count starts at step 1 in M1, because the initial value of `mode` is $\emptyset$
(BGS §4.3) and M1 $=\emptyset$ (§1; added after the second audit, A3). The step number of
each phase is in the schedule of §4, before Lemma 7.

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
| constants and modes: the ordinals $0,\dots,14$, which are M1 to M14 (§1); $0,1$ are also false, true | $15$ |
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
| per block of dimension $d\ge1$: se, $2d$ split elements, $4d$ pairs of points, 2 points, pts | $1+2d+4d+2+1=6d+4$ |
| entries | $3^n$ |
| non-leaf tuples | $\tfrac12(5^n-4^n-1)$; for even input the top entry adds the empty tuple, which is $0$, already counted among the constants |

(Rows "per block" and "non-leaf tuples" corrected after the second audit, A5. The first
version had $7d+3$, still an upper bound for $d\ge1$, and "plus 1 if even", which adds
no object that is not already counted.)

The table has 17 rows. Each row is at most $n^25^n$ for $n\ge3$, except the per-block
row, which is at most $(6n-2)n3^{n-1}\le4n^23^n$, since $d\le n-1$. So the sum is at
most $20n^25^n$.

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
exactly 2 in every case. The cause is the HF encoding of the 15 mode constants. The
second audit checked it (its Evidence 7; corrected here after that audit, A4):
- the script uses the von Neumann ordinals $0,\dots,14$; besides $0$ and $1$, they add the
  13 objects $2,\dots,14$;
- the first auditor used M1 $=0$ and the modes $\{\cdots\{1\}\cdots\}$ with $2$ to $15$
  braces; besides $0$ and $1$, their transitive closures add the 15 objects $\{1\}$ to
  the 15-fold $\{\cdots\{1\}\cdots\}$, among them $\{1\}$, which is no mode;
- the second auditor's interpreter runs both encodings on the same inputs. It gives the
  script's numbers with the first and the first auditor's with the second, for $n=3,4$
  (`checks/audit2_A-07_interpreter.log`, columns active(vn) and active(chain)).

Neither count is wrong; the count depends on the encoding by a constant. The first
version of the script
counted one more than the auditor, because it stored modes as strings and marked
arguments of locations with value $\emptyset$.

Small cases decide nothing asymptotic.

## 7. Not verified

- (Updated after A-12, D5.) Lemma 6 (written proof), Fact S, Lemma 8 and the exact-count
  sentence of Lemma 4 were added after the first audit. A-07 audits 2 and 3 and the
  referee audit A-12 checked them. The cost count of §5.3 was not recomputed by any audit
  after the first (A-12 checked only its dominant term); it is not part of the Theorem.
- (Set to the third ruling.) The revision after A-12 (A-04 Lemma A as restated, Lemma F,
  Lemma G, Proposition C; the citations here; the bracketed program text; the remark on
  `mode` in Lemma 8 (b)) passed the referee's second audit. That audit compared the
  program text with its own interpreter only. The agreement with
  `checks/A-07_bgs_program.py` and `checks/audit2_A-07_interpreter.py` rests on my reading
  of those scripts. The changes of §11 (B2, B3, B5) were first audited by A-12.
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
- The schedule of the run, the induction hypothesis (C$_i$), (O$_i$), the restated
  Lemmas 7 and 8 and the remark on TheUnique of $\emptyset$ were written after the second
  audit (A1, A2); A-07 audit 3 and the referee A-12 audited them (status set to the third
  ruling). The mode column of the schedule was compared by
  hand with the expected trace in `checks/audit2_A-07_interpreter.py` (line 449), which
  the second audit's runs matched for $n=3..7$. They agree step for step. No script was
  rerun or changed in this correction.

## 8. Exact claim

**What is claimed** (proved: third ruling, `ledger/2026-12-07-A-07-chair-3.md`).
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
- **Promise** (added after A-12, D7). The claim is a promise separation of $K_0$ from
  $K_1$. Nothing is claimed about structures outside $K$; the referee's run shows that
  such a structure may be accepted (`checks/audit_A-12_corrupt.log`).
- **What it rests on** (updated after A-12, D1, D5). A-04 Lemma A, Lemma F, Lemma G (the
  quarter-set gluing), Proposition C and Lemma B, and Lemmas 1 to 8 and Fact S of this
  note. Lemma G was written out with its proof only after A-12, which found it missing;
  the referee's second audit passed it, and the third ruling restored "proved". The audit
  record is in the header.
- Whether the result is known is for A-08.

## 9. Changes after the first audit

Audit: `ledger/2026-12-07-A-07-auditor-1.md`. Lemma numbers 1 to 7 are unchanged; Fact S
and Lemma 8 were added after the first audit (wording corrected after the second audit,
A7).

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

## 10. Changes after the second audit

Audit: `ledger/2026-12-07-A-07-auditor-2.md` (pass, defects A1 to A8). Nothing else was
changed. No script was changed or rerun. Lemma numbers are unchanged.

- **A1 (circular citation of Lemmas 7 and 8).** §4, from "Lemmas 7 and 8: one induction
  on the step number" to the end of "Proof of Lemma 7".
  - Added: an opening paragraph; "Notation" ($L$, $t_0$, $T$, $S_i$, $\mathrm{Pt}$,
    $\mathrm{Sp}$); the table "Schedule of the run"; "Round timing"; "The induction
    hypothesis" (C$_i$), (O$_i$).
  - Lemma 7: the statement is now (C$_i$) and (O$_i$) for all $i\le T$, with the former
    statement as its particular cases. The former proof (Points, Entries, Every step
    fires) is replaced by "Proof of Lemma 7", an induction on $i$ that applies Lemma 8 at
    each step.
  - Fact S: text unchanged; one closing sentence added (it does not use the run).
  - Lemma 8: the statement is now the inductive step. Hypothesis (C$_{i-1}$),
    (O$_{i-1}$); conclusion: the action at $S_{i-1}$ is the scheduled one and is
    consistent. Its proof has two parts. Part (a) is written in this correction; it carries the former
    Points and Entries arguments of Lemma 7, step by step. Part (b) is the former proof of
    Lemma 8, with these changes:
    - "Shape of a step", first item: "the rule is a conditional on `mode`, so …" replaced
      by "Only the rule of one mode contributes, by (a)";
    - "Distinct functions": the A6 correction (below);
    - the three M13 items carry their step numbers; leaf branch: "By (a)" and "distinct
      pairs are disjoint (Lemma 2)" added; other branch: "By (a),
      SE$(\beta,m)=\mathrm{Sp}(\beta,m)$" added before Fact S(c), and the sentence
      "Within one round, split elements of different blocks are distinct" removed (it
      is implied by Fact S(c)); M13b: "By Lemma 7" replaced by "By (a)", and the last
      item shortened to "written at step $t_0+1$, another step";
    - "Updates that repeat a value" renamed "… a location", with "BGS §4.6";
    - the last line now says that the action of step $i$ is consistent.
  - Table "Uses of TheUnique", row sp: "Lemma 7" replaced by "(O$_{i-1}$) in Lemma 8 (a)".
  - Theorem, proof: the second sentence restated; one sentence on M1 $=\emptyset$ added.
  - Table "Which parts are which", rows "Lemma 7" and "Fact S, Lemma 8": audit 2 and the
    restatement recorded.
  - §5.1: one paragraph before the table, pointing to the schedule.
  - §7: one bullet added (the restatement is unaudited).
- **A2 (TheUnique).**
  - §1, bullet "TheUnique": "applied only to sets proved to be singletons" replaced by
    "applied to a set proved to be a singleton wherever its value is used"; one sentence
    added on the discarded subterm.
  - §4, table "Uses of TheUnique": row sp restricted to uses where the value is used; a
    row for the partner $h'$ in Q added (Fact S(b)).
  - §4, after the table: the remark "TheUnique of $\emptyset$ inside Cls, value
    discarded", with the counts of the second audit.
- **A3 (M1 $=\emptyset$).**
  - §1, bullet "Modes": M1 $=\emptyset$ stated, with the reason (BGS §4.3, p. 12); the
    encoding of the script stated (von Neumann ordinals). The example
    "($0,1,\{1\},\dots$)" is removed, since it is not the script's encoding.
  - §4, after the description of the rule: the paragraph "Initial condition".
  - §4, schedule, row 1, and Lemma 8 (a), first item; "Proof of Lemma 7", case $i=0$.
  - §4, Theorem, proof; §5.1, the paragraph before the table.
- **A4 (difference of 2 in the active objects).** §6, paragraph "Comparison with the
  auditor's count": "The likely cause … this was not checked" replaced by the cause, as
  the second audit checked it.
- **A5 (§5.2).** Row "per block": $7d+3$ replaced by $1+2d+4d+2+1=6d+4$. Row "non-leaf
  tuples": "plus 1 if even" replaced by the remark that the empty tuple is $0$. A note
  under the table. The sentence after it: $(7n+3)n3^{n-1}$ replaced by
  $(6n-2)n3^{n-1}$; the bound $4n^23^n$ and the total $20n^25^n$ are unchanged.
- **A6 (wording in §4).**
  - Description of the rule: "Every do-forall ranges over a stored set" replaced by
    "Every do-forall ranges over a term, as BGS §4.5 (p. 14) allows", with the list of
    ranges that are not stored sets.
  - Lemma 8 (b), "Distinct functions": "with two exceptions" and its two items replaced
    by "Within one branch of every conditional, distinct update rules write distinct
    dynamic functions; there are no exceptions", with the two places where one function
    has rules in the two branches of one conditional (`mode` in M13a, nu in M14), and
    the remark on `mode := Mk` after a do-forall on the same line. The audit's
    suggested wording, "No mode has two update rules for one function", is not used,
    because of these two places.
- **A7 (the word "new").** §9, first paragraph: "Fact S and Lemma 8 are new" replaced by
  "were added after the first audit". The earlier hand-in
  `ledger/2026-12-07-A-07-builder-2.md` is a record and is not edited; its "derived, new"
  means "added after the first audit".
- **A8 (scope in A-04).** `notes/a/A-04-hypercube-dp.md`, paragraph "Outcome in one
  paragraph", the sentence on Q4: now "it answers the E1 version of `STATE.md` Q4 …; the
  literature's version, posed for Pago's structures with the $e^0e^1$ edge, is not
  covered here or in A-07; it is the subject of A-10".

## 11. Changes after the third audit

Audit: `ledger/2026-12-07-A-07-auditor-3.md` (pass, defects B1 to B6). Corrected here:
B1 to B5. B6 concerns the third builder hand-in only, which is a record and is not edited.
Nothing else was changed: no program text, no other bound, no statement of a lemma or of
the Theorem. No script was changed or rerun. No other note was edited.

- **B5 (mode constants).**
  - §1, bullet "Modes": the program now fixes all mode constants. The sentence reads:
    "The program uses the von Neumann ordinals $0,\dots,14$ as its mode constants, in the
    order of the code: M1 $=0=\emptyset$, M2 $=1$, …, M12 $=11$, M13a $=12$,
    M13b $=13$, M14 $=14$."
  - The sentences "The script takes the von Neumann ordinals …" and "Another choice of
    the other 14 constants changes the number of active objects by a constant only (§6)"
    are removed. Added in their place: "(the script uses the same constants)" and a
    sentence saying that the 15 ordinals and their transitive closures are 15 objects.
  - §5.2, row "constants and modes": $O(1)$ replaced by $15$, with the ordinals named.
    The total $20n^25^n$ is unchanged.
- **B1 (wording).** §4, Lemma 8 (b), "Distinct functions": the first sentence is now "Two
  distinct update rules of one mode that write the same function lie in the two branches
  of one conditional. This happens only for `mode` in M13a (M14 or M13b) and for nu in
  M14 (leaf or join)." That is the audit's suggested fix. The sentence "Within one branch
  of every conditional, … there are no exceptions" is removed.
- **B2 (citations).** §4, Lemma 8 (a):
  - item M13a: a sub-item added after the description of the state. (O$_{i-1}$) gives the
    last scheduled write. For pb and sd it is the only one, by Lemma 2 (atoms), Fact S(b)
    (points of dimension $\ge1$) and Fact S(c) (split elements);
  - item M13b: "No other write to these locations is scheduled (Fact S(c) …)" added;
  - item M14, $k\ge2$: "This is the only write to that location (Fact S(b), and Lemma 2
    for atoms …)" added.
- **B3 (both directions).** §4, Lemma 8 (a), item M9: two sub-items added. They prove
  "stable iff $s\ge|A|$" in both directions. The "only if" direction uses the
  eccentricity $|A|$ of every vertex of $Q_{|A|}$, as in the proof of Lemma 4.
- **B4 (location ranges).** §4, schedule: the ranges are now written in rows $4$ (GV),
  $5$ (vertices of $Q_n$), $6$ and $6+s$ ($p\in P$), $8+L+n+s$ ($w\in$ Vb,
  $A\in$ PD$_n$), $10+L+2n$ ($C\in$ SC) and $t_0$ ($\beta\in$ BL, and
  $m\in\mathrm{ex}(\beta)$ for hv).

Left as they were, because the dispatch did not list them:
- the third audit's observations O1 to O3;
- the remark in Lemma 8 (b) that `mode := Mk` in M12 follows a do-forall "on the same
  line". In the code it stands on its own line, and the audit (Evidence 5) calls both
  readings harmless.

## 12. Revision after the referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-1.md` (pass, minor revision, defects D1 to D8).
Ruling: `ledger/2026-12-07-A-07-chair-2.md`. No update rule of the program, no bound and
no statement of a lemma or of the Theorem of this note was changed, except for the added
sentence on the promise. In A-04, Lemma A was strengthened by the new clauses (A2), (A3)
and "the two points have no common element", all proved (sentence corrected after the
second referee audit, N2). No script of this note was changed or rerun.

| Defect | Change | Location |
| --- | --- | --- |
| D1 (gluing lemma has no written proof) | The lemma is written out with its proof in A-04 §3.2 as Lemma G, with Proposition C. Cited by number at Lemma 8 (a), item M13b, in the proof of the Theorem, in §8 "What it rests on" and in the table "Which parts are which" | §4, Lemma 8 (a), M13b; §4, Theorem, proof; §4, table; §8 |
| D2 (face independence) | A-04 Lemma F; cited at the notation $\mathrm{Pt}(\beta)$ | §4, Notation |
| D3 (Lemma A clause, Fact S) | The clause is proved in A-04 Lemma A, (A3), item 4, from (A2), without citing this note. A paragraph on the order of proof between the two notes | §4, after Fact S; table "Uses of TheUnique", row sp |
| D4 (one recursion) | In A-04 §3.2; Lemma 8 (a), M13a, cites the proof items | §4, Lemma 8 (a), M13a |
| D5 (stale status) | Header, table "Which parts are which", §7 and §8 updated with audits 2, 3, A-12 and both rulings | header; §4 table; §7; §8 |
| D6 (no closing marks) | A bracketing convention stated once; `endif` and `enddo` added throughout the program text; the scope of each `mode :=` listed; compared with the three interpreters, which implement this reading. The remark on `mode` in Lemma 8 (b) rewritten to match | §4, "Bracketing convention" and the code; Lemma 8 (b), "Distinct functions" |
| D7 (promise result) | One sentence after the Theorem, and one item in §8 | §4, Theorem; §8, "Promise" |
| D8 | Concerns A-04 §4 only; corrected there | A-04 §4 |

The remark of §11 ("Left as they were …") about `mode := Mk` "on the same line" is
superseded by the bracketing convention.

## 13. Editorial corrections after the second referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-2.md` (pass, accept; editorial defects N1 to N6).
Ruling: `ledger/2026-12-07-A-07-chair-3.md` ("proved" restored). No statement, no proof
step and no program text was changed here.

| Defect | Change | Location |
| --- | --- | --- |
| N2 | §12 now says that A-04 Lemma A was strengthened | §12, first paragraph |
| N3 | "audited four times with no error found" replaced by the audit record as the third ruling states it | header; table "Which parts are which"; §8 |
| N6 | Row prod cites items 2 to 4 of the proof of A-04 Lemma A and (A1) | §4, table "Uses of TheUnique" |
| Status | Header, Theorem, table "Which parts are which", §7 and §8 set to the third ruling | as named |

N1, N4 and N5 concern A-04 only; see A-04 §10.

## 14. Corrections after the third referee audit (7 Dec 2026)

Audit: `ledger/2026-12-07-A-12-auditor-3.md` (fail on the audit record only, E1).
Chair: the correction of 23:20 in `ledger/2026-12-07-A-07-chair-3.md`. No statement, no
proof step and no program text was changed.

| Item | Change | Location |
| --- | --- | --- |
| E1 (audit record) | The record lists every defect found and closed, with the audit that found each, and ends with the chair's corrected sentence | header, "Audit record"; preamble of "Which parts are which" |

E2 and O1 concern A-04 only; see A-04 §11.

