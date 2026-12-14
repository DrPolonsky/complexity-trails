# Annex to G2-excluder: proofs of GA1-A and GA1-B

Builder run 376 (K-34, round 2), 14 Dec 2026. Proofs only (`RULES.md`, section 10). The
statements, with every parameter, are in the sheet `G2-excluder.md`, part 3; the arena
is stated in its part 0. Status: derived (not audited).

## 0. Notation

- De Morgan formulas: gates $\wedge,\vee$ of fan-in 2, literals at the leaves, no
  constants; depth in gates; $D$ the least depth, $L$ the least number of leaves. For
  nonempty disjoint $S,T\subseteq\{0,1\}^m$: $D(S,T)$ and $L(S,T)$ are the least depth and
  the least number of leaves of a formula that is 1 on $S$ and 0 on $T$. So
  $D(f)=D(f^{-1}(1),f^{-1}(0))$ and $L(f)=L(f^{-1}(1),f^{-1}(0))$.
- **Two facts on rectangles** (as in Lemma A.3 of round 1, audited once):
  (R1) if $S=S_0\sqcup S_1$ with both parts nonempty, then
  $D(S,T)\le1+\max_\beta D(S_\beta,T)$ and $L(S,T)\le L(S_0,T)+L(S_1,T)$ (take the OR);
  the same for a split of $T$ with the AND.
  (R2) $D(S,T)=0$ iff $L(S,T)=1$ iff some coordinate $j$ is constant on $S$, constant on
  $T$, with the two constants different.
- $X\in\{0,1\}^{m\times n}$ has rows $X_1,\dots,X_m$; $a=g(X)$, $b=g(Y)$. For $c\in\{0,1\}$
  fix $w^c\in g^{-1}(c)$ ($g$ is not constant).
- A protocol of the arena (sheet, part 0): a binary tree; each inner node $u$ has a
  speaker and a type $\tau(u)\in\{V,R_1,\dots,R_m\}$; the bit sent at $u$ is
  $\beta_u(a)$ (type $V$) or $\beta_u(X_k)$ (type $R_k$) for Alice, and the same with $b$,
  $Y_k$ for Bob. The pairs that reach $u$ form a rectangle $\mathcal A_u\times\mathcal B_u$.

**The adversary's step (used in both proofs).** Suppose the adversary holds a rectangle
$\mathcal A\times\mathcal B\subseteq\mathcal A_u\times\mathcal B_u$. At a node where
Alice speaks, the bit splits $\mathcal A$ into two parts; the adversary keeps one part
and goes to the child of that bit; the new rectangle lies in the child's rectangle. The
same for Bob. The adversary may also shrink its rectangle at any time. Along the path so
chosen, the protocol reaches a leaf whose answer $(k,j)$ must be legal for every pair of
the final rectangle that lies in $\mathcal H$.

## 1. Proposition A (item GA1-A): outer AND or OR

*Proof for $f=\wedge_m$.* Every Alice input has $a=1^m$; so every $V$-bit of Alice is a
constant. For $i\le m$, $x\in g^{-1}(1)$, $y\in g^{-1}(0)$, let $X^{(i,x)}$ have row $i$
equal to $x$ and every other row equal to $w^1$, and $Y^{(i,y)}$ row $i$ equal to $y$ and
every other row $w^1$. Then $(\wedge_m\diamond g)(X^{(i,x)})=1$,
$(\wedge_m\diamond g)(Y^{(i,y)})=0$, and the pair has row $i$ live and every other row
dead: it lies in $\mathcal H$. On this pair: Bob's $b=1^m\oplus e_i$, so his $V$-bits are
functions of $i$; an $R_k$-bit of either player is $\beta(w^1)$, one constant, if
$k\ne i$, and $\beta(x)$ (or $\beta(y)$) if $k=i$.

The adversary keeps a set $J\subseteq[m]$ and, for each $i\in J$, a rectangle
$P_i\times Q_i\subseteq g^{-1}(1)\times g^{-1}(0)$; its pairs are
$(X^{(i,x)},Y^{(i,y)})$ with $i\in J$, $x\in P_i$, $y\in Q_i$. These pairs form no
rectangle; the adversary needs only that each of them reaches the current node. Start:
$J=[m]$, $P_i\times Q_i=g^{-1}(1)\times g^{-1}(0)$. Measure:
$M=\log\#J+d$, where $d=D(g)$ while $\#J\ge2$ and $d=D(P_{i_0},Q_{i_0})$ when
$J=\{i_0\}$. At the root $M=\log m+D(g)$. Rules at a node $u$:

1. Alice's $V$-bit: constant; nothing changes.
2. Bob's $V$-bit $\beta(i)$: if $\#J\ge2$, keep the larger of $J\cap\beta^{-1}(0)$,
   $J\cap\beta^{-1}(1)$; $\log\#J$ drops by at most 1. If $J=\{i_0\}$, follow $i_0$.
3. An $R_k$-bit with $k\notin J$: every kept pair gives the constant $\beta(w^1)$;
   nothing changes.
4. An $R_k$-bit with $k\in J$ and $\#J\ge2$: remove $k$ from $J$ and follow the bit
   $\beta(w^1)$, which every kept pair with $i\ne k$ gives. As $\#J-1\ge\#J/2$, $M$ drops
   by at most 1. The rectangles $P_i\times Q_i$, $i\in J$, do not change.
5. An $R_k$-bit with $J=\{k\}$: it splits $P_k$ (Alice) or $Q_k$ (Bob); by (R1) one part
   has $D$ at least $d-1$; keep it.

So $M$ drops by at most 1 at each node, and $J$ is never empty. At a leaf with answer
$(i_0,j)$: if two indices $i\ne i'$ were in $J$, one of them, say $i\ne i_0$, gives a kept
pair whose row $i_0$ is $w^1$ on both sides, and the answer is illegal there. So
$J=\{i\}$; the answer must be legal for all $x\in P_i$, $y\in Q_i$; row $i_0\ne i$ would
again be $w^1$ on both sides, so $i_0=i$ and $x_j\ne y_j$ for all of them; by (R2)
$d=0$. So $M=0$ at the leaf, and the depth of the path is at least $\log m+D(g)$. The
depth is an integer: at least $\lceil\log m\rceil+D(g)$.

*For $f=\vee_m$.* Exchange the roles: every Bob input has $b=0^m$; take
$X^{(i,x)}$ with row $i$ equal to $x\in g^{-1}(1)$ and the other rows $w^0$,
$Y^{(i,y)}$ with row $i$ equal to $y\in g^{-1}(0)$ and the other rows $w^0$; Alice's
$V$-bits are functions of $i$, Bob's are constants; the rest is word for word.

*The value.* $D(\wedge_m)=D(\vee_m)=\lceil\log m\rceil$ (a balanced tree; a formula
that reads $m$ variables has at least $m$ leaves). The composed protocol (part 0 of the
sheet) is a protocol of the arena of cost $\lceil\log m\rceil+D(g)$. So the least cost
in GA-1 equals $D(f)+D(g)$, and the largest saving is 0. $\square$

*Computed* (`checks/G2-excluder_and.py`, log beside it; 10 s, peak 0.04 GB): for
$g=\wedge_n$ and the pairs with Alice's input all ones and one zero in Bob's input, the
least depth of a tree with the queries of GA-1, by exhaustive search, for
$(m,n)\in\{(2,2),(2,3),(3,3),(3,5),(5,3),(3,6),(4,4)\}$: it equals
$\lceil\log m\rceil+\lceil\log n\rceil$ every time; at $(3,5)$ and $(5,3)$ this is 5,
while $D(\wedge_{15})=4$.

## 2. Proposition B (item GA1-B): every outer function

**Lemma B.1 (fixing one coordinate on both sides).** Let $S,T\subseteq\{0,1\}^m$ be
nonempty and disjoint with $L(S,T)\ge2$, and let $k\le m$. Put
$S^c=\{s\in S:s_k=c\}$, $T^c=\{t\in T:t_k=c\}$. Then for some $c$ both $S^c$ and $T^c$
are nonempty and $L(S^c,T^c)+2\ge(L(S,T)+2)/2$.

*Proof.* Let $\lambda_c$ be the literal that is 1 iff $z_k=c$. (i) Both $c$ have both
sides nonempty: $(\lambda_1\wedge F_1)\vee(\lambda_0\wedge F_0)$, with $F_c$ optimal for
$(S^c,T^c)$, is 1 on $S$ and 0 on $T$ (an $s\in S$ with $s_k=c$ makes $\lambda_c\wedge F_c$
true; a $t\in T$ with $t_k=c$ makes both terms false). So
$L(S,T)\le L(S^0,T^0)+L(S^1,T^1)+2$, and the larger $L(S^c,T^c)$ is at least
$(L(S,T)-2)/2$. (ii) Exactly one $c_0$ has both sides nonempty; let $c_1=1-c_0$. If
$S^{c_1}=\emptyset$, the formula $\lambda_{c_0}\wedge F_{c_0}$ works; if
$T^{c_1}=\emptyset$, the formula $\lambda_{c_1}\vee F_{c_0}$ works (every $t\in T$ has
$t_k=c_0$). So $L(S^{c_0},T^{c_0})\ge L(S,T)-1\ge(L(S,T)-2)/2$. (iii) No $c$ has both
sides nonempty: some $S^c\ne\emptyset$, so $T^c=\emptyset$, $T=T^{1-c}\ne\emptyset$,
$S^{1-c}=\emptyset$; then $\lambda_c$ separates and $L(S,T)=1$, excluded. $\square$

*Proof of Proposition B.* Let $f,g$ be non-constant and $P$ a protocol of the arena that
is correct on $\mathcal H$. The adversary has two modes.

**Outer mode.** State: nonempty $S_A\subseteq f^{-1}(1)$, $S_B\subseteq f^{-1}(0)$; a
set $K$ of *killed* rows with values $c_k$ ($k\in K$), such that $a_k=b_k=c_k$ for all
$a\in S_A$, $b\in S_B$; the other rows are *fresh*. The adversary's rectangle:
$\mathcal A=\{X:g(X)\in S_A,\ X_k=w^{c_k}\ (k\in K)\}$, $\mathcal B$ the same with $Y$,
$S_B$. Fresh rows are free inside $g^{-1}(a_k)$, resp. $g^{-1}(b_k)$. Start:
$S_A=f^{-1}(1)$, $S_B=f^{-1}(0)$, $K=\emptyset$. Measure $\mu=\log(L(S_A,S_B)+2)$;
at the start $\mu=\log(L(f)+2)$. While $L(S_A,S_B)\ge2$, at a node $u$:

1. A $V$-bit $\beta_u(a)$ of Alice splits $S_A$ by $\beta_u$ (rows untouched). If one
   part is empty, nothing changes. Else keep the part with the larger $L$; by (R1) it has
   $L'\ge L/2$, so $L'+2\ge(L+2)/2$. The same for Bob with $S_B$.
2. An $R_k$-bit with $k\in K$: $X_k=w^{c_k}$ (or $Y_k=w^{c_k}$) on the whole rectangle;
   the bit is constant; nothing changes.
3. An $R_k$-bit with $k$ fresh: *kill* row $k$. Take $c$ from Lemma B.1 for
   $(S_A,S_B,k)$; set $S_A:=S_A^c$, $S_B:=S_B^c$, put $k$ into $K$ with $c_k=c$, and fix
   $X_k=Y_k=w^c$. The new rectangle lies in the old one. The bit is now the constant
   $\beta_u(w^c)$; follow it. By Lemma B.1, $\mu$ drops by at most 1.

So $\mu$ drops by at most 1 per node. **A leaf in outer mode.** Let its answer be
$(k,j)$. If $k\in K$: every pair has $X_k=Y_k$; illegal. If $k$ is fresh and some
$a\in S_A$, $b\in S_B$ have $a_k=b_k=c$: take $X\in\mathcal A$ with $g(X)=a$ and every
fresh row $i$ with $a_i=b_i$ equal to $w^{a_i}$, and $Y$ the same for $b$, with
$Y_i=X_i$ on every row where $a_i=b_i$; the pair lies in $\mathcal H$ and has
$X_k=Y_k$: illegal. So $a_k\ne b_k$ on all of $S_A\times S_B$, which is
$L(S_A,S_B)=1$, against the rule that outer mode runs while $L\ge2$; or the leaf is
reached at the node where $L$ first becomes 1, which the next paragraph treats.

**The switch.** At the first node $u^*$ (a leaf or not) where $L(S_A,S_B)=1$, the outer
mode has used at least $\log(L(f)+2)-\log3$ nodes. Pick $a\in S_A$, $b\in S_B$. Shrink:
$g(X)=a$, $g(Y)=b$; every fresh row $i$ with $a_i=b_i$ becomes dead: $X_i=Y_i=w^{a_i}$.
Every fresh row $i$ with $a_i\ne b_i$ is *live* with the rectangle
$P_i\times Q_i=g^{-1}(a_i)\times g^{-1}(b_i)$, never touched before. Every pair of the
rectangle now lies in $\mathcal H$. Some live row exists ($a\ne b$, and killed rows
agree).

**Inner mode.** Now $V$-bits are constant ($a$, $b$ fixed); $R_k$-bits on dead rows are
constant; an $R_k$-bit on a live row $k$ splits $P_k$ or $Q_k$, and the adversary keeps
the part with $D(P_k,Q_k)$ at least its old value minus 1 (R1); other rows are not
touched. Each live row starts with $D(P_i,Q_i)=D(g)$ (for $a_i=0$ the rectangle is that
of $\neg g$, of the same depth). At the leaf, the answer $(k,j)$ must be in a live row
(dead rows agree) and legal on $P_k\times Q_k$, so $D(P_k,Q_k)=0$ by (R2): the path below
$u^*$ has at least $D(g)$ nodes of type $R_k$.

Total depth at least $\log(L(f)+2)-\log3+D(g)$. $\square$

*Remarks.* (1) The bound for $\wedge_m$ is $\log((m+2)/3)+D(g)$, weaker than
Proposition A by less than $1+\log3$. (2) The proof uses correctness only on pairs of
$\mathcal H$ (no mute rows). (3) Where the argument spends: one unit of $\log(L+2)$ per
killed row (Lemma B.1). With depth in place of size, Lemma B.1 costs 2 per killed row
($D(S,T)\le2+\max_cD(S^c,T^c)$), and the argument gives only about $D(f)/2+D(g)$; that is
why the outer measure is the size.
