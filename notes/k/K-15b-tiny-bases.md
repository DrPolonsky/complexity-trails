# K-15b: tiny bases, claim 4 of N39

Builder run 295 (second run of K-15), 13 Dec 2026. It continues run 292, which was cut by
the crash of the machine. Seed N39 of `e2/STATE.md` is a claim under test here; it is not
used in any argument. Status of everything below: computed (script and log in `checks/`)
or derived (argued here), not audited.

## 0. What this run took over, changed and wrote

Run 292 left seven files (commit `228f888`). I read each one before using it.

| file | what I did |
| --- | --- |
| `checks/K-15b_rect.c` | Taken over. Read line by line; the completeness argument is in 2.2 below. Its logic is unchanged. Added: a control function `xor4p5`, an option `list:FILE` for an explicit point set, and arrival times of literals (environment variable `K15B_ARR`), each marked "run 295" in the file. |
| `checks/K-15b_table16.c` | Taken over unchanged. Read; argument in 2.4. A positive control was added to its log. |
| `checks/K-15b_compose.py` | Taken over. Added one line: the balanced formula of $\oplus_5$. Its "xor9 from xor5" path is not used (see 4). |
| `checks/K-15b_verify.py` | Taken over unchanged. Read: it parses each formula, evaluates it on all $2^N$ inputs, and compares with its own definition of the target. |
| `checks/K-15b_run_small.sh` | Taken over unchanged and rerun by me. |
| `checks/K-15b_small.log`, `checks/K-15b_formulas_small.txt` | Rewritten by my rerun. The rerun equals the draft in every line except the times. |

Written in this run: `checks/K-15b_closure4.c` and log; `checks/K-15b_run_medium.sh`;
the logs `checks/K-15b_xor5_table.log`, `checks/K-15b_xor5_mitm.log`,
`checks/K-15b_maj3_mono.log`, `checks/K-15b_maj3_dm54.log`;
`checks/K-15b_xor9_shapes.sh` and log; `checks/K-15b_maj3_subsets.py` and log;
`checks/K-15b_formulas_composed.txt` and `checks/K-15b_verify_composed.log`.

From the first run of K-15 (`notes/k/K-15-kernel-K1-computations.md`, audited pass,
`ledger/2026-12-13-K-15-auditor-1.md`) I reuse: Khrapchenko's bound as argued in its 4.3
(status derived; the audit confirmed every step); the degrees behind
$D(T_2^4\diamond T_2^4)\ge6$ (its 4.2, recomputed by the audit); the monotone min/max
argument of its M3 (confirmed by the audit). The method R below is the depth closure of
its M2 and M3, kept as maximal rectangles instead of vectors. No code of the first run is
reused.

## 1. Conventions

- **Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
  $x_j$ or $\neg x_j$; no constants. A leaf has depth 0. $D(f)$ is the least depth of a
  formula computing $f$. Monotone formulas have leaves $x_j$ only: $D_m$. This is the model
  of the opening paragraph of `e2/STATE.md` and of the first run. One fixed function at a
  time; no uniformity.
- **Bases.** $\wedge_b,\vee_b,\oplus_b$ on $x_0,\dots,x_{b-1}$.
  $\mathrm{ite}(x_0,x_1,x_2)=x_1$ if $x_0=1$, else $x_2$ (the selector is $x_0$).
  $\mathrm{maj}_3=T_2^3$. $T_2^4(x)=1$ iff at least two of $x_0,\dots,x_3$ are 1.
- **Block composition.** For $\beta$ on $b$ variables, $\beta\diamond\beta$ has $b^2$
  variables; block $i$ is $x_{bi},\dots,x_{bi+b-1}$; the outer $\beta$ reads the value of
  $\beta$ on block $i$ as its input $i$. As functions, $\wedge_b\diamond\wedge_b=\wedge_{b^2}$,
  $\vee_b\diamond\vee_b=\vee_{b^2}$, $\oplus_b\diamond\oplus_b=\oplus_{b^2}$.
- **Words in the tables.** "computed, exact": a verified formula and a complete search
  meet. Where the lower bound is a derived lemma (LB1, LB2, the first run's 4.3), the cell
  says so. "upper bound only": a verified formula, no matching lower bound. "lower
  bound, by ...": the method named.

## 2. Methods

### 2.1 (C4) Closure of all functions of 4 variables

`checks/K-15b_closure4.c`, log `checks/K-15b_closure4.log` (2 s, 1.6 MB). Truth tables are
16-bit words. $S_0$ is the 8 literals; $S_{d+1}=S_d\cup\{g\wedge h,g\vee h:g,h\in S_d\}$.
By induction $S_d=\{f:D(f)\le d\}$. Every pair is enumerated; nothing is pruned. The
constants enter as $x\wedge\neg x$; a constant subformula never lowers the depth of a
non-constant function. A function of fewer variables has the same depth read on 4
variables: set an unused variable to 0 and remove the constants; depth does not rise.
This code is independent of `K-15b_rect.c`.

### 2.2 (R) Closure of maximal rectangles over a point set

`checks/K-15b_rect.c`. Fix $f$ and a set $P$ of inputs; $P_1=P\cap f^{-1}(1)$,
$P_0=P\cap f^{-1}(0)$. For a formula $F$ put
$\rho(F)=(F^{-1}(1)\cap P_1,\ F^{-1}(0)\cap P_0)$, ordered by inclusion in both parts.
Then
$$\rho(F\vee G)=(A_F\cup A_G,\ B_F\cap B_G),\qquad \rho(F\wedge G)=(A_F\cap A_G,\ B_F\cup B_G),$$
and both operations are monotone in each argument. Let $R_d=\{\rho(F):D(F)\le d\}$ and let
$G_d$ be the set the program builds at level $d$: $G_0$ = the maximal elements of the
literal rectangles; $G_{d+1}$ = the maximal elements of
$C_{d+1}=G_d\cup\{r\vee s,\ r\wedge s:\ r,s\in G_d\}$.

*Claim.* $G_d=\max R_d$ for every $d$.
*Proof.* Induction on $d$. $C_{d+1}\subseteq R_{d+1}$, since every element of $G_d$ is
$\rho$ of a formula of depth at most $d$. Conversely let $D(F)\le d+1$. If $D(F)\le d$, then
$\rho(F)$ lies below an element of $G_d\subseteq C_{d+1}$. Otherwise $F=F_1\circ F_2$ with
$D(F_i)\le d$; then $\rho(F_i)\le r_i$ for some $r_i\in G_d$, and by monotonicity
$\rho(F)\le r_1\circ r_2\in C_{d+1}$. So every element of $R_{d+1}$ lies below an element
of $C_{d+1}\subseteq R_{d+1}$, and $\max R_{d+1}=\max C_{d+1}$. $\square$

So some formula of depth at most $d$ agrees with $f$ on $P$ iff the top $(P_1,P_0)$ is in
$G_d$ (the top is the largest element). *What is pruned:* only non-maximal rectangles
(the function `reduce`), and candidates below one of their two parents (which are in
$C_{d+1}$ as copies). By the claim this loses nothing. `reduce` sorts by the number of
elements, removes duplicates, and keeps an element unless a kept element with more
elements contains it; an element can only be contained in a strictly larger one or in an
equal one. Pairs $r\circ r=r$ are covered by the copies.

With $P$ = all inputs this decides $D(f)\le d$ exactly. With $P$ a subset it gives lower
bounds: every formula for $f$ agrees with $f$ on $P$. For monotone $f$, monotone mode and
$P$ = minimal true points $\cup$ maximal false points, it decides $D_m(f)\le d$ exactly
(first run, M3, audited).

*Meet in the middle* (levels $m+1$, $m+2$ without building them). Top $\in R_{m+1}$ iff
top $=r\circ s$ for some $r,s\in G_m$ (top $\le r\circ s$ forces equality). For level
$m+2$ with $\vee$ at the top: top $=r\vee s$ with $r,s\in R_{m+1}$ forces
$B_r=B_s=P_0$ and $A_r\cup A_s=P_1$. Every such $r$ lies below an element of $C_{m+1}$,
which then also has $B=P_0$, and enlarging $A_r$ keeps the union equal to $P_1$. So it suffices to take
$H=\max\{c\in C_{m+1}:B_c=P_0\}$ and test all pairs of $H$; the program does this. The
$\wedge$ side is dual with $A_c=P_1$. Both sides are run in every run filed here (the
option `h`, one side only, is not used).

*Arrival times* (added in run 295). If the literals of variable $v$ enter at level $t_v$
(they are pushed into $C_{t_v}$), the same induction shows that $G_d$ is the set of maximal
$\rho(F)$ over formulas $F$ whose leaves on $v$ have depth at most $d-t_v$. Used with all
levels built in full, or with the meet in the middle or T (2.4) from a level $m$ by which
every literal has arrived (then levels $m+1$, $m+2$ add no literal).

### 2.3 Elementary lower bounds (derived)

- (LB1) If $f$ depends on all its $n$ variables, every formula for $f$ has a leaf on each
  variable, so at least $n$ leaves. A formula of depth $d$ has at most $2^d$ leaves. So
  $D(f)\ge\lceil\log_2n\rceil$.
- (LB2) $D(\oplus_n)\ge\lceil2\log_2n\rceil$. Khrapchenko's bound (first run, 4.3; derived,
  audited) with $A=\oplus_n^{-1}(0)$, $B=\oplus_n^{-1}(1)$: every point has exactly $n$
  neighbours on the other side, so $|E|=n2^{n-1}$, $|A||B|=4^{n-1}$, and $L\ge n^2$. The
  same bound $L_U(\oplus_n)\ge n^2$ is Wegener's Theorem 8.2 as read in the audited table
  `notes/k/K-18-self-composition-table.md`, row 2 (sourced there). Then $2^D\ge L$.

### 2.4 (T) The full table for $|P_1|=|P_0|=16$

`checks/K-15b_table16.c`. It reads $G_m$ (written by `K-15b_rect.c ... dump:FILE`) and
fills a table of $2^{32}$ bits with the indicator of $R_m^{\downarrow}$ (the downward
closure), by marking $G_m$ and closing downward one coordinate at a time. Then
$h[A]=1$ iff $(A,P_0)\in R_{m+1}^{\downarrow}$: either $(A,P_0)\in R_m^\downarrow$, or
$A=A_1\cup(A\setminus A_1)$ with both parts in, or $P_0=B_1\cup(P_0\setminus B_1)$ with
$(A,B_1),(A,P_0\setminus B_1)\in R_m^\downarrow$; all $A_1\subseteq A$ and all
$B_1\subseteq P_0$ are tried. $k[B]$ is dual. Top $\in R_{m+2}$ iff $h[A]=h[P_1\setminus A]=1$
for some $A$, or the dual with $k$. Every split is enumerated; nothing is pruned. With
arrival times (section 5) T is used only when every literal has arrived by level $m$, so
levels $m+1$, $m+2$ add no literal. The
correctness of each case is the computation of 2.2 written for one fixed side.

*Control* (in `checks/K-15b_xor5_table.log`): parity of $x_0,\dots,x_3$ read on 5
variables (16 true, 16 false inputs; depth 4 by C4). From level 2 the table reports
"no" at level 3 and "yes" at level 4; from level 3, "yes" at level 4.

### 2.5 (V) Upper bounds

Every upper bound is a formula in `checks/K-15b_formulas_small.txt` or
`checks/K-15b_formulas_composed.txt`, verified on all $2^N$ inputs by
`checks/K-15b_verify.py`. Logs: the end of `checks/K-15b_small.log` (18 formulas) and
`checks/K-15b_verify_composed.log` (7 formulas). All correct.

## 3. The cells on at most 4 variables

C4 (`checks/K-15b_closure4.log`) and, independently, R on all inputs
(`checks/K-15b_small.log`) give the same values:

| function | $D$ |
| --- | --- |
| $\wedge_2,\vee_2$ | 1 |
| $\wedge_3,\vee_3,\wedge_4,\vee_4$ | 2 |
| $\oplus_2$ | 2 |
| $\oplus_3,\oplus_4$ | 4 |
| ite | 2 |
| $\mathrm{maj}_3$ | 3 |
| $T_2^4$ | 3 |
| $\wedge_2\diamond\wedge_2=\wedge_4$, $\vee_2\diamond\vee_2=\vee_4$ | 2 |
| $\oplus_2\diamond\oplus_2=\oplus_4$ | 4 |

Every non-constant function of 4 variables has depth at most 5 (C4).

## 4. Parity of 5 bits

**$D(\oplus_5)=6$.** Computed, exact.

- Upper: the balanced formula `xor5_balanced`, depth 6, 28 leaves, verified on all 32
  inputs (`checks/K-15b_verify_composed.log`).
- Lower: R on all 32 inputs builds $G_0,\dots,G_3$ in full (10, 92, 2592, 261960 maximal
  rectangles; 17 s). T decides levels 4 and 5: the top is not in $R_4$ and not in $R_5$
  (`checks/K-15b_xor5_table.log`; 16 s, 0.54 GB). So no formula of depth at most 5
  computes $\oplus_5$. A second check of level 4 by meet in the middle, independent of
  T: "level 4: top not reached (all pairs of level 3 tried)"
  (`checks/K-15b_xor5_mitm.log`). Its level-5 part did not finish within its 14-minute
  limit (the reduction of $H$ is quadratic); see that log.

Against N39 claim 1, $\lceil2\log b\rceil\le D(\oplus_b)\le2\lceil\log b\rceil$: for $b=5$
this is $5\le D\le6$. The value is the upper end. The lower end is not attained.
(LB2 gives only $L\ge25$, so $D\ge5$.)

Consequence (derived): $D(\oplus_6)=D(\oplus_7)=D(\oplus_8)=6$. Setting a variable to 0
and removing the constants turns a formula for $\oplus_{n+1}$ into one for $\oplus_n$ of no
larger depth, so $D(\oplus_n)$ does not decrease in $n$; and $2\lceil\log n\rceil=6$ for
$n\le8$.

## 5. Parity of 9 bits: $\oplus_3\diamond\oplus_3$

**$7\le D(\oplus_9)\le8$. Not settled.**

- Lower 7: LB2, $L\ge81>64$.
- Upper 8: `xor9_balanced`, depth 8, 88 leaves, verified on all 512 inputs.
- Against N39 claim 1: $\lceil2\log9\rceil=7\le D\le8=2\lceil\log9\rceil$. Consistent
  with either value.

**What was tried for 7, and failed.**

1. The route of the draft of run 292: $\oplus_9=\oplus_2(\oplus_4,\oplus_5)$ with the
   depth-2 gadget $(g\wedge\neg h)\vee(\neg g\wedge h)$ gives $2+\max(4,D(\oplus_5))=8$,
   since $D(\oplus_5)=6$ (section 4).
2. Block substitution. Take a shape $(s_1,\dots,s_k)$ with $\sum s_i=9$, and formulas
   $F(y_1,\dots,y_k)$ for $\oplus_k$ in which $y_i$ is replaced by an optimal formula of
   $\oplus_{s_i}$ (depth $t_i=0,2,4,4$ for $s_i=1,2,3,4$, by C4; $\neg y_i$ by its De Morgan
   dual, same depth). The depth of the result is the least $d$ such that $F$ has its
   $y_i$-leaves at depth at most $d-t_i$. R with arrival times computes this least $d$
   exactly over all such $F$ (`checks/K-15b_xor9_shapes.sh`, log
   `checks/K-15b_xor9_shapes.log`).

   *Remark (derived).* A block with $s_i\ge5$ has $t_i=6$ (section 4). In depth 7 its
   leaves would be at depth at most 1. This is impossible. Write $F$ for $y\oplus g$, where
   $y=y_i$ and $g$, the parity of the other blocks, is not constant and does not depend
   on $y$. $F$ is not a literal: a literal of $y$ does not depend on $g$, and any other
   literal does not depend on $y$. So $F=F_1\circ F_2$. A child that contains a $y$-leaf
   has it at depth 0 inside the child, so that child is a literal $\ell\in\{y,\neg y\}$.
   If both children are $y$-literals, $F$ does not depend on $g$. So $F=\ell\vee F_2$ or
   $F=\ell\wedge F_2$ with $F_2$ free of $y$. Setting $\ell=1$ (resp. $\ell=0$) makes $F$
   constant, while $y\oplus g$ with $y$ fixed is $g$ or $\neg g$, not constant. A
   contradiction. Checked also by computation for every shape with such a block and at
   most 4 blocks (part 4 of the script: 10 shapes, each gives exactly 8); the shape
   $(5,1,1,1,1)$ was stopped by its time limit.

   *Results.* Every shape is a partition of 9. With all blocks at most 4 bits:
   - 3 blocks $(4,4,1)$, $(4,3,2)$, $(3,3,3)$; 4 blocks $(4,3,1,1)$, $(4,2,2,1)$,
     $(3,3,2,1)$, $(3,2,2,2)$: each gives exactly 8 (all levels in full).
   - 5 blocks: $(3,3,1,1,1)$: no depth 7 (levels to 6 in full, level 7 by meet in the
     middle, 30 s). $(3,2,2,1,1)$ and $(2,2,2,2,1)$: no depth 7 (levels to 5 in full,
     levels 6 and 7 by the table T, 15 s each). $(4,2,1,1,1)$: **not reached** (the
     reduction at level 5 exceeded 300 s).
   - 6 or more blocks (including the full problem, 9 blocks of 1): not run; the methods
     here stop at 5 variables.

   So no block-substitution formula of depth 7 exists for the shapes run. This is
   evidence, not a proof: a formula of depth 7 for $\oplus_9$ need not be of this form.

So this run neither confirms nor refutes the value 7 of the seed. What is in print on
this example, from the audited table `notes/k/K-18-self-composition-table.md`, row 3:
Karchmer, Raz and Wigderson report (author copy p. 6) "Sipser: strict inequality for
$f=g=x_1\oplus x_2\oplus x_3$"; they give no proof; the table did not recompute it and
records $a(2)\in\{7,8\}$. I write nothing else about what is in print.

## 6. Majority of 3: $\mathrm{maj}_3\diamond\mathrm{maj}_3$ (equal to $T_2^3\diamond T_2^3$)

**$5\le D\le6$; $D_m=6$.**

- Upper 6: `maj3_composed`, monotone, depth 6, verified on all 512 inputs.
- $D\ge5$. Computed, complete: R on all 512 inputs ($|P_1|=|P_0|=256$), $G_0,G_1,G_2$ in
  full (18, 308, 45750), levels 3 and 4 by meet in the middle, both sides: "depth over
  $P>4$" (`checks/K-15b_small.log`, run `sq_maj3_depth4`, 25 s). This raises the
  first run's complete lower bound 4 to 5.
- $D_m=6$. Computed, exact: R in monotone mode on the 27 minimal true and 27 maximal
  false points, $G_0,\dots,G_3$ in full (9, 81, 1476, 158223), levels 4 and 5 by meet in
  the middle, both sides: "depth over $P>5$" (`checks/K-15b_maj3_mono.log`; 128 s,
  peak 6.1 GB). With the monotone formula of depth 6, $D_m=6$. This settles the first
  run's $5\le D_m\le6$.

**The frontier for $D$.** Whether a De Morgan formula of depth 5 computes
$\mathrm{maj}_3\diamond\mathrm{maj}_3$ is not decided. Since $D\le D_m$, such a formula
would have to use negated literals.

- On all 512 inputs, level 3 in full is out of reach of R ($|G_2|=45750$).
- On the 54 min/max points the De Morgan depth is only 4: R finds at level 4 the formula
  "some block is all 0" (it is 1 on every minimal true point, which has one block of
  weight 0, and 0 on every maximal false point, whose blocks have weights 1, 1, 3)
  (`checks/K-15b_maj3_dm54.log`; 523 s, peak 8.6 GB; $|G_3|=667347$). So these points
  give no De Morgan bound beyond 4; the lower bound 5 needs inputs off the min/max set.
- On subsets of 16 true and 16 false inputs (method T, exact per subset): 12 seeded random
  subsets from three pools (min/max points; inputs with every block of weight 1 or 2; all
  inputs). Each admits a formula of depth at most 4 that agrees on it (11 of depth 4, one
  of depth 3) (`checks/K-15b_maj3_subsets.py`, log `checks/K-15b_maj3_subsets.log`).
  Subsets this small are far too easy to force depth 6; the route was dropped.

## 7. The cells on 9 and 16 variables, other than sections 5 and 6

- $\wedge_9,\vee_9$ ($\wedge_3\diamond\wedge_3$, $\vee_3\diamond\vee_3$): $D=4$. Lower LB1
  ($\lceil\log9\rceil=4$), also R on all inputs (level 3 not reached). Upper: verified
  formulas of depth 4 (`checks/K-15b_small.log`).
- $\wedge_{16},\vee_{16}$: $D=4$. Lower LB1. Upper: balanced trees, depth 4, verified on
  all $2^{16}$ inputs.
- $\mathrm{ite}\diamond\mathrm{ite}$: $D=4$. Lower: R on all inputs (level 3 not
  reached); also LB1, as the function depends on all 9 variables (derived: each inner
  ite depends on its 3 variables, and the outer ite depends on each block value). Upper:
  verified formula of depth 4.
- $\oplus_4\diamond\oplus_4=\oplus_{16}$: $D=8$. Lower LB2 ($L\ge256$). Upper: balanced
  formula of depth 8, 256 leaves, verified on all $2^{16}$ inputs.
- $T_2^4\diamond T_2^4$: $D=6$. Upper: monotone formula of depth 6, 64 leaves, verified
  on all $2^{16}$ inputs (`t24_composed`). Lower: first run 4.3, $L\ge36>32$ (derived,
  audited). Not a complete search.

## 8. The table of claim 4

| base $\beta$ | seed $D(\beta)$ | here $D(\beta)$ | status, method | seed $D(\beta\diamond\beta)$ | here $D(\beta\diamond\beta)$ | status, method | scripts and logs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\wedge_2$ / $\vee_2$ | 1 | 1 | computed, exact (C4, R) | 2 | 2 | computed, exact (C4, R) | closure4, small |
| $\wedge_3$ / $\vee_3$ | 2 | 2 | computed, exact (C4, R) | 4 | 4 | computed, exact (R; LB1) | closure4, small |
| $\wedge_4$ / $\vee_4$ | 2 | 2 | computed, exact (C4, R) | 4 | 4 | upper: verified formula; lower: LB1 (derived) | closure4, small, verify_composed |
| $\oplus_2$ | 2 | 2 | computed, exact (C4, R) | 4 | 4 | computed, exact (C4, R) | closure4, small |
| $\oplus_4$ | 4 | 4 | computed, exact (C4, R) | 8 | 8 | upper: verified formula; lower: LB2 (derived, audited lemma) | closure4, verify_composed |
| $\oplus_3$ | 4 | 4 | computed, exact (C4, R) | 7 | $7\le D\le8$ | upper only (8, verified); lower: LB2. Not reached: 7 | verify_composed, xor9_shapes |
| ite | 2 | 2 | computed, exact (C4, R) | 4 | 4 | computed, exact (R on all inputs) | small |
| $\mathrm{maj}_3$ | 3 | 3 | computed, exact (C4, R) | 4, 5 or 6 | $5\le D\le6$; $D_m=6$ | lower 5: computed (R, all inputs); upper only 6; $D_m$ computed, exact | small, maj3_mono, maj3_dm54, maj3_subsets |
| $T_2^4$ | 3 | 3 | computed, exact (C4, R) | 6 | 6 | upper: verified formula; lower: first run 4.3 (derived, audited) | verify_composed; first run |

Also asked: $D(\oplus_5)=6$, computed, exact (section 4); $7\le D(\oplus_9)\le8$ (section 5).

## 9. Disagreements with the seed

1. **$\oplus_3\diamond\oplus_3$, seed 7.** Not established. What is established is
   $7\le D(\oplus_9)\le8$. The seed's 7 rests on a reported sentence without proof (K-18,
   row 3). The natural constructions of depth 7 fail: the route through $\oplus_5$
   (because $D(\oplus_5)=6$) and every block-substitution shape that was run (all shapes
   with at most 4 blocks, three of the four with 5 blocks; section 5). The value 8 is not
   established either.
2. **$\mathrm{maj}_3\diamond\mathrm{maj}_3$, seed "4, 5 or 6".** The value 4 is excluded:
   $D\ge5$ by a complete search. The monotone depth is 6. The cell is now "5 or 6".
3. **Parity of 5 (claim 1, not in the table).** No disagreement with the range
   $5\le D(\oplus_5)\le6$; the value is 6, the upper end. So the lower end of claim 1 is not
   attained at $b=5$. The phrase "iteration loses $D(\oplus_b)-2\log b\in(0,2)$ per
   level" holds at $b=5$: $6-2\log5\approx1.36$.

No other cell disagrees.

## 10. Not verified

- The remark of 5, item 2 (a block of depth 6 cannot occur in depth 7) is argued by
  hand; the computation of part 4 checks it on 10 of the 11 shapes it concerns. It only
  limits which shapes were run.
- The shape $(4,2,1,1,1)$ for $\oplus_9$ and all shapes with 6 or more blocks: not run.
- LB1 for $\mathrm{ite}\diamond\mathrm{ite}$ (dependence on all variables) is argued, not
  computed; the cell does not need it (R on all inputs is complete).
- The equivalence of the closure R with the game form (Karchmer and Wigderson) is not
  used; R is argued directly on formulas in 2.2.
