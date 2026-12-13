# K-12. The $k$-level protocol for iterated threshold 2 (seeds N26, N27)

Builder run 275, 13 Dec 2026, on the branch `run/275-K-12`; repaired in builder run 285
(branch `run/285-K-12`) after the first audit, `ledger/2026-12-13-K-12-auditor-1.md`
(verdict pass, eight minor defects; the repairs are listed per defect in
`ledger/2026-12-13-K-12-builder-2.md`). Status of every statement below: **derived**
(argued here; audited once; no ruling yet), or **computed** where a script and its log
are named. The seeds N24 to N28 of `e2/STATE.md` are claims of the analysis session. They
are under test here and are used in no step.

**What this note builds on.**

- My own proofs, below.
- `checks/K-12_exact_checks.py`, log `checks/K-12_exact_checks.log`: exact finite checks.
  Status computed; rerun by the first audit. Three exact finite checks are steps: C1
  ($3125^{100}<2^{1161}$) in the proof of Lemma 3.5; C1b ($382^{100}2^{139}>1000^{100}$)
  for the last inequality of Lemma 26.1; C8b, the exact value of C8 at $(c,k)=(4,18)$, in
  section 7 (a remark, not a numbered statement). C1b and C8b were added in run 285. The
  others stand beside the proofs.
- `checks/K-12_general_n_protocol.py`, log `checks/K-12_general_n_protocol.log`: the
  protocol for $n$ not a power of two, run on actual inputs in small cases. Computed;
  rerun by the first audit; beside the proof of section 6 only.
- `notes/k/K-15-kernel-K1-computations.md` with `checks/K-15_*`: computed, **not
  audited**. Cited as a check beside a proof, never as a step.
- `notes/k/K-11-prior-art-kernel-K1.md`: scout's sheet, **failed its first audit, second
  audit pending**. Used only in section 10, for what that sheet records.
- The theorem of Karchmer and Wigderson is **not** taken from a source. The direction
  used is argued in section 2 (derived). Its source is owed by issue K-01, which has not
  run.

## 1. Definitions

### 1.1 Formulas

- A *De Morgan formula* is a binary tree. Inner nodes are gates $\wedge$ or $\vee$ of
  fan-in exactly 2. Leaves are literals $x_i$ or $\neg x_i$. No constants. Negations
  stand only at the leaves. A *monotone formula* has leaves $x_i$ only.
- Depth: a leaf has depth 0; the depth of a formula is the largest number of gates on a
  root-to-leaf path. Size: the number of leaves.
- $L(f)$, $D(f)$: least size, least depth of a De Morgan formula for $f$. $L_m(f)$,
  $D_m(f)$: the same for monotone formulas and monotone $f$. One function at a time; no
  uniformity.
- The opening paragraph of `e2/STATE.md` defines $D(f)$ by circuits of fan-in 2 over
  $\{\wedge,\vee\}$ with negations at the inputs. A formula is such a circuit. All
  statements of this note are upper bounds, so they hold in both readings. A monotone
  formula is a De Morgan formula, so $D(f)\le D_m(f)$ and $L(f)\le L_m(f)$.

### 1.2 The function

- $n\ge2$ and $[n]=\{0,1,\dots,n-1\}$. $T=T_2^n$: $T(z)=1$ iff at least two of
  $z_0,\dots,z_{n-1}$ are 1.
- The *nodes* of height $k$ are the words over $[n]$ of length at most $k$. The root is
  the empty word. The children of a node $v$ of length below $k$ are $vc$, $c\in[n]$.
  The depth of $v$ is its length. The nodes of depth $k$ are the *leaves*; they are the
  $n^k$ variables.
- For $x\in\{0,1\}^{[n]^k}$ and a node $v$: $x(v)=x_v$ if $v$ is a leaf, and
  $x(v)=T\bigl(x(v0),\dots,x(v(n-1))\bigr)$ otherwise. $T^{\diamond k}(x)=x(\text{root})$.
  This is $T\diamond\dots\diamond T$ in the sense of N7, with the outer function at the
  root.
- $v$ is *heavy* for $x$ if $x(v)=1$, *light* if $x(v)=0$. An inner node is light iff at
  most one of its children is heavy.
- For $n\ge2$ and $k\ge1$, $T^{\diamond k}$ is monotone and not constant (all zeros give 0,
  all ones give 1).

### 1.3 Games, protocols, cost

- A *relation* is $R\subseteq X\times Y\times Z$ such that every $(x,y)\in X\times Y$ has
  some $z$ with $(x,y,z)\in R$.
- A *protocol tree* $\mathcal T$ is a finite rooted binary tree. Every inner node $u$ has
  exactly two children, marked 0 and 1, an *owner* in $\{A,B\}$, and a map
  $g_u\colon X\to\{0,1\}$ if the owner is $A$, $g_u\colon Y\to\{0,1\}$ if it is $B$. Every
  leaf carries a label in $Z$. The *run* on $(x,y)$ starts at the root and at each inner
  node $u$ goes to the child $g_u(x)$ or $g_u(y)$. Its *transcript* is the word of bits
  read. $\mathcal T$ *solves* $R$ if for all $(x,y)$ the label $z$ of the leaf reached
  has $(x,y,z)\in R$.
- *Cost* of $\mathcal T$: its depth, the largest number of edges on a root-to-leaf path.
  It bounds the number of bits of every run, so it is a worst case over all inputs. $\ell^*(\mathcal T)$: the number of leaves
  reached by at least one pair $(x,y)$.
- *The game of $f$* (Karchmer, Wigderson): $X=f^{-1}(1)$, $Y=f^{-1}(0)$, $Z$ the set of
  variables, $(x,y,i)\in R$ iff $x_i\ne y_i$. *The monotone game* of a monotone $f$: the
  same with $x_i=1$ and $y_i=0$. A tree that solves the monotone game solves the game.
- **Protocols given by rules.** A protocol is usually given as rules: at each point the
  transcript so far decides whether the run is over, and if not, who speaks; the
  speaker's next bit is a function of the speaker's input and the transcript; when the
  run is over, the transcript decides the output. Suppose every run ends after at most
  $c$ bits. Let $\mathcal R$ be the set of transcripts of complete runs. No word of
  $\mathcal R$ is a proper prefix of another: at a proper prefix of a complete transcript
  the rules say "not over", so the run with that prefix continues. Take the tree of all
  prefixes of words of $\mathcal R$. At an inner node with only one child in this tree,
  add the missing child as a leaf with any label (a *dummy* leaf). At each inner node $u$
  owned by $A$ put $g_u(x)$ = the bit that the rules give to $x$ at $u$, for every $x$
  that reaches $u$ with some $y$ (the bit does not depend on $y$), and any value for other
  $x$. Likewise for $B$. This is a protocol tree of depth at most $c$. A dummy leaf is
  reached by no pair: a pair that reached it would have a complete transcript through
  it. So $\ell^*(\mathcal T)\le|\mathcal R|$.

### 1.4 Colourings, witness trees, systems

- For even $n$, a *colouring* is a map $\chi\colon[n]\to\{0,1\}$ with
  $|\chi^{-1}(0)|=|\chi^{-1}(1)|=n/2$. It *separates* a pair $\{c,c'\}$, $c\ne c'$, if
  $\chi(c)\ne\chi(c')$. The *rank* of $c$ in a set $Z\subseteq[n]$ with $c\in Z$ is
  $|\{c''\in Z: c''<c\}|$.
- *Linear colourings*, for $n=2^b$: identify $i\in[n]$ with its vector of $b$ binary
  digits; for $S\in\{0,1\}^b\setminus\{0\}$ put $\chi_S(i)=\langle S,i\rangle\bmod 2$.
- *Digit colourings*, for $n=2^b$: $\beta_r(i)$ is the $r$-th binary digit of $i$,
  $r=1,\dots,b$. Each is balanced, and $c\ne c'$ differ in some digit.
- A *witness tree of height $k$* is a set $W$ of nodes of height $k$ such that
  (i) the root is in $W$; (ii) the parent of every non-root node of $W$ is in $W$;
  (iii) every node of $W$ of depth below $k$ has exactly two children in $W$.
  **Correction to N26:** the seed omits (ii). Without (ii), orphan nodes are allowed and
  claim 1 of N26 fails: for $(n,k)=(4,2)$ there are 55296 such sets, against the seed's
  bound $2^{(2^{k+1}-2)b}=4096$. *Count:* by (i) and (iii) the root has exactly two
  children in the set ($\binom42=6$ ways) and each of them exactly two ($6^2$ ways); the
  other two nodes of depth 1 are not in the set, and their $8$ children, of depth $k=2$,
  are bound by no condition ($2^8$ ways). So $6\cdot6^2\cdot2^8=55296$. (Check C5,
  computed, by brute force over all $2^{21}$ sets of nodes, beside this count.) With (ii)
  the count is
  $\binom n2^{2^k-1}$ (Lemma 4.1). The protocol only meets the trees $W(x)$ below, which
  satisfy (ii). So the correction costs nothing.
- In a witness tree, the *pair* at a node $v$ of depth below $k$ is the set $\{c,c'\}$
  with $vc,vc'\in W$. $W$ has $2^j$ nodes of depth $j$, by induction on $j$: by (ii) the
  nodes of $W$ of depth $j+1$ are the children in $W$ of its nodes of depth $j$; by (iii)
  each of those has exactly two; distinct nodes have distinct children. Its nodes of
  depth $k$ are its *leaves*; it has $2^k-1$ *inner nodes*. A *root-to-leaf path* is
  $v_0,\dots,v_k$ with $v_0$ the root, $v_k$ a leaf of $W$, $v_{j+1}$ a child of $v_j$
  in $W$. $W$ *fits* $x$ if $x_\ell=1$ for every leaf $\ell$ of $W$.
- $W(x)$, for $x$ with $T^{\diamond k}(x)=1$, is built top-down. The root is in $W(x)$.
  If $v\in W(x)$ has depth below $k$, then $vc$ and $vc'$ are in $W(x)$, where $c<c'$
  are the two least $c''$ with $vc''$ heavy for $x$. No other node is in $W(x)$. This is well defined, and every node put in is heavy for $x$: by
  induction on depth, the root is heavy since $T^{\diamond k}(x)=1$, and a heavy inner
  node has at least two heavy children. So $W(x)$ is a witness tree, all its nodes are
  heavy for $x$, and it fits $x$. **$W(x)$ is a function of $x$ alone.**
- A *system* $\sigma$ (of length $5k$) is a family of colourings $\chi^\sigma_{v,r}$, one
  for each node $v$ of depth below $k$ and each $r\in\{1,\dots,5k\}$. For a witness tree
  $W$ and an inner node $v$ of $W$: $r_\sigma(W,v)$ is the least $r$ such that
  $\chi^\sigma_{v,r}$ separates the pair of $W$ at $v$, and $+\infty$ if there is none.
  The *cost* of $\sigma$ on $W$ is the largest value of $\sum_{j=0}^{k-1}r_\sigma(W,v_j)$
  over the root-to-leaf paths $v_0,\dots,v_k$ of $W$. $\sigma$ is *good* for $W$ if its
  cost on $W$ is at most $5k$.
- *Note on the length.* N26 gives each node an infinite sequence. Goodness depends only
  on the first $5k$ terms at each node: if some $r>5k$ is met, the cost exceeds $5k$
  either way. So systems of length $5k$ lose nothing, and all probability spaces below
  are finite.
- A *random system*: all its colourings independent, each uniform among the
  $\binom{n}{n/2}$ colourings. A *random linear system*: all independent, each $\chi_S$
  with $S$ uniform among the $2^b-1$ non-zero vectors.

## 2. Protocols and formulas (point 8 of section 4)

**Lemma 2.1** (the theorem of Karchmer and Wigderson, the direction used; derived here;
its source is owed by K-01). Conventions of 1.1 and 1.3. Let $f$ be a Boolean function
that is not constant, and $\mathcal T$ a protocol tree that solves the game of $f$. Then
there is a De Morgan formula for $f$ of depth at most the depth of $\mathcal T$ and with
at most $\ell^*(\mathcal T)$ leaves. If $f$ is monotone and $\mathcal T$ solves the
monotone game, the formula can be taken monotone.

*Proof.* First, for every node $u$ there are sets $X_u\subseteq X$, $Y_u\subseteq Y$
such that the set of pairs whose run reaches $u$ is $X_u\times Y_u$ (a *rectangle*).
This holds at the root ($X\times Y$). If it holds at $u$ owned by $A$, the pairs that
reach the child $b$ are $(X_u\cap g_u^{-1}(b))\times Y_u$; for $B$ symmetrically. So it
holds everywhere, by induction on depth.

Claim: for every node $u$ with $X_u\ne\emptyset$ and $Y_u\ne\emptyset$ there is a
formula $F_u$ with $F_u(x)=1$ for $x\in X_u$, $F_u(y)=0$ for $y\in Y_u$, depth at most
the height $h(u)$ of the subtree at $u$, and at most $\ell^*(u)$ leaves, where
$\ell^*(u)$ counts the leaves below $u$ reached by some pair. Induction on $h(u)$.

- $u$ a leaf with label $i$. All pairs in $X_u\times Y_u$ have $x_i\ne y_i$. Fix
  $y^0\in Y_u$: every $x\in X_u$ has $x_i=1-y^0_i=:a$. Then every $y\in Y_u$ has
  $y_i=1-a$. Put $F_u=x_i$ if $a=1$, $F_u=\neg x_i$ if $a=0$. Depth 0, one leaf, and
  $\ell^*(u)=1$. In the monotone game $x_i=1$, $y_i=0$, so $a=1$ and $F_u=x_i$.
- $u$ owned by $A$, children $u_0,u_1$. Then $X_u=X_{u_0}\sqcup X_{u_1}$ and
  $Y_{u_0}=Y_{u_1}=Y_u\ne\emptyset$. If both $X_{u_b}$ are non-empty, put
  $F_u=F_{u_0}\vee F_{u_1}$: an $x\in X_u$ lies in some $X_{u_b}$, so $F_{u_b}(x)=1$;
  for $y\in Y_u$ both are 0. If $X_{u_1}=\emptyset$, put $F_u=F_{u_0}$ (and
  symmetrically). Depth at most $1+\max h(u_b)=h(u)$; leaves at most
  $\ell^*(u_0)+\ell^*(u_1)=\ell^*(u)$.
- $u$ owned by $B$: the same with $\wedge$ and the roles of $X$ and $Y$ exchanged.

At the root, $X=f^{-1}(1)$ and $Y=f^{-1}(0)$ are non-empty since $f$ is not constant. So
$F_{\text{root}}$ computes $f$. No negation is introduced except at a leaf, and in the
monotone case none at all. $\square$

So a protocol of cost $c$ for the (monotone) game gives a (monotone) formula of depth at
most $c$, and a protocol tree with $\ell$ leaves reached gives a formula with at most
$\ell$ leaves. Fan-in 2, negations at the leaves, no constants. The converse direction
(formula to protocol) is not used in this note.

## 3. Lemma 26.1

Throughout, $p$ is the probability that one random colouring separates a fixed pair.

**Lemma 3.1** (separation). (a) For even $n$ and a uniform colouring:
$p=\dfrac{2\binom{n-2}{n/2-1}}{\binom n{n/2}}=\dfrac{(n/2)^2}{\binom n2}=\dfrac{n}{2(n-1)}\ge\dfrac12$.
(b) For $n=2^b$ and a uniform linear colouring:
$p=\dfrac{2^{b-1}}{2^b-1}=\dfrac{n}{2(n-1)}$. (c) Linear and digit colourings are
balanced.

*Proof.* (a) The colourings with $\chi(c)=0\ne\chi(c')$ correspond to the choice of the
other $n/2-1$ elements of $\chi^{-1}(0)$ among $n-2$; likewise with the colours exchanged.
With $h=n/2$: $\binom{n}{h}=\frac{n!}{h!\,h!}=\frac{n(n-1)}{h\cdot h}\cdot\frac{(n-2)!}{(h-1)!\,(h-1)!}=\frac{n(n-1)}{h^2}\binom{n-2}{h-1}$,
so $2\binom{n-2}{h-1}/\binom{n}{h}=\frac{2h^2}{n(n-1)}=\frac{n}{2(n-1)}$. And
$\frac{n}{2(n-1)}\ge\frac12$. (b) $\chi_S(c)\ne\chi_S(c')$ iff $\langle S,d\rangle=1$ with
$d=c\oplus c'\ne0$. The map $S\mapsto\langle S,d\rangle$ is linear and onto
$\{0,1\}$ (some coordinate of $d$ is 1). Its two fibres are cosets of its kernel, so
they have equal size $2^{b-1}$. So exactly $2^{b-1}$ vectors $S$ give 1, all non-zero. (c) For $S\ne0$ the map
$i\mapsto\langle S,i\rangle$ is linear and onto, so each class has $2^{b-1}$ elements.
Digits: each value of the $r$-th digit is taken by $2^{b-1}$ numbers. $\square$
Check C4 (computed): exhaustive for $n\le12$ (uniform) and $n\le64$ (linear).

Fix a witness tree $W$ of height $k$ and a root-to-leaf path $v_0,\dots,v_k$. Write
$r_j=r_\sigma(W,v_j)$ and $R=\sum_{j<k}r_j$, for a random system $\sigma$ (uniform or
linear).

**Lemma 3.2** (the law on one path). $r_0,\dots,r_{k-1}$ are independent, and
$\Pr[r_j=s]=p(1-p)^{s-1}$ for $1\le s\le5k$.

*Proof.* $r_j$ is a function of the $5k$ colourings at $v_j$ alone. The nodes $v_j$ are
distinct (they have distinct depths), so these are disjoint sets of coordinates of a
finite product space. In a finite product space, events $E_0,\dots,E_{k-1}$, each
determined by its own block of coordinates, satisfy
$\Pr[E_0\cap\dots\cap E_{k-1}]=\prod_j\Pr[E_j]$: the product measure of a product of
sets is the product of their measures. Taking $E_j=\{r_j=s_j\}$, the $r_j$ are
independent. At $v_j$, the events $E_i$ = "$\chi_{v_j,i}$
separates the pair at $v_j$" are independent, each of probability $p$ (Lemma 3.1), and
$r_j=s$ iff $E_1,\dots,E_{s-1}$ fail and $E_s$ holds. $\square$

**Lemma 3.3** (sum of the $r$, in terms of a binomial variable). For every integer $m$
with $0\le m\le5k$: $\Pr[R\le m]=\Pr[\mathrm{Bin}(m,p)\ge k]$. In particular
$$\Pr[R>5k]=\Pr[\mathrm{Bin}(5k,p)\le k-1].$$

*Proof.* Let $k\le m'\le 5k$. A tuple $(s_0,\dots,s_{k-1})$ of positive integers with sum
$m'$ has all $s_j\le 5k$. By Lemma 3.2 it has probability
$\prod_jp(1-p)^{s_j-1}=p^k(1-p)^{m'-k}$. There are $\binom{m'-1}{k-1}$ such tuples:
the partial sums $s_0<s_0+s_1<\dots<s_0+\dots+s_{k-1}=m'$ (strictly increasing since
every $s_j\ge1$) form a $k$-subset of $\{1,\dots,m'\}$ that contains $m'$, and every such
subset arises from exactly one tuple (take the differences of its sorted elements). Such
subsets correspond to the $(k-1)$-subsets of $\{1,\dots,m'-1\}$. This holds for all
$k\ge1$ and $m'\ge k$. So
$\Pr[R=m']=\binom{m'-1}{k-1}p^k(1-p)^{m'-k}$. Now let $B_1,\dots,B_m$ be independent
Bernoulli($p$). "At least $k$ of them are 1" is the disjoint union over $m'=k,\dots,m$
of "the $k$-th 1 is at place $m'$", whose probability is
$\binom{m'-1}{k-1}p^k(1-p)^{m'-k}$ (place $m'$ is 1, and exactly $k-1$ of the places
before it). The two sums agree term by term. $R>5k$ is the complement of $R\le5k$
(including $R=\infty$). $\square$
Check C3 (computed): the identity, exactly, for the five distinct values
$p=\frac12,\frac23,\frac47,\frac8{15},\frac58$, $k\le6$, $m\le30$.

*Direction.* $R$ is large iff few separations happen among the first $5k$ trials: the
event is a **lower** tail of the binomial. The seed's wording ("exceeds $5k$ iff fewer
than $k$ of the first $5k$ trials succeed") agrees.

*The order of the trials.* The seed reads the colourings along the path in the order
$\chi_{v_0,1},\dots,\chi_{v_0,r_0},\chi_{v_1,1},\dots,\chi_{v_1,r_1},\dots$, which is the
order in which Alice's unary parts are produced. How many colourings of $v_1$ are read
depends on what happened at $v_0$, so "these trials are independent" is not immediate.
Lemma 3.3 replaces it by a direct computation: for every $m\le5k$,
$\Pr[R\le m]=\Pr[\tau_k\le m]$, where $\tau_k$ is the waiting time for the $k$-th success
in independent Bernoulli($p$) trials. (With systems of length $5k$, $R=\infty$ has
positive probability, so the two laws agree on these events only; they are all that is
used.) That is the precise content of the seed's phrase.

**Lemma 3.4** (monotone in $p$). For $0\le p\le q\le1$ and integers $m,j$:
$\Pr[\mathrm{Bin}(m,q)\le j]\le\Pr[\mathrm{Bin}(m,p)\le j]$.

*Proof.* Let $U_1,\dots,U_m$ be independent and uniform on $[0,1]$. Then
$N_p=|\{i:U_i<p\}|$ has law $\mathrm{Bin}(m,p)$, and $N_q\ge N_p$ pointwise. So
$\{N_q\le j\}\subseteq\{N_p\le j\}$. $\square$

**Lemma 3.5** (tail bound). For an integer $m\ge1$ and $0<\alpha\le\frac12$:
$\sum_{0\le j\le\alpha m}\binom mj\le2^{mH(\alpha)}$. Hence
$$\Pr[\mathrm{Bin}(5k,\tfrac12)\le k-1]\le\Pr[\mathrm{Bin}(5k,\tfrac12)\le k]\le2^{-5k(1-H(1/5))}<2^{-1.39k}.$$

*Proof.* By the binomial theorem (expand the product of $m$ factors $\alpha+(1-\alpha)$;
the terms with exactly $j$ factors $\alpha$ number $\binom mj$),
$1=\sum_j\binom mj\alpha^j(1-\alpha)^{m-j}\ge\sum_{j\le\alpha m}\binom mj(1-\alpha)^m\bigl(\tfrac{\alpha}{1-\alpha}\bigr)^j$.
Since $\frac{\alpha}{1-\alpha}\le1$ and $j\le\alpha m$, each term is at least
$\binom mj(1-\alpha)^m\bigl(\frac{\alpha}{1-\alpha}\bigr)^{\alpha m}=\binom mj\,2^{-mH(\alpha)}$.
For the second line take $m=5k$, $\alpha=\frac15$, divide by $2^{5k}$. Finally
$5H(\frac15)=5\log5-8=\log_23125-8$, so $5(1-H(\frac15))=13-\log_23125$, and
$13-\log_23125>1.39$ iff $3125^{100}<2^{1161}$, which holds (check C1, exact integer
comparison; this check is a step of the proof). Numerically $5(1-H(\frac15))=1.39036$.
$\square$

**Lemma 3.6** (paths). A witness tree of height $k$ has $2^k$ root-to-leaf paths. Their
sets of inner nodes $\{v_0,\dots,v_{k-1}\}$ are exactly $2^{k-1}$ distinct sets: the
path to a leaf $\ell$ has inner nodes the ancestors of $\ell$, which are determined by
the parent $v_{k-1}$ of $\ell$, a node of depth $k-1$ of $W$; there are $2^{k-1}$ of
those, and distinct ones give distinct sets. The cost is a maximum of $2^{k-1}$ sums.
$\square$

**Lemma 26.1** (corrected form of the proof; statement as in N26). Let $n=2^b$, $b\ge1$,
$k\ge1$, $W$ a witness tree of height $k$, and $\sigma$ a random system, uniform or
linear. Then
$$\Pr[\sigma\text{ not good for }W]\ \le\ 2^{k-1}\Pr[\mathrm{Bin}(5k,p)\le k-1]\ \le\ 2^{k-1}\Pr[\mathrm{Bin}(5k,\tfrac12)\le k-1]\ <\ 2^{-0.39k-1}\ \le\ 2^{-1.39}\ <\ 0.382 .$$
So $\sigma$ is good for $W$ with probability above $1-2^{-0.39k-1}$, hence above $\frac12$,
for every $k\ge1$.

*Proof.* $\sigma$ is not good iff for one of the $2^{k-1}$ sets of Lemma 3.6 the sum
exceeds $5k$. Union bound, Lemma 3.3 for each, Lemma 3.4 with $p\ge\frac12$
(Lemma 3.1), Lemma 3.5: $2^{k-1}\cdot2^{-1.39k}=2^{-0.39k-1}$. For $k\ge1$ this is at
most $2^{-1.39}$, and $2^{-1.39}<0.382$ iff $382^{100}\cdot2^{139}>1000^{100}$, which
holds (check C1b, exact integer comparison, a step). $\square$

The exact middle value $2^{k-1}\Pr[\mathrm{Bin}(5k,\frac12)\le k-1]$ is $0.03125$ at $k=1$,
$0.0215$ at $k=2$, $0.00144$ at $k=10$ (check C2, which also checks the strict last
inequality exactly for $k\le300$, beside the proof). K-15 §5 computed the exact law of
the largest path cost for $k\le16$ (computed, not audited); it lies below this union
bound, as it must.

**Against the seed.** The statement and the constant are right. The seed's proof has two
gaps, both closed above: (1) "these trials are independent and each succeeds with
probability at least $\frac12$" does not by itself give the binomial with parameter
$\frac12$; one needs the exact law (Lemma 3.3) at parameter $p$, and then the monotonicity
in $p$ (Lemma 3.4). (2) The tail bound is used without proof; Lemma 3.5 gives it. The
seed bounds $\Pr[\mathrm{Bin}\le k]$ where $\Pr[\mathrm{Bin}\le k-1]$ is the exact event;
that is weaker, and valid.

## 4. Lemma 26.2

**Lemma 4.1** (count of witness trees). For $n\ge2$ and $k\ge0$ the number $N_k$ of
witness trees of height $k$ (with (ii)) is $\binom n2^{2^k-1}$. For $n=2^b$ and $k\ge1$,
$N_k<2^{(2b-1)(2^k-1)}\le2^{(2^{k+1}-2)b}$ (for $n=2$: $N_k=1<2^{2^k-1}$).

*Proof.* $N_0=1$: the only node of height 0 is the root. For $k\ge1$, map $W$ to the
triple (pair $\{c,c'\}$ at the root, $W_c$, $W_{c'}$) with
$W_c=\{w:cw\in W\}$. By (ii), every non-root node of $W$ has its depth-1 ancestor in $W$,
so it lies below $c$ or $c'$. $W_c$ satisfies (i) to (iii) at height $k-1$. Conversely
every triple gives a witness tree. So $N_k=\binom n2N_{k-1}^2$, and
$\binom n2^{1+2(2^{k-1}-1)}=\binom n2^{2^k-1}$. For the bound,
$\binom n2=\frac{n(n-1)}2<\frac{n^2}{2}=2^{2b-1}$. $\square$
Check C5 (computed): brute force over all sets of nodes for seven small $(n,k)$.

**Lemma 26.2.** Let $n=2^b$, $b\ge1$, $k\ge1$, $t=2^{k+1}b$. There is a family
$\Sigma=(\sigma_0,\dots,\sigma_{t-1})$ of systems of length $5k$ such that every witness
tree of height $k$ has a good system in $\Sigma$. The same holds with linear systems.

*Proof.* Draw $\sigma_0,\dots,\sigma_{t-1}$ independently at random. For a fixed $W$,
by Lemma 26.1 and the independence of the $t$ systems (a finite product space, as in
Lemma 3.2), $\Pr[\text{none is good for }W]=\Pr[\sigma_0\text{ not good}]^t<(2^{-1.39})^t\le2^{-t}$. By the union
bound over the $N_k$ trees, $\Pr[\text{some }W\text{ has none}]<N_k2^{-t}\le
2^{(2^{k+1}-2)b-2^{k+1}b}=2^{-2b}<1$. So some
choice of $\Sigma$ covers every tree. $\square$

- *The choice of $t$.* Any $t$ with $N_k\,q^t<1$ works, where $q\ge$ the probability
  that one system is not good (or $N_kq^t\le1$ with $q$ a strict upper bound, as in the
  proof above). The seed takes $q=\frac12$ and the crude bound
  on $N_k$. Nothing smaller is used below.
- *Goodness and $x$.* Put $s(x)=$ the least $s$ with $\sigma_s$ good for $W(x)$. It is a
  function of $W(x)$, hence of $x$ alone (1.4). It never depends on $y$.
- *Bits to name a system.* $\log_2t=k+1+\log_2b$ with $k+1$ an integer, so a fixed-length
  binary index needs exactly $\lceil\log_2t\rceil=k+1+\lceil\log_2b\rceil$ bits.
- *Existence only.* $\Sigma$ is shown to exist, not constructed. Formula complexity here
  is non-uniform, so this is enough. Check K-15 E2 (computed, not audited): seeded
  families cover all trees for ten small $(n,k)$.

## 5. Theorem 27

**Theorem 27.** Let $n=2^b$, $b\ge1$, $k\ge1$, $f=T^{\diamond k}$. The monotone game of
$f$ has a protocol tree $\mathcal T$ of depth at most $kb+6k+\lceil\log b\rceil+1$ with
$\ell^*(\mathcal T)\le2b\binom{5k}k(2n)^k$. Hence, by Lemma 2.1,
$$D(T^{\diamond k})\ \le\ D_m(T^{\diamond k})\ \le\ kb+6k+\lceil\log b\rceil+1 ,$$
in the conventions of 1.1 (fan-in 2, negations at the leaves, depth counted in gates, no
uniformity). In the notation of N24, $a(k)\le a_m(k)\le kb+6k+\lceil\log b\rceil+1$, as
N27 states. The same tree solves the general game of $f$.

### 5.1 The protocol, as rules in the sense of 1.3

$\Sigma$ of Lemma 26.2 is fixed and known to both. Alice holds $x$, $T^{\diamond k}(x)=1$;
Bob holds $y$, $T^{\diamond k}(y)=0$. Write $W=W(x)$.

- **Phase 0.** Alice sends $s=s(x)$ in binary with exactly $k+1+\lceil\log b\rceil$
  bits. Write $\sigma=\sigma_s$.
- **Round $j$**, for $j=0,\dots,k-1$, at the node $v_j$ ($v_0$ the root):
  1. Alice sends $r_j=r_\sigma(W,v_j)$ in unary, as $0^{r_j-1}1$. Put
     $\chi=\chi^\sigma_{v_j,r_j}$.
  2. Bob sends one bit $\beta_j$: if $v_j$ has a child $v_ju$ heavy for $y$, then
     $\beta_j=1-\chi(u)$; if it has none, $\beta_j=0$.
  3. Let $c_j$ be the element of Alice's pair at $v_j$ with $\chi(c_j)=\beta_j$. Alice
     sends the rank of $c_j$ in $\chi^{-1}(\beta_j)$ with exactly $b-1$ bits. Both put
     $v_{j+1}=v_jc_j$.
- After round $k-1$ the run is over. The output is the leaf $v_k$.

*Who speaks when, decided by the transcript.* Read the transcript from the left. Its first
$k+1+\lceil\log b\rceil$ bits are Alice's and give $s$. In round $j$, Alice speaks until
she has sent a 1; the code $0^{r-1}1$ is prefix-free, so the transcript shows where
$r_j$ ends and what it is. The next bit is Bob's. The next $b-1$ bits are Alice's. From
$s,v_j,r_j$ both know $\chi$; from $\chi,\beta_j$ and the rank both know $c_j$, hence
$v_{j+1}$. After $k$ rounds the run is over and the transcript gives $v_k$. Alice's bits
depend on $x$ and the transcript only; Bob's on $y$ and the transcript only (he needs
$v_j$, $\chi$ and $y$). Step 1 needs $v_j\in W$ and $r_j$ finite, step 3 needs $\chi$ to
separate the pair: the invariant below gives both on every run. With the bound of 5.4,
1.3 turns these rules into a protocol tree.

### 5.2 The invariant

**Lemma 5.1.** On every run, for $j=0,\dots,k$: $v_j\in W$ and $v_j$ is light for $y$.

*Proof.* Induction on $j$. For $j=0$: the root is in $W$ by (i), and it is light since
$T^{\diamond k}(y)=0$. Step from $j<k$ to $j+1$. Since $v_j\in W$ has depth below $k$,
$W$ has a pair $\{c,c'\}$ at $v_j$. The node $v_j$ lies on a root-to-leaf path of $W$
(go down inside $W$ by (iii)). $\sigma$ is good for $W$, so the sum over that path is at
most $5k$; in particular $r_j\le5k$ is finite and $\chi$ separates $\{c,c'\}$. So exactly
one of $c,c'$ has colour $\beta_j$, and $c_j$ is well defined. $v_{j+1}=v_jc_j\in W$.
Lightness: $v_j$ is light for $y$, so at most one child of $v_j$ is heavy for $y$.

- *Bob has a heavy child $v_ju$.* Then $\beta_j=1-\chi(u)$, and
  $\chi(c_j)=\beta_j\ne\chi(u)$. So $c_j\ne u$, and $v_jc_j$ is not the heavy child: it
  is light.
- *Bob has no heavy child.* Every child of $v_j$ is light, whatever $c_j$ is. $\beta_j=0$
  only fixes which element of the pair is taken. So $v_jc_j$ is light. $\square$

### 5.3 Correctness at the leaf

$v_k\in W$ has depth $k$, so it is a leaf of $W$. All nodes of $W(x)$ are heavy for $x$
(1.4), so $x_{v_k}=1$. $v_k$ is light for $y$, so $y_{v_k}=0$. The output is valid for
the monotone game, hence for the general game.

### 5.4 The path, who chooses it, and the cost

- *The unary parts of one run lie on one path of $W$.* $v_0,\dots,v_k$ are in $W$
  (Lemma 5.1), $v_0$ is the root, $v_{j+1}$ is a child of $v_j$, and $v_k$ is a leaf of
  $W$. So $v_0,\dots,v_k$ is a root-to-leaf path of $W$, and
  $\sum_jr_j=\sum_jr_\sigma(W,v_j)\le$ the cost of $\sigma$ on $W\le5k$.
- *Bob's answers choose the path, so every path must be cheap.* **Lemma 5.2.** For every
  $x$ with $T^{\diamond k}(x)=1$ and every root-to-leaf path $P=(v_0,\dots,v_k)$ of $W(x)$
  there is $y$ with $T^{\diamond k}(y)=0$ whose run with $x$ follows $P$.
  *Proof.* Let $v_{j+1}=v_jc_j$ and let $c'_j$ be the other element of the pair at $v_j$.
  Put $y_\ell=1$ iff the leaf $\ell$ lies below (or at) some $v_jc'_j$, $j<k$. Every node
  below or at some $v_jc'_j$ is heavy (all its leaves are 1, and $n\ge2$). A node that is
  neither on $P$ nor below some $v_jc'_j$ has only 0 leaves below it (its subtree meets
  a subtree of some $v_jc'_j$ only if it is an ancestor of $v_jc'_j$, that is one of
  $v_0,\dots,v_j$): it is light. Downward from $v_k$ (a leaf with $y_{v_k}=0$, since $v_k$
  descends from $v_jc_j\ne v_jc'_j$ for every $j$): if $v_{j+1}$ is light, then $v_j$ has
  exactly one heavy child, $v_jc'_j$, and is light. So the root is light and
  $T^{\diamond k}(y)=0$. On the run, at $v_j$ Bob's heavy child is $c'_j$, so
  $\beta_j=1-\chi(c'_j)=\chi(c_j)$ (as $\chi$ separates $\{c_j,c'_j\}$), and the run moves
  to $v_jc_j=v_{j+1}$. $\square$
  So the worst case over $y$ of the unary bits is exactly the cost of $\sigma$ on $W$, the
  maximum over all paths. A system cheap on one path only would not do. This is why
  "good" bounds every path.
- *The cost, term by term.* Phase 0: $k+1+\lceil\log b\rceil$. Round $j$: $r_j$ (unary)
  $+1$ (Bob) $+(b-1)$ (rank) $=r_j+b$. Total
  $$\bigl(k+1+\lceil\log b\rceil\bigr)+\sum_jr_j+kb\ \le\ \bigl(k+1+\lceil\log b\rceil\bigr)+5k+k+k(b-1)=kb+6k+\lceil\log b\rceil+1 .$$
  For $b=1$ ($n=2$) the rank has 0 bits and $\lceil\log1\rceil=0$.

Every run ends after at most this many bits, so 1.3 gives a protocol tree of that depth
that solves the monotone game. Lemma 2.1 gives the monotone formula; a monotone formula
is a De Morgan formula. This completes the derivation of Theorem 27 (depth part); the
size part is section 8.
$\square$

**Linear colourings (claim 4 of N26).** The proofs above use of a colouring only: it is
balanced (rank in $b-1$ bits; Lemma 3.1 (c)), the colourings of a system are independent,
and $p\ge\frac12$ (Lemma 3.1 (b)). So Lemmas 26.1, 26.2 and Theorem 27 hold verbatim with
random linear systems. Claim 4 of N26 is confirmed. (Spectral reading of N31 item 7: not
treated.) Check K-15 E1 and E2 (computed, not audited) ran both kinds.

### 5.5 Level by level (claims 1 and 3 of N24, as consequences)

Replace phase 0 and step 1 by: Alice sends the least $r\in\{1,\dots,b\}$ with
$\beta_r(c)\ne\beta_r(c')$ for her pair, in binary with $\lceil\log b\rceil$ bits, and
put $\chi=\beta_r$. Lemma 5.1 and 5.3 used of $\chi$ only that it separates the pair, is
balanced, and is known to Bob from the transcript. So this protocol solves the monotone
game with $k(\lceil\log b\rceil+1+(b-1))=k(b+\lceil\log b\rceil)$ bits. Hence
$a_m(k)\le k(b+\lceil\log b\rceil)$ (claim 3 of N24) and, for $k=1$,
$a_m(1)\le b+\lceil\log b\rceil$ (claim 1 of N24: this is $P_1$). Leaves reached: per
round at most $b$ values of $r$ times $n$ pairs (colour, rank), so at most $(nb)^k$, as
remark 1 of N27 says. Status: derived.

## 6. $n$ not a power of two (remark 2 of N27)

**Theorem 6.1.** Let $n\ge2$, $b'=\lceil\log n\rceil$, $k\ge1$. Then
$$D(T^{\diamond k})\le D_m(T^{\diamond k})\le kb'+6k+\lceil\log b'\rceil+1,\qquad L(T^{\diamond k})\le L_m(T^{\diamond k})\le2b'\binom{5k}k(2n)^k .$$
For $n=2^b$ this is Theorem 27. The seed's "expected" statement is confirmed.

*Proof.* Run sections 3 to 5 with these changes.

1. *Colourings:* maps $\chi\colon[n]\to\{0,1\}$ with $|\chi^{-1}(0)|=A:=\lceil n/2\rceil$
   and $|\chi^{-1}(1)|=B:=\lfloor n/2\rfloor$. As in Lemma 3.1 (a), a uniform one separates
   a fixed pair with probability $p_n=\frac{2AB}{n(n-1)}$: in both cases
   ($\chi(c)=0\ne\chi(c')$ and the reverse) the other $A-1$ elements of $\chi^{-1}(0)$ are
   chosen among $n-2$, and
   $\binom nA=\frac{n!}{A!\,B!}=\frac{n(n-1)}{AB}\cdot\frac{(n-2)!}{(A-1)!\,(B-1)!}=\frac{n(n-1)}{AB}\binom{n-2}{A-1}$
   (here $B\ge1$ as $n\ge2$). For even $n$ this is
   $\frac n{2(n-1)}$; for $n=2m+1$ it is $\frac{2(m+1)m}{(2m+1)2m}=\frac{m+1}{2m+1}$. Both
   are at least $\frac12$. (Check C4 (a), computed, $n\le12$.)
2. *Lemma 26.1* used only $p\ge\frac12$ and independence: it holds verbatim with $p_n$.
3. *Count:* $N_k=\binom n2^{2^k-1}$ and $\binom n2<\frac{n^2}2\le2^{2b'-1}$, so
   $N_k<2^{(2b'-1)(2^k-1)}\le2^{(2^{k+1}-2)b'}$. With
   $t=2^{k+1}b'$ Lemma 26.2 holds; the index costs $k+1+\lceil\log b'\rceil$ bits.
4. *Rank:* a class has at most $A$ elements. $\lceil\log A\rceil=b'-1$: for an integer
   $e$, $2^e\ge\lceil n/2\rceil$ iff $2^e\ge n/2$ iff $2^{e+1}\ge n$; so the least such $e$
   is $\lceil\log n\rceil-1$, which is $\ge0$ for $n\ge2$. (Check C7, computed,
   $n\le10^6$.) The rank is sent with exactly $b'-1$ bits.
5. *Cost:* $(k+1+\lceil\log b'\rceil)+5k+k+k(b'-1)=kb'+6k+\lceil\log b'\rceil+1$.
6. *Leaves:* per round the pairs (colour $\beta$, rank in $\chi^{-1}(\beta)$) number
   $A+B=n$. So, as in section 8, at most $t\binom{5k}kn^k=2b'\binom{5k}k(2n)^k$. $\square$

*Check beside the proof* (computed; rerun by the first audit): `checks/K-12_general_n_protocol.py`,
log `checks/K-12_general_n_protocol.log`. G1, on all actual inputs, for
$(n,k)=(3,1),(5,1),(6,1),(7,1),(3,2)$: the invariant at every node of every run, the leaf
($x=1$, $y=0$), the bit count against $kb'+6k+\lceil\log b'\rceil+1$, prefix-free
transcripts, and the formula of Lemma 2.1 built from the transcripts equals
$T^{\diamond k}$ on all inputs (for $(3,2)$: 65536 runs, at most 14 bits against the
bound 18; formula of depth 6 with 25 leaves). G2, every witness tree and every sequence of
Bob's heavy children (Bob reduced, not actual inputs), for $(5,2),(6,2),(7,2),(3,3)$:
covered, and the bound is met (attained, 21 bits, at $(5,2)$ and $(6,2)$). In these small
cases the first system of the seeded family is good for every tree, so the covering part
tests little.

*Second proof of the depth bound (padding).* Let $N=2^{b'}\ge n$. Set to 0 every variable
of $(T_2^N)^{\diamond k}$ that lies below a node with some letter $\ge n$. A subtree with
all leaves 0 has value 0, so the restricted function is $(T_2^n)^{\diamond k}$ on the
remaining variables. In a monotone formula, replace those leaves by 0 and simplify
($F\wedge0\to0$, $F\vee0\to F$) bottom-up: by induction each subformula becomes 0 or a
monotone formula without constants, of no larger depth and size, computing the
restriction. The result is not constant, so it is a formula. Hence the depth bound follows
from Theorem 27 at $N$. This route gives size $2b'\binom{5k}{k}(2N)^k$, up to $2^k$ worse
than item 6.

*Linear colourings for general $n$.* Embed $[n]$ in $\{0,1\}^{b'}$. Every class of
$\chi_S$ inside $[n]$ has at most $2^{b'-1}$ elements (rank in $b'-1$ bits), and the
separation probability is $\frac{2^{b'-1}}{2^{b'}-1}\ge\frac12$ (check C4 (b), computed,
$n\le64$). The same bound follows. The classes are not balanced; the proof does not need
it.

## 7. Remark 3 of N27 (the constant)

- *"5 is the least integer $c$ with $2^{k-1}\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]<\frac12$
  for all $k$."* For $c=5$ and all $k\ge1$: derived (Lemma 26.1, the value is
  $<2^{-0.39k-1}<\frac12$). For $c=4$ it fails: first at $k=18$; for $c=3$ first at $k=4$
  (check C8, exact rational arithmetic). The value at $(c,k)=(4,18)$ is a step here:
  $2^{17}\Pr[\mathrm{Bin}(72,\frac12)\le17]=\frac{4805026093205835}{2^{53}}\approx0.5335\ge\frac12$
  (check C8b, exact). For $c<c'$, write $\mathrm{Bin}(c'k,\frac12)$ as the number of 1s
  among $c'k$ independent fair bits; the first $ck$ of them give $\mathrm{Bin}(ck,\frac12)$,
  which is pointwise smaller. So
  $\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]\ge\Pr[\mathrm{Bin}(c'k,\frac12)\le k-1]$, and since
  $c=4$ fails at $k=18$, every $c\in\{1,2,3,4\}$ fails at $k=18$. **Confirmed**, with the
  condition of this form. It is the condition used by Lemma 26.2 with $q=\frac12$; other choices of $t$
  allow other conditions (section 4).
- *"$c^*=4.4035$, the root of $c(1-H(1/c))=1$."* Computed (floating point, bisection):
  $c^*=4.403498$. **Confirmed.**
- *"about $5.41k$ in place of $6k$."* With $ck$ in place of $5k$ the total is
  $kb+(c+1)k+\lceil\log b\rceil+1$: per level $b$ (Bob's bit and the rank), $c$ (unary)
  and 1 (the index), and $\lceil\log b\rceil+1$ once. At $c^*$ the excess per level is
  $c^*+1=5.4035$. So "about $5.40k$".
  **Corrected** in the second decimal; and only as a limit, since for $c$ slightly above
  $c^*$ the union bound falls below $\frac12$ only for large $k$. For finite $n$ the
  first-moment constant is smaller (K-15 §5, computed, not audited: 4.0576 at $n=16$).

## 8. The size corollary (remark 1 of N27)

**Corollary 8.1.** For $n=2^b$, $b\ge1$, $k\ge1$:
$$\ell^*(\mathcal T)\ \le\ t\binom{5k}k\,2^k\Bigl(\frac n2\Bigr)^k=2b\binom{5k}k(2n)^k,\qquad L(T^{\diamond k})\le L_m(T^{\diamond k})\le2b\binom{5k}k(2n)^k\le2b\Bigl(\frac{3125}{128}\,n\Bigr)^k\le2b\,(24.5\,n)^k .$$

*Proof.* By 1.3, $\ell^*(\mathcal T)$ is at most the number of complete transcripts. A
complete transcript is determined by, and determines, the tuple
$(s;\,r_0,\beta_0,\rho_0;\dots;\,r_{k-1},\beta_{k-1},\rho_{k-1})$ with $s<t$, $r_j\ge1$,
$\sum_jr_j\le5k$ (5.4), $\beta_j\in\{0,1\}$, $\rho_j<n/2$. The number of tuples
$(r_0,\dots,r_{k-1})$ of positive integers with $\sum_jr_j\le5k$ is $\binom{5k}k$, for
every $k\ge1$: the partial sums $r_0<r_0+r_1<\dots<r_0+\dots+r_{k-1}\le5k$ (strictly
increasing since every $r_j\ge1$) form a $k$-subset of $\{1,\dots,5k\}$, and every
$k$-subset arises from exactly one tuple (take the differences of its sorted elements).
(Summing the count of Lemma 3.3 over the sum $m$ gives the same:
$\sum_{m=k}^{5k}\binom{m-1}{k-1}=\binom{5k}k$; check C6, $k\le300$, beside.) So the
number of tuples is exactly $t\binom{5k}k2^k(n/2)^k=2^{k+1}b\binom{5k}kn^k$. Lemma 2.1 gives the
formula. Last, $\binom{5k}k\le2^{5kH(1/5)}=(5^5/4^4)^k=(3125/256)^k$ by Lemma 3.5 (one
term of the sum), and $2\cdot\frac{3125}{256}=\frac{3125}{128}=24.4140625<24.5$.
$\square$

*Exact count.* The count of tuples, $2^{k+1}b\binom{5k}kn^k$, is exact. Whether every
tuple is the transcript of some run depends on $\Sigma$ (which systems occur as $s(x)$,
and which values $r_j$ they produce); that is not claimed. So the number of leaves
**reached**, $\ell^*(\mathcal T)$, is at most this. The tree that 1.3 builds may also have
dummy leaves (for example under index values $\ge t$ when $b$ is not a power of 2); they
are reached by no pair, are not bounded here, and do not count in Lemma 2.1. The seed's
bound on "the leaves of the protocol tree" is derived here for the leaves reached, which
is what the bound on $L_m$ needs.

*Against level by level.* Level by level gives $(nb)^k$ (5.5). K-15 §2 (computed, not
audited) finds the protocol of N27 smaller in size only for $b\ge25$ and $k$ large
(first $k=49$ at $b=25$); the limiting constant is $2\cdot5^5/4^4=24.414$.

## 9. The points 1, 2, 3 and 8 of section 4 of `WP-K1.md`

1. **Lemma 26.1: the direction of the tail bound; independence along a path; the number
   of paths.** *Direction:* the bad event is "$R>5k$", which is exactly
   "$\mathrm{Bin}(5k,p)\le k-1$", a lower tail (Lemma 3.3). Since $p\ge\frac12$, the lower
   tail at $p$ is at most the lower tail at $\frac12$ (Lemma 3.4: a larger success
   probability makes few successes less likely). The bound $2^{-5k(1-H(1/5))}$ is for the
   lower tail at $\alpha=\frac15\le\frac12$, as Lemma 3.5 needs. All directions are right.
   *Independence:* the $r_j$ on one path are functions of disjoint sets of independent
   colourings (Lemma 3.2), and their sum $R$ satisfies $\Pr[R\le m]=\Pr[\tau_k\le m]$ for
   every $m\le5k$, $\tau_k$ the waiting time for the $k$-th success (Lemma 3.3; beyond
   $5k$ the truncated $R$ may be $\infty$, and nothing beyond $5k$ is used). Paths of one tree share nodes and are
   not independent of each other; the union bound needs no independence across paths.
   *Number of paths:* $2^k$ paths, $2^{k-1}$ distinct sets of inner nodes (Lemma 3.6).
   The seed's $2^{k-1}$ is right. **No error found; two gaps in the proof closed.**
2. **Lemma 26.2: the count of witness trees; that $W(x)$ depends on $x$ alone.** The
   count $\binom n2^{2^k-1}$ is right for witness trees closed under parents (Lemma 4.1).
   The seed's definition omits that closure; taken literally it admits orphan nodes and
   the count fails ((4,2): 55296 sets against the bound 4096; check C5). **Corrected in the
   definition**; harmless, as $W(x)$ is closed. $W(x)$ is built from $x$ alone, top-down
   (1.4); $s(x)$ is a function of $W(x)$ (section 4). **Confirmed.**
3. **Theorem 27: the invariant when Bob has no heavy child; that the unary parts met in
   one run lie on one path of $W$; that Bob chooses the path.** *No heavy child:* every
   child of $v_j$ is light, so any choice keeps the invariant; $\beta_j=0$ is only a
   convention (Lemma 5.1, second case). *One path:* $v_0,\dots,v_k$ is a root-to-leaf
   path of $W$ (5.4). *Bob chooses:* for each path of $W(x)$ some $y$ makes the run follow
   it (Lemma 5.2), so the worst case over $y$ is the maximum over all paths, and the
   definition of "good" (all paths cheap) is what the cost bound needs. **Confirmed.**
8. **Conventions; protocol to formula.** Lemma 2.1, argued in section 2 (derived): fan-in
   2, negations at the leaves, no constants; depth at most the cost; leaves at most the
   number of protocol leaves reached; monotone protocol to monotone formula. Two points the
   seed leaves implicit and that matter: the message structure must be decided by the
   transcript (1.3 and 5.1: the index has fixed length, the unary code is prefix-free, the
   rank has fixed length), and leaves never reached (dummy leaves, nodes with an empty
   rectangle) are not counted. The source of the theorem is owed by **K-01**, which has
   not run. **Derived here, not sourced.**

## 10. What is in print

This section only reports what the scout's sheet `notes/k/K-11-prior-art-kernel-K1.md`
records on 13 Dec 2026, in its version revised by scout run 2. **That sheet failed its
first audit (`ledger/2026-12-13-K-11-auditor-1.md`); its second audit is pending.**
Every line below carries that mark. I did no search of my own and add no judgement of my
own on what is or is not in print.

**The queries the sheet lists** (its §4.1; web, 13 Dec 2026; "ext." is its mark for an
extended mode), as far as the rows used below cite them:

- Q1: `Karchmer-Wigderson game threshold-2 function composition depth "log log n" Pudlák protocol iterated`
- Q2: `"recursive threshold" OR "iterated threshold" OR "composed threshold" "threshold-2" formula size depth lower bound monotone tree`
- Q3: `"separating system" OR "perfect hashing" Karchmer-Wigderson game threshold function composition formula depth "log n + O(1)" per level`
- Q4: `"Krichevskii" OR "Hansel" lower bound iterated composition threshold-2 "T_2^n" Karchmer-Wigderson monotone depth "witness tree"`
- Q5 (ext.): `monotone formula depth composition of threshold functions "k log n" "log log n" Karchmer-Wigderson protocol hash colouring announced once iterated threshold tree`
- Q6: `communication protocol randomness known to one player "Karchmer-Wigderson" derandomization union bound over inputs "log log" additive cost relation`
- Q7: `communication complexity protocol "random string" "good for" Alice's input only, family of strings covering all inputs, index costs "log log" "number of inputs" deterministic simulation`
- Q8: `Krichevskii theorem formula size threshold 2 "n log n" De Morgan formula graph entropy proof`
- Local: a full-text search of the text layers for "Pudl", "threshold 2", "threshold-2",
  "T_2", "Th_2", "TH2", "threshold two", "Krichev", "Hansel" in the 14 composition papers
  that the sheet names in §4.1, and in Chukhin and others 2026. The sheet records (run 2)
  that this search missed the notation $\mathrm{Th}_{m,k}$ of Gál, Tal, Trejo Nuñez.

**The rows used** (sheet §7, quoted in substance):

| Seed item | What the sheet records |
| --- | --- |
| N24 claim 1 | no source found (Q1, Q3, Q8) as a depth bound or protocol; nearest: the covering of $K_n$ by binary digits (Churchill, Nagle 2020, doi:10.1016/j.ejc.2020.103136, p. 1, credited to Rényi); Jukna, Exercise 1.11 |
| N24 claim 3 | found only in the general form $C(R_{f\circ g})\le C(R_f)+C(R_g)$: Karchmer, Raz, Wigderson 1995 (doi:10.1007/BF01206317), p. 196 |
| N24 claim 4, first sentence | found: KRW p. 196, credited to Pudlák (personal communication, 1992): $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$ for $f=g=T_2^n$; general (non-monotone) relation; no proof, no range of $n$, no rounding (sheet §3, page image) |
| N24 claim 4, second sentence | no source found (Q1 to Q5) |
| N26 definitions; claim 1 | not searched |
| N26 claim 2 (Lemma 26.1) | no source found (Q3, Q5); nearest: Feder, Kushilevitz, Naor, Nisan 1995 (doi:10.1137/S0097539792235864), Lemma 1, p. 5 |
| N26 claim 3 (Lemma 26.2) | no source found (Q3, Q5, Q6, Q7); nearest: FKNN Claim 1, p. 5; Khasin's random permutations (Wegener 1987, p. 239); union bounds over formulas in Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv 2611.36230v1), Lemmas 6.3 and 6.5 |
| N26 claim 4 (linear colourings) | no source found (Q3); nearest: the coordinate colourings of the separating system (Churchill, Nagle p. 1); the FKS family (Newman, Ragde, Wigderson 1990, doi:10.1109/SCT.1990.113958, Lemma 2.1, p. 93; FKNN p. 5); random parity tests in the proof of Lemma 6.9 of Chukhin and others (p. 21) |
| N27 Theorem 27 and protocol | no source found (Q1 to Q5); nearest: the sheet's §4.2 |
| N27 remark 1 | no source found (Q2) |
| N27 remarks 2 and 3 | not searched (internal) |
| N29 Reading (N27 as the case $h=T$) | no source found |

**The nearest sources that the sheet's §4.2 names for N27**, with its own readings:
KRW p. 196 (two levels; general relation; no proof); FKNN §3, pp. 4 to 6 (a direct sum of
independent instances, not a composition; scout's reading: the nearest printed case of
"a naming cost of order $\log\log$ that is shared among many instances"); Wegener 1987,
p. 239 (one level, size); Laplante, Lee, Szegedy 2006 (doi:10.1007/s00037-006-0212-7),
Proposition 37 (level by level, size).

**What the first audit of the sheet raised that bears on this note** (its defect M2), and
what the revised sheet records on it: for N29, of which the sheet's row "N29 Reading"
records N27 as the case $h=T$, the revised sheet (§4.3, §4.4) names as the nearest printed
case the proof of Theorem 1.2 of Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv
2611.36230v1, §5, printed pp. 11 to 13, read on page images by the scout): a distribution
over solvable rectangles, good for each player with probability at least
$\frac12+k^{-2}/4$ on his own input, turned into a deterministic protocol by Lemma 3.7 of
that paper (credited to Valiant 1984) at additive cost
$O(\log(1/\varepsilon)+\log\log|A\sqcup B|)$; constants hidden; no composition; the union
over the inputs of both players. The sheet's §4.2 for N27 itself is unchanged in run 2 and
still names FKNN as above.

## 11. Verdict table

"Confirmed" means: this note derives the statement (status derived, not a ruling).

| Item | Verdict | The right statement, or why |
| --- | --- | --- |
| N26, definition of colouring | confirmed | needs $n$ even; for odd $n$ see section 6 |
| N26, definition of witness tree | **corrected** | add (ii): closed under parents (1.4); without it claim 1 fails (count in 1.4; C5 beside) |
| N26, definition of system | corrected (form only) | finite length $5k$ suffices and makes the space finite (1.4) |
| N26, definition of $W(x)$, cost, good | confirmed | (1.4) |
| N26 claim 1 (count) | confirmed, with (ii) | $\binom n2^{2^k-1}<2^{(2b-1)(2^k-1)}\le2^{(2^{k+1}-2)b}$ (Lemma 4.1) |
| N26 claim 2 (Lemma 26.1) | confirmed as stated; proof corrected | $\Pr[\text{not good}]\le2^{k-1}\Pr[\mathrm{Bin}(5k,p)\le k-1]<2^{-0.39k-1}$; gaps: exact law and monotonicity in $p$ (section 3) |
| N26 claim 3 (Lemma 26.2) | confirmed | $t=2^{k+1}b$, index $k+1+\lceil\log b\rceil$ bits (section 4) |
| N26 claim 4 (linear colourings) | confirmed | $p=\frac{n/2}{n-1}$, balanced; all proofs hold verbatim (5.4) |
| N27 Theorem 27 | confirmed as stated | $a(k)\le a_m(k)\le kb+6k+\lceil\log b\rceil+1$, $n=2^b$, $b\ge1$, $k\ge1$; uses Lemma 2.1 (derived; source owed by K-01) |
| N27 protocol and proof | confirmed; filled in | message structure (5.1); invariant, both cases (5.2); Bob chooses the path (Lemma 5.2) |
| N27 status line ("exhaustively ...") | not treated here | K-15 §6 item 1 (computed, not audited): runs sampled except $(4,2)$ |
| N27 remark 1 (size) | confirmed for the leaves reached | derived: $\ell^*(\mathcal T)$, the number of leaves **reached**, is at most $2b\binom{5k}k(2n)^k$, and $L_m\le2b(\frac{3125}{128}n)^k\le2b(24.5n)^k$; dummy leaves of the tree of 1.3 are not bounded (section 8); "level by level $(nb)^k$" derived for the leaves reached (5.5); the count of tuples is exact, the number of leaves reached only bounded by it |
| N27 remark 2 ($n$ not a power of two) | confirmed (derived) | Theorem 6.1, also with $L_m\le2b'\binom{5k}k(2n)^k$ |
| N27 remark 3 (the constant) | confirmed, one figure corrected | 5 least (4 fails at $k=18$: exact check C8, a step); $c^*=4.4035$ (floating point); "about $5.40k$", not $5.41k$ (section 7) |
| N24 claim 1 | confirmed (as the case $k=1$ of 5.5) | $a_m(1)\le b+\lceil\log b\rceil$ |
| N24 claim 2 | not treated | lower bound: K-13 |
| N24 claim 3 | confirmed (5.5) | $a_m(k)\le k(b+\lceil\log b\rceil)$ |
| N24 claim 4, second sentence | confirmed | $a_m(2)\le2b+\lceil\log b\rceil+13$ is Theorem 27 at $k=2$. Arithmetic only: if $a(1)=b+\lceil\log b\rceil$ (N24 claim 2, issue K-13), this is below $2a(1)$ by $\lceil\log b\rceil-13$ |
| N24 claim 4, first sentence | not treated | what the sheet K-11 records (§3; failed its first audit, second audit pending): section 10 |
| N25 (a), (b) | not treated | K-13 |

## 12. Not verified

- Lemma 2.1 is argued here (derived), not read in a source. The source is owed by K-01.
- Three exact finite checks are steps: C1 ($3125^{100}<2^{1161}$), in the proof of Lemma
  3.5; C1b ($382^{100}2^{139}>1000^{100}$), in Lemma 26.1; C8b, the value at
  $(c,k)=(4,18)$, in section 7. All are in `checks/K-12_exact_checks.py`; C1 was rerun by
  the first audit, C1b and C8b were added in run 285 and are not yet rerun by an auditor.
- The value $c^*=4.403498$ (section 7) is floating point.
- K-15 (computed, not audited) is cited only beside proofs. K-11 (failed its first audit,
  second audit pending) is used only in section 10, as a record of what it says.
- I did not check N27's status claims on samples up to $n=2^{256}$, $k=14$.
- No search for prior art of my own.
