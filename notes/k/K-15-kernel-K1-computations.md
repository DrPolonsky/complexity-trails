# K-15: kernel K1, computations

Builder run 270, 13 Dec 2026. Status of everything below: computed (scripts and logs in
`checks/`) or derived (argued here), not audited. Seeds N24 to N28 of `e2/STATE.md` are
claims under test here. They are not used in any argument.

## 0. Conventions

- $n\ge2$. $T_2^n(x)=1$ iff at least two of $x_1,\dots,x_n$ are 1. $T^{\diamond k}$ as in
  N24: the complete $n$-ary tree of height $k$ with $T_2^n$ at every inner node. For
  $T_2^m\diamond T_2^m$ the variables are numbered by blocks: block $i$ is
  $x_{mi},\dots,x_{mi+m-1}$.
- **Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
  $x_j$ or $\neg x_j$; no constants. $L(f)$ is the least number of leaves. $D(f)$ is the
  least depth; a leaf has depth 0. Monotone formulas have leaves $x_j$ only: $L_m$, $D_m$.
  One fixed function at a time; no uniformity. This is the model of the opening paragraph
  of `e2/STATE.md`.
- A fan-in-2 formula of depth $d$ has at most $2^d$ leaves, so $D(f)\ge\lceil\log_2L(f)\rceil$.
- **Words used in the tables.** "exact": an upper bound from a formula verified on all
  inputs, and the same lower bound from a complete search. "upper only": a verified formula,
  no matching lower bound. "lower, complete": a complete search shows no smaller formula
  exists. "lower, derived": an argument in this note on computed data. "not reached".
- Every formula named below is in `checks/K-15_formulas.txt`,
  `checks/K-15_formulas_restricted_*.txt` or `checks/K-15_composed_formulas.txt`.
  `checks/K-15_verify_formulas.py` parses each one and compares it with its target on all
  $2^N$ inputs. Log: `checks/K-15_verify_formulas.log`.

## 1. Part (i): the protocol of N27

### 1.1 Re-run of the given script

`checks/K-15_k1_protocol_check.py` was run unchanged in the scratch folder. Its JSON
equals the chair's copy `checks/K-15_k1_protocol_check.json` in every field except the
`seconds` fields. The log of this re-run is `checks/K-15_k1_protocol_check.rerun-270.log`.
All its assertions pass.

### 1.2 What the given script checks, and what it does not

Read line by line.

- **Part A.** It computes $2^{k-1}\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]$ exactly
  (`Fraction`) for $c\in\{3,4,5,6,8\}$ and $k\le300$. It finds $c^*$ by bisection in
  floating point. This is sound.
- **Part B, covering.** For each of the seven cases it enumerates every witness tree. For
  each tree it takes the first system of a fixed pseudo-random family of size
  $t=2^{k+1}b$ whose largest path cost is at most $5k$. It asserts that one exists. So the
  covering statement of Lemma 26.2 is checked exhaustively, for that family, in these
  seven cases. The cost bound is computed from the largest path cost, not from runs.
- **Part B, Bob.** Bob is modelled as a sequence $u_1,\dots,u_k$ with
  $u_\ell\in\{\text{none}\}\cup\{0,\dots,n-1\}$: his heavy child at the node of level
  $\ell$. Every sequence is tried. This covers every behaviour along a run. But:
  - it is done for every witness tree only for $(n,k)=(4,2)$. For $(4,3)$, $(8,2)$ and
    $(16,2)$ it is done for every 997th witness tree only (line 140: `n_W % 997 == 0`).
    The runs there are **sampled**.
  - The assertion `child != u` (line 152) cannot fail. The child is chosen with colour
    $\beta=1-\chi(u)$, so it differs from $u$. It checks nothing.
  - No inputs $x,y$ are built. The script does not check that $W(x)$ fits $x$, that a
    light node has at most one heavy child, that the leaf reached has $x=1$ and $y=0$ on
    actual inputs, or that the transcripts form a protocol (prefix-free, each determining
    its leaf). These steps follow from the definitions, but the script does not test them.
  - The bits are counted as N27 states them: $k+1+\lceil\log b\rceil$ for the index, then
    $r$, then 1, then $b-1$ per level.
- **Part C.** Random witness trees with random systems, not with a family. The worst case
  over Bob is the largest path cost. This is right, since Bob can steer to either child at
  each node (by a $y$ heavy at the other child only). One run per sample is played against
  a random Bob. **Sampled.**
- **Part D.** Arithmetic only. For $b\ge1000$ the lower-bound column uses $k$ for
  $\lceil k\log(2(n-1)/n)\rceil$.

So the status line of N27, "checked by computation: exhaustively for
$(n,k)=(4,2),(4,3),(8,2),(16,2)$", holds for the covering. It does not hold for the runs
against Bob in $(4,3),(8,2),(16,2)$, which are sampled. No run uses actual inputs.

### 1.3 The extension

Script `checks/K-15_protocol_extend.py`, log `checks/K-15_protocol_extend.log`. It has its
own colourings, its own families (seeded by strings) and its own runs. Two kinds of
colouring: *linear*, $\chi_S(i)=\langle S,i\rangle\bmod2$ with $S$ uniform non-zero; and
*uniform*, a uniformly random balanced colouring.

**E1. Exhaustive on actual inputs.** For every $x$ with $T^{\diamond k}(x)=1$, it builds
$W(x)$ and checks that $W(x)$ fits $x$ and that all its nodes are heavy for $x$. For every
distinct $W(x)$ and every $y$ with $T^{\diamond k}(y)=0$, it plays the protocol of N27.
Bob's bit is computed from $y$. At every node of the run it checks that the node is light
for $y$ and that Bob has at most one heavy child. At the end it checks that the leaf is a
leaf of $W$ (so $x=1$ there, for every $x$ with $W(x)=W$) and that $y=0$ there. It checks
the bit count against $kb+6k+\lceil\log b\rceil+1$. It checks that the set of transcripts
is prefix-free and that each transcript determines its leaf. Then it builds a monotone
formula from the tree of transcripts: Alice's nodes are $\vee$, Bob's are $\wedge$, a
node with one reached child is skipped, and a leaf $\ell$ becomes $x_\ell$. It compares
this formula with $T^{\diamond k}$ on all $2^{n^k}$ inputs.

Alice's messages depend on $x$ only through $W(x)$, so playing each distinct $W(x)$
against each $y$ covers all pairs $(x,y)$.

| $(n,k)$ | colouring | distinct $W(x)$ | zeros $y$ | runs | max bits | bound | formula from protocol: depth, leaves | equals $T^{\diamond k}$ on all inputs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (2,2) | both | 1 | 15 | 15 | 7 | 15 | 2, 4 | yes |
| (2,3) | both | 1 | 255 | 255 | 10 | 22 | 3, 8 | yes |
| (2,4) | both | 1 | 65535 | 65535 | 13 | 29 | 4, 16 | yes |
| (4,2) | linear | 216 | 6125 | 1323000 | 13 | 18 | 6, 64 | yes |
| (4,2) | uniform | 216 | 6125 | 1323000 | 12 | 18 | 6, 64 | yes |

For $(4,2)$ the formula read off the protocol has depth $6=2\,a(1)$ and $8^2=64$ leaves. These
are the values of composing the best formula of $T_2^4$ with itself (part (ii):
$D(T_2^4)=3$, $L(T_2^4)=8$). This is consistent with item 4 of N28: at $n=4$ the protocol
gains nothing.

**E2. Covering, exhaustive over all witness trees.** Claim checked: for the script's
family of $t=2^{k+1}b$ systems, every witness tree of height $k$ has a system whose
largest path cost is at most $5k$.

*Method, and why it is complete.* Costs are capped at $5k+1$; a capped value above $5k$
stays above $5k$ after adding. For each node $v$ of depth $\ge1$ and each height $h$, the
set of distinct capped cost vectors $(c_s)_{s<t}$ of all witness subtrees of height $h$ at
$v$ is computed exactly, by recursion on $h$. At the root with pair $(a,a')$ and
$B_s=5k-r_s(\text{root})$, a tree is good for $s$ iff both subtrees have $c_s\le B_s$. Each
subtree vector becomes the bit mask $\{s: c_s\le B_s\}$. Every tree is covered iff every
pair (mask at $a$, mask at $a'$) has a common bit. Distinct vectors and masks lose no
tree. So the check is over all witness trees.

| $(n,k)$ | systems $t$ | witness trees | all covered (linear / uniform) | largest index of first good system (linear / uniform) |
| --- | --- | --- | --- | --- |
| (4,1) | 8 | 6 | yes / yes | 0 / 0 |
| (8,1) | 12 | 28 | yes / yes | 0 / 1 |
| (4,2) | 16 | 216 | yes / yes | 0 / 0 |
| (8,2) | 24 | 21952 | yes / yes | 0 / 1 |
| (16,2) | 32 | 1728000 | yes / yes | 2 / 2 |
| (4,3) | 32 | 279936 | yes / yes | 0 / 0 |
| (32,2) | 40 | 122023936 | yes / yes | 2 / 3 |
| (8,3) | 48 | 13492928512 | yes / yes | 2 / 1 |
| (64,2) | 48 | 8193540096 | yes / yes | 3 / 5 |
| (4,4) | 64 | 470184984576 | yes / yes | 0 / 0 |

Stopping point: the list ran to its end in 52 s. Next cases, not reached: $(16,3)$,
$(8,4)$, $(128,2)$. With $(16,3)$ the sets of height-2 vectors at a node have up to
$120^3$ elements, about $10^8$ operations per node in pure Python.

**E3. Random actual inputs.** $x$ and $y$ drawn with a random bias, then kept if
$T^{\diamond k}(x)=1$, $T^{\diamond k}(y)=0$; protocol played; leaf checked on $x$ and $y$.

| $(n,k)$ | samples per colouring | trees without a good system | max bits (linear / uniform) | bound |
| --- | --- | --- | --- | --- |
| (4,3) | 300 | 0 | 19 / 20 | 26 |
| (8,2) | 300 | 0 | 19 / 21 | 21 |
| (16,2) | 300 | 0 | 23 / 21 | 23 |
| (8,3) | 100 | 0 | 25 / 25 | 30 |

All assertions pass. The covering is a fact about these pseudo-random families only. It
says nothing about Lemma 26.2 for larger $(n,k)$.

## 2. Part (v): the table of item 4 of N28

Script `checks/K-15_table_v.py`, log `checks/K-15_table_v.log`. Integer arithmetic. Here
$n=2^b$ and $\ell=\lceil\log_2b\rceil$.

**Depth.** N27 gives $kb+6k+\ell+1$; level by level (N24 claim 3) gives $k(b+\ell)$. N27
is strictly below iff $(k-1)\ell>6k+1$, that is $k(\ell-6)>\ell+1$. The script checks this
equivalence for $k\le400$ at both ends of each range of $b$.

| $\ell=\lceil\log b\rceil$ | $b$ | least $k$ with N27 strictly below |
| --- | --- | --- |
| $\le6$ | $1\le b\le64$ | none |
| 7 | 65 to 128 | 9 |
| 8 | 129 to 256 | 5 |
| 9 | 257 to 512 | 4 |
| 10 to 13 | 513 to 8192 | 3 |
| $\ge14$ | $\ge8193$ | 2 (checked to $\ell=20$) |

For $\ell\ge7$ the win holds for every larger $k$, since $k(\ell-6)-\ell-1$ grows with $k$.

**Size.** Remark 1 of N27 gives $2b\binom{5k}{k}(2n)^k$; level by level gives $(nb)^k$.
Divide by $n^k$: N27 is strictly below iff $2b\binom{5k}{k}2^k<b^k$. Scanned for
$b\le40$, $k\le2000$:

| $b$ | least $k\le2000$ with N27 strictly below |
| --- | --- |
| 1 to 24 | none (largest ratio $b^k/(2b\binom{5k}{k}2^k)$ for $k\le400$: 0.154, at $b=24$, $k=29$) |
| 25 | 49 |
| 26 | 25 |
| 27 | 18 |
| 28 | 14 |
| 29 | 12 |
| 30 | 11 |
| 31 | 10 |
| 32 | 9 |
| 33, 34 | 8 |
| 35 to 37 | 7 |
| 38 to 40 | 6 |

For $b\ge25$ the win, once reached, held for every larger $k\le2000$.

**Against the seed.** Depth: the seed says the win needs $\ell\ge7$, that is $n>2^{64}$.
This agrees. The seed does not give the least $k$ (9 at $\ell=7$). Size: the seed says
"$b>24.5$ and $k$ large". In integers this is $b\ge25$, which agrees. The exact limiting
constant is $2\cdot5^5/4^4=24.414$, from $\binom{5k+5}{k+1}/\binom{5k}{k}\to5^5/4^4$; 24.5 is
the constant of the cruder bound $(24.5n)^k$. The win at $b=25$ starts at $k=49$. Beyond
$k=2000$ nothing is claimed for $b\le24$.

## 3. Part (ii): $T_2^n$ for $n=2,\dots,8$

### 3.1 Methods

Scripts `checks/K-15_small_exact.py` (log `checks/K-15_small_exact.log`) and
`checks/K-15_restricted.py` (logs `checks/K-15_restricted_{size,depth,comp}.log`).
Truth tables are integers. All are pure Python.

**(M1) Size DP.** $\mathcal L_1$ is the set of literals. $\mathcal L_s$ is the set of
$g\vee h$, $g\wedge h$ with $g\in\mathcal L_i$, $h\in\mathcal L_{s-i}$, minus functions
already found. Then $\mathcal L_s=\{f:L(f)=s\}$. *Completeness.* Take a least formula
$G\circ H$ of $f$ with $L(f)=s$, where $G,H$ compute $g,h$. Then $L(g)+L(h)\le s$, and $f$ has a formula of size
$L(g)+L(h)$. So $L(g)+L(h)=s$, and $f$ is produced from $\mathcal L_{L(g)}$ and
$\mathcal L_{L(h)}$. A DP stopped after layer $s$ without the target proves $L>s$.

**(M2) Depth DP with a cover step.** $S_0$ is the set of literals and
$S_{d+1}=S_d\cup\{g\circ h:g,h\in S_d\}$. So $S_d=\{f:D(f)\le d\}$. To decide
$T\in S_{d+1}$ without building $S_{d+1}$: $T=g\vee h$ forces $g,h\le T$; replacing $g$ by
a maximal element of $S_d\cap[0,T]$ above it keeps $g\vee h=T$. So it suffices to test
pairs of maximal elements. $\wedge$ is dual. *Projection.* For $g,h\le T$, $g\vee h=T$ iff
the two cover the true points of $T$. For monotone $g,h$ it suffices to cover the minimal
true points. The script compares projections onto those points.

**(M3) Restriction to a set of points.** Let $P$ be a set of inputs. Then
$(g\circ h)|_P=g|_P\circ h|_P$. So M1 and M2 run on the vectors $f|_P$ compute exactly the
least size (depth) of a formula that agrees with $T$ on $P$.
- *Monotone.* Take $P$ = minimal true points $\cup$ maximal false points of a monotone $T$.
  A monotone $F$ that agrees with $T$ on $P$ computes $T$. If $T(x)=1$, some minimal true
  point $y\le x$ has $F(x)\ge F(y)=1$. If $T(x)=0$, some maximal false point $z\ge x$ has
  $F(x)\le F(z)=0$. So M3 gives $L_m$ and $D_m$ **exactly**.
- *Non-monotone.* Every formula for $T$ agrees with $T$ on $P$. So M3 gives **lower
  bounds** for $L$ and $D$.
For $T_2^n$, $P$ is the set of inputs of weight 1 and 2: $n+\binom n2$ points.

**(R) One variable set to 0 (derived).** Let $F$ be a formula for $T_2^n$, $n\ge3$, and let
$c_j$ be the number of its leaves on variable $j$ (either sign). Some $j$ has
$c_j\ge L(F)/n$. Put $x_j=0$ and simplify the constants away ($g\wedge0=0$, $g\vee0=g$,
$g\wedge1=g$, $g\vee1=1$). This leaves a formula without constants for $T_2^{n-1}$ (it is not
constant) with at most $L(F)-c_j$ leaves. So $L(T_2^{n-1})\le(1-\frac1n)L(T_2^n)$, that is
$L(T_2^n)\ge\lceil\frac{n}{n-1}L(T_2^{n-1})\rceil$. The same holds for $L_m$ (setting a
variable to 0 keeps a formula monotone). Applied to the exact values only. Arithmetic:
`checks/K-15_restriction_R.py`, log `checks/K-15_restriction_R.log`.

**Upper bounds.** The *prefix-code formula*: take a complete binary prefix code
$w_1,\dots,w_n$ (lengths $\lfloor\log n\rfloor$ and $\lfloor\log n\rfloor+1$). Then
$\bigvee_r\bigl(\bigvee_{i:\,w_i(r)=0}x_i\bigr)\wedge\bigl(\bigvee_{i:\,w_i(r)=1}x_i\bigr)$,
where $r$ runs over the positions and $x_i$ appears at position $r$ iff $|w_i|>r$. It is
correct: an input with two 1s, at $i\ne j$, makes the term of a position where $w_i$ and
$w_j$ are both defined and differ true (a prefix code has one); an input with at most one 1
makes every term false, since each term needs a 1 on both sides.
Its number of leaves is $\sum_i|w_i|$, the external path length:
$n\lfloor\log n\rfloor+2(n-2^{\lfloor\log n\rfloor})$, the value from memory. Every
formula is verified on all inputs by the verifier.

### 3.2 Table

Values; status in brackets. "ex" = exact. Methods: M1, M2, M3 as above.

| $n$ | from memory | $L$ | $L_m$ | $D$ | $D_m$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 2 | 2 [ex, M1] | 2 [ex, M1] | 1 [ex, M2] | 1 [ex, M2] |
| 3 | 5 | 5 [ex, M1] | 5 [ex, M1] | 3 [ex, M2] | 3 [ex, M2] |
| 4 | 8 | 8 [ex, M1] | 8 [ex, M1] | 3 [ex, M2] | 3 [ex, M2] |
| 5 | 12 | 12 [ex: $\ge12$ M3 on $P$, complete; prefix-code formula] | 12 [ex, M1 and M3] | 4 [ex: $\ge4$ M2, formula of depth 4] | 4 [ex, M2] |
| 6 | 16 | $\le16$ [upper only]; $\ge15$ [lower, derived, R from $L(T_2^5)=12$]; $>10$ [lower, complete, M3, stopped in layer 11] | 16 [ex, M3] | 4 [ex: $\ge4$ M2, formula of depth 4] | 4 [ex, M2] |
| 7 | 20 | $\le20$ [upper only]; $\ge18$ [lower, derived, R twice]; $>8$ [lower, complete, M3, stopped in layer 9] | $\le20$ [upper only]; $\ge19$ [lower, derived, R from $L_m(T_2^6)=16$]; $>12$ [lower, complete, M3, stopped in layer 13] | 5 [ex: $\ge5$ M3 lower, prefix-code formula of depth 5] | 5 [ex] |
| 8 | 24 | $\le24$ [upper only]; $\ge21$ [lower, derived, R three times]; $>7$ [lower, complete, M3, stopped in layer 8] | $\le24$ [upper only]; $\ge22$ [lower, derived, R twice]; $>10$ [lower, complete, M3, stopped in layer 11] | 5 [ex: $\ge5$ M3 lower, prefix-code formula of depth 5] | 5 [ex] |

Cell by cell against the value from memory: every exact cell of $L$ and $L_m$ equals it
($n\le5$ for $L$; $n\le6$ for $L_m$). No cell contradicts it. For $D$: every exact cell
equals $\lceil\log_2\rceil$ of the value from memory. For $n=2,4,8$ this is
$b+\lceil\log b\rceil$, the value $a(1)$ of N24 claims 1 and 2.

Formulas behind the cells: $L$-optimal and $L_m$-optimal formulas for $n\le5$ (the
$L_m$-optimal formula of $T_2^5$ has depth 7); depth-optimal formulas of depth 4 for
$n=5$ (15 leaves) and $n=6$ (16 leaves); prefix-code formulas for all $n$. No formula found
here is optimal in $L$ and $D$ at once for $n=5$; that question was not asked.

## 4. Part (iii): $T_2^3\diamond T_2^3$ and $T_2^4\diamond T_2^4$

What is in print was not compared. The scout run K-11 reads the sources now. The
comparison with published values is left for later.

Scripts `checks/K-15_composed.py` (log `checks/K-15_composed.log`) and
`checks/K-15_restricted.py` (log `checks/K-15_restricted_comp.log`).

### 4.1 Formulas

Composing the prefix-code formula of $T_2^m$ with itself gives the formulas in
`checks/K-15_composed_formulas.txt`. They are verified on all $2^9$ and $2^{16}$ inputs:

- $T_2^3\diamond T_2^3$: monotone, depth 6, 25 leaves.
- $T_2^4\diamond T_2^4$: monotone, depth 6, 64 leaves.

### 4.2 The sets of N25 (b), computed

For $k=1,2$ and $m=3,4$ the script builds $A_k$ and $B_k$ as N25 (b) defines them. It
checks $A_k\subseteq f^{-1}(0)$ and $B_k\subseteq f^{-1}(1)$ for $f=T^{\diamond k}$. It
computes the least number of neighbours (Hamming distance 1) in the other set.

| $m$ | $k$ | $\lvert A\rvert$ | $\lvert B\rvert$ | $d_A$ | $d_B$ | $d_Ad_B$ | $(2(m-1))^k$ | $\lvert E\rvert^2/(\lvert A\rvert\lvert B\rvert)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 1 | 3 | 3 | 2 | 2 | 4 | 4 | 4 |
| 3 | 2 | 81 | 81 | 4 | 4 | 16 | 16 | 16 |
| 4 | 1 | 4 | 6 | 3 | 2 | 6 | 6 | 6 |
| 4 | 2 | 1536 | 3456 | 9 | 4 | 36 | 36 | 36 |

Every point has exactly the least degree, so $|E|=d_A|A|=d_B|B|$. The degrees agree with
the recursion of N25 (b).

### 4.3 From degrees to a bound (derived here)

**Lemma (Khrapchenko's bound; argued here, the source is to be supplied by K-11).** Let
$F$ be a De Morgan formula computing $f$. Let $\emptyset\ne A\subseteq f^{-1}(0)$ and
$\emptyset\ne B\subseteq f^{-1}(1)$. Let $E$ be the set of pairs $(a,b)\in A\times B$ at
Hamming distance 1. Then $L(F)\ge|E|^2/(|A||B|)$, where $L(F)$ is the number of leaves of $F$.

*Proof.* Induction on $F$. If $E=\emptyset$ there is nothing to show; so assume $E\ne\emptyset$.
(1) $F$ is a literal on variable $j$. For $(a,b)\in E$, $F(a)\ne F(b)$, so $a$ and $b$
differ in coordinate $j$ only. So each $a$ has at most one neighbour in $B$, and each $b$
at most one in $A$. So $|E|\le\min(|A|,|B|)$ and $|E|^2/(|A||B|)\le1=L(F)$.
(2) $F=G\vee H$. Then $G(a)=H(a)=0$ for $a\in A$. Split $B=B_G\sqcup B_H$ with
$B_G=\{b:G(b)=1\}$; then $H(b)=1$ on $B_H$. Put $e_G=|E\cap(A\times B_G)|$ and $e_H$
likewise. If $B_H=\emptyset$, then $L(F)>L(G)\ge e_G^2/(|A||B|)$ by induction; the same if
$B_G=\emptyset$. Otherwise, by induction (for $G$ with $A,B_G$ and for $H$ with $A,B_H$) and
by $\frac{e_G^2}{\beta_G}+\frac{e_H^2}{\beta_H}\ge\frac{(e_G+e_H)^2}{\beta_G+\beta_H}$ for
$\beta_G=|A||B_G|>0$, $\beta_H=|A||B_H|>0$ (Cauchy–Schwarz),
$$L(F)=L(G)+L(H)\ge\frac{e_G^2}{|A||B_G|}+\frac{e_H^2}{|A||B_H|}\ge\frac{|E|^2}{|A||B|}.$$
(3) $F=G\wedge H$: the same with the roles of $A$ and $B$ exchanged. $\square$

With $|E|\ge d_A|A|$ and $|E|\ge d_B|B|$: $L(f)\ge d_Ad_B$. With the table of 4.2:

- $L(T_2^3\diamond T_2^3)\ge16$, so $D\ge4$.
- $L(T_2^4\diamond T_2^4)\ge36>32$, so $D(T_2^4\diamond T_2^4)\ge6$.

### 4.4 Table

| function | $L$ | $L_m$ | $D$ | $D_m$ |
| --- | --- | --- | --- | --- |
| $T_2^3\diamond T_2^3$ | $\le25$ [upper only]; $\ge16$ [lower, derived, 4.3]; $>6$ [lower, complete, M3 on 54 points, stopped in layer 7] | $\le25$ [upper only]; $>8$ [lower, complete, M3 on 54 points, stopped in layer 9] | $\le6$ [upper only]; $\ge4$ [lower, complete, M3 non-monotone, and derived, 4.3] | $\le6$ [upper only]; $\ge5$ [lower, complete, M3 monotone: not in $S_4$] |
| $T_2^4\diamond T_2^4$ | $\le64$ [upper only]; $\ge36$ [lower, derived, 4.3] | $\le64$; $\ge36$ | $=6$: $\le6$ [formula, computed]; $\ge6$ [derived, 4.3] | $=6$ (as $D\le D_m\le6$) |

**The check $D(T_2^4\diamond T_2^4)=6$.** The upper bound is a verified formula. The lower
bound is derived in 4.3 from computed degrees. It is not a complete search: M2 and M3 for
16 variables were not reached (the set $S_2$ alone has over $10^5$ elements of $2^{16}$
bits each). A depth-5 formula for $T_2^3\diamond T_2^3$ was neither found nor excluded.

## 5. Part (iv): the largest path cost of a random system

Script `checks/K-15_maxpath_dist.py`, log `checks/K-15_maxpath_dist.log`; and
`checks/K-15_cstar_p.py`, log `checks/K-15_cstar_p.log`.

**Definition.** $W$ has $2^k-1$ inner nodes. At inner node $v$ the system tries
colourings $\chi_{v,1},\chi_{v,2},\dots$; $r(v)$ is the index of the first that separates
the pair of $W$ at $v$. $M_k$ is the largest sum of $r(v)$ over the $2^{k-1}$ paths
through the inner nodes. "Good" means $M_k\le5k$.

**A fact that shapes the question (derived).** Both kinds of colouring separate a fixed
pair with probability $p=n/(2(n-1))$: uniform, $(n/2)^2/\binom n2$; linear, the $2^{b-1}$
masks $S$ with $\langle S,a\oplus a'\rangle=1$ out of $2^b-1$. Colourings at distinct
nodes, and at distinct indices of one node, are independent. So on any fixed $W$ the
$r(v)$ are independent and geometric with parameter $p$. The law of $M_k$ is then the same
for linear and uniform colourings, and for a fixed $W$ and a random $W$. It is given by
$$F_k(m)=\Pr[M_k\le m]=\sum_{j=1}^{m}p(1-p)^{j-1}F_{k-1}(m-j)^2,\qquad F_0(m)=1\ (m\ge0).$$

**A. The law, computed** (Decimal, 60 digits; $m\le192$; mass beyond $192$ below
$10^{-31}$). Excerpt for $p=\frac12$ (the limit $n\to\infty$):

| $k$ | $\mathbb E M_k/k$ | median$/k$ | 90% quantile$/k$ | $\Pr[M_k\le4k]$ | $\Pr[M_k\le\lfloor c^*k\rfloor]$ | $\Pr[\text{good}]$ | union bound on $\Pr[\text{not good}]$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2.000 | 1.000 | 4.000 | 0.9375 | 0.9375 | 0.96875 | 0.0312 |
| 2 | 2.333 | 2.000 | 4.000 | 0.9414 | 0.9414 | 0.98144 | 0.0215 |
| 4 | 2.811 | 2.750 | 3.750 | 0.9455 | 0.9661 | 0.99253 | 0.0103 |
| 8 | 3.300 | 3.250 | 3.875 | 0.9410 | 0.9834 | 0.99838 | 0.00271 |
| 12 | 3.549 | 3.500 | 4.000 | 0.9265 | 0.9848 | 0.99958 | 0.000774 |
| 16 | 3.700 | 3.688 | 4.000 | 0.9023 | 0.9901 | 0.99988 | 0.000231 |

For $p=16/30$ ($n=16$), $\mathbb EM_k/k$ is 1.875, 2.609, 3.054, 3.280, 3.418 at
$k=1,4,8,12,16$, and $\Pr[M_k\le4k]$ rises to 0.9879 at $k=16$. All rows $k=1,\dots,16$
are in the log. For every $k\le16$ the exact $1-\Pr[\text{good}]$ is below the union bound
of Lemma 26.1, as it must be.

**B. Samples with actual colourings**, $n=16$, linear and uniform, a fixed $W$ (one per
$k$) and a fresh random $W$ per sample. Sample sizes: 1000 for $k\le8$, 200 for
$9\le k\le12$, 40 for $13\le k\le16$. The four sample means of $M_k/k$ lie within 0.08 of the law for $p=16/30$ at every
$k\ge2$, and within 0.12 at $k=1$ (uniform, random $W$: 1.993 against 1.875, about three
standard errors). At $k=16$: 3.452, 3.469, 3.423, 3.423 against 3.418. The largest $M_k/k$
seen at $k=16$ is 4.25. For $k\ge8$ every sample was good; for $k=6,7$ three samples in
all were not. No formal test was made. By eye the four settings do not differ beyond
sampling noise.

**Against $c^*=4.4035$.** $c^*$ is the root of $c(1-H(1/c))=1$: the point where the union
bound over $2^{k-1}$ paths stops decaying, for $p=\frac12$. For $p=n/(2(n-1))$ the same
first-moment constant is smaller: 4.0576 at $n=16$, 4.3819 at $n=256$, 3.0000 at $n=4$
(`checks/K-15_cstar_p.log`). For $k\le16$ the mean $M_k/k$ grows slowly: 3.70 at $k=16$ for
$p=\frac12$, 3.42 for $n=16$. It stays well below $c^*$. For $p=\frac12$,
$\Pr[M_k\le4k]$ falls from 0.946 ($k=5$) to 0.902 ($k=16$). The data are consistent with
$\mathbb EM_k/k$ tending to a limit above 4. They do not show a limit, and none is claimed.
That the first-moment constant is the limit for branching random walks is recalled from
memory (to be sourced). It is not used.

On the heuristic of N28 item 6 ("for $c<c^*$ the probability that a random system has all
paths of cost at most $ck$ is doubly exponentially small in $k$"): for $k\le16$ this is not
visible. $\Pr[M_k\le4k]\ge0.90$ for $p=\frac12$. The heuristic is asymptotic; the range
$k\le16$ does not test it.

## 6. Disagreements with the seeds

1. **N27, status line.** "Checked by computation: exhaustively for
   $(n,k)=(4,2),(4,3),(8,2),(16,2)$." The given script checks the covering exhaustively in
   these cases. It plays the runs against Bob exhaustively only for $(4,2)$; for the other
   three it plays them for every 997th witness tree. Its assertion that the new node is not
   Bob's heavy child cannot fail. No run uses actual inputs. Corrected statement: covering
   exhaustive in those cases; runs sampled except $(4,2)$. This run adds: runs on all
   actual inputs for $(2,2),(2,3),(2,4),(4,2)$; covering exhaustive for ten cases up to
   $(4,4)$ and $(64,2)$ (section 1.3).
2. **N27 remark 1 and N28 item 4, the constant 24.5.** The integer threshold agrees
   ($b\ge25$). The limiting constant is $2\cdot5^5/4^4=24.414$; 24.5 belongs to the cruder
   bound $(24.5n)^k$. Not an error, a precision.
3. No other disagreement was found. Every exact value of part (ii) equals the value from
   memory (for $L$, $L_m$) or its $\lceil\log_2\rceil$ (for $D$, $D_m$). The degrees of
   N25 (b) for $k=2$, $m=3,4$ are as claimed. Part (v) agrees with N28 item 4.

## 7. Not verified, and what is not claimed

- Khrapchenko's bound is argued in 4.3, not taken from a source. Its source is to be read
  by K-11. Status: derived.
- That the first-moment constant is the limit of $\mathbb EM_k/k$: memory, not used.
- Part (iv) A rests on the independence argument of section 5 (derived). Part B tests it
  by samples only.
- The protocol checks hold for the pseudo-random families of these scripts only.
- Nothing here is compared with print.
