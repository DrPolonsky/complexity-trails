# K-35. Small cases for the game: the monotone depth of $f\diamond g$ on 3 bits

Builder run 366, 14 Dec 2026, first run of issue K-35 of `e2/BOARD.md` ("Computation.
Small cases for the game"). Seed N57 of `e2/STATE.md` gives the method; it is used here
only through the parts of `notes/k/K-30-tiny-squares.md`, section 1, that are computed and
audited (`ledger/2026-12-14-K-30-auditor-1.md`, `-2.md`). Nothing in this note is audited.
The move sheets of the game (`notes/k/game/G1-refuter.md`, part 6) are not touched.

## 0. Conventions

- **Formulas.** Monotone formulas: gates $\wedge,\vee$ of fan-in 2; leaves are variables
  $x_j$; no negations, no constants. A leaf has depth 0; depth is counted in gates.
  $D_m(h)$ is the least depth of a monotone formula that computes $h$. One fixed function
  at a time; no uniformity.
- **Inputs.** On 9 bits, $x\in\{0,\dots,511\}$; bit $v$ of $x$ is $x_v$. Block $i$ is
  $\{x_{3i},x_{3i+1},x_{3i+2}\}$, $i=0,1,2$. A function $h$ on 3 bits is the 8-bit truth
  table $\sum_z h(z)2^z$, with variable $p$ = bit $p$ of $z$. This is the convention of
  K-30 and of all programs below.
- **Composition.** $(f\diamond g)(x)=f(y_0,y_1,y_2)$ with
  $y_i=g(x_{3i},x_{3i+1},x_{3i+2})$: $f$ applied to three copies of $g$ on disjoint blocks.
- **Dual.** $h^d(x)=\neg h(\neg x)$. The dual of a monotone formula (swap $\wedge$ and
  $\vee$) is a monotone formula of the same depth for $h^d$. So $D_m(h^d)=D_m(h)$.
- **Words.** "computed": by a program filed in `checks/` with its log. "derived": argued
  here by hand, not audited. "exact": an upper and a lower bound meet.

## 1. The 25 pairs

**The functions** (computed, `checks/K-35_mono_compose.log`, lines 1 to 22). Of the 256
functions on 3 bits, 20 are monotone; 9 of them depend on all three variables. Under the
6 permutations of the variables these 9 fall into 5 orbits. One representative each:

| name | function | table | orbit size | $D_m$ | formula of least depth (from the log) |
|---|---|---|---|---|---|
| $\mathrm{AND}_3$ | $x_0\wedge x_1\wedge x_2$ | `0x80` | 1 | 2 | $(x_0\wedge x_1)\wedge(x_0\wedge x_2)$ |
| $\mathrm{OR}_3$ | $x_0\vee x_1\vee x_2$ | `0xFE` | 1 | 2 | $x_0\vee(x_1\vee x_2)$ |
| $\mathrm{MAJ}_3$ | $x_0+x_1+x_2\ge2$ | `0xE8` | 1 | 3 | $(x_0\wedge x_1)\vee((x_0\wedge x_2)\vee(x_1\wedge x_2))$ |
| $A$ | $x_0\wedge(x_1\vee x_2)$ | `0xA8` | 3 | 2 | $(x_0\wedge x_1)\vee(x_0\wedge x_2)$ |
| $O$ | $x_0\vee(x_1\wedge x_2)$ | `0xEA` | 3 | 2 | $x_0\vee(x_1\wedge x_2)$ |

$D_m$ on 3 bits: computed, exact, by closure over 8-bit truth tables
($L_0=\{x_0,x_1,x_2\}$, $L_{d+1}=L_d\cup\{a\wedge b,a\vee b:a,b\in L_d\}$, every pair). The
program also checks that $D_m$ is constant on each orbit and that each formula above
computes its function. (The formula for $\mathrm{AND}_3$ repeats $x_0$; it is the first one
the search finds, and it has least depth.)

**Why 25.** A pair is a pair of orbits $(f,g)$: $5\times5=25$. The $9\times9=81$ ordered
pairs of functions fall into these 25 classes.

**The symmetry does not change $D_m(f\diamond g)$** (derived). Write
$(h\circ\sigma)(z_0,z_1,z_2)=h(z_{\sigma(0)},z_{\sigma(1)},z_{\sigma(2)})$ for a
permutation $\sigma$ of $\{0,1,2\}$, and $x_{i,j}=x_{3i+j}$. For permutations
$\sigma,\tau$:
$$((f\circ\sigma)\diamond(g\circ\tau))(x)
=f\bigl(g(x_{\sigma(0),\tau(\cdot)}),\,g(x_{\sigma(1),\tau(\cdot)}),\,g(x_{\sigma(2),\tau(\cdot)})\bigr)
=(f\diamond g)(x'),\qquad x'_{i,j}=x_{\sigma(i),\tau(j)}.$$
So $(f\circ\sigma)\diamond(g\circ\tau)$ is $f\diamond g$ with its 9 variables renamed by
the permutation $(i,j)\mapsto(\sigma(i),\tau(j))$. Renaming the leaves of a monotone
formula gives a monotone formula of the same depth for the renamed function, and the
inverse renaming goes back. So $D_m$ is equal on the two functions.

**A second symmetry, used only as a check** (derived). $(f\diamond g)^d=f^d\diamond g^d$:
$\neg f(g(\neg\text{block}_0),\dots)=\neg f(\neg g^d(\text{block}_0),\dots)=f^d(g^d(\text{block}_0),\dots)$.
So $D_m(f\diamond g)=D_m(f^d\diamond g^d)$. On the representatives the dual map is
$\mathrm{AND}_3\leftrightarrow\mathrm{OR}_3$, $\mathrm{MAJ}_3\leftrightarrow\mathrm{MAJ}_3$,
$A\leftrightarrow O$ (computed, log line 534). It pairs the 25 classes into 13 (12 pairs and
$\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ alone). The program computes all 25 independently
and checks that dual pairs get the same bounds: "yes" (log line 534).

## 2. The method

### 2.1 Records (program 1: `checks/K-35_mono_compose.c`, new file)

Fix the pair and $F=f\diamond g$ on 9 bits.

1. *Points.* $P_1$ = the minimal ones of $F$, $P_0$ = the maximal zeros, found by testing
   all 512 inputs ($x$ is a minimal one if $F(x)=1$ and $F$ is 0 after clearing any one
   set bit; dually for $P_0$). In all 25 pairs $|P_1|,|P_0|\le27$, so $|P_1|+|P_0|\le54$.
2. *Reduction* (derived; the same argument as K-30, section 1.2, step 1, which is
   audited). For monotone $h$: $h=F$ iff $h=1$ on $P_1$ and $h=0$ on $P_0$. If $F(x)=1$
   then $x\ge m$ for some $m\in P_1$, so $h(x)\ge h(m)=1$. If $F(x)=0$ then $x\le z$ for
   some $z\in P_0$, so $h(x)\le h(z)=0$. The converse is trivial.
3. *Record.* The record of a monotone $h$ is the word of $|P_1|+|P_0|$ bits: $\alpha$ =
   the values on $P_1$, $\beta$ = the values on $P_0$. The record of $h\wedge h'$ is the
   bitwise AND of the records; the same for OR. The target record is $\alpha$ = all,
   $\beta=0$. By step 2, a monotone formula computes $F$ iff its record is the target.
4. *Closure.* $S_0$ = the records of the 9 variables;
   $S_{r+1}=S_r\cup\{s\wedge t,s\vee t: s,t\in S_r\}$, every pair, nothing pruned. By
   induction on $r$, $S_r$ is exactly the set of records of monotone formulas of depth at
   most $r$: a formula of depth at most $r+1$ is a leaf (in $S_0\subseteq S_r$) or a gate
   whose two subformulas have depth at most $r$; $s\wedge s=s$ is covered by the copy of
   $S_r$. No shape of formula is excluded: the induction runs over all formulas.
   Built for $r\le3$.
5. *Depth at most 3:* target $\in S_3$.
6. *Depth at most 4.* A formula of depth at most 4 has depth at most 3, or is $p\circ q$
   with records $p,q\in S_3$. If $\circ=\vee$ and $p\vee q$ is the target, then
   $\beta_p=\beta_q=0$, so $p,q\in Z=\{s\in S_3:\beta_s=0\}$, and
   $\alpha_p\cup\alpha_q$ = all. If $\circ=\wedge$, then $\alpha_p=\alpha_q$ = all, so
   $p,q\in W=\{s\in S_3:\alpha_s=\text{all}\}$, and $\beta_p\cap\beta_q=\emptyset$. The
   program tests all pairs of $Z$ and all pairs of $W$ ($p=q$ allowed). Conversely any such
   pair is the record of a formula of depth at most 4 for $F$ (step 3). So this decides
   $D_m(F)\le4$ exactly.
7. *Witness.* If a depth-4 pair exists, the program rebuilds a formula for it (each record
   of $S_r$ is traced back to a pair in $S_{r-1}$ by search) and checks it against $F$ on
   all 512 inputs.
8. *Upper bound.* The formula of $f$ of least depth (section 1) with each leaf $x_p$
   replaced by the formula of $g$ of least depth on block $p$. Its depth is
   $D_m(f)+D_m(g)$. The program checks it against $F$ on all 512 inputs.

The question "depth at most 5?" is not asked by program 1. It arises only for
$\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$, the one pair where program 1 leaves a gap
(section 3).

**What I changed against the given program** `checks/K-30_maj3sq_mono_depth.c` (which
stays unchanged): program 1 is a new file that keeps its closure (the function `closure`,
the same code up to a size guard) and its representation of records, and changes:
the target is any $f\diamond g$, not only $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$; the points
are found on all 512 inputs, not built from a description; the record length is
$|P_1|+|P_0|$, not fixed at $27+27$; it decides depth 4 by both top gates (no use of
self-duality, which fails for most pairs); it drops the threshold search for depth 5; it
builds and checks formulas on 512 inputs. Without OpenMP; one thread.

**Taken on trust.** The C compiler and library (`qsort`, `bsearch`); the memory watch. The
reduction of step 2 is argued, not computed; it is the audited argument of K-30.

### 2.2 Full truth tables (program 2: `checks/K-35_mono_tt.c`, new file)

A second program, with a second representation and a second pair test. It does not use
records or the reduction of step 2 for its verdict.

1. $T_0$ = the 9 variables as 512-bit truth tables; $T_1,T_2$ built in full (as in 2.1,
   step 4, now on functions). $|T_1|=81$, $|T_2|=3273$.
2. $F\in T_3$ iff $F\in T_2$ or $F=a\wedge b$ or $a\vee b$ with $a,b\in T_2$: tested over
   all $3273\cdot3274/2=5357901$ pairs.
3. For the 9 pairs with $\mathrm{MAJ}_3$ as $f$ or $g$ (the only pairs where the formula of
   2.1, step 8, has depth above 4): $B=\{t\in T_3:t\le F\}$ and $A=\{t\in T_3:t\ge F\}$,
   collected in full from all $a\circ b$, $a,b\in T_2$.
4. $F=t_1\vee t_2$ with $t_i\in T_3$ forces $t_i\le F$, so $t_i\in B$. If such a pair
   exists, so does a pair of maximal elements of $B$: for maximal $m_i\ge t_i$,
   $F\ge m_1\vee m_2\ge t_1\vee t_2=F$. Dually for $A$ with minimal elements and $\wedge$.
   The program computes the maximal elements of $B$ and the minimal elements of $A$ and
   tests all pairs of each.
5. *Cross-check only* (not used for the verdict): the number of distinct records of $B$
   and of $A$ on $P_1\cup P_0$ must equal $|Z|$ and $|W|$ of program 1, since a monotone
   $t$ satisfies $t\le F$ iff $t$ is 0 on $P_0$, and $t\ge F$ iff $t$ is 1 on $P_1$.

For the other 16 pairs program 2 runs only step 2 ("$F\in T_3$?"); their upper bound 4 is
a checked formula.

### 2.3 The given program for depth 5 of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$

`checks/K-30_maj3sq_mono_depth.c`, unchanged, rerun here (log
`checks/K-35_rerun_K-30_A.log`). Its method and its completeness are the subject of K-30,
section 1, computed and audited. It proves $D_m(\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3)\ge6$.

## 3. The table

$D_m(f)$, $D_m(g)$: section 1. Columns "lower" and "upper" give $D_m(f\diamond g)$.
"P1" = program 1 (records), "P2" = program 2 (truth tables), "A" = the given program of
K-30, "9 var" = the hand bound of section 5. "formula" = the formula of 2.1, step 8,
checked on all 512 inputs (log line in brackets). $|P_1|,|P_0|$ and the counts are from
`checks/K-35_mono_compose.log`.

| $f$ | $g$ | $D_m(f)$ | $D_m(g)$ | $\lvert P_1\rvert,\lvert P_0\rvert$ | $\lvert S_3\rvert$ | $\lvert Z\rvert,\lvert W\rvert$ | lower | upper | $D_m(f\diamond g)$ |
|---|---|---|---|---|---|---|---|---|---|
| AND3 | AND3 | 2 | 2 | 1, 9 | 511 | 0, 511 | 4: P1, P2, 9 var | 4: formula [40] | **4** |
| AND3 | OR3 | 2 | 2 | 27, 3 | 378681 | 6238, 7 | 4: P1, P2, 9 var | 4: formula [60] | **4** |
| AND3 | MAJ3 | 2 | 3 | 27, 9 | 818652 | 352, 256 | 5: P1, P2 | 5: formula [80] | **5** |
| AND3 | $A$ | 2 | 2 | 8, 6 | 8197 | 39, 63 | 4: P1, P2, 9 var | 4: formula [98] | **4** |
| AND3 | $O$ | 2 | 2 | 8, 6 | 7926 | 24, 57 | 4: P1, P2, 9 var | 4: formula [118] | **4** |
| OR3 | AND3 | 2 | 2 | 3, 27 | 378681 | 7, 6238 | 4: P1, P2, 9 var | 4: formula [138] | **4** |
| OR3 | OR3 | 2 | 2 | 9, 1 | 511 | 511, 0 | 4: P1, P2, 9 var | 4: formula [158] | **4** |
| OR3 | MAJ3 | 2 | 3 | 9, 27 | 818652 | 256, 352 | 5: P1, P2 | 5: formula [178] | **5** |
| OR3 | $A$ | 2 | 2 | 6, 8 | 7926 | 57, 24 | 4: P1, P2, 9 var | 4: formula [196] | **4** |
| OR3 | $O$ | 2 | 2 | 6, 8 | 8197 | 63, 39 | 4: P1, P2, 9 var | 4: formula [216] | **4** |
| MAJ3 | AND3 | 3 | 2 | 3, 27 | 408816 | 4, 61285 | 5: P1, P2 | 5: formula [236] | **5** |
| MAJ3 | OR3 | 3 | 2 | 27, 3 | 408816 | 61285, 4 | 5: P1, P2 | 5: formula [254] | **5** |
| MAJ3 | MAJ3 | 3 | 3 | 27, 27 | 2283029 | 613, 613 | 6: A; (5: P1, P2) | 6: formula [272] | **6** |
| MAJ3 | $A$ | 3 | 2 | 12, 12 | 223864 | 106, 236 | 5: P1, P2 | 5: formula [290] | **5** |
| MAJ3 | $O$ | 3 | 2 | 12, 12 | 223864 | 236, 106 | 5: P1, P2 | 5: formula [308] | **5** |
| $A$ | AND3 | 2 | 2 | 2, 12 | 8553 | 3, 1704 | 4: P1, P2, 9 var | 4: formula [326] | **4** |
| $A$ | OR3 | 2 | 2 | 18, 2 | 64342 | 10233, 3 | 4: P1, P2, 9 var | 4: formula [346] | **4** |
| $A$ | MAJ3 | 2 | 3 | 18, 12 | 409537 | 301, 158 | 5: P1, P2 | 5: formula [366] | **5** |
| $A$ | $A$ | 2 | 2 | 8, 6 | 7745 | 51, 39 | 4: P1, P2, 9 var | 4: formula [384] | **4** |
| $A$ | $O$ | 2 | 2 | 8, 6 | 7745 | 77, 31 | 4: P1, P2, 9 var | 4: formula [404] | **4** |
| $O$ | AND3 | 2 | 2 | 2, 18 | 64342 | 3, 10233 | 4: P1, P2, 9 var | 4: formula [424] | **4** |
| $O$ | OR3 | 2 | 2 | 12, 2 | 8553 | 1704, 3 | 4: P1, P2, 9 var | 4: formula [444] | **4** |
| $O$ | MAJ3 | 2 | 3 | 12, 18 | 409537 | 158, 301 | 5: P1, P2 | 5: formula [464] | **5** |
| $O$ | $A$ | 2 | 2 | 6, 8 | 7745 | 31, 77 | 4: P1, P2, 9 var | 4: formula [482] | **4** |
| $O$ | $O$ | 2 | 2 | 6, 8 | 7745 | 39, 51 | 4: P1, P2, 9 var | 4: formula [502] | **4** |

Status: all 25 values computed, exact. In every row
$D_m(f\diamond g)=D_m(f)+D_m(g)$.

Details of the lower bounds:

- Value 4 (16 rows): P1, target not in $S_3$ (log: "target in S_3: no"); P2, "F in T_3: no"
  (`checks/K-35_mono_tt.log`).
- Value 5 (8 rows): P1, target not in $S_3$, no pair of $Z$ and no pair of $W$ gives the
  target ("witness pairs: 0" twice). P2, no pair of maximal elements of $B$ and no pair of
  minimal elements of $A$ gives $F$. The sizes in P2:

  | pair | $\lvert B\rvert$, $\lvert A\rvert$ | maximal of $B$, minimal of $A$ | distinct records of $B$, $A$ (= $\lvert Z\rvert,\lvert W\rvert$ of P1) |
  |---|---|---|---|
  | AND3, MAJ3 | 522, 613782 | 81, 2610 | 352, 256 |
  | OR3, MAJ3 | 613782, 522 | 2610, 81 | 256, 352 |
  | MAJ3, AND3 | 30, 1780464 | 3, 4176 | 4, 61285 |
  | MAJ3, OR3 | 1780464, 30 | 4176, 3 | 61285, 4 |
  | MAJ3, $A$ | 7412, 143011 | 300, 777 | 106, 236 |
  | MAJ3, $O$ | 143011, 7412 | 777, 300 | 236, 106 |
  | $A$, MAJ3 | 13469, 93079 | 327, 583 | 301, 158 |
  | $O$, MAJ3 | 93079, 13469 | 583, 327 | 158, 301 |
  | MAJ3, MAJ3 | 29865, 29865 | 2259, 2259 | 613, 613 |

  Every count of records in the last column equals the count of P1.
- $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$: P1 and P2 give only $\ge5$. Program A (rerun,
  `checks/K-35_rerun_K-30_A.log`) gives $\ge6$ with the counts of N57: $|S_1|,|S_2|,|S_3|=$
  81, 3165, 2283029; 613 below $F$; best top OR 8; no top AND reaches 14; "RESULT: no
  monotone formula of depth 5". P1 reproduces the counts 81, 3165, 2283029 and 613 with
  its own point list.

## 4. Pairs with $D_m(f\diamond g)<D_m(f)+D_m(g)$

**There is none** among the 25 (computed). The search that shows it: for the 16 pairs with
$D_m(f)+D_m(g)=4$, the lower bound 4 (target not in $S_3$, P1; $F\notin T_3$, P2). For the
8 pairs with sum 5, the complete depth-4 test of 2.1, step 6 (P1) and of 2.2, step 4 (P2).
For $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ with sum 6, program A.

*A reading* (mine, not a computation): the dispatch's example of a saving by rounding,
$\mathrm{AND}_9$ against $\mathrm{AND}_3$ twice, is not a saving at these sizes:
$\mathrm{AND}_3\diamond\mathrm{AND}_3=\mathrm{AND}_9$ and
$D_m(\mathrm{AND}_9)=\lceil\log_29\rceil=4=2+2$ (row 1). A saving by rounding needs
$\lceil\log_2 n\rceil$ to lose more, for instance $\mathrm{AND}_5\diamond\mathrm{AND}_5=\mathrm{AND}_{25}$
with $5<3+3$, or three levels of $\mathrm{AND}_3$ ($\lceil\log_227\rceil=5<6$); both are
outside the 25 pairs (derived by hand, from $D_m(\mathrm{AND}_n)=\lceil\log_2n\rceil$: lower
bound by the $n$ leaves, upper by a balanced tree). On 3 bits with full dependence, depth
is additive under $\diamond$ in all 25 cases.

## 5. Second methods

- **The 16 values 4.** Lower bound by two programs (P1, P2), and by hand (derived): $f\diamond g$
  depends on all 9 variables, so every formula has at least 9 leaves, while depth 3 allows
  at most 8. (Dependence: $f$ depends on $y_i$, so $f(y)\ne f(y\oplus e_i)$ for some $y$; $g$
  depends on its variable $j$, so $g(w)\ne g(w\oplus e_j)$ for some $w$; set block $i$ to $w$
  or $w\oplus e_j$, whichever has $g=y_i$, and the other blocks to inputs with $g=y_k$; then
  flipping $x_{3i+j}$ flips $F$.) Upper bound: two formulas per row, each checked on 512
  inputs (the substitution formula and the search witness, both in P1).
- **The 8 values 5.** Lower bound by two programs with two representations and two pair
  tests (P1, P2), whose intermediate counts agree (table above). Upper bound: one formula
  per row, checked on 512 inputs (P1). One method for the upper bound.
- **The value 6 of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$.** Lower bound 6 by program A
  (rerun here; audited in K-30) and by the program R of K-15b in monotone mode, another
  method (maximal rectangles, meet in the middle), as recorded in the audited sheet
  `notes/k/K-15b-tiny-bases.md`, section 6: "$D_m=6$. Computed, exact" (taken from the
  sheet; not rerun here). Lower bound 5 also by P1 and P2.
- **Comparison with the audited sheets.** `notes/k/K-15b-tiny-bases.md`, section 7:
  $D(\wedge_9)=D(\vee_9)=4$ (De Morgan depth; since $D\le D_m\le4$ this gives
  $D_m=4$), agreeing with rows 1 and 7. Section 6: $D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6$,
  agreeing with row 13. `notes/k/K-15-kernel-K1-computations.md`, section 4, the table of
  values (line 339 of the file): for
  $T_2^3\diamond T_2^3$ (the same function) "$D_m\ge5$ [not in $S_4$]", agreeing with P1 and
  P2. K-30, section 1: $D_m=6$, agreeing. No value here disagrees with an audited sheet.

So all 25 values have two methods for the lower bound. The upper bounds are checked
formulas, each verified once on all 512 inputs by P1.

## 6. Memory and cases

Said before each run (in the program headers and printed at the start of each pair):

| job | bound on the table, stated before | cases | peak (memory watch) | time |
|---|---|---|---|---|
| P1, `K-35_mono_compose` | $\lvert S_2\rvert\le6561$, so the array for $S_3$ has at most 43053283 entries (344 MB); stop above 60M entries; stop if $\lvert Z\rvert$ or $\lvert W\rvert>200000$ | per pair: $\lvert S_2\rvert^2$ closure pairs (at most $1.0\cdot10^7$ here), $\lvert Z\rvert^2/2+\lvert W\rvert^2/2$ pair tests (at most $1.9\cdot10^9$, for MAJ3, OR3) | 0.17 GB | 4 s |
| P2, `K-35_mono_tt` | two hash sets of $2^{22}$ slots of 64 bytes (537 MB); a set stops at 3M entries and the pair is then "not decided" (it did not happen) | 5357901 pairs per target, two operations each | 0.67 GB | 2 s |
| A, given program, rerun | as in K-30 | $3.38\cdot10^9$ pair checks (printed) | 0.08 GB | 2 s |

The first attempt of P2 collected $A$ and $B$ for every pair and stopped by itself at the
3M cap on the first pair ($\mathrm{AND}_9$: every function of $T_3$ lies above it); no
memory beyond the fixed hash sets was used (peak shown as 0.00 GB, 1 s). The method was
then changed as in 2.2, step 3. That run is not filed; the filed log is the final run.

## 7. Not verified

- The compiler, `qsort`, `bsearch` and the hash set are trusted. The programs were run
  once each in this run; no second machine.
- The memory watch reads the memory about once a second; for jobs of 2 to 4 s the printed
  peak may miss a short higher peak. The bounds stated before the runs (344 MB for P1,
  537 MB plus lists for P2) are the a priori limits.
- Program A's completeness for depth 5 is taken from the audit of K-30 (section 1.2 of
  K-30, audited); I did not re-argue it beyond its log.
- The value of K-15b's program R for $\mathrm{maj}_3\diamond\mathrm{maj}_3$ is read from the
  sheet, not rerun.
- The reduction of 2.1, step 2, and the symmetry arguments of section 1 are derived by
  hand, not computed. The duality check of P1 (log line 534) is consistent with them but
  does not prove them.
- P2's uses of maximal and minimal elements (2.2, step 4) are argued by hand.
- No source was searched for these values; nothing is said about what is in print.
