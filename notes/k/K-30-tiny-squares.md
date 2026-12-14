# K-30. Tiny squares

Builder run 341, 14 Dec 2026. Issue K-30 of `e2/BOARD.md` ("Computation. Tiny squares").
Seed checked: N57 of `e2/STATE.md` (a claim of the analysis session; checked here, not
used). Nothing here is audited.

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
- $F=\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$, $\mathrm{MAJ}_3(a,b,c)=1$ iff $a+b+c\ge2$.
- **Dual.** $f^d(x)=\neg f(\neg x)$. The dual of a formula (swap $\wedge$ and $\vee$, keep
  the literals) computes the dual function and has the same depth and leaves. $F$ is
  self-dual: $\mathrm{MAJ}_3^d=\mathrm{MAJ}_3$ and $(f\diamond g)^d=f^d\diamond g^d$.
- **Words in the table.** "computed, exact": a complete search and a verified formula
  meet. "computed, bound": one side only, with its method. "not decided": the interval and
  the point where the search stopped.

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
- A also checks that the record of the composed formula
  $(y_0\wedge y_1)\vee(y_2\wedge(y_0\vee y_1))$, each $y_i$ the depth-3 majority of block
  $i$, is the target. It does not build the formula on 512 inputs (item 7 of section 4 of
  `WP-K1-ADD2.md`). That formula is verified on all 512 inputs in the audited note
  `notes/k/K-15b-tiny-bases.md`, section 6 (`maj3_composed`, depth 6).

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
depth is 4 (`checks/K-15b_maj3_dm54.log`, audited in K-15b).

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

Every count agrees. One reading differs from N57, claim 3: "369 pairs" is the number of
ordered pairs $(p,q)$ with $p$ in the list of at most 13 errors, $q$ in the list of all
candidates, disjoint errors and $|\alpha_p\cap\alpha_q|\ge12$. A pair in which both
parts have at most 13 errors is counted twice. It is not a number of functions or of
distinct sets $\alpha_p\cap\alpha_q$.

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
  inputs). Log `checks/K-30b_half_cover.log`.

## 2. Part (iv): kernels on 3 bits

Program `checks/K-30b_classes3.py` (standard library), log `checks/K-30b_classes3.log`
(1.3 s, peak 0.01 GB). Its header states the method; in short:

- $D(h)$ and $L(h)$ for all 256 functions on 3 bits by closure over 8-bit truth tables:
  $S_0$ = the 6 literals, $S_{d+1}=S_d\cup\{a\wedge b,a\vee b:a,b\in S_d\}$; and by leaves,
  $T_1$ = literals, $T_k=\bigcup_{i+j=k}\{a\wedge b,a\vee b:a\in T_i,b\in T_j\}$. Every
  pair is formed; nothing is pruned. So both are exact (computed, exact). Controls in the
  log: $D(\mathrm{MAJ}_3)=3$, $L(\mathrm{MAJ}_3)=5$, $D(\oplus_3)=4$, $L(\oplus_3)=10$.
- 218 functions on 3 bits depend on all 3 variables.
- **The symmetry group for the square.** $G$ of order 12, generated by the permutations
  of the 3 variables and the duality $h\mapsto h^d$. It keeps $D$ and $L$ of the square:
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
  (every block in $W$), with $A,B$ the zeros and ones of $h\diamond h$ in $Q$; and
  $D\ge\max(4,\lceil\log_2 L_{\mathrm{lower}}\rceil)$, since a formula of depth $d$ has at
  most $2^d$ leaves.

Table of the 10 NPN classes (each row: the $G$-classes in it, by the representative
number $\sum_x h(x)2^x$ of the program). $D(h)$, $L(h)$: computed, exact. The square:
the intervals from the bounds just named; "exact" where they meet.

| NPN | example | $G$-classes | $D(h)$ | $L(h)$ | $D(h\diamond h)$ | $L(h\diamond h)$ |
|---|---|---|---|---|---|---|
| 0 | $x_0\wedge x_1\wedge x_2$ | 1, 2, 8, 128 | 2 | 3 | 4, exact | 9, exact |
| 2 | $x_0\wedge(x_1\vee x_2)$ | 7, 11, 14, 42, 138, 168 | 2 | 3 | 4, exact | 9, exact |
| 7 | $\mathrm{ite}(x_0,x_1,x_2)$ | 27, 46, 172 | 2 | 4 | 4, exact | $[9,16]$ |
| 1 | 5 leaves | 6, 9, 40, 130 | 3 | 5 | $[4,6]$ | $[12,25]$ to $[16,25]$ |
| 4 | $\mathrm{MAJ}_3$ | 23, 43, 142, 232 | 3 | 5 | $[5,6]$ (see 3) | $[15,25]$ (see 4) |
| 5 | 6 leaves | 24, 126 | 3 | 6 | $[4,6]$ | $[9,36]$ |
| 6 | 5 leaves | 25, 26, 44, 62, 110, 152 | 3 | 5 | $[4,6]$ | $[14,25]$ to $[16,25]$ |
| 8 | 6 leaves | 30, 45, 106, 154 | 3 | 6 | $[5,6]$ | $[22,36]$ |
| 3 | 8 leaves | 22, 41, 104, 134 | 4 | 8 | $[5,8]$ to $[6,8]$ | $[32,64]$ to $[41,64]$ |
| 9 | $\oplus_3$ | 105, 150 | 4 | 10 | $[7,8]$ | $[81,100]$ |

The per-$G$-class values (the lower bounds differ inside an NPN class) are in the log,
one line per class. "example" names a member only where I checked it by hand; the truth
tables are in the log. For the $\mathrm{MAJ}_3$ row the depth interval $[5,6]$ is the
audited lower bound of K-15b (all 512 inputs) and the half-cover test of section 3; the
leaf interval is from section 4. For $\oplus_3$: $\oplus_3\diamond\oplus_3=\oplus_9$, and
$L\ge81$ is Khrapchenko on all inputs; the depth is the open cell "7 or 8" of K-15b,
section 5.

Status: $D(h)$, $L(h)$ and the class counts are computed, exact. The 13 $G$-classes of
NPN classes 0, 2 and 7 have $D(h\diamond h)=4$, computed, exact ($2D(h)=4$ meets the
bound $\lceil\log_29\rceil=4$). The 10 $G$-classes of NPN classes 0 and 2 have
$L(h\diamond h)=9$, exact. Every other cell is "computed, bound": no complete search on
the square was run in this run, except for $\mathrm{MAJ}_3$ (section 3).
