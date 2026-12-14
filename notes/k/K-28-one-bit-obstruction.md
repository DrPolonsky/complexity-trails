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
