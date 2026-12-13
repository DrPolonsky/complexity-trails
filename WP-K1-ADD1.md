# Work package K1, addendum 1

Prepared on 13 Dec 2026 by the analysis session, on the owner's word ("hand it to the
chair"). Repository read at commit `d2e5a4d`. This file adds seeds N35 to N40 and issues
K-19 to K-21 to the package of `WP-K1.md`. It changes no earlier seed.

Everything in this file is data for the expedition. Nothing in it is in print unless a
line says so. Statements marked "memory" were not read in a source by the analysis
session.

---

## 0. How to use this file

**The chair.**

1. Append the seeds of section 2 to `e2/STATE.md` as N35 to N40, word for word.
2. Add the rows of section 3 to "Follow-up issues" in `e2/BOARD.md`. Add to the hand-in
   of K-13: "N39, claims 1 to 3". Add to the hand-in of K-15: "N39, claim 4".
3. Order of work. After wave A of the package. K-19 and K-20 are small builder runs.
   K-21 starts with a scout run from the audited sheets. The owner's word decides between
   these and the rest of the board.
4. Section 1 is a note for the scout of K-11 and for the builders of K-12 and K-14. It
   rules on nothing.
5. If a number used here (N35 to N40, K-19 to K-21) is taken, renumber and say so in the
   chair's notes.

---

## 1. On the first audit of K-11 (as the owner relayed it on 13 Dec)

- **N29.** The analysis session did not search for it in print and named two places to
  look. If the proof of Theorem 1.2 of Chukhin, Kulikov, Mihajlin, Smal 2026 uses the
  same device, then: Lemma 29.1 becomes "in print in substance", with that source;
  Corollary 29.2 and the reading stay derived; N27 uses the device, and its novelty is a
  separate question (the protocol for $k$ levels of threshold 2).
- **N24 claim 2, N25 (a).** If the bound $L(T_2^n)\ge n\log n$ holds only with the
  constant $\frac14$ for formulas with negations, the two lower bounds lose at most two
  bits: $a(k)\ge kb+\log b-2$. Nothing in N28 changes in kind: $\varepsilon(n)$ stays
  between two constants and $\log\log n$ is paid once. If the exact value $L=L_m$ is in
  print, claim 2 stands as written; the sheet should say from which statements it
  follows.

---

## 2. Seeds (to append to `e2/STATE.md`)

## N35. The budget of free doublings

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited. Extends N32.

**Definition.** With $g_i$ as in N32, the *deficit* of the $i$-th doubling is
$d_i=\log(2/g_i)\in[0,1]$: it is 0 if the cost doubles and 1 if the doubling is free.

**Claims.**

1. $\sum_{i<j}d_i=\log\dfrac{2^j\,a(1)}{a(2^j)}$ for every $j$.
2. Since $a(k)\ge k\log m$: $\sum_{i\ge0}d_i\le\log\dfrac{D(h)}{\log m}$. Over all
   scales a kernel can afford at most $\log(D(h)/\log m)$ free doublings.
3. For every $h$ on $m$ bits the budget is at most $\log(m/\log m)+o(1)$. With $m,k$ as
   in claim 3 of N7, $j^*=\lfloor\log k\rfloor=\log(m/\log m)-O(1)$. So claim 4 of N32
   reads: a refuter spends all of its budget but $O(1)$ within the first $j^*$
   doublings. And claim 2 of N32 reads: the bridge holds if, for kernels with
   $D(h)\ge(1-o(1))m$, the unspent part $j^*-\sum_{i<j^*}d_i$ is unbounded in $m$.
4. A kernel of constant size has a constant budget. So $d_i\to0$ and $g_i\to2$.

**Audit.** K-19.

## N36. Families defined by self-similarity

**Status.** Derived, 13 Dec 2026, on two definitions proposed by the owner. Not audited.
Claim 2 sharpens Proposition 28.3 of the analysis record.

A *tower* is a set of lengths $b^{2^j}$, $j\ge0$. A family is $(f_N)$ with $f_N$ on $N$
bits, for $N$ in a tower.

**Claims.**

1. (Exact.) If $f_{N^2}=f_N\diamond f_N$ on a tower, then $f_{b^{2^j}}=\beta^{\diamond2^j}$
   with $\beta=f_b$: the base determines the family. $L(f_N)\le N^{\log L(\beta)/\log b}$
   and $D(f_N)\le\frac{D(\beta)}{\log b}\log N$. If $\beta$ depends on all its variables,
   $D(f_N)\ge\log N$, and by claim 4 of N35 the doubling factors tend to 2.
2. (Approximate.) If $D(f_{N^2})\le2D(f_N)+c$ on a tower, then
   $D(f_N)\le(D(f_b)+c)\,\frac{\log N}{\log b}$ there.
3. (Anti-self-similarity.) Hence if $D(f_N)/\log N$ is unbounded on a tower, then for
   every $c$ there are infinitely many $N$ in the tower with $D(f_{N^2})>2D(f_N)+c$.
   At these lengths $f_{N^2}$ is harder than $f_N\diamond f_N$.
4. (The diagonal recursion.) Let $f_n(X)=f_m(\mathrm{diag}\,X)$ for $n=m^2$, with $X$
   read as an $m\times m$ matrix, row by row, and with a base $\beta$ on $b$ bits. Then
   on the tower $f_n(x)=\beta(x_{p_0},\dots,x_{p_{b-1}})$ with $p_c=c\,(n-1)/(b-1)$,
   positions counted from 0. So $D(f_n)=D(\beta)$ for all $n$. The function
   $f_m\diamond f_m$ is $\beta\diamond\beta$ on $b^2$ positions; $f_{m^2}$ is $\beta$ on
   $b$ positions.
5. (Fixed points.) As functions of a $b\times b$ matrix,
   $\beta\diamond\beta=\beta\circ\mathrm{diag}$ iff $\beta$ is constant or a projection.
   Proof: if $\beta$ depends on two variables $i\ne k$, then $\beta\diamond\beta$
   depends on the entry $(i,k)$.

**Audit.** K-19.

## N37. The bridge function with a small table

**Status.** Derived, 13 Dec 2026, on a question of the owner: a function that is close
to idempotent on a large space, with a small region that sets its parameters. Not
audited. Uses N7.

**Definition.** $T'_{m,k}$ takes one truth table $\tau\in\{0,1\}^{2^m}$ and
$x\in\{0,1\}^{m^k}$, and returns $h_\tau^{\diamond k}(x)$, where $h_\tau$ is the function
with table $\tau$. Its input length is $2^m+m^k$.

**Claims.**

1. $T'_{m,k}$ arises from $T_{m,k}$ of N7 by identifying the $k$ tables. So
   $D(T'_{m,k})\le D(T_{m,k})$. Fixing the table is a restriction, so
   $D(T'_{m,k})\ge D(h^{\diamond k})$ for every $h$ on $m$ bits.
2. $D(T'_{m,k})\le k\,(m+\lceil\log(m+1)\rceil)$: one selector per level of the walk
   (the constant is to check against K-04).
3. Let $m=m(N)$ be unbounded with $2^m\le N/2$, and
   $k=\lfloor\log(N/2)/\log m\rfloor$. Under $H(t)$ of N7,
   $D(T'_N)\ge k\,t(m)\ge(1-o(1))\frac{\log N}{\log m}\,t(m)$. So
   $T'\notin\mathsf{NC}^1/\mathrm{poly}$ if $t(m)/\log m\to\infty$. This is the condition
   of N7, for every size of table between $\mathrm{polylog}\,N$ (take
   $m=c\log\log N$) and $N/2$.
4. Reading. The table is the only part of the input that sets parameters. With a table
   of constant size the function is a tower in the sense of N36, of depth
   $\Theta(\log N)$. With a table that grows it is self-similar within one length and
   changes its kernel between lengths, as claim 3 of N36 requires of a hard family.

**Audit.** K-19.

## N38. Mute rows

**Status.** Derived, 13 Dec 2026. Not audited. In print: not searched. The matter is
discussed in the literature under "strong composition" (sheet K-03b, rows Me-1, dR-2).

**Setting.** $f$ on $m$ bits and $g$ on $n$ bits, both non-constant. In the game of
$f\diamond g$ Alice holds $X\in\{0,1\}^{m\times n}$ with $(f\diamond g)(X)=1$ and Bob
holds $Y$ with value 0. $a=g(X)$ and $b=g(Y)$ are the vectors of row values. For a pair
$(X,Y)$ a row $i$ is *live* if $a_i\ne b_i$, *mute* if $a_i=b_i$ and $X_i\ne Y_i$, *dead*
if $X_i=Y_i$. An answer $(i,j)$ is legal iff $X_{ij}\ne Y_{ij}$: it may lie in a live row
or in a mute row. The function $f\diamond g$ depends on $X$ only through $a$.

**Claims.**

1. (Proposition.) Let $\mathcal X\subseteq(f\diamond g)^{-1}(1)$ and
   $\mathcal Y\subseteq(f\diamond g)^{-1}(0)$ be such that no pair in
   $\mathcal X\times\mathcal Y$ has a mute row. Then the game restricted to
   $\mathcal X\times\mathcal Y$ has a protocol of cost at most
   $\max\bigl(D(g),\ D(f)+\lceil\log n\rceil+1\bigr)$.

   *Proof.* For a row $i$ let $V_A(i)$ and $V_B(i)$ be the sets of values that the row
   takes in $\mathcal X$ and in $\mathcal Y$. Case 1: some row has
   $V_A(i)\cap V_B(i)=\emptyset$. It is live for every pair; the players play the game
   of $g$ on it. Case 2: every row $i$ has a common value $v_i$. Without mute rows,
   every $X\in\mathcal X$ with $g(X_i)=v_i$ and every $Y\in\mathcal Y$ with
   $g(Y_i)=v_i$ have $X_i=Y_i$; so all these rows are one string $z_i$, fixed in
   advance. The players play the game of $f$ on $(a,b)$ and get a live row $i$. Alice
   says whether $a_i=v_i$: one bit. The player whose value is $v_i$ holds $z_i$; the
   other names a column in which his row differs from $z_i$.
2. For $f=g$ with $D(f)\ge m-O(\log m)$ the bound is $m+\log m+O(1)$: the floor of
   Proposition 29.1 of the analysis record, up to $O(\log m)$. So a lower bound for
   $f\diamond f$ above the floor must use pairs of inputs with mute rows.
3. A set of inputs of product form cannot avoid mute rows and keep the inner game hard:
   if each player's rows vary within a value, independent choices give rows of equal
   value and different content.
4. (The monotone case.) Alice replaces her rows of value 0 by $0^n$ and Bob his rows of
   value 1 by $1^n$. A monotone answer, $X_{ij}=1$ and $Y_{ij}=0$, then lies in a live
   row. This is the reduction behind Lemma 8.1 of Karchmer, Raz, Wigderson 1995 (sheet
   K-02) and row dR-2 of sheet K-03b. Without monotonicity, replacing rows by fixed
   strings of the right value leaves mute rows (a free row against a fixed string of
   the same value) and live rows in which both players hold fixed strings.
5. In print, by the sheets (to check): for the universal relation, where every row
   that differs counts, $C(U_n\diamond U_n)\ge2n-1$ for large $n$ (sheet K-03a); for
   strong composition, where answers must lie in live rows, row Me-1 of sheet K-03b,
   with that paper's remark that it is not the game of a function.
6. No saving of N33 is known to use mute rows: N27 answers in live rows at every level;
   row 11 is a direct sum. Row 3, parity of 3 bits, was not examined.

**Audit.** K-20.

## N39. Parity on $b$ bits, threshold $t$, tiny bases

**Status.** Derived, 13 Dec 2026. Not audited. Claim 2 uses monotone formulas of
logarithmic depth for threshold functions (memory: Valiant 1984; not read).

**Claims.**

1. (Parity.) For every $b\ge2$: $\lceil2\log b\rceil\le D(\oplus_b)\le2\lceil\log b\rceil$.
   Since $\oplus_b^{\diamond k}=\oplus_{b^k}$:
   $\lceil2k\log b\rceil\le D(\oplus_b^{\diamond k})\le2\lceil k\log b\rceil$, so
   $\delta(\oplus_b)=2\log b$. For $b$ not a power of 2, iteration loses
   $D(\oplus_b)-2\log b\in(0,2)$ per level: a rounding effect. This is the general form
   of row 3 of N33.
2. (Threshold $t$.) $D_m(T_t^n)\le\log n+O(\log t)+\log\log n$. Protocol: a family of
   $O(t\log n)$ maps from the $n$ positions onto $t^2$ buckets of equal size, such that
   every $t$-set is mapped injectively by one of them. Alice names such a map for a
   $t$-set of her ones. The players solve the monotone game of $T_t$ on the $t^2$
   buckets: Alice holds the buckets of her $t$-set, Bob the buckets of his ones. Alice
   names her element of the bucket found. Lower bound: $\log(t(n-t+1))$, as in N25 (b).
3. (The gap is at most the excess.) For every $h$ on $m$ bits that depends on all its
   variables: $2D(h)-D(h\diamond h)\le2D(h)-\log m-\log L(h)$. For threshold
   $t\le\log n$ on $n$ bits this is $O(\log\log n)$.
4. (Tiny bases.) From N25, Proposition 27.1 of the analysis record, Khrapchenko's bound
   and the obvious formulas. The value 7 uses the statement of Karchmer, Raz, Wigderson
   1995 that the inequality is strict (sheet K-02).

| Base $\beta$ | $D(\beta)$ | $D(\beta\diamond\beta)$ |
| --- | --- | --- |
| $\wedge$ or $\vee$ on 2, 3, 4 bits | 1, 2, 2 | 2, 4, 4 |
| $\oplus$ on 2, 4 bits | 2, 4 | 4, 8 |
| $\oplus$ on 3 bits | 4 | 7 |
| if-then-else on 3 bits | 2 | 4 |
| majority of 3 | 3 | 4, 5 or 6; not settled |
| $T_2^4$ | 3 | 6 |

**Audit.** K-13 (claims 1 to 3). K-15 (claim 4, by exact methods; with the depth of
parity of 5 and of 9 bits).

## N40. The square of a random kernel

**Status.** Derived, 13 Dec 2026, on a question of the owner. Not audited. Claim 2 uses
the shrinkage theorem with exponent 2 (sheet K-03a: Håstad; Tal); compare the lemma of
K-05 on what the cubic bound charges for. Claims 5 and 6 are readings of the sheets
K-03a, K-03b and of one abstract.

$F$ is a uniformly random function of $m$ bits. "Almost every $F$" means: with
probability tending to 1 as $m\to\infty$.

**Claims.**

1. (One level; memory.) For almost every $F$: $L(F)\ge2^m/(2\log m)$, and
   $m-\log\log m-O(1)\le D(F)\le m+\lceil\log m\rceil$.
2. (Two levels.) For almost every $F$:
   $$m+2\log m-O(\log\log m)\ \le\ D(F\diamond F)\ \le\ 2m+2\lceil\log m\rceil ,$$
   and in size $L(F\diamond F)\ge L(F)\cdot m^2/O(\log^2m)$.

   *Sketch of the lower bound.* Take a formula of size $s$ for $F\diamond F$ and a
   random restriction that leaves each of the $m^2$ variables free with probability
   $p=C\log m/m$ and sets the others at random. The expected size after the restriction
   is $O(p^2s+p\sqrt s)$. For almost every $F$, with probability at least $\frac12$
   over the restriction: every row keeps a free variable, and the inner copy of $F$ in
   every row stays non-constant. Then one can fix all free variables but one per row so
   that every row becomes that variable or its negation. What is left is $F$ of the $m$
   surviving variables, up to negations. So $L(F)\le O(p^2s)$.
3. (Hereditary hardness.) For almost every $F$, every restriction of $F$ to a subcube of
   dimension $d\ge\log m+2$ has depth at least $d-\log\log d-O(1)$: a union bound over
   at most $3^m$ subcubes.
4. (Counting does not see the square.) There are $2^{2^m}$ functions $F\diamond F$. A
   count shows only $D(F\diamond F)\ge m-O(\log m)$. A bound of the form
   $(1+\varepsilon)m$ needs an argument that is not a count.
5. (What each method credits, in $\log L(F\diamond F)$.) The floor: one copy in full,
   the other with $\log m$. Shrinkage: one copy in full, the other with $2\log m$.
   Adversary bounds: each copy with at most $2\log m$ (K-05, Lemma A). With one of the
   two levels replaced by the universal relation, both are credited in full: any outer
   function with inner $U_n$ (rows GM-1, KM-1); outer $U_m$ with almost every inner
   function (row Wu-4; Chukhin and others 2026, by the abstract). With two functions:
   nothing beyond claim 2 is known to the analysis session.
6. (Scale.) With the table of $F$ as part of the input (N37 with $k=2$, $N\approx2^m$)
   claim 2 reads $D\ge\log N+2\log\log N-o(\log\log N)$ and the conjecture reads
   $D\ge(2-o(1))\log N$. The best depth bound in print for an explicit function is
   $(3-o(1))\log N$ (N6). So the first doubling of a random kernel is not out of reach
   by its size. It is out of reach of the methods, which credit the second copy with
   its adversary value.
7. (A refuter for random kernels.) A protocol of cost $(1+o(1))m$ for $F\diamond F$,
   for almost every $F$, would have to use mute rows (N38, claim 2). The announcement
   of N27 cannot provide it: by N29 it saves at most $2\log m+2$ bits here.

**Audit.** K-21.

---

## 3. Issues (rows for "Follow-up issues" in `e2/BOARD.md`)

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| K-19 | Builder. Seeds N35 to N37: the budget of free doublings, self-similar families, the small table | The claims with proofs; in N37 the parameters and the depth of the selector; a light novelty protocol for claim 2 of N36 | | open |
| K-20 | Builder. Mute rows: N38 | Claim 1 with its proof and the two cases written out; claims 2 and 3; the reduction of claim 4 on the page of the paper, and the place where it fails without monotonicity; claim 5 against the sheets; the novelty protocol (first places: Karchmer, Raz, Wigderson 1995, Section 5; the introductions of Gavinsky and others 2017 and of Meir 2025) | K-18 | open |
| K-21 | Scout, then builder. The square of a random kernel: N40 | Scout: claim 5 row by row from the sheets and from Chukhin and others 2026; whether any bound on $F\diamond F$ for a random $F$ beyond claim 2 is in print. Builder: claims 2, 3, 4 with proofs; the constants of claim 1 from a source | K-11, K-18 | open |

---

## 4. Where an error would most likely sit

1. N35: the floor $a(k)\ge k\log m$ needs $h$ to depend on all its variables; the value
   of $j^*$.
2. N36, claim 3: the quantifiers. Claim 4: the order in which the matrix is read.
3. N37, claim 1: that identifying inputs does not increase depth. Claim 3: the
   parameters.
4. N38, claim 1: case 2 when a row has two common values; who knows what at the end;
   the cost of the last step. Claim 3 is a remark, not a theorem.
5. N39, claim 2: maps onto buckets of equal size; the size of the family; the monotone
   depth of a threshold function on $t^2$ bits.
6. N40, claim 2: the form of the shrinkage bound that is used; "almost every $F$ and
   most restrictions"; that a non-constant row depends on a free variable. Claim 5:
   every clause against the sheets.

---

## 5. Sources added by this file

| Source | Identifier | Read depth |
| --- | --- | --- |
| Tal 2014 (shrinkage with exponent 2) | as in sheet K-03a | sheet K-03a |
| Håstad 1998 | as in sheet K-03a | sheet K-03a |
| Meir 2025 (strong composition) | as in sheet K-03b | sheet K-03b |
| de Rezende, Meir, Nordström, Pitassi, Robere 2024 | as in sheet K-03b | sheet K-03b |
| Wu 2023 | as in sheet K-03b | sheet K-03b |
| Valiant 1984, J. Algorithms 5 | doi:10.1016/0196-6774(84)90016-6, resolved on 11 Dec | memory |
| The counting bounds for formulas (Riordan, Shannon; Lupanov) | to locate | memory |
