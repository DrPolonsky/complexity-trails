# K-28. The one-bit obstruction: seeds N51 to N55

Builder note, run 345, 14 Dec 2026. Status of everything argued here: **derived** (not
audited). Computations: `checks/K-28_small_cases.py` and its log (section 7); they
are tests beside the arguments, not steps of them. The seeds N51 to N55 of `e2/STATE.md` are claims of an analysis
session. Each is argued here, corrected or refuted; none is used as a step.

## 1. Definitions and conventions

**Formulas.** De Morgan formulas: gates $\wedge,\vee$ of fan-in 2; leaves are literals
$x_j$, $\neg x_j$, or the constants $0,1$. A leaf has depth 0; the depth of a formula is
the largest number of gates on a path from the root to a leaf. Non-uniform: one fixed
function at a time.

*Simplification.* Bottom-up, from the leaves to the root: at a gate with a constant
child apply $0\wedge A\to0$, $1\wedge A\to A$, $0\vee A\to A$, $1\vee A\to1$ (and
symmetrically). Afterwards no constant is left below a gate. The result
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

**Substitution lemma** (used throughout; routine, argued here). Let $F$ be a formula on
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
protocol tree). Taken from `notes/k/K-14-one-sided-coins.md`: Lemma 1.4 (status
proved: ruling `ledger/2026-12-14-K-14-chair-3.md`, its table, row "Lemma 1.4"), $\mathrm{CC}(\mathrm{KW}_f)\le D(f)$;
the reverse inequality $D(f)\le\mathrm{CC}(\mathrm{KW}_f)$ is cited there as K-12,
Lemma 2.1 (`notes/k/K-12-k-level-protocol.md`; status proved: ruling
`ledger/2026-12-13-K-12-chair-1.md`, its table, row "Lemma 2.1"; I did not reread its
proof). In section 5 I prove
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
(`notes/k/K-14-one-sided-coins.md`, Lemma 3.1; status proved: ruling
`ledger/2026-12-14-K-14-chair-3.md`, its table, row "Lemma 3.1"), and $n_0(b)=1$. If $h\equiv c$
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

The statements of `notes/k/K-14-one-sided-coins.md` that this section uses stand in the
table below (form set by the chair's ruling `ledger/2026-12-14-K-28-chair-1.md`, item 2,
after the second audit, N1, N3, N4). Each row gives the place in K-14; the statement in
the words of K-14, copied from the note with every hypothesis; the measure it speaks of
and the relations for which it is stated; and the status that the ruling
`ledger/2026-12-14-K-14-chair-3.md` gives it, in the ruling's word, with the place in the
ruling. "Table of the ruling" means its section "The statements, where each is written,
and who read it". In the cells, K-14's $|\cdot|$ is written $\lvert\cdot\rvert$, since a
table cell cannot hold a bar; nothing else is changed. A row whose status is not
"proved" is marked again at each use below.

| Row | Place in K-14 | Statement, in the words of K-14 | Measure; relations | Status in the ruling |
| --- | --- | --- | --- | --- |
| Q1 | Definition 1.1, section 1 | "Let $R\subseteq X\times Y\times Z$ be a relation, $c_0\ge0$ an integer, $0<p\le1$. A protocol with one-sided coins for $R$, Alice vouching, with parameters $(c_0,p)$, is a triple $(\mathcal R,\Pi,G)$: 1. $\mathcal R$ is a finite non-empty set (the coin strings); 2. $\Pi=(\Pi_\rho)_{\rho\in\mathcal R}$, each $\Pi_\rho$ a protocol tree over $X\times Y$ of depth at most $c_0$ (labels in $Z$); 3. $G\subseteq X\times\mathcal R$, a predicate of $x$ and $\rho$ only ("$\rho$ is good for $x$"); such that (a) every $x\in X$ has $\lvert\{\rho:G(x,\rho)\}\rvert\ge p\,\lvert\mathcal R\rvert$; and (b) if $G(x,\rho)$, then for every $y\in Y$ the run of $\Pi_\rho$ on $(x,y)$ ends at a label $z$ with $(x,y,z)\in R$. The *cost* is $c_0+\log\frac1p$. $D^1_A(R)=\inf\{c_0+\log\frac1p\}$ over all such triples. *Players exchanged*: $G\subseteq Y\times\mathcal R$, (a) for every $y$, (b) for every $x$; the measure is $D^1_B(R)$. $D^1(R)=\min(D^1_A(R),D^1_B(R))$." | defines $D^1_A$ (Alice vouching), $D^1_B$ (Bob vouching), $D^1$ (the minimum); a general relation | a definition: not listed in the ruling (its conventions paragraph, before its table, describes it, without a status) |
| Q2 | Definition 1.3, section 1 | "$\mathcal R=\mathcal R_A\times\mathcal R_B$, trees $\Pi_{\rho,\tau}$ of depth at most $c_0$, $G_A\subseteq X\times\mathcal R_A$, $G_B\subseteq Y\times\mathcal R_B$, with densities at least $p_A$ and $p_B$, and $\Pi_{\rho,\tau}$ correct on $(x,y)$ whenever $G_A(x,\rho)$ and $G_B(y,\tau)$. This is **not** a protocol with one-sided coins: goodness of $(\rho,\tau)$ depends on both inputs. It is the form of "two announcements" in N30." | both players (two-sided product coins); a general relation | a definition: not listed in the ruling |
| Q3 | Lemma 2.1, section 2 | "Let $U$ be a finite non-empty set, $\mathcal R$ finite, and for every $u\in U$ let $Q_u\subseteq\mathcal R$ with $\lvert Q_u\rvert\ge p\lvert\mathcal R\rvert$, $0<p\le1$. If $\lvert U\rvert\ge2$, there are $\rho_1,\dots,\rho_t\in\mathcal R$ with $t=\lceil\ln\lvert U\rvert/p\rceil$ such that every $Q_u$ contains some $\rho_i$. If $\lvert U\rvert=1$, $t=1$ suffices." | no measure (a cover of a set $U$) | proved (table of the ruling, row "Lemma 2.1") |
| Q4 | the remark after the proof of Lemma 2.1, section 2, first sentence | "(The seed's random choice gives the same $t$: a fixed $u$ is missed by $t$ independent uniform strings with probability $(1-p)^t<e^{-pt}\le1/\lvert U\rvert$, and the expected number of missed $u$ is below 1." | no measure | not listed in the ruling |
| Q5 | Lemma 2.2, preamble and item 1, section 2 | "Let $(\mathcal R,\Pi,G)$ be a protocol with one-sided coins for $R$, Alice vouching, parameters $(c_0,p)$. Write $\lceil r\rceil^+=\max(0,\lceil r\rceil)$. 1. If $\lvert X\rvert=1$: $\mathrm{CC}(R)\le c_0$." | Alice vouching, one protocol; a general relation | proved (table of the ruling, row "Lemma 2.2, items 1 to 6") |
| Q6 | Lemma 2.2, item 2 (preamble as in Q5) | "2. If $\lvert X\rvert\ge2$: $\mathrm{CC}(R)\le c_0+\bigl\lceil\log\frac{\ln\lvert X\rvert}{p}\bigr\rceil^+$." | Alice vouching, one protocol; a general relation | proved (table of the ruling, row "Lemma 2.2, items 1 to 6") |
| Q7 | Lemma 2.2, item 3 (preamble as in Q5) | "3. If $\lvert X\rvert\ge2$: $\mathrm{CC}(R)<c_0+\log\frac1p+\log\ln\lvert X\rvert+1$. Hence $D^1_A(R)\le\mathrm{CC}(R)\le D^1_A(R)+\log\ln\lvert X\rvert+1$." | Alice vouching: one protocol, and $D^1_A$; a general relation | proved (table of the ruling, row "Lemma 2.2, items 1 to 6") |
| Q8 | Lemma 2.2, item 4 (preamble as in Q5) | "4. The same with the players exchanged and $\lvert Y\rvert$ in place of $\lvert X\rvert$." | Bob vouching: one protocol, and $D^1_B$; a general relation | proved (table of the ruling, row "Lemma 2.2, items 1 to 6") |
| Q9 | section 2, the paragraph "With the minimum over both players the inequality is false", its statement (its proof follows it there) | "Read with $D^1=\min(D^1_A,D^1_B)$ of Definition 1.1, the inequality $D(R)\le D^1(R)+\log\ln\lvert X\rvert+2$ fails. Example (given by the referee of this note): $q=9$, $X=\{0,1,2\}$, $Y=Z=\mathbb F_2^q\setminus\{0\}$, and $(x,y,a)\in R$ iff $\langle a,y\rangle=1$ (inner product over $\mathbb F_2$); Alice's input plays no part." | the minimum $D^1$; one relation, which is not a Karchmer-Wigderson game | derived (the ruling, "What keeps a weaker status", item 2: "the example that shows the seed's inequality false for the minimum") |
| Q10 | the same paragraph, its last part | "**What holds for the minimum:** if $\max(\lvert X\rvert,\lvert Y\rvert)\ge2$, then $\mathrm{CC}(R)\le D^1(R)+\log\ln\max(\lvert X\rvert,\lvert Y\rvert)+1$." | the minimum $D^1$; a general relation | derived (the ruling, "What keeps a weaker status", item 2: "the bound for the minimum") |
| Q11 | Lemma 2.3, section 2 | "In the setting of Definition 1.3, with $\lvert X\rvert,\lvert Y\rvert\ge2$: $\mathrm{CC}(R)\le c_0+\lceil\log\frac{\ln\lvert X\rvert}{p_A}\rceil^++\lceil\log\frac{\ln\lvert Y\rvert}{p_B}\rceil^+<c_0+\log\frac1{p_A}+\log\frac1{p_B}+\log\ln\lvert X\rvert+\log\ln\lvert Y\rvert+2$. If $\lvert X\rvert=1$ the term for $X$ is $0$ (and likewise for $Y$)." | both players (product coins), one protocol; a general relation | proved (table of the ruling, row "Lemma 2.3") |
| Q12 | Proposition 2.4, section 2 | "Drop the requirement that $G$ depend on $x$ only: let $G\subseteq X\times Y\times\mathcal R$, with (a) for every pair and (b) for every good triple. Then the conclusion of Lemma 2.2, item 3, fails: for every $N\ge16$ there is $f$ on $N$ bits whose game has such a protocol with $c_0+\log\frac1p=\log N$, while $\mathrm{CC}(\mathrm{KW}_f)\ge D(f)>2\log N+2>\log N+\log\ln\lvert X\rvert+1$, and $\lvert X\rvert\ge2$." | goodness read from both inputs; the game $\mathrm{KW}_f$ of one $f$ for each $N$ | proved (table of the ruling, row "Proposition 2.4") |
| Q13 | Corollary 3.2, section 3 | "Let $m\ge1$, let $h$ on $m$ bits be non-constant, $k\ge1$, $f=h^{\diamond k}$. Let $R=\mathrm{KW}_f$: $X=f^{-1}(1)$, $Y=f^{-1}(0)$, both non-empty by Lemma 3.1, $X,Y\subseteq\{0,1\}^{m^k}$. For every protocol with one-sided coins for $R$, with either player vouching, with parameters $(c_0,p)$: $$c_0+\log\tfrac1p\ >\ \mathrm{CC}(R)-k\log m-0.472\ \ge\ D(f)-k\log m-0.472 .$$ The same holds for the monotone game of a monotone non-constant $h$, with $D_m(f)$. Per level: $$\frac{D(f)-(c_0+\log\frac1p)}{k}\ <\ \log m+\frac{0.472}{k}\ \le\ \log m+\frac2k .$$" | either player vouching, each protocol; the game $\mathrm{KW}_{h^{\diamond k}}$ (and the monotone game) | proved (table of the ruling, row "Corollary 3.2") |
| Q14 | section 3, the paragraph "What the corollary says, and what it does not", second item | "It does **not** cover goodness that depends on both inputs. For product coins (Definition 1.3; "two announcements") Lemma 2.3 (with its last sentence when $\lvert X\rvert=1$ or $\lvert Y\rvert=1$, where that side's term is $0$, below $\log\frac1{p_A}+k\log m+0.472$, resp. the same with $p_B$) gives the ceiling $D(f)-(c_0+\log\frac1{p_A}+\log\frac1{p_B})<2k\log m+0.95$: at most $2\log m+1/k$ per level. For coins whose goodness is a joint predicate, Proposition 2.4 and its proof show at $k=1$ ($h=f$ on $N$ bits, so $m=N$): $D(f)-(c_0+\log\frac1p)>N-\log\log(6N)-1-\log N$, which exceeds $a\log N+b$ for any fixed $a,b$ once $N$ is large. So no ceiling of the form $a\,k\log m+b$ holds at $k=1$. For $k\ge2$ nothing is proved here." | both players (product coins), and joint goodness; $\mathrm{KW}_{h^{\diamond k}}$ | not listed in the ruling |
| Q15 | the same paragraph, third item | "It says nothing about how small $D^1(\mathrm{KW}_f)$ itself is. The seed's reading ("a kernel that refutes $H(t)$ of N7 for $t=\omega(\log m)$ must lose, per level, more than $O(\log m)$; one-sided coins cannot do this") is confirmed in this form: the part of a saving that comes from passing to one-sided coins and naming a string is at most $\log m+0.472/k$ per level (at most $2\log m+1/k$ with two announcements). A refuter of $H(t)$ would need $D^1(\mathrm{KW}_{h^{\diamond k}})$ itself to be small; the corollary does not speak to that." | the minimum $D^1$; $\mathrm{KW}_{h^{\diamond k}}$ | not listed in the ruling |

The seed's claim 4 has four sentences. (a) "This is K1." (b) "It amortizes the union
bound over the inputs of a node, about $\log m$ per level (the ceiling of the package)."
(c) "It does not amortize the information which coin is good at this node: by claim 1
that is new at every node." (d) "It needs coins whose quality depends on the input of
one player only."

**What follows for sentence (b), case by case.** Let $h$ on $m\ge1$ bits be not
constant, $k\ge1$, $f=h^{\diamond k}$, $R=\mathrm{KW}_f$; note $|X|,|Y|\le2^{m^k}-1$.

1. *Alice vouching, $|X|\ge2$* (row Q7): every such protocol has
   $\mathrm{CC}(R)-(c_0+\log\frac1p)<\log\ln|X|+1<k\log m+0.472$, and
   $\mathrm{CC}(R)-D^1_A(R)\le\log\ln|X|+1$. The price comes from the covering step
   (row Q3 with $U=X$, in K-14's proof of row Q6): Alice names one of
   $\lceil\ln|X|/p\rceil$ strings.
2. *Alice vouching, $|X|=1$* (row Q5): $\mathrm{CC}(R)\le c_0\le
   c_0+\log\frac1p$, so the gap is at most $0$ and $\mathrm{CC}(R)\le D^1_A(R)$. The
   expression $\log\ln|X|+1$ is not defined there ($\log\ln1=-\infty$), and the bound of
   case 1 must not be read at $|X|=1$. The case occurs: $h=\wedge_m$ gives
   $X=\{1^{m^k}\}$.
3. *Bob vouching:* cases 1 and 2 with $|Y|$ and $D^1_B$ (row Q8); $|Y|=1$
   occurs for $h=\vee_m$.
4. *The minimum $D^1$:* $\mathrm{CC}(R)-D^1(R)\le\log\ln\max(|X|,|Y|)+1$. This is row
   Q10, which the ruling lists as **derived**; so this case is derived at most. The same
   bound follows from row Q5 (proved), row Q7 (proved) and row Q8 (proved): for each side, Q7 (or Q5 when that
   side has one input, as $\log\ln2+1>0$) bounds $\mathrm{CC}(R)$ by that side's $D^1$
   plus at most $\log\ln\max(|X|,|Y|)+1$, and $\ln$ is increasing. Here
   $\max(|X|,|Y|)\ge2$ as soon as $m^k\ge2$, and for $m^k=1$ the game is that of a
   literal, $\mathrm{CC}=0$. With $|X|$ alone in place of the maximum the bound for $D^1$
   is false for general relations: row Q9, which the ruling lists as **derived**. Its
   relation is not a Karchmer-Wigderson game (Alice's input plays no part), so it shows
   nothing for $R=\mathrm{KW}_{h^{\diamond k}}$ (second audit, N3).
5. *In every case* (row Q13): $c_0+\log\frac1p>\mathrm{CC}(R)-k\log m-0.472$ for
   every protocol with either player vouching, hence $\mathrm{CC}(R)-D^1(R)\le k\log
   m+0.472$ (an infimum of costs each above $\mathrm{CC}(R)-k\log m-0.472$), and per
   level $(D(f)-(c_0+\log\frac1p))/k<\log m+0.472/k$.

So sentence (b) is given in this form: **the gap between one-sided coins and
determinism, for any protocol with one-sided coins and either player vouching, is below
$k\log m+0.472$, that is below $\log m+0.472/k$ per level; when the vouching side has at
least two inputs, its gap is below $\log\ln(\text{its number of inputs})+1$, and this
comes from covering that side's inputs in the whole game (a greedy cover; a union bound
gives the same count), not "the inputs of a node"; when it has one input, the gap is at
most $0$.** This form rests on row Q3 (proved), row Q5 (proved), row Q6 (proved), row
Q7 (proved), row Q8 (proved) and row Q13 (proved), each status as the table gives it.
The remark that a union bound gives the same count is row Q4, not listed in the
ruling, and nothing here rests on it. Case 4 (row Q10, derived) is not part of this
form. The phrase "per level" is arithmetic: $\log\ln|X|<\log(m^k\ln2)$ because the
input has $m^k$ bits. It is an upper bound on what any one-sided-coin protocol saves. It
does not say that K1, or any protocol, saves that much. ("The ceiling of the package":
the package's own statement was not read in this run or the first; I compare only with
K-14.)

**Sentence (d)** is given as a hypothesis of the statement, not as a property of K1:
row Q13 (proved) holds for coins whose goodness is a predicate of one player's input
(the definition in row Q1, item 3; a definition, not listed in the ruling). Row Q12
(proved) shows that without this hypothesis the conclusion of row Q7 fails. For
two-sided product coins (row Q2, a definition, not listed in the ruling), K-14's
paragraph after Corollary 3.2 (row Q14, not listed in the ruling) derives from Lemma 2.3
(row Q11, proved) the weaker ceiling $2k\log m+0.95$ (with the term of a side dropped
when that side has one input). Whether the package's protocol K1 is a protocol with
one-sided coins is K-14's section 4 (its reading of N27; the ruling lists that reading
as derived, "What keeps a weaker status", item 2), which I did not reread; I do not use
it.

Sentence (c) is **not given**. Row Q7 (proved), row Q8 (proved) and row Q13 (proved)
bound $\mathrm{CC}-D^1_A$, $\mathrm{CC}-D^1_B$ and the gap of each protocol from above.
They give no lower bound on $D^1(\mathrm{KW}_{h^{\diamond k}})$, so nothing about
"information which coin is good" being paid at every node (K-14 says so itself: row Q15,
not listed in the ruling). The inference "by
claim 1 that is new at every node" passes from Lemma 2.1 of this note (a statement about
inputs) to a statement about protocols. No step of that passage is written in the seed
or here. Sentence (a) is a name.

**Verdict on claim 4:** (b) confirmed in the corrected form above (for either player
vouching, gap below $k\log m+0.472$, that is below $\log m+0.472/k$ per level; from a
cover of the vouching side's inputs in the whole game when that side has at least two
inputs, gap at most $0$ when it has one; an upper bound on any one-sided-coin
protocol's saving); (d) confirmed as a hypothesis of the ceiling; (c) not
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

*The last sentence of N51, claim 1* ("This is the scheme of N49: there the interface map
is the sum mod 2"; added after the first audit, m6). N49's kernel
$H(u,v)=\pi(\pi^{-1}(u)\oplus\pi^{-1}(v))$ has two inputs and a value of $c$ bits, so it
lies outside the setting of this section (one output bit). Extend the definitions to a
kernel $H\colon(\{0,1\}^c)^m\to\{0,1\}^c$: $H^{\diamond0}=\mathrm{id}$ on $\{0,1\}^c$, a
factorization $H=\rho\circ\nu$ with $\nu\colon(\{0,1\}^c)^m\to R$, $\rho\colon
R\to\{0,1\}^c$, and $M=\nu\circ\rho^{\times m}$. The proof of Proposition 3.1 (1) uses
only $\rho\circ\nu=H$ and goes through word for word. For N49 ($m=2$) take
$R=\{0,1\}^c$, $\nu(u,v)=\pi^{-1}(u)\oplus\pi^{-1}(v)$, $\rho=\pi$: then
$M(r_1,r_2)=\pi^{-1}(\pi(r_1))\oplus\pi^{-1}(\pi(r_2))=r_1\oplus r_2$, the sum mod 2. So
the sentence holds under this extension. Nothing else in the note uses it, and the
claims of N49 are not treated here.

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
$M_j(\dots,r,\dots)=\nu_j(y_1,\dots,\rho(r),\dots,y_m)$. It equals $\nu_j(y)$ when
$\rho(r)=y_i$ and $1-\nu_j(y)$ otherwise, so it is $\rho(r)\oplus y_i\oplus\nu_j(y)$, that is $\rho$ or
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
   Let $k\ge2$ and $\delta$ real. Then a saving of $\delta$ per level, in the sense
   $B\le kD(h)-(k-1)\delta$, forces the one-level composition $\nu_{j^*}\diamond\rho$
   across one bit (with $\rho$ partial on $R$) to have depth at most
   $D(\nu_{j^*})+D(\rho)-\delta$.
3. *(The case $k=1$.)* At $k=1$ the scheme saves nothing: $B(\rho,\nu,1)=D(\rho)+D(\nu)
   \ge D(h)$. The condition $B\le D(h)-0\cdot\delta$ then says only $B=D(h)$ and
   bounds no composition: for $h=\wedge_2$, $R=\{0,1\}$, $\nu=h$, $\rho=\mathrm{id}$,
   $\delta=1$ it holds ($B=1=D(h)$), while $D(\nu_1\diamond\rho)=D(h)=1>
   D(\nu_1)+D(\rho)-\delta=0$ (first audit, D1; log `checks/K-28_constants.log`, part 5,
   the line "D(and2) = 1, B = 1").

*Proof.* (1): $D(\rho)+D(\nu)\ge D(h)$ (Proposition 3.3 (iii)) and Proposition 3.3.
(2): the first inequality is (1) rearranged. For the second,
$D(h)\le D(\rho)+D(\nu_{j^*})$ and $D(M)\ge D(M_{j^*})=D(\nu_{j^*}\diamond\rho)$
(Proposition 3.2). Both inequalities hold for every $k\ge1$. For the last sentence let
$k\ge2$: the hypothesis gives $(k-1)\delta\le kD(h)-B$, so by the display
$(k-1)\delta\le(k-1)\big(D(\nu_{j^*})+D(\rho)-D(\nu_{j^*}\diamond\rho)\big)$; divide by
$k-1>0$. (3): $D(h)\le D(\rho)+D(\nu)$ (Proposition 3.3 (iii)); the example is a direct
check ($D(\mathrm{id})=0$, $D(\wedge_2)=1$). $\square$

What the corollary does **not** say: it is a statement about the upper bound $B$ of the
scheme, not a lower bound on $D(h^{\diamond k})$. "The scheme is circular for one bit"
is a reading: for $k\ge2$ the saving of the scheme is at most $k-1$ times the additivity
defect of one composition $\nu_{j^*}\diamond\rho$ (at $k=1$ there is no saving), which is again a composition across a one-bit
interface, but of a different pair (a total $\nu_{j^*}$ on $m$ bits after a partial
$\rho$ on $R$), not of $h$ with itself. Nothing here shows that such a defect is small.
The seed's sentence "no factorization ... gives less than $(k+1)D(h)/2$ by claim 1" is
item 1, confirmed.

Two trivial factorizations show that item 1 is not tight in general but the scheme
contains the composed formula: $R=\{0,1\}$, $\nu=h$, $\rho=\mathrm{id}$ gives $M=h$ and
$B=kD(h)$; $R=\{0,1\}^m$, $\nu=\mathrm{id}$, $\rho=h$ gives $M=h^{\times m}$ and
$B=kD(h)$.

## 4. N55, claims 1 to 3 (and claim 5): no self-similar square for a random kernel

**Setting.** $m\ge3$. $h$ is uniform among all functions $\{0,1\}^m\to\{0,1\}$, that is
its $2^m$ values are independent uniform bits. $\sigma\colon\{0,1\}^{m\times m}\to
\{0,1\}^m$ is fixed (it does not depend on $h$). "The identity" is
$(h\diamond h)(X)=h(\sigma(X))$ for every $X\in\{0,1\}^{m\times m}$.

**Notation.** For distinct $r,r'\in\{0,1\}^m$ and $c\in\{0,1\}^m$, $X(r,r';c)$ is the
matrix whose row $i$ is $r$ if $c_i=0$ and $r'$ if $c_i=1$;
$\tau_{r,r'}(c)=\sigma(X(r,r';c))$. $\bar c$ is the complement of $c$.

**Lemma 4.1 (forced equations).** If the identity holds and $(h(r),h(r'))=(0,1)$, then
$h(\tau_{r,r'}(c))=h(c)$ for every $c$. If it holds and $(h(r),h(r'))=(1,0)$, then
$h(\tau_{r,r'}(c))=h(\bar c)$ for every $c$.

*Proof.* The inner values of $X(r,r';c)$ are $c$ in the first case and $\bar c$ in the
second; the identity at $X(r,r';c)$ is the equation. $\square$

**Lemma 4.2 (one case is rich).** For every pair, $|\{c:\tau(c)\ne c\}|+|\{c:\tau(c)\ne
\bar c\}|\ge2^m$. So one of the two sets has at least $2^{m-1}$ elements.

*Proof.* $c\ne\bar c$, so for each $c$ at least one of $\tau(c)\ne c$, $\tau(c)\ne\bar
c$ holds. $\square$

**Lemma 4.3 (rank).** Let $W\subseteq\{0,1\}^m$, $U\subseteq\{0,1\}^m\setminus W$, and
$\varphi\colon U\to\{0,1\}^m$ with $\varphi(u)\ne u$. Consider, over $\mathbb F_2$, the
linear forms $\ell_u=e_u+e_{\varphi(u)}$ in the unknowns $(e_w)_{w\notin W}$, where
$e_w:=0$ for $w\in W$. Their rank is at least $|U|/2$.

*Proof.* Let $G$ be the multigraph on $(\{0,1\}^m\setminus W)\cup\{g\}$ with one edge
$\{u,\hat\varphi(u)\}$ for each $u\in U$, where $\hat\varphi(u)=\varphi(u)$ if
$\varphi(u)\notin W$ and $\hat\varphi(u)=g$ otherwise. Orient each edge $u\to
\hat\varphi(u)$: out-degree 1 on $U$, 0 elsewhere (in particular at $g$); no loops.
(a) *A forest is independent.* If a non-empty set $F$ of edges forms a forest and
$\sum_{u\in F}\ell_u=0$, every vertex other than $g$ has even degree in $F$. A non-empty
finite forest has at least two vertices of degree 1, and at most one of them is $g$: a
contradiction. (b) *A large forest exists.* In a connected component $K$ the number of
edges is the number of its vertices of out-degree 1, at most $|V(K)|$; so $K$ has at most
one cycle (edges $-$ vertices $+1\le1$). If $K$ has a cycle, its edges equal its vertices,
so every vertex of $K$ has out-degree 1, so $g\notin K$ and all vertices of $K$ lie in
$U$; the cycle has length at least 2 (no loops; a 2-cycle $u\to v\to u$ is a double
edge). Delete one edge of the cycle in each such component: the rest is a forest. Each
deleted edge belongs to a component with at least 2 edges, so at most $|U|/2$ edges are
deleted. $\square$

**Proposition 4.4 (N55, claims 1 and 2, extended range).** For every $m\ge3$ and every
fixed $\sigma$:
$$\Pr_h[\,h\diamond h=h\circ\sigma\,]\ \le\ (3/4)^{2^{m-3}}+2^{-2^{m-3}}\ \le\ 2\,(3/4)^{2^{m-3}} .$$

*Proof.* Let $T=2^{m-3}$ and choose $T$ pairs $(r_t,r'_t)$ with all $2T$ points distinct
(possible, $2T\le2^m$); let $W$ be the set of these points. For each $t$ choose a case
$\epsilon_t$ by Lemma 4.2 (applied to $\tau_t=\tau_{r_t,r'_t}$, which depends on $\sigma$
only): $\epsilon_t=A$ if $|\{c:\tau_t(c)\ne c\}|\ge2^{m-1}$, else $\epsilon_t=B$ (then
$|\{c:\tau_t(c)\ne\bar c\}|\ge2^{m-1}$). Let $E_t$ be the event
$(h(r_t),h(r'_t))=(0,1)$ if $\epsilon_t=A$, $=(1,0)$ if $\epsilon_t=B$.

*The events.* $E_t$ depends only on $h$ at the two points of pair $t$. The pairs are
disjoint, so $E_1,\dots,E_T$ are independent, each of probability $1/4$:
$\Pr[\text{no }E_t]=(3/4)^T$. This is the first point of the seed's caution: the
independence holds because the cases $\epsilon_t$ are chosen before $h$ is drawn (from
$\sigma$ alone) and the pairs are disjoint.

*The equations after revealing.* Condition on the values $h|_W=w$ such that some $E_t$
holds; let $t^*$ be the least such $t$ (a function of $w$). The values $h|_{\{0,1\}^m
\setminus W}$ are still independent and uniform, and independent of $w$. Let
$\psi=\mathrm{id}$ if $\epsilon_{t^*}=A$ and $\psi(c)=\bar c$ if $B$; $\psi$ is a
bijection. Put $\varphi=\tau_{t^*}\circ\psi^{-1}$. By Lemma 4.1 the identity implies
$h(u)=h(\varphi(u))$ for every $u$. By the choice of the case, at least $2^{m-1}$ values
$u$ have $\varphi(u)\ne u$. Let $U$ be those with $u\notin W$: $|U|\ge2^{m-1}-2T=2^{m-2}$.
The equations $h(u)+h(\varphi(u))=0$, $u\in U$, read as $\ell_u(h)=\beta_u$ with
$\beta_u=h(\varphi(u))$ if $\varphi(u)\in W$ (a known constant) and $\beta_u=0$
otherwise. By Lemma 4.3 some $T'\ge|U|/2\ge2^{m-3}=T$ of the forms are independent. An
independent family of $T'$ forms maps the uniform unknowns to a uniform vector of
$\mathbb F_2^{T'}$, so the probability that all hold is $2^{-T'}\le2^{-T}$. This is
the second point of the caution: the rank is taken in the unrevealed values only, with
the revealed values as constants, and the equations with $u\in W$ are dropped.

*Sum.* $\Pr[\text{identity}]\le\Pr[\text{no }E_t]+\Pr[\text{identity}\mid\text{some
}E_t]\le(3/4)^T+2^{-T}$, and $2^{-T}\le(3/4)^T$. $\square$

*Difference from the seed.* The seed states $m\ge6$; the claim is true as stated, and
the proof works for every $m\ge3$. The bound $(3/4)^T+2^{-T}$ is below 1 from $m=4$ on
($13/16$ at $m=4$); the seed's form $2(3/4)^T$ is below 1 from $m=5$ on ($9/8$ at $m=4$,
$81/128$ at $m=5$); both exact, log `checks/K-28_constants.log`, part 2, the lines "m=4:"
and "m=5:" (first audit, m1, m2; the value at $m=5$ was written $27/32$ before the second
audit, N2). The seed's sentence "Each $u$ has one equation, and a
cycle loses one" is Lemma 4.3, (b); that a component with a cycle has at least two
equations, which the seed does not say, is what gives the factor $1/2$. Otherwise
confirmed.

**Lemma 4.5 (count; N55, claim 3, first sentence).** For $n\ge1$ variables and $d\ge0$,
at most $2^{2^d-1}(2n+2)^{2^d}$ functions on $n$ bits have $D\le d$. For $n=m^2$ this is
at most $2^{2^d(3+2\log m)}$, and at most $2^{m2^d(3+2\log m)}$ maps
$\sigma\colon\{0,1\}^{m\times m}\to\{0,1\}^m$ have all $m$ output bits of depth at most
$d$.

*Proof.* Pad a formula of depth $e<d$ to depth exactly $d$ by replacing a leaf $\lambda$
of depth less than $d$ with $\lambda\wedge\lambda$, repeatedly; the function is
unchanged. A formula on the complete binary tree of depth $d$ is fixed by $2^d-1$ gate
types and $2^d$ leaf labels among $2n$ literals and 2 constants. With $n=m^2$:
$2\cdot(2m^2+2)=4(m^2+1)\le8m^2$, so the count is at most $(8m^2)^{2^d}=2^{2^d(3+2\log
m)}$. The bits of $\sigma$ are chosen independently: $m$-th power. $\square$

**Proposition 4.6 (N55, claim 3).** For $m\ge4$ and $d\le m-\log m-\log\log m-7$:
$$\Pr_h\big[\exists\sigma:\ D(\sigma)\le d,\ h\diamond h=h\circ\sigma\big]\ \le\
2^{\,1-0.0245\cdot2^m} .$$

*Proof.* Union bound over the $\sigma$ of Lemma 4.5 with Proposition 4.4:
$\log\Pr\le1+m2^d(3+2\log m)-2^{m-3}\log\frac43$. With $2^d\le2^m/(128\,m\log m)$:
$m2^d(3+2\log m)\le2^m\big(\frac3{128\log m}+\frac1{64}\big)\le2^m\cdot\frac7{256}$ for
$\log m\ge2$, and $\frac7{256}=0.02734375\le0.02735$ (rounded up). And
$\frac18\log\frac43=0.0518796\ldots\ge0.05187$ (rounded down; exactly:
$2^{158504}\ge3^{100000}$). So $\log\Pr\le1-(0.05187-0.02735)\,2^m=1-0.02452\cdot2^m\le
1-0.0245\cdot2^m$. (Repaired after the first audit, D3: the first version wrote
$\frac18\log\frac43\ge0.05188$, which is false. Each constant is checked in exact
arithmetic in `checks/K-28_constants.py`, part 1; the values are those of its log
`checks/K-28_constants.log`, part 1, the lines "(1/8) log2(4/3) enclosed in",
"(1/8) log2(4/3) >= 0.05187", "first version", "3/(128*2) + 1/64 = 7/256" and
"0.05187 - 0.02735 = 0.02452".) $\square$

So claim 3 is confirmed, with the rate. (If the bound on $d$ is negative, the set of
$\sigma$ is empty and the statement is empty.)

**N55, claim 5: not obtained for $s\ge m$.** I did not obtain the wider form
$h\diamond h=\Phi\circ\Sigma$ in the range the seed names ($\Sigma$ with $s=O(m)$
output bits, $s\ge m$). The identity has a solution $\Phi$ if and only if
$h\diamond h$ is constant on every fibre of $\Sigma$ (definition of a function). What I
can write out is the range $s\le m-1$, by the method of Proposition 4.4 (Propositions
4.7 and 4.7′):

**Proposition 4.7 (partial; the range $s\le m-2$).** Let $m\ge3$, $s\le m-2$, and
$\Sigma\colon\{0,1\}^{m\times m}\to\{0,1\}^s$ fixed. Then
$\Pr_h[\exists\Phi:\ h\diamond h=\Phi\circ\Sigma]\le2^{-2^{m-3}}+2^{-2^{m-1}}$. For
$m\ge4$ and $d\le m-\log m-\log\log m-6$, the fraction of $h$ for which some $\Sigma$
with at most $m-2$ output bits, each of depth at most $d$, and some $\Phi$ satisfy the
identity is at most $(m-1)\,2^{1-0.07\cdot2^m}$.

*Proof.* Pairs, $W$ and $T=2^{m-3}$ as in Proposition 4.4. Let $E_t$ be the event
$h(r_t)\ne h(r'_t)$: independent, probability $1/2$ each, so
$\Pr[\text{no }E_t]=2^{-T}$. Given $h|_W$ with some $E_t$, take the least $t^*$ and let
$\psi$ be the identity if $(h(r),h(r'))=(0,1)$ and the complement if $(1,0)$; then
$(h\diamond h)(X(r,r';c))=h(\psi(c))$ (Lemma 4.1). Let
$\kappa(c)=\Sigma(X(r,r';c))\in\{0,1\}^s$. Constancy on the fibres forces
$h(\psi(c))=h(\psi(c'))$ whenever $\kappa(c)=\kappa(c')$: $h$ is constant on each
class of the partition of $\{0,1\}^m$ into the sets $\psi(\kappa^{-1}(z))$, at most
$2^s$ classes. In each class $C$ with $C\setminus W\ne\emptyset$ fix $u_C\in
C\setminus W$ and keep the equations $h(u)=h(u_C)$, $u\in C\setminus W$, $u\ne u_C$.
Their forms $e_u+e_{u_C}$ are independent (each has its own $e_u$), and there are at
least $|\{0,1\}^m\setminus W|-2^s\ge2^m-2^{m-2}-2^{m-2}=2^{m-1}$ of them. So the
conditional probability is at most $2^{-2^{m-1}}$. For the second sentence: by Lemma 4.5
with $s'\le m-2$ bits in place of $m$, at most $\sum_{s'\le m-2}2^{s'2^d(3+2\log m)}\le
(m-1)2^{m2^d(3+2\log m)}$ maps $\Sigma$; with $2^d\le2^m/(64\,m\log m)$ and $\log
m\ge2$, $m2^d(3+2\log m)\le2^m(\frac3{128}+\frac1{32})=\frac7{128}2^m=0.0546875\cdot2^m
<0.0547\cdot2^m$ (rounded up), and $2^{-2^{m-3}}+2^{-2^{m-1}}\le2\cdot2^{-0.125\cdot2^m}$.
So the fraction is at most $(m-1)\,2^{1-(0.125-0.0547)2^m}=(m-1)\,2^{1-0.0703\cdot2^m}\le
(m-1)\,2^{1-0.07\cdot2^m}$ (exact; log `checks/K-28_constants.log`, part 1, the lines
"Prop 4.7: 3/128 + 1/32 = 7/128" and "Prop 4.7: 0.125 - 0.0547 = 0.0703"). $\square$

**Proposition 4.7′ (the range $s=m-1$; added after the first audit, m3).** Let
$m\ge3$ and $\Sigma\colon\{0,1\}^{m\times m}\to\{0,1\}^{m-1}$ fixed. Then
$\Pr_h[\exists\Phi:\ h\diamond h=\Phi\circ\Sigma]\le2^{-2^{m-3}}+2^{-2^{m-2}}$. For $m\ge4$
and $d\le m-\log m-\log\log m-6$, the fraction of $h$ for which some $\Sigma$ with at
most $m-1$ output bits, each of depth at most $d$, and some $\Phi$ satisfy the identity
is at most $m\,2^{1-0.07\cdot2^m}$.

*Proof.* The proof of Proposition 4.7 word for word, with $s=m-1$: at $s=m-1$ the map
$\kappa$ sends $2^m$ strings to at most $2^{m-1}$ values, and the number of independent
class equations is at least $|\{0,1\}^m\setminus W|-2^{m-1}\ge2^m-2^{m-2}-2^{m-1}=
2^{m-2}$, so the conditional probability is at most $2^{-2^{m-2}}$. Both terms are at most
$2^{-2^{m-3}}=2^{-0.125\cdot2^m}$. For the second sentence: at most
$\sum_{s'\le m-1}2^{s'2^d(3+2\log m)}\le m\,2^{m2^d(3+2\log m)}$ maps $\Sigma$, the
bound of Proposition 4.7 for $s'\le m-2$ and the first sentence for $s'=m-1$; the rest
as there. $\square$ The first audit checked the count of equations at $s=m-1$ by its own
code (log `checks/audit_K-28_constants.log`, part 3, the lines "m=4, s=3:", "m=5, s=4:"
and "m=6, s=5:": least rank 4, 9, 18 at $m=4,5,6$, against $2^{m-2}=4,8,16$);
`checks/K-28_small_cases.py`, part D, now checks it too (log
`checks/K-28_small_cases.log`, the lines "Sigma=random0" to "Sigma=random2" under
"Prop 4.7': m=4", "Prop 4.7': m=5" and "Prop 4.7': m=6").

What is missing for claim 5 proper ($s\ge m$, where $\kappa$ can be injective and the
sets $X(r,r';\cdot)$ may give no equation; the first version said $s\ge m-1$, which is
wrong, since at $s=m-1$ the map $\kappa$ is never injective, first audit, m3): (i) a lemma that for every $\Sigma$ with
$s=O(m)$ output bits some fibre contains "a box with two values in each of about $m/2$
rows", the other rows fixed, with its parameters. A density-increment argument over
the rows (Cauchy-Schwarz on pairs of values of one row) halves the exponent at each
row and gives only $O(\log(m/s))$ rows when the density is $2^{-s}$; I found no
argument for $m/2$ rows. (ii) The probability, over $h$, that $h\diamond h$ is constant
on such a box. (iii) The union bound over $\Sigma$ (Lemma 4.5 with $s$ in place of $m$).
The seed's remark that counting allows the wider form when $s\ge m$ was not checked.

## 5. N53, claims 1 to 3: the game with coins, with parity leaves, at small distance

**Setting.** $f$ on $N\ge1$ bits, not constant; $X=f^{-1}(1)$, $Y=f^{-1}(0)$; the game
$\mathrm{KW}_f$ as in section 1. For $S\subseteq[N]$, $x(S)=\bigoplus_{i\in S}x_i$.

**Proposition 5.1 (N53, claim 1).**

1. There is a public-coin protocol with zero error for $\mathrm{KW}_f$ such that for
   every $(x,y)\in X\times Y$ the expected number of bits sent is at most
   $2\lceil\log N\rceil+4$.
2. The relation has a cover by $2N$ rectangles on each of which one answer is correct;
   hence its nondeterministic complexity is at most $\lceil\log(2N)\rceil=
   \lceil\log N\rceil+1$.

*Protocol (1).* Phase 1, repeated: the public coins give a uniform $S\subseteq[N]$;
Alice sends $x(S)$, Bob sends $y(S)$ (2 bits). Stop at the first $S$ with
$x(S)\ne y(S)$. Phase 2, while $|S|\ge2$: split $S$ into $S_1$ (the
$\lceil|S|/2\rceil$ least elements) and $S_2$; Alice sends $x(S_1)$, Bob sends $y(S_1)$;
if they differ put $S=S_1$, else $S=S_2$. When $S=\{i\}$, output $i$.

*Proof.* Correctness: the invariant $x(S)\ne y(S)$ holds after phase 1 and is kept in
phase 2, since $x(S)=x(S_1)\oplus x(S_2)$; at $S=\{i\}$ it reads $x_i\ne y_i$. The
output is always correct (zero error) whenever the protocol stops, and it stops with
probability 1. Cost: $x\ne y$, so $x(S)\oplus y(S)=\bigoplus_{i\in S}(x_i\oplus y_i)$ is a
uniform bit for uniform $S$; the number of rounds of phase 1 is geometric with mean 2,
so phase 1 costs 4 bits in expectation. Phase 2 halves $|S|\le N$ at each round, so it
has at most $\lceil\log N\rceil$ rounds of 2 bits. (2) The rectangles
$\{x:x_i=b\}\times\{y:y_i=1-b\}$, $i\le N$, $b\in\{0,1\}$, cover $X\times Y$ (take $i$
with $x_i\ne y_i$, $b=x_i$), and the answer $i$ is correct on each. A prover names
$(i,b)$ in $\lceil\log(2N)\rceil$ bits. $\square$

Confirmed as stated. (The seed's "exchange parities, $\lceil\log N\rceil$ times" is
phase 2; the worst case over coins is unbounded, the expectation is what is bounded.)

**Definition.** A *parity formula* has gates $\wedge,\vee$ of fan-in 2 and leaves
$x(S)$ or $\neg x(S)$ with $\emptyset\ne S\subseteq[N]$, or constants. $D_\oplus(f)$ is
the least depth of a parity formula for $f$. The relation $R^\oplus_f\subseteq X\times
Y\times2^{[N]}$ holds at $(x,y,S)$ iff $x(S)\ne y(S)$.

**Proposition 5.2 (N53, claim 2).**

1. $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$.
2. $\mathrm{CC}(R^\oplus_f)=D_\oplus(f)$ for non-constant $f$.

*Proof.* (1) Left: a literal $x_i$ is $x(\{i\})$. Right: $D(\oplus_s)\le2\lceil\log
s\rceil$ and $D(\neg\oplus_s)$ the same, by the balanced tree with $a\oplus
b=(a\wedge\neg b)\vee(\neg a\wedge b)$, two levels per halving, negations pushed by
duality. Substitute such a formula for every leaf of a parity formula (substitution
lemma); $|S|\le N$.

(2) "$\le$": walk down a parity formula of depth $d$ without constants (simplify first;
$f$ is not constant) with the invariant "current subformula is 1 at $x$ and 0 at $y$":
at $\vee$ Alice names a child true at $x$, at $\wedge$ Bob names a child false at $y$;
a leaf $x(S)$ or $\neg x(S)$ that is 1 at $x$ and 0 at $y$ gives $x(S)\ne y(S)$; answer
$S$. Cost $d$. "$\ge$": let $\Pi$ be a protocol tree for $R^\oplus_f$ of depth $d$.
Every node $u$ has a rectangle $A_u\times B_u$ of inputs that reach it. Build $F_u$ by
induction from the leaves, with the invariant $F_u=1$ on $A_u$ and $F_u=0$ on $B_u$.
At a leaf labelled $S$ with $A_u,B_u\ne\emptyset$: for $x,x'\in A_u$ and $y\in B_u$,
$x(S)\ne y(S)$ and $x'(S)\ne y(S)$, so $x(S)=x'(S)$: $x(S)$ is a constant $a$ on $A_u$,
and $y(S)=1-a$ on $B_u$. Put $F_u=x(S)$ if $a=1$, $\neg x(S)$ if $a=0$. If $A_u$ or
$B_u$ is empty, put $F_u$ the constant 0 or 1 that satisfies the invariant. At an
Alice node with children $u_0,u_1$: $A_u=A_{u_0}\cup A_{u_1}$, $B_u=B_{u_0}=B_{u_1}$;
put $F_u=F_{u_0}\vee F_{u_1}$. At a Bob node, $\wedge$, symmetrically. At the root
$A=X$, $B=Y$: $F$ computes $f$, depth $d$. $\square$

Confirmed as stated. The seed's sentence "in the game, $D_\oplus(f)$ is the cost of
agreeing on a set $S$ on which the parities differ" is item 2.

**Proposition 5.3 (N53, claim 3).** Let $d\ge1$ and $s=\lceil\log(N+1)\rceil$. Restricted
to pairs $(x,y)\in X\times Y$ at Hamming distance at most $d$, the game has a
deterministic protocol of cost $ds+\lceil\log N\rceil$, for every $f$. So the seed's
bound $d\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$ holds with one bit to spare.

*The code.* The binary BCH code of length $2^s-1$ with designed distance $2d+1$,
shortened to length $N$. Concretely: let $\alpha_1,\dots,\alpha_N$ be distinct non-zero
elements of $\mathbb F_{2^s}$ (there are $2^s-1\ge N$). The syndrome of $x$ is
$\mathrm{syn}(x)=\big(\sum_i x_i\alpha_i^{t}\big)_{t=1,3,\dots,2d-1}\in\mathbb
F_{2^s}^d$: $d$ field elements, $ds$ bits.

*Lemma 5.4.* If $x\ne x'$ and the Hamming distance of $x,x'$ is at most $2d$, then
$\mathrm{syn}(x)\ne\mathrm{syn}(x')$.

*Proof.* Let $E=\{i:x_i\ne x'_i\}$, $1\le|E|\le2d$, and $p_t=\sum_{i\in E}\alpha_i^t$.
Equal syndromes give $p_t=0$ for odd $t\le2d-1$. In characteristic 2,
$(a+b)^2=a^2+2ab+b^2=a^2+b^2$, so by induction on the number of terms
$p_{2t}=\big(\sum_{i\in E}\alpha_i^t\big)^2=p_t^2$; hence $p_t=0$ for all $t\le2d$ by
induction on $t$. The $|E|\times|E|$ matrix $(\alpha_i^t)_{1\le t\le|E|,\,i\in E}$ is a
Vandermonde matrix $V=(\alpha_i^{t-1})$ times the diagonal of the $\alpha_i$. $V$ is
non-singular: if a combination of its rows vanishes, $\sum_ta_t\alpha_i^{t-1}=0$ for
every $i\in E$, the polynomial $\sum_ta_tz^{t-1}$ of degree less than $|E|$ has the
$|E|$ distinct roots $\alpha_i$, so it is zero (a non-zero polynomial over a field has at
most as many roots as its degree: standard algebra, not sourced here; marked after the
first audit, m8). The diagonal is non-singular as the $\alpha_i$ are non-zero. The
matrix maps the all-ones vector to $(p_1,\dots,p_{|E|})=0$, a contradiction. $\square$

*Protocol and proof of 5.3.* Alice sends $\mathrm{syn}(x)$ ($ds$ bits). Bob finds the
unique $x'$ at distance at most $d$ from $y$ with $\mathrm{syn}(x')=\mathrm{syn}(x)$:
$x$ is one; two such would be at distance at most $2d$ from each other, contrary to
Lemma 5.4. So Bob knows $x$, and sends an $i$ with $x_i\ne y_i$ ($\lceil\log N\rceil$
bits; $x\ne y$ since $f(x)\ne f(y)$). $\square$

The existence of the field $\mathbb F_{2^s}$ is used without proof (standard algebra;
to be sourced if an audit asks). So is the bound on the roots of a polynomial used for
the Vandermonde matrix (see the proof of Lemma 5.4). The script checks Lemma 5.4 for
small $s,d$ (section 7; the reference read "section 8" before the first audit, m7).

## 6. N54, claims 1 to 3: leaves by rows and by columns

**Setting.** $f$ on $m$ bits, $g$ on $n$ bits. $\Phi$ is a formula for $f\diamond g$ on
the variables $X_{ij}$ ($i\le m$, $j\le n$). $o_{ij}$ is the number of leaves of $\Phi$
that read $X_{ij}$ (as $X_{ij}$ or $\neg X_{ij}$). A *row context* for row $i$ is an
assignment $Z$ of all rows other than $i$; a *column context* for column $j$ is an
assignment of all entries outside column $j$. For a restriction, the *kept* leaves are
the non-constant leaves of the simplified restricted formula (section 1).

**Lemma 6.1 (contexts keep a full formula).**

1. Let $g$ be not constant, and let $Z$ be a row context for row $i$ such that
   $y\mapsto f(c_1,\dots,y,\dots,c_m)$, with $c_{i'}=g(Z_{i'})$, is not constant.
   Then $\Phi|_Z$ computes $g(X_i)$ or $\neg g(X_i)$, and keeps at least $L(g)$ leaves,
   all in row $i$.
2. Let $f$ be not constant, and let $Z$ be a column context for column $j$ (rows
   $X_{i,-j}=a_i$) such that for every row $i$ the function $t\mapsto g(a_i,t)$ (entry
   $j$ free) is not constant. Then $\Phi|_Z$ computes $y\mapsto f(y\oplus b)$ on the
   column ($b_i=g(a_i,0)$), and keeps at least $L(f)$ leaves, all in column $j$.

*Proof.* (1) $\Phi|_Z$ computes $f(c_1,\dots,g(X_i),\dots,c_m)$, which is $g(X_i)$ or
$\neg g(X_i)$ because a non-constant function of one bit is $y$ or $\neg y$. This
function is not constant because $g$ is not. Its remaining variables are those of row
$i$. After simplification it is a formula without constant leaves for $g$ or $\neg g$,
so it has at least $L(g)=L(\neg g)$ leaves, all in row $i$. (2) Under $Z$,
$g(X_i)=g(a_i,X_{ij})=b_i\oplus X_{ij}$, so $\Phi|_Z$ computes $f(y\oplus b)$ with $y$
the column. $L(f(\cdot\oplus b))=L(f)$ (swap the literals of the variables with
$b_i=1$). The rest as in (1). $\square$

**Proposition 6.2 (N54, claim 1).** Let $f$ depend on its $i$-th input and $g$ be not
constant. Then $\sum_jo_{ij}\ge L(g)$. Let $g$ depend on its $j$-th input and $f$ be not
constant. Then $\sum_io_{ij}\ge L(f)$. In the setting of N47 (both depend on all inputs)
both hold for every $i$ and every $j$.

*Proof.* Rows: $f$ depends on input $i$, so there is $c\in\{0,1\}^m$ with
$f(c)\ne f(c\oplus e_i)$. Since $g$ is not constant, pick rows $Z_{i'}$ with
$g(Z_{i'})=c_{i'}$. Lemma 6.1 (1): the kept leaves, at least $L(g)$, are leaves of
$\Phi$ in row $i$; there are $\sum_jo_{ij}$ of those. Columns: there is $a$ with
$g(a)\ne g(a\oplus e_j)$; give every row the entries of $a$ outside column $j$. Lemma
6.1 (2): at least $L(f)$ kept leaves, all in column $j$. $\square$

Confirmed, with the hypotheses named (the seed takes them from N47).

**Proposition 6.3 (N54, claim 2).**

1. Let $F$ be a formula for $f$ and $G$ one for $g$, and $\Phi=F\circ G$ the composed
   formula: every leaf $y_i$ of $F$ replaced by a copy of $G$ on row $i$, every leaf
   $\neg y_i$ by a copy of $G^*$ on row $i$. Then $o_{ij}=o^f_i\,o^g_j$, where $o^f_i$
   is the number of leaves of $F$ reading $y_i$ and $o^g_j$ that of $G$ reading $x_j$.
2. Let $h$ be non-constant on $m$ bits and $\Phi$ a formula for $h\diamond h$ with at
   most $C\,m\,L(h)$ leaves, $C>0$. Then more than $m/2$ rows have
   $\sum_jo_{ij}\le2C\,L(h)$; the same for columns.

*Proof.* (1) Each of the $o^f_i$ leaves of $F$ that read $y_i$ becomes a copy of $G$ or
$G^*$, and both read $x_j$ at exactly $o^g_j$ leaves (duality). (2) Rows: the sets of
leaves of the rows are disjoint, so $\sum_i\sum_jo_{ij}\le CmL(h)$. If at least $m/2$
rows had $\sum_jo_{ij}>2CL(h)$, the total would exceed $CmL(h)$. Columns: the same.
$\square$ (The seed says "at least half", which holds.) Confirmed.

**Proposition 6.4 (N54, claim 3).**

1. Every row context as in Lemma 6.1 (1) keeps at least $L(g)$ leaves of row $i$.
2. In the composed formula $F\circ G$, with $G$ without constant leaves (for instance
   simplified; hypothesis written out after the first audit, m4), a row context $Z$
   keeps the leaves of exactly
   $q$ copies of $G$ or $G^*$ on row $i$, where $q$ is the number of leaves of the
   simplification of $F|_{y_{-i}=c_{-i}}$ that read $y_i$; $1\le q\le o^f_i$ under the
   hypothesis of Lemma 6.1 (1). The value $q=1$ occurs: for $f=\oplus_2$ with
   $F=(y_1\wedge\neg y_2)\vee(\neg y_1\wedge y_2)$, $o^f_1=2$, and the context $c_2=0$
   simplifies $F$ to $y_1$. So "a context can keep as little as one copy, a fraction
   $1/o^f_i$" is true as an existence statement, for suitable $F$ and context.
3. If $\sum_jo_{ij}\le2C\,L(g)$, every row context as in Lemma 6.1 (1) keeps at least
   the fraction $1/(2C)$ of the leaves of row $i$. If $\sum_io_{ij}\le2C\,L(f)$, every
   column context as in Lemma 6.1 (2) keeps at least the fraction $1/(2C)$ of the
   leaves of column $j$.

*Proof.* (1) is Lemma 6.1 (1). (2) Under $Z$ every copy on a row $i'\ne i$ has only
constant leaves and simplifies to the constant $c_{i'}$ (or its negation for $G^*$,
which matches the literal $\neg y_{i'}$ of $F$). The copies on row $i$ have no constant
leaf ($G$ has none, by hypothesis) and are not touched by simplification. So the simplified $\Phi|_Z$ is the
simplified $F|_{y_{-i}=c_{-i}}$ with each surviving leaf $y_i$ or $\neg y_i$ replaced
by its copy. Under the hypothesis this function of $y_i$ is not constant, so $q\ge1$.
The example is a direct check. (3) (1), and Lemma 6.1 (2), divided by the bound on the
row or column. $\square$

*Correction of wording.* The seed's "The same holds for columns and $f$" holds for
column contexts in which **every** row is live in column $j$ (Lemma 6.1 (2)). For a
column context where some row has $g(a_i,\cdot)$ constant, $\Phi|_Z$ computes a
restriction of $f$, which can have fewer than $L(f)$ leaves. Example (named in full after
the first audit, m12): $f=\wedge_2$, $g=\vee_2$, $\Phi=(X_{11}\vee X_{12})\wedge(X_{21}\vee
X_{22})$; the column context $X_{12}=1$, $X_{22}=0$ makes row 1 dead and keeps the one
leaf $X_{21}$, while $L(\wedge_2)=2$. Against the fraction sentence: column 1 has 2
leaves, so $\sum_io_{i1}\le2C\,L(f)$ holds for $C\ge1/2$, and the kept fraction $1/2$ is
below $1/(2C)$ for $C<1$. At $C=1$: $f=\wedge_m$ with $m\ge3$, $g=\vee_2$, the composed
formula; column 1 has $m=L(\wedge_m)$ leaves, a context with every row but one dead keeps
1 leaf, and $1/m<1/2$ (log `checks/K-28_small_cases.log`, part F′, the line
"m12: and3 <> or2", at $m=3$). With the
hypothesis "every row live" claim 3 is confirmed.

## 7. Small cases (computed; script and log in `checks/`)

Script `checks/K-28_small_cases.py` (pure Python; it compiles and runs
`checks/K-28_closure4.c` with `cc` for the depth tables), log
`checks/K-28_small_cases.log`, extended in run 364 (parts D and F′). The rounded
constants of the note are checked in exact arithmetic by `checks/K-28_constants.py`,
log `checks/K-28_constants.log` (run 364, after the first audit, D3). Run through the
memory watch: peak 0.05 GB, 8 s (the last line of `checks/K-28_small_cases.log`,
"mem_watch: peak", run 370). The sizes of the searches were fixed before the run and are
printed in the log before each search. Each number in the table is the number in the
log; the last column gives the label of each line used (the beginning of the line, in
quotes), in `checks/K-28_small_cases.log` unless another log is named (second audit, N2;
ruling `ledger/2026-12-14-K-28-chair-1.md`, item 3). `checks/K-28_note_numbers.py`
compares each such number of the note with its log (log
`checks/K-28_note_numbers.log`).

| Part | What | Cases | Result | Log lines |
| --- | --- | --- | --- | --- |
| A | $D$ and $D_\oplus$ of all functions of 4 variables, by full closure | 65536, two leaf sets | depth at most 1 to 5: 58, 742, 17806, 65440, 65536 functions for $D$, as in `checks/K-15b_closure4.log` (the method is in `notes/k/K-15b-tiny-bases.md`, 2.1, audited, verdict pass: `ledger/2026-12-14-K-15-auditor-2.md`; reference corrected after the first audit, m11); controls $\wedge_2$ 1, $\oplus_2$ 2, $\oplus_3$ 4, $\oplus_4$ 4, $\mathrm{maj}_3$ 3, $\wedge_4$ 2 agree with its section 3 | "mode 0 layer 1:" to "mode 0 layer 5:"; "D(and2) =", "D(xor2) =", "D(xor3) =", "D(xor4) =", "D(and4) =", "D(maj3) ="; in `checks/K-15b_closure4.log`, "layer 1:" to "layer 5:" |
| B | N51, Props 3.1 to 3.3, Cor 3.4 (1), $m=2$, $c=2$, all $R\subseteq\{0,1\}^2$ with $\lvert R\rvert\ge2$, all $\nu,\rho$ | 14 kernels, 7072 pairs each, 276 to 348 factorizations each | identity of 3.1 (1) at $k=2$ on all inputs; $D(M_j)\ge D(\nu_j)$; $D(M_j)\ge D(\rho)$ for non-constant $\nu_j$; $B\ge D(h\diamond h)$ (exact values from A); $2B\ge3D(h)$: no violation. The least $B$ at $k=2$ equals $D(h\diamond h)$ for every kernel ($2$ for $\wedge_2$-like, $4$ for $\oplus_2$). The hypothesis "$h$ not constant" is needed: $h\equiv0$, $\nu\equiv00$, $\rho=\oplus_2$ gives $D(M)=0<D(\rho)=2$ | "search size:"; the fourteen lines "h=[...]:" (factorizations, least $B$; $\wedge_2$: "h=[0, 0, 0, 1]:", $\oplus_2$: "h=[0, 1, 1, 0]:"); "constant kernel h=0, nu=const 00" |
| C | N52, Lemma 2.1 | every kernel for $(m,k)=(2,2),(2,3),(3,2)$ | bijection; number of consistent labellings $=2^{m^k}$ (full count for $(2,2),(3,2)$); product count $\prod_in_j(a_i)$ and support in 414336 cells: no violation; constant kernel: support fails | "(m,k)=(2,2):", "(m,k)=(2,3):", "(m,k)=(3,2):"; "product-count and support checks:"; "constant kernel h=0, m=2, k=2:" |
| D | N55, Lemmas 4.2, 4.3 | $m=4,5,6$, six maps $\sigma$ (three pseudo-random, first column, sum of rows, diagonal), $2^{m-3}$ disjoint pairs each | Lemma 4.2 and $2\,\mathrm{rank}\ge\lvert U\rvert$ (Gaussian elimination, independent of the forest argument); least ranks 8 to 46 against $T=2,4,8$ (the first version said 8 to 37; first audit, m9) | the eighteen lines "sigma=...: least rank over the pairs" under "m=4: T=2", "m=5: T=4", "m=6: T=8" |
| D | N55, Prop 4.7 | $m=4,5,6$, $s=m-2$, three pseudo-random $\Sigma$, both orientations per pair | rank of the class equations at least $2^{m-1}$ (equal to it in every case) | "Sigma=random0" to "Sigma=random2" under "Prop 4.7: m=4", "Prop 4.7: m=5", "Prop 4.7: m=6" |
| D | N55, Prop 4.7′ (run 364) | $m=4,5,6$, $s=m-1$, three pseudo-random $\Sigma$, both orientations per pair | rank at least $2^{m-2}$; least ranks 4 to 6, 9 to 10, 18 to 22 against 4, 8, 16 | "Sigma=random0" to "Sigma=random2" under "Prop 4.7': m=4", "Prop 4.7': m=5", "Prop 4.7': m=6" |
| D | N55, exact probability at $m=4$ | six maps, all 65536 kernels | 2 to 6 kernels satisfy the identity (the two constants always do), below the bound $13/16=0.8125$ of Prop 4.4 (that bound is below 1 at $m=4$; the seed's form $2(3/4)^2=9/8$ is not; corrected after the first audit, m2) | the six lines "sigma=...: ... kernels satisfy the identity" under "exact count at m=4"; in `checks/K-28_constants.log`, part 2, "m=4:" |
| E | N53, claim 1 | every difference pattern, $N\le7$ | exact expected cost at most $2\lceil\log N\rceil+4$; every answer correct | "N=1: worst expected cost" to "N=7: worst expected cost" |
| E | N53, claim 2 | all functions on $N=2,3,4$ variables | $D_\oplus\le D\le D_\oplus+2\lceil\log N\rceil$, no violation; equality on the right for 2, 2, 10 functions | "N=2: 16 functions", "N=3: 256 functions", "N=4: 65536 functions" |
| E | N53, Lemma 5.4 | $(s,d)\in\{(2,1),(3,1),(3,2),(3,3),(4,1),(4,2),(4,3),(5,1),(5,2)\}$ (the first version said $s\le5$, $d\le3$; first audit, m10) | no non-zero vector of weight at most $2d$ has syndrome 0 | the nine lines "s=2, N=3, d=1:" to "s=5, N=31, d=2:" |
| F | N54, Prop 6.2, Prop 6.3 (1), Lemma 6.1 (1) | $f,g\in\{\wedge_2,\vee_2,\oplus_2,\mathrm{maj}_3\}$, 16 pairs, optimal formulas ($L$ by a leaf-size closure) | $o_{ij}=o^f_io^g_j$; row and column sums; 236 live row contexts keep at least $L(g)$ leaves, all in the row; a column context with a dead row keeps 1 leaf $<L(\wedge_2)=2$ | "L(and2)=L(or2)=2"; "composed formulas: 16 pairs"; "column context with a dead row" |
| F′ (run 364) | N54, Lemma 6.1 (2), Prop 6.4 (2) and its example, the example of the correction | the same 16 pairs; $\wedge_3\diamond\vee_2$ | 116 column contexts with every row live keep at least $L(f)$ leaves, all in the column; in 236 live row contexts the kept leaves are exactly $q$ copies of $G$, $1\le q\le o^f_i$; the $\oplus_2$ example gives $q=1$; the $C=1$ example keeps 1 of 3 column leaves. Prop 6.3 (2) (averaging) is not tested (first audit, m11) | "116 column contexts"; "Prop 6.4 (2) example:"; "m12: and3 <> or2" |

These are tests beside the proofs, not steps of them. No value of the sheets K-15
(audited, verdict pass: `ledger/2026-12-13-K-15-auditor-1.md`) and K-15b (audited,
verdict pass: `ledger/2026-12-14-K-15-auditor-2.md`) contradicts a bound of this note: the only exact values used (part A
controls, $D(\oplus_4)=4$, $D(\wedge_4)=2$, the lines "D(xor4) =" and "D(and4) =" of
`checks/K-28_small_cases.log`) agree with K-15b, section 3, and the bound
$B$ of Proposition 3.1 is at least the exact $D(h\diamond h)$ in every case of part B.

## 8. What is in print

Taken from the scout's note `notes/k/K-28-prior-art.md` (runs 339 and 343). **That note
is handed in and not audited** (no audit of it is in `ledger/`; the board's row of K-28
says the audit is owed); its second half (N51, N55, N54, N52) rests on few
queries (two or three web queries per item). Every row below is quoted from it, at the
read depth it records; I did not open the sources. Where it records no source, the
search record stays open.

- **N53, claim 1.** The scout's note records, read on a page image (p. 21) and the
  text layer (p. 20): Gavinsky, Meir, Weinstein, Wigderson, ECCC TR13-190 revision 11
  (journal doi:10.1137/15M1018319), Definition 3.7 and the proof of Proposition 3.5:
  $RC(R_f)\le2\log n+4$ for zero-error public-coin protocols, expected cost, every $f$;
  the protocol uses rows of a random invertible matrix in place of random sets; the
  source credits a non-tight version to Håstad and a proof to Karchmer in Raz,
  Wigderson 1989 (doi:10.1109/SFCS.1989.63535, not opened). The ceilings are not in the
  source. By the scout's note the passage is in the ECCC report, not found in the
  journal text. The sentence on a guess ($\lceil\log N\rceil+1$): no source found after
  a search under: "nondeterministic communication complexity" with
  "Karchmer-Wigderson" and "cover"; "Karchmer-Wigderson relation covered by 2n
  rectangles" with "log n + 1" and "guess coordinate"; "rectangle covers useless
  formula lower bounds"; term searches "nondetermin", "cover", "guess".
- **N53, claim 2.** No source found after a search under: "Karchmer-Wigderson game"
  with "parity", "XOR at the leaves", "linear functions at leaves"; "formulas with
  parity", "XOR leaves", "parities at the leaves" with "De Morgan formula lower bound";
  "leaf gates", "leaves labelled by"; "affine" or "linear" leaves, "depth 2 log n",
  "simulate XOR leaf". Nearest by the scout's note: Kabanets, Koroth, Lu, Myrisiotis,
  Oliveira, arXiv 2002.08533 v1, Sect. 1 (text layer), a size analogue of the right
  inequality.
- **N53, claim 3.** By the scout's note: the case $d=1$ (inputs differing in exactly
  one coordinate, universal relation, Hamming code, cost $O(\log n)$ with the constant
  not stated) in Meir, ECCC TR17-129 revision 8, Sect. 3, pp. 4 to 5 (read in full on
  the text layer; the scout found no DOI or arXiv identifier, and no `github` tag
  applies, so this citation by its ECCC report number does not meet rule 5 of
  `CLAUDE.md`; marked after the first audit, m14; the same holds for the ECCC report of
  Ignatiev, Mihajlin, Smal below); for general $d$ the step
  "Bob learns $x$" only in another setting (document exchange; Cheng, Li, arXiv
  2007.00870 v3, Sect. 1, cited there, not proved). The exact count and the BCH form:
  no source found after a search under: "Karchmer-Wigderson relation inputs at Hamming
  distance at most d" with "syndrome" and "error-correcting code"; "Alice holds x Bob
  holds y Hamming distance at most d one message syndrome BCH code d log n".
- **N51, claims 1 to 4.** No source found after a search under: "multi-output" or
  "several output bits" with "KRW" and "composition"; "factor through" a wider
  alphabet, "factorization", "functional decomposition" (Ashenhurst, Curtis) with
  "formula depth" and "iterated composition"; "intermediate values" or "intermediate
  encoding" with "depth of composition"; "$D(f\circ g)\ge\max$" with "restriction",
  "inner", "outer" (five web queries in all). Set beside claim 3 by the scout's note
  (added after the first audit, m14): the restriction step (fix all blocks but one) is
  printed for the outer function $\vee_m$ only, GMWW revision 11, Theorem 3.10, p. 22, as
  recorded in the sheet K-03a, row GM-4 (audited, verdict pass:
  `ledger/2026-12-08-K-03a-auditor-2.md`), and quoted in the note
  `notes/k/K-27-prior-art.md`, item 6a (not audited: `ledger/2026-12-14-K-27-auditor-1.md`
  says so) (a special case, for size and $\vee$, not of the bound on $D(M)$). Nearest
  lead for claims 1 to 3: Ignatiev, Mihajlin, Smal, ECCC TR22-016 revision 1, Definitions
  5 and 7 and Conjecture 6 (text layer; an XOR-composition through inner maps with $k$
  output bits, and a game for maps with several output bits); by the scout's reading
  the relation is at most "the same in another model", and it is not claimed.
- **N55, claims 1 to 3.** No source found after a search under: "self-similar",
  "self-reducible", "downward self-reducible", "functional equation", "random Boolean
  function", "composition with itself", "for almost all" (three web queries). The count
  of formulas by size is a lead only (Wegener 1987; Jukna 2012), quoted by the scout
  from the note `notes/k/K-27-prior-art.md` (not audited, as above) and not reread; Lemma 4.5 above is argued here and does
  not use it.
- **N54.** Claim 1, rows, for the outer function $\vee_m$ only: GMWW revision 11,
  Theorem 3.10, p. 22, as recorded in the sheet
  `notes/k/K-03a-composition-table-part-1.md`, row GM-4 (audited, verdict pass:
  `ledger/2026-12-08-K-03a-auditor-2.md`) (a special case). Rows for a
  general outer function, columns, claims 2 and 3: no source found after a search
  under: "leaves per variable" or "per block" with "composition"; "formula size" with
  "restriction" and "composition"; "subfunctions" (Nečiporuk) with "block"; "context"
  with "subformula" and "copies of the formula".
- **N52, claim 1.** No source found for a general kernel after a search under: "hard
  distribution" with "composition" and "recursive majority"; "product structure" with
  "KRW"; "conditional independence" with "composition of functions" and "subtrees";
  "labelling" with "tree". By the scout's note a special case in another model:
  Magniez, Nayak, Santha, Sherman, Tardos, Xiao, arXiv 1309.7565 v1, Sect. 2, pp. 4 to
  5 (text layer): the recursive hard inputs of 3-majority.

Every "no source found" above is a search record with few queries; the record is open.

## 9. Verdict table

| Seed, claim | Verdict | Where |
| --- | --- | --- |
| N51.1 | confirmed as stated (depths of $\rho$, $M$ are of partial functions on $R$, $R^m$); the sentence on N49 holds under the extension of the definitions to kernels with $c$-bit values (remark after Prop 3.1, first audit, m6) | Prop 3.1 |
| N51.2 | confirmed as stated ($\rho$ partial; holds for every factorization) | Prop 3.2 |
| N51.3 | corrected: needs $h$ not constant (counterexample otherwise); "projection" is a substitution of literals; $D(M_j)\ge D(\rho)$ only for non-constant $\nu_j$ | Prop 3.3 |
| N51.4 | confirmed as a statement on the bound $B$ of the scheme: $B\ge D(h)+(k-1)D(M)\ge\frac{k+1}2D(h)$, for $k\ge2$ the saving $kD(h)-B$ is at most $(k-1)$ times the additivity defect of one $\nu_{j^*}\diamond\rho$, at $k=1$ there is no saving (Cor 3.4 (3), after the first audit, D1); "circular" is a reading, not a theorem | Cor 3.4 |
| N52.1 | corrected: bijection and product structure confirmed; "ranges over all of $h^{-1}(b)$" needs $h$ not constant | Lemma 2.1 |
| N52.4 | partly confirmed: (b) in the form "for either player vouching, gap $<k\log m+0.472$ (Cor 3.2 of K-14); below $\log\ln\lvert X\rvert+1$ with Alice vouching and $\lvert X\rvert\ge2$, at most $0$ with $\lvert X\rvert=1$ (likewise Bob, $\lvert Y\rvert$); for the minimum $D^1$, $\log\ln\max(\lvert X\rvert,\lvert Y\rvert)+1$; from a cover of the vouching side's inputs in the whole game; an upper bound on any one-sided-coin saving"; (d) as a hypothesis of that bound; (c) not obtained | 2.2 |
| N53.1 | confirmed as stated (both sentences) | Prop 5.1 |
| N53.2 | confirmed as stated | Prop 5.2 |
| N53.3 | confirmed, with one bit to spare: $d\lceil\log(N+1)\rceil+\lceil\log N\rceil$; shortened binary BCH code, syndrome $d\lceil\log(N+1)\rceil$ bits | Prop 5.3 |
| N54.1 | confirmed, hypotheses named ($f$ depends on input $i$, $g$ not constant; $g$ depends on input $j$, $f$ not constant) | Prop 6.2 |
| N54.2 | confirmed as stated | Prop 6.3 |
| N54.3 | corrected: the column half holds for column contexts in which every row is live; "one copy" is an existence statement | Prop 6.4 |
| N55.1 | confirmed as stated ($m\ge6$), extended to every $m\ge3$, bound $(3/4)^{2^{m-3}}+2^{-2^{m-3}}$ (word changed after the first audit, m1) | Prop 4.4 |
| N55.2 | confirmed, with the missing step (a component with a cycle has at least two equations) | Lemmas 4.1 to 4.3 |
| N55.3 | confirmed, with the rate $2^{1-0.0245\cdot2^m}$ for $m\ge4$ | Lemma 4.5, Prop 4.6 |
| N55.5 | not obtained for $s\ge m$; the range $s\le m-1$ written out (Props 4.7 and 4.7′, derived; $s=m-1$ added after the first audit, m3) | section 4, end |

## 10. What this note builds on, and what is not verified

Built on: the statements of `notes/k/K-14-one-sided-coins.md` quoted in section 2.2,
rows Q1 to Q15 of its table, read in K-14 in full; the status of each is the one its row
gives, row by row. Outside that table: K-14, Lemma 1.4 (section 1 of this note) and K-14,
Lemma 3.1 (Lemma 2.1 (3) of this note), each with its status at the place where it is
used (repaired by order of the chair after the third hand-in; ruling
`ledger/2026-12-14-K-28-chair-1.md`, item 2, read for the whole note);
K-12, Lemma 2.1 ($D(f)\le\mathrm{CC}(\mathrm{KW}_f)$), as cited by K-14, not reread
(used only in the comment on Corollary 3.2, not in a proof of this note). The sheet
K-15b, section 3, audited with the verdict pass (`ledger/2026-12-14-K-15-auditor-2.md`),
for controls only.

Not verified:

- The existence of $\mathbb F_{2^s}$ (Proposition 5.3): standard algebra, not
  sourced here.
- Whether the package's protocol K1 is a protocol with one-sided coins in the sense of
  K-14, Definition 1.1 (section 2.2): not read; the comparison is with K-14 only.
- The package's own statement of its ceiling ("about $\log m$ per level", `WP-K1.md`):
  not read (section 2.2; added after the first audit, m13).
- The root bound for polynomials over a field (Lemma 5.4): standard algebra, not
  sourced (added after the first audit, m8).
- Section 8 is quoted from the scout's note `notes/k/K-28-prior-art.md`, not audited (see
  the head of section 8); no source was opened in this run.
- The script tests $m=2$ factorizations with $c=2$ only, and N55 at $m\le6$; larger
  cases rest on the proofs alone.
