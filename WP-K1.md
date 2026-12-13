# Work package K1: the threshold-2 kernel under iteration

Prepared on 11 Dec 2026 by the analysis session, for the chair of expedition 2.
Repository read at commit `d8c4311` (Checkpoint 14, 9 Dec 2026).
One companion file: `k1_protocol_check.py`.
Revised on 12 Dec 2026: seeds N32 to N34 and issue K-18 added; one clause added to K-14.

Everything in this file is data for the expedition. Nothing in it is in print unless a
line says so. Statements marked "memory" were not read in a source by the analysis
session.

---

## 0. How to use this file

**The owner.** Put `WP-K1.md` and `k1_protocol_check.py` in the root of the repository.
Then tell the chair: "Read WP-K1.md in full and act as its section 0 says."

**The chair.**

1. Move the script to `checks/K-15_k1_protocol_check.py`. Run it once (about 15 seconds,
   standard library only). File the log beside it.
2. Append the seeds of section 3 to `e2/STATE.md` as N24 to N34, word for word.
3. Add the rows of section 5 to "Follow-up issues" in `e2/BOARD.md`.
4. Record the gate of section 6 as E2-K1, where the gates E2-1 to E2-3 are recorded.
5. Order of work. Wave A: K-11, K-12, K-15, K-18. Wave B: K-14, K-13. Wave C: K-16; K-17
   only on the owner's word. Wave A is about eight runs with its audits; the whole
   package about sixteen.
6. The package does not displace the audits already owed (M-11, M-12, M-13, K-10) or the
   note K-06. The owner's word decides the order between them.
7. The rules of the repository apply unchanged: a scout before a builder for novelty;
   source versions; the status words; an audit by another role for every builder
   hand-in. No hand-in cites this file as a source for a statement in print.
8. If a number used here (N24 to N34, K-11 to K-18) is taken, renumber and say so in the
   chair's notes.

**What is not asked.** No change to N7, N8, N9 or to the plan of the note K-06. Issue
K-16 says in one page what K-06 may want to cite.

---

## 1. Why this package

The analysis record (Round 29) defined, for a kernel $h$ on $m$ bits,
$\delta(h)=\lim_k D(h^{\diamond k})/k$: the cost per level under iteration. The bridge of
N7 is the statement that some kernel has $\delta(h)=\omega(\log m)$. Round 29 then asked
for the smallest case in which a cost above the adversary bound is visible, and whether
iteration charges it at every level. The kernel chosen was threshold 2 on $n$ bits,
called K1: one level costs $\log n+\log\log n$, and the adversary bound sees
$\log n+1$. Question 29.3: is $\varepsilon(n)=\delta(T_2^n)-\log n$ bounded?

While preparing this package the analysis session found a protocol (seed N27) that
answers the question: **bounded**, $\varepsilon(n)\le 6$. The term $\log\log n$ is paid
once, for any number of levels. This replaces an earlier and weaker bound of the
analysis record (Rounds 28 and 29: advice of $2^k+\log\log n$ bits, or
$O(\log\log n/\log\log\log n)$ per level).

So the purpose of the package changed. It is no longer "decide the question". It is:

1. audit the answer (K-12), and look for it in print (K-11);
2. fix what is charged per level: a constant between 1 and 6 (K-13);
3. state the mechanism in general and its limit (K-14). The limit is a short lemma
   (N29): advice of this kind saves at most about $\log m$ bits per level, for any
   kernel. So it cannot produce a kernel that refutes the hypothesis $H(t)$ of N7 for
   $t=\omega(\log m)$;
4. say what replaces K1 as the small case of the bridge (K-16, N31).

One caution, stated here and again in N28. The new bound is asymptotic in $n$. In depth
it beats the plain level-by-level protocol only for $n>2^{64}$. No computation on small
cases can show the effect; computation can only check that the protocol is correct.

---

## 2. Conventions

- Formulas are De Morgan formulas: gates $\wedge,\vee$ of fan-in 2, negations at the
  leaves. $L$ is the number of leaves, $D$ the depth. $L_m$, $D_m$ for monotone
  formulas.
- The game of $f$ (Karchmer, Wigderson): Alice holds $x$ with $f(x)=1$, Bob holds $y$
  with $f(y)=0$; they must agree on a position where $x$ and $y$ differ. Its
  deterministic cost is $D(f)$. Monotone game, for monotone $f$: a position $i$ with
  $x_i=1$, $y_i=0$; cost $D_m(f)$.
- $f\diamond g$ and $h^{\diamond k}$ as in N7.
- $\log$ is to base 2, $\ln$ natural. $H$ is the binary entropy function.
- $n=2^b$ with $b\ge1$, unless a line says otherwise.
- "Level by level" means: solve the game of the kernel at the root, move to the child
  found, repeat.

---

## 3. Seeds (to append to `e2/STATE.md`)

## N24. Kernel K1: threshold 2. Definitions and one level

**Status.** Derived by the analysis session, not audited. Claim 2 rests on a bound stated
from memory (Krichevskii 1964; not read). In print: searched with two queries only.

**Definitions.** $T=T_2^n$ is 1 iff at least two of its $n$ inputs are 1. $T^{\diamond k}$
is the complete $n$-ary tree of height $k$ with $T$ at every inner node; it has $n^k$
inputs. For an input $x$ and a node $v$, $x(v)$ is the value at $v$. The node is *heavy*
for $x$ if $x(v)=1$ and *light* if $x(v)=0$. An inner node is heavy iff at least two of
its children are heavy; it is light iff at most one child is heavy.

$a(k)=D(T^{\diamond k})$ and $a_m(k)=D_m(T^{\diamond k})$. Composing formulas gives
$a(j+k)\le a(j)+a(k)$, so $\delta(T)=\lim_k a(k)/k=\inf_k a(k)/k$ exists.
$\varepsilon(n)=\delta(T_2^n)-\log n$.

**Claims.**

1. (One level, upper bound.) $a_m(1)\le b+\lceil\log b\rceil$. Protocol $P_1$. Let
   $\beta_r(i)$ be the $r$-th binary digit of $i\in\{0,\dots,n-1\}$, for $r=1,\dots,b$.
   Alice holds two positions $c\ne c'$ with $x_c=x_{c'}=1$. Bob holds at most one
   position $u$ with $y_u=1$. Alice sends $r$ with $\beta_r(c)\ne\beta_r(c')$:
   $\lceil\log b\rceil$ bits. Bob sends a colour $\beta\ne\beta_r(u)$: one bit. Alice
   sends the one of $c,c'$ that has colour $\beta$, by its rank in its class: $b-1$
   bits.
2. (One level, lower bound.) $L(T)\ge n\log n$, so $a(1)\ge\lceil\log L(T)\rceil
   \ge b+\lceil\log b\rceil$, and $a(1)=a_m(1)=b+\lceil\log b\rceil$. The bound on $L$ is
   Krichevskii's (memory). The scout checks for which formulas it is proved: with
   negations, or monotone only. If monotone only, claim 2 and N25 (a) hold for $L_m$
   and $a_m$ only.
3. (Level by level.) $a_m(k)\le k\,(b+\lceil\log b\rceil)$: play $P_1$ at each node
   from the root down, with the invariant of N27.
4. (Two levels.) Karchmer, Raz and Wigderson 1995 give $T\diamond T$ as an example,
   credited to Pudlák, in which the cost is below $2a(1)$ by about $\log\log n$; sheets
   K-02 and K-10 have the place and the wording. N27 with $k=2$ gives
   $a_m(2)\le 2b+\lceil\log b\rceil+13$.

**Audit.** K-11 (claim 2: the model; claim 4: the wording in print). K-12.

## N25. Kernel K1: lower bounds for k levels

**Status.** Derived, not audited. (a) uses Krichevskii's bound, (b) uses Khrapchenko's
bound; both from memory.

**Claims.**

(a) $L(T^{\diamond k})\ge n\cdot L(T^{\diamond(k-1)})$. Hence
$L(T^{\diamond k})\ge n^{k-1}L(T)\ge n^k\,b$ and $a(k)\ge kb+\lceil\log b\rceil$.

*Proof.* Fix a block $i$ of the top node. Set one other block to all ones and the
remaining blocks to all zeros. The function becomes $T^{\diamond(k-1)}$ of block $i$. So
at least $L(T^{\diamond(k-1)})$ leaves carry variables of block $i$. The restriction is
monotone, so the same holds for $L_m$.

(b) $L(T^{\diamond k})\ge(2(n-1))^k$. Hence $a(k)\ge\lceil k\log(2(n-1))\rceil$, which
is $kb+k$ when $k\le(n-1)/2$.

*Proof.* Khrapchenko's bound in degree form: let $A\subseteq f^{-1}(0)$ and
$B\subseteq f^{-1}(1)$ be non-empty; if every $a\in A$ has at least $d_A$ neighbours in
$B$ and every $b\in B$ has at least $d_B$ neighbours in $A$ (neighbours: Hamming
distance 1), then $L(f)\ge d_Ad_B$. For one bit put $A_0=\{0\}$, $B_0=\{1\}$. An input
is in $A_k$ if exactly one child carries an element of $B_{k-1}$ and the others carry
elements of $A_{k-1}$. It is in $B_k$ if exactly two children carry elements of
$B_{k-1}$ and the others elements of $A_{k-1}$. By induction $A_k$ consists of zeros and
$B_k$ of ones of $T^{\diamond k}$; $d_A(k)\ge(n-1)\,d_A(k-1)$, since one of the $n-1$
children in $A_{k-1}$ can be moved to a neighbour in $B_{k-1}$; and
$d_B(k)\ge2\,d_B(k-1)$.

**Open.** Do (a) and (b) hold together: is $a(k)\ge kb+k+\log b-O(1)$?

**Audit.** K-13.

## N26. Kernel K1: witness trees, systems of colourings, the covering lemma

**Status.** Derived, not audited. Checked by computation in small cases (appendix A).

**Definitions.** A *colouring* is a map $\chi\colon\{0,\dots,n-1\}\to\{0,1\}$ whose two
classes have $n/2$ elements each. It *separates* a pair $\{c,c'\}$ if
$\chi(c)\ne\chi(c')$.

A *witness tree* $W$ of height $k$ is a set of nodes of the $n$-ary tree: the root is in
$W$, and every node of $W$ of depth below $k$ has exactly two children in $W$, its
*pair*. $W$ *fits* $x$ if every leaf of $W$ is a 1 of $x$. Every $x$ with
$T^{\diamond k}(x)=1$ has a fitting witness tree. $W(x)$ is the one that takes, at each
node, the two least children that are heavy for $x$. All nodes of $W(x)$ are heavy for
$x$.

A *system* $\sigma$ gives every node $v$ of depth below $k$ a sequence
$\chi^\sigma_{v,1},\chi^\sigma_{v,2},\dots$ of colourings. For a witness tree $W$ and a
node $v$ of $W$, $r_\sigma(W,v)$ is the least $r$ such that $\chi^\sigma_{v,r}$
separates the pair of $W$ at $v$. The *cost* of $\sigma$ on $W$ is the largest value of
$\sum_v r_\sigma(W,v)$ over the root-to-leaf paths of $W$, the sum over the $k$ inner
nodes of the path. $\sigma$ is *good* for $W$ if its cost on $W$ is at most $5k$.

**Claims.**

1. The number of witness trees of height $k$ is $\binom n2^{2^k-1}<2^{(2^{k+1}-2)\,b}$.
2. (Lemma 26.1.) Fix $W$. Draw all colourings of $\sigma$ independently and uniformly.
   Then $\sigma$ is good for $W$ with probability above $1-2^{-0.39k-1}$, hence above
   $\tfrac12$.

   *Proof.* A uniform colouring separates a fixed pair with probability
   $\frac{(n/2)^2}{\binom n2}=\frac{n}{2(n-1)}\ge\frac12$. On one path, read the
   colourings in the order in which they are tried: node by node, at each node until
   the first success. These trials are independent and each succeeds with probability at
   least $\frac12$. The sum of the $r$'s on the path exceeds $5k$ iff fewer than $k$ of
   the first $5k$ trials succeed. And
   $\Pr[\mathrm{Bin}(5k,\tfrac12)\le k]\le2^{-5k(1-H(1/5))}<2^{-1.39k}$. $W$ has
   $2^{k-1}$ paths with distinct sets of inner nodes. Union bound:
   $2^{k-1}\cdot2^{-1.39k}$.
3. (Lemma 26.2.) There is a family $\Sigma$ of $t=2^{k+1}b$ systems such that every
   witness tree of height $k$ has a good system in $\Sigma$.

   *Proof.* Draw $t$ systems independently. A fixed $W$ has no good one among them with
   probability below $2^{-t}$. By claim 1 there are fewer than $2^{t}$ witness trees.
4. (Linear colourings.) The same holds if every colouring is
   $\chi_S(i)=\langle S,i\rangle\bmod2$ for a uniform non-zero $S\in\{0,1\}^b$, with $i$
   read as a vector of $b$ bits. These are balanced and separate a fixed pair with
   probability $\frac{n/2}{n-1}$.

**Audit.** K-12.

## N27. Kernel K1: the k-level protocol

**Status.** Derived, not audited. Protocol and cost checked by computation: exhaustively
for $(n,k)=(4,2),(4,3),(8,2),(16,2)$; on samples up to $n=2^{256}$, $k=14$ (appendix A).
In print: two queries, nothing found. K-11 applies the novelty protocol.

**Theorem 27.** For $n=2^b$, $b\ge1$, and every $k\ge1$:
$$a(k)\ \le\ a_m(k)\ \le\ kb+6k+\lceil\log b\rceil+1 .$$

**Protocol.** The family $\Sigma$ of Lemma 26.2 is fixed and known to both players.

0. Alice sends the index of the first $\sigma\in\Sigma$ that is good for $W=W(x)$:
   $k+1+\lceil\log b\rceil$ bits. This is said once.

Then they walk down from the root. Invariant at the current node $v$: $v\in W$, and $v$
is light for $y$.

1. Alice sends $r=r_\sigma(W,v)$ in unary, as $0^{r-1}1$. Write
   $\chi=\chi^\sigma_{v,r}$.
2. Bob: if $v$ has a child $u$ that is heavy for $y$ (there is at most one), he sends
   $\beta=1-\chi(u)$. Otherwise he sends $\beta=0$.
3. Alice sends the element of her pair at $v$ that has colour $\beta$, by its rank in
   its class: $b-1$ bits. Both move to that child.

After $k$ rounds they are at a leaf $\ell$. They output $\ell$.

**Proof.** Step 3 is possible: $\chi$ separates the pair, so exactly one of its elements
has colour $\beta$. The invariant holds at the root. It is kept: the new node is in $W$;
its colour is $\beta\ne\chi(u)$, so it is not $u$, and every child of a light node other
than $u$ is light. At the leaf: $x_\ell=1$, since $\ell\in W$ and $W$ fits $x$; and
$y_\ell=0$, since $\ell$ is light. Cost: the unary parts of one run lie on one path of
$W$. They add up to at most $5k$ whatever Bob does, because $\sigma$ is good for $W$.
Total: at most $(k+1+\lceil\log b\rceil)+5k+k+k(b-1)$.

**Remarks.**

1. (Size.) The protocol tree has at most $t\cdot\binom{5k}{k}\cdot2^k\cdot(n/2)^k$
   leaves. So $L_m(T^{\diamond k})\le2b\binom{5k}{k}(2n)^k\le2b\,(24.5\,n)^k$. Level by
   level gives $(nb)^k$.
2. ($n$ not a power of two.) Classes of sizes $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$
   separate a fixed pair with probability at least $\frac12$. Expected, to check:
   $a_m(k)\le k\lceil\log n\rceil+6k+\lceil\log\lceil\log n\rceil\rceil+1$.
3. (The constant.) 5 is the least integer $c$ with
   $2^{k-1}\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]<\frac12$ for all $k$; the script checks
   $k\le300$ exactly. The limit of this analysis is $c^*=4.4035$, the root of
   $c\,(1-H(1/c))=1$: about $5.41k$ in place of $6k$ for large $k$.

**Audit.** K-12, with the points of section 4.

## N28. Kernel K1: what N24 to N27 give

**Status.** Derived from N24 to N27; not audited.

1. $kb+\max\bigl(\lceil\log b\rceil,\ \lceil k\log\tfrac{2(n-1)}{n}\rceil\bigr)\ \le\
   a(k)\ \le\ kb+6k+\lceil\log b\rceil+1$.
2. $1-\log\frac{n}{n-1}\ \le\ \varepsilon(n)\ \le\ 6$. So $\varepsilon(n)$ is bounded.
   This answers Question 29.3 of the analysis record, subject to audit. Level by level
   gave only $\varepsilon(n)\le\lceil\log\log n\rceil$.
3. Reading. Of the cost $b+\lceil\log b\rceil$ of one level, the term
   $\lceil\log b\rceil=\lceil\log\log n\rceil$ is paid once for any number of levels.
   In the limit each level costs $\log n+c$ with $1-o(1)\le c\le6$.
4. The statement is asymptotic in $n$. In depth, the bound of N27 is below the
   level-by-level bound iff $(k-1)\lceil\log b\rceil>6k+1$. This needs
   $\lceil\log b\rceil\ge7$, that is $n>2^{64}$. In size (remark 1 of N27) it needs
   $b>24.5$ and $k$ large. For every $n$ that a computation can enumerate, level by
   level is at least as good.
5. Multiplicity (analysis record, Round 29). With the baseline $\log n$ per level and
   the excess $E=\lceil\log b\rceil$ of one level, the multiplicity $(a(k)-kb)/E$ lies
   between $\max(1,k/E)$ and $1+(6k+1)/E$, the lower value for $k\le(n-1)/2$. For fixed
   $k$ it tends to 1 as $n\to\infty$. With the adversary baseline $\log(2(n-1))$ per
   level, and again for $k\le(n-1)/2$, the excess of $k$ levels lies between
   $\max(0,\lceil\log b\rceil-k)$ and $\lceil\log b\rceil+5k+2$.
6. What this scheme cannot do. If $t\le2^{k-1}$ and $n>2^{5k}$, no family of $t$ systems
   covers all witness trees: choose the pairs of $W$ above depth $k-1$ at will; at the
   $i$-th node of $W$ of depth $k-1$ choose a pair that the first $5k$ colourings of the
   $i$-th system at that node do not separate. So the index costs one bit per level, and
   the unary part costs at least one more. Heuristic, to check: with one announced
   system the analysis cannot go below $c^*+1\approx5.41$ per level, because for
   $c<c^*$ the probability that a random system has all $2^{k-1}$ paths of cost at most
   $ck$ is doubly exponentially small in $k$.

## N29. One-sided coins: the lemma and the ceiling

**Status.** Derived, not audited. In print: not searched. First places to look: Newman
1991; Feder, Kushilevitz, Naor, Nisan 1995 (both memory).

**Definition.** Let $R\subseteq X\times Y\times Z$ be a relation such that every $(x,y)$
of its domain has an answer. A *protocol with one-sided coins* and parameters
$(c_0,p)$ is: a finite set $\mathcal R$ of coin strings; a deterministic protocol
$\Pi_\rho$ for each $\rho\in\mathcal R$; a predicate $G(x,\rho)$, read "$\rho$ is good
for $x$"; such that

- every $x$ has at least $p\,|\mathcal R|$ good $\rho$;
- if $\rho$ is good for $x$, then for every $y$ the run of $\Pi_\rho$ on $(x,y)$ gives a
  correct answer within $c_0$ bits.

$D^1(R)$ is the least value of $c_0+\log\frac1p$. The same definition with the players
exchanged.

**Lemma 29.1.** For $|X|\ge3$: $D^1(R)\ \le\ D(R)\ \le\ D^1(R)+\log\ln|X|+2$.

*Proof.* Left: one coin string, $p=1$. Right: draw $t=\lceil\ln|X|/p\rceil$ strings
independently. A fixed $x$ has no good one among them with probability
$(1-p)^t<e^{-pt}\le1/|X|$. So some family of $t$ strings has a good one for every $x$.
Alice names the first good one, and they run $\Pi_\rho$.
$\lceil\log t\rceil\le\log\frac1p+\log\ln|X|+2$.

If $G(x,\rho)$ depends on $x$ only through a witness $w(x)\in\mathcal W$, then $|X|$ may
be replaced by $|\mathcal W|$.

**Corollary 29.2 (the ceiling).** Let $h$ be any function of $m$ bits and $k\ge1$. Every
protocol with one-sided coins for the game of $h^{\diamond k}$ has
$$c_0+\log\tfrac1p\ \ge\ D(h^{\diamond k})-k\log m-2 .$$
So coins announced by one player, however they are organised over the tree, save at
most $\log m+2/k$ bits per level against the best deterministic protocol.

*Proof.* Lemma 29.1 with $X\subseteq\{0,1\}^{m^k}$: $\log\ln|X|<k\log m$.

**Reading.** N27 is the case $h=T$: witnesses are the witness trees, $p\ge\frac12$,
$c_0=kb+5k$, and $\log\ln|\mathcal W|<k+1+\log b$. A kernel that refutes $H(t)$ of N7
for $t=\omega(\log m)$ must lose, per level, more than $O(\log m)$ of its cost. One-sided
coins cannot do this.

**Remark (shared coins).** With coins that both players see, every game of this kind is
cheap: find a position where $x$ and $y$ differ by binary search with random parities.
The expected cost is $O(\log N\log\log N)$ for inputs of length $N$, with no error, since
an answer can be verified with two bits (memory; a refinement gives $O(\log N)$). There
the good coins depend on both inputs. So the distance between $D(f)$ and $O(\log N)$
lies in what neither player can vouch for alone.

**Audit.** K-14, K-11.

## N30. Kernels whose coins a minterm can vouch for (sketch)

**Status.** Conjectured; a sketch by the analysis session. Not audited.

**Setting.** $h$ monotone on $m$ bits, with minterms of size at most $C$. The monotone
game of $h$ has a protocol with one-sided coins, parameters $(c_0,p)$, in which $G$
depends on Alice's input only through a minterm that she picks among the ones of her
input.

**Claim (to prove or to refute).** With $M$ the number of minterms of $h$:
$$D_m(h^{\diamond k})\ \le\ k\,\bigl(c_0+\log\tfrac1p+O(\log C)+O(1)\bigr)
+\log\log M+O(1).$$
One level costs $c_0+\log\frac1p+\log\ln M+2$ by Lemma 29.1, and $\ln M\le C\ln m$. So
iteration would remove $\log\log m$ per level and keep a term of order $\log C$.

**Sketch.** Witness trees with at most $C$ children per node. A system gives each node a
sequence of coin strings. The index of the first good one is sent in a Golomb code of
parameter $\lceil1/p\rceil$: length $\lceil\log\lceil1/p\rceil\rceil+1+q$ with
$\Pr[q\ge s]\le e^{-s}$. Sums of $q$ over a path have exponential tails; the union
bound over at most $C^{k-1}$ paths costs $O(\log C)$ per level. The number of witness
trees is at most $M^{(C^k-1)/(C-1)}$. Cover as in Lemma 26.2.

**Test case: threshold $t$.** Colourings with $t$ classes of size $n/t$; good for Alice
if injective on her $t$-set; $p\ge t!/t^t$, so $\log\frac1p\le1.45\,t$. Bob names a
colour that none of his at most $t-1$ ones has; Alice names her element of that colour.
Expected: $D_m((T_t^n)^{\diamond k})\le k\,(\log n+O(t))+\log\log n+O(\log t)$. A lower
bound per level as in N25 (b): $\log(t(n-t+1))$. The one-level bounds in print
(Friedman 1986; Boppana 1985; Radhakrishnan 1997: memory) suggest $O(\log t)$ in place
of $O(t)$.

**The general case.** For a kernel that is not monotone, the player who holds value 1 at
a node vouches there. Two announcements.

**Audit.** K-14, K-17.

## N31. What kernel K1 is, and what it is not

**Status.** A reading by the analysis session. Items 5 and 6 rest on an abstract or a
search extract only.

1. $T$ is not a kernel for the bridge: $\delta(T)=\log n+O(1)$, and $H(t)$ of N7 needs
   $t(m)/\log m\to\infty$.
2. K1 is a worked case of a cost that one level pays and iteration does not:
   $\log\log n$. Karchmer, Raz and Wigderson 1995 have the case of two levels.
3. By N29 this mechanism saves at most about $\log m$ per level, for any kernel. It does
   not bear on $H(t)$ for $t=\omega(\log m)$.
4. The small case of the bridge is therefore elsewhere: in kernels with no structure
   that one player can vouch for. Proposal: (a) the open case of K-05, two independent
   random levels on the same number of bits; (b) in K-08, random kernels on 3 and 4
   bits, with the table of $D(f\diamond g)-D(f)-D(g)$ beside the adversary bound of
   each; (c) for each such pair, a check that one-sided coins give no saving.
5. The case $n=3$. $T_2^3$ is the majority of three and $T^{\diamond k}$ is the
   recursive ternary majority. In print, by an abstract and a search extract, not read:
   size at most $5^k$; at least $4^k$ by the adversary bound, which is multiplicative
   under composition (Laplante, Lee, Szegedy 2006); a monotone lower bound slightly
   above $4^k$, with $20\le L_m$ for $k=2$, by a linear-programming method (Ueno 2009;
   journal version 2012). N25 (b) gives $4^k$ as well. The exact base seems to be open.
6. A source of late November 2026, to read first: Chukhin, Kulikov, Mihajlin, Smal,
   arXiv 2611.36230. By its abstract: choosing one of $k$ instances to solve saves at
   most $O(\log k+\log n)$ bits, for communication and for formula depth; this proves
   conjectures of Dinur and Meir (2016) and improves a square-root bound of Feder and
   others (1995); and there are bounds for $U_m\diamond\mathrm{KW}_g$ that improve Wu
   (2023). It is not in the composition table (K-03a, K-03b). It agrees in kind with
   N29: the losses that are proved possible are logarithmic.
7. The spectral reading. With the linear colourings of N26, $\chi_S$ separates
   $\{c,c'\}$ iff the Fourier coefficient at $S$ of the indicator of the pair is zero.
   So in N27 Alice names, node by node, a character on which her pair cancels. For a
   balanced kernel $h$, in the $\pm1$ convention, the spectral sample of $h^{\diamond k}$
   is a branching process on the tree: each node has the offspring $S$ with probability
   $\hat h(S)^2$ (derived; compare O'Donnell, Tan 2013, memory). Its entropy grows like
   $I(h)^k$, with $I$ the total influence. Khrapchenko's bound gives $L(f)\ge I(f)^2$:
   the adversary row of K-05 again, at most $2\log m$ per level.

## N32. The doubling clock

**Status.** Derived by the analysis session on 12 Dec 2026, on a question of the owner.
Not audited. Uses claims 2 and 3 of N7.

**Definitions.** $h$ is a kernel on $m$ bits that depends on all its variables.
$a(k)=D(h^{\diamond k})$, $u_j=a(2^j)/2^j$, and the *doubling factor* is
$g_j=a(2^{j+1})/a(2^j)$.

**Claims.**

1. $a$ is non-decreasing and subadditive. So $1\le g_j\le2$, the sequence $u_j$ is
   non-increasing, $\delta(h)=\lim_ju_j=\inf_ju_j$, and $a(2^j)=D(h)\prod_{i<j}g_i$. On
   this clock the limit is monotone.
2. (The bridge.) Take $m$, $k$ as in claim 3 of N7 and $j^*=\lfloor\log k\rfloor$. For
   every $h$ on $m$ bits, $D(T_N)\ge a(2^{j^*})=D(h)\prod_{i<j^*}g_i$, and
   $\log N=(1+o(1))\,m$. So if kernels $h_m$ with $D(h_m)\ge(1-o(1))\,m$ have products
   $\prod_{i<j^*}g_i(h_m)$ that are unbounded in $m$, then
   $T\notin\mathsf{NC}^1/\mathrm{poly}$.
3. It suffices that, for some $\varepsilon>0$, the number of $i<j^*$ with
   $g_i(h_m)\ge1+\varepsilon$ is unbounded in $m$. Theorem 5.1 of Karchmer, Raz and
   Wigderson assumes a factor $1+\varepsilon$ at every doubling of every function.
4. (The refuter on this clock.) If $\prod_{i<j^*}g_i(h_m)=O(1)$, then
   $a(2^{j^*})=O(m)$: the floor $a(k)\ge k\log m$ is tight up to a constant at
   $k=2^{j^*}$, and $\sum_{i<j^*}\log g_i=O(1)$. Almost every doubling is almost free.
   A family with $g_i=1+\varepsilon_i>1$ at every doubling and $\sum_i\varepsilon_i$
   bounded uniformly in $m$ is of this kind. So "every doubling costs something" does
   not give the bridge: the sum of $\log g_i$ over the first $j^*$ doublings must be
   unbounded.
5. Known factors (N33). $g_j=2$ for $\wedge$, $\vee$, $\oplus$. $g_j\to2$ for threshold
   2 (N28) and for the universal relation while $2^j$ is well below $\sqrt{m/\log m}$.
   No kernel is known whose factors stay away from 2 as $m\to\infty$.

**Audit.** K-16.

## N33. Kernels under self-composition: a table

**Status.** A seed table, compiled on 12 Dec 2026 on the owner's request. Rows rest on the
audited sheets K-02, K-03a, K-03b where these are named; on N24 to N28 for threshold 2;
on memory or on an abstract where marked. Issue K-18 checks it.

| Kernel $h$ on $m$ bits | One level | $k$ levels | Per level in the limit | Source; status |
| --- | --- | --- | --- | --- |
| 1. $\wedge_m$, $\vee_m$ | $\log m$ | $k\log m$; sizes multiply: $L(\vee_m\diamond f)=m\,L(f)$ | $\log m$, the floor | sheet K-03a, row GM-4 (Wegener 1987) |
| 2. $\oplus_m$, $m$ a power of 2 | $2\log m$ | $2k\log m$: parity of $m^k$ bits | $2\log m$, the adversary bound | Khrapchenko 1971; memory |
| 3. $x_1\oplus x_2\oplus x_3$ | | two levels cost strictly less than twice one level | | Karchmer, Raz, Wigderson 1995, p. 6, credited to Sipser; sheet K-02; not recomputed |
| 4. any $g$ whose soft-adversary bound is almost tight | at most about $2\log m$, if that bound is at most $m$ (to check) | in size, for every outer $f$: $L(f\diamond g)\ge L(f)^{1-o(1)}L(g)^{1-o(1)}/O(m^4)$ | about $\log L(g)$ | sheet K-03b, rows FMT-1, FMT-2; the reading for iterates is derived |
| 5. threshold 2, $T_2^m$ | $\log m+\lceil\log\log m\rceil$ | $k\log m+\log\log m+\Theta(k)$ | $\log m+c$, $1\le c\le6$ | two levels: Karchmer, Raz, Wigderson 1995, p. 6, credited to Pudlák; $k$ levels: N27, N28, derived, not audited |
| 6. majority of three | 3; size 5 | size between $4^k$ and $5^k$; depth between $2k$ and $3k$ | between 2 and 3 | Laplante, Lee, Szegedy 2006; Ueno 2012; abstract and search extract |
| 7. any symmetric kernel | $\Theta(\log m)$ | at most $k\,D(h)$ | $\Theta(\log m)$ | memory |
| 8. universal relation $U_m$; a relation, not a function | $m+O(1)$ | two levels: at least $2m-1$ for large $m$; $k$ levels: at least $km-O(k^3\log k)$; open for $k\ge\sqrt m$ | about $m$ in that range | sheet K-02, Theorems 6.2 and 6.3; sheet K-03a (Håstad, Wigderson as cited there) |
| 9. hardest function, $D(h)\ge m-O(\log m)$ | about $m$ | proved: at least $(k-1)\log m+\log L(h)$; conjectured: about $km$ | unknown, between $\log m$ and $m$ | analysis record, Proposition 29.1, derived; the conjecture: Karchmer, Raz, Wigderson 1995 |
| 10. set covering, monotone depth | | at least $\Omega(k\log^2m)$ for $m=\log n$ and $k=\log n/\log\log n$ | $\Omega(\log^2m)$ | sheet K-02, Theorem 8.6 |
| 11. the relation of Feder, Kushilevitz, Naor; direct sum, not composition | $O(\log n)$ | two copies: $C(R)+O(1)$ | the second copy is almost free | sheet K-02, p. 4 of the paper |
| 12. tree evaluation; space, not depth | | an additive cost per level was conjectured; space $O(\log n\cdot\log\log n)$ is enough | | Cook, Mertz 2024; N17; memory |

**Mixed compositions nearest to row 9** (not self-composition; sheets K-03a, K-03b). Any
outer $f$ with inner parity: additive up to lower-order terms (rows Hå-1, DM-1). Any
outer $f$ with inner $U_n$ or the multiplexer: $\log L(f)+n$ minus small terms (rows
GM-1, KM-1, MS-1). Outer $U_m$ with a random inner $f$: $m+n-O(\sqrt m)$ (row Wu-4);
$m+n-O(\log n)$ by the abstract of Chukhin and others 2026. Monotone outer and inner:
$\log L$ of the outer function plus a weakened inner term (rows dR-4 to dR-6).

**Reading.** In rows 1 to 7 one level costs $O(\log m)$: the behaviour under
self-composition is known exactly where there is no cost above logarithmic to keep or to
lose. Rows 8 and 11 are relations. Row 10 is monotone. Row 9 is the bridge: for no
function with $D(h)=\omega(\log m)$ is anything proved for $h\diamond h$ above the floor.

**Audit.** K-18.

## N34. Existential kernels (the owner's proposal of 12 Dec)

**Status.** A proposal by the owner; a first reading by the analysis session, derived, not
audited.

**The proposal.** A kernel that asks for the existence of a decomposition which a cheap
protocol can certify. Example: $h(x)=1$ iff $\{1,\dots,n\}$ can be split into
$b=\log n$ blocks such that the bits of every block have odd parity.

**Claims.**

1. The example is symmetric: $h(x)=1$ iff $x$ has at least $b$ ones and their number
   has the parity of $b$. (Put one 1 in each block but the last, and the other ones in
   the last.) So $D(h)=\Theta(\log n)$. Setting $b$ inputs to 1 leaves the negated
   parity of $n-b$ bits, so $D(h)\ge2\log(n-b)$. Under iteration the cost per level is
   $\Theta(\log n)$. It is a kernel of row 7 of N33.
2. The general form: $h=\bigvee_{\pi\in\Pi}g_\pi$, every $g_\pi$ of depth at most $d$.
   Then $D(h)\le\lceil\log\lvert\Pi\rvert\rceil+d$: Alice names $\pi$. Threshold 2 has
   this form: $\Pi$ the colourings, $g_\chi$ an AND of two ORs.
3. An existential quantifier over all decompositions tends to collapse to an invariant,
   as in claim 1. For $D(h)=\omega(\log m)$ the family $\Pi$ must be restricted. By
   counting, a random family of $2^s$ members should give $D(h)\ge s-O(\log m)$ for most
   choices (to check).
4. Dense witnesses: a random $\pi$ is good for a given 1-input with probability $p$ that
   is not too small. Then N29 and N30 apply: the cost of naming $\pi$ is of union-bound
   type; it is paid once; at most about $\log m$ per level is saved. Sparse witnesses:
   few good $\pi$ per input among $2^s$. Then level by level pays $s$ at every level.
5. Question. For sparse witnesses, is $\delta(h)\ge s-O(\log m)$? This is the
   conjecture of Karchmer, Raz and Wigderson for this class of kernels.
6. Where a saving could come from. In the game of $h\diamond h$ the players may answer
   inside a block in which their two inner values agree: the outer kernel sees no
   difference there, but the strings differ. In the monotone game this freedom does not
   bring the composition below the direct sum of the two games (Lemma 8.1 of Karchmer,
   Raz and Wigderson, sheet K-02; compare row dR-2 of sheet K-03b). For the universal relation, where every pair of distinct strings is
   allowed, two levels still cost at least $2n-1$ (sheet K-03a). A refuter among
   functions would have to use this freedom.

**Audit.** K-14 (claims 2 to 5); K-18 (claim 6 against the sheets).

---

## 4. Where an error would most likely sit

1. Lemma 26.1: the direction of the tail bound; independence along a path; the number
   of paths.
2. Lemma 26.2: the count of witness trees; that $W(x)$ depends on $x$ alone.
3. Theorem 27: the invariant when Bob has no heavy child; that the unary parts met in
   one run lie on one path of $W$; that it is Bob who chooses the path, so every path
   must be cheap.
4. N24 claim 2 and N25 (a): the model in Krichevskii's theorem.
5. N25 (b): the degree form of Khrapchenko's bound; that the elements of $A_k$ and
   $B_k$ have the stated values.
6. N29: the definition must not let $G$ depend on $y$; the constant 2; the case of
   small $X$.
7. N30: the tail of the code lengths; the count of paths when minterms have different
   sizes; the game when the kernel is not monotone.
8. Conventions: fan-in 2; negations at the leaves; a protocol of cost $c$ gives a
   formula of depth $c$ and a protocol tree with $\ell$ leaves a formula with $\ell$
   leaves (K-01).
9. N32: that $a$ is non-decreasing; the range of $k$ in claim 2; that N7 allows the same
   kernel at every level.
10. N33: every row not taken from an audited sheet; row 4, the bound on the
    soft-adversary measure; row 7.
11. N34: claim 3, the counting; claim 6, whether the sheets say what the claim says.

---

## 5. Issues (rows for "Follow-up issues" in `e2/BOARD.md`)

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| K-11 | Scout. Prior art for kernel K1 | A sheet with one row per claim of N24 to N30: found in print (source, place, exact statement, model: monotone or with negations), or "no source found after a search under: ...". At least: Krichevskii 1964 and Hansel 1964 (the bound $n\log n$: for which formulas; the exact value for $n$ not a power of two); Khrapchenko 1971 in the degree form; the place and wording of Pudlák's example in Karchmer, Raz, Wigderson 1995; Laplante, Lee, Szegedy 2006 and Ueno 2012 on the recursive majority of three; Feder and others 1995, Karchmer, Kushilevitz, Nisan 1995 and Newman 1991 (is N29 there, or the saving of N27 for direct sums); Newman, Ragde, Wigderson 1990; Chukhin and others 2026 in full, with a row for the composition table. Read depth for each | | open |
| K-12 | Builder. Seeds N26 and N27 in full: the $k$-level protocol | Definitions; Lemmas 26.1 and 26.2 and Theorem 27 with every constant; $n$ not a power of two; the monotone and the general statement; the size corollary; the points 1 to 3 and 8 of section 4 of `WP-K1.md` answered one by one; a verdict table | K-11 | open |
| K-13 | Builder. Kernel K1: lower bounds and the constant per level | N25 (a) and (b) with proofs; whether both hold together; a per-level constant above 1, or the obstacle (to try: Krichevskii's argument for iterates; graph entropy; the linear-programming bound); a scheme below 6 per level (blocks of $s$ levels with one announcement each; other shapes), or the reason why not; item 6 of N28 checked | K-11, K-12 | open |
| K-14 | Builder. One-sided coins: N29 and N30 | The definition; Lemma 29.1 and Corollary 29.2 with proofs; N30 as a theorem with constants, or the step that fails; the kernel that is not monotone; threshold $t$ by perfect hashing; the existential kernels of N34, claims 2 to 5; the novelty protocol | K-11 | open |
| K-15 | Computation. Kernel K1 | (i) `checks/K-15_k1_protocol_check.py` re-run, log filed, and its exhaustive part extended as far as it goes. (ii) Exact $D$ and $L$ of $T_2^n$ for $n\le8$ as far as exact methods reach, against the value from memory $n\lfloor\log n\rfloor+2(n-2^{\lfloor\log n\rfloor})$. (iii) For $T_2^3\diamond T_2^3$ and $T_2^4\diamond T_2^4$: a scout run first for published values; the best formulas found; the bounds $4^2$ and $6^2$ of N25 (b); the check that $D(T_2^4\diamond T_2^4)=6$. (iv) The distribution of the largest path cost of a random system for $k\le16$, against $c^*=4.4035$. (v) The table of item 4 of N28 | K-08 may absorb (ii) and (iii) | open |
| K-16 | Builder. One page for the owner: what kernel K1 says about the bridge | N28 and N31 after the audits, in the terms of the note K-06: what is charged once; what per level; the ceiling; what replaces K1 as the small case; one paragraph for the catalogue on a test "is the excess of union-bound type" | K-12, K-14 | open |
| K-17 | Scout, then builder. Second wave, on the owner's word. Threshold $t$ under iteration | The one-level bounds in print for $T_t^n$, with models (Friedman 1986; Boppana 1985; Radhakrishnan 1997; Newman, Ragde, Wigderson 1990); the iterated bound of N30 with splitters (Naor, Schulman, Srinivasan 1995); the gap between $O(t)$ and $\log t$ per level | K-14 | open |
| K-18 | Scout. Kernels under self-composition: the table of N33 | Each row checked against the audited sheets (K-02, K-03a, K-03b) or against the source at full-text depth; the doubling factors of N32 for each row; a row added for every kernel with a proved bound on $h\diamond h$ or on $h^{\diamond k}$; composition and direct sum kept apart; a row for Chukhin and others 2026 once K-11 has read it; claim 6 of N34 against the sheets | K-11 | open |

---

## 6. Gate E2-K1

The gate opens when K-11 is audited and K-12 and K-14 are ruled. The chair then writes
to the owner, in half a page:

1. Is $\varepsilon(n)$ bounded: proved, refuted or open; with the constants.
2. Found in print or not, and under which searches.
3. The ceiling of N29: ruled or not.
4. The chair's proposal for the small case of the bridge (N31, item 4).

The owner decides whether K-13 and K-17 run.

---

## 7. Sources

Read depth is that of the analysis session. "Resolved" means: the identifier was looked
up on 11 Dec 2026 and the registry's title and authors match.

| Source | Identifier | Read depth |
| --- | --- | --- |
| Karchmer, Raz, Wigderson 1995, comput. complexity 5 | doi:10.1007/BF01206317, resolved | full text, journal version, owner's copy |
| Karchmer, Wigderson 1990, SIAM J. Discrete Math. 3 | doi:10.1137/0403021, resolved | memory |
| Krichevskii 1964, Soviet Physics Doklady 8 | to locate | memory |
| Hansel 1964, C. R. Acad. Sci. Paris 258 | to locate | memory |
| Khrapchenko 1971, Mathematical Notes 10 | doi:10.1007/BF01747074, resolved by lookup | memory |
| Laplante, Lee, Szegedy 2006, comput. complexity 15 | doi:10.1007/s00037-006-0212-7, resolved; arXiv quant-ph/0501057 | abstract and a search extract |
| Ueno 2009 (STACS); journal version 2012, Theoret. Comput. Sci. | arXiv 0902.2146; doi:10.1016/j.tcs.2012.02.005, resolved by lookup | abstract and a search extract |
| Ambainis 2006, J. Comput. System Sci. 72 | doi:10.1016/j.jcss.2005.06.006, resolved | memory |
| Høyer, Lee, Špalek 2007, STOC | doi:10.1145/1250790.1250867, resolved | memory |
| Newman 1991, Inform. Process. Lett. 39 | doi:10.1016/0020-0190(91)90157-D, resolved | memory |
| Feder, Kushilevitz, Naor, Nisan 1995, SIAM J. Comput. 24 | doi:10.1137/S0097539792235864, resolved | memory |
| Karchmer, Kushilevitz, Nisan 1995, SIAM J. Discrete Math. 8 | doi:10.1137/S0895480192238482, resolved | memory |
| Newman, Ragde, Wigderson 1990, Structure in Complexity | doi:10.1109/SCT.1990.113958, resolved | memory |
| Fredman, Komlós 1984, SIAM J. Alg. Discrete Methods 5 | doi:10.1137/0605009, resolved | memory |
| Körner 1986, SIAM J. Alg. Discrete Methods 7 | doi:10.1137/0607062, resolved | memory |
| Naor, Schulman, Srinivasan 1995, FOCS | doi:10.1109/SFCS.1995.492475, resolved | memory |
| Friedman 1986, SIAM J. Comput. 15 | doi:10.1137/0215047, resolved | memory |
| Boppana 1985, FOCS | doi:10.1109/SFCS.1985.5, resolved | memory |
| Radhakrishnan 1997, J. Comput. System Sci. 54 | to locate (the identifier from memory did not resolve) | memory |
| Valiant 1984, J. Algorithms 5 | doi:10.1016/0196-6774(84)90016-6, resolved | memory |
| Dinur, Meir 2018, comput. complexity 27 | doi:10.1007/s00037-017-0159-x, resolved | sheet K-03a |
| Chukhin, Kulikov, Mihajlin, Smal 2026 | arXiv 2611.36230 (v1, 26 Nov 2026) | abstract |
| O'Donnell, Tan 2013, ICALP | doi:10.1007/978-3-642-39206-1_66, resolved | memory |
| Feige, Raghavan, Peleg, Upfal 1994, SIAM J. Comput. 23 | doi:10.1137/S0097539791195877, resolved | memory |
| Tardos, Zwick 1997 (the universal relation) | to locate (the identifier from memory named another paper) | memory |
| Håstad, Wigderson 1993, DIMACS Series 13 | doi:10.1090/dimacs/013/07, resolved by lookup | sheets K-02, K-03a (as cited there) |
| Edmonds, Impagliazzo, Rudich, Sgall 2001, comput. complexity 10 | doi:10.1007/s00037-001-8195-x, resolved | sheet K-03a |
| Gavinsky, Meir, Weinstein, Wigderson 2017, SIAM J. Comput. 46 | doi:10.1137/15M1018319, resolved | sheet K-03a |
| Cook, Mertz 2024, STOC | doi:10.1145/3618260.3649664, resolved | memory |
| Other sources of N33 (Filmus, Meir, Tal; de Rezende and others; Koroth, Meir; Mihajlin, Smal; Wu; Meir) | as in sheets K-03a, K-03b | sheets K-03a, K-03b |

---

## Appendix A. The check by computation

Script `k1_protocol_check.py`, run by the analysis session on 11 Dec 2026; 11 seconds;
all assertions passed. It checks correctness and cost. It cannot show an advantage over
level by level, by item 4 of N28.

**Part A, the tail bound.** $2^{k-1}\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]$, exact, for
$k=1,\dots,300$: below $\frac12$ throughout for $c=5,6,8$ (largest value $0.031$, at
$k=1$, for $c=5$); not for $c=3,4$. $c^*=4.4035$.

**Part B, exhaustive.** A family of $t=2^{k+1}b$ systems from fixed seeds; every witness
tree; the first good system; then Bob's behaviours (all of them for $(4,2)$; all of them
on every 997th tree otherwise).

| $n$ | $k$ | colourings | $t$ | witness trees | all covered | worst cost, bits | bound of N27 | level by level |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 2 | uniform | 16 | 216 | yes | 14 | 18 | 6 |
| 4 | 2 | linear | 16 | 216 | yes | 12 | 18 | 6 |
| 4 | 3 | uniform | 32 | 279,936 | yes | 21 | 26 | 9 |
| 4 | 3 | linear | 32 | 279,936 | yes | 19 | 26 | 9 |
| 8 | 2 | uniform | 24 | 21,952 | yes | 21 | 21 | 10 |
| 8 | 2 | linear | 24 | 21,952 | yes | 21 | 21 | 10 |
| 16 | 2 | linear | 32 | 1,728,000 | yes | 23 | 23 | 12 |

**Part C, samples.** Linear colourings; a random witness tree and a random system per
sample; the exact worst case over Bob. "Share good": the share of samples in which the
random system was good (Lemma 26.1 promises more than one half).

| $\log n$ | $k$ | samples | share good | mean of largest path cost per level | worst cost, bits | bound of N27 | level by level | lower bound of N28 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 5 | 200 | 1.00 | 2.71 | 53 | 53 | 30 | 25 |
| 6 | 6 | 200 | 1.00 | 3.05 | 76 | 76 | 54 | 42 |
| 8 | 8 | 200 | 1.00 | 3.35 | 116 | 116 | 88 | 72 |
| 16 | 10 | 100 | 1.00 | 3.51 | 219 | 225 | 200 | 170 |
| 64 | 12 | 40 | 1.00 | 3.45 | 837 | 847 | 840 | 780 |
| 128 | 12 | 40 | 1.00 | 3.61 | 1606 | 1616 | 1620 | 1548 |
| 256 | 14 | 20 | 1.00 | 3.57 | 3663 | 3677 | 3696 | 3598 |

A further run of 4000 samples for $\log n=4$, $k=5$ had 4 samples with a path cost above
$5k$ (share $0.001$; the union bound of part A allows $0.0073$).

Reading: the protocol does what N27 says. In these samples its cost falls below level by
level from $\log n=64$ on. The proved bound does so from $\log n=128$ on, as item 4 of
N28 says.
