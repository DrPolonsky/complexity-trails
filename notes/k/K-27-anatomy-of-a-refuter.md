# K-27: the anatomy of a refuter, seeds N47 to N49

Builder run 340, 14 Dec 2026. Issue K-27 of `e2/BOARD.md`. The seeds N47, N48 and N49 of
`e2/STATE.md` are claims under test here; no step below uses them. Status of everything
below: derived (argued here, not audited) or computed (script and log in `checks/`, not
audited). The run overran its 45 minutes; what was not done is listed in section 7.

## 1. Definitions and conventions

- **Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
  $x$ or $\neg x$; no constants. A leaf has depth 0. $D(F)$ is the least depth and $L(F)$
  the least number of leaves of a formula for $F$. One fixed function at a time; no
  uniformity. This is the model of the opening paragraph of `e2/STATE.md`.
- **Negation is free.** Pushing a negation to the leaves by de Morgan's laws keeps the
  shape of a formula. So $D(\neg F)=D(F)$ and $L(\neg F)=L(F)$, and renaming $z_i$ to
  $\neg z_i$ in the leaves keeps depth and leaves.
- **Constants (Lemma 0a).** If some leaves of a formula $\Phi$ are replaced by constants,
  the rules $0\wedge A=0$, $1\wedge A=A$, $0\vee A=A$, $1\vee A=1$, applied bottom-up,
  give either a constant or a formula without constants whose leaves are among the
  leaves of $\Phi$ that were not replaced and whose depth is at most $D(\Phi)$. Proof:
  induction on $\Phi$; each rule deletes a subtree or replaces a gate by one of its
  subtrees.
- **Every function of $t\ge1$ variables (Lemma 0b).** If $\varphi$ on $t$ variables is
  not constant, $D(\varphi)\le t-1+\lceil\log_2t\rceil$. If $t\ge2$ this holds for
  constants too ($z_1\wedge\neg z_1$ has depth 1). Proof: either $\varphi$ or
  $\neg\varphi$ has at most $2^{t-1}$ ones. Say $\varphi$. Write it as the OR of its
  $s\le2^{t-1}$ minterms. A minterm is an AND of $t$ literals: a balanced tree of depth
  $\lceil\log_2t\rceil$. The OR of $s$ of them: a balanced tree of depth
  $\lceil\log_2s\rceil\le t-1$. Otherwise do the same for $\neg\varphi$ and negate.
  The same proof works over inputs that are formulas $P_j$ with their negations $\neg P_j$
  of depth at most $\delta$: depth at most $\delta+t-1+\lceil\log_2t\rceil$.
- **Composition.** For $f$ on $m$ bits and $g$ on $n$ bits,
  $(f\diamond g)(X)=f(g(X_1),\dots,g(X_m))$ for $X\in\{0,1\}^{m\times n}$ with rows
  $X_i$. Column $j$ is $(X_{1j},\dots,X_{mj})$. $g(X)$ denotes $(g(X_1),\dots,g(X_m))$.
  Throughout, $f$ and $g$ depend on all their inputs, so both are non-constant; each
  statement below says which of these hypotheses its proof uses.
- **Maps with several output bits.** For $H\colon\{0,1\}^{2c}\to\{0,1\}^c$, written
  $H(u,v)$ with $u,v\in\{0,1\}^c$, $D(H)$ is the largest $D$ of an output bit.
  $H^{\diamond1}=H$ and
  $H^{\diamond k}(x_1,\dots,x_{2^k})=H\big(H^{\diamond(k-1)}(x_1,\dots,x_{2^{k-1}}),\,H^{\diamond(k-1)}(x_{2^{k-1}+1},\dots,x_{2^k})\big)$
  with $x_i\in\{0,1\}^c$: the complete binary tree of height $k$ with $H$ at every inner
  node, whose wires carry $c$ bits. For $c=1$ this is N7's $h^{\diamond k}$ for $h$ on
  $2$ bits.
- **The game.** $KW_F$ for $F$ on $N$ bits: Alice holds $x\in F^{-1}(1)$, Bob holds
  $y\in F^{-1}(0)$; a legal answer is $j$ with $x_j\ne y_j$. The game of $f\diamond g$
  has inputs $X$ with $(f\diamond g)(X)=1$, $Y$ with $(f\diamond g)(Y)=0$; a legal answer
  is $(i,j)$ with $X_{ij}\ne Y_{ij}$. A protocol for a game *on a set* $\mathcal P$ of
  pairs is a deterministic protocol on all pairs whose answer is legal on every pair of
  $\mathcal P$. Its cost is the largest number of bits sent.
- **Formula to protocol (Lemma 0c).** A formula of depth $d$ for $F$ gives a protocol of
  cost $d$ for $KW_F$. Proof: the players walk down from the root, keeping a node whose
  value is 1 on $x$ and 0 on $y$. At an OR gate Alice names a child that is 1 on $x$; at
  an AND gate Bob names a child that is 0 on $y$. One bit per gate. At a leaf the literal
  is 1 on $x$ and 0 on $y$, so its variable differs. Only this direction is used.
- **Rows of a pair.** For a pair $(X,Y)$ put $a=g(X)$, $b=g(Y)$. Row $i$ is *live* if
  $a_i\ne b_i$; *mute* if $a_i=b_i$ and $X_i\ne Y_i$; *dead* if $X_i=Y_i$. (The same
  words as N38; defined here and not taken from N38.)
- **Strong composition.** The game $KW_f\circledast KW_g$ has the same inputs as the game
  of $f\diamond g$; a legal answer is $(i,j)$ with $X_{ij}\ne Y_{ij}$ and $a_i\ne b_i$.
- **The hard family** $\mathcal H=\{(X,Y):(f\diamond g)(X)=1,\ (f\diamond g)(Y)=0,\ \text{no row is mute}\}$.
- $\log=\log_2$. $\lceil\log1\rceil=0$.

## 2. N49: a kernel with a wide interface

$\pi$ is a permutation of $\{0,1\}^c$, $c\ge1$, and
$H_\pi(u,v)=\pi\big(\pi^{-1}(u)\oplus\pi^{-1}(v)\big)$. $\oplus$ is bitwise sum mod 2.

### 2.1 Claim 1: the identity and the depth

**Proposition 2.1.** For all $k\ge1$ and $x_1,\dots,x_{2^k}\in\{0,1\}^c$:
$H_\pi^{\diamond k}(x)=\pi\big(\bigoplus_{i=1}^{2^k}\pi^{-1}(x_i)\big)$. For $c\ge1$, $k\ge1$:
$$D(H_\pi^{\diamond k})\le 2c-2+2\lceil\log c\rceil+2k .$$
The seed's bound $2c+2\lceil\log c\rceil+2k$ follows, with 2 to spare.

*Proof.* Identity: induction on $k$. For $k=1$ it is the definition. If both halves
satisfy it, with sums $A$ and $B$, then
$H_\pi(\pi(A),\pi(B))=\pi(\pi^{-1}\pi(A)\oplus\pi^{-1}\pi(B))=\pi(A\oplus B)$.

Depth. Let $p_{ij}$ be bit $j$ of $\pi^{-1}(x_i)$, a function of the $c$ bits of $x_i$.
It is not constant, since $\pi^{-1}$ is a bijection. By Lemma 0b, $p_{ij}$ and
$\neg p_{ij}$ have formulas of depth at most $c-1+\lceil\log c\rceil$. Let
$\sigma_j=\bigoplus_ip_{ij}$. From formulas for $a,\neg a,b,\neg b$ of depth at most
$\delta$, the formulas $(a\wedge\neg b)\vee(\neg a\wedge b)$ for $a\oplus b$ and
$(a\wedge b)\vee(\neg a\wedge\neg b)$ for its negation have depth at most $\delta+2$. A
balanced tree of $k$ such steps gives $\sigma_j$ and $\neg\sigma_j$ in depth at most
$c-1+\lceil\log c\rceil+2k$. Output bit $\ell$ is $\pi_\ell(\sigma_1,\dots,\sigma_c)$, a
non-constant function of $c$ inputs. Lemma 0b over the inputs $\sigma_j,\neg\sigma_j$
adds $c-1+\lceil\log c\rceil$. Total $2c-2+2\lceil\log c\rceil+2k$. $\square$

*What "composition" means here.* The wires between levels carry $c$ bits; $H_\pi^{\diamond k}$
is a map with $c$ output bits, and its depth is that of its worst output bit. The
proposition says nothing about a kernel with one output bit.

*Computed* (`checks/K-27_small_cases.py`, log `checks/K-27_small_cases.log`): the formula
of the proof was built and compared with $H_\pi^{\diamond k}$, computed level by level,
on all inputs, for $(c,k)=(1,1..4)$ (both $\pi$), $(2,1),(2,2)$ (all 24 $\pi$), $(2,3)$
(3 $\pi$), $(3,1)$ (5 $\pi$), $(3,2)$ (3 $\pi$). All correct; the depth of the built
formula equals $2c-2+2\lceil\log c\rceil+2k$ in every case. For $c=1$, $\pi=\mathrm{id}$,
$H^{\diamond k}=\oplus_{2^k}$ and the bound $2k$ equals the exact values
$D(\oplus_2)=2$, $D(\oplus_4)=4$ of `notes/k/K-15b-tiny-bases.md` (computed, audited),
and the value 8 for $\oplus_{16}$ there (upper bound by a formula, lower bound derived).
No value of K-15 or K-15b contradicts the bound.

### 2.2 Claim 2: the depth of almost every kernel

**Lemma 2.2 (when two permutations give the same kernel).** For permutations $\pi,\rho$
of $\{0,1\}^c$: $H_\pi=H_\rho$ iff $\pi=\rho\circ A$ for some $A\in\mathrm{GL}(c,\mathbb F_2)$.
Hence every kernel comes from exactly $|\mathrm{GL}(c,\mathbb F_2)|$ permutations, and the
number of kernels is exactly $2^c!\,/\,|\mathrm{GL}(c,\mathbb F_2)|$.

*Proof.* Put $\alpha=\rho^{-1}\pi$. $H_\pi=H_\rho$ means: for all $u,v$,
$\pi(\pi^{-1}u\oplus\pi^{-1}v)=\rho(\rho^{-1}u\oplus\rho^{-1}v)$. Substitute $u=\pi(s)$,
$v=\pi(t)$; as $s,t$ range over $\{0,1\}^c$ so do $u,v$. The condition becomes
$\pi(s\oplus t)=\rho(\alpha s\oplus\alpha t)$, that is $\alpha(s\oplus t)=\alpha s\oplus\alpha t$
for all $s,t$. A bijection of $\mathbb F_2^c$ that is additive is linear (the only
scalars are 0 and 1) and invertible. Conversely, if $\alpha$ is linear and invertible the
condition holds. So the fibres of $\pi\mapsto H_\pi$ are the cosets $\rho\circ\mathrm{GL}$,
each of size $|\mathrm{GL}|$ because the action $\rho\mapsto\rho\circ A$ is free. $\square$

*The seed's caution.* "Differ by a linear map" is right only in this sense: composed on
the side of the arguments, $\pi=\rho\circ A$. Composing on the other side
($\pi=A\circ\rho$) does not keep the kernel in general, and neither does a translation
$s\mapsto s\oplus t$, $t\ne0$: then $\alpha(s\oplus t')=\alpha s\oplus\alpha t'\oplus t$.
The lower bound needs the count only as an upper bound on the fibres, and the lemma gives
it exactly.

*Computed* (same script and log): for $c=1,2,3$ all $2^c!$ permutations: the numbers of
distinct kernels are 2, 4, 240, equal to $2^c!/|\mathrm{GL}|$ with $|\mathrm{GL}|=1,6,168$,
and every class is one coset $\pi_0\circ\mathrm{GL}$. For $c=4$, 200 random $\pi$: the
kernel is unchanged by a random linear $A$, changed by a random translation, and for a
random permutation $s$ unchanged iff $s$ is linear: no violation.

**Lemma 2.3 (count of formulas).** On $N$ variables the number of formulas with exactly
$s$ leaves is $C_{s-1}\,2^{s-1}(2N)^s<8^{s-1}(2N)^s$, where $C_{s-1}<4^{s-1}$ is the
Catalan number (ordered binary trees with $s$ leaves), $2^{s-1}$ labels the gates, $(2N)^s$
labels the leaves. With $N=2c$, the number of functions with $L\le s$ is less than
$\sum_{t=1}^s(32c)^t/8<(32c)^s$, and the number of $c$-tuples of functions with $L\le s$
each is less than $(32c)^{cs}=2^{cs\log(32c)}$. $\square$

The seed's count $2^{cs\log(32c)+c\log s}$ is therefore true and larger than needed:
the factor $s^c$ is not needed when "size $s$" means "at most $s$ leaves". (If size counts
gates, $s$ gates are $s+1$ leaves and the count is $(32c)^{c(s+1)}$; the seed's form then
holds for $s\ge32c$.)

**Proposition 2.4 (claim 2, with the constants).** Let $c\ge2$, $d\ge0$ an integer, and
$\pi$ uniform among the $2^c!$ permutations. Then
$$\Pr[D(H_\pi)\le d]<2^{\,c2^d\log(32c)+c^2-(c-\log e)2^c}.$$
In particular, for every $\varepsilon\in(0,1)$, with
$d_\varepsilon(c)=c-\log\log(32c)+\log(1-\varepsilon)+\log(1-\log e/c)$:
$$\Pr\big[D(H_\pi)\le d_\varepsilon(c)\big]<2^{\,c^2-\varepsilon(c-\log e)2^c}.$$
With $\varepsilon=1/c$ the right side tends to 0 (as $2^{c^2-2^c(1-o(1))}$) and
$d_{1/c}(c)=c-\log\log c-\log(1+5/\log c)-O(1/c)=c-\log\log c-o(1)$. So for all but a
fraction $2^{c^2-(1-\log e/c)2^c}$ of the $\pi$: $D(H_\pi)>c-\log\log c-o(1)$. The seed's
$c-\log\log c-O(1)$ holds, and the term $O(1)$ can be taken as $o(1)$.

*Proof.* If $D(H_\pi)\le d$, each output bit has a formula of depth $\le d$, hence with at
most $2^d$ leaves. A kernel is determined by the tuple of its $c$ output bits, so by
Lemma 2.3 at most $(32c)^{c2^d}$ kernels have $D\le d$. By Lemma 2.2 each kernel has the
same number of preimages, so the fraction of $\pi$ equals the fraction of kernels, which
is less than $(32c)^{c2^d}\cdot|\mathrm{GL}|/2^c!$. Use
$|\mathrm{GL}(c,\mathbb F_2)|=\prod_{i<c}(2^c-2^i)<2^{c^2}$ and $M!\ge(M/e)^M$, so
$\log(2^c!)\ge(c-\log e)2^c$. This gives the first bound. For the second:
$2^{d_\varepsilon}=(1-\varepsilon)(c-\log e)2^c/(c\log(32c))$, so the exponent is
$(1-\varepsilon)(c-\log e)2^c+c^2-(c-\log e)2^c$. $\square$

The number of kernels is at least $2^{c2^c-1.45\cdot2^c-c^2}$, as the seed says, because
$\log e<1.4427<1.45$.

*Upper side.* By Proposition 2.1 with $k=1$, $D(H_\pi)\le2c+2\lceil\log c\rceil$ for every
$\pi$. So for almost every $\pi$, $c-\log\log c-o(1)<D(H_\pi)\le2c+2\lceil\log c\rceil$,
while $D(H_\pi^{\diamond k})\le2k+2c+2\lceil\log c\rceil-2$. (Claim 3 of the seed, not asked
here.)

*Computed, small cases.* For $c=2$ the four kernels have $D(H)=2$ and every output bit
has $L=4$ (exact, by the closure of all functions of 4 variables,
`checks/K-27_closure4.c`, log `checks/K-27_closure4.log`). The counting bound is empty
for $c=2$. Small cases
do not test an asymptotic bound; they test only that nothing small contradicts it.

## 3. N48: the price of a one-bit interface

### 3.1 Claim 4: the protocol by the sum mod 2 of the rows

**The protocol $\Pi_{m,n}$.** Alice sends $S_A=\bigoplus_{i=1}^mX_i\in\{0,1\}^n$ ($n$ bits).
Bob computes $S_B=\bigoplus_iY_i$. If $S_A=S_B$ the protocol stops with the symbol
$\bot$, "no answer". (Then Bob's message has $n+1$ values and costs
$\lceil\log(n+1)\rceil$ bits. On the promise that some column is odd it has $n$ values and
costs $\lceil\log n\rceil$ bits.) Otherwise Bob sends the least
$j$ with $(S_A)_j\ne(S_B)_j$ ($\lceil\log n\rceil$ bits). Then the players keep an
interval $I$ of rows, at first $\{1,\dots,m\}$, with
$\bigoplus_{i\in I}X_{ij}\ne\bigoplus_{i\in I}Y_{ij}$. While $|I|>1$: split $I$ into its
first $\lceil|I|/2\rceil$ rows $I_1$ and the rest $I_2$; Alice sends
$\bigoplus_{i\in I_1}X_{ij}$; Bob answers one bit: $I_1$ if this differs from
$\bigoplus_{i\in I_1}Y_{ij}$, else $I_2$. When $I=\{i\}$ the answer is $(i,j)$.

**Proposition 3.1.** For all $m,n\ge1$, all $f$, $g$ (no hypothesis on them):
(a) On the promise that some column is odd, $\Pi_{m,n}$ costs at most
$n+\lceil\log n\rceil+2\lceil\log m\rceil$ bits; without the promise, at most
$n+\lceil\log(n+1)\rceil+2\lceil\log m\rceil$.
(b) Its answer is legal for the game of $f\diamond g$ on exactly the pairs with
$\bigoplus_i(X_i\oplus Y_i)\ne0^n$ (some column has an odd number of differing entries),
and on these pairs it is $(i,j)$ with $X_{ij}\ne Y_{ij}$.
(c) On the pairs of the hard family $\mathcal H$ with an odd column, the answer is also
legal for the strong game $KW_f\circledast KW_g$.

*Proof.* (b) If $S_A\ne S_B$ at column $j$, then $\bigoplus_i(X_{ij}\oplus Y_{ij})=1$. The
invariant holds at the start. If it holds for $I$ and fails for $I_1$, it holds for
$I_2$, since the two sums over $I$ split into the sums over $I_1$ and $I_2$. At $|I|=1$
the invariant says $X_{ij}\ne Y_{ij}$. On pairs with $S_A=S_B$ it outputs $\bot$, which is not an answer. So the set of pairs
on which it gives a legal answer is exactly the set of pairs with an odd column.
(a) Each round takes an interval of size $r$ to one of size at most $\lceil r/2\rceil$;
from $m$ to 1 this takes at most $\lceil\log m\rceil$ rounds of 2 bits. (c) On
$\mathcal H$ a row with $X_i\ne Y_i$ is not mute, so it is live. $\square$

So the seed's claim 4 holds as stated, and more: the hard family is not needed for the
ordinary game. It is needed only for the strong game, and there only to make the row of
the answer live. The cost does not depend on $f$ or $g$.

*Which inputs.* The set "some column odd" is not a rectangle and is not all of the hard
family. The protocol says nothing about pairs whose differences cancel in every column
(the seed's claim 5, not asked here).

*Computed* (`checks/K-27_small_cases.py`, log): all pairs of matrices for
$(m,n)=(2,2),(2,3),(3,2),(3,3),(4,2),(2,4)$ (256 to 262144 pairs each): no wrong answer;
no answer exactly on the pairs with $S_A=S_B$; the largest number of bits equals
$n+\lceil\log n\rceil+2\lceil\log m\rceil$ in each case. For the strong game: for
$(m,n)=(2,2),(3,2),(2,3)$ and every $g$ depending on all inputs (10, 10, 218 functions),
on every pair without a mute row and with an odd column, the answer is in a live row.

### 3.2 Claim 1: guessing $t$ bits of the interface

**Proposition 3.2.** Let $f$ on $m$ bits, $g$ on $n$ bits non-constant, $1\le t\le m$,
and $F(X_1,\dots,X_t,y)=f(g(X_1),\dots,g(X_t),y)$ with $y\in\{0,1\}^{m-t}$. For
$c\in\{0,1\}^t$ let $f_c(y)=f(c,y)$, and read $D(f_c)$ as 0 when $f_c$ is constant. Then
$$D(F)\le t+\lceil\log(t+1)\rceil+\max\big(D(g),\max_cD(f_c)\big).$$

*Proof.* $F=\bigvee_{c\in\{0,1\}^t}\big(\bigwedge_{i=1}^t\lambda_{c_i}(X_i)\wedge f_c(y)\big)$
with $\lambda_1=g$, $\lambda_0=\neg g$: for each input exactly one $c$, the vector of
inner values, has its first $t$ conjuncts true. Drop the terms with $f_c\equiv0$ and the
conjunct $f_c$ where $f_c\equiv1$; the function is unchanged. If no term is left, $F\equiv0$,
which is excluded when $f$ is non-constant ($g$ is onto $\{0,1\}$). Each conjunct has depth
at most $M=\max(D(g),\max_cD(f_c))$, using $D(\neg g)=D(g)$. An AND of at most $t+1$ of
them: a balanced tree, depth at most $M+\lceil\log(t+1)\rceil$. An OR of at most $2^t$
terms: depth at most $t$ more. $\square$

The seed's claim 1 holds as stated. The hypotheses used: $f$ and $g$ non-constant.

*Against small cases* (values of `notes/k/K-15b-tiny-bases.md`, computed, audited, and of
`checks/K-27_closure4.log`): $f=g=\oplus_2$, $t=1$: $F=\oplus_3$; the bound is
$1+1+\max(2,0)=4$ and $D(\oplus_3)=4$. Equality. $f=g=\oplus_2$, $t=2$: $F=\oplus_4$, bound
$2+2+2=6$, $D(\oplus_4)=4$. $f=g=\wedge_2$, $t=2$: bound 5, $D(\wedge_4)=2$. No value
contradicts the bound. A search over many $(f,g,t)$ by a script was not run (section 7).

### 3.3 Claim 2: the cover by subcubes, and the price

$C_1(f)$ is the least number of subcubes of $\{0,1\}^m$, each contained in $f^{-1}(1)$,
whose union is $f^{-1}(1)$ (the least number of terms of a DNF for $f$).

**Proposition 3.3.** Let $f$ on $m$ bits be non-constant and $g$ on $n$ bits be
non-constant.
(a) Let $\Phi=\bigvee_{\ell=1}^s\bigwedge_{i\in S_\ell}\lambda_{\ell,i}(X_i)$ with
$S_\ell\subseteq\{1,\dots,m\}$ non-empty and $\lambda_{\ell,i}\in\{g,\neg g\}$ (one
conjunct per row and term; a term with both $g$ and $\neg g$ on one row is
$\equiv0$ and may be dropped first). If $\Phi=f\diamond g$, then $s\ge C_1(f)$.
(b) $D(f)\le\lceil\log C_1(f)\rceil+\lceil\log m\rceil$.
(c) If such a $\Phi$ is a formula in which the OR of the $s$ terms is a tree of OR gates,
each term a tree of AND gates, and each conjunct a formula for $g$ or $\neg g$ on its row,
then the depth of $\Phi$ is at least $\lceil\log C_1(f)\rceil+D(g)\ge D(f)+D(g)-\lceil\log m\rceil$.

*Proof.* (a) Term $\ell$ equals $[\,g(X)\in Q_\ell\,]$, where $Q_\ell$ is the subcube
fixing $a_i=1$ where $\lambda_{\ell,i}=g$ and $a_i=0$ where $\lambda_{\ell,i}=\neg g$. So
$\Phi(X)=[\,g(X)\in\bigcup_\ell Q_\ell\,]$. Since $g$ is non-constant, $X\mapsto g(X)$ is
onto $\{0,1\}^m$. So $\Phi=f\diamond g$ iff $\bigcup_\ell Q_\ell=f^{-1}(1)$; then each
$Q_\ell\subseteq f^{-1}(1)$ and $s\ge C_1(f)$.
(b) A DNF with $C_1(f)$ terms, each an AND of at most $m$ literals (at least one, since
$f\not\equiv1$): depth at most $\lceil\log m\rceil+\lceil\log C_1(f)\rceil$.
(c) A tree of OR gates with $s$ leaves has a leaf at depth at least $\lceil\log s\rceil$.
Below it lies a conjunct, a formula for $g$ or $\neg g$ of depth at least $D(g)$. So the
depth is at least $\lceil\log s\rceil+D(g)$; use (a) and (b). $\square$

The seed's claim 2 holds as stated, with (c) as the exact sense of "guessing the
interface and checking it costs at least $D(f)+D(g)-\lceil\log m\rceil$": the bound is
for formulas of this syntactic shape only. It says nothing about other formulas for
$f\diamond g$.

*Computed* (`checks/K-27_small_cases.py` with the table of `checks/K-27_closure4.c`):
(b) holds for every $f$ depending on all of its $m$ inputs, $m=1,2,3,4$ (2, 10, 218, 64594
functions), with equality in 2, 6, 66, 28024 of them. Examples: $C_1(\oplus_2)=2$,
$C_1(\oplus_3)=4$, $C_1(\oplus_4)=8$, $C_1(\mathrm{maj}_3)=3$, $C_1(T_2^4)=6$.

## 4. N47: the anatomy of a refuter

### 4.1 Claim 1: the hard family

**Proposition 4.1.** Let $f$, $g$ be non-constant.
(a) On every pair of $\mathcal H$, a pair $(i,j)$ is a legal answer of the game of
$f\diamond g$ iff it is a legal answer of the strong game $KW_f\circledast KW_g$. So the
two games restricted to $\mathcal H$ are the same relation, and every protocol for the
game of $f\diamond g$ (on all pairs) is, restricted to $\mathcal H$, a protocol for the
strong game on $\mathcal H$ of no larger cost.
(b) On every pair of $\mathcal H$: $X_i=Y_i$ iff $g(X_i)=g(Y_i)$. That is, the dead rows
are exactly the rows of equal inner value, and the live rows exactly the rows that differ.
(c) Let $\mathcal X\subseteq(f\diamond g)^{-1}(1)$, $\mathcal Y\subseteq(f\diamond g)^{-1}(0)$
with $\mathcal X\times\mathcal Y\subseteq\mathcal H$. Then the game of $f\diamond g$ on
$\mathcal X\times\mathcal Y$ has a protocol of cost at most
$\max\big(D(g),\,D(f)+1+\lceil\log n\rceil\big)$.

*Proof.* (a) A legal answer of the strong game is legal for $f\diamond g$. Conversely,
if $X_{ij}\ne Y_{ij}$ then row $i$ is not dead; on $\mathcal H$ it is not mute; so it is
live. The rest follows because a protocol correct on all pairs is correct on
$\mathcal H$. (b) "If" is the absence of mute rows; "only if" is trivial.
(c) For row $i$ let $V_A(i)=\{g(X_i):X\in\mathcal X\}$, $V_B(i)=\{g(Y_i):Y\in\mathcal Y\}$.
Case 1: some row has $V_A(i)\cap V_B(i)=\emptyset$. Then $V_A(i)=\{v\}$,
$V_B(i)=\{1-v\}$; the players play the game of $g$ (if $v=1$) or of $\neg g$ (if $v=0$)
on row $i$, at cost $D(g)$ by Lemma 0c, and the answer differs in row $i$. Case 2: every
row has a common value $v_i$. For any $X\in\mathcal X$, $Y\in\mathcal Y$ with
$g(X_i)=g(Y_i)=v_i$, the pair is in $\mathcal H$, so $X_i=Y_i$. Hence all rows $X_i$
($X\in\mathcal X$, $g(X_i)=v_i$) and $Y_i$ ($Y\in\mathcal Y$, $g(Y_i)=v_i$) are one
string $z_i$, known to both players in advance. They play $KW_f$ on $(g(X),g(Y))$ at
cost $D(f)$ (Lemma 0c) and get $i$ with $g(X_i)\ne g(Y_i)$. Alice says whether
$g(X_i)=v_i$ (1 bit). The player whose row has value $v_i$ holds $z_i$; the other one's
row has the other value, so differs from $z_i$, and he names a column where it differs
($\lceil\log n\rceil$ bits). $\square$

*The seed's sentences, checked.*

- "On them every valid answer lies in a live row": confirmed, (a).
- "Composition and strong composition are the same game" on this family: confirmed in
  the exact sense of (a): the same relation on $\mathcal H$. On a pair outside
  $\mathcal H$ they differ.
- "A protocol that beats the rule beats it on this family": confirmed only in the
  trivial sense of (a), restriction lowers cost. It does not say that the family is
  as hard as the whole game.
- "A rectangle spanned by inputs of the family contains pairs with mute rows": false as
  stated. A rectangle with one pair of $\mathcal H$, or any
  $\mathcal X\times\mathcal Y\subseteq\mathcal H$, contains none. Corrected statement:
  (c). A rectangle on which the game costs more than
  $\max(D(g),D(f)+1+\lceil\log n\rceil)$ contains a pair with a mute row. This is the
  precise sense in which "mute rows are the obstacle of the prover".
- "What the refuter can use is the correlation: the two matrices agree exactly on the
  rows where the one-bit values agree": the fact is (b); "can use" is a reading, not a
  statement.

Hypotheses used: $f$, $g$ non-constant. "Depending on all inputs" is not used.

### 4.2 Claim 2: the cut at depth $\tau$

Let $\Phi$ be a formula for $f\diamond g$ and $\tau\ge0$. The *parts* $G_1,\dots,G_r$
are the subformulas rooted at the nodes of depth exactly $\tau$, together with the leaves
of depth less than $\tau$; $\mathrm{Top}$ is $\Phi$ with each part replaced by a new
variable. $\mathrm{Top}$ has depth at most $\tau$. A part *depends on* a variable if its
function does (semantic dependence; this implies that the variable occurs in it).

**Proposition 4.2.** (a) If $g$ is non-constant, some part depends on at least
$T$ rows, where $T$ is the least integer $\ge1$ with
$T-1+\lceil\log T\rceil\ge D(f)-\tau$; in particular some part depends on at least
$D(f)-\tau-\lceil\log m\rceil+1$ rows.
(b) If $f$ depends on input $i$ and $g$ is non-constant, some part depends on at least
$D(g)-\tau-\lceil\log n\rceil+1$ entries of row $i$.
So the seed's claim 2 holds, with 1 to spare in each bound. For (b) "every row" needs $f$
to depend on all inputs.

*Proof.* (a) $g$ non-constant has two strings $u$, $w$ that differ only in one position
$p$ with $g(u)\ne g(w)$ (walk from a 0-input to a 1-input one bit at a time). In every
row fix every entry except $X_{ip}$ to the entries of $u$, and let $z_i=X_{ip}$ be free.
Then $g(X_i)=z_i$ for every row, or $g(X_i)=\neg z_i$ for every row. The restricted
$\Phi$ computes $f(z)$ or $f(\neg z)$; in the second case rename the literals, which keeps
depth. Each part restricts to a function of the $z_i$ of the rows it depends on (a
restriction creates no dependence). Let $t_\ell$ be that number for part $\ell$ and
$t=\max_\ell t_\ell$. If $t=0$ every part is constant and so is the restricted $\Phi$,
but $f$ is not. Replace each restricted part by a formula of depth at most
$t_\ell-1+\lceil\log t_\ell\rceil$ (Lemma 0b; a constant part is removed by Lemma 0a,
which does not raise depth). The result is a formula for $f$ of depth at most
$\tau+t-1+\lceil\log t\rceil$. So $t-1+\lceil\log t\rceil\ge D(f)-\tau$, and as $t\le m$,
$t\ge D(f)-\tau-\lceil\log m\rceil+1$.
(b) Take $a\in\{0,1\}^m$ with $f(a)\ne f(a\oplus e_i)$. Fix each row $k\ne i$ to a string
$s_k$ with $g(s_k)=a_k$. The restricted $\Phi$ computes $f(a_{-i},g(X_i))$, which is
$g(X_i)$ or $\neg g(X_i)$, of depth $D(g)$. The same argument with $n$ in place of $m$.
$\square$

*Against small cases.* For $\tau=0$ the bounds say only that $\Phi$ depends on
$D(f)-\lceil\log m\rceil+1$ rows. A search over formulas and cuts was not run (section 7).

### 4.3 Claim 3: leaves by rows and by columns

**Proposition 4.3.** (a) If $f$ depends on input $i$ and $g$ is non-constant, every
formula for $f\diamond g$ has at least $L(g)$ leaves labelled by variables of row $i$.
(b) If $g$ depends on input $j$ and $f$ is non-constant, every formula for $f\diamond g$
has at least $L(f)$ leaves labelled by variables of column $j$.
(c) If $f$ and $g$ depend on all their inputs,
$L(f\diamond g)\ge\max\big(m\,L(g),\,n\,L(f)\big)$.

*Proof.* (a) Restrict as in 4.2(b). The leaves outside row $i$ become constants. By
Lemma 0a the result is a constant or a formula whose leaves are among the row-$i$ leaves.
It computes $g$ or $\neg g$ on row $i$, which is not constant, so it has at least
$L(g)$ leaves. (b) $g$ depends on input $j$: take $u$, $w$ differing only at $j$ with
$g(u)\ne g(w)$. Fix every row to $u$ off column $j$. Then the restricted $\Phi$ computes
$f(z)$ or $f(\neg z)$ in the column-$j$ variables $z_i=X_{ij}$, and the argument of (a)
gives at least $L(f)$ column-$j$ leaves. (c) Rows are disjoint and columns are disjoint.
$\square$

The seed's claim 3 holds as stated, with the hypotheses above.

*Against small cases* (`notes/k/K-15-kernel-K1-computations.md` and
`notes/k/K-15b-tiny-bases.md`, computed, audited; `checks/K-27_closure4.log`):
$\mathrm{maj}_3\diamond\mathrm{maj}_3$: bound $\max(15,15)=15$, K-15 has $16\le L\le25$.
$T_2^4\diamond T_2^4$: bound 32, K-15 has $36\le L\le64$. $\oplus_2\diamond\oplus_2=\oplus_4$:
bound 8, $L(\oplus_4)=16$. $\wedge_2\diamond\wedge_2=\wedge_4$: bound 4, $L=4$, equality.
By the script, for $m=n=2$ and all 100 pairs $(f,g)$ depending on all inputs, the exact
$L(f\diamond g)$ satisfies the bound, with equality in 96. No value contradicts it.

## 5. Small cases: scripts, sizes, results

| script | cases (stated before the run) | result | log |
| --- | --- | --- | --- |
| `checks/K-27_closure4.c` | all 65536 functions of 4 variables: $D$, $L$, $C_1$ by closure; fixed arrays of 65536 entries | $D\le5$, $L\le16$, $C_1\le8$; $D(\oplus_2)=2$, $D(\oplus_3)=4$, $D(\oplus_4)=4$, $D(\mathrm{maj}_3)=3$, $D(T_2^4)=3$, $L(T_2^4)=8$, $L(\oplus_4)=16$: equal to the values of K-15b and K-15 | `checks/K-27_closure4.log` (peak 0.00 GB, 2 s) |
| `checks/K-27_small_cases.py` | N49.2: $2^c!$ permutations for $c=1,2,3$ (2, 24, 40320); 200 for $c=4$. N49.1: 9 settings of $(c,k)$, up to 16 input bits. N48.4: all pairs for 6 shapes, at most $2^{18}$ each; strong game for 238 functions $g$. N48.2: 64824 functions. N47.3: 100 pairs | no failure (log line "TOTAL FAILURES: 0") | `checks/K-27_small_cases.log` (peak 0.05 GB, 5 s) |

Rerun: `cc -O2 -o closure4 checks/K-27_closure4.c && closure4 table4.bin && python3 checks/K-27_small_cases.py table4.bin`,
each through `tools/mem_watch.py`. The table file is not kept in the repository; the C
program rewrites it in 2 s.

Not tested by a script: Proposition 3.2 (only the three cases of 3.2 by hand against
K-15b), Proposition 4.2 (no search over formulas and cuts), Proposition 4.1 (c).

## 6. What is in print

Taken from the scout's note `notes/k/K-27-prior-art.md` (run 307), which is **handed in
and not audited**. I did not reopen any source. I use only rows that the note marks as
read in the full text at a named page; the note's read depth for all of them is
"sections" (those pages only), never the whole source. No statement below is a step of a
proof in this note.

- N49, claim 1. The scout note, section 1a (not audited): carry-save addition in
  Wegener 1987, Sect. 3.2, pp. 51 to 52 (page images), a different kernel with the same
  shape (one level costs $\Theta(\log n)$, the iterate $O(\log n)$). For Proposition 2.1
  as stated: no source found after a search under the queries of section 1b of that note
  ("KRW conjecture fails for functions with multiple output bits composition depth"; and
  the others listed there), and of 1c.
- N49, claim 2. Scout note 2a, 2b (not audited): Wegener 1987, Lemma 3.1, p. 93 and
  Theorem 4.1, p. 97 (counting formulas; the depth of almost all functions), and Jukna
  2012, proof of Theorem 1.23, p. 31 (de Morgan formulas of leafsize $t$: at most
  $4^t(2n+2)^t$). The method of Proposition 2.4 is that method applied to the family of
  kernels. For Lemma 2.2 (the fibres are cosets of $\mathrm{GL}$): no source opened; the
  note records one search ("number of distinct group structures on a set of size n
  isomorphic to a given group G equals n!/|Aut(G)| transported structure") with search
  extracts only.
- N48, claim 4. Scout note 3a (not audited): the search by parities for $KW_{\oplus_m}$ in
  Chukhin, Kulikov, Mihajlin, arXiv 2410.10189 v3, Sect. 1.1, p. 3, and the binary search
  and Proposition 3.5 of Gavinsky, Meir, Weinstein, Wigderson, ECCC TR13-190 rev. 11
  (text layer). For the whole protocol of Proposition 3.1: no source found after a search
  under the queries of section 3c of that note.
- N48, claims 1 and 2. Scout note 4a, 4b (not audited): Wegener 1987, formula (4.1),
  p. 98 (case analysis over a block of inputs) and Theorem 4.2, p. 97 (depth
  $n+\lceil\log n\rceil-1$ of every function, over $B_2$). For Propositions 3.2 and 3.3
  with their constants: no source found after a search under the queries of sections 4a
  and 4b of that note.
- N47, claim 1. Scout note 5a (not audited): Meir, ECCC TR23-078 rev. 5, Definition 1.5,
  p. 5 (the strong composition). For Proposition 4.1 (a): no source found after a search
  under the queries of section 5b of that note.
- N47, claims 2 and 3. Scout note 6a (not audited): Gavinsky and others, rev. 11,
  Theorem 3.10, p. 22 ($L(\vee_m\diamond f)=m\,L(f)$), and Wegener 1987, Ch. 10,
  Theorem 2.1, pp. 302 to 303, the special case of an OR on top. For Proposition 4.2 and
  for the column half of Proposition 4.3: no source found after a search under the
  queries of section 6b of that note.

Every "no source found" above rests on the queries of the scout's note and on nothing
else. The record is open at the end.

## 7. Verdict on each claim, and what was not done

| seed, claim | verdict | where |
| --- | --- | --- |
| N47, 1: every valid answer lies in a live row; the two games coincide on the family | confirmed (the same relation on $\mathcal H$) | Prop. 4.1 (a) |
| N47, 1: "a rectangle spanned by inputs of the family contains pairs with mute rows" | refuted as stated; corrected: a rectangle on which the game costs more than $\max(D(g),D(f)+1+\lceil\log n\rceil)$ contains a pair with a mute row | Prop. 4.1 (c) |
| N47, 1: rows agree exactly where the values agree | confirmed (as a fact; "the refuter can use it" is a reading) | Prop. 4.1 (b) |
| N47, 2: the cut at depth $\tau$, both parts | confirmed, with 1 to spare; semantic dependence; (b) needs $f$ to depend on the row | Prop. 4.2 |
| N47, 3: rows carry $L(g)$, columns $L(f)$ leaves | confirmed | Prop. 4.3 |
| N48, 1: guessing $t$ bits | confirmed, constants as stated | Prop. 3.2 |
| N48, 2: $\ge C_1(f)$ terms; $\lceil\log C_1\rceil\ge D(f)-\lceil\log m\rceil$; price | confirmed; the price holds for formulas of that syntactic shape only | Prop. 3.3 |
| N48, 4: the protocol by the sum of rows | confirmed; more: correct for the ordinary game on every pair with an odd column, hard family or not; cost on the promise $n+\lceil\log n\rceil+2\lceil\log m\rceil$ | Prop. 3.1 |
| N49, 1: identity and depth bound | confirmed; sharper: $2c-2+2\lceil\log c\rceil+2k$ | Prop. 2.1 |
| N49, 2: count of kernels | confirmed, exactly $2^c!/|\mathrm{GL}(c,2)|$; "differ by a linear map" means $\pi=\rho\circ A$ | Lemma 2.2 |
| N49, 2: count of formulas | confirmed; the factor $s^c$ is not needed (size = leaves) | Lemma 2.3 |
| N49, 2: $D(H)\ge c-\log\log c-O(1)$ for almost all $\pi$ | confirmed; sharper: $c-\log\log c-o(1)$, outside a fraction $2^{c^2-(1-\log e/c)2^c}$ | Prop. 2.4 |

Not done in this run (stopping point): scripted tests of Propositions 3.2 and 4.2 over
many functions and formulas (section 5, last paragraph). Everything else that the issue
names is written above. The run took longer than its 45 minutes.

Unverified steps: none taken on trust inside the proofs. The prior-art paragraph rests on
an unaudited note. The bound $C_{s-1}<4^{s-1}$ on Catalan numbers and $M!\ge(M/e)^M$ are
used without proof here; both follow from one-line estimates ($C_{s-1}\le\binom{2s-2}{s-1}\le4^{s-1}$;
$e^M=\sum_kM^k/k!\ge M^M/M!$).
