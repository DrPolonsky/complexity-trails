# Round 3, refuter line: annex (proofs only)

Annex to `notes/k/game/G3-refuter.md` (`RULES.md`, section 10). The statements are in
the sheet. Everything here is **derived** (not audited). Checks:
`checks/G3-refuter_checks.py` and its log (computed). Arena GA-1 and the hard family
$\mathcal H$ are as in `G2-excluder.md`, part 0. $F=f\diamond g$.

## 1. Khrapchenko's measure on the hard family

**Lemma 1.1.** Let $f$ on $m$ bits and $g$ on $n$ bits be non-constant. Let
$A'\subseteq F^{-1}(1)$ and $B'\subseteq F^{-1}(0)$ be nonempty, and let $E$ be the set
of pairs $(X,Y)\in A'\times B'$ that differ in exactly one entry. Then (i)
$E\subseteq\mathcal H$. (ii) Every protocol, of any arena, that is legal on the pairs of
$E$ has at least $|E|^2/(|A'||B'|)$ leaves, so depth at least
$\lceil\log_2(|E|^2/(|A'||B'|))\rceil$.

*Proof.* (i) Let $X,Y$ differ only in entry $(i,j)$. Every row other than $i$ is equal on
both sides. Row $i$ has $g(X_i)\ne g(Y_i)$: otherwise $a=b$ and $F(X)=F(Y)$. So no row
is mute. (ii) The pairs of $A'\times B'$ that reach a leaf $\ell$ form a rectangle
$A_\ell\times B_\ell$. These rectangles partition $A'\times B'$. The answer $(i,j)$ of
$\ell$ is legal on every pair of $E$ in the rectangle, so each such pair is
$(X,X\oplus e_{ij})$. Hence each $X\in A_\ell$ lies in at most one such pair, and so
does each $Y\in B_\ell$: $e_\ell\le\min(|A_\ell|,|B_\ell|)\le\sqrt{|A_\ell||B_\ell|}$. By
Cauchy-Schwarz,
$|E|=\sum_\ell e_\ell\le\sqrt{\#\text{leaves}\cdot\sum_\ell|A_\ell||B_\ell|}=\sqrt{\#\text{leaves}\cdot|A'||B'|}$.
$\square$ This is the counting of Khrapchenko's bound (quoted from memory in the audited
sheet K-15, 4.3); the proof above does not use the quotation.

**Product sets for $f=\oplus_2$.** Take $U_1,V_1\subseteq g^{-1}(1)$ and
$U_0,V_0\subseteq g^{-1}(0)$. Put $A'=U_1\times V_0\cup U_0\times V_1$ and
$B'=U_0\times V_0\cup U_1\times V_1$, with row 0 first. Let $e_U$ be the number of
edges of the $n$-cube between $U_1$ and $U_0$; $e_V$ is the same for $V_1$ and $V_0$.
A point $(u,v)\in U_1\times V_0$ has $d_{U_0}(u)$ neighbours in $B'$ by a change in
row 0 and $d_{V_1}(v)$ by a change in row 1. So
$|E|=e_U(|V_0|+|V_1|)+e_V(|U_0|+|U_1|)$, $|A'|=|U_1||V_0|+|U_0||V_1|$ and
$|B'|=|U_0||V_0|+|U_1||V_1|$.

**The four orbits decided** (orbits of `notes/k/K-35b-separated-messages-small-cases.md`,
4.3, at $(m,n)=(2,3)$ with $f=\oplus_2$; rows written $x_0x_1x_2$; $V_c=U_c$ in each).

| orbit | $g$ | $U_1$ | $U_0$ | $e_U$ | $\lvert E\rvert^2/(\lvert A'\rvert\lvert B'\rvert)$ | depth $\ge$ | $D(f)+D(g)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 48 | 6 | 010, 100 | 000, 011, 101, 110 | 6 | $72^2/(16\cdot20)=16.2$ | 5 | 5 |
| 54 | 25 | 000, 110 | 010, 100, 111 | 5 | $50^2/(12\cdot13)=16.03$ | 5 | 5 |
| 56 | 30 | 001, 010, 100 | 000, 011, 101 | 7 | $84^2/(18\cdot18)=21.78$ | 5 | 5 |
| 58 | 105 | 000, 011, 101, 110 | 001, 010, 100, 111 | 12 | $192^2/(32\cdot32)=36$ | 6 | 6 |

Each count was rechecked by enumerating $A'$, $B'$ and $E$, with $F$ and membership in
$\mathcal H$ tested pair by pair (log, part A). The composed protocol costs
$D(f)+D(g)$ (`G2-excluder.md`, part 0, derived). So in these four orbits
$c_{\mathcal H}=c_{\rm all}=D(f)+D(g)$, by Lemma 1.1 with
$c_{\mathcal H}\le c_{\rm all}$. For orbits 51, 52 and 53 the best product sets reach
$26.46$, $16$ and $9.6$ against the needed $32$, $16$ and $16$ (strict). A local search
over arbitrary $A',B'$ did not improve them. Lemma 1.1 does not decide them.

## 2. Item R3-1

**(a) Two levels, arena GA-2.** $f=\wedge_m$, $g=\wedge_n$. Alice's only input is the
all-ones matrix, so only Bob speaks. Order the cells by rows: $c(i,j)=(i-1)n+j$. Bob's
target is $T(Y)=c(i^*,j^*)$, with $i^*=\min\{i:b_i=0\}$ and
$j^*=\min\{j:Y_{i^*j}=0\}$. Binary search: both players keep an interval $[L,R]\ni T$,
known from the transcript, at first $[1,mn]$. While $L<R$, put $p=\lfloor(L+R)/2\rfloor$,
$p=c(i_p,j_p)$; Bob sends $[T\le p]$. This bit is $[i^*<i_p]$ if $i^*\ne i_p$, and
$[j^*\le j_p]$ if $i^*=i_p$. So it is a function of $b$ and the row $Y_{i_p}$, and
$i_p$ is fixed by the transcript: a message of GA-2. After $\lceil\log_2(mn)\rceil$ bits
$L=R=T$, and the answer is $T$: $Y_T=0\ne1=X_T$. It is legal on every pair. For
$\vee_m\diamond\vee_n$, exchange the roles (Bob's only input is all zeros; Alice
searches for her least row with a 1).

**(b) $k$ levels.** $h=\wedge_b$, $T_k$ the tree of $h^{\diamond k}$; its leaves are
ordered lexicographically by their paths $(p_1,\dots,p_k)\in[b]^k$. For a node $v$,
$z_v$ is the vector of its children's values on Bob's input. Bob's target is the path
$t$ with $t_1$ the first child of the root of value 0, $t_2$ the first child of
$t_1$ of value 0, and so on. Every node on it has value 0, because $h=\wedge$; the leaf
is a 0 of Bob's input. Binary search on the leaf index. The bit $[t\le p]$ is computed
by walking down the path of $p$. At its node $v$ of depth $l-1$: if the first 0 of
$z_v$ is before $p_l$, the answer is 1; if after, 0; if equal, go on. At the end, 1.
Below the first difference the target and $p$ part ways, so only the $z_v$ of the nodes
on $p$'s path are read. The path of $p$ is fixed by the transcript. Cost
$\lceil\log_2b^k\rceil=\lceil k\log_2b\rceil$; the answer is the target leaf. Checked
(log, part B) for all inputs at eight sizes of (a), and on random inputs for (b) with
$b=3$, $k\le8$ and $b=5$, $k=3$.
