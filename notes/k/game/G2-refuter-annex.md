# Round 2, refuter line: annex (proofs only)

Annex to `notes/k/game/G2-refuter.md` (`RULES.md`, section 10). The statements, with every
parameter, are in the sheet, part 3; the model V, $t_{s,r}$ and $\rho_{s,r}$ are in its
section "The arena". Everything here is **derived** (not audited). Checks:
`checks/G2-refuter_registers.py` and its log (computed).

Throughout, $K=\mathbb F_{2^r}$. Its characteristic is 2, so $-1=1$, and $+$ on register
contents is addition in $K$. The bits $0,1$ are the elements $0,1$ of $K$.

## 1. Two facts on $K$

**Fact 1.1.** $K^\times$ is cyclic of order $M=2^r-1$. Let $\omega$ generate it. Then
for $0\le b<M$: $\sum_{j=1}^{M}\omega^{jb}=-[b=0]$.
*Source and proof.* cm25, Proposition 3.2 and Corollary 3.4, p. 7, read in full on the
text layer in the held author copy (run 375). The proof is one line. For $b=0$ the sum
is $M\cdot1=-1$, since $M=|K|-1$. For $0<b<M$, $\omega^b\ne1$, and the geometric sum
$\omega^b(\omega^{bM}-1)/(\omega^b-1)$ is $0$.

**Lemma 1.2 (interpolation; the form of cm25, Lemma 4.4, that is used).** Let
$q\in K[z_1,\dots,z_m]$ have total degree less than $M$. Then for all
$\tau,y\in K^m$: $\sum_{j=1}^{M}q(\omega^j\tau+y)=-q(y)$.

*Proof.* Both sides are linear in $q$, so let $q=\prod_iz_i^{e_i}$ with $e=\sum_ie_i<M$.
Expand: $\prod_i(\omega^j\tau_i+y_i)^{e_i}=\sum_{b=0}^{e}\omega^{jb}c_b$. The
$c_b$ do not depend on $j$, and $c_0=\prod_iy_i^{e_i}$. Sum over $j$ and use Fact 1.1
($b\le e<M$): the result is $-c_0$. $\square$ (cm25 states Lemma 4.4 on p. 10; K-07,
section 3, transcribes it at read depth "sections". The proof here does not use it.)

## 2. Products of register contents (the step of Ben-Or and Cleve; argued here)

*Expressions.* Leaves: $z_i$ (the content of a register $C_i$), $1+z_i$, $x_e$,
$1+x_e$ ($x_e$ an input bit). Nodes: $E+E'$, $E\cdot E'$, $1+E$.

For three distinct registers $a,b,c$, none of them a $C_i$, define the program
$P_E[a,b;c]$ by recursion on $E$:

- $z_i$: $R_a\mathrel{+}=R_{C_i}R_b$. For $1+z_i$: $R_a\mathrel{+}=R_b$, then
  $R_a\mathrel{+}=R_{C_i}R_b$. For $x_e$: $R_a\mathrel{+}=x_eR_b$. For $1+x_e$:
  $R_a\mathrel{+}=R_b$, then $R_a\mathrel{+}=x_eR_b$.
- $E+E'$: $P_E[a,b;c]$, then $P_{E'}[a,b;c]$. $1+E$: $R_a\mathrel{+}=R_b$, then
  $P_E[a,b;c]$.
- $E\cdot E'$: $P_E[c,b;a]$; $P_{E'}[a,c;b]$; $P_E[c,b;a]$; $P_{E'}[a,c;b]$.

**Lemma 2.1.** For all initial contents, $P_E[a,b;c]$ ends with $R_a$ increased by
$E\cdot R_b$ and every other register as it began. Here $E$ is evaluated at the
contents of the $C_i$ and at $x$, which no instruction of $P_E$ changes. Running
$P_E[a,b;c]$ twice changes nothing.

*Proof.* Induction on $E$; leaves and sums are direct. Product: let $\alpha,\beta,\gamma$
be the initial contents of $a,b,c$. The first block gives $c=\gamma+E\beta$; the second
gives $a=\alpha+E'(\gamma+E\beta)$; the third gives $c=\gamma+2E\beta=\gamma$; the fourth
gives $a=\alpha+E'(\gamma+E\beta)+E'\gamma=\alpha+EE'\beta$. The registers $a$, $b$
serve as auxiliaries in the sub-blocks and come back by induction. Twice: $E$ and $R_b$
are unchanged, so the second run adds $E\,R_b$ again, and $2=0$. $\square$

**Clean addition.** $Q_E[a;b,c]$ is: $P_E[a,b;c]$; $R_b\mathrel{+}=1$; $P_E[a,b;c]$;
$R_b\mathrel{+}=1$. Its effect is $R_a\mathrel{+}=E\beta+E(\beta+1)=E$, with $b$ back to
$\beta$ and the rest unchanged.

*Lengths.* $\ell(z_i)=\ell(x_e)=1$; $\ell(1+z_i)=\ell(1+x_e)=2$;
$\ell(E+E')=\ell(E)+\ell(E')$; $\ell(1+E)=1+\ell(E)$; $\ell(EE')=2\ell(E)+2\ell(E')$;
$|Q_E|=2\ell(E)+2$. Hence a balanced product of $m$ leaves of length at most 2 has
$\ell\le\sum_{\text{leaves}}2\cdot2^{\lceil\log m\rceil}\le4m^2$: each leaf sits at
depth at most $\lceil\log m\rceil$ and is doubled once per level.

## 3. Item R2-1: the program for $h^{\diamond k}$

$r=\lceil\log(m+2)\rceil$, so $M=2^r-1\ge m+1$. Also $M\le2m+1$: $2^r<2(m+2)$ and both
sides are even. The *pool* $\Pi$ is $m+1$ registers; $W_1,W_2$ are two more; $s=m+3$.
$q_h(z)=\sum_{a\in h^{-1}(1)}\prod_i\lambda_{a_i}(z_i)$ with $\lambda_1(z)=z$,
$\lambda_0(z)=1+z$. It has degree at most $m<M$, and $q_h=h$ on $\{0,1\}^m$.

*The program* $N_v[o]$, for a node $v$ of the tree of $h^{\diamond k}$ and an output
register $o\in\Pi$. If $v$ is the leaf $e$: $R_o\mathrel{+}=x_e$. If $v$ has height
$j\ge1$: let $C_1,\dots,C_m$ be the registers of $\Pi\setminus\{o\}$ in a fixed order.
For $j'=1,\dots,M$: scale every $C_i$ by $\omega^{j'}$; run $N_{v1}[C_1],\dots,N_{vm}[C_m]$;
run $Q_{q_h}[o;W_1,W_2]$; run $N_{v1}[C_1],\dots,N_{vm}[C_m]$ again; scale every $C_i$ by
$\omega^{-j'}$. The program for $h^{\diamond k}$ is $N_{\mathrm{root}}[o]$.

**Claim 3.1.** For every node $v$, every $o\in\Pi$, every input $x$ and every initial
content of the $m+3$ registers, $N_v[o]$ ends with $R_o$ increased by $\mathrm{val}_x(v)$
and every other register as it began.

*Proof.* Induction on the height. Height 0: one instruction. Height $j\ge1$: let
$y\in\{0,1\}^m$ be the values of the children. Suppose that at the start of iteration
$j'$ every $C_i$ and $W_\iota$ holds its initial content $\tau$. After scaling,
$C_i=\omega^{j'}\tau_i$. Each run $N_{vi}[C_i]$ adds $y_i$ to $C_i$ and restores every
other register. This holds by the induction hypothesis, applied to the contents at that
moment: the child may use $o$, the other $C$'s and the $W$'s, and it returns them. Then
$Q_{q_h}$ adds $q_h(\omega^{j'}\tau+y)$ to $o$ (section 2: $a=o$, $b=W_1$, $c=W_2$,
distinct and outside the $C_i$). The second batch adds $y_i$ again, so
$C_i=\omega^{j'}\tau_i$, and it leaves $o$ alone. Scaling back restores $\tau$. After
the $M$ iterations, $R_o$ has gained $\sum_{j'}q_h(\omega^{j'}\tau+y)=-q_h(y)=h(y)$, by
Lemma 1.2 and characteristic 2. $\square$

*Length.* $\ell_0=1$ and $\ell_j=M(2m+2m\,\ell_{j-1}+|Q|)$. Here
$|Q|=2|P_{q_h}|+2\le2\cdot2^m\cdot4m^2+2$, since there are at most $2^m$ terms of length
at most $4m^2$ each. Put $A=2mM$ and $B=M(2m+|Q|)$. Then
$\ell_k=A^k+B\,\frac{A^k-1}{A-1}\le A^{k-1}(A+2B)$, as $A\ge2$. Also
$A\le4m^2+2m$, and for $m\ge2$: $A+2B\le4m^2+2m+2(2m+1)(2m+2+2^{m+3}m^2)\le2^{m+7}m^3$.
So $t\le(4m^2+2m)^{k-1}2^{m+7}m^3$. The script checks this bound against the exact
lengths (log, part A).

## 4. Item R2-2

**(a)** For a De Morgan formula $F$, put $E_F$: $x_e\mapsto x_e$, $\neg x_e\mapsto1+x_e$,
$F\wedge G\mapsto E_FE_G$, and $F\vee G\mapsto1+(1+E_F)(1+E_G)$. On $\{0,1\}^N$,
$E_F=F$. The program is $Q_{E_F}[R_1;R_2,R_3]$ over $\mathbb F_2$: three registers. It
is clean by section 2. Lengths: $\ell\le2$ at a leaf, $\ell(\wedge)=2\ell_F+2\ell_G$,
$\ell(\vee)=2\ell_F+2\ell_G+5$. By induction, depth $D$ gives
$\ell\le\frac{11}3 4^D-\frac53$, so $t=2\ell+2<8\cdot4^D$. Checked on seven formulas
up to $\mathrm{maj}_3\diamond\mathrm{maj}_3$ (log, part B).

**(b)** Let $P$ be a V-program over $\mathbb F_{2^r}$ with $s$ registers and length $t$
that cleanly computes $f$ into $R_o$. A state is an element of $\{0,1\}^B$, $B=sr$. For
an interval $I$ of instructions and an input $x$, let $\Phi_I(x)$ be the state map. Let
$d(I)$ be the least $d$ such that, for every state $u$ and bit $p$, the function
$x\mapsto\Phi_I(x)(u)_p$ has a formula of depth at most $d$. A single instruction reads
at most one input bit, so its bits are constants or literals: $d=0$. Split $I$ into
halves $I_1,I_2$. Then
$\Phi_I(x)(u)_p=\bigvee_{u'\in\{0,1\}^B}\Big(\bigwedge_{p'}[\Phi_{I_1}(x)(u)_{p'}=u'_{p'}]\wedge\Phi_{I_2}(x)(u')_p\Big)$.
Each bracket is a bit or its negation, so it has a formula of the same depth (by
duality). Hence $d(I)\le\max(d(I_1),d(I_2))+\lceil\log(B+1)\rceil+B$. After
$\lceil\log t\rceil$ halvings, $d(P)\le\lceil\log t\rceil(B+\lceil\log(B+1)\rceil)$.
Start from the state $0$. By clean computation $R_o=f(x)\in\{0,1\}$, the lowest bit of
$R_o$ in the polynomial basis. So $D(f)\le d(P)$. The composition was executed on three
programs (log, part C).

*Rates.* $D(h^{\diamond k})\le(\log t_k+1)(B+\lceil\log(B+1)\rceil)$. Divide by $k$ and
take $\liminf$: $\delta(h)\le\rho_{s,r}(h)(B+\lceil\log(B+1)\rceil)$. From (a),
$\log t_{3,1}(h^{\diamond k})\le2D(h^{\diamond k})+3$, so $\rho_{3,1}(h)\le2\delta(h)$.

**The floor.** If $h$ depends on all its inputs, $h^{\diamond k}$ depends on all $m^k$
of them. An input that no instruction reads cannot change the output, and an
instruction of V reads at most one input. So $t\ge m^k$ and $\rho_{s,r}(h)\ge\log m$.
