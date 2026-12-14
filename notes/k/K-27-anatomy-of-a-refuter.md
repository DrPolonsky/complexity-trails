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
Bob computes $S_B=\bigoplus_iY_i$. If $S_A=S_B$ the protocol stops with no answer (a
fixed leaf, say $(1,1)$; it is not claimed correct there). Otherwise Bob sends the least
$j$ with $(S_A)_j\ne(S_B)_j$ ($\lceil\log n\rceil$ bits). Then the players keep an
interval $I$ of rows, at first $\{1,\dots,m\}$, with
$\bigoplus_{i\in I}X_{ij}\ne\bigoplus_{i\in I}Y_{ij}$. While $|I|>1$: split $I$ into its
first $\lceil|I|/2\rceil$ rows $I_1$ and the rest $I_2$; Alice sends
$\bigoplus_{i\in I_1}X_{ij}$; Bob answers one bit: $I_1$ if this differs from
$\bigoplus_{i\in I_1}Y_{ij}$, else $I_2$. When $I=\{i\}$ the answer is $(i,j)$.

**Proposition 3.1.** For all $m,n\ge1$, all $f$, $g$ (no hypothesis on them):
(a) $\Pi_{m,n}$ costs at most $n+\lceil\log n\rceil+2\lceil\log m\rceil$ bits.
(b) Its answer is legal for the game of $f\diamond g$ on exactly the pairs with
$\bigoplus_i(X_i\oplus Y_i)\ne0^n$ (some column has an odd number of differing entries),
and on these pairs it is $(i,j)$ with $X_{ij}\ne Y_{ij}$.
(c) On the pairs of the hard family $\mathcal H$ with an odd column, the answer is also
legal for the strong game $KW_f\circledast KW_g$.

*Proof.* (b) If $S_A\ne S_B$ at column $j$, then $\bigoplus_i(X_{ij}\oplus Y_{ij})=1$. The
invariant holds at the start. If it holds for $I$ and fails for $I_1$, it holds for
$I_2$, since the two sums over $I$ split into the sums over $I_1$ and $I_2$. At $|I|=1$
the invariant says $X_{ij}\ne Y_{ij}$. On pairs with $S_A=S_B$ the protocol gives no answer;
"exactly" is about the protocol as defined, which is not claimed to answer there.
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

