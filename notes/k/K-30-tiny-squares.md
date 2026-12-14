# K-30. Tiny squares

Builder run 341, 14 Dec 2026; revised in builder run 357 after the first audit (run 354,
`ledger/2026-12-14-K-30-auditor-1.md`, defects D1 to D10; each corrected passage says so).
Issue K-30 of `e2/BOARD.md` ("Computation. Tiny squares"). Seed checked: N57 of
`e2/STATE.md` (a claim of the analysis session; checked here, not used). Nothing here is
audited. Parts (ii) and (iii) are not decided.

## 0. Definitions

- **Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
  $x_j$ or $\neg x_j$; no constants. A leaf has depth 0. $D(f)$ is the least depth and
  $L(f)$ the least number of leaves of a formula computing $f$. Monotone formulas have
  leaves $x_j$ only: $D_m$, $L_m$. This is the model of the opening paragraph of
  `e2/STATE.md`. One fixed function at a time; no uniformity.
- **Block composition.** For $h$ on 3 bits, $h\diamond h$ is the function on 9 bits
  $x_0,\dots,x_8$ with block $i=\{x_{3i},x_{3i+1},x_{3i+2}\}$:
  $(h\diamond h)(x)=h(y_0,y_1,y_2)$ with $y_i=h(x_{3i},x_{3i+1},x_{3i+2})$. In bit
  order: variable $p$ of $h$ is bit $p$ of the input number. This is the convention of all
  programs below.
- **Names of variables.** In sections 3 and 4, and in the programs, $x_{ij}$ means
  $x_{3i+j}$: variable $j\in\{0,1,2\}$ of block $i\in\{0,1,2\}$ (the programs print it as
  `xij`).
- $F=\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$, $\mathrm{MAJ}_3(a,b,c)=1$ iff $a+b+c\ge2$.
- **Dual.** $f^d(x)=\neg f(\neg x)$. The dual of a formula (swap $\wedge$ and $\vee$, keep
  the literals) computes the dual function and has the same depth and leaves. $F$ is
  self-dual: $\mathrm{MAJ}_3^d=\mathrm{MAJ}_3$ and $(f\diamond g)^d=f^d\diamond g^d$.
- **Words in the tables.** "computed, exact": a complete search decides the value.
  "exact by bounds": an upper and a lower bound meet; the method of each is named.
  "bound": one side only, with its method. "not decided": the interval and the point where
  the search stopped.

## 1. Part (i): the two programs for N57

### 1.1 What each program computes

Program A: `checks/K-30_maj3sq_mono_depth.c` (given; unchanged). Program B:
`checks/K-30_maj3sq_mono_check.py` (given; unchanged). Both work with the *record* of a
monotone formula $g$: its values on the 27 minimal ones $P_1$ and the 27 maximal zeros
$P_0$ of $F$, as a word of 54 bits $(\alpha,\beta)$; $\alpha$ = the accepted points of
$P_1$, $\beta$ = the accepted points of $P_0$ (the errors). AND and OR act bit by bit.

- Both build $S_0$ = the records of the 9 variables and
  $S_{r+1}=S_r\cup\{s\wedge t,\ s\vee t: s,t\in S_r\}$, with every pair, nothing pruned.
  By induction $S_r$ is exactly the set of records of monotone formulas of depth at most
  $r$ ($s\wedge s=s$ is covered by the copy of $S_r$).
- $Z$ = the elements of $S_3$ with $\beta=0$. Top OR at depth 4 below $F$: the largest
  $|\alpha_p\cup\alpha_q|$ over $p,q\in Z$, $p=q$ allowed.
- Top AND at depth 4 below $F$: the largest $|\alpha_p\cap\alpha_q|$ over
  $p,q\in S_3$ with $\beta_p\cap\beta_q=\emptyset$. Both programs restrict to pairs with
  $|\alpha_p|,|\alpha_q|\ge T$ (a pair below $T$ cannot reach $T$) and take $p$ with
  $|\beta_p|\le13$. This loses no pair: disjoint subsets of a set of 27 cannot both have
  14 elements or more, so one of the two orders of the pair is enumerated.
- A builds the points from the description (two blocks with two ones each; one block full
  and one 1 in each other block) and checks each point against the definition of $F$,
  minimality and maximality. B finds the points by testing all 512 inputs against the
  definition and asserts that there are exactly 27 of each. The lists of A are distinct
  by construction, so the two lists are the same sets; they are in different orders. The
  counts of records do not depend on the order of the bits.
- A also checks that the outer formula $(y_0\wedge y_1)\vee(y_2\wedge(y_0\vee y_1))$,
  applied to the records of the functions $y_i=\mathrm{MAJ}_3(\text{block }i)$, gives the
  target record. It checks no inner formula and builds no formula on 512 inputs (item 7
  of section 4 of `WP-K1-ADD2.md`). The formula with this outer part and the 5-leaf inner
  majorities $(a\wedge b)\vee(c\wedge(a\vee b))$ is verified on all 512 inputs only in this
  run (section 4; `checks/K-30b_classes3.log`; rechecked in `checks/audit_K-30_classes.log`).
  The formula of the audited K-15b is another one: `maj3_composed`
  (`checks/K-15b_formulas_composed.txt`, line 6), outer and inner majority both as
  $(a\vee b)\wedge(a\vee c)\wedge(b\vee c)$; what K-15b checks of it is
  `checks/K-15b_verify_composed.log`, line 6: "maj3_composed sq_maj3 N=9 depth=6
  leaves=36 monotone=True CORRECT on all 512 inputs". (Corrected in the second run; the
  first version credited K-15b with the 25-leaf formula.)

### 1.2 Is the argument of N57, claims 1 to 4, complete for monotone formulas?

Yes, as far as I can check by reading. Step by step:

1. *Reduction to 54 points.* For monotone $g$: $g=F$ iff $g=1$ on $P_1$ and $g=0$ on
   $P_0$. If $F(x)=1$ then $x\ge m$ for some $m\in P_1$ and $g(x)\ge g(m)=1$; if
   $F(x)=0$ then $x\le z$ for some $z\in P_0$ and $g(x)\le g(z)=0$. The lower bound below
   needs less: only that every formula for $F$ is 1 on $P_1$ and 0 on $P_0$.
2. *Top gate.* A formula of depth at most 5 for $F$ is a leaf (impossible: $F$ depends on
   9 variables), or $g_1\circ g_2$ with $D(g_i)\le4$. If $\circ=\wedge$, its dual is a
   monotone formula of the same depth with top $\vee$ that computes $F^d=F$. So take
   $\circ=\vee$. Then $g_i\le g_1\vee g_2=F$, so $\beta(g_i)=0$, and
   $\alpha(g_1)\cup\alpha(g_2)=P_1$.
3. *Depth 4 below $F$.* $g$ with $D_m(g)\le4$ is $p\vee q$ or $p\wedge q$ with
   $p,q\in S_3$ (a formula of depth at most 3 is $p\vee p$). If $\beta(g)=0$: in the OR
   case $\beta_p=\beta_q=0$, so $p,q\in Z$; in the AND case $\beta_p\cap\beta_q=\emptyset$.
   Both cases are enumerated in full (1.1).
4. *Counts.* Top OR: at most 8. Top AND: at most 12, since no pair reaches 13. So every
   $g$ of depth at most 4 below $F$ accepts at most 12 of the 27, and two of them at most
   $24<27$. So $D_m(F)\ge6$. With the formula of depth 6, $D_m(F)=6$.

The step that uses monotonicity is only the base: $S_0$ holds the 9 positive literals.
With negated literals the same records give nothing: on these 54 points the De Morgan
depth is 4 (`checks/K-15b_maj3_dm54.log`, audited in K-15b; its line 7 reads "RESULT exact
depth over P = 4", with a formula of depth 4 in line 8).

### 1.3 Reruns

Built and run once each, from the scratch folder, under the memory watch.

- A: `cc -O3 -I<scratch>/stub -o maj3sq_mono_depth checks/K-30_maj3sq_mono_depth.c`,
  Apple clang 21.0.0, without OpenMP. The header `omp.h` in the include path is the stub
  `checks/K-30b_omp_stub.h` (it defines `omp_get_wtime()` by
  `clock_gettime(CLOCK_MONOTONIC)`; the `omp` pragmas are ignored by the compiler; one
  thread). Run as in the log of the analysis session: `./maj3sq_mono_depth 200`, `... 200
  13`, `... 200 12`. Log: `checks/K-30_maj3sq_mono_depth.log`. Peak 0.08 GB each, 2 to 4 s.
- B: `uv run --python 3.13 --with numpy python K-30_maj3sq_mono_check.py` (numpy 2.5.5).
  Log: `checks/K-30_maj3sq_mono_check.log`. Peak 0.79 GB, 7 s.

Comparison, count by count, with the logs of the analysis session and with N57:

| quantity | N57 | log A (session) | rerun A | log B (session) | rerun B |
|---|---|---|---|---|---|
| $\lvert S_1\rvert,\lvert S_2\rvert,\lvert S_3\rvert$ | 81, 3165, 2283029 | same | same | same | same |
| $\lvert Z\rvert$ (depth $\le3$ below $F$) | 613 | 613 | 613 | 613 | 613 |
| best of $Z$ | 4 | 4 | 4 | 4 | 4 |
| best top OR, depth 4 | 8 | 8 | 8 | 8 | 8 |
| candidates at $T=14$ | | 4197 / 805372 | same | same | same |
| candidates at $T=13$ | | 5574 / 866500 | same | same | same |
| candidates at $T=12$ | | 14304 / 1001572 | same | same | same |
| best top AND | 12 | 12 | 12 | 12 | 12 |
| pairs reaching 13 / 12 | 0 / 369 | 0 / 369 | 0 / 369 | 0 / 369 | 0 / 369 |
| verdict | no depth 5 | no depth 5 | no depth 5 | no depth 5 | no depth 5 |

Every count agrees. "369 pairs" in N57, claim 3, is what both programs print: the number
of ordered pairs $(p,q)$ with $p$ in the list of at most 13 errors, $q$ in the list of all
candidates, disjoint errors and $|\alpha_p\cap\alpha_q|\ge12$. The first version of this
note said that such a pair is counted twice when both parts have at most 13 errors, and
did not check whether that happens. It does not: the audit's own program counts, at
$T=12$, "ordered pairs reaching T: 369 (p = q: 0; both sides <= 13 errors, p != q: 0, so
unordered pairs: 369); distinct sets alpha_p & alpha_q: 45" (`checks/audit_K-30_mono.log`,
line for $T=12$; taken from that log, not recomputed in this run). So 369 is also the
number of unordered pairs of records, and N57's "369 pairs" is accurate as a count of
pairs of records. It is not a number of functions; the distinct sets
$\alpha_p\cap\alpha_q$ number 45.

### 1.4 Independence

- A and B: the same method (records on the same 54 points, the same closure, the same
  split by the top gate, the same threshold trick), written twice by the same analysis
  session, in C and in Python. Independent as code; not independent as method. The list of
  points is found in two ways.
- The program of K-15b (`checks/K-15b_rect.c`, monotone mode on the same 54 points,
  log `checks/K-15b_maj3_mono.log`) is a different method: it keeps only maximal
  rectangles, builds levels 0 to 3, and decides levels 4 and 5 by meet in the middle on
  both sides, without self-duality and without counts. It shares the reduction to the 54
  points. Its level counts are consistent with A and B: level 1 has 81 elements in both;
  level 2 has 1476 maximal elements against 3165 records.
- So the verdict $D_m(F)=6$ now rests on two methods, three programs.
- A fourth check of claim 3 by a third method (SAT) is control C1/C2 of section 3: no
  monotone formula of depth at most 4 that is 0 on the 27 maximal zeros accepts 13 of the
  27 minimal ones (unsat), and one accepts 12 (sat, formula verified below $F$ on all 512
  inputs). Log `checks/K-30b_half_cover.log`. Not verified: the "unsat" answer of C2 is not
  certified by a proof checker; this check of the value 12 rests on the solver.

## 2. Part (iv): kernels on 3 bits

*Scope (a choice of this note).* "Kernel on 3 bits" is taken to mean a function on 3
bits that depends on all 3 variables: 218 functions. Functions of fewer variables are left
out. Classes are those of the group $G$ below (order 12); the NPN classes are a coarser
grouping, used only to arrange the table.

Program `checks/K-30b_classes3.py` (standard library), log `checks/K-30b_classes3.log`
(1.3 s, peak 0.01 GB). Its header states the method; in short:

- $D(h)$ and $L(h)$ for all 256 functions on 3 bits by closure over 8-bit truth tables:
  $S_0$ = the 6 literals, $S_{d+1}=S_d\cup\{a\wedge b,a\vee b:a,b\in S_d\}$; and by leaves,
  $T_1$ = literals, $T_k=\bigcup_{i+j=k}\{a\wedge b,a\vee b:a\in T_i,b\in T_j\}$. Every
  pair is formed; nothing is pruned. So both are exact (computed, exact). Controls in the
  log: $D(\mathrm{MAJ}_3)=3$, $L(\mathrm{MAJ}_3)=5$, $D(\oplus_3)=4$, $L(\oplus_3)=10$.
- 218 functions on 3 bits depend on all 3 variables.
- **The symmetry group for the square (derived; argued by hand).** $G$ of order 12,
  generated by the permutations of the 3 variables and the duality $h\mapsto h^d$. It
  keeps $D$ and $L$ of the square:
  $(h\circ\sigma)\diamond(h\circ\sigma)$ is $h\diamond h$ with its 9 variables permuted,
  and $h^d\diamond h^d=(h\diamond h)^d$. Negation of single inputs or of the output alone
  is not used: $\neg h\diamond\neg h=h^d\diamond h$, and negating input $i$ of the outer
  $h$ replaces the inner $h$ of block $i$ by $\neg h$; neither is in general a renaming of
  $h\diamond h$. (For self-dual $h$ both are: $\neg h(z)=h(\neg z)$ moves the negation to
  the inner literals. So the four $G$-classes of the $\mathrm{MAJ}_3$ family, all
  self-dual, have the same square depth, and the square of $\neg\mathrm{MAJ}_3$ is $F$
  itself. Derived here; checked only by reading.)
- **Counts.** 39 classes under $G$; 10 classes under the full group NPN (permutations,
  negations of inputs, negation of the output), which keeps $D(h)$ and $L(h)$. The program
  computes the orbits and checks that $D$ and $L$ are constant on every orbit of both
  groups.
- **The square.** Upper bounds by substitution: $D(h\diamond h)\le2D(h)$ and
  $L(h\diamond h)\le L(h)^2$ (replace each literal of a formula of $h$ by a formula of $h$
  or of $\neg h$ on its block; $\neg h$ has a formula of the same depth and leaves, by De
  Morgan). Lower bounds: $L(h\diamond h)\ge9$ ($h\diamond h$ depends on all 9 variables);
  Khrapchenko's bound $L\ge|E(A,B)|^2/(|A||B|)$ (statement and proof as Lemma 3.1 of
  `notes/k/K-13-lower-bounds.md`; I read the statement and the start of the proof; the
  same bound is sourced in `notes/k/K-18-self-composition-table.md` through Wegener,
  Theorem 8.2), maximized over the 255 product sets $Q=W^3$, $W\subseteq\{0,\dots,7\}$
  (every block in $W$), with $A,B$ the zeros and ones of $h\diamond h$ in $Q$; the
  restriction bound of section 4, which holds for every $h$ that depends on all 3
  variables, with $\ell=L(h)$:
  $L(h\diamond h)\ge\min\{\sum_i\max(\ell,3m_i): m_i\ge1,\ m_0+m_1+m_2\ge\ell\}$, which is
  9, 14, 17, 18, 26, 32 for $\ell=3,4,5,6,8,10$; and
  $D\ge\max(4,\lceil\log_2 L_{\mathrm{lower}}\rceil)$, since a formula of depth $d$ has at
  most $2^d$ leaves.

Table of the 10 NPN classes (each row: the $G$-classes in it, by the representative
number $\sum_x h(x)2^x$ of the program). $D(h)$, $L(h)$: computed, exact. The square:
the intervals from the bounds just named; "exact" where they meet. Where the lower bound
differs between the $G$-classes of a row, the row gives the range.

| NPN | example | $G$-classes | $D(h)$ | $L(h)$ | $D(h\diamond h)$ | $L(h\diamond h)$ | best lower bound for $L$ |
|---|---|---|---|---|---|---|---|
| 0 | $x_0\wedge x_1\wedge x_2$ | 1, 2, 8, 128 | 2 | 3 | 4, exact by bounds | 9, exact by bounds | 9 variables |
| 2 | $x_0\wedge(x_1\vee x_2)$ | 7, 11, 14, 42, 138, 168 | 2 | 3 | 4, exact by bounds | 9, exact by bounds | 9 variables |
| 7 | $\mathrm{ite}(x_0,x_1,x_2)$ | 27, 46, 172 | 2 | 4 | 4, exact by bounds | $[14,16]$ | restriction |
| 1 | | 6, 9, 40, 130 | 3 | 5 | $[5,6]$ | $[17,25]$ | restriction |
| 4 | $\mathrm{MAJ}_3$ | 23, 43, 142, 232 | 3 | 5 | $[5,6]$ | $[17,25]$ | restriction |
| 6 | | 25, 26, 44, 62, 110, 152 | 3 | 5 | $[5,6]$ | $[17,25]$ | restriction |
| 5 | | 24, 126 | 3 | 6 | $[5,6]$ | $[18,36]$ | restriction |
| 8 | | 30, 45, 106, 154 | 3 | 6 | $[5,6]$ | $[22,36]$ | Khrapchenko |
| 3 | | 22, 41, 104, 134 | 4 | 8 | $[5,8]$ to $[6,8]$ | $[32,64]$ to $[41,64]$ | Khrapchenko |
| 9 | $\oplus_3$ | 105, 150 | 4 | 10 | $[7,8]$ | $[81,100]$ | Khrapchenko |

The per-$G$-class values, with the truth table of each representative, are in the log,
one line per class. "example" names a member only where I checked it by hand. Class 7 is
the class of $\mathrm{ite}$: it is the only class with $D=2$, $L=4$ (log: the 24 functions
of its three $G$-classes), and $\mathrm{ite}$ depends on all 3 variables with $D=2$, $L=4$.
For the $\mathrm{MAJ}_3$ row the lower bound 5 on the depth agrees with the audited
complete search of K-15b on all 512 inputs: `checks/K-15b_small.log`, run
`sq_maj3_depth4` (lines 141 to 149), "points all: |P1|=256 |P0|=256; mode De Morgan", ending
"RESULT depth over P > 4". For $\oplus_3$:
$\oplus_3\diamond\oplus_3=\oplus_9$, $L\ge81$ is Khrapchenko on all inputs, and the depth
is the open cell "7 or 8" of K-15b, section 5.

Status: $D(h)$, $L(h)$ and the class counts are computed, exact (complete closure). The 13
$G$-classes of NPN classes 0, 2 and 7 have $D(h\diamond h)=4$, exact by bounds (upper
$2D(h)=4$ by substitution; lower $\lceil\log_29\rceil=4$ since all 9 variables occur;
both derived). The 10 $G$-classes of NPN classes 0 and 2 have $L(h\diamond h)=9$, exact
by bounds (upper $L(h)^2=9$, lower 9 variables). Every other cell is a pair of bounds:
the Khrapchenko values are computed, the restriction and substitution bounds are
derived. No complete search on a square was run in this run. Every kernel with $D(h)=3$
has $D(h\diamond h)\in\{5,6\}$: the upper 6 by substitution, the lower 5 by the
restriction bound ($L\ge17$, so $D\ge5$); both derived, not computed. Whether any of them
reaches 5 is not decided; for $\mathrm{MAJ}_3$ it is the open question of part (ii).

## 3. Part (ii): is there a De Morgan formula of depth 5 for $F$?

**Answer: not decided.** Known before this run (audited, K-15b, section 6):
$5\le D(F)\le6$. This run adds no bound; it adds a second proof of $D(F)\ge5$, by hand
(section 4).

### 3.1 The SAT program, read

`checks/K-30_tiny_square_depth.py` (given; unchanged; run through the wrapper
`checks/K-30b_run_sat.py`, which imports it and calls its own functions with one worker:
the given `run_batch` runs two instances side by side by default).

- *Encoding.* A formula of depth at most $d$ is padded to the complete binary tree of
  depth $d$ (a literal $\ell$ above the bottom becomes $\ell\wedge\ell$; this keeps the
  function and the depth). Variables: a gate type per inner node, a one-hot literal per
  leaf, the value of every node on every input in the set used. Gate clauses are the full
  Tseitin clauses of "$V=A\wedge B$ if AND, $V=A\vee B$ if OR". The root is fixed to the
  table on every input used. I read every clause of `encode`; I found no error.
- *lex.* At every gate the value vector of the left child is lexicographically at most
  that of the right child. It keeps a solution: swap children bottom-up; gates are
  commutative; a swap changes no leaf count.
- *root_or.* The root is OR. For a self-dual target only: dualize a solution with an AND
  root (swap all gates, keep the literals: the dual formula computes $F^d=F$; for the
  padded tree the swap keeps the padding valid). Leaf counts per variable are unchanged.
- *blocks (counts).* Leaf counts per variable are sorted inside each block and the block
  totals are sorted. It keeps a solution: $F$ is invariant under $S_3\wr S_3$; apply the
  permutation that sorts, then re-sort children by lex (this does not change counts).
- *minima.* Every variable occurs; every row (block) and every column carries at least 5
  leaves. The program cites "Proposition 36.4" for this; that proposition is not in the
  repository. A proof: for block $i$, set one other block to $111$ and the third to $000$;
  $F$ becomes $\mathrm{MAJ}_3$ of block $i$. Setting variables to constants and
  simplifying leaves a formula whose leaves are among the leaves on the free variables. So
  the leaves on block $i$ are at least $L(\mathrm{MAJ}_3)=5$ (computed, exact, section 2).
  For a column (more generally any choice of one variable $x_{ij_i}$ per block), set the
  other two variables of each block to 0 and 1: $F$ becomes $\mathrm{MAJ}_3$ of the three
  chosen variables. These are properties of every formula for $F$, so they cut no solution.
- *Refinement.* Solve on a list `XS` of inputs (a subset, in the order of the list); if
  the formula is wrong somewhere, add up to 24 inputs where it is wrong and solve again.
  *Soundness of "unsat" on a list (derived; corrected in the second run).* The first
  version of this note restricted a solution on all 512 inputs to the subset. That step is
  false for lex: lex order on all coordinates does not give lex order on a subset of them
  (on $(0,1)<(1,0)$ the second coordinate alone reverses the order). The argument that
  holds goes from a formula to the instance on the list directly:
  1. Suppose some formula of depth at most $d$ computes $F$. Pad it to the complete tree
     of depth $d$ (a literal above the bottom becomes $\ell\wedge\ell$).
  2. root_or: if the root is AND, take the dual formula (swap every gate, keep the
     literals). It computes $F^d=F$, has the same depth, the same padding and the same
     leaf counts.
  3. blocks: apply the permutation of $S_3\wr S_3$ that sorts the leaf counts inside each
     block and the block totals. The permuted formula computes $F$ (the group fixes $F$).
  4. minima and each_var hold for every formula of $F$ (the restrictions above).
  5. lex on the list: for every gate, bottom-up, swap its two children if the value
     vector of the left child on `XS`, in the order of `XS`, is lexicographically greater
     than that of the right. A swap keeps the function of every node, the gate types
     (the root stays OR), the padding and the leaf counts. The vector of a node depends
     only on the function it computes, so a swap at a gate does not change the vectors of
     its children; one bottom-up pass leaves every gate ordered. The clauses of lines 132
     to 145 require exactly this: at the first coordinate where the two vectors differ,
     the left is 0 and the right is 1.
  6. Take the gate types, the leaf literals and the true values of every node on `XS`;
     give each auxiliary variable its intended value (the lex variable of a coordinate:
     "equal on all coordinates so far"; the counters: the true counts). This satisfies
     every clause on `XS`: gate clauses and root constraints because the values are true
     values of a formula for $F$; the option clauses by steps 2 to 5.

  So "unsat" on any list `XS`, with these options, implies that no formula of depth at
  most $d$ computes $F$. *What rests on this:* nothing in this note. No refinement run
  returned "unsat": the depth-6 control and the depth-5 attempt timed out (3.2). The
  half-cover runs (3.3) use no refinement; their "unsat" (C2) rests on steps 3 and 5 for
  the list $Z\cup Q$, the same argument for a constraint set fixed by $S_3\wr S_3$.
- *Solver.* CaDiCaL 1.9.5 through python-sat 1.9.dev27. An "unsat" answer is not
  certified by a proof checker.

### 3.2 Runs

All under the memory watch, one at a time, one worker. Logs: `checks/K-30b_run_sat_sanity.log`,
`checks/K-30b_run_sat_d5.log`, `checks/K-30b_half_cover.log`.

- *Tests of the encoder* (limit 150 s each). The eight small tests of the given stage
  "sanity" (AND3, MAJ3, XOR3, $T_2^4$ at their depth and one below): all as expected
  (0.5 s each; each formula found is re-verified on all inputs). The wrapper did not run
  the other two tests of that stage, $F$ at depth 6 on all 512 inputs, De Morgan and
  monotone (lines 370 and 371 of the given program); in their place it ran one job of the
  stage "m5", "d6 general, refinement from 54 points" (below).
- *What the four "expect unsat" tests test (corrected in the second run).* All four are
  decided by counting leaves; none tests an "unsat" answer of the gate clauses. The first
  version of this note said "three of four" and exempted "AND3 depth 1"; that was wrong.
  The reason in the program's text: `encode` has the default `each_var=True` (line 103),
  and no option dict of the stage sets it, so every test gets "every variable occurs at
  least once" (lines 146, 161 to 163). "AND3 depth 1" has 2 leaves, each with exactly one
  literal, and 3 variables: unsat by that alone. The other three: $\mathrm{MAJ}_3$ at
  depth 2 has 4 leaves against a minimum of 5; $\oplus_3$ at depth 3, 8 against 9;
  $T_2^4$ at depth 2, 4 against 8. Checked in `checks/K-30b_sat_tests2.py`, log
  `checks/K-30b_sat_tests2.log` (32 small CNFs, 1 s, peak 0.01 GB): for each of the four,
  the clauses that mention no node value are already unsat. With `each_var=False` and
  `minima=None` (root_or, lex, blocks as given) the same four instances are still unsat,
  and their clauses without node values are sat: there the gate clauses decide. The four
  "expect sat" tests stay sat in every variant. The audit found the same
  (`checks/audit_K-30_sat_tests.log`).
- *What follows for the validation of the program.* The given tests check the sat side
  (each formula found is re-verified on all inputs by a separate evaluator) and the
  counting clauses. They do not check that an "unsat" answer comes from correct gate
  clauses. Evidence for that side is only: the four variants without counting of
  `K-30b_sat_tests2.log` (3 or 4 variables), and control C2 of 3.3 (9 variables, monotone,
  unsat as part (i) predicts; not certified by a proof checker). No result of the note
  rests on an "unsat" answer of the given program: every run of it on $F$ timed out.
- *Control.* "d6 general, all options, refinement from the 54 min/max points", where a
  formula exists: **timeout at 150 s**. So the solver did not find a known solution of
  depth 6 within 150 s. Peak 0.41 GB.
- *Depth 5* ("d5 general, all options, refinement from 54 points", limit 600 s):
  **timeout at 600 s** (peak 0.38 GB). The log holds only "timeout 600.3s": the given
  program reports nothing of the worker on a timeout. So the stopping point is not known
  beyond the time: whether the worker was encoding, solving or checking a candidate on
  512 inputs, and how many rounds and added inputs it had done. Nothing is decided.

### 3.3 A method of my own: the half cover (tried; not decisive)

`checks/K-30b_half_cover.py`. *Lemma (derived).* Let $Q\subseteq F^{-1}(1)$ and
$t=\lceil|Q|/2\rceil$. If no formula $g$ of depth at most 4 is 0 on every zero of $F$ and
1 on at least $t$ points of $Q$, then $D(F)\ge6$. *Proof.* By self-duality a formula of
depth at most 5 can be taken as $g_1\vee g_2$ with $D(g_i)\le4$ (a formula of depth at most
4 is $g\vee g$). Then $g_i\le F$ and $g_1,g_2$ together accept $Q$; one accepts at least
$t$ points of $Q$. $\square$

The SAT question of the lemma uses the encoder of the given program on the inputs
$Z\cup Q$ ($Z$ = all 256 zeros, root 0), with the root constraints on $Q$ replaced by a
totalizer "at least $t$". Options: lex and blocks; both keep a solution because the
constraint set is invariant under $S_3\wr S_3$ when $Z$ and $Q$ are. Not used: root_or,
each_var, minima ($g$ need not depend on every variable). Chosen
$Q=Q_{81}$: every block of weight 1 or 2 and exactly two block majorities 1 (81 points);
$t=41$. $\mathrm{MAJ}_3(\text{block }0)\wedge\mathrm{MAJ}_3(\text{block }1)$ has depth 4,
is below $F$, and accepts 27 of $Q_{81}$; the formula
$\mathrm{MAJ}_3(\text{block }0)\wedge\big((x_{10}\wedge x_{11})\vee(x_{10}\wedge x_{12})\vee
(x_{20}\wedge x_{21})\vee(x_{20}\wedge x_{22})\big)$ has depth 4, is below $F$, and
accepts 36. Both counts and both inclusions in $F$ are checked on all 512 inputs in
`checks/K-30b_classes3.log`.

Controls (limit 150 s each; peak in the log):

- C1: monotone literals, $Z$ = the 27 maximal zeros, $Q$ = the 27 minimal ones, $t=12$:
  **sat** in 15.6 s; the formula found is below $F$ on all 512 inputs and accepts 12.
- C2: the same with $t=13$: **unsat** in 88.8 s. With C1 this is a third method for the
  value 12 of N57, claim 3. Not verified: the "unsat" is not certified by a proof checker.
- C3: De Morgan, $Z$ = all zeros, $Q=Q_{81}$, $t=27$, where a solution is known: **timeout
  at 150 s**.

So the solver does not find a known solution of this size within 150 s, and the main
instance ($t=41$) was not run: a timeout there would decide nothing, and the time of the
run was given to the depth-5 attempt. The lemma stays available; a smaller pair
$(Z,Q)$ or a records method could test it.

### 3.4 Why the records method of part (i) does not carry over

On the 54 min/max points the De Morgan depth is 4 (K-15b, audited), so records on those
points cannot give 6. On all 512 inputs the records of depth 3 over 18 literals are far
too many for the cap (K-15b: level 2 alone has 45750 maximal rectangles; level 3 was out
of reach). I did not try a records method in this run.

## 4. Part (iii): the number of leaves of $F$

**$17\le L(F)\le25$. Not decided.**

- *Upper 25 (computed).* $\mathrm{MAJ}_3(a,b,c)=(a\wedge b)\vee(c\wedge(a\vee b))$
  has 5 leaves and depth 3. Substitute it, on block $i$, for each $y_i$ in the same formula
  of the outer $\mathrm{MAJ}_3$: a monotone formula for $F$ with 25 leaves and depth 6.
  It computes $F$ on all 512 inputs (`checks/K-30b_classes3.log`, computed). Program A
  also checks its record against the target (part (i)). The formula of K-15b (`maj3_composed`, audited, verified on
  512 inputs) has 36 leaves; it uses a 6-leaf formula of $\mathrm{MAJ}_3$.
- *Lower 17 (derived).* Let $n_{ij}$ be the number of leaves on $x_{3i+j}$ in a formula
  for $F$, $r_i=\sum_jn_{ij}$, $m_i=\min_jn_{ij}$. By the two restrictions of 3.1
  ("minima"): $r_i\ge5$ for each block, and $\sum_in_{ij_i}\ge5$ for every choice
  $j_0,j_1,j_2$; take $j_i$ with $n_{ij_i}=m_i$: $\sum_im_i\ge5$. Also $r_i\ge3m_i$. So
  $L\ge\sum_i\max(5,3m_i)$ with $m_i\ge1$ integers and $\sum m_i\ge5$. Some $m_i\ge2$ (three
  ones sum to 3). If one $m_i\ge3$: $L\ge9+5+5=19$. Else at least two $m_i=2$:
  $L\ge6+6+5=17$. So $L(F)\ge17$. It uses only $L(\mathrm{MAJ}_3)=5$ (computed, exact).
  Since $17>16=2^4$, it also gives $D(F)\ge5$, the bound of K-15b, by hand.
- *The same for every kernel (derived).* Let $h$ depend on all 3 variables, $\ell=L(h)$.
  Block $i$: fix the outer inputs $j,k\ne i$ to constants under which $h$ still depends
  on $y_i$ (they exist since $h$ depends on $y_i$), and fix blocks $j,k$ to inputs that
  give those values ($h$ is not constant). Then $h\diamond h$ becomes $h$ or $\neg h$ on
  block $i$, so block $i$ carries at least $\ell$ leaves ($L(\neg h)=L(h)$ by De Morgan).
  One variable $x_{ij_i}$ per block: fix the other two variables of block $i$ so that $h$
  on block $i$ still depends on $x_{ij_i}$; it becomes $x_{ij_i}$ or $\neg x_{ij_i}$, and
  $h\diamond h$ becomes $h$ of three literals, with $L=\ell$. The count above with $\ell$
  in place of 5 gives the bound used in section 2.
- Khrapchenko's bound gives only 9 here (all 255 product sets, section 2); on the sets
  with every block of weight 1 or 2: $324^2/(108\cdot108)=9$.

## 5. What differs from seed N57

- Claims 1 to 4: every count is reproduced by both programs (1.3). The argument is
  complete for monotone formulas (1.2). "369 pairs" in claim 3 is accurate as a count of
  pairs of records, ordered or unordered (1.3, from the audit's log); it is not a count of
  functions.
- Claim 4 calls the formula of depth 6 "the formula of sheet K-15". The formula verified
  on 512 inputs in the audited K-15b has 36 leaves; the 25-leaf formula of claim 5 is the
  substitution of section 4, verified here on all 512 inputs.
- Claim 6: "between 16 and 25" for $L(F)$. The seed gives no proof of 16. The lower
  bound here is 17 (section 4, derived); 16 is not wrong, only weaker.
- Claim 6: the SAT search at depth 5 and 6 timed out at 210 s. Not a confirmation of
  that claim as stated: the instances of the session are not named in the seed, and this
  run used other limits and, at depth 6, another instance (refinement from the 54 points,
  150 s, timeout; the given program's two tests of $F$ at depth 6 on all 512 inputs were
  not run). At depth 5: refinement from the 54 points, one worker, 600 s, timeout. Both
  agree with the seed only in kind: neither decides anything.

## 6. Not verified

- The SAT solver's answers "unsat" (C2) are not certified by a proof checker.
- The argument that $G$ keeps $D$ and $L$ of the square (section 2) is by hand
  (derived). The class counts do not rest on it; the grouping of the table of squares by
  $G$-classes does.
- The claim that the four $G$-classes of the $\mathrm{MAJ}_3$ family have squares of the
  same depth (section 2) is argued by hand only. (The audit checked by computation that
  the square of 23 is $F$ and the squares of 43 and 142 are $F$ with some inputs negated,
  `checks/audit_K-30_classes.log`.)
- "Proposition 36.4", cited by the SAT program, was not found in the repository; the
  constraint it names is proved in 3.1 instead.
- I did not check the K-15b programs again; their results are used as audited.
- Khrapchenko's bound is used as Lemma 3.1 of `notes/k/K-13-lower-bounds.md`: I read its
  statement and the start of its proof. The board lists the first half of K-13 (the lower
  bounds of N25) as audited-pass; I did not check which items that audit covers.
