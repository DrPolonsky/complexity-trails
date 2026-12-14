# K-22 (proposed number). The state-sum separations in the repository `openai/math`, and what idempotence does to them

Draft scout note of 13 Dec 2026. Written by the analysis session at the owner's request;
the owner adds it by hand. It is not a run of the team and nothing in it is audited.
Sections 0 and 1 report sources and say how far each was read. Sections 2 to 6 are the
writer's own derivations and readings: they are seeds N41 to N46, claims to check, each
with a status in the vocabulary of `CLAUDE.md`. Section 7 proposes board rows. No result
of the source was verified. No proof of its price theorem was read. Three Lean files were
read as text; nothing was built. `WP-K1.md` and `WP-K1-ADD1.md` are cited nowhere as
sources.

> **Taken in by the chair, 13 Dec 2026.** This paragraph is the chair's; everything
> else in the file is the analysis session's text, unchanged. The owner put the file
> and its script into the repository root on 13 Dec at 20:08 EST. The chair moved them
> here and to `checks/K-25_idempotence_check.py` (commit `3025791`, both unchanged).
> The proposed numbers were free and are taken as proposed. Seeds N41 to N46 are
> sections 1 to 6 below; they are copied word for word into `e2/STATE.md`, with the
> notation paragraph. Issues K-22 to K-26 and Z-27 are section 7 below; they are in
> "Follow-up issues" of `e2/BOARD.md`. This file stays a draft and a seed. It is not the
> sheet of issue K-22: that sheet is `notes/k/K-22-state-sum-separations.md`, written
> by a scout and then audited. The script was changed in one point (its two output
> files are written beside it). The chair ran it once on 13 Dec (Python 3.13.18, numpy
> 2.5.5, 3.1 s): all assertions passed, and the log
> `checks/K-25_idempotence_check.log` agrees with the table of section 9 in every
> cell. That is a rerun by the chair, not an audit.

**Notation.** $G=(V,E)$ is a finite loopless multigraph, $d=|V|$, $e=|E|$, $E(v)$ the
edges at $v$. $q\ge2$ is the number of states per edge and $w=\log q$ (base two). The
table at $v$ has one variable $X_{v,\alpha}$ for each $\alpha\in[q]^{E(v)}$. These
$N_v=q^{\deg(v)}$ variables are the *slot* of $v$. The *state sum* is
$$Z_{G,q}=\sum_{a\in[q]^{E}}\ \prod_{v\in V}X_{v,a|_{E(v)}} .$$
For a path it is iterated matrix multiplication. $K$ is a field, $R=K[X]$ the polynomial
ring, $B=K[X]/(x^2-x:\ x\in X)$ the Boolean ring over $K$ (the $K$-valued functions on
$\{0,1\}^X$). The *slot tensor* $A(f)\in\bigotimes_vK^{N_v}$ of $f\in R$ is the array of
coefficients of the monomials with exactly one variable from each slot, each to the first
power. $A(Z_{G,q})$ is the *graph tensor*: $1$ at the index tuples that agree on every
edge, $0$ elsewhere. $W\subseteq\{0,1\}^X$ is the set of inputs with at most one $1$ in
each slot, $W_1\subseteq W$ those with exactly one. "The source" is the first row of the
table below.

## 0. Identification and versions

Registries queried on 13 Dec 2026: Crossref (bibliographic search, then the record of the
DOI) and the arXiv listing. Title, first author and year compared in each case. "Pointer"
means: not opened in this work; listed for a scout.

| Source | Identifier | Registry record | Versions found | Version read; depth |
| --- | --- | --- | --- | --- |
| "Paths, trees and grids separate Valiant's hierarchy", dated 24 Nov 2026 | `github.com/openai/math`, folder `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/`, commit `0a7d702` of 12 Dec 2026 | none known to me; no search for a DOI or an arXiv number was made | one commit read; the history of the folder was not inspected | TeX sources `build/`: `intro`, `models`, `cuts`, `grid`, `tree`, `path`, `coda` read in full, with the captions of the three figures. `paper.pdf` not opened. The README of the folder gives "OpenAI" as the author line and "November 24, 2026 edition"; the README of the repository describes the manuscripts as machine-produced research data |
| "Euclidean geometry in the asymptotic spectrum of tensors", same date | same repository, folder `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/`, same commit | as above | as above | README, `main.tex`, `intro.tex` read earlier (Round 34 of the analysis record). The proof sections were **not opened**. Below, its theorem is used only as the first paper quotes it (`cuts.tex`, Theorem "Euclidean pricing") |
| Lean development in the same repository: `lean/docs/379.md`, `lean/OAI/Hierarchy/Strict.lean`, `lean/ComparatorChallenges/ArithmeticHierarchy.lean` and `.json` | same commit; toolchain file says Lean `v4.34.1` | | | The three files read in full (text). The scope note says: the three strict inclusions are proved for the exact classes over every field, with state sums on paths, binary trees and grids; for the grid family polynomial-size degree-component border circuits are ruled out; the bound $n^{\Omega((\log n)^{1/12})}$ is not formalized. The challenge file (216 lines, imports Mathlib only) defines the four classes and states `strict_inclusions (F) : VF F ⊂ VBP F ∧ VBP F ⊂ VP F ∧ VP F ⊂ VNP F`; the `.json` names the solution module and permits the axioms `propext`, `Quot.sound`, `Classical.choice`. In its formula model the leaves are variables or constants. The directory `lean/OAI/Hierarchy` holds 9819 files and about 1.02 million lines; a text search there found no `sorry` and no `axiom` declaration. **Nothing was built or checked.** Which lemmas of section 1 have a Lean counterpart was **not determined** |
| Raz 2013, "Tensor-rank and lower bounds for arithmetic formulas", J. ACM 60 | doi:10.1145/2535928 | Crossref: same title, Raz, 2013. Matches | | pointer |
| Tavenas, Limaye, Srinivasan 2022, "Set-multilinear and non-commutative formula lower bounds for iterated matrix multiplication", STOC | doi:10.1145/3519935.3520044 | Crossref: same title and authors, 2022. Matches | | pointer; the source cites it for set-multilinear formulas |
| Raz 2009, "Multi-linear formulas for permanent and determinant are of super-polynomial size", J. ACM 56 | doi:10.1145/1502793.1502797 | Crossref: same title, Raz, 2009. Matches | | pointer |
| Snir 1980, "On the size complexity of monotone formulas", ICALP | doi:10.1007/3-540-10003-2_103 | Crossref: same title, Snir, 1980. Matches | | pointer; the source cites it for monotone formulas |
| Komarath, Pandey, Rahul, "Monotone arithmetic complexity of graph homomorphism polynomials", Algorithmica | doi:10.1007/s00453-023-01108-0 | Crossref: same title and authors, 2023. Matches | a conference version exists (not identified) | pointer |
| Valiant, Skyum, Berkowitz, Rackoff 1983, SIAM J. Comput. 12 | doi:10.1137/0212043 | Crossref: "Fast parallel computation of polynomials using few processors", 1983. Matches | | pointer |
| Grigoriev, Razborov 1998, "Exponential complexity lower bounds for depth 3 arithmetic circuits in algebras of functions over finite fields", FOCS | doi:10.1109/SFCS.1998.743456 | Crossref: same title, Grigoriev, Razborov; year empty in the record. Matches | a journal version exists (not identified) | pointer |
| Forbes, Kumar, Saptharishi 2016, "Functional lower bounds for arithmetic circuits and connections to boolean circuit complexity" | arXiv:1605.04207 | arXiv: same title and authors, v1 of 13 May 2016. Matches. Crossref search returned another paper | proceedings version not identified | pointer |
| Karchmer, Wigderson 1990, SIAM J. Discrete Math. 3 | doi:10.1137/0403021 | Crossref: "Monotone circuits for connectivity require super-logarithmic depth", 1990. Matches | as in sheet K-01 if that sheet exists | pointer |
| Jukna 2025, "Notes on Boolean read-$k$ and multilinear circuits", Discrete Appl. Math. | doi:10.1016/j.dam.2024.09.023 | Crossref: same title, Jukna, 2025. Matches | | pointer |
| Ponnuswami, Venkateswaran 2004, "Monotone multilinear Boolean circuits for bipartite perfect matching require exponential size", FSTTCS | doi:10.1007/978-3-540-30538-5_38 | Crossref: same title and authors, 2004. Matches | | pointer |
| Strassen 1988, "The asymptotic spectrum of tensors", J. reine angew. Math. 384 | doi:10.1515/crll.1988.384.102 | Crossref: same title, 1988; author field empty in the record | | pointer |
| Hrubeš, Yehudayoff, "On isoperimetric profiles and computational complexity" (the source cites its Proposition 13) | none confirmed | Crossref search returned another paper; arXiv title search returned none | | pointer; **to locate** |
| Sengupta, Venkateswaran, on multilinear Boolean circuits (title from memory: "Multilinearity can be exponentially restrictive") | none confirmed | Crossref search returned another paper of the same authors | | pointer; **to locate** |

## 1. N41. What the source states

**Status.** Sourced; full text of the TeX files named above. Restated in my words. Nothing
checked. The source is not refereed.

1. *Models* (`models.tex`). Formal commutative polynomials over a field $F$. Circuits use
   binary $+,-,\times$; size counts operation gates; a formula is a tree; every leaf may
   carry an arbitrary affine form at no cost. Branching programs: size counts vertices and
   edges. Intermediate degrees are unbounded.
2. *Degree-component border size.* The target is homogeneous of degree $D$. It has
   border size at most $s$ if its coefficient vector lies in the Zariski closure, over
   $K=\overline F$, of the degree-$D$ components of the outputs of computations of size at
   most $s$.
3. *Projection lemma.* If an affine substitution takes a homogeneous $f$ of degree $D$ to
   a homogeneous $g$, the border size of $g$ is $O((s+1)(D+1)^2)$ for circuits and
   $O((s+1)^2)$ for formulas and branching programs. The proof extracts homogeneous
   components (convolution at product gates; interpolation in a scaling parameter).
4. *The price theorem as quoted* (`cuts.tex`, from the companion paper). Indices of a
   tensor are assigned to sites in a Euclidean space. There is a price $H(T)$ with:
   (i) tensor products add prices, and one linear map applied at each site does not
   increase the price; (ii) a $q$-valued label shared among the sites $S$ costs
   $\delta(S)\log q$, where $\delta(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle$
   for a standard Gaussian $g$, and $\delta(\{x,y\})=\|x-y\|$; (iii) for $L$ tensors of
   one format at the same sites, $H(T_1+\dots+T_L)\le\max_iH(T_i)+\delta(S)\log L$;
   (iv) the sets $\{H\le a\}$ are Zariski closed. For $S$ in the unit ball
   $\delta(S)=O(\sqrt{\log(2|S|)})$.
5. *Terminals.* Each edge gets its own axis in $\mathbb R^e$; its two end indices sit at
   the opposite unit vectors. The graph tensor has price $2ew$ there. With $a_C$ the sum
   of the terminal vectors of the slots in $C$, $\|a_C\|^2=|\partial C|$.
6. *Lemma "One cut per summand".* Let $2\le d\le w^{1/3}$, $1\le e\le2d$, $1\le b\le e$.
   If the graph tensor lies in the Zariski closure of sums of at most $2^d$ tensors, each
   of matrix rank at most $R$ across some bipartition of the slots with at least $b$
   crossing edges (the bipartition may differ from summand to summand), then
   $\log R\ge\tfrac12w\sqrt b$ for all large $w$.
7. *Lemma "Balanced slot sets"* (`grid.tex`). For a circuit of size $s$ on $d\ge2$ slots,
   $A(f)=\sum_UT_U$ over $U\subseteq V$ with $d/3<|U|\le2d/3$, and the rank of $T_U$
   across $(U\mid V\setminus U)$ is at most $C(s+1)(d+1)^2$. The proof peels the
   degree-$d$ component into products $Q_vP_v$ with $d/3<\deg P_v\le2d/3$.
8. *Grid theorem.* For the $r\times r$ grid with $r^2\le w^{1/3}$: border circuit size at
   least $q^{\Omega(\sqrt r)}$. For the $n\times n$ grid with $q=n$:
   $n^{\Omega((\log n)^{1/12})}$.
9. *Lemma "Prefixes of prescribed size"* (`tree.tex`). For a branching program of size $s$
   and $1\le k<d$: $A(f)=\sum_{|U|=k}T_U$ with rank at most $s$ across $(U\mid V\setminus U)$.
10. *Binary-tree theorem.* Complete binary tree with $h$ levels, $2^h-1\le w^{1/3}$:
    border branching-program size at least $q^{\Omega(\sqrt h)}$. For the family in
    $\mathsf{VP}$: $n^{\Omega(\sqrt{\log\log n})}$.
11. *Lemma "Coefficient extraction at the product gates"* (`path.tex`). For a binary
    formula of depth $h$, $A(f)$ is a sum of at most $4^dd!(h+1)^{d-1}$ tensors. Each is
    the image, under one linear map per slot, of $\bigotimes_s\Delta_{B_s}(2^{\ell_s})$:
    $s$ runs over the inner nodes of a binary tree whose leaves are the slots, $B_s$ is
    the set of leaves under $s$, $\Delta_B(2^\ell)$ shares one $\ell$-bit label among the
    slots of $B$, and $\sum_{s:\,v\in B_s}\ell_s\le h$ for every slot $v$.
12. *Lemma "Placement of the leaves".* For every such tree on the slots of a connected
    $G$ there are $z_v$ with $\|z_v\|\le1$, $\sum_v\langle a_v,z_v\rangle\ge c_0\log d$ and
    $\delta(\{z_v:v\in B_s\})\le C_0|B_s|/d$ for every node $s$.
13. *Theorem "Short trees".* For every tree $G$ with $2\le d\le w^{1/3}$: border formula
    size at least $q^{c\log d}$; if the closure is taken over binary circuits of depth
    $h$, then $h\ge c'w\log d$. For the path with $q=n$: $n^{\Omega(\log\log n)}$; the
    same for the determinant of order $n$.
14. *Classification* (`coda.tex`). $Z_{G,q}$ has size polynomial in $d+q$ on a class of
    graphs if and only if: component order and maximum degree are bounded (formulas);
    cutwidth is bounded (branching programs); treewidth and maximum degree are bounded
    (circuits). *Degree obstruction:* the flattening of the slot tensor across
    (slot $v$ $\mid$ the rest) has rank at most the number of affine inputs, because in
    the part linear in slot $v$ each product takes its slot-$v$ term from one factor.
15. *Earlier work named by the source:* monotone formulas for iterated matrix
    multiplication (Snir); set-multilinear formulas (Tavenas, Limaye, Srinivasan);
    multilinear formulas (Raz); monotone branching programs against monotone circuits on a
    tree polynomial (Hrubeš, Yehudayoff); monotone complexity of homomorphism polynomials
    (Komarath, Pandey, Rahul). The source says of its own models: "All polynomials are
    formal and commutative."

**Scout's remark on scale.** The graphs in items 6 to 13 are small against the alphabet:
$d\le(\log q)^{1/3}$. The natural families are reached by projection. In the number $N$ of
variables the formula bound of item 13 reads $N^{\Omega(\log\log N)}$.

## 2. N42. The ring theory under the argument

**Status.** Derived; a reading of section 1. The places are in the source; the summary is
mine.

The argument uses $R=K[X]$ only through five properties. After them it is multilinear
algebra of tensors over $K$.

1. *Grading by degree.* Truncation $R\to R/\mathfrak m^{D+1}$ is a ring map
   ($\mathfrak m$ the ideal of the variables), so the degree-$D$ component of an output
   depends only on the components of degree at most $D$ at the gates. The scaling
   $X\mapsto tX$ acts on $R$. Used in items 2, 3, 7.
2. *Grading by slots.* $R=\bigotimes_vK[X_v]$ is graded by $\mathbb N^V$. The slot tensor
   is the component of multidegree $(1,\dots,1)$, and that component is
   $\bigotimes_vM_v$, with $M_v$ the span of the variables of slot $v$. Equivalently
   $A(f)$ is the mixed first derivative
   $\partial^df/\partial X_{1,i_1}\cdots\partial X_{d,i_d}$ at the origin.
3. *Product rule.* In $\mathbb N^V$ the vector $(1,\dots,1)$ splits only as
   $1_U+1_{V\setminus U}$. Hence
   $$A(PQ)=\sum_{U\subseteq V}A_U(P)\otimes A_{V\setminus U}(Q),$$
   with $A_U$ the coefficients of the monomials that take one variable from each slot of
   $U$ and nothing else. Each term has rank one across $(U\mid V\setminus U)$. If $P$ is
   homogeneous, only $|U|=\deg P$ occurs. This is the Leibniz rule for the derivative of
   item 2. Used in item 7 ("the variables contributed by $P_v$ occupy some set $U$ of
   size $\deg P_v$"), item 9 (the selected variables along a path give a permutation of
   the slots) and item 11 (at a product between two splits all variables come from one
   child; the other child gives its constant term).
4. *Freeness.* Substitutions of variables extend to ring maps. Used for all projections
   (items 3, 8, 10, 13, 14).
5. *Infinite field and closure.* Used for interpolation and for the border statements.

**Quotient form.** $A$ factors through $R/I$, where $I$ is generated by all products of
two variables of one slot, squares included:
$$R/I=\bigotimes_v\,(K\oplus M_v),\qquad M_v\cdot M_v=0 .$$
This is a local ring with nilpotent maximal ideal. Each factor is the ring of the
first-order neighbourhood of the origin in the affine space of slot $v$. For a single
variable the factor is the ring of dual numbers $K[\varepsilon]/(\varepsilon^2)$. The
whole lower-bound argument takes place in $R/I$.

## 3. N43. The product rule under idempotence

**Status.** Derived. Claim 4 computed (check F, section 9).

1. $B$ is filtered by degree but not graded: $(x^2-x)$ is not homogeneous. The associated
   graded ring is $K[X]/(x^2:x\in X)$. In the family $x^2=tx$ the fibre at $t\ne0$ is $B$
   and the fibre at $t=0$ is the ring with $x^2=0$.
2. Let $J\subseteq B$ be generated by the products of two *different* variables of one
   slot. Then $B/J=K^W=\bigotimes_vK^{W_v}$ with $W_v=\{0\}\cup\{e_i:i\in X_v\}$. Each
   factor is a product of $N_v+1$ copies of $K$, with $e_ie_j=\delta_{ij}e_i$. It is
   reduced; its spectrum is $N_v+1$ points. As $t\to0$ in the family of claim 1 the points
   $0,te_1,\dots,te_{N_v}$ collide and the limit is the first-order neighbourhood of
   section 2.
3. The slot tensor of $f\in B$ (coefficients of the slot monomials in the multilinear
   representative) is the top mixed *difference* at the origin:
   $$A^B(f)(i_1,\dots,i_d)=\sum_{\beta\subseteq V}(-1)^{d-|\beta|}f(e_{i_\beta}),$$
   where $e_{i_\beta}$ has the one variable $X_{v,i_v}$ on in each slot $v\in\beta$ and
   nothing else. It depends only on $f|_W$.
4. $B/J$ is graded by the monoid $(2^V,\cup)$, and for the components by support
   $$(PQ)_\alpha=\sum_{\beta\cup\gamma=\alpha}P_\beta\star Q_\gamma,\qquad
   (P_\beta\star Q_\gamma)(i_\alpha)=P_\beta(i_\beta)\,Q_\gamma(i_\gamma).$$
   There are $3^{|\alpha|}$ terms. On the overlap $\beta\cap\gamma$ the product is
   entrywise. For one slot this is the rule of differences,
   $\Delta(PQ)=\Delta P\cdot Q+P\cdot\Delta Q+\Delta P\cdot\Delta Q$. In the family
   $x^2=tx$ the third term carries a factor $t$.
5. A term with overlap $O=\beta\cap\gamma$ has rank at most
   $\prod_{v\in O}N_v=q^{\deg(O)}$ across $(\beta\mid V\setminus\beta)$, where
   $\deg(O)=\sum_{v\in O}\deg(v)$; random data attain it (check G).
6. *Formal bounds are implied by Boolean border bounds, not conversely.* Let a
   computation of size $s$ have formal output $\Phi$. Rescale its leaves:
   $\Phi_t=\Phi(tX)$. Then $t^{-d}A^B(\Phi_t)\to A(\Phi)$ as $t\to0$. So the formal slot
   tensors of size $s$ lie in the closure of the Boolean slot tensors of size $s$ ($K$
   infinite). The converse inclusion fails by section 4.

## 4. N44. The witnesses collapse in a Boolean ring

**Status.** Derived. Claims 1, 2, 4, 7, 9 computed on small cases (checks A to E).

Define the *marginals* and the product of edge checks
$$R^{v,e}_c=\sum_{\alpha\in[q]^{E(v)}:\ \alpha(e)=c}X_{v,\alpha},\qquad
g_{G,q}=\prod_{e=\{u,v\}\in E}\ \sum_{c\in[q]}R^{u,e}_c\,R^{v,e}_c .$$

1. *In $R$.* $g_{G,q}$ is homogeneous of degree $2e$ and of degree $\deg(v)$ in slot $v$.
   If some vertex has degree at least 2, then $A(g_{G,q})=0$. The coefficient of
   $\prod_vX_{v,\alpha_v}^{\deg(v)}$ in $g_{G,q}$ is the entry of the graph tensor at
   $(\alpha_v)_v$. (Expand; a monomial with a single variable in slot $v$ must take the
   same $X_{v,\alpha}$ from all $\deg(v)$ marginals of $v$, which forces
   $\alpha=a|_{E(v)}$.)
2. *In $B$.* $g_{G,q}\equiv Z_{G,q}\pmod J$. So $g_{G,q}=Z_{G,q}$ on $W$, and
   $A^B(g_{G,q})=A(Z_{G,q})$: the Boolean slot tensor of $g_{G,q}$ is the graph tensor.
3. *Size.* $e(q-1)$ additions, $eq+e-1$ multiplications, $2eq$ leaves that are marginals;
   depth $\lceil\log q\rceil+\lceil\log e\rceil+1$.
4. *Bit form.* For $q=2^w$ let $B^{v,e}_{t}$ (resp. $\bar B^{v,e}_{t}$) be the sum of the
   $X_{v,\alpha}$ whose label on $e$ has bit $t$ equal to 1 (resp. 0), and
   $g'_{G,q}=\prod_{e=\{u,v\}}\prod_{t<w}\bigl(B^{u,e}_tB^{v,e}_t+\bar B^{u,e}_t\bar B^{v,e}_t\bigr)$.
   Then $g'_{G,q}=Z_{G,q}$ on $W$, with $ew$ additions.
5. *Consequence.* The lower bounds of N41, items 8, 10 and 13, are statements about every
   computation whose slot tensor is the graph tensor. Read in $B$ (slot tensor $A^B$),
   those statements are false: size $O(eq)$, and $O(e\log q)$ in the bit form, suffices
   for every graph, against $q^{c\log d}$, $q^{\Omega(\sqrt h)}$, $q^{\Omega(\sqrt r)}$.
   The price of the witness is the same in both rings, $2ew$. What fails is the
   decomposition of a small computation into terms of low rank across *slot*
   bipartitions.
6. *Three wordings of the mechanism.*
   (a) *Vertex splitting.* In $R$ a variable $X_{v,\alpha}$ is one token that carries the
   labels of all edges at $v$. With $x=x\cdot x$ the token is copied, one copy per edge,
   and each copy is read through a marginal. A graph with all vertices split is a perfect
   matching of half-edges; its state sum is a product of $e$ dot products.
   (b) *Rank-one tables.* On $W_1$ every table is a single entry, a rank-one array. On
   rank-one matrices iterated multiplication is a product of dot products.
   (c) *Derivative against difference.* $g_{G,q}$ vanishes to order $\deg(v)$ along slot
   $v$ at the origin, so its mixed first derivative is $0$; its mixed difference is the
   graph tensor.
7. *On the whole cube* $g_{G,q}\ne Z_{G,q}$ (table in section 9). The Boolean function
   $Z_{G,q}$ on $\{0,1\}^X$ is another object: its restriction to $W$ is easy, and the
   slot tensor does not see the rest.
8. *The degree obstruction of item 14 fails in $B$ as well:* the $\deg(v)\,q$ marginals of
   a slot generate its $q^{\deg(v)}$ table entries by multiplication on $W$.
9. *Re-reads on a path.* Cut a path of $d$ vertices at $\rho$ inner vertices
   ("junctions"). Multiply the formal state sums of the segments, each segment reading a
   junction through a marginal. The product agrees with $Z$ on $W$; its monomials with
   one variable per slot have exponent 2 exactly at the junctions. Formula size
   $(\rho+1)\,q^{O(\log(d/(\rho+1)))}$. Each re-read is worth one cut of the path.

## 5. N45. What survives

**Status.** Derived. Claim 4 partly computed (check H).

1. *Read-once computations.* Call a computation over $B$ *slot-read-once* if at every
   product gate the two factors, taken in $B/J$, have components only on disjoint sets of
   slots. Then the rule of N42, claim 3, holds at every gate, with supports in the place
   of degrees, and items 7, 9, 11 of N41 hold with the same proofs. So the bounds of
   items 8, 10, 13 hold for slot-read-once computations over every field, $\mathbb F_2$
   included. This is a set-multilinear statement; how much of it is in print is a
   question for K-23.
2. *Balanced covers.* For every circuit over $B$ with $s$ gates and inputs,
   $$A^B(f)=\sum_{\substack{d/3<|\beta|\le2d/3\\ O\subseteq\beta}}T_{\beta,O},\qquad
   \operatorname{rank}_{\beta\mid V\setminus\beta}(T_{\beta,O})\le s\,q^{\deg(O)} ,$$
   at most $3^d$ terms. (Peel as in item 7, with supports for degrees; the multiplier of
   a retained node $(v,\beta)$ has components on sets $\gamma\supseteq V\setminus\beta$;
   $O=\gamma\cap\beta$.) The terms with $O=\emptyset$ are those of the formal lemma.
3. *How much overlap the cut lemma tolerates.* If all terms with $\deg(O)>t$ vanish, item
   6 gives $\log s\ge w(\sqrt b/2-t)$, with $b$ the least boundary of a balanced set.
   (Item 6 is stated for $2^d$ summands; its proof, as I read it, allows $2^{O(d)}$.) So
   overlap is harmless up to total degree about $\sqrt b/2$: none on a path, about
   $\sqrt r/14$ vertices on an $r\times r$ grid.
4. *Linear scale.* For formulas over functions on $W_1$ whose leaves are functions of one
   slot: an entrywise product of rank-one tensors has rank one, so the tensor rank is at
   most $2^{\#\text{additions}}$. Hence
   $\#\text{additions}\ge\log\operatorname{rank}\ge w\cdot\operatorname{maxcut}(G)$. For
   bipartite $G$ and $q=2^w$ this is $ew$, and $g'_{G,q}$ attains it: the minimum is
   exactly $ew$. The price argument gives the weaker $2ew\le\delta(S)\cdot\#\text{additions}$.
   So in $B$ the method measures size linearly in the price; in $R$ it measures the
   logarithm of size.
5. *Why a price of this kind cannot charge a re-read.* By item 4 (i) a price does not
   increase under one linear map per site. The multiplication of a slot of $B/J$,
   $e_i\otimes e_j\mapsto\delta_{ij}e_i$, is such a map. So
   $H(T\circ T')\le H(T\otimes T')=H(T)+H(T')$ for the entrywise product $\circ$, and
   nothing better holds in general. In $R/I$ the multiplication on $M_v\otimes M_v$ is
   zero. Also, with one site per slot, the $d$-party table of $Z_{G,q}$ on the whole cube
   and the graph tensor are images of each other under local linear maps, so they have
   the same price.

## 6. N46. Reading for trail C1

**Status.** Reading; items 2 and 5 conjectural; class statements from memory.

1. *What the formula theorem is, in the trail's terms.* A path of $2^k$ vertices is a
   balanced tree of $k$ levels of matrix products. Item 13 says that every level costs
   depth $\Omega(\log q)$, for $k\le\tfrac13\log\log q$. Against the number of variables
   the bound is superpolynomial. It is the formal counterpart of the target statement
   itself (formulas against branching programs), not of a composition lemma at the scale
   of the floor $a(k)\ge k\log m$ (N32, claim 2).
2. *The Boolean counterpart.* Over $\mathbb F_2$ the function $Z_{\text{path},q}$ on the
   whole cube is iterated matrix multiplication, which lies in $\oplus\mathsf L$
   (memory). A bound like item 13 for that function would give
   $\mathsf{NC}^1\ne\oplus\mathsf L$, hence $\mathsf{NC}^1\ne\mathsf P$. By N44 the
   witness of the source cannot serve: it lives on $W$, where the function is a product
   of local checks.
3. *Clean accounting: where it holds.* In $R$, by the grading (N42). In monotone games,
   by the normalisation of sheet K-02 (Lemma 8.1 of Karchmer, Raz, Wigderson 1995). In
   strong composition, by definition (sheet K-03b). It fails with negations (mute rows,
   N38) and in $B$ (overlap terms, N43). In each failing case the obstacle is a class of
   legitimate contributions that the clean accounting does not charge. This is an analogy,
   not a theorem. It is not exact: a clean formula for $f\diamond g$ re-reads rows as
   often as the outer formula repeats a variable, so composition is not slot-read-once
   with rows as slots.
4. *Linear use.* The grading enforces that each term uses each slot once (contraction is
   forbidden; weakening is the constant term). $B$ adds contraction, $x=x\cdot x$. The
   theorems of the source are theorems about computation without contraction.
5. *What a Boolean analogue would need.* A functional that is not monotone under the
   diagonal map of N45, claim 5: that is, a preorder smaller than restriction, in which
   maps inside one slot have a cost. Whether a duality theorem of Strassen type exists for
   such a preorder, or for Boolean functions under $\diamond$, is the question of Z-27.

## 7. Proposed issues

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| K-22 | Scout. Statement sheet for the state-sum separations | N41 at full depth from `paper.pdf` and the TeX, one row per numbered statement with its place; the exact hypotheses of the price theorem from the companion paper, with the place; the definitions of the four classes in `lean/ComparatorChallenges/ArithmeticHierarchy.lean` set beside the standard ones, term by term; for each row of N41 whether a Lean counterpart exists; any public review of the two papers since 24 Nov 2026; a registry search for identifiers | | proposed; this draft covers items 1 to 15 at the depth stated in section 0 |
| K-23 | Scout. Prior art for N43 to N45 | Functional lower bounds (Grigoriev, Razborov 1998; Forbes, Kumar, Saptharishi 2016): the models and the statements; set-multilinearisation at low degree (Raz 2013): the statement and its range; set-multilinear and multilinear bounds for iterated matrix multiplication (Tavenas, Limaye, Srinivasan 2022; Raz 2009); multilinear and read-$k$ Boolean circuits (Jukna 2025; Ponnuswami, Venkateswaran 2004; Sengupta, Venkateswaran); the monotone results named in N41, item 15. The novelty protocol for N44, claims 1, 2 and 9, and for N45, claims 2 to 4 | K-22 | proposed |
| K-24 | Builder. N43 to N45 with proofs | N43, claims 2 to 6; N44, claims 1 to 4 and 9, with the gate counts; N45, claims 1 to 5; for N45, claim 3, the number of summands that the proof of the cut lemma allows, on the page; a verdict table | K-23 | proposed |
| K-25 | Computation. Idempotence checks | `checks/K-25_idempotence_check.py` re-run, log filed; extended to the $3\times3$ grid on $W$ and to $q=3$ on the cycle; the formal part by a second method | | proposed |
| K-26 | Computation, on the owner's word only (cost unknown, likely large). Reproduce the Lean check of `strict_inclusions` | The steps of `lean/ComparatorChallenges/README.md` for `ArithmeticHierarchy.json` at the commit of section 0; the toolchain; time and memory used; the verdict of the comparator and the axioms it reports. Before any build: an estimate of the cost from the size of the import closure of `OAI.Hierarchy.Strict` | K-22 | proposed |
| Z-27 | Scout. Duality for preorders that charge local maps | What is in print on spectral theorems for preordered semirings beyond restriction of tensors; whether any covers Boolean functions under $\diamond$ with projections as the preorder; the hypotheses that fail if none does | | proposed |

A catalogue entry is proposed as well: "formal separations claimed in Nov 2026
($\mathsf{VF}\ne\mathsf{VBP}\ne\mathsf{VP}\ne\mathsf{VNP}$): status claimed, partly
formalized, not audited by us; does not transfer to Boolean rings by N44."

## 8. Where an error would most likely sit

1. N44, claim 5, rests on reading "slot tensor in $B$" as the top mixed difference. If a
   Boolean analogue is instead required to agree with $Z$ on the whole cube, nothing is
   refuted, and nothing of the method applies either (N45, claim 5).
2. N45, claim 3, uses the cut lemma with $3^d$ summands. The source states $2^d$.
3. N45, claim 5, reads "one linear map at each site" off the quoted statement. The
   companion paper was not read at the level of proofs.
4. N46, items 1 and 2, compare scales and name classes from memory.
5. All of N41 reports an unrefereed source. Nothing in sections 2 to 6 depends on the
   source being correct, except the comparisons "against $q^{c\log d}$" in N44, claim 5,
   and N45, claims 1 and 3.

## 9. Computation

`checks/K-25_idempotence_check.py` (standard library and numpy). Run of 13 Dec 2026:
2.6 s, all assertions passed. Every row: $g=Z$ on $W$, and the top mixed difference of
$g$ equals the graph tensor at every index tuple.

| Graph | $q$ | Variables | Points of $W$ | Set-multilinear part of $g$ in $R$ | Cube inputs with $g\ne Z$ | of which parity differs | Additions in $g'$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| path, 2 vertices | 3 | 6 | 16 | equals $Z$ (single edge) | 0 of 64 | 0 | not run |
| path, 3 | 2 | 8 | 45 | zero | 83 of 256 | 48 | 2 |
| path, 3 | 4 | 24 | 425 | zero | not run | not run | 4 |
| path, 4 | 2 | 12 | 225 | zero | 1359 of 4096 | 832 | 3 |
| path, 4 | 3 | 24 | 1600 | zero | not run | not run | not run |
| path, 4 | 4 | 40 | 7225 | not expanded | not run | not run | 6 |
| path, 5 | 2 | 16 | 1125 | zero | 19527 of 65536 | 10368 | 4 |
| triangle | 2 | 12 | 125 | zero | 2633 of 4096 | 1584 | 3 |
| 4-cycle | 2 | 16 | 625 | zero | 36849 of 65536 | 19808 | 4 |
| star, 3 leaves | 2 | 14 | 243 | zero | 6103 of 16384 | 2944 | 3 |
| grid $2\times3$ | 2 | 32 | 50625 | not expanded | not run | not run | 7 |

Further checks in the same run. (E) Path of 5 vertices, $q=2$, one junction: the
set-multilinear part of the glued product is zero; exponent 2 at the junction only;
equality with $Z$ on $W$; 14531 of 65536 cube inputs differ. (F) The product rule of N43,
claim 4: 720 identities on random integer functions, slots of sizes 2, 3, 2. (G) Rank of
an overlap term: equal to the size of the overlap slot (2, 3, 4, 5) where a generic tensor
has 6, 6, 8, 9. (H) The graph tensor of a path has rank $q^e$ across the odd/even cut
(five cases).
