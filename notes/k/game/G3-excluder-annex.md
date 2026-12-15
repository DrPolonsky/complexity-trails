# Annex to G3-excluder: proofs of GA1-C and GA2-A

Builder run 385 (K-34, round 3), 14 Dec 2026. Proofs only (`RULES.md`, section 10). The
statements, with every parameter, are in the sheet `G3-excluder.md`, part 3. The arenas
GA-1 and GA-2 are as stated in `G2-excluder.md`, part 0, and `RULES.md`, section 8.
Status: derived (not audited).

## 0. Notation

As in the annex of round 2 (`G2-excluder-annex.md`, section 0): De Morgan formulas
without constants; $D(S,T)$, $L(S,T)$ for nonempty disjoint $S,T\subseteq\{0,1\}^m$;
$w^c\in g^{-1}(c)$ fixed; the hard family $\mathcal H$ (no mute row). For a coordinate
$k$ and $c\in\{0,1\}$: $S^c=\{s\in S:s_k=c\}$, $T^c$ the same; $\lambda_c$ is the literal
that is 1 iff $z_k=c$.

## 1. Depth with selector gates

**Definition.** A *selector formula* on $z_1,\dots,z_m$ has leaves that are literals (no
constants) and gates of three kinds, each of depth 1: $A\wedge B$, $A\vee B$, and
$\mathrm{sel}_k(A,B)$ for $k\le m$, whose value is $A$ if $z_k=0$ and $B$ if $z_k=1$.
$D_{\mathrm{sel}}(S,T)$ is the least depth of a selector formula that is 1 on $S$ and 0
on $T$; $D_{\mathrm{sel}}(f)=D_{\mathrm{sel}}(f^{-1}(1),f^{-1}(0))$. A De Morgan formula
is a selector formula, so $D_{\mathrm{sel}}\le D$.

Three facts, each by one formula. (S1) If $S=S_0\sqcup S_1$ with both parts nonempty,
$D_{\mathrm{sel}}(S,T)\le1+\max_\beta D_{\mathrm{sel}}(S_\beta,T)$ (an OR); the same for
$T$ with an AND. (S2) $D_{\mathrm{sel}}(S,T)=0$ iff a literal is 1 on $S$ and 0 on $T$.
(S3) below.

**Lemma C.0 (fixing a coordinate on both sides costs 1).** Let $S,T$ be nonempty and
disjoint with $D_{\mathrm{sel}}(S,T)\ge1$, and $k\le m$. Then some $c$ has
$S^c\ne\emptyset\ne T^c$ and $D_{\mathrm{sel}}(S^c,T^c)\ge D_{\mathrm{sel}}(S,T)-1$.

*Proof.* If no $c$ has both sides nonempty, then (as in Lemma B.1 of round 2, case (iii))
$S=S^c$, $T=T^{1-c}$ for some $c$, and $\lambda_c$ separates: $D_{\mathrm{sel}}=0$,
excluded. If both $c$ have both sides nonempty, with $F_c$ optimal for $(S^c,T^c)$, the
formula $\mathrm{sel}_k(F_0,F_1)$ is 1 on $S$ and 0 on $T$; so
$D_{\mathrm{sel}}(S,T)\le1+\max_cD_{\mathrm{sel}}(S^c,T^c)$; take the $c$ of the max. If
exactly $c_0$ has both sides nonempty ($c_1=1-c_0$): when $S^{c_1}=\emptyset$ the formula
$\lambda_{c_0}\wedge F_{c_0}$ works, when $T^{c_1}=\emptyset$ the formula
$\lambda_{c_1}\vee F_{c_0}$ works (checked as in Lemma B.1 of round 2); so
$D_{\mathrm{sel}}(S,T)\le1+D_{\mathrm{sel}}(S^{c_0},T^{c_0})$. $\square$

**Lemma C.1 (selectors save at most a logarithm).** For nonempty disjoint $S,T$ with
$d=D_{\mathrm{sel}}(S,T)$: $D(S,T)\le d+\lceil\log(d+1)\rceil$. Hence, as
$D_{\mathrm{sel}}\le D$: $D_{\mathrm{sel}}(f)\ge D(f)-\lceil\log(D(f)+1)\rceil$ for every
non-constant $f$.

*Proof.* A *term formula* is a De Morgan formula whose leaves are terms (ANDs of
literals). For a literal $\lambda$ and a term formula $G$ define $\mathrm{push}(\lambda,G)$:
a leaf term $t$ becomes $t\wedge\lambda$; $\mathrm{push}(\lambda,A\vee B)=
\mathrm{push}(\lambda,A)\vee\mathrm{push}(\lambda,B)$;
$\mathrm{push}(\lambda,A\wedge B)=\mathrm{push}(\lambda,A)\wedge B$. By induction
$\mathrm{push}(\lambda,G)$ computes $\lambda\wedge G$; its gates are those of $G$, and
each leaf term gains at most one literal. For a selector formula $\Phi$ define $T(\Phi)$:
a leaf $\ell$ becomes the term $\ell$; $T(A\star B)=T(A)\star T(B)$ for
$\star\in\{\wedge,\vee\}$; $T(\mathrm{sel}_k(A,B))=\mathrm{push}(\neg z_k,T(A))\vee
\mathrm{push}(z_k,T(B))$. Since $\mathrm{sel}_k(A,B)=(\neg z_k\wedge A)\vee(z_k\wedge B)$,
$T(\Phi)$ computes $\Phi$. The gates of $T(\Phi)$ are those of $\Phi$, each selector
turned into an OR. A leaf of $\Phi$ at depth $e$ gives a leaf term at gate depth $e$ that
holds its own literal and at most one literal for each selector above it: at most $e+1$
literals. A balanced AND of them has depth $\lceil\log(e+1)\rceil$. So
$D(T(\Phi))\le\max_{e\le d}(e+\lceil\log(e+1)\rceil)=d+\lceil\log(d+1)\rceil$. No
constant is used. The second sentence: $D\le d+\lceil\log(d+1)\rceil\le
d+\lceil\log(D+1)\rceil$. $\square$

**(S3) Lemma C.2.** $L(S,T)\le3\cdot2^{D_{\mathrm{sel}}(S,T)}-2$; so
$D_{\mathrm{sel}}(f)\ge\log_2\frac{L(f)+2}3$.

*Proof.* Replace each $\mathrm{sel}_k(A,B)$ by $(\neg z_k\wedge A)\vee(z_k\wedge B)$. The
number of leaves at depth $d$ obeys $\ell(0)=1$, $\ell(d)\le2\ell(d-1)+2$, so
$\ell(d)\le3\cdot2^d-2$. $\square$

*Computed* (`checks/G3-excluder_checks.py`, part C, log beside it): for all 256 functions
on 3 variables, $D_{\mathrm{sel}}\le D\le D_{\mathrm{sel}}+\lceil\log(D_{\mathrm{sel}}+1)\rceil$;
the pairs $(D,D_{\mathrm{sel}})$ occur as $(0,0)$: 6, $(1,1)$: 26, $(2,1)$: 30, $(2,2)$: 64,
$(3,2)$: 112, $(4,2)$: 18; for example $\oplus_3$ has $D=4$, $D_{\mathrm{sel}}=2$, and
$\mathrm{maj}_3$ has $D=3$, $D_{\mathrm{sel}}=2$.

## 2. Proof of GA1-C

The adversary of Proposition B of round 2 (`G2-excluder-annex.md`, section 2), with the
measure $\mu=D_{\mathrm{sel}}(S_A,S_B)$ in place of $\log(L(S_A,S_B)+2)$. Written out:

*Outer mode.* State: nonempty $S_A\subseteq f^{-1}(1)$, $S_B\subseteq f^{-1}(0)$; killed
rows $k\in K$ with values $c_k$, such that $a_k=b_k=c_k$ on $S_A\cup S_B$; the rectangle
$\mathcal A=\{X:g(X)\in S_A,\ X_k=w^{c_k}\ (k\in K)\}$, $\mathcal B$ the same for $Y$;
other rows fresh (free in $g^{-1}(a_k)$, resp. $g^{-1}(b_k)$). Start: $S_A=f^{-1}(1)$,
$S_B=f^{-1}(0)$, $K=\emptyset$, $\mu=D_{\mathrm{sel}}(f)$. While $\mu\ge1$, at a node:
(1) a $V$-bit splits $S_A$ (Alice) or $S_B$ (Bob); keep a part with $\mu$ at least the old
value minus 1, by (S1) (if a part is empty, nothing changes); (2) an $R_k$-bit with $k\in
K$ is constant on the rectangle; (3) an $R_k$-bit with $k$ fresh: take $c$ from Lemma C.0,
set $S_A:=S_A^c$, $S_B:=S_B^c$, put $k$ into $K$ with $c_k=c$, fix $X_k=Y_k=w^c$; the bit
is now constant; $\mu$ drops by at most 1. The rectangle only shrinks, so it stays inside
the protocol's rectangle of the node reached.

*No leaf in outer mode.* At a leaf with answer $(k,j)$ while $\mu\ge1$: if $k\in K$, every
pair has $X_k=Y_k$. If $k$ is fresh and some $a\in S_A$, $b\in S_B$ have $a_k=b_k$, take
the pair with $g(X)=a$, $g(Y)=b$, every row $i$ with $a_i=b_i$ equal on both sides ($w^{a_i}$
if fresh, $w^{c_i}$ if killed), and the live rows arbitrary: it lies in $\mathcal H$ and
in the rectangle, and $X_k=Y_k$. Otherwise $a_k\ne b_k$ on all of $S_A\times S_B$, so
$\lambda$ on coordinate $k$ separates and $\mu=0$ by (S2). Each case contradicts
legality or $\mu\ge1$.

*Switch and inner mode.* At the first node $u^*$ with $\mu=0$ (it exists, by the last
paragraph), at least $D_{\mathrm{sel}}(f)$ nodes lie above it. Pick $a\in S_A$,
$b\in S_B$; every fresh row with $a_i=b_i$ is made dead ($X_i=Y_i=w^{a_i}$); every fresh
row with $a_i\ne b_i$ is live with $P_i\times Q_i=g^{-1}(a_i)\times g^{-1}(b_i)$, of depth
$D(g)$; a live row exists. Below $u^*$: $V$-bits and $R$-bits of dead rows are constant;
an $R_k$-bit on a live row splits $P_k$ or $Q_k$, and the adversary keeps a part whose $D$
drops by at most 1. A leaf $(k,j)$ needs $k$ live and $D(P_k,Q_k)=0$: at least $D(g)$
nodes below $u^*$. Total at least $D_{\mathrm{sel}}(f)+D(g)$. With Lemma C.1:
at least $D(f)+D(g)-\lceil\log(D(f)+1)\rceil$. With Lemma C.2 the bound of GA1-B follows.
$\square$

## 3. Proof of GA2-A

Arena GA-2: the bit at a node $u$ of Alice is $\beta_u(a,X_k)$, with $k$ fixed by $u$
(Bob: $b$, $Y_k$). The adversary of section 2, with one change in outer mode: at a node
with row $k$: if $k\in K$, the bit is $\beta_u(a,w^{c_k})$, a function of $a$: rule (1).
If $k$ is fresh: first rule (3) (kill row $k$; $\mu$ drops by at most 1), after which the
bit is $\beta_u(a,w^{c})$, a function of $a$: then rule (1) ($\mu$ drops by at most 1 more).
So $\mu$ drops by at most 2 per node. The paragraph "No leaf in outer mode" holds word for
word. At the switch at least $\lceil D_{\mathrm{sel}}(f)/2\rceil$ nodes lie above $u^*$.
In inner mode $a$ and $b$ are fixed, so a bit $\beta_u(a,X_k)$ is a function of $X_k$
alone: the inner mode holds word for word, at least $D(g)$ nodes. Total at least
$\lceil D_{\mathrm{sel}}(f)/2\rceil+D(g)$. $\square$

*Remark.* A node of GA-2 costs 2 only when it touches a fresh row, and each row is killed
once. So the outer nodes $N_{\mathrm{out}}$ and the killed rows $\#K$ satisfy
$N_{\mathrm{out}}+\#K\ge D_{\mathrm{sel}}(f)$, with $\#K\le\min(N_{\mathrm{out}},m)$. The
statement uses only $\#K\le N_{\mathrm{out}}$.
