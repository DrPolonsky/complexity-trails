# S-01. SAT as augmentation, written out

Issue S-01, Team S, builder run 1, 7 Dec 2026. Status of the whole note: **derived**
(argued here, not audited).

**Source.** The extended abstract "Extended abstract: satisfiability as an
augmentation" of the analysis record, Round 19, section 3
(`docs/reference/analysis-record.md`, lines 2609 to 2652), read in full. Round 19 was
read in full (lines 2537 to 2809); only section 3 is used. Round 20 was read in full
(lines 2810 to 2977); used are section 2 (step 4 of the library order, lines 2873 to
2881) and section 3.3 to 3.5 (the monodromy lemma and the choice of contexts, lines
2925 to 2954). The project plan, Line 3 (`docs/reference/project-plan.md`, lines 242
to 296), and `STATE.md` item E6 were read in full. Item numbers "R19.k" below refer
to the numbered items 1 to 13 of the abstract.

**Marks.** Every statement carries one mark.

- **[P]** proved here, with a complete proof.
- **[C]** computed: checked by brute force in `checks/S-01_identities_check.py`, log
  `checks/S-01_identities_check.log` (all 37 checks pass). A computation only covers
  small sizes; it supports a [P] and never replaces it.
- **[D]** derived with a named gap.
- **[K]** a known theorem used without proof here; the source and the read depth are
  given. These are not verified in this run.

**Notation.** $[n]=\{1,\dots,n\}$ for $n\ge 0$, so $[0]=\varnothing$. $\mathbf 2=\{0,1\}$.
For a finite set $X$, $\mathbf 2^X$ is the set of functions $X\to\mathbf 2$
(assignments) and $\mathcal P(A)$ is the power set of $A$. For a function
$g\colon A\to A'$ write $g^{-1}\colon\mathcal P(A')\to\mathcal P(A)$ for inverse
image, $\exists_g\colon\mathcal P(A)\to\mathcal P(A')$ for direct image, and
$\forall_g\colon\mathcal P(A)\to\mathcal P(A')$,
$\forall_g(T)=\{y\in A' : g^{-1}(y)\subseteq T\}$.

**Indexing warning.** The record indexes by the number of variables: $B_n$ has $n$
variables. Standard simplicial indexing has $X_k$ with $k+1$ vertices. So $B_n$ is
$X_{n-1}$; $B_0$ is the augmentation level $X_{-1}$; the record's face $d_i$
($i\in[n]$) is the standard $d_{i-1}$. This note keeps the record's indexing.

---

## 1. Contexts

### Definition 1.1 (categories of contexts)

A **context** is a finite set of variable names. Four choices of maps occur.

1. $\mathbf{Ord}$: objects $[n]$, $n\ge 0$; maps the monotone functions. This is the
   augmented simplex category $\Delta_+$ (it contains the empty ordinal $[0]$).
2. $\mathbf{Fin}$: objects finite sets; maps all functions. Its isomorphisms are the
   bijections of names.
3. $\mathbf{Sub}$ (substitutions): objects finite sets; a map $\sigma\colon X\rightsquigarrow Y$
   is a function $\sigma\colon X\to Y\sqcup\{0,1\}$. Read it as: replace each
   variable $x$ of $X$ by the variable or constant $\sigma(x)$ over $Y$.
   Composition: $(\tau\circ\sigma)(x)=\sigma(x)$ if $\sigma(x)\in\{0,1\}$, and
   $\tau(\sigma(x))$ otherwise. Identities are the inclusions $X\hookrightarrow X\sqcup\{0,1\}$.
   (This is the Kleisli category of the monad $X\mapsto X\sqcup\{0,1\}$.)
   $\mathbf{Sub}_{\mathrm{ord}}$ is its full subcategory on the $[n]$.
4. $\mathbf K$ (substitutions by variables or the constant $0$, monotone):
   objects $[n]$; a map $u\colon[m]\rightsquigarrow[n]$ is a monotone function
   $u\colon[m]\to\{\bot\}\star[n]$, where $\{\bot\}\star[n]$ is $[n]$ with a new least
   element $\bot$, read as the constant $0$. Composition as in item 3.
   $\Delta_+$ is the wide subcategory of maps that never take the value $\bot$.

For $\sigma\colon X\rightsquigarrow Y$ in $\mathbf{Sub}$ define the map on assignments
$$\sigma^\sharp\colon\mathbf 2^Y\to\mathbf 2^X,\qquad
\sigma^\sharp(a)(x)=\begin{cases}a(\sigma(x)) & \sigma(x)\in Y\\ \sigma(x) & \sigma(x)\in\{0,1\}.\end{cases}$$
For a plain function $r\colon X\to Y$ this is $r^\sharp(a)=a\circ r$.

### Definition 1.2 (the record's cube category)

$\square$ has objects the cubes $\mathbf 2^n$, $n\ge 0$, and as maps
$g\colon\mathbf 2^m\to\mathbf 2^n$ the functions each of whose $n$ coordinates is a
variable $x_j$ ($j\in[m]$) or a constant. This is the category of R19, "the cubical
structure". It contains permutations and diagonals, and no negations and no
connections.

**Lemma 1.3 [P].** $\sigma\mapsto\sigma^\sharp$ is an isomorphism of categories
$\mathbf{Sub}_{\mathrm{ord}}^{\mathrm{op}}\cong\square$.

*Proof.* $(\tau\circ\sigma)^\sharp=\sigma^\sharp\circ\tau^\sharp$: both send $a$ to
the assignment $x\mapsto$ (value of $\sigma(x)$, where a variable $y$ of $Y$ is
replaced by $\tau(y)$ evaluated at $a$). Identities go to identities. Full: the
coordinate $x$ of a cube map is a variable $x_j$ or a constant $c$; set
$\sigma(x)=j$ or $c$. Faithful: if $m\ge 1$ the projections $x_1,\dots,x_m$ and the
two constants are pairwise distinct functions $\mathbf 2^m\to\mathbf 2$; if $m=0$
there are no variables. $\square$

### Which choice the record settles on, and why

- R19, section 3, works with ordered variables $x_1,\dots,x_n$: $\square$ for the
  cubical structure (substitution) and order-preserving maps, that is $\Delta_+$, for
  the simplicial structure.
- Round 20, section 3.5, tier C, and the project plan ("The choice of contexts") name
  two models. Finite linear orders with monotone maps give ordinary computation: with
  an order, fixed-point logic captures polynomial time (Immerman 1986,
  DOI 10.1016/S0019-9958(86)80029-8, not read; cited by the plan). Finite sets with
  bijections, and all functions for substitution, give symmetric computation. Line 3
  of the plan settles on **finite sets**: the variables of a formula form a set, not
  a sequence.
- This note defines every object on $\mathbf{Fin}$ and $\mathbf{Sub}$ (unordered) and
  restricts to $[n]$ and $\Delta_+$ where the record does. The order is used only to
  speak of *simplicial* objects (presheaves on $\Delta_+$). The extra degeneracy and
  the contraction of section 7 use the constant $0$, not the order (Remark 7.8).

---

## 2. Formulas over a context

**Definition 2.1.** $F(X)$ is the set of terms generated by the variables $x\in X$,
the constants $0,1$, and $\neg,\wedge,\vee$. It is the free algebra on $X$ for the
signature $(0,1,\neg,\wedge,\vee)$ with no equations. $F_n:=F([n])$. The **size**
$|\varphi|$ is the number of nodes of the term.

**Definition 2.2.** For $\sigma\colon X\rightsquigarrow Y$ in $\mathbf{Sub}$, the
substitution $\sigma_!\colon F(X)\to F(Y)$ is the unique homomorphism with
$\sigma_!(x)=\sigma(x)$ (a variable of $Y$ or a constant). In the record's notation,
for $g=\sigma^\sharp\colon\mathbf 2^m\to\mathbf 2^n$, $g^*:=\sigma_!\colon F_n\to F_m$.

**Proposition 2.3 [P].** (a) $F$ is a functor $\mathbf{Sub}\to\mathrm{Alg}$ into
$(0,1,\neg,\wedge,\vee)$-algebras; equivalently, by Lemma 1.3, $F$ is a cubical
object $\square^{\mathrm{op}}\to\mathrm{Alg}$ (R19.1, first half). (b)
$|\sigma_!\varphi|=|\varphi|$ for every $\sigma$ (R19.13, second half).

*Proof.* (a) $(\tau\circ\sigma)_!$ and $\tau_!\circ\sigma_!$ are homomorphisms that
agree on generators: both send $x$ to $\sigma(x)$ if it is a constant and to
$\tau(\sigma(x))$ otherwise. Freeness gives equality. (b) Induction on $\varphi$: a
leaf goes to a leaf and each node to one node. $\square$ [C for (b)]

**The interval.** Let $I=\square(-,\mathbf 2^1)$ be the representable cubical set on
the 1-cube. Its $n$-cubes are the cube maps $\mathbf 2^n\to\mathbf 2$, that is
$I_n=\{x_1,\dots,x_n,0,1\}$, a set with two marked points $0,1$ that every structure
map fixes.

**Proposition 2.4 [P] (R19.2, corrected reading).** For every $n$:
(a) $F_n$ is the free $(0,1,\neg,\wedge,\vee)$-algebra on the bipointed set $I_n$:
every map $f\colon I_n\to A$ into an algebra with $f(0)=0_A$, $f(1)=1_A$ extends
uniquely to a homomorphism $F_n\to A$. (b) $B_n=\mathcal P(\mathbf 2^n)$ (Section 3)
is the free Boolean algebra on $I_n$ in the same sense, with
$x_j\mapsto\{a: a_j=1\}$. (c) The cubical structure maps of $F$ and $B$ are the maps
induced by those of $I$.

*Proof.* (a) A bipointed map is determined by its values on $x_1,\dots,x_n$, and
$F_n$ is free on these. (c) For a cube map $g$, $I(g)$ sends $x_j$ to the $j$-th
coordinate of $g$; the induced homomorphism is substitution $g^*$, resp. inverse image
(Proposition 3.4). (b) Let $\mathrm{FB}_n$ be the free Boolean algebra on
$x_1,\dots,x_n$ and $h\colon\mathrm{FB}_n\to\mathcal P(\mathbf 2^n)$ the homomorphism
with $h(x_j)=\{a:a_j=1\}$. For $a\in\mathbf 2^n$ let the minterm
$m_a=\bigwedge_j\ell_j$ with $\ell_j=x_j$ if $a_j=1$ and $\neg x_j$ otherwise. In any
Boolean algebra the $m_a$ are pairwise disjoint (two differ in a literal and its
negation) and join to $1$ (expand $\bigwedge_j(x_j\vee\neg x_j)$ by distributivity).
So the joins of sets of minterms form a subalgebra (closed under $\vee$; the
complement of $\bigvee_{a\in M}m_a$ is $\bigvee_{a\notin M}m_a$) that contains each
$x_j=\bigvee_{a_j=1}m_a$. Hence every element of $\mathrm{FB}_n$ is such a join, and
$|\mathrm{FB}_n|\le 2^{2^n}$. Since $h(m_a)=\{a\}$, $h$ is onto
$\mathcal P(\mathbf 2^n)$, which has $2^{2^n}$ elements. So $h$ is a bijection.
$\square$

*Difference from the record.* R19.2 says "F is the free term algebra on the cubical
interval" and adds "with the endpoints as constants" only for $B$. The same proviso
is needed for $F$; otherwise $F_n$ would contain the generators $0,1$ of $I_n$ as well
as the constants $0,1$.

---

## 3. Solution sets and the solution functor

**Definition 3.1.** $B(X):=\mathcal P(\mathbf 2^X)$, $B_n:=B([n])$. An element is read
as a solution set or as a Boolean function. $\mathrm{Sat}_X\colon F(X)\to B(X)$,
$\mathrm{Sat}_X(\varphi)=\{a\in\mathbf 2^X:[\![\varphi]\!](a)=1\}$, with the usual
evaluation. Note $B_0=\{\varnothing,\{()\}\}$, identified with $\{0,1\}$ by
$\varnothing\mapsto 0$.

**Definition 3.2 (the solution functor and its three actions).**

| Action | On a map | Formula | Variance | Values |
| --- | --- | --- | --- | --- |
| substitution (cubical) | $\sigma\colon X\rightsquigarrow Y$ in $\mathbf{Sub}$ | $B^*(\sigma)=(\sigma^\sharp)^{-1}\colon B(X)\to B(Y)$ | covariant on $\mathbf{Sub}$; contravariant on $\square$ | Boolean algebras |
| existential (simplicial) | $u$ in $\mathbf{Sub}$ (in particular $r$ in $\mathbf{Fin}$, $\Delta_+$, $\mathbf K$) | $B_\exists(u)=\exists_{u^\sharp}\colon B(Y)\to B(X)$ | contravariant | sup-lattices |
| universal | the same | $B_\forall(u)=\forall_{u^\sharp}\colon B(Y)\to B(X)$ | contravariant | inf-lattices |

The record's "solution functor" (plan, WP 3.1) is $\mathrm{Sat}\colon F\to B^*$
together with these actions. On an order-preserving $r\colon[m]\to[n]$,
$B_\exists(r)(S)=\{a\circ r: a\in S\}$: delete the variables outside the image of $r$
(project), and duplicate a variable hit twice.

**Proposition 3.3 [P] (functoriality).** $B^*$ is a functor
$\mathbf{Sub}\to\mathrm{BoolAlg}$. $B_\exists$ and $B_\forall$ are functors
$\mathbf{Sub}^{\mathrm{op}}\to\mathrm{Poset}$; $B_\exists(u)$ preserves all unions,
$B_\forall(u)$ all intersections.

*Proof.* For functions, $(g\circ h)^{-1}=h^{-1}g^{-1}$, $\exists_{g\circ h}=\exists_g\exists_h$,
and $\forall_{g\circ h}=\forall_g\forall_h$; the last because
$x\in\forall_g\forall_h U$ iff for all $y$ with $g(y)=x$, $h^{-1}(y)\subseteq U$, iff
$(gh)^{-1}(x)\subseteq U$. With $(\tau\sigma)^\sharp=\sigma^\sharp\tau^\sharp$:
$B^*(\tau\sigma)=(\sigma^\sharp\tau^\sharp)^{-1}=(\tau^\sharp)^{-1}(\sigma^\sharp)^{-1}=B^*(\tau)B^*(\sigma)$,
and $B_\exists(\tau\sigma)=\exists_{\sigma^\sharp}\exists_{\tau^\sharp}=B_\exists(\sigma)B_\exists(\tau)$.
Inverse image preserves $\varnothing$, full set, $\cap$, $\cup$, complement. Direct
image preserves unions; $\forall$ preserves intersections (Proposition 4.1, adjoints).
$\square$ [C]

**Proposition 3.4 [P] (R19.1).** $\mathrm{Sat}_X$ is a homomorphism of
$(0,1,\neg,\wedge,\vee)$-algebras, and it is natural:
$\mathrm{Sat}_Y(\sigma_!\varphi)=(\sigma^\sharp)^{-1}\mathrm{Sat}_X(\varphi)$. So $F$
is a cubical object in term algebras, $B^*$ a cubical Boolean algebra, and
$\mathrm{Sat}\colon F\to B^*$ a morphism of cubical algebras.

*Proof.* Homomorphism: by definition of evaluation. Naturality: both sides are
homomorphisms in $\varphi$, so check generators. For $x\in X$ with $\sigma(x)=y\in Y$:
$\mathrm{Sat}_Y(y)=\{a:a(y)=1\}=\{a:\sigma^\sharp(a)(x)=1\}$. For $\sigma(x)=c$
constant: $\mathrm{Sat}_Y(c)$ is $\mathbf 2^Y$ or $\varnothing$, and so is
$\{a:\sigma^\sharp(a)(x)=1\}$. $\square$ [C, 300 random formulas]

---

## 4. The adjoint triple

**Proposition 4.1 [P].** Let $g\colon A\to A'$ be any function of finite sets, and
view $(\mathcal P(A),\subseteq)$, $(\mathcal P(A'),\subseteq)$ as categories. Then
$$\exists_g\dashv g^{-1}\dashv\forall_g .$$

- Units and counits (all are inclusions):
  $\eta_T\colon T\subseteq g^{-1}\exists_g T$, $\varepsilon_S\colon\exists_g g^{-1}S\subseteq S$
  for $\exists_g\dashv g^{-1}$; $\eta'_S\colon S\subseteq\forall_g g^{-1}S$,
  $\varepsilon'_T\colon g^{-1}\forall_g T\subseteq T$ for $g^{-1}\dashv\forall_g$.
- Triangle identities. In a poset each hom-set has at most one element, so the two
  triangle composites $\exists_g\Rightarrow\exists_g g^{-1}\exists_g\Rightarrow\exists_g$
  and $g^{-1}\Rightarrow g^{-1}\exists_g g^{-1}\Rightarrow g^{-1}$ are identities as
  soon as the units and counits exist. Their content is the pair of equalities
  $$\exists_g g^{-1}\exists_g=\exists_g,\qquad g^{-1}\exists_g g^{-1}=g^{-1},\qquad
  g^{-1}\forall_g g^{-1}=g^{-1},\qquad \forall_g g^{-1}\forall_g=\forall_g .$$

*Proof.* Galois conditions: $\exists_g T\subseteq S$ iff every $t\in T$ has
$g(t)\in S$ iff $T\subseteq g^{-1}S$. And $g^{-1}S\subseteq T$ iff every $y\in S$ has
$g^{-1}(y)\subseteq T$ iff $S\subseteq\forall_g T$. A Galois connection between posets
is an adjunction; the units and counits are the Galois conditions applied to
$S=\exists_g T$, $T=g^{-1}S$, etc. The four equalities: e.g.
$\exists_g T\subseteq\exists_g g^{-1}\exists_g T$ by $\eta$ and monotonicity, and
$\exists_g g^{-1}(\exists_g T)\subseteq\exists_g T$ by $\varepsilon$; the others the
same way. $\square$ [C: all cube maps with $m,n\le 2$, all pairs $S,T$]

**Proposition 4.2 [P] (R19.6, "faces are left adjoints of degeneracies").** For every
$u\colon[m]\rightsquigarrow[n]$ in $\mathbf{Sub}_{\mathrm{ord}}$,
$$B_\exists(u)\dashv B^*(u)\dashv B_\forall(u).$$
In particular:

1. the simplicial face $d_i=\exists x_i=\exists_{p_i}$, with $p_i\colon\mathbf 2^n\to\mathbf 2^{n-1}$
   deleting coordinate $i$, is left adjoint to the cubical degeneracy $p_i^{-1}$
   (add a dummy variable $x_i$), which is left adjoint to $\forall x_i$;
2. the simplicial degeneracy $s_i$ (duplicate $x_i$) is left adjoint to the cubical
   diagonal (substitute $x_{i+1}:=x_i$);
3. for the cubical face $\partial_1^0$ (restriction $x_1:=0$), the left adjoint
   $\exists_{\partial_1^0}$ is the extra degeneracy of Section 7.

*Proof.* Proposition 4.1 with $g=u^\sharp$; the three identifications are the
definitions. $\square$

**Proposition 4.3 [P] (Shannon, R19.6).** Let $\partial_i^\epsilon\colon\mathbf 2^{n-1}\to\mathbf 2^n$
insert $\epsilon$ at place $i$. Then
$d_i S=(\partial_i^0)^{-1}S\cup(\partial_i^1)^{-1}S$. On formulas,
$\mathrm{Sat}(\exists x_i\varphi)$ with $\exists x_i\varphi:=\varphi[x_i:=0]\vee\varphi[x_i:=1]$.

*Proof.* $b\in d_iS$ iff $\partial_i^0b\in S$ or $\partial_i^1 b\in S$, since these are
the two preimages of $b$ under $p_i$. $\square$ [C, $n\le 3$]

**Proposition 4.4 [P] (Frobenius, R19.6).** For every function $g$,
$\exists_g(T\cap g^{-1}S)=\exists_g T\cap S$.

*Proof.* $\subseteq$: $g(t)$ with $t\in T$ and $g(t)\in S$. $\supseteq$: $y\in S$,
$y=g(t)$ with $t\in T$; then $t\in g^{-1}S$. $\square$ [C]

**Proposition 4.5 [P] (Beck–Chevalley).** Let $f\colon X\to Z$, $g\colon Y\to Z$ be
functions and $P=\{(x,y):f(x)=g(y)\}$ with projections $p,q$. Then
$f^{-1}\exists_g=\exists_p q^{-1}$. The same holds for any square isomorphic to this
one.

*Proof.* $x\in f^{-1}\exists_g T$ iff some $y\in T$ has $g(y)=f(x)$ iff some
$(x,y)\in P$ has $y\in T$ iff $x\in\exists_p q^{-1}T$. $\square$ [C, sampled cube maps]

**The hyperdoctrine (R19.6), stated precisely [P].** (i) $\square$ has finite
products: $\mathbf 2^0$ is terminal, and $\mathbf 2^{m+n}$ with the two coordinate
projections is a product of $\mathbf 2^m$ and $\mathbf 2^n$ (a pair of cube maps is a
cube map into $\mathbf 2^{m+n}$, and conversely). (ii) $B^*\colon\square^{\mathrm{op}}\to\mathrm{BoolAlg}$.
(iii) Every $g^{-1}$ has both adjoints (4.1). (iv) Frobenius for every $g$ (4.4).
(v) Beck–Chevalley for the squares
$g\times\mathrm{id}_{\mathbf 2^k}$ over $g$ along the projections, which are pullbacks
in $\mathbf{Set}$ (4.5). Caution: $\square$ does not have all pullbacks. The two
constants $0,1\colon\mathbf 2^0\to\mathbf 2^1$ have no commuting cone at all, because
every cube is nonempty. So Beck–Chevalley is meaningful only for the squares that
exist. Whether (i) to (v) is exactly Lawvere's definition of a hyperdoctrine was not
checked: Lawvere 1969 was not read. Only (i) to (v) are claimed.

---

## 5. The augmented simplicial object

**Definition 5.1.** $B_\Delta:=B_\exists$ restricted to $\Delta_+^{\mathrm{op}}$. On the
generators, with $\delta_i\colon[n-1]\to[n]$ the monotone injection missing $i$ and
$\sigma_j\colon[n+1]\to[n]$ the monotone surjection hitting $j$ twice
($i,j\in[n]$):

- faces $d_i:=B_\exists(\delta_i)\colon B_n\to B_{n-1}$, $d_iS=\{(a_1,\dots,\widehat{a_i},\dots,a_n):a\in S\}$;
- degeneracies $s_j:=B_\exists(\sigma_j)\colon B_n\to B_{n+1}$,
  $s_jS=\{(a_1,\dots,a_j,a_j,\dots,a_n):a\in S\}$;
- augmentation $\varepsilon_n:=B_\exists(!_{[n]})\colon B_n\to B_0$ for the unique
  $!_{[n]}\colon[0]\to[n]$.

**Proposition 5.2 [P] (R19.3).** $B_\Delta$ is an augmented simplicial set: a functor
$\Delta_+^{\mathrm{op}}\to\mathbf{Set}$. Explicitly the following identities hold
(record indexing, all indices in range):

| | Identity on $B$ | Identity of maps in $\Delta_+$ that implies it |
| --- | --- | --- |
| S1 | $d_id_j=d_{j-1}d_i$, $i<j$ | $\delta_j\delta_i=\delta_i\delta_{j-1}$ |
| S2 | $d_is_j=s_{j-1}d_i$, $i<j$ | $\sigma_j\delta_i=\delta_i\sigma_{j-1}$ |
| S3 | $d_js_j=d_{j+1}s_j=\mathrm{id}$ | $\sigma_j\delta_j=\sigma_j\delta_{j+1}=\mathrm{id}$ |
| S4 | $d_is_j=s_jd_{i-1}$, $i>j+1$ | $\sigma_j\delta_i=\delta_{i-1}\sigma_j$ |
| S5 | $s_is_j=s_{j+1}s_i$, $i\le j$ | $\sigma_j\sigma_i=\sigma_i\sigma_{j+1}$ |

S1 with $n=2$ is the augmentation identity $\varepsilon_1d_1=\varepsilon_1d_2$.

*Proof.* Functoriality is Proposition 3.3. Contravariance turns $B(f)B(g)$ into
$B(g\circ f)$, which gives the right column. Each identity of maps is checked
pointwise with $\delta_i(k)=k$ for $k<i$, $k+1$ for $k\ge i$, and $\sigma_j(k)=k$ for
$k\le j$, $k-1$ for $k>j$:

- S1: both sides are monotone injections $[n-2]\to[n]$ with image $[n]\setminus\{i,j\}$
  (left: $\delta_j$ fixes $i<j$; right: $\delta_i$ sends $j-1\ge i$ to $j$).
- S2: for $k<i$ both give $k$; for $i\le k\le j-1$ both give $k+1$; for $k\ge j$ both
  give $k$.
- S3: $\sigma_j\delta_j(k)=k$ for $k<j$ and $\sigma_j(k+1)=k$ for $k\ge j$; likewise
  $\sigma_j\delta_{j+1}$.
- S4: for $k\le j$ both give $k$; for $j<k<i$ both give $k-1$; for $k\ge i$ both give $k$.
- S5: for $k\le i$ both give $k$; for $i<k\le j+1$ both give $k-1$; for $k>j+1$ both
  give $k-2$. $\square$ [C: every identity on every $S\in B_n$, $n\le 3$]

**Proposition 5.3 [P] (R19.3, exactness).** Each $B_\exists(r)$ preserves
$\varnothing$ and $\cup$. If $r$ is surjective ($r^\sharp$ injective) it also
preserves $\cap$. In general it preserves neither $\cap$ nor complement:
$\varepsilon_1(\{0\}\cap\{1\})=0\ne 1=\varepsilon_1\{0\}\cap\varepsilon_1\{1\}$, and
$\varepsilon_1\{1\}=1\ne\neg\varepsilon_1\{0\}$.

*Proof.* Direct image preserves unions; along an injective map it preserves
intersections. The counterexamples are computed above. $\square$ [C]

**Proposition 5.4 [P] (R19.4).** $\varepsilon_n(S)=1$ iff $S\ne\varnothing$, and
$\varepsilon_n=\varepsilon_{n-1}d_i$ for every $i$. Hence
$$\varepsilon_n\circ\mathrm{Sat}_n=\mathrm{SAT}_n\colon F_n\to\{0,1\},$$
the satisfiability predicate on formulas in $n$ variables.

*Proof.* $!_{[n]}^\sharp\colon\mathbf 2^n\to\mathbf 2^0$ is the unique map, and the
direct image of $S$ along it is $\{()\}$ iff $S\ne\varnothing$. The second claim is
$\delta_i\circ!_{[n-1]}=!_{[n]}$. $\square$ [C]

**What "SAT is the augmentation" means, and what it does not say.**

- It says Proposition 5.4: among the structure maps of the augmented simplicial set
  $B_\Delta$, the one to the augmentation level $B_0$ is non-emptiness, and its
  composite with $\mathrm{Sat}$ is SAT. It is also the unique map $B_n\to B_0$ in the
  diagram, so it is forced by the structure: no choice is made.
- It does not say anything about cost. $\varepsilon_n$ acts on truth tables of size
  $2^n$; SAT acts on formulas. The statement is true of every formula class and every
  size, so it passes no complexity information (R19, status line: "Nothing here is a
  complexity result").
- It does not say SAT is natural in any sense beyond the commutation
  $\varepsilon_{n-1}d_i=\varepsilon_n$, which is the statement that projecting a
  solution set does not change its emptiness.
- The identification $B_0\cong\{0,1\}$ with $\varnothing\mapsto 0$ is a convention.
  Under complement (Proposition 5.5) the same structure yields TAUT.

**Proposition 5.5 [P] (R19.5).** $B_\forall$ restricted to $\Delta_+^{\mathrm{op}}$ is
a second augmented simplicial set; its maps preserve $\cap$ and the full set; its
augmentation is $S\mapsto[S=\mathbf 2^n]$, which composed with $\mathrm{Sat}$ is TAUT.
Complement $c(S)=\mathbf 2^n\setminus S$ satisfies $c\circ B_\exists(r)=B_\forall(r)\circ c$,
so $c$ is an isomorphism of augmented simplicial sets $B_\exists\cong B_\forall$.

*Proof.* Functoriality from 3.3. De Morgan: $y\in\forall_g T$ iff no $x\notin T$ has
$g(x)=y$ iff $y\notin\exists_g(c\,T)$. The augmentation: $\forall_{!}(S)=\{()\}$ iff
$\mathbf 2^n\subseteq S$. $\square$ [C]

---

## 6. SAT on formulas

**Proposition 6.1 [P] (R19.7).** Fix for each $n\ge 1$ any choice $i_n\in[n]$.
There is exactly one family $\sigma_n\colon F_n\to\{0,1\}$ with $\sigma_0$ =
evaluation of closed formulas and
$\sigma_n(\varphi)=\sigma_{n-1}(\partial_{i_n}^{0*}\varphi)\vee\sigma_{n-1}(\partial_{i_n}^{1*}\varphi)$.
This family does not depend on the choice: it is $\sigma_n=\varepsilon_n\circ\mathrm{Sat}_n$,
and it satisfies the recursion for every $i\in[n]$ at once.

*Proof.* Uniqueness: induction on $n$; the recursion fixes $\sigma_n$ from
$\sigma_{n-1}$. Existence and independence: by 3.4,
$\mathrm{Sat}_{n-1}(\partial_i^{\epsilon*}\varphi)=(\partial_i^\epsilon)^{-1}\mathrm{Sat}_n\varphi$;
by 4.3 the union of these two sets is $d_i\mathrm{Sat}_n\varphi$; and
$\varepsilon_{n-1}$ preserves unions (5.3) with $\varepsilon_{n-1}d_i=\varepsilon_n$
(5.4). So $\varepsilon\circ\mathrm{Sat}$ satisfies the recursion for every $i$, and by
uniqueness it is the family. $\square$ [C, three choice rules, 200 formulas]

The record calls $\sigma$ the "$\vee$-augmentation of the semi-cubical set $F$". That
is a name defined by Proposition 6.1, not a standard notion.

**Proposition 6.2 [P] (R19.8, syntactic faces).** Define on formulas
$\exists_i\varphi:=\partial_i^{0*}\varphi\vee\partial_i^{1*}\varphi\in F_{n-1}$.

1. $\mathrm{Sat}_{n-1}(\exists_i\varphi)=d_i\,\mathrm{Sat}_n(\varphi)$.
2. $|\exists_i\varphi|=2|\varphi|+1$.
3. For $i<j$, $\exists_i\exists_j\varphi$ and $\exists_{j-1}\exists_i\varphi$ are equal
   modulo associativity and commutativity of $\vee$, and in general not equal as
   terms. Example: $\varphi=x_1\wedge\neg x_2$.

*Proof.* 1 is 4.3 with 3.4. 2: substitution of constants preserves size (2.3). 3:
Write $\varphi_{\epsilon\eta}$ for $\varphi$ with $x_i:=\epsilon$, $x_j:=\eta$ (and
renumbering). Substitutions of constants for distinct variables commute as terms. So
$\exists_i\exists_j\varphi=(\varphi_{00}\vee\varphi_{01})\vee(\varphi_{10}\vee\varphi_{11})$
and $\exists_{j-1}\exists_i\varphi=(\varphi_{00}\vee\varphi_{10})\vee(\varphi_{01}\vee\varphi_{11})$,
equal modulo AC. For $\varphi=x_1\wedge\neg x_2$, $\varphi_{01}=0\wedge\neg 1$ and
$\varphi_{10}=1\wedge\neg 0$ differ, so the terms differ. $\square$ [C: AC equality in
all trials, 513 raw mismatches]

So $F$ with syntactic faces is a semi-simplicial set only in the quotient of $F$ by
AC of $\vee$. The record defines no syntactic degeneracies; a duplication of variables
on formulas would need an equality constraint $x_j\leftrightarrow x_{j+1}$, and its
identities were not examined.

**Proposition 6.3 [P] (R19.8, Davis–Putnam).** Let $\Phi$ be a CNF, $\Phi_0$ its
clauses without $x_i$ or $\neg x_i$, $\{x_i\vee A_j\}$ and $\{\neg x_i\vee C_k\}$ the
others (tautological clauses dropped). Then
$d_i\mathrm{Sat}(\Phi)=\mathrm{Sat}\big(\Phi_0\wedge\bigwedge_{j,k}(A_j\vee C_k)\big)$.

*Proof.* $\exists x_i\Phi\equiv\Phi_0\wedge\big(\bigwedge_jA_j\vee\bigwedge_kC_k\big)$:
$x_i=0$ requires all $A_j$, $x_i=1$ all $C_k$ (Frobenius pulls $\Phi_0$ out). Distribute.
$\square$ [C, 200 random CNFs] The procedure is Davis and Putnam 1960
(DOI 10.1145/321033.321034, resolved; not read).

**Remark 6.4 [K, not verified].** R19.8 also says DPLL refutations are tree-like
resolution refutations. This is a standard fact of proof complexity. No source was
read in this run and no proof is given here.

---

## 7. The extra degeneracy

### Definition and identities

**Proposition 7.1 [P].** $B_\exists$ is a functor $\mathbf K^{\mathrm{op}}\to\mathbf{Set}$
extending $B_\Delta$ (Proposition 3.3 restricted to $\mathbf K\subseteq\mathbf{Sub}_{\mathrm{ord}}$).

**Definition 7.2.** Let $\tau_n\colon[n+1]\rightsquigarrow[n]$ in $\mathbf K$ send
$1\mapsto\bot$ and $k+1\mapsto k$. The **extra degeneracy** is
$$t_n:=B_\exists(\tau_n)\colon B_n\to B_{n+1},\qquad t_n(S)=\{(0,a_1,\dots,a_n):a\in S\}.$$
In words: adjoin a new first variable fixed to $0$ (R19.9). Equivalently
$t_n=\exists_{\partial_1^0}$, the left adjoint of the cubical face "restrict $x_1:=0$"
(Proposition 4.2.3).

**Proposition 7.3 [P].** For $n\ge 0$ and $1\le j\le n$:

| | Identity | Map identity in $\mathbf K$ |
| --- | --- | --- |
| E1 | $d_1t_n=\mathrm{id}_{B_n}$ | $\tau_n\delta_1=\mathrm{id}$ |
| E2 | $d_{j+1}t_n=t_{n-1}d_j$ | $\tau_n\delta_{j+1}=\delta_j\tau_{n-1}$ |
| E3 | $s_{j+1}t_n=t_{n+1}s_j$ | $\tau_n\sigma_{j+1}=\sigma_j\tau_{n+1}$ |
| E4 | $s_1t_n=t_{n+1}t_n$ | $\tau_n\sigma_1=\tau_n\tau_{n+1}$ |

E1 for $n=0$ says $\varepsilon_1t_0=\mathrm{id}_{B_0}$, and E2 for $n=1$, $j=1$ says
$d_2t_1=t_0\varepsilon_1$. These are the conditions on the augmentation.

*Proof.* Proposition 7.1 reduces each to the map identity, read with Kleisli
composition. E1: $\delta_1(k)=k+1\mapsto k$. E2: both sides are maps
$[n]\rightsquigarrow[n-1]$: on $k=1$ both give $\bot$;
on $2\le k\le j$ both give $k-1$; on $k>j$ both give $k-2$. E3: maps
$[n+2]\rightsquigarrow[n]$; $k=1\mapsto\bot$; $2\le k\le j+1\mapsto k-1$;
$k>j+1\mapsto k-2$. E4: maps $[n+2]\rightsquigarrow[n]$ with $1,2\mapsto\bot$ and
$k\mapsto k-2$ for $k\ge 3$ (on the left $\sigma_1$ sends $1,2\mapsto 1$, then
$\tau_n(1)=\bot$; on the right $\tau_{n+1}$ sends $1\mapsto\bot$, $2\mapsto 1$, then
$\tau_n(1)=\bot$). $\square$ [C, all $S\in B_n$, $n\le 2$]

**Match with the formal definition.** In mathlib, `SimplicialObject.Augmented.ExtraDegeneracy`
has fields `s'`, `s n`, `s'_comp_ε`, `s₀_comp_δ₁`, `s_comp_δ₀`, `s_comp_δ`,
`s_comp_σ` (file `Mathlib/AlgebraicTopology/ExtraDegeneracy.lean`, master branch as
fetched 7 Dec 2026; the structure and the module docstring read, lines 1 to 84;
proofs not read; not built here). With $X_k=B_{k+1}$, $X_{-1}=B_0$: `s'` $=t_0$,
`s n` $=t_{n+1}$; `s'_comp_ε` is E1 at $n=0$; `s₀_comp_δ₁` is E2 at $n=1$;
`s_comp_δ₀` is E1; `s_comp_δ` is E2; `s_comp_σ` is E3. The mathlib structure does
not ask for E4; E4 holds here anyway.

### What the extra degeneracy implies

Let $X$ be $B_\Delta$ without its augmentation level: the simplicial set with
$X_{k}=B_{k+1}$. Let $c(B_0)$ be the constant simplicial set on $B_0$. The
augmentation gives $\varepsilon\colon X\to c(B_0)$. Let
$\iota\colon c(B_0)\to X$ be $\iota_n(e)=t_{n-1}\cdots t_0(e)$, that is
$\iota_n(0)=\varnothing$ and $\iota_n(1)=\{0^n\}$.

**Proposition 7.4 [P] (the contraction; R19.9, "retracts by deformation").**
$\iota$ is a simplicial map, $\varepsilon\iota=\mathrm{id}$, and there is a simplicial
homotopy $H\colon\Delta^1\times X\to X$ with $H(1,-)=\mathrm{id}_X$,
$H(0,-)=\iota\varepsilon$, and $H(\alpha,y)=y$ for $y$ in the image of $\iota$. So
$X$ strongly deformation retracts, by one simplicial homotopy, onto the subcomplex
$\iota(c(B_0))=\{\varnothing\}_n\sqcup\{\{0^n\}\}_n$.

The homotopy is explicit. An $(n-1)$-simplex of $\Delta^1$ is a monotone
$\alpha\colon[n]\to\{0<1\}$. Let $u_\alpha\colon[n]\rightsquigarrow[n]$ in $\mathbf K$
be $u_\alpha(k)=\bot$ if $\alpha(k)=0$ and $k$ otherwise. Then
$$H(\alpha,S)=B_\exists(u_\alpha)(S)=\{a^\alpha:a\in S\},\qquad
a^\alpha(k)=\begin{cases}a(k)&\alpha(k)=1\\0&\alpha(k)=0.\end{cases}$$
It sets to $0$ the coordinates in the initial segment $\alpha^{-1}(0)$.

*Proof.* Simplicial: for monotone $\theta\colon[m]\to[n]$, the face/degeneracy
operator sends $(\alpha,S)$ to $(\alpha\theta,\theta^\exists S)$, and
$H(\alpha\theta,\theta^\exists S)=\{(a\circ\theta)^{\alpha\theta}:a\in S\}$,
$\theta^\exists H(\alpha,S)=\{a^\alpha\circ\theta:a\in S\}$. Both sides agree since
$(a\circ\theta)^{\alpha\theta}(k)=a(\theta k)$ if $\alpha(\theta k)=1$ and $0$
otherwise, which is $a^\alpha(\theta k)$. Ends: $\alpha\equiv 1$ gives $S$;
$\alpha\equiv 0$ gives $\{0^n\}$ if $S\ne\varnothing$ and $\varnothing$ otherwise,
which is $\iota\varepsilon(S)$. On $\varnothing$ and $\{0^n\}$, $H$ is constant.
$\iota$ is simplicial because $\theta^\exists\{0^n\}=\{0^m\}$;
$\varepsilon\iota=\mathrm{id}$ by 5.4. $\square$ [C, levels 1 to 3, all $\alpha$,
$\theta$, $S$]

**Corollary 7.5 [P] (R19.9, components).** (a) $X=X^{\varnothing}\sqcup X^{\ne\varnothing}$
as simplicial sets, where $X^\varnothing_n=\{\varnothing\}$ and
$X^{\ne\varnothing}_n$ is the nonempty subsets. (b) $X^\varnothing\cong\Delta^0$.
(c) $X^{\ne\varnothing}$ is connected, and $H$ restricts to a homotopy from the
identity of $X^{\ne\varnothing}$ to the constant map at the vertex $\{0\}\in B_1$.
(d) $\pi_0(X)\cong B_0=\{0,1\}$ via $\varepsilon$; the two classes are "UNSAT" and
"SAT".

*Proof.* (a) Every $B_\exists(r)$ preserves emptiness and non-emptiness. (b) clear.
(c) Restrict $H$; the edge $t_1(S)$ joins the vertex $\{0\}$ to $S$ (E1, E2). (d)
from (a) to (c). $\square$ [C: $\pi_0$ of the 1-skeleton computed]

**Corollary 7.6 [P] (homology).** On the augmented chain complex
$\mathbb Z[B_n]\to\mathbb Z[B_{n-1}]\to\dots\to\mathbb Z[B_0]$ with
$\partial=\sum_{i=1}^n(-1)^{i-1}d_i$, the maps $t$ form a contracting homotopy:
$\partial t+t\partial=\mathrm{id}$ (with $\partial=0$ on $\mathbb Z[B_0]$). So the
augmented complex is acyclic, and $H_0(X;\mathbb Z)\cong\mathbb Z^2$,
$H_k(X;\mathbb Z)=0$ for $k>0$.

*Proof.* By E1 and E2,
$\partial t=d_1t+\sum_{i\ge 1}(-1)^{i}d_{i+1}t=\mathrm{id}-\sum_{i\ge1}(-1)^{i-1}t\,d_i=\mathrm{id}-t\partial$.
$\square$ [C, $n\le 3$]

**Remark 7.7 [K, not read] (realization).** R19.9 says the realization of $B$ has two
contractible components. This follows from 7.4 and 7.5 given the standard fact that
geometric realization takes $\Delta^1\times X$ to $|\Delta^1|\times|X|$ (in compactly
generated spaces), so that a simplicial homotopy realizes to a homotopy. That fact
was not read in a source in this run. mathlib states the general form for any
augmented simplicial object with an extra degeneracy (`ExtraDegeneracy.homotopy`:
the augmentation followed by the section is homotopic to the identity; statement read
in the docstring, line 41 to 43, proof not read). The module docstring attributes the
definition to Goerss and Jardine, *Simplicial Homotopy Theory*, p. 190 (not read).

**Remark 7.8 [P] (no order is used).** The formula for $H$ makes sense for any
$\alpha\colon X\to\{0,1\}$ on any finite set $X$ of variables, and for
$u\colon X\to Y\sqcup\{0\}$ in place of $\mathbf K$. The same proof shows: the
symmetric version of $B$ (a presheaf on $\mathbf{Fin}$) contracts onto
$\{\varnothing\}\sqcup\{\{0^X\}\}$ by a homotopy natural in all functions of contexts,
in particular all bijections. What the contraction needs is the constant $0$, that is
a chosen point of $\mathbf 2$. The point $0^X$ is fixed by every bijection of $X$.

### Relation to the no-selector lemma (STATE E6)

Let $E(X)=\{(S,a):a\in S\subseteq\mathbf 2^X\}$, the pointed solution sets, with
$E_\exists(u)(S,a)=(B_\exists(u)S,\,u^\sharp a)$, and $\pi\colon E\to B^{\ne\varnothing}$
the projection. A selector is a function $s$ with $\pi\circ s=\mathrm{id}$.

**Proposition 7.9 [P].**

1. $E$ is a presheaf on $\mathbf K$ (and on $\mathbf{Fin}$, $\mathbf{Sub}_0$), and
   $E([0])$ is one point. By the proof of 7.4, $E$ contracts onto one point. So $\pi$
   is a map between simplicial sets each of whose components contracts by a
   simplicial homotopy.
2. (STATE E6, re-proved.) There is no selector natural under all bijections of
   contexts: for $S=\mathrm{Sat}(x\oplus y)=\{01,10\}$ the swap fixes $S$, so it must
   fix $s(S)$, and it fixes neither solution.
3. (Round 20, 3.3, the monodromy lemma.) There is no selector, defined on $B_1$ and
   $B_2$, with $s(d_iS)=d_i\,s(S)$ for $i=1,2$: for $S=\{01,10\}$, $d_1S=d_2S=\{0,1\}$;
   if $s(S)=01$ then $s\{0,1\}$ must be both $1$ and $0$; likewise for $10$. [C:
   both choices of $s\{0,1\}$ fail]
4. $\pi$ is not a Kan fibration (uses the standard fact that fibres of a Kan
   fibration over two vertices in one component are homotopy equivalent; [K], not
   read in this run). Its fibre over the vertex $\{0\}$ is $\Delta^0$
   (the only simplices over the degeneracies of $\{0\}$ are $(\{0^n\},0^n)$); its fibre
   over $\{0,1\}$ is two points (the degeneracies of $\{0,1\}$ are $\{0^n,1^n\}$);
   both vertices lie in the connected $X^{\ne\varnothing}$.

*Proof.* 1: the definition of $E_\exists$ is functorial since $u\mapsto u^\sharp$ is;
the formula for $H$ with $(S,a)\mapsto(\{b^\alpha:b\in S\},a^\alpha)$ is a homotopy
by the same computation. 2 and 3: as stated. 4: fibres of a Kan fibration over two
vertices of one component are homotopy equivalent; a point and two points are not.
$\square$

**What this says.** The extra degeneracy makes every component of $B$ and of $E$
contractible, by homotopies natural in every map of contexts, the bijections included
(7.8). Yet no selector is natural under bijections (E6) or under faces (monodromy). So
the obstruction to natural selection is not homotopy-invariant: at the level of
homotopy types (through Remark 7.7, not verified), $\pi$ is a map between
contractible pieces and has a section up to homotopy, while it has no strict natural
section. This is the precise form of R19's
"no obstruction theory is available at this level", and it agrees with E6's verdict
that the no-selector lemma excludes the object and bounds nothing.

Round 20, 3.3 says "over this loop the solutions form the connected double cover. So
the bundle of solutions over the satisfiable component has no section". Corrected
reading: over the 1-dimensional subcomplex generated by the loop $S=\{01,10\}$, $E$
is a connected double cover, and this has no section. But the loop is null-homotopic
in the contractible $X^{\ne\varnothing}$ (7.5), and $\pi$ is not a covering or a Kan
fibration over the satisfiable component (7.9.4). The non-existence of a section is a
strict, combinatorial fact, not a monodromy in the homotopy-theoretic sense.

---

## 8. The cubical structure is contractible (R19.10)

**Proposition 8.1 [P].** As a presheaf on $\square$, $B^*\cong\mathrm{cosk}_0(\mathbf 2)$,
where $\mathrm{cosk}_0(A)_n=A^{\square(\mathbf 2^0,\mathbf 2^n)}$ is the right adjoint
of evaluation at the $0$-cube.

*Proof.* Right adjoint: by Yoneda, a right adjoint $R$ of $K\mapsto K_0$ must have
$R(A)_n\cong\mathrm{Hom}(\square(-,\mathbf 2^n),R(A))\cong\mathbf{Set}(\square(\mathbf 2^0,\mathbf 2^n),A)$,
and this formula defines one. A cube map $\mathbf 2^0\to\mathbf 2^n$ has only constant
coordinates, so $\square(\mathbf 2^0,\mathbf 2^n)=\mathbf 2^n$ and
$\mathrm{cosk}_0(\mathbf 2)_n=\mathbf 2^{\mathbf 2^n}\cong B_n$ via characteristic
functions. A cube map $g$ acts by precomposition $\chi\mapsto\chi\circ g$, which is
inverse image. $\square$ [C]

**Proposition 8.2 [P].** (a) $B^*\to 1$ has the right lifting property against every
monomorphism of presheaves on $\square$. (b) For the interval $I=\square(-,\mathbf 2^1)$
there is a unique map $h\colon B^*\times I\to B^*$ with $h(-,0)=\mathrm{id}$ on
vertices and $h(-,1)$ constant at the vertex $0$, and it is a homotopy from
$\mathrm{id}$ to the constant map.

*Proof.* Maps $K\to\mathrm{cosk}_0(\mathbf 2)$ correspond to functions
$K_0\to\mathbf 2$. (a) A mono $K\hookrightarrow L$ is injective on $K_0\to L_0$, and a
function $K_0\to\mathbf 2$ extends to $L_0$ since $\mathbf 2\ne\varnothing$. (b)
$(B^*\times I)_0=\mathbf 2\times\{0,1\}$; prescribe the function there. A map into
$\mathrm{cosk}_0$ is determined by vertices, so $h(-,0)=\mathrm{id}$ and $h(-,1)$ is
constant as maps of presheaves. $\square$

"Contractible" in R19.10 is read here as (a) and (b). Whether (a) makes $B^*\to 1$ a
trivial fibration in a named model structure on presheaves on this $\square$
(cartesian cubes with both endpoints) was not checked: it is so in any model
structure whose cofibrations are the monomorphisms.

---

## 9. Where the content is (R19.11 to 13)

**Proposition 9.1 [P] (R19.11).** $\mathrm{SAT}(\varphi\vee\psi)=\mathrm{SAT}\varphi\vee\mathrm{SAT}\psi$;
$\mathrm{SAT}(x\wedge\neg x)=0\ne 1=\mathrm{SAT}(x)\wedge\mathrm{SAT}(\neg x)$. If
$\psi$ does not contain $x_i$ then $\exists x_i(\varphi\wedge\psi)\equiv\exists x_i\varphi\wedge\psi$
(Frobenius 4.4 with $g=p_i$: since $x_i$ does not occur in $\psi$,
$\mathrm{Sat}_n\psi=p_i^{-1}\mathrm{Sat}_{n-1}\psi'$, where $\psi'$ is $\psi$ read over
the remaining variables). If $\varphi,\psi$
share no variable then $\mathrm{SAT}(\varphi\wedge\psi)=\mathrm{SAT}\varphi\wedge\mathrm{SAT}\psi$.

*Proof.* $\varepsilon$ preserves unions (5.3) and $\mathrm{Sat}$ is a homomorphism
(3.4). The last claim: $\mathrm{Sat}(\varphi\wedge\psi)$ is a product of the two
solution sets in the two disjoint groups of variables (times $\mathbf 2$ for unused
variables), nonempty iff both are. $\square$

**Proposition 9.2 [D] (R19.12, corrected).** Call a family $\Gamma$ of relations
$R\subseteq\mathbf 2^n$ ($n\ge0$) a co-clone if it contains the equality relation and
is closed under: (i) $B^*(\sigma)$ for every constant-free substitution $\sigma$
(permutation, identification $R(x,x,y)$, and **adding dummy variables**), (ii)
$\cap$ of relations of the same arity, (iii) $\exists x_i$. (This is closure under
primitive positive definitions; that equivalence is standard and not proved here.)

- *Correction.* The record lists "closed under $\cap$, $\exists$ and the renaming and
  identification of variables, and containing equality". If renaming and
  identification are read as direct images (simplicial degeneracies and
  permutations), the list is too weak: $\Gamma=\{\mathrm{Eq}_n:n\ge1\}\cup\{\{()\}\}$
  with $\mathrm{Eq}_n=\{0^n,1^n\}$ contains equality and is closed under these
  operations, but not under adding a dummy variable ($\mathbf 2^2=p^{-1}\mathrm{Eq}_1\notin\Gamma$).
  [P; C for arities $\le 4$] With (i) as above, products $R\times R'$ are
  $p^{-1}R\cap p'^{-1}R'$, and the list is the usual one.
- [K, not read] Co-clones correspond to clones of polymorphisms: Geiger 1968,
  DOI 10.2140/pjm.1968.27.95 (resolved, title "Closed systems of functions and
  predicates"; not read); Bodnarchuk and others 1969 (no identifier resolved; not
  read).
- [K, not read] Schaefer 1978, DOI 10.1145/800133.804350 (resolved in
  `checks/project_citation_check.json`; not read), in the polymorphism form of
  Jeavons, Cohen, Gyssens 1997, DOI 10.1145/263867.263489 (resolved, title
  "Closure properties of constraints"; not read): for a finite Boolean constraint
  language, CSP is in P if its polymorphisms contain a constant, $\wedge$, $\vee$,
  majority or $x\oplus y\oplus z$, and NP-complete otherwise. The gap: none of these
  was read. Issue S-02 covers it.

**Proposition 9.3 (R19.13).** (a) [K, not read] P = NP iff $\sigma$ (Proposition 6.1,
all $n$) is computable in time polynomial in $|\varphi|$. This is the NP-completeness
of satisfiability of Boolean formulas (Cook 1971, DOI 10.1145/800157.805047,
resolved, title "The complexity of theorem-proving procedures"; not read). (b) [P]
Size is a filtration $F^{\le s}$ of $F$ by sub-cubical sets (2.3b); the syntactic
faces do not respect it (6.2.2).

R19 "Open" (homotopy content of refinements: $B$ filtered by size; the solution
complex of one formula, Gopalan, Kolaitis, Maneva, Papadimitriou 2009) is not
addressed. The size filtration lives on $F$, not on $B$, and the extra degeneracy
and the contraction of Section 7 were defined on $B$ only. Whether they lift to
$F^{\le s}$ was not examined.

---

## 10. Differences from the record, and claims not proved

**Differences.**

1. Indexing: the record's $B_n$ is simplicial degree $n-1$ (indexing warning at the
   top).
2. R19.2: the proviso "endpoints as constants" is needed for $F$ too (2.4).
3. R19.3: $B_\exists$ extends from $\Delta_+$ to $\mathbf{Fin}$, $\mathbf{Sub}$ and
   $\mathbf K$; the record states only $\Delta_+$ (3.3, 7.1).
4. R19.6: "Lawvere's hyperdoctrine" is replaced by the explicit list (i) to (v);
   $\square$ lacks general pullbacks, so Beck–Chevalley is stated for product squares
   and for squares that are pullbacks in $\mathbf{Set}$ (Section 4).
5. R19.7: the quantifier over $i$ was implicit. Both readings (one fixed $i_n$, or all
   $i$) give the same unique family (6.1).
6. R19.8: the identities modulo AC hold for faces only; no syntactic degeneracies are
   defined (6.2).
7. R19.9: "retracts by deformation onto $B_0$" is made precise as a strong
   deformation retraction, by one explicit simplicial homotopy, onto the subcomplex
   $\{\varnothing\}\sqcup\{\{0^n\}\}\cong c(B_0)$ (7.4). The proof does not use the
   general fact about extra degeneracies; it uses the extension to $\mathbf K$. The
   contraction uses the constant $0$ and not the order (7.8).
8. R19.10: "contractible" is made precise as 8.2; "0-coskeleton" is proved (8.1).
9. R19.12: the closure conditions for a co-clone must include adding dummy variables
   (inverse image along projections); counterexample in 9.2.
10. Round 20, 3.3: the "bundle of solutions" over the satisfiable component is not a
    covering or a Kan fibration, and the loop $\{01,10\}$ is null-homotopic; the
    monodromy lemma is a strict, not a homotopical, obstruction (7.9).
11. Project plan, table "The choice of contexts": "natural selector: the least
    solution" for finite linear orders. By the monodromy lemma no selector commutes
    with all faces of $\Delta_+$; the least solution commutes with deleting the last
    variable and not the first ($\{01,10\}$ again). So the plan's claim holds only for
    naturality under isomorphisms of ordered contexts, which are identities. The chair
    may want the plan's wording fixed.

**Claims of the record not proved here.**

- DPLL refutations are tree-like resolution (R19.8; Remark 6.4).
- The Galois correspondence of co-clones and clones, and Schaefer's theorem in
  polymorphism form (R19.12; 9.2). Known theorems, not read.
- P = NP iff $\sigma\in$ P (R19.13a; Cook–Levin, not read).
- Realization: two contractible components as spaces (R19.9; Remark 7.7) rests on a
  standard fact not read here. The simplicial statements 7.4 to 7.6 are proved.
- That (i) to (v) of Section 4 is Lawvere's definition (terminology, not read).
- That co-clones in the sense of 9.2 are exactly the pp-closed families (standard).
- The "Open" items of R19.

---

## 11. For L-04: definitions in a formalizable shape

Suggested, not checked against a build. Names of mathlib declarations are from the
fetched file (Section 7) or from memory where marked.

- `Assign n := Fin n → Bool`; `B n := Set (Assign n)`.
- Cube maps: `Fin n → Option (Fin m) ⊕ Bool` or `Fin n → Fin m ⊕ Bool`; action on
  assignments `sharp`; `Bstar g := Set.preimage (sharp g)`.
- Simplicial: for `r : Fin m →o Fin n`, `Bex r : B n → B m := Set.image (· ∘ r)`. The
  augmented simplicial set: `SimplicialObject.Augmented (Type)` with `left` at
  `⦋k⦌` equal to `B (k+1)` and `right = B 0`. mathlib's `SimplexCategory` is
  non-augmented, with `⦋k⦌` of $k+1$ elements (memory; check).
- Adjoint triple: `Set.image f ⊣ Set.preimage f` as a `GaloisConnection`
  (`Set.image_subset_iff`, memory) and `Set.preimage f ⊣ Set.kernImage f`
  (memory; check the name).
- Extra degeneracy: the six fields as in Section 7, with `s' = t 0`, `s n = t (n+1)`,
  `t n S = Set.image (Fin.cons false) S` (memory for `Fin.cons`).
- Contraction: `ExtraDegeneracy.homotopy` gives the general homotopy; Proposition 7.4
  gives the explicit one.
- No-selector: Proposition 7.9.2 and 7.9.3 are finite statements about
  `Set (Fin 2 → Bool)`; both are decidable and small.

## 12. Checks

`checks/S-01_identities_check.py`, log `checks/S-01_identities_check.log`. Pure Python,
fixed seed, about one second. It covers: S1 to S5 for $B_\exists$ and $B_\forall$ on all
$S\in B_n$, $n\le3$; functoriality on all monotone maps up to level 3; augmentation,
TAUT, complement; the Galois connections, units, counits and Frobenius for all cube
maps with $m,n\le2$; Shannon; Beck–Chevalley on sampled pullbacks; E1 to E4; the
homotopy $H$; the chain contraction; $\pi_0$; the monodromy lemma; the E6 example;
naturality of $\mathrm{Sat}$; Proposition 6.1 under three choice rules; Proposition
6.2; Davis–Putnam; the co-clone counterexample; the coskeleton description.
