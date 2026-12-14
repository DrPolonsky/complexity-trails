# K-28. The one-bit obstruction: seeds N51 to N55

Builder note, run 345, 14 Dec 2026. Status of everything argued here: **derived** (not
audited). Computations: `checks/K-28_small_cases.py` and its log (section 8), status
computed once audited. The seeds N51 to N55 of `e2/STATE.md` are claims of an analysis
session. They are proved, corrected or refuted here; none is used as a step.

## 1. Definitions and conventions

**Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
$x_j$, $\neg x_j$, or the constants $0,1$. A leaf has depth 0; the depth of a formula is
the largest number of gates on a path from the root to a leaf. Non-uniform: one fixed
function at a time.

*Simplification.* Replace $0\wedge A\to0$, $1\wedge A\to A$, $0\vee A\to A$,
$1\vee A\to1$ (and symmetrically) until no constant is left below a gate. The result
computes the same function, is a constant or has no constant leaf, and neither its
depth nor its number of non-constant leaves rose. So for a non-constant function the
constants do not change the least depth or the least number of leaves, and this model
agrees with that of `e2/STATE.md` (opening paragraph) and of `notes/k/K-15b-tiny-bases.md`,
section 1, which allow no constants.

*Duality.* For a formula $F$, its dual $F^*$ swaps $\wedge$ and $\vee$ and negates every
literal (swaps $0,1$). $F^*$ computes $\neg F$, has the same depth, and reads every
variable at exactly as many leaves as $F$. Hence $D(\neg f)=D(f)$, $L(\neg f)=L(f)$.

**Measures.** For $f\colon\{0,1\}^N\to\{0,1\}$: $D(f)$ is the least depth of a formula
for $f$; $D(\text{constant})=0$. $L(f)$ is the least number of leaves; for non-constant
$f$ the least formula has no constant leaf. *Partial functions.* For $P\subseteq\{0,1\}^N$
and $\varphi\colon P\to\{0,1\}$, $D(\varphi)$ is the least depth of a formula on $N$
variables that agrees with $\varphi$ on $P$. *Maps.* For $F\colon P\to\{0,1\}^c$ with
bits $F_1,\dots,F_c$, $D(F)=\max_jD(F_j)$ ("the depth of a map"). Logarithms are to
base 2.

**Composition** (N4). For $f$ on $m$ bits and $g$ on $n$ bits,
$(f\diamond g)(X)=f(g(X_1),\dots,g(X_m))$, $X$ an $m\times n$ matrix with rows
$X_i$. $h^{\diamond k}$ is the function on the leaves of the complete $m$-ary tree
$T_k$ of height $k$ with $h$ at every inner node (N7; `notes/k/K-14-one-sided-coins.md`,
section 3). Leaves of $T_k$ are ordered so that the leaves below the $i$-th child of the
root form the $i$-th consecutive block of $m^{k-1}$ bits. $h^{\diamond1}=h$, and we put
$h^{\diamond0}=\mathrm{id}$ on one bit. For a map $F$ on $a$ bits, $F^{\times t}$ applies
$F$ to $t$ consecutive blocks of $a$ bits.

**Substitution lemma** (used throughout; routine, proved here). Let $F$ be a formula on
variables $u_1,\dots,u_t$, and let $G_1,\dots,G_t$ be formulas on variables $x$. Replace
every leaf $u_l$ by $G_l$ and every leaf $\neg u_l$ by $G_l^*$. The result computes
$F(G_1(x),\dots,G_t(x))$ and has depth at most $\mathrm{depth}(F)+\max_l
\mathrm{depth}(G_l)$. It is correct at every $x$, so for partial functions: if $F$ agrees
with $\varphi$ on $P$ and $(G_1(x),\dots,G_t(x))\in P$ for every $x\in Q$, the result
agrees with $\varphi(G(x))$ on $Q$.

*Restriction by literals.* If each variable $u_l$ is replaced by a constant or by a
literal $y_{\pi(l)}$ or $\neg y_{\pi(l)}$, the result is a formula of no larger depth,
and after simplification of no larger depth and no more non-constant leaves.

**The Karchmer-Wigderson game** $\mathrm{KW}_f$ of a non-constant $f$ on $N$ bits:
Alice holds $x\in f^{-1}(1)$, Bob holds $y\in f^{-1}(0)$, they must name $i$ with
$x_i\ne y_i$. $\mathrm{CC}$ is deterministic communication complexity (depth of the
protocol tree). Taken from `notes/k/K-14-one-sided-coins.md` (status proved, ruling
`ledger/2026-12-14-K-14-chair-3.md`): Lemma 1.4, $\mathrm{CC}(\mathrm{KW}_f)\le D(f)$;
the reverse inequality $D(f)\le\mathrm{CC}(\mathrm{KW}_f)$ is cited there as K-12,
Lemma 2.1 (`notes/k/K-12-k-level-protocol.md`, proved by ruling
`ledger/2026-12-13-K-12-chair-1.md`; I did not reread its proof). In section 5 I prove
the form I need for parity leaves directly.

**Words of the seeds** (`e2/STATE.md`, "Origin of N47 to N57"). A *refuter* for a
kernel $h$ on $m$ bits is a family of formulas for $h^{\diamond k}$ of depth
$C(m+k\log m)$. The *rule* says $D(h^{\diamond k})\approx k\,D(h)$. The *floor* is N32,
claim 2 (not used here).

## 2. N52, claim 1: the labelling lemma, and claim 4 against the lemma on one-sided coins

**Setting.** $h\colon\{0,1\}^m\to\{0,1\}$, $k\ge1$. $I$ is the set of inner nodes of
$T_k$ (nodes at heights $1,\dots,k$; leaves have height 0). For $x\in\{0,1\}^{m^k}$ let
$\mathrm{val}_x(\ell)=x_\ell$ at a leaf and $\mathrm{val}_x(v)=h(z_v(x))$ at $v\in I$,
where $z_v(x)=(\mathrm{val}_x(v1),\dots,\mathrm{val}_x(vm))$ and $vi$ is the $i$-th
child of $v$. A *labelling* is $z=(z_v)_{v\in I}$ with $z_v\in\{0,1\}^m$. It is
*consistent* if $h(z_w)=(z_v)_i$ whenever $w=vi$ is an inner node. For $v\in I$, $T_v$ is
the set of inner nodes of the subtree at $v$ (with $v$), $O_v=I\setminus T_v$, and
$\Lambda_v$ the set of leaves below $v$. For $j\ge0$ and $b\in\{0,1\}$ let
$n_j(b)=|\{x\in\{0,1\}^{m^j}:h^{\diamond j}(x)=b\}|$ ($n_0(b)=1$).

**Lemma 2.1 (labellings).**

1. *(Bijection.)* $x\mapsto z(x)=(z_v(x))_{v\in I}$ is a bijection from $\{0,1\}^{m^k}$
   onto the consistent labellings. Its inverse reads $x$ from the labels at height 1.
2. *(Product structure.)* Fix $v\in I$ of height $j+1$ and $a\in\{0,1\}^m$. The
   consistent labellings with $z_v=a$ are exactly the tuples
   $(z_{O_v},a,z^{(1)},\dots,z^{(m)})$ where $z_{O_v}$ is a consistent labelling of $O_v$
   that gives $v$ the value $h(a)$ (that is, $(z_{\mathrm{par}(v)})_i=h(a)$ if $v$ is the
   $i$-th child of its parent; no condition if $v$ is the root), and each $z^{(i)}$ is a
   consistent labelling of $T_{vi}$ with root value $a_i$ (no factor when $j=0$). So the
   set is a Cartesian product, and the number of inputs $x$ with $z_{O_v}(x)=z_{O_v}$ and
   $z_v(x)=a$ is $\prod_{i=1}^m n_j(a_i)$ for every admissible $z_{O_v}$.
3. *(Support.)* If $h$ is not constant, then for every consistent $z_{O_v}$ that gives
   $v$ the value $b$, and every $a\in h^{-1}(b)$, some input has these labels. If $h$ is
   constant and $j\ge1$, this fails.
4. *(Markov property; probabilistic form.)* Let $x$ be drawn from any product
   distribution $\mu=\bigotimes_\ell\mu_\ell$ on the leaves. Then, for every $b$ with
   $\Pr[\mathrm{val}_x(v)=b]>0$, conditioned on $\mathrm{val}_x(v)=b$ the labels
   $z_{O_v}(x)$ are independent of $(x_\ell)_{\ell\in\Lambda_v}$ (hence of
   $z_{T_v}(x)$). Conditioned on $z_v(x)=a$ (with positive probability), the blocks
   $(x_\ell)_{\ell\in\Lambda_{v1}},\dots,(x_\ell)_{\ell\in\Lambda_{vm}}$ and
   $(x_\ell)_{\ell\notin\Lambda_v}$ are independent, and the block below $vi$ has the law
   of $\mu$ on that block conditioned on $\mathrm{val}(vi)=a_i$.

*Proof.* (1) $z(x)$ is consistent: for $w=vi$ inner,
$(z_v(x))_i=\mathrm{val}_x(w)=h(z_w(x))$. Injective: at a node $v$ of height 1 the
children are leaves and $z_v(x)$ is the block of $x$ below $v$; these blocks cover all
leaves. Surjective: given consistent $z$, let $x$ be the concatenation of the labels at
height 1. By induction on the height, $z_v(x)=z_v$: at height 1 by the choice of $x$;
at $v$ of larger height, $(z_v(x))_i=\mathrm{val}_x(vi)=h(z_{vi}(x))=h(z_{vi})=(z_v)_i$,
the last step by consistency.

(2) Consistency is a conjunction of conditions, one per edge between inner nodes. Each
edge lies inside $O_v$, inside some $T_{vi}$, or is one of the edges
$(\mathrm{par}(v),v)$, $(v,vi)$. With $z_v=a$ fixed, the edge $(\mathrm{par}(v),v)$
reads "$(z_{\mathrm{par}(v)})_i=h(a)$", a condition on $z_{O_v}$ alone; the edge
$(v,vi)$ reads "$h(z_{vi})=a_i$", a condition on $z^{(i)}$ alone. So the set is the
product stated. By (1) applied to the subtree at $vi$, consistent labellings of
$T_{vi}$ with root value $a_i$ are in bijection with inputs of $h^{\diamond j}$ of value
$a_i$; there are $n_j(a_i)$ of them (for $j=0$ the child is a leaf and the factor is
1). The count follows by (1).

(3) By (2) the set is non-empty iff $n_j(a_i)>0$ for every $i$. If $h$ is not
constant, $h^{\diamond j}$ is not constant for every $j\ge1$
(`notes/k/K-14-one-sided-coins.md`, Lemma 3.1, proved), and $n_0(b)=1$. If $h\equiv c$
and $j\ge1$, then $n_j(1-c)=0$, so no $a$ with a coordinate $1-c$ occurs, while
$h^{-1}(b)=\{0,1\}^m$ for $b=c$.

(4) $\mathrm{val}_x(v)$ is a function of $x_{\Lambda_v}$. Given
$\mathrm{val}_x(v)=b$, every label in $O_v$ is a function of $x_{\notin\Lambda_v}$ and
$b$ (compute values bottom-up outside $T_v$, with $b$ at $v$). Under a product
distribution $x_{\Lambda_v}$ and $x_{\notin\Lambda_v}$ are independent; conditioning on
an event that is a function of $x_{\Lambda_v}$ alone keeps them independent. The event
$z_v(x)=a$ is $\bigcap_i\{\mathrm{val}(vi)=a_i\}$, an intersection of events on the
disjoint blocks $\Lambda_{vi}$; conditioning a product measure on a product event leaves
a product measure, each factor conditioned on its own event. $\square$

**What the seed says, against the lemma.** The seed: "given the value $b$ of $v$, the
string $z_v$ ranges over all of $h^{-1}(b)$, whatever the labels outside the subtree of
$v$ are. Given $z_v$, the subtrees of the children of $v$ are independent. A node passes
one bit upward and nothing else."

- The bijection: confirmed (item 1).
- "Ranges over all of $h^{-1}(b)$": **true only for non-constant $h$** (item 3). The
  range is the support. The conditional law of $z_v$ under the uniform distribution is
  $\Pr[z_v=a\mid z_{O_v}]\propto\prod_in_j(a_i)$ on $h^{-1}(b)$ (item 2), which is not
  uniform unless $h^{\diamond j}$ is balanced. The seed does not claim uniformity.
- "Given $z_v$, the subtrees are independent": confirmed, combinatorially (item 2, a
  Cartesian product) and for every product distribution on the leaves (item 4). It is
  also independent of the outside.
- "A node passes one bit upward": item 4, first sentence: given $\mathrm{val}(v)$, the
  outside labels and the inside are independent; item 2: the set of consistent
  labellings is, for each value $b$ of $v$, a product of an outside part and an inside
  part.

What the lemma does **not** say. It is a statement about the set of inputs and about
distributions on it. It says nothing about protocols or formulas. In particular,
"whatever a node has beyond its value ... is independent of everything above it"
(claim 2, not asked) is item 4 for the inputs; whether a protocol can exploit
correlations it creates itself is not addressed.

### 2.2 N52, claim 4, against Lemma 2.2 and Corollary 3.2 of K-14

Taken from `notes/k/K-14-one-sided-coins.md` (proved; ruling
`ledger/2026-12-14-K-14-chair-3.md`): Definition 1.1 (protocols with one-sided coins,
cost $c_0+\log\frac1p$, $D^1_A,D^1_B,D^1$); Lemma 2.2; Corollary 3.2. Read in the note
in full for these statements.

The seed's claim 4 has four sentences. (a) "This is K1." (b) "It amortizes the union
bound over the inputs of a node, about $\log m$ per level (the ceiling of the package)."
(c) "It does not amortize the information which coin is good at this node: by claim 1
that is new at every node." (d) "It needs coins whose quality depends on the input of
one player only."

**What Lemma 2.2 and Corollary 3.2 give.**

- For every non-constant $h$ on $m\ge1$ bits, every $k\ge1$, $f=h^{\diamond k}$, and
  every protocol with one-sided coins for $\mathrm{KW}_f$ with either player vouching,
  parameters $(c_0,p)$: $c_0+\log\frac1p>\mathrm{CC}(\mathrm{KW}_f)-k\log m-0.472\ge
  D(f)-k\log m-0.472$ (Corollary 3.2). Per level the saving
  $(D(f)-(c_0+\log\frac1p))/k$ is below $\log m+0.472/k$.
- The source of the loss is the covering step in the proof of Lemma 2.2, item 2: a
  family of $\lceil\ln|X|/p\rceil$ coin strings with a good one for every input of the
  vouching player (Lemma 2.1, a union bound over $X$). Its price is
  $\lceil\log(\ln|X|/p)\rceil$ bits; with $|X|<2^{m^k}$ this is below
  $\log\frac1p+k\log m+0.472$ (Corollary 3.2, proof).

So sentence (b) is given in this exact form: **the gap between one-sided coins and
determinism is at most $\log\ln|X|+1<k\log m+0.472$, that is at most $\log m+0.472/k$
per level, and it comes from a union bound over the inputs $X$ of the vouching player
in the whole game**, not "over the inputs of a node". The phrase "per level" is
arithmetic: $\log\ln|X|\le\log(m^k\ln2)$ because the input has $m^k$ bits. It is an
upper bound on what any one-sided-coin protocol saves. It does not say that K1, or any
protocol, saves that much. ("The ceiling of the package": the package's own statement
was not read in this run; I compare only with K-14.)

Sentence (d) is given as a hypothesis of the statement, not as a property of K1:
Corollary 3.2 holds for coins whose goodness is a predicate of one player's input
(Definition 1.1, item 3). K-14, Proposition 2.4 (proved by the same ruling) shows that
without this hypothesis the conclusion of Lemma 2.2, item 3, fails, and K-14, Lemma 2.3
(proved) gives $2k\log m+0.95$ for two-sided product coins. Whether the package's
protocol K1 is a protocol with one-sided coins is K-14's section 4 (its reading of N27),
which I did not reread; I do not use it.

Sentence (c) is **not given**. Lemma 2.2 and Corollary 3.2 bound $\mathrm{CC}-D^1$ from
above. They give no lower bound on $D^1(\mathrm{KW}_{h^{\diamond k}})$, so nothing about
"information which coin is good" being paid at every node (K-14 says so itself, section
3, "What the corollary says, and what it does not", third item). The inference "by
claim 1 that is new at every node" passes from Lemma 2.1 above (a statement about
inputs) to a statement about protocols. No step of that passage is written in the seed
or here. Sentence (a) is a name.

**Verdict on claim 4:** (b) confirmed in the corrected form above (union bound over the
inputs of the whole game, at most $\log m+0.472/k$ per level, an upper bound on any
one-sided-coin protocol's saving); (d) confirmed as a hypothesis of the ceiling; (c) not
obtained: it is a reading, wider than the proof, as the seed's own caution says.

## 3. N51, claims 1 to 4: the interface map

**Setting.** $h\colon\{0,1\}^m\to\{0,1\}$. A *factorization* is $h=\rho\circ\nu$ with
$R\subseteq\{0,1\}^c$, $\nu\colon\{0,1\}^m\to R$, $\rho\colon R\to\{0,1\}$; so
$\nu(\{0,1\}^m)\subseteq R$, and $\rho$ is a partial function on $\{0,1\}^c$ with domain
$R$. The *interface map* is $M=\nu\circ\rho^{\times m}\colon R^m\to R$,
$M(r_1,\dots,r_m)=\nu(\rho(r_1),\dots,\rho(r_m))$. Its bits $M_1,\dots,M_c$ are partial
functions on $\{0,1\}^{cm}$ with domain $R^m$. $D(\rho)$, $D(\nu)=\max_jD(\nu_j)$ and
$D(M)=\max_jD(M_j)$ are as in section 1 (partial functions: least depth of a formula
that agrees on the domain). Note that $D(\rho)$ and $D(M)$ depend on $R$. Define
$M^{[0]}=\mathrm{id}_R$ and, for $j\ge1$, $M^{[j]}\colon R^{m^j}\to R$,
$M^{[j]}(s_1,\dots,s_m)=M\big(M^{[j-1]}(s_1),\dots,M^{[j-1]}(s_m)\big)$ with
$s_i\in R^{m^{j-1}}$ the consecutive blocks.

**Proposition 3.1 (N51, claim 1).** For every factorization and every $k\ge1$:

1. $h^{\diamond k}=\rho\circ M^{[k-1]}\circ\nu^{\times m^{k-1}}$ on $\{0,1\}^{m^k}$.
2. $D(h^{\diamond k})\le D(\rho)+(k-1)\,D(M)+D(\nu)$.

*Proof.* (1) Claim: for $j\ge0$ and $x\in\{0,1\}^{m^{j+1}}$ with blocks
$x^{(1)},\dots,x^{(m)}\in\{0,1\}^{m^j}$,
$M^{[j]}(\nu^{\times m^j}(x))=\nu\big(h^{\diamond j}(x^{(1)}),\dots,h^{\diamond j}(x^{(m)})\big)$.
For $j=0$ both sides are $\nu(x)$. For $j\ge1$, split $x$ into $m$ blocks $x^{(i)}$ of
$m^j$ bits, each into $m$ blocks $x^{(i,l)}$ of $m^{j-1}$ bits. By definition and the
induction hypothesis,
$M^{[j]}(\nu^{\times m^j}(x))=M\big(\dots,\nu(h^{\diamond(j-1)}(x^{(i,1)}),\dots,h^{\diamond(j-1)}(x^{(i,m)})),\dots\big)$.
The $i$-th argument lies in $R$, and $\rho$ of it is
$h(h^{\diamond(j-1)}(x^{(i,1)}),\dots)=h^{\diamond j}(x^{(i)})$. So $M$ of these
arguments is $\nu(h^{\diamond j}(x^{(1)}),\dots,h^{\diamond j}(x^{(m)}))$. With
$j=k-1$, apply $\rho$: $\rho\circ\nu=h$ gives $h(h^{\diamond(k-1)}(x^{(1)}),\dots)=
h^{\diamond k}(x)$.

(2) Take formulas of the least depths: $P$ for $\rho$ (agrees on $R$), $Q_1,\dots,Q_c$
for $\nu$, $F_1,\dots,F_c$ for $M$ (agree on $R^m$). Build $G^{[0]}_l=Q_l$ on each block
of $m$ bits and $G^{[j]}_l=F_l$ with its $cm$ variables replaced by the formulas
$G^{[j-1]}$ of the $m$ sub-blocks (substitution lemma, section 1). By induction the
tuple $G^{[j]}$ computes $M^{[j]}\circ\nu^{\times m^j}$ on its block: the inner tuples
take values in $R^m$ (outputs of $\nu$ and of $M$ lie in $R$, since $M$ has values in
$\nu(\{0,1\}^m)$), where $F$ is correct. Finally $P$ over $G^{[k-1]}$. Depth
$D(\rho)+(k-1)D(M)+D(\nu)$. $\square$

**Proposition 3.2 (N51, claim 2).** For every factorization (one output bit of $h$ is
all that is used) and every $j\le c$: $M_j=\nu_j\diamond\rho$ as partial functions on
$R^m$, that is $M_j(r_1,\dots,r_m)=\nu_j(\rho(r_1),\dots,\rho(r_m))$. *Proof:*
definition. $\square$ The composition is "across one bit" because $\rho$ has one output
bit. The inner function $\rho$ is partial (domain $R$); this is not a composition of two
total functions unless $R=\{0,1\}^c$.

**Proposition 3.3 (N51, claim 3).** Let $h$ be **not constant**. For every
factorization:
$$D(M)\ \ge\ \max\big(D(\rho),\,\max_jD(\nu_j)\big)\ \ge\ D(h)/2 .$$
More precisely $D(M_j)\ge D(\nu_j)$ for every $j$, and $D(M_j)\ge D(\rho)$ for every $j$
such that $\nu_j$ is not constant (at least one such $j$ exists).

*Proof.* Since $h$ is not constant, $\rho$ takes both values on
$\nu(\{0,1\}^m)\subseteq R$: choose $r^0,r^1\in R$ with $\rho(r^b)=b$.

(i) $D(\nu_j)\le D(M_j)$. Let $F$ be a formula for $M_j$ on $R^m$. For $y\in\{0,1\}^m$
put block $i$ equal to $r^{y_i}$: each variable $(i,l)$ becomes the constant $r^0_l$ if
$r^0_l=r^1_l$, the literal $y_i$ if $(r^0_l,r^1_l)=(0,1)$, and $\neg y_i$ if it is
$(1,0)$. By restriction by literals (section 1) $F$ becomes a formula of no larger depth
on $y$ that computes $M_j(r^{y_1},\dots,r^{y_m})=\nu_j(\rho(r^{y_1}),\dots)=\nu_j(y)$
for every $y$ (all these points lie in $R^m$).

(ii) $D(\rho)\le D(M_j)$ when $\nu_j$ is not constant. Then $\nu_j$ depends on some
input $i$: there is $y$ with $\nu_j(y)\ne\nu_j(y\oplus e_i)$. Fix block $i'\ne i$ to the
constants $r^{y_{i'}}$ and leave block $i$ free in $R$. For $r\in R$,
$M_j(\dots,r,\dots)=\nu_j(y_1,\dots,\rho(r),\dots,y_m)$, which is $\rho(r)$ if
$\nu_j(y)=y_i$... precisely: it equals $\nu_j(y)$ when $\rho(r)=y_i$ and
$1-\nu_j(y)$ otherwise, so it is $\rho(r)\oplus y_i\oplus\nu_j(y)$, that is $\rho$ or
$\neg\rho$ on $R$. $F$ with constants substituted has no larger depth and agrees with
$\rho$ or $\neg\rho$ on $R$; by duality $D(\rho)\le D(M_j)$. Some $\nu_j$ is not
constant, for otherwise $h=\rho\circ\nu$ is constant.

(iii) $D(h)\le D(\rho)+D(\nu)$ by the substitution lemma ($\nu$ has values in $R$, where
$P$ is correct). So $\max(D(\rho),D(\nu))\ge D(h)/2$. $\square$

*Hypotheses, and where the seed is loose.* (1) "$h$ not constant" is needed for the
first inequality: if $h\equiv0$, take $R=\{0,1\}^c$, $\nu$ constant $r_0$, $\rho$ any
function with $\rho(r_0)=0$; then $M$ is constant, $D(M)=0$, while $D(\rho)$ can be
as large as for any function of $c$ bits. (The second inequality is then trivial.) (2) The
seed's "this gives $\nu_j$ by a projection" is a substitution of literals and constants,
not a projection; depth does not rise either way. (3) The seed's "fix all blocks but one
so that a bit of $\nu$ depends on the free block" needs a non-constant $\nu_j$, which
exists when $h$ is not constant. (4) "Depth of a map" is the maximum over output bits,
and every depth involving $\rho$ or $M$ is that of a partial function on $R$ or $R^m$.

**Corollary 3.4 (N51, claim 4, as a statement).** Let $h$ be not constant, $k\ge1$, and
let $B(\rho,\nu,k)=D(\rho)+(k-1)D(M)+D(\nu)$ be the bound of Proposition 3.1. Then for
every factorization:

1. $B(\rho,\nu,k)\ge D(h)+(k-1)\,D(M)\ge D(h)+(k-1)\max(D(\rho),D(\nu))\ge
   \frac{k+1}2D(h)$.
2. Let $j^*$ be an index with $D(\nu_{j^*})=D(\nu)$. Then the saving of the scheme
   against the rule satisfies
   $$k\,D(h)-B(\rho,\nu,k)\ \le\ (k-1)\big(D(h)-D(M)\big)\ \le\ (k-1)\big(D(\nu_{j^*})+D(\rho)-D(\nu_{j^*}\diamond\rho)\big).$$
   So a saving of $\delta$ per level, in the sense $B\le kD(h)-(k-1)\delta$, forces the
   one-level composition $\nu_{j^*}\diamond\rho$ across one bit (with $\rho$ partial on
   $R$) to have depth at most $D(\nu_{j^*})+D(\rho)-\delta$.

*Proof.* (1): $D(\rho)+D(\nu)\ge D(h)$ (Proposition 3.3 (iii)) and Proposition 3.3.
(2): the first inequality is (1) rearranged. For the second,
$D(h)\le D(\rho)+D(\nu_{j^*})$ and $D(M)\ge D(M_{j^*})=D(\nu_{j^*}\diamond\rho)$
(Proposition 3.2). $\square$

What the corollary does **not** say: it is a statement about the upper bound $B$ of the
scheme, not a lower bound on $D(h^{\diamond k})$. "The scheme is circular for one bit"
is a reading: the saving of the scheme is bounded by the additivity defect of one
composition $\nu_{j^*}\diamond\rho$, which is again a composition across a one-bit
interface, but of a different pair (a total $\nu_{j^*}$ on $m$ bits after a partial
$\rho$ on $R$), not of $h$ with itself. Nothing here shows that such a defect is small.
The seed's sentence "no factorization ... gives less than $(k+1)D(h)/2$ by claim 1" is
item 1, confirmed.

Two trivial factorizations show that item 1 is not tight in general but the scheme
contains the composed formula: $R=\{0,1\}$, $\nu=h$, $\rho=\mathrm{id}$ gives $M=h$ and
$B=kD(h)$; $R=\{0,1\}^m$, $\nu=\mathrm{id}$, $\rho=h$ gives $M=h^{\times m}$ and
$B=kD(h)$.
