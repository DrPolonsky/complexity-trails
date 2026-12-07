# T-04. The twist note

Issue T-04, builder run 1, 7 Dec 2026; revised in builder run 2 after the first audit
(`ledger/2026-12-07-T-04-auditor-1.md`), see the last section. Status of the whole
note: **derived** (argued here; the first audit found the proofs listed in its table
complete, and by the chair's ruling they become proved only if this revision passes).
Source statements are marked **sourced** with read depth. Computations are in
`checks/T-04_twist_note_check.py`, `checks/T-04_bounded_k_check.py` and their logs.
Statement numbers are those of run 1; statements added in run 2 got further numbers.

Labels used below: **[proved here]** means a complete written proof is in this note
(its status is still derived until an audit); **[derived]** means argued with named
gaps; **[sourced]**; **[computed]**; **[conjectured]**; **[open]**.

Sources used, all saved in `sources/pdf/` (shared folder):

| Source | File | Read depth |
| --- | --- | --- |
| Cai, Fürer, Immerman, *An optimal lower bound on the number of variables for graph identification*, Combinatorica 12(4) (1992) 389–410, doi 10.1007/BF01305232 | `Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf` (author copy from the third author's page, 22 pages, own pagination; the header names the journal issue) Full text read, pp. 1–20 of the copy (Sections 1–8); the reference list (pp. 20–22) was not read. Sections 1, 6, 7, 8 in run 1; Sections 2–5 in run 2. The journal typesetting was not opened. |
| Abramsky, Barbosa, Kishida, Lal, Mansfield, *Contextuality, cohomology and paradox*, CSL 2015, doi 10.4230/LIPIcs.CSL.2015.211, arXiv 1502.03097 (v2) | `Abramsky-et-al-2015-contextuality-cohomology-paradox-arXiv1502.03097.pdf` and TeX source `...-source.tar.gz` Sections 3 and 5 (pp. 6–15) read in full in the TeX source; Sections 1, 2, 4, 6 not read, except the sentence of Section 1 that names the full version. For the proof of Proposition 16 the paper refers to its reference [2], which is arXiv 1502.03097 itself, called "the full version of the paper" in Section 1; that proof was not read. |
| Ó Conghaile, *Cohomology in constraint satisfaction and structure isomorphism*, MFCS 2022, doi 10.4230/LIPIcs.MFCS.2022.75, arXiv 2206.15253 (v1) | `OConghaile-2022-cohomology-CSP-SI-arXiv2206.15253.pdf` and TeX source `...-source.tar.gz` | Sections 3 and 4 (pp. 5–10) and Appendix C (pp. 18–20) read in full in the TeX source; in Section 5 only the statements of Fact 9 (p. 11) and Theorem 12 (p. 12); in Appendix F only the CFI construction. Appendix B (algorithms) and the proofs in Appendices A, D, E, F not read. |

The identifiers were resolved on 7 Dec 2026: the arXiv pages give the titles, first
authors and dates above (1502.03097: Abramsky, 2015, DOI 10.4230/LIPIcs.CSL.2015.211
listed; 2206.15253: Ó Conghaile, 2022). The DOI 10.1007/BF01305232 redirects to
Springer, and its Crossref record gives the title above, authors Cai, Fürer, Immerman,
Combinatorica 12(4), 389–410, December 1992; this matches the author copy's header.

---

## 1. Definitions and classification

### 1.1 The objects

Throughout, $G=(V,E)$ is a finite simple graph. For $v\in V$ let $E(v)$ be the set of
edges at $v$ and $d(v)=|E(v)|$. We identify subsets of a finite set $X$ with vectors in
$\mathbb Z_2^X$; the sum is symmetric difference. A *charge* is $t\in\mathbb Z_2^V$;
$\Sigma t:=\sum_{v}t(v)\in\mathbb Z_2$ is its *total charge*.

**Definition 1.1 (the CFI graph of E1).** $G^t$ is the graph with vertex set
$$\{e^0,e^1: e\in E\}\ \cup\ \{(v,S): v\in V,\ S\subseteq E(v),\ |S|\equiv t(v)\pmod 2\},$$
and with an edge between $(v,S)$ and $e^{[e\in S]}$ for every $e\in E(v)$, and no other
edges. Here $[e\in S]\in\{0,1\}$. So $(v,S)$ is joined to $e^1$ for $e\in S$ and to $e^0$
for $e\in E(v)\setminus S$, as in `STATE.md` E1.

The *projection* $\pi\colon V(G^t)\to V\sqcup E$ sends $(v,S)\mapsto v$ and
$e^i\mapsto e$. The *fibres* are $\pi^{-1}(v)$ (the gadget of $v$, of size
$2^{d(v)-1}$ when $d(v)\ge1$) and $\pi^{-1}(e)=\{e^0,e^1\}$. The *closed gadget* of $v$ is
$$X_v:=\pi^{-1}(v)\cup\bigcup_{e\in E(v)}\pi^{-1}(e),\qquad |X_v|=2^{d(v)-1}+2d(v).$$
For $U\subseteq V$ put $X_U=\bigcup_{u\in U}X_u$. $G^t[Y]$ is the induced subgraph.

*Standing hypothesis (H).* $G$ is connected and $|V|\ge2$; hence $E\ne\varnothing$,
$d(v)\ge1$ for all $v$, and every gadget is non-empty. Every numbered statement below
assumes (H) unless it says otherwise.

*The case $|V|=1$ (corrected in run 2).* Then $E=\varnothing$, $G^0$ is one vertex and
$G^1$ is empty. Section 1 holds as stated with (H) replaced by "connected": Lemma 1.5
holds because an isomorphism exists only between graphs of equal size, so $t=t'$ and
$\varphi=\varphi_\varnothing$; Lemma 1.6 and
Theorem 1.7 hold since $\operatorname{im}\partial=0=\{y:\Sigma y=0\}$; Section 3
holds vacuously ($U=\varnothing$). **Section 2 fails for $|V|=1$:** $P_v(1)=\varnothing$,
so $P(1)$ is not a torsor and $\kappa(1)$ is undefined; $\mathcal L(1)_v=0$, so the
sequence of Proposition 2.9 is not exact at $v$; and $H^1(G;\mathcal A)=0$. Section 5
uses Section 2 and also assumes (H).

**Definition 1.2 (kinds of isomorphism).**
(a) An *isomorphism over $G$* is a graph isomorphism $\varphi\colon G^t\to G^{t'}$ with
$\pi\circ\varphi=\pi$. Equivalently: colour every vertex of $G^t$ by $\pi$ (one colour per
vertex and per edge of $G$) and take colour-preserving isomorphisms.
(b) For $\sigma\in\mathrm{Aut}(G)$, acting on $V\sqcup E$, an *isomorphism over $\sigma$*
is a graph isomorphism with $\pi\circ\varphi=\sigma\circ\pi$. A *fibre-respecting
isomorphism* is one that is over some $\sigma$.
(c) A *plain isomorphism* is a graph isomorphism, no condition.

**Definition 1.3 (boundary, flips).** $\partial\colon\mathbb Z_2^E\to\mathbb Z_2^V$,
$(\partial F)(v)=|F\cap E(v)| \bmod 2$. For $F\subseteq E$ the *flip* $\varphi_F$ is
$$\varphi_F(e^i)=e^{\,i+[e\in F]},\qquad \varphi_F(v,S)=(v,\,S\triangle(F\cap E(v))).$$

### 1.2 Flips and isomorphisms over $G$

**Lemma 1.4 [proved here].** $\varphi_F$ is an isomorphism over $G$ from $G^t$ onto
$G^{t+\partial F}$.

*Proof.* $|S\triangle(F\cap E(v))|\equiv|S|+|F\cap E(v)|\equiv t(v)+(\partial F)(v)$, so
$\varphi_F$ maps the vertices of $G^t$ into those of $G^{t+\partial F}$. The same formula
defines a map back from $G^{t+\partial F}$, and the two are mutually inverse (flipping
twice is the identity), so $\varphi_F$ is a bijection; it commutes with $\pi$. Adjacency:
$(v,S)\sim e^{[e\in S]}$ for $e\in E(v)$. Put $S'=S\triangle(F\cap E(v))$. Then
$[e\in S']=[e\in S]+[e\in F]$, so $\varphi_F(e^{[e\in S]})=e^{[e\in S']}$, which is
adjacent to $(v,S')=\varphi_F(v,S)$. So $\varphi_F$ maps edges to edges; its inverse
(the flip by $F$ from $G^{t+\partial F}$) does too. $\square$

**Lemma 1.5 [proved here].** Every isomorphism over $G$, $\varphi\colon G^t\to G^{t'}$, is
$\varphi_F$ for exactly one $F$, and then $t'=t+\partial F$.

*Proof.* $\varphi$ preserves each fibre $\{e^0,e^1\}$; let $F$ be the set of $e$ with
$\varphi(e^0)=e^1$. Then $\varphi(e^i)=e^{i+[e\in F]}$, and $F$ is determined by $\varphi$.
Let $(v,S)$ be a gadget vertex and $\varphi(v,S)=(v,S')$. Its neighbours are
$e^{[e\in S]}$, $e\in E(v)$, with images $e^{[e\in S]+[e\in F]}$. The neighbours of
$(v,S')$ are $e^{[e\in S']}$, $e\in E(v)$. Since $\varphi$ maps the neighbourhood onto the
neighbourhood, $[e\in S']=[e\in S]+[e\in F]$ for all $e\in E(v)$, i.e.
$S'=S\triangle(F\cap E(v))$. So $\varphi=\varphi_F$ on all vertices. Finally $(v,S')$ is a
vertex of $G^{t'}$, so $t'(v)\equiv|S'|\equiv t(v)+(\partial F)(v)$; the gadget of $v$
is non-empty by the standing hypothesis, so this holds for every $v$. $\square$

**Lemma 1.6 [proved here].** Let $G$ be connected. Then
$\operatorname{im}\partial=\{y\in\mathbb Z_2^V:\Sigma y=0\}$, so
$\operatorname{coker}\partial\cong\mathbb Z_2$ via $y\mapsto\Sigma y$. Further
$\ker\partial$ is the set of edge sets in which every vertex has even degree (the cycle
space), of dimension $|E|-|V|+1$.

*Proof.* $\Sigma\partial F=\sum_v|F\cap E(v)|=2|F|\equiv0$. Conversely let $\Sigma y=0$.
The support of $y$ has even size; split it into pairs $\{u_j,w_j\}$. Take a path $P_j$
from $u_j$ to $w_j$ in $G$ (connected). Then $\partial P_j=\{u_j,w_j\}$: inner vertices
of the path meet two of its edges, the ends one. So $y=\partial\sum_jP_j$. The kernel
statement is the definition of $\partial$; the dimension is $|E|-\operatorname{rank}\partial
=|E|-(|V|-1)$. That $\ker\partial$ is spanned by cycles is standard (every non-empty
edge set with all degrees even contains a cycle; remove it and induct). $\square$

For disconnected $G$ the same proof, component by component, gives
$\operatorname{coker}\partial\cong\mathbb Z_2^{c}$ ($c$ = number of components), one
total charge per component.

**Theorem 1.7 (classification) [proved here].** Let $G$ be connected. There is an
isomorphism over $G$ from $G^t$ to $G^{t'}$ if and only if $\Sigma t=\Sigma t'$.

*Proof.* By Lemma 1.5 such an isomorphism exists iff $t'-t\in\operatorname{im}\partial$
(the "if" by Lemma 1.4). By Lemma 1.6 this holds iff $\Sigma t=\Sigma t'$. $\square$

**Corollary 1.8 (automorphisms over $G$) [proved here].** The automorphisms of $G^t$
over $G$ are exactly the flips $\varphi_F$ with $F\in\ker\partial$. The map
$F\mapsto\varphi_F$ is a group isomorphism from the cycle space $\ker\partial$ onto this
group, which therefore has order $2^{|E|-|V|+1}$.

*Proof.* Lemma 1.5 with $t'=t$ gives: automorphisms over $G$ are the $\varphi_F$ with
$\partial F=0$, each for exactly one $F$. $\varphi_F\circ\varphi_{F'}=\varphi_{F+F'}$ by
the formulas. $\square$

### 1.3 Automorphisms of the base graph

For $\sigma\in\mathrm{Aut}(G)$ let $(\sigma t)(v)=t(\sigma^{-1}v)$ and define
$\sigma_\#\colon G^t\to G^{\sigma t}$ by $\sigma_\#(e^i)=(\sigma e)^i$,
$\sigma_\#(v,S)=(\sigma v,\sigma S)$. It is an isomorphism over $\sigma$ (it relabels).

**Proposition 1.9 [proved here].** Let $G$ be connected.
(a) There is an isomorphism over $\sigma$ from $G^t$ to $G^{t'}$ iff $\Sigma t=\Sigma t'$.
Every such isomorphism is $\varphi_F\circ\sigma_\#$ with $\partial F=t'-\sigma t$.
(b) Let $\mathrm{Aut}_\pi(G^t)$ be the group of automorphisms of $G^t$ that are over some
$\sigma\in\mathrm{Aut}(G)$. There is an exact sequence
$1\to\ker\partial\to\mathrm{Aut}_\pi(G^t)\to\mathrm{Aut}(G)\to1$.
So the classification of Theorem 1.7 does not change when isomorphisms may move the
base by automorphisms of $G$; only the automorphism group grows.

*Proof.* (a) If $\varphi$ is over $\sigma$, then $\varphi\circ\sigma_\#^{-1}\colon
G^{\sigma t}\to G^{t'}$ is over the identity, hence a flip $\varphi_F$ with
$t'=\sigma t+\partial F$ (Lemma 1.5); and $\Sigma\sigma t=\Sigma t$. Conversely if
$\Sigma t'=\Sigma t=\Sigma\sigma t$, pick $F$ with $\partial F=t'-\sigma t$ (Lemma 1.6).
(b) The $\sigma$ of an element of $\mathrm{Aut}_\pi(G^t)$ is unique, because $\pi$ is
onto $V\sqcup E$ (every gadget is non-empty). So $\varphi\mapsto\sigma$ is a well-defined
homomorphism. Its kernel is the group of automorphisms over the identity, which is
$\ker\partial$ by Corollary 1.8. It is onto by (a) with $t'=t$. $\square$

*Run 2: the remark of run 1 that followed here ("plausible when $\min d\ge2$") was false
for every cycle and is replaced by Proposition 1.11.*

**Proposition 1.11 (isomorphisms that preserve the fibre partition) [proved here,
run 2].** Call an isomorphism $\varphi\colon G^t\to G^{t'}$ *fibre-partition-preserving*
if it maps every fibre of $G^t$ onto a fibre of $G^{t'}$. Assume (H).
(a) If $G$ is not a cycle, every fibre-partition-preserving isomorphism is over some
$\sigma\in\mathrm{Aut}(G)$, so Proposition 1.9 describes all of them.
(b) If $G$ is a cycle $C_n$, then for every $t$ the graph $G^t$ has a
fibre-partition-preserving automorphism that maps every vertex fibre onto an edge fibre;
it is over no $\sigma\in\mathrm{Aut}(G)$.
(c) For every $G$ with (H): a fibre-partition-preserving isomorphism $G^t\to G^{t'}$
exists iff $\Sigma t=\Sigma t'$.

*Proof.* Let $Q$ be the *fibre graph* of $G^t$: one node per fibre, two nodes adjacent
iff some edge of $G^t$ joins the two fibres. No edge of $G^t$ lies inside a fibre, or
joins two vertex fibres, or two edge fibres. A gadget vertex of $v$ has one neighbour in
each edge fibre at $v$, gadgets are non-empty, and $e^i$ has neighbours only in the
gadgets of the ends of $e$. So $Q$ is the subdivision $\mathrm{Sd}(G)$ of $G$ (node $e$
between $v$ and $w$ for each edge $e=vw$), for every $t$.
(a) A fibre-partition-preserving $\varphi$ induces a bijection $\psi$ on fibres; as
$\varphi$ preserves and reflects edges, $\psi$ is an automorphism of $\mathrm{Sd}(G)$, and
$\pi\circ\varphi=\psi\circ\pi$. $\mathrm{Sd}(G)$ is connected and bipartite with parts $V$
and $E$; an automorphism preserves the parity of distances, so it maps $V$ onto $V$ or
onto $E$. In the second case every $v$ has $d(v)=\deg_{\mathrm{Sd}(G)}(v)=
\deg_{\mathrm{Sd}(G)}(\psi v)=2$, and a connected graph with all degrees $2$ is a cycle. So
if $G$ is not a cycle, $\psi(V)=V$; then $\sigma:=\psi|_V$ is a permutation of $V$, and
$\psi(e)$, being the node adjacent to $\sigma v$ and $\sigma w$, is the edge
$\sigma v\,\sigma w$. So $\sigma\in\mathrm{Aut}(G)$, $\psi$ is its action on
$V\sqcup E$, and $\varphi$ is over $\sigma$.
(b) Let $v_1,\dots,v_n$ be the cycle (indices mod $n$), $e_i=v_iv_{i+1}$. In $G^0$ the
gadget of $v_i$ is $\{(v_i,\varnothing),(v_i,E(v_i))\}$, and $G^0$ is two disjoint
$2n$-cycles $(v_1,\varnothing),e_1^0,(v_2,\varnothing),e_2^0,\dots$ and
$(v_1,E(v_1)),e_1^1,(v_2,E(v_2)),\dots$. The map $\rho$ that moves every vertex one step
forward on its cycle, $(v_i,\varnothing)\mapsto e_i^0\mapsto(v_{i+1},\varnothing)$ and
$(v_i,E(v_i))\mapsto e_i^1\mapsto(v_{i+1},E(v_{i+1}))$, is an automorphism; it maps the
fibre of $v_i$ onto the fibre of $e_i$ and that onto the fibre of $v_{i+1}$. In
$G^{\delta_{v_1}}$ the gadget of $v_1$ is $\{(v_1,\{e_1\}),(v_1,\{e_n\})\}$, and the graph
is one $4n$-cycle $e_1^0,(v_2,\varnothing),e_2^0,\dots,(v_n,\varnothing),e_n^0,
(v_1,\{e_1\}),e_1^1,(v_2,E(v_2)),\dots,(v_n,E(v_n)),e_n^1,(v_1,\{e_n\})$, back to $e_1^0$.
The fibres along it repeat with period $2n$, so each fibre is a pair of positions
$\{j,j+2n\}$, and the rotation by one step maps fibres onto fibres, vertex fibres onto
edge fibres. Every $G^t$ is isomorphic over $G$ to $G^0$ or $G^{\delta_{v_1}}$
(Theorem 1.7); conjugating by that isomorphism, which fixes every fibre, transports the
rotation to $G^t$. A map over some $\sigma$ sends vertex fibres to vertex fibres, so the
rotation is over no $\sigma$.
(c) "If": a flip. "Only if": for $G$ not a cycle by (a) and Proposition 1.9(a). For a
cycle, (b) shows that $G^t$ is two $2n$-cycles if $\Sigma t=0$ and one $4n$-cycle if
$\Sigma t=1$ (up to isomorphism over $G$); these are not even plain-isomorphic. $\square$

**[computed]** The auditor's script (`checks/audit_T-04_independent_check.py`, part 5)
counts, for $C_3$ and $C_4$ and both total charges, twice as many
fibre-partition-preserving automorphisms as automorphisms over some $\sigma$, and for $K_4$
minus an edge equal numbers. My Part E (Section 6) checks (a) and (c) on all 30
connected graphs with 2 to 5 vertices.

**Remark 1.10 (plain graphs) [proved / computed / open].** The "if" of Theorem 1.7
holds for plain isomorphisms (a flip is a graph isomorphism). The "only if" for plain
isomorphisms is **not proved here**: a plain isomorphism need not respect $\pi$.
**[computed]** For all 30 connected base graphs with 2 to 5 vertices and every vertex
$v$, $G^0$ and $G^{\delta_v}$ are not plain-isomorphic in 132 of 137 cases; the 5 cases
of $K_5$ exceeded the search budget (undecided). The earlier check
`checks/line1_twist_check.py` found no plain isomorphism across total charges on $K_4$,
$K_{3,3}$, $Q_3$. For cycles the plain classification holds (proof of Proposition
1.11(c)). Cai, Fürer and Immerman avoid the question by colours (Section 4); their
footnote 3 (p. 7) states that all colouring relations of the paper "could be replaced by
simple gadgets in the graphs, without changing any of the results", with no proof given.
Whether $G^0\not\cong G^1$ as plain graphs for all connected $G$ is **open here**.

---

## 2. The cohomological form

### 2.1 Coefficient systems on a graph, $H^0$ and $H^1$

**Definition 2.1.** A *coefficient system* $\mathcal M$ on the graph $G$ is: an abelian
group $\mathcal M_v$ for each vertex, an abelian group $\mathcal M_e$ for each edge, and a
homomorphism $\rho_{v,e}\colon\mathcal M_v\to\mathcal M_e$ whenever $v\in e$. (It is a
functor from the incidence poset of $G$; in the literature this is called a cellular
sheaf, but nothing below uses that name.) In this note all groups are
$\mathbb Z_2$-vector spaces, so signs do not matter. Put
$$C^0=\bigoplus_{v}\mathcal M_v,\qquad C^1=\bigoplus_e\mathcal M_e,\qquad
(\delta a)_e=\rho_{v,e}(a_v)+\rho_{w,e}(a_w)\ \ (e=vw),$$
$$H^0(G;\mathcal M)=\ker\delta,\qquad H^1(G;\mathcal M)=C^1/\operatorname{im}\delta.$$
Every statement about $H^0$, $H^1$ below is a statement about this explicit linear map.

**Lemma 2.2 (the cover) [proved here; any simple $G$].** The sets $X_v$ ($v\in V$) cover $V(G^t)$.
$X_v\cap X_w=\pi^{-1}(e)$ if $e=vw\in E$, and $=\varnothing$ if $v\ne w$ are not adjacent.
Any three distinct $X_u,X_v,X_w$ have empty intersection. Every edge of $G^t$ lies inside
some $X_v$. Hence the nerve of the cover (one vertex per $X_v$, one edge per non-empty
pairwise intersection, no triangles) is $G$ itself, and the Čech cochain complex of a
presheaf $\mathcal F$ of $\mathbb Z_2$-vector spaces on this cover, in its alternating
form, is the complex of Definition 2.1 with $\mathcal M_v=\mathcal F(X_v)$,
$\mathcal M_e=\mathcal F(\pi^{-1}(e))$. (Run 2: for a presheaf of abelian groups in
general the alternating complex has a sign, $(\delta a)_e=\rho_{w,e}(a_w)-\rho_{v,e}(a_v)$
for an orientation $e=(v,w)$, which Definition 2.1 omits; all coefficient systems of
Sections 2–3 are $\mathbb Z_2$-vector spaces.)

*Proof.* $X_v\cap X_w$ consists of edge vertices of edges at both $v$ and $w$; in a simple
graph that is the one edge $vw$ if it exists. An edge fibre lies in exactly two $X$'s.
An edge of $G^t$ joins $(v,S)$ to some $e^i$ with $e\in E(v)$; both lie in $X_v$. $\square$

*Remark.* Abramsky and others use *ordered* tuples of cover elements (Def. 10, p. 11;
see 5.1). That the ordered and the alternating Čech complexes have the same cohomology is
a standard fact of Čech theory which this note does not prove. Nothing here depends on
it: Section 5 works with ordered cochains.

### 2.2 The local automorphism system $\mathcal A$

**Definition 2.3.** $\mathcal A_v$ is the group of automorphisms of $G^t[X_v]$ over $G$
(preserving each fibre in $X_v$); $\mathcal A_e$ is the group of permutations of
$\pi^{-1}(e)=\{e^0,e^1\}$ (no edges inside), so $\mathcal A_e\cong\mathbb Z_2$;
$\rho_{v,e}$ is restriction to $\pi^{-1}(e)$.

**Lemma 2.4 (the local group) [proved here; needs $d(v)\ge1$, true under (H)].** $\mathcal A_v$ consists of the local flips
$F\subseteq E(v)$ with $|F|$ even, acting by the formulas of Definition 1.3; so
$\mathcal A_v\cong\{F\subseteq E(v):|F|\text{ even}\}\cong\mathbb Z_2^{d(v)-1}$, and
$\rho_{v,e}(F)=[e\in F]$. This does not depend on $t$.

*Proof.* The proof of Lemma 1.5 is local: it uses only the vertices of one gadget, their
neighbours, and the edge fibres at $v$, all inside $X_v$, and every neighbour of a gadget
vertex of $v$ lies in $X_v$. It gives: an automorphism of $G^t[X_v]$ over $G$ is a local
flip by some $F\subseteq E(v)$ and maps $(v,S)$ to $(v,S\triangle F)$, which must again
have parity $t(v)$; so $|F|$ is even. Conversely an even $F$ gives an automorphism. $\square$

This is the content of Cai, Fürer, Immerman, Lemma 6.1 (Section 4 below).

**Theorem 2.5 [proved here].** Let $G$ be connected with $E\neq\varnothing$ (for connected
$G$ this is (H)). Part (a) holds for every simple $G$.
(a) $H^0(G;\mathcal A)\cong\ker\partial$, the cycle space; and $H^0$ is the group of
compatible families of local automorphisms, which glue to the automorphisms of $G^t$
over $G$ (Corollary 1.8).
(b) $\operatorname{im}\delta=\{x\in\mathbb Z_2^E:|x|\text{ even}\}$, hence
$H^1(G;\mathcal A)=\mathbb Z_2^E/\langle\text{even subsets of stars}\rangle\cong\mathbb Z_2$
via $x\mapsto|x|\bmod2$.

*Proof.* With Lemma 2.4, $C^0=\bigoplus_v\{\text{even }F_v\subseteq E(v)\}$,
$C^1=\mathbb Z_2^E$, and $\delta((F_v)_v)=\sum_vF_v$ (each $F_v$ read as a subset of $E$),
since the $e$-coordinate is $[e\in F_v]+[e\in F_w]$.
(a) $\delta((F_v))=0$ iff for every edge $e=vw$: $e\in F_v\Leftrightarrow e\in F_w$.
Then $F:=\{e: e\in F_v\text{ for an end }v\text{ of }e\}$ satisfies $F_v=F\cap E(v)$, and
$|F\cap E(v)|$ even for all $v$, i.e. $F\in\ker\partial$. Conversely
$F\in\ker\partial$ gives $(F\cap E(v))_v\in\ker\delta$. The two maps are inverse and
linear. Gluing: a compatible family of local flips is the restriction of the global flip
$\varphi_F$, because the $X_v$ cover $G^t$ and contain all its edges (Lemma 2.2).
(b) Each $F_v$ is even and a sum of even sets is even, so $\operatorname{im}\delta$ lies
in the even vectors. The even vectors are spanned by pairs $\{e,f\}$. For edges $e\ne f$
take a path in $G$ from an end of $e$ to an end of $f$; it yields edges
$e=e_0,e_1,\dots,e_m=f$ with $e_{j-1},e_j$ sharing a vertex $x_j$ (the line graph of a
connected graph is connected). Then $\{e,f\}=\sum_{j=1}^m\{e_{j-1},e_j\}$ over
$\mathbb Z_2$ (telescoping), and $\{e_{j-1},e_j\}$ is an even subset of $E(x_j)$, i.e. it
is $\delta$ of the cochain with the single entry $\{e_{j-1},e_j\}$ at $x_j$. $\square$

### 2.3 The class of $G^t$

$H^1(G;\mathcal A)\cong\mathbb Z_2$ is the same group for every $t$. The class of $G^t$ is
an element of it, defined from the local isomorphisms between $G^0$ and $G^t$.

**Definition 2.6 (torsor).** An *$\mathcal A$-torsor* on $G$ is: a non-empty set $P_v$
for each vertex, a set $P_e$ for each edge, maps $\rho_{v,e}\colon P_v\to P_e$, and actions
of $\mathcal A_v$ on $P_v$ and $\mathcal A_e$ on $P_e$ that are free and transitive, with
$\rho_{v,e}(p\cdot a)=\rho_{v,e}(p)\cdot\rho_{v,e}(a)$. A *global section* is a family
$(p_v)$ with $\rho_{v,e}(p_v)=\rho_{w,e}(p_w)$ for every edge $e=vw$.

**The torsor of $G^t$.** $P_v(t)$ is the set of isomorphisms over $G$ from $G^0[X_v]$
onto $G^t[X_v]$; $P_e$ is the set of bijections of $\pi^{-1}(e)$; $\rho$ is restriction;
$\mathcal A$ acts by precomposition (for $\mathcal A$ of $G^0$; by Lemma 2.4 it is the
same group for all $t$). As in Lemma 2.4,
$$P_v(t)=\{F\subseteq E(v): |F|\equiv t(v)\},\qquad \rho_{v,e}(F)=[e\in F],\qquad P_e=\mathbb Z_2,$$
non-empty since $d(v)\ge1$, and $\mathcal A_v$ acts by $F\mapsto F+a$, freely and
transitively. So $P(t)$ is an $\mathcal A$-torsor.

**Definition 2.7 (the class).** Choose $p_v\in P_v(t)$ for each $v$ and set
$c_e=\rho_{v,e}(p_v)+\rho_{w,e}(p_w)\in\mathcal A_e$ for $e=vw$ (in $P_e=\mathbb Z_2$ the
difference of two elements is an element of $\mathcal A_e=\mathbb Z_2$). Let
$\kappa(t)=[c]\in H^1(G;\mathcal A)$.

**Theorem 2.8 [proved here; assumes (H)].** (a) $\kappa(t)$ does not depend on the choices.
(b) $\kappa(t)=0$ iff $P(t)$ has a global section iff $G^0\cong G^t$ over $G$.
(c) Under $H^1\cong\mathbb Z_2$ of Theorem 2.5, $\kappa(t)=\Sigma t$.
(d) The same holds for any pair: with $P_v(t,t')=\{F\subseteq E(v):|F|\equiv t(v)+t'(v)\}$
one gets $\kappa(t,t')=\Sigma t+\Sigma t'$, which is zero iff $G^t\cong G^{t'}$ over $G$.
This gives a second proof of Theorem 1.7.

*Proof.* (a) Other choices are $p_v+a_v$ with $a\in C^0$; $c$ changes by $\delta a$.
(b) If $\kappa(t)=0$ then $c=\delta a$ for some $a$, and $(p_v+a_v)_v$ is a global
section. A global section is a family of local isomorphisms that agree on the overlaps;
they glue to a bijection $V(G^0)\to V(G^t)$ (the $X_v$ cover) which preserves and reflects
edges (every edge lies in some $X_v$, Lemma 2.2), i.e. an isomorphism over $G$.
Conversely an isomorphism over $G$ restricts to a global section, and a global section
gives $c=0$. (c) With $p_v=F_v$, $c=\sum_vF_v$ as a subset of $E$, and
$|c|\equiv\sum_v|F_v|\equiv\Sigma t$. (d) Same computation. $\square$

**Proposition 2.9 (the class as a connecting map) [proved here; assumes (H)].** Let
$\mathcal L(t)_v=\{(x,n)\in\mathbb Z_2^{E(v)}\times\mathbb Z_2:|x|\equiv n\,t(v)\}$,
$\mathcal L(t)_e=\mathbb Z_2\times\mathbb Z_2$, $\rho_{v,e}(x,n)=(x_e,n)$. Then
$0\to\mathcal A\to\mathcal L(t)\to\underline{\mathbb Z_2}\to0$ (inclusion as $n=0$;
projection to $n$; $\underline{\mathbb Z_2}$ the constant system) is exact at every
vertex and edge. Define $d\colon H^0(G;\underline{\mathbb Z_2})=\mathbb Z_2\to
H^1(G;\mathcal A)$ by $d(1)=[\delta\ell]$ for any $\ell\in\bigoplus_v\mathcal L(t)_v$ with
all $n$-components $1$. Then $d$ is well defined, $d(1)=\kappa(t)$, and $1$ lifts to a
compatible family of $\mathcal L(t)$ iff $\kappa(t)=0$. The compatible families of
$\mathcal L(t)$ with $n=1$ are exactly the $(F\cap E(v))_v$ with $\partial F=t$.

*Proof.* Exactness: $P_v(t)\ne\varnothing$ gives surjectivity at $v$. A lift with $n=1$
is $\ell_v=(F_v,1)$ with $F_v\in P_v(t)$, and $\delta\ell$ has $n$-part $0$ and $x$-part
$c$ of Definition 2.7. Two lifts differ by $a\in C^0(\mathcal A)$. If $d(1)=0$, $\delta\ell=
\delta a$ and $\ell-a$ is compatible; the converse is clear. The last sentence is the
argument of Theorem 2.5(a) with parities $t(v)$ in place of $0$. $\square$

So the classification is one short exact sequence: $\mathcal L(t)$ is the linear hull of
the torsor $P(t)$ (the set $P_v(t)$ sits in it as $n=1$), and the twist is the image of
$1$ under the connecting map. This is the form used in Section 5.

---

## 3. Local triviality

**Proposition 3.1 [proved here].** Let $G$ be connected and $U\subsetneq V$. Then
$\mathrm{res}_U\circ\partial\colon\mathbb Z_2^E\to\mathbb Z_2^U$ is onto.

*Proof.* Pick $w\in V\setminus U$. Given $y\in\mathbb Z_2^U$ extend it by
$\tilde y(w)=\sum_{u\in U}y(u)$ and $\tilde y=0$ elsewhere. Then $\Sigma\tilde y=0$, so
$\tilde y=\partial F$ by Lemma 1.6, and $\mathrm{res}_U\partial F=y$. $\square$

**Corollary 3.2 [proved here].** For all charges $t,t'$ and every $U\subsetneq V$:
$G^t[X_U]\cong G^{t'}[X_U]$ over $G$, whatever the total charges.

*Proof.* $G^t[X_U]$ depends only on $t|_U$ (its vertices are the gadgets of $U$ and the
edge fibres at $U$). Choose $F$ with $(\partial F)|_U=(t'-t)|_U$ (Proposition 3.1). The flip
$\varphi_F$ maps $G^t$ onto $G^{t+\partial F}$ (Lemma 1.4) and $X_U$ onto $X_U$; and
$G^{t+\partial F}[X_U]=G^{t'}[X_U]$. $\square$

**Proposition 3.3 (local vanishing of the class) [proved here].** For $U\subsetneq V$ let
$\mathcal A|_U$ be the coefficient system on the induced graph $G[U]$ with the same
groups $\mathcal A_u$ (even subsets of the full star $E(u)$ in $G$) and $\mathcal A_e$
for edges inside $U$. Then $H^1(G[U];\mathcal A|_U)=0$. So the class of every $G^t$
restricts to zero on every proper part of the cover.

*Proof.* Let $K$ be a component of $G[U]$ with at least one edge. As $G$ is connected
and $U\ne V$, some edge $f$ leaves $K$, at a vertex $u\in K$. For an edge $e$ of $K$ take
a chain $e=e_0,\dots,e_{m-1}$ in $K$ ending at an edge $e_{m-1}$ at $u$ (or $m=1$ if $e$ is
at $u$), and put $e_m=f$. Each pair $\{e_{j-1},e_j\}$ is an even subset of the star of a
vertex of $K$, so of some $\mathcal A_x$ with $x\in U$. Their sum is $\{e,f\}$, and its
$\delta$-image in $\mathbb Z_2^{E(G[U])}$ is $\{e\}$ because $f$ is not an edge of $G[U]$.
So every unit vector is in $\operatorname{im}\delta$. $\square$

What this says: any proper set of gadgets of $G^t$, with their edge fibres, looks exactly
like the same part of $G^{t'}$; only the full cover carries the class. Cai, Fürer and
Immerman use this dynamically in the proof of their Theorem 6.4: Duplicator keeps the
twist inside the largest pebble-free component (Section 4).

**[computed]** `checks/line1_twist_check.py` part 4 tested Proposition 3.1 on 2000
random proper subsets; not rerun in this run.

---

## 4. Comparison with Cai, Fürer, Immerman 1992

Read depth: full text, pp. 1–20 of the author copy (see the table at the top). Page
numbers are those of the author copy.

**Background they fix [sourced, Sections 3–5, read in run 2].** A graph is a finite
structure $\langle V_G,E_G\rangle$; a *coloured graph* adds unary relations, read as
colours; a *colour class* is the set of vertices with a given set of colours, and the
*colour class size* is the size of the largest one (Section 3.1, pp. 6–8). Footnote 3
(p. 7): colouring relations restrict automorphisms, and "all the coloring relations in this
paper could be replaced by simple gadgets in the graphs, without changing any of the
results"; no proof is given. $G\equiv_LH$ means agreement on all sentences of $L$
(Def. 3.4, p. 7). $L_k$ is first-order logic with $k$ variables, $C_k$ adds counting
quantifiers $\exists^i$ (Section 3.2, pp. 7–8). In the pebble games, Player I wins when
the pebbled map is not an isomorphism of induced subgraphs, and "if the graphs are
colored then an isomorphism must preserve colors as well as edges" (Section 4, p. 9).
The $C_k$ game, with a set move followed by a pebble move, characterizes $C_k$
(Theorem 4.5, p. 12). Theorem 5.2 (p. 13): for $k$-configurations, equal stable colour
under $k$-dimensional Weisfeiler–Leman, $C_{k+1}$-equivalence, and a winning strategy of
Player II in the $C_{k+1}$ game are equivalent. Observation 5.3 (p. 15): Player I may
restrict himself to monochromatic sets. So the isomorphisms of the paper are
colour-preserving graph isomorphisms, and $\equiv_{C_s}$ in Theorem 6.4 is equivalence in
counting logic with $s$ variables.

**Their construction [sourced, Section 6, pp. 15–16, read in full].** For $k\ge1$,
$X_k$ has vertices $A_k=\{a_i\}$, $B_k=\{b_i\}$ ($1\le i\le k$) and
$M_k=\{m_S: S\subseteq\{1,\dots,k\},|S|\text{ even}\}$, with edges $(m_S,a_i)$ for
$i\in S$ and $(m_S,b_i)$ for $i\notin S$. Middle vertices get their own colour; the pair
$a_i,b_i$ gets colour $i$; if needed, extra vertices $c_i$ let a pair recognise its mate.
For a finite connected $G$ with every degree at least two, $X(G)$ replaces each vertex $v$
of degree $k$ by a copy $X(v)$ of $X_k$, assigns to each edge $(v,w)$ a pair
$a(v,w),b(v,w)$ of $X(v)$, and adds the edges $(a(v,w),a(w,v))$ and $(b(v,w),b(w,v))$. If
$G$ is coloured, $X(v)$ inherits the colour of $v$. $\tilde X(G)$ is obtained by twisting
one edge: $(a(v,w),b(w,v))$ and $(b(v,w),a(w,v))$ instead.

**Lemma 6.1 [sourced, p. 16; the paper says the proof is immediate].** With $a_i,b_i$
coloured $i$, $X_k$ has exactly $2^{k-1}$ automorphisms, each swapping $a_i,b_i$ for the
$i$ in a set of even size. (The text says "subset $S$ of $\{1,\dots,n\}$"; $k$ is meant.)

**Lemma 6.2 [sourced, p. 17].** For $G$ finite, connected, all degrees at least two, the
graph $\hat X(G)$ with exactly $t$ twisted edges is isomorphic to $X(G)$ iff $t$ is even
and to $\tilde X(G)$ iff $t$ is odd. Proof as written: twisting two edges at a common
vertex gives an isomorphic graph (by Lemma 6.1), so twists can be moved together and
cancelled; and an isomorphism $\varphi\colon X(G)\to\tilde X(G)$ is impossible because the
parity $\oplus\varphi$ of the number of pairs where $\varphi$ sends an $a$ to a $b$ is
$1$ counted edge by edge and $0$ counted gadget by gadget.

**Theorem 6.4 and Corollary 6.5 [sourced, pp. 17–18; corrected in run 2].** Theorem 6.4:
if every separator of $T$ has at least $s+1$ vertices, then
$X(T)\equiv_{C_s}\tilde X(T)$. The statement has no colour hypothesis. Its proof says
"We will assume that the original graph $T$ has color class size one", and adds that this
only makes life more difficult for Player II. Corollary 6.5 takes $T_n$ of degree three
and separator size $n$, "with each vertex of $T_n$ colored a unique color", and gets
graphs with $O(n)$ vertices, degree three, colour class size four, $G_n\equiv_{C_n}H_n$
and $G_n\not\cong H_n$ (p. 18, checked on a rendering of the page). Player II's strategy keeps, for every vertex $g$ of the largest pebble-free
component, an isomorphism from $X(T)$ with an edge at $g$ twisted to $\tilde X(T)$ that
respects the pebbles. **Corollary 7.1 [sourced, p. 19]** and its proof: with an order,
"a simple first-order sentence" says for each $X(g)$ whether it is *straight* or
*twisted* (every middle vertex adjacent to an odd number of $a$'s), and the graph is
isomorphic to $X(G)$ iff the number of twisted vertices and edges is even.

**How E1 differs, and the dictionary [proved here unless marked].**

1. *Where the twist sits.* CFI put twists on edges and keep all gadgets even. E1 puts
   a charge on vertices (odd gadgets) and joins gadgets straight. CFI themselves use
   vertex twists in the proof of Corollary 7.1 (p. 19). Dictionary: in $\hat X(G)$ with
   twisted edge set $T$, choose for each $e\in T$ an end $h(e)$ and rename
   $a(h(e),e)\leftrightarrow b(h(e),e)$. All connections become straight, and the gadget
   at $v$ becomes odd iff an odd number of $e\in T$ have $h(e)=v$. So $\hat X(G)$
   corresponds to charge $t$ with $\Sigma t\equiv|T|$, and Lemma 6.2's "$t$ even" is
   Theorem 1.7's "$\Sigma t=0$".
2. *Shape of the edge part.* CFI have four vertices per edge (a pair in each gadget,
   joined by a matching). E1 has two ($e^0,e^1$, shared by both gadgets). CFI's graph is
   E1's with each $e^i$ split into two adjacent vertices, one adjacent to each gadget,
   with $a\leftrightarrow e^1$ (the $m_S$ is joined to $a_i$ for $i\in S$).
   *Argument [derived, run 2].* Let $\mathrm{Sp}(G^t)$ be $G^t$ with each $e^i$ ($e=vw$)
   replaced by two adjacent vertices $e^i_v,e^i_w$, where $e^i_v$ takes the neighbours of
   $e^i$ in the gadget of $v$. For $t=0$, $m_S\mapsto(v,S)$, $a(v,e)\mapsto e^1_v$,
   $b(v,e)\mapsto e^0_v$ is an isomorphism $X(G)\to\mathrm{Sp}(G^0)$, by the two edge
   lists. An isomorphism over $G$ of E1 graphs induces one of the split graphs that maps
   each split pair $\{e^0_v,e^1_v\}$ onto itself ($e^i_v\mapsto\varphi(e^i)_v$); conversely
   an isomorphism of split graphs that maps each gadget and each split pair onto itself
   maps matching edges $e^i_v e^i_w$ to matching edges and contracts to an isomorphism
   over $G$. So the classifications correspond. **[computed by the auditor]**
   `checks/audit_T-04_independent_check.py` part 2: 144 pairs $(t,T)$, isomorphic iff
   $\Sigma t\equiv|T|$.
3. *Which isomorphisms (run 2: argument added).* The isomorphisms of the paper preserve
   colours (Section 4, p. 9). In the proof of Lemma 6.2 (p. 17) the colourings are said to
   force $\varphi$ to map each pair $\{a(v,w),b(v,w)\}$ onto a pair; middle vertices have
   their own colour (p. 16). *Claim [derived here].* Every such isomorphism
   $\varphi\colon\hat X_T(G)\to\hat X_{T'}(G)$ is over some $\sigma\in\mathrm{Aut}(G)$,
   i.e. maps $M(v)$ onto $M(\sigma v)$ and the pair of $(v,w)$ onto the pair of
   $(\sigma v,\sigma w)$. *Proof.* A middle vertex of $X(v)$ is adjacent to exactly one
   vertex of each pair of $X(v)$ and to no other pair vertex, so two middle vertices lie in
   the same gadget iff they meet the same set of pairs. $\varphi$ maps middle vertices to
   middle vertices and pairs to pairs and preserves "meets", so it maps gadgets onto
   gadgets. Let $R$ be the graph with a node per gadget and per pair, gadget $v$ joined to
   its pairs, and pair $(v,w)$ joined to pair $(w,v)$: it is $G$ with every edge
   subdivided twice. $\varphi$ induces an automorphism of $R$ that maps gadget nodes to
   gadget nodes (the middle colour is preserved). Gadget nodes $v,w$ are at distance $3$
   in $R$ iff $vw\in E$, so the induced permutation $\sigma$ of $V$ is in
   $\mathrm{Aut}(G)$. $\square$ With this, the isomorphisms of Lemma 6.2 correspond under
   items 1–2 to isomorphisms over some $\sigma$, Proposition 1.9 here. Unlike E1 graphs
   (Proposition 1.11(b)), the middle colour excludes the exchange of vertex and edge sides
   for cycles. If the pairs keep their index colours $i$ inside $X(G)$, fewer
   isomorphisms qualify; the classification is unchanged, since CFI's isomorphisms for
   moving twists fix every pair. In Theorem 6.4's proof, $T$ has colour class size one, so
   $\sigma=\mathrm{id}$: these are isomorphisms over $G$, Theorem 1.7 here. E1 as written in
   `STATE.md` states no colours; Section 1 makes them explicit through $\pi$.
4. *Hypotheses.* CFI require all degrees at least two (Section 6, p. 16, and Lemma 6.2).
   Theorem 1.7 needs only (H). The degree condition matters here only in Theorem 5.4. The
   paper, read in full, gives no reason for it.
5. *What is proved where.* Lemma 6.1 is Lemma 2.4 here. "Move the twists together" is
   Theorem 2.5(b) (the line graph is connected). The parity $\oplus\varphi$ is the
   identity $\Sigma\partial F=0$ of Lemma 1.6 combined with Lemma 1.5. The paper does
   not state the automorphism group (Corollary 1.8) or any cohomological form.
6. *Local triviality and the game (run 2).* With Theorem 5.2 and Observation 5.3, the
   proof of Theorem 6.4 is an application of local triviality: Player II keeps
   isomorphisms that agree with the pebbles and carry the twist inside the largest
   pebble-free component, which is Corollary 3.2 applied to the pebbled part. This is a
   reading, not a proof here.

---

## 5. Q9: the class and the Čech obstruction of the presheaf of local solutions

### 5.1 What the sources define [sourced]

*Abramsky and others 2015* (arXiv 1502.03097 v2; TeX source read in full for Sections 3
and 5). A measurement scenario $\langle X,\mathcal M,O\rangle$; the sheaf of events
$\mathcal E(U)=O^U$; an *empirical model* is a subpresheaf $\mathcal S$ of $\mathcal E$
with $\mathcal S(C)\ne\varnothing$ for $C\in\mathcal M$, flasque beneath the cover, and
with compatible families inducing global sections (Def. 1, p. 7). Logical and strong
contextuality: $s$ in no compatible family; no global section (Def. 2, p. 7). Čech
complex: a $q$-simplex of the nerve is a tuple $\langle C_0,\dots,C_q\rangle$ of cover
elements with non-empty intersection (Def. 10, p. 11);
$C^q=\prod_\sigma\mathcal F(|\sigma|)$ with the alternating-sum coboundary (Def. 11,
p. 12); $H^q=Z^q/B^q$ (Defs. 13–14, p. 12). Relative cohomology: $\mathcal F|_U(V)=
\mathcal F(U\cap V)$, $\mathcal F_{\tilde U}=\ker(\mathcal F\to\mathcal F|_U)$; with
$\mathcal F$ flasque beneath the cover the cochain map $C^0(\mathcal F)\to C^0(\mathcal
F|_U)$ is onto and the snake lemma gives a connecting map (Section 5.2, pp. 12–13). The
*cohomological obstruction* of $r_0\in\mathcal F(C_0)$ is
$\gamma(r_0)\in H^1(\mathcal M;\mathcal F_{\tilde C_0})$, the image under the connecting
map (Def. 15, p. 13). For a connected cover, $\gamma(r_0)=0$ iff some compatible family
has $r_{C_0}=r_0$ (Prop. 16, p. 14). For its proof the paper says "see" its reference
[2] (p. 14; bibliography p. 17), which is arXiv 1502.03097 itself, described in Section 1
as "the full version of the paper"; that proof was not read. (Run 1 wrongly named
reference [5] here; [5], Abramsky, Mansfield, Soares Barbosa, is the source cited for
Prop. 19 as "[5, Proposition 4.3]".) For a
presheaf of sets $\mathcal S$ they use $F_R\mathcal S$, formal $R$-linear combinations
(Def. 17, p. 14); $\mathrm{CLC}_R$, $\mathrm{CSC}_R$: some, resp. every, local section has
non-zero obstruction (Def. 18, p. 14); $\mathrm{CLC}_R\Rightarrow\mathrm{LC}$,
$\mathrm{CSC}_R\Rightarrow\mathrm{SC}$ (Prop. 19, p. 14).

*Ó Conghaile 2022* (arXiv 2206.15253 v1; TeX source read for the parts named above).
Partial homomorphism, partial isomorphism (injective, preserves, and reflects related
tuples on the image); the presheaf $\mathcal I(A,B)(U)$ of partial isomorphisms with domain
$U$, and $\mathcal I_k(A,B)$, its restriction to the cover $A^{\le k}$ of subsets of size
at most $k$ (Section 3.1, p. 5). For $\mathcal S\subseteq\mathcal H_k$, $\mathbb Z\mathcal
S$ is the presheaf of formal $\mathbb Z$-linear sums; $s\in\mathcal S(C)$ is
*$\mathbb Z$-extendable*, $\mathbf{Zext}(\mathcal S,s)$, if there is a family
$\{r_U\in\mathbb Z\mathcal S(U)\}_{U\in A^{\le k}}$, compatible on all pairwise
intersections, with $r_C=s$ (Section 4.2, p. 8; Appendix C, p. 20). For flasque
$\mathcal S$, $\mathbf{Zext}(\mathcal S,s)\iff\neg\mathrm{CLC}_{\mathbb Z}(\mathcal S,s)$
(Observation 20, p. 20, stated as immediate). Cohomological $k$-WL removes sections
failing bijective forth or $\mathbb Z$-bi-extendability, to a greatest fixpoint
(Def. 6, p. 9). Fact 9 (p. 11; cited as well known, no proof): for his structures
$\mathbf{CFI}_q(G,g)$ over an *ordered* $G$, isomorphic iff $\sum g=\sum h$. Theorem 12
(p. 12; proof in Appendix F, not read): a fixed $k$ such that $\equiv^{\mathbb Z}_k$ decides
isomorphism of $\mathbf{CFI}_q(G,g)$, $\mathbf{CFI}_q(G,h)$ when $\sum g=0$.

So the published presheaf is that of local *solutions* (partial isomorphisms between two
given structures), with free-abelian coefficients; the presheaf of E1 is that of local
*automorphisms*, with group coefficients. The comparison below connects them.

### 5.2 The presheaf of local solutions on the gadget cover

Take $A=G^0$, $B=G^t$, both coloured by $\pi$ (one unary relation per fibre), and let
$\mathcal S=\mathcal I(G^0,G^t)$.

**Lemma 5.1 [proved here].** $\mathcal S(X_v)=P_v(t)$ and $\mathcal S(\pi^{-1}(e))=P_e$,
with restriction equal to $\rho$. So $\mathcal S$ restricted to the cover $\{X_v\}$ and its
pairwise intersections is the $\mathcal A$-torsor $P(t)$ of Section 2.3.

*Proof.* A partial isomorphism with domain $X_v$ preserves colours, so it maps each fibre
in $X_v$ injectively into the same fibre of $G^t$; the fibres have equal finite sizes, so
it is a bijection from the closed gadget $X_v$ of $G^0$ onto the closed gadget $X_v$ of
$G^t$ (run 2: run 1 wrote "$X_v\to X_v$"); it preserves and reflects edges on its image, so it is an
isomorphism $G^0[X_v]\to G^t[X_v]$ over $G$. On $\pi^{-1}(e)$ there are no edges. $\square$

**Definition 5.2 (linearization).** For a ring $R\in\{\mathbb Z,\mathbb Z_2\}$ and
$r=\sum_{F\in P_v(t)}\alpha_FF\in R[P_v(t)]$ put
$\lambda_v(r)=\big(\sum_F\alpha_FF \bmod 2,\ \sum_F\alpha_F\bmod2\big)\in\mathcal L(t)_v$;
similarly $\lambda_e$ on $R[P_e]$. It is additive, and it commutes with restriction
(push-forward of formal sums), because $\rho_{v,e}$ is the restriction of a linear map.

### 5.3 Results

**Theorem 5.3 (extension of local solutions) [proved here].** Let $G$ be connected,
$R\in\{\mathbb Z,\mathbb Z_2\}$, and let $\mathcal M$ be a family of subsets of $V(G^0)$
that contains every $X_v$ (for instance $\mathcal M=\{X_v\}$, or $\mathcal
M=V(G^0)^{\le k}$ with $k\ge\max_v(2^{d(v)-1}+2d(v))$). Call $s\in\mathcal S(C)$,
$C\in\mathcal M$, *$R$-extendable on $\mathcal M$* if there are $r_U\in R[\mathcal S(U)]$,
$U\in\mathcal M$, with $r_C=s$ and $r_U|_{U\cap U'}=r_{U'}|_{U\cap U'}$ for all
$U,U'\in\mathcal M$, empty intersections included. For $R=\mathbb Z$ and $\mathcal
M=V(G^0)^{\le k}$ this is Ó Conghaile's $\mathbf{Zext}$. Then the following are
equivalent:
(i) $s$ extends to an isomorphism $G^0\to G^t$ over $G$;
(ii) $s$ is $\mathbb Z$-extendable on $\mathcal M$;
(iii) $s$ is $\mathbb Z_2$-extendable on $\mathcal M$.
In particular, if $\Sigma t=1$, no local section is $\mathbb Z$- or $\mathbb
Z_2$-extendable; and the same holds in every subpresheaf of $\mathcal S$.

*Proof.* (i)⇒(ii): restrict the isomorphism to every $U\in\mathcal M$. (ii)⇒(iii):
reduce coefficients mod 2. (iii)⇒(i): let $\{r_U\}$ be a compatible $\mathbb Z_2$-linear
family with $r_C=s$. Every $r_U$ has coefficient sum $1$: restriction preserves coefficient
sums, the empty map is the only section on $\varnothing$, and compatibility is required on
all pairwise intersections, including empty ones. Put $\ell_v=\lambda_v(r_{X_v})=(x_v,1)$.
For $e=vw$, compatibility on $\pi^{-1}(e)$ and Definition 5.2 give
$\rho_{v,e}(\ell_v)=\rho_{w,e}(\ell_w)$. By Proposition 2.9 there is $F$ with
$\partial F=t$ and $x_v=F\cap E(v)$. It remains to see that $\varphi_F$ agrees with $s$ on
$C$. Let $c\in C$ and $v$ with $c\in X_v$. Compatibility on $C\cap X_v$, followed by
restriction to $\{c\}$, gives that $r_{X_v}$ restricted to $\{c\}$ is the single map
$c\mapsto s(c)$. If $c=e^i$: the coefficient of the flipping map there is
$\sum_{p\ni e}\alpha_p\equiv[e\in x_v]$, so $[e\in x_v]$ is the flip bit of $s$ at $e$. If $c=(v,S)$, write
$r_{X_v}=\sum_p\alpha_pp$ over $p\in P_v(t)$; the push-forward says
$\sum_{p:\,S\triangle p=T}\alpha_p=[T=s(c)]$ for every $T$; summing the vectors
$T$ with these weights gives $\sum_p\alpha_p(S\triangle p)=s(c)$, and the left side is
$S\triangle x_v$ because $\sum_p\alpha_p=1$. So $\varphi_F(c)=(v,S\triangle x_v)=s(c)$.
If $\Sigma t=1$ there is no $F$ with $\partial F=t$ (Lemma 1.6), so (iii) fails. A
compatible family in a subpresheaf is one in $\mathcal S$. $\square$

**Consequence [proved here, given Ó Conghaile's definitions as read].** For coloured E1
graphs with $\Sigma t=1$ and $k\ge\max_v(2^{d(v)-1}+2d(v))$ (and, by Theorem 5.6 below,
already for every $k\ge2$), every section of every subpresheaf of $\mathcal
I_k(G^0,G^t)$ fails $\mathbf{Zext}$, so the first step of the cohomological $k$-WL
operator empties the presheaf and $G^0\not\equiv^{\mathbb Z}_kG^t$.
This depends on reading Def. 6 (p. 9) as "keep only sections that satisfy
$\mathbf{Zbext}$"; the first audit read Def. 6 and confirmed this reading. Appendix B was
not read by me.

**Theorem 5.4 (a comparison map) [proved here].** Assume $\min_vd(v)\ge2$. Let
$\mathcal M=\{X_v\}$, $\mathcal F=F_{\mathbb Z}\mathcal S$, $U=X_{v_0}$, $s\in\mathcal
S(X_{v_0})$. Then Abramsky's obstruction $\gamma(s)\in H^1(\mathcal M;\mathcal
F_{\tilde U})$ is defined, and there is a homomorphism
$$\Theta\colon H^1(\mathcal M;\mathcal F_{\tilde U})\to H^1(G;\mathcal A)\cong\mathbb Z_2,
\qquad \Theta(\gamma(s))=\kappa(t)=\Sigma t\quad\text{for every }s.$$
Hence $\Sigma t=1$ implies $\gamma(s)\ne0$ for every $s$ ($\mathrm{CSC}_{\mathbb Z}$).

*Proof.* *Defined.* The snake-lemma construction needs $C^0(\mathcal F)\to C^0(\mathcal
F|_U)$ onto, i.e. $\mathbb Z[P_v]\to\mathbb Z[\mathcal S(X_v\cap U)]$ onto for each $v$.
For $v=v_0$ it is the identity. For $v$ adjacent to $v_0$ by $e$ it is $\mathbb Z[P_v]\to
\mathbb Z[P_e]$, onto because $\rho_{v,e}\colon P_v\to P_e$ is onto when $d(v)\ge2$ (flip
$e$ together with another edge at $v$). For other $v$, $X_v\cap U=\varnothing$ and the map
is the coefficient sum, onto since $P_v\ne\varnothing$.
*$\Theta$ at cochain level.* For an ordered 1-cochain $\omega$ of $\mathcal F_{\tilde U}$
and $e=vw$ (any fixed order) put $\Theta^1(\omega)_e=\lambda_e(\omega(X_v,X_w))$. An
element of $\mathcal F_{\tilde U}(Y)$ restricts to $0$ on $Y\cap U$, so its coefficient sum
is $0$ and $\lambda$ lands in $n=0$, i.e. in $\mathcal A$. Since $C^2(G;\mathcal A)=0$,
every image is a cocycle. If $\omega=\delta^0\eta$ then
$\omega(X_v,X_w)=\eta(X_w)|-\eta(X_v)|$ (Def. 11, p. 12) and
$\Theta^1(\omega)=\delta\big(\lambda_v(\eta(X_v))\big)_v$, a coboundary (mod 2 the sign
and the order do not matter; for a cocycle $\omega(X_w,X_v)=-\omega(X_v,X_w)$). So
$\Theta^1$ induces $\Theta$ on $H^1$.
*Value.* $\gamma(s)$ is computed by lifting $(s|_{X_v\cap U})_v$ to $(r_v)\in
C^0(\mathcal F)$ and taking $[\delta^0(r_v)]$. Each $r_v$ has coefficient sum $1$ (that
of $s$), so $\lambda_v(r_v)=(x_v,1)$ with $|x_v|\equiv t(v)$, and
$\Theta^1(\delta^0 r)=\delta(\lambda r)$, which by Proposition 2.9 represents
$d(1)=\kappa(t)$. $\square$

*Scope (run 2, after the first audit).* Abramsky and others state their relative
cohomology for a presheaf flasque beneath the cover (Section 5.2, p. 12), and define
$\mathrm{CSC}_R$ for empirical models (Def. 18, p. 14). $\mathcal S=\mathcal
I(G^0,G^t)$ is **not** flasque beneath $\{X_v\}$ at any $v$ with $d(v)\ge2$. If
$d(v)=2$, $E(v)=\{e,f\}$: the map on $\{e^0,f^0\}$ whose number of flips has parity
$\ne t(v)$ is a partial isomorphism with no extension to $X_v$, since every element of
$P_v(t)$ flips a set of parity $t(v)$. If $d(v)\ge3$: take gadget vertices
$(v,S_1)\ne(v,S_2)$ of $G^0$ and $F_1\ne F_2$ in $P_v(t)$ with $S_1\triangle F_1\ne
S_2\triangle F_2$ (possible, as $|P_v(t)|\ge4$); the map $(v,S_j)\mapsto(v,S_j\triangle
F_j)$ is a partial isomorphism (gadget vertices are pairwise non-adjacent) with no
extension, since an extension is a single local flip. Theorem
5.4 therefore uses the construction of Def. 15 outside its stated setting: it uses only the
surjectivity of $C^0(\mathcal F)\to C^0(\mathcal F|_U)$, which the snake-lemma step of
Section 5.2 needs and which is checked in the proof. The label $\mathrm{CSC}_{\mathbb Z}$
is used by analogy with Def. 18 only.

Taken together: on the gadget cover the presheaf of local solutions *is* the torsor of
the class (Lemma 5.1); linearization mod 2 maps the free-abelian obstruction onto the
class (Theorem 5.4); and the free-abelian obstruction to extending a single section is
no finer than genuine extension (Theorem 5.3).

**Remark 5.5 (why mod 2) [proved here].** Over $\mathbb Q$ the obstruction to a
compatible family with coefficient sum $1$ (no condition at $v_0$) vanishes for every $t$
when $\min d\ge2$: $r_v=2^{-(d(v)-1)}\sum_{F\in P_v(t)}F$ pushes to
$\tfrac12(e^{\text{straight}}+e^{\text{flip}})$ on every edge, since exactly
$2^{d(v)-2}$ of the $F$ contain a given $e$. The parity count of Theorem 5.3 needs
coefficients in which $2$ is not invertible.

**Theorem 5.6 (pairs suffice for the twisted case) [proved here].** Let $G$ be connected,
$\Sigma t=1$, and let $\mathcal M$ contain $\varnothing$, every singleton of $V(G^0)$, and
every pair $\{c,e^i\}$ with $c$ a gadget vertex of $v$, $e\in E(v)$, $i\in\{0,1\}$ (for
instance $\mathcal M=V(G^0)^{\le k}$ with $k\ge2$). Then there is no family
$r_U\in\mathbb Z_2[\mathcal S(U)]$, $U\in\mathcal M$, compatible on all pairwise
intersections, with coefficient sum $1$. Hence no section of $\mathcal S$, or of any
subpresheaf, is $\mathbb Z_2$- or $\mathbb Z$-extendable on $\mathcal M$; this holds for
every maximum degree.

*Proof.* Suppose such a family exists. All coefficient sums are $1$ (compatibility on
$\varnothing$). For an edge vertex $e^i$, $\mathcal S(\{e^i\})$ has two maps, straight and
flipping; let $z_{e,i}\in\mathbb Z_2$ be the coefficient of the flipping one in
$r_{\{e^i\}}$. For a gadget vertex $c=(v,S)$ of $G^0$ ($|S|$ even), $\mathcal S(\{c\})$
consists of the maps $c\mapsto(v,S')$ with $|S'|\equiv t(v)$; write
$r_{\{c\}}=\sum_{S'}\beta^c_{S'}[c\mapsto(v,S')]$. A partial isomorphism on $\{c,e^i\}$
sends $c$ to some $(v,S')$ and $e^i$ to the $e^j$ with the same adjacency to $(v,S')$ as
$e^i$ has to $c$; working out both cases ($i=[e\in S]$ adjacent, $i\ne[e\in S]$ not
adjacent) gives flip bit $i+j=[e\in S\triangle S']$. So restriction
$\mathcal S(\{c,e^i\})\to\mathcal S(\{c\})$ is a bijection, $r_{\{c,e^i\}}$ is $r_{\{c\}}$
transported, and compatibility on $\{e^i\}$ gives
$$z_{e,i}=\sum_{S'}\beta^c_{S'}\,[e\in S\triangle S']\qquad(i=0,1).$$
The right side does not depend on $i$, so $z_e:=z_{e,0}=z_{e,1}$, and it is the same for
every gadget vertex $c$ at either end of $e$. Fix one gadget vertex $c_v$ at each $v$ and
sum over $e\in E(v)$:
$\sum_{e\in E(v)}z_e=\sum_{S'}\beta^{c_v}_{S'}|S\triangle S'|\equiv
\sum_{S'}\beta^{c_v}_{S'}(|S|+|S'|)\equiv t(v)$. Summing over $v$, each $z_e$ is counted
twice: $0\equiv\Sigma t=1$, a contradiction. A $\mathbb Z$-linear family reduces mod 2 to
a $\mathbb Z_2$-linear one, and a family in a subpresheaf is one in $\mathcal S$. $\square$

So, for coloured E1 graphs, the free-abelian obstruction sees the twist already on the
cover by sets of size at most two, whatever the degree. The first part of the proof does
not use $\Sigma t=1$, and it gives the converse for single sections as well:

**Corollary 5.7 (single sections on small covers) [proved here, run 2; the argument is
the first auditor's, defect 4, written out].** Assume (H), let $t$ be any charge and let
$\mathcal M$ be as in Theorem 5.6 (it contains $\varnothing$, all singletons, and all
pairs $\{c,e^i\}$ with $c$ a gadget vertex of an end of $e$; for instance
$V(G^0)^{\le k}$, $k\ge2$). For $C\in\mathcal M$ and $s\in\mathcal S(C)$ the following
are equivalent: (i) $s$ extends to an isomorphism $G^0\to G^t$ over $G$; (ii) $s$ is
$\mathbb Z$-extendable on $\mathcal M$; (iii) $s$ is $\mathbb Z_2$-extendable on
$\mathcal M$.

*Proof.* (i)⇒(ii)⇒(iii) as in Theorem 5.3. (iii)⇒(i): let $\{r_U\}$ be a compatible
$\mathbb Z_2$-linear family with $r_C=s$; all coefficient sums are $1$. Define
$z_{e,i}$ and $\beta^c$ as in the proof of Theorem 5.6. That proof, up to the sentence
"Summing over $v$", does not use $\Sigma t$, and gives: $z_e:=z_{e,0}=z_{e,1}=
\sum_{S'}\beta^c_{S'}[e\in S\triangle S']$ for every gadget vertex $c=(v,S)$ at either
end of $e$, and $\sum_{e\in E(v)}z_e\equiv t(v)$ for every $v$. So the edge set
$z=\{e:z_e=1\}$ has $\partial z=t$, and $\varphi_z\colon G^0\to G^t$ is an isomorphism over
$G$ (Lemma 1.4). It agrees with $s$ on $C$. Let $c\in C$; $\{c\}\in\mathcal M$, and
compatibility of $r_C$ and $r_{\{c\}}$ on $\{c\}$ gives that $r_{\{c\}}$ is the single
map $c\mapsto s(c)$. If $c=e^i$, then $z_e=z_{e,i}$ is the flip bit of $s$ at $e^i$, so
$\varphi_z(e^i)=e^{i+z_e}=s(e^i)$. If $c=(v,S)$ and $s(c)=(v,S^*)$, then $\beta^c$ is the
indicator of $S^*$, so $z_e=[e\in S\triangle S^*]$ for $e\in E(v)$, i.e.
$z\cap E(v)=S\triangle S^*$, and $\varphi_z(c)=(v,S\triangle(z\cap E(v)))=(v,S^*)=s(c)$.
$\square$

**[computed]** `checks/T-04_bounded_k_check.py` part 2 (Section 6) and the auditor's
script, part 6: on $V(G^0)^{\le2}$, every section of several small graphs, both total
charges, $\mathbb Z_2$-extendable iff it extends to an isomorphism over $G$.

### 5.4 Conjectures and open points

- **[proved; was the open point "small covers"]** Theorem 5.6. **[computed]** For $C_3$
  ($k\le6$), $C_4$ ($k\le4$) and $K_4$ ($k\le3$), on $V(G^0)^{\le k}$: the empty section
  is $\mathbb Z_2$-extendable for $\Sigma t=0$ at every $k$ tested; for $\Sigma t=1$ it is
  for $k=1$ and is not for every $k\ge2$ tested (`checks/T-04_bounded_k_check.py`).
  Ó Conghaile's Theorem 12 gives a fixed $k$ for his structures, which carry ternary
  relations encoding the group $\mathbb Z_q^{N(x)}$ in each gadget and an order on $G$;
  they are not the graphs of E1, and his proof was not read, so the two statements were
  not compared.
- **[proved; was conjectured in run 1] Single sections on small covers.** Corollary 5.7.
- **[withdrawn in run 2] "Naturality in $t$".** The map $a\mapsto s\cdot a-s$ of run 1 is
  not defined for $a\in\mathcal A_v$ with $v\ne v_0$, does not land in $\mathcal
  F_{\tilde U}$, and is not additive, so the statement was not checkable. What it aimed at
  is already proved: $\Theta(\gamma(s))=\kappa(t)$ (Theorem 5.4) and $\gamma(s)=0$ iff
  $s$ extends (Prop. 16 of the source with Theorem 5.3).
- **[open] Plain graphs.** Remark 1.10: whether $G^0\not\cong G^1$ as uncoloured graphs
  for every $G$ with (H); proved here for cycles (Proposition 1.11(c)).
- **[not proved here; nothing depends on it]** The equality of ordered and alternating
  Čech cohomology (Remark after Lemma 2.2), a standard fact.

---

## 6. Computations

`checks/T-04_twist_note_check.py`, log `checks/T-04_twist_note_check.log`, standard
library only, about 7 seconds. **[computed]** Both scripts were rerun after the run-2
changes; the outputs of A–D are unchanged.

- **A.** For all 30 connected graphs on 2 to 5 vertices (up to isomorphism), every
  charge $t$ and $t'\in\{0,\delta_0\}$: the number of isomorphisms over $G$ from $G^t$ to
  $G^{t'}$, found by a backtracking search that knows only colours and adjacency, equals
  $2^{|E|-|V|+1}$ when $\Sigma t=\Sigma t'$ and $0$ otherwise. 1576 pairs, no exception.
  Supports Lemma 1.5, Theorem 1.7 and Corollary 1.8.
- **B.** Plain (uncoloured) isomorphism $G^0\to G^{\delta_v}$: none found; 132 pairs
  decided non-isomorphic, 5 (all $K_5$) undecided within the budget. Remark 1.10.
- **C.** On the cover $\{X_v\}$, for the 30 graphs above and $K_4$, $K_{3,3}$, $Q_3$,
  Petersen, with $t=0$ and $t=\delta_0$: $\mathbb Z_2$-extendability of every local
  section by Gaussian elimination over GF(2), genuine extendability by enumerating flips.
  Twisted: 0 of 548 sections $\mathbb Z_2$-extendable. Untwisted: $\mathbb
  Z_2$-extendable iff genuinely extendable in 548 of 548. Supports Theorem 5.3 with
  $\mathcal M=\{X_v\}$.
- **D.** `checks/T-04_bounded_k_check.py`, log `checks/T-04_bounded_k_check.log`, under
  one second: on the cover by all subsets of size at most $k$, whether a compatible
  $\mathbb Z_2$-linear family with coefficient sum 1 exists, for $C_3$, $C_4$, $K_4$ and
  $t\in\{0,\delta_0\}$. Exists for $t=0$ at all $k$ tested; for $t=\delta_0$ only at
  $k=1$. Supports Theorem 5.6. Only $\mathbb Z_2$ was computed, not $\mathbb Z$.
- **E (run 2).** For all 30 connected graphs on 2 to 5 vertices: the
  fibre-partition-preserving isomorphisms $G^t\to G^{t'}$, counted as a sum over the
  automorphisms $\psi$ of $\mathrm{Sd}(G)$ of the isomorphisms over $\psi$, for
  $(t,t')\in\{(0,0),(\delta_0,\delta_0),(0,\delta_0)\}$. All are over some
  $\sigma\in\mathrm{Aut}(G)$ iff $G$ is not a cycle; for $C_3,C_4,C_5$ and $t=0$ there are
  24, 32, 40 of them, of which 12, 16, 20 are over some $\sigma$; none exist from $G^0$ to
  $G^{\delta_0}$. Supports Proposition 1.11.
- **F (run 2).** `checks/T-04_bounded_k_check.py` part 2: on $V(G^0)^{\le2}$, for $P_3$,
  $K_{1,3}$, $C_3$, $C_4$, the paw and $K_4$, both total charges, every section on every
  set of size at most 2 (74 to 3317 per case): $\mathbb Z_2$-extendable iff it extends to
  an isomorphism over $G$, no exception. Supports Corollary 5.7. The counts of extendable
  sections (37, 92, 157, 273, 301, 2357 when untwisted; 0 when twisted) are the same as
  those of the auditor's independent script, part 6.

## 7. Corrections and additions to `STATE.md` E1

1. "Isomorphism types over $G$" must mean isomorphisms that respect the projection
   $\pi$ (colours by fibre), or more generally move fibres by an automorphism of $G$
   (Proposition 1.9). For plain graphs only the "if" direction is proved (Remark 1.10).
2. The classification is no longer only "sourced, not read in full": the 1992 paper was
   read in full (run 2). Its Lemma 6.2 is the edge-twist, coloured, minimum-degree-two
   variant. E1's variant has a proof here (derived; the first audit found it complete).
   Isomorphisms that only preserve the fibre partition are over an automorphism of $G$
   unless $G$ is a cycle (Proposition 1.11); the classification holds for them in all
   cases.
3. $H^1(G;\mathcal A)\cong\mathbb Z_2$ is the same for every $t$. E1 should say what the
   *class of $G^t$* is: the class $\kappa(t)$ of the torsor of local isomorphisms from
   $G^0$ (Definition 2.7), equal to $\Sigma t$ (Theorem 2.8); equivalently the connecting
   map of $0\to\mathcal A\to\mathcal L(t)\to\mathbb Z_2\to0$ (Proposition 2.9).
4. The proof sketch for $H^1$ in E1 is correct; it needs $E\ne\varnothing$, and it is
   CFI's "move the twists together".
5. Local triviality, stated precisely: Corollary 3.2 and Proposition 3.3.
6. Q9: a comparison map exists on the gadget cover (Theorems 5.3, 5.4); the free-abelian
   obstruction sees the twist already on the cover by sets of size at most two
   (Theorem 5.6), and on such covers a single section is $\mathbb Z$-extendable iff it
   extends to an isomorphism over $G$ (Corollary 5.7). Open: the plain (uncoloured) case
   (Remark 1.10).
7. Scope: E1's classification and local triviality hold for $|V|=1$; the cohomological
   form needs $|V|\ge2$ (Section 1.1, run 2).

## 8. Novelty

No novelty search was run (issue T-05). Nothing here is claimed to be absent from the
literature. Theorems 5.3, 5.4 and 5.6 are close in spirit to Ó Conghaile's Theorems 8
and 12 and to Abramsky and others' Section 5; how they relate to those proofs was not
checked, since the proofs in Appendices E and F of Ó Conghaile and the proof of
Abramsky and others' Prop. 16 (their reference [2], the full version) were not read.
Corollary 5.7 is in the same position. Sections 1 to 3 are, by the comparison in
Section 4, an exposition of classical material in another variant of the construction.

## 9. Changes after the first audit

The first audit is `ledger/2026-12-07-T-04-auditor-1.md`. Numbers of run 1 are kept; new
statements are Proposition 1.11 and Corollary 5.7. One line per defect, in the audit's
numbering:

1. $|V|=1$: the remark "every statement below holds trivially" is replaced by the
   standing hypothesis (H) and a paragraph saying what holds for $|V|=1$ (Sections 1 and 3)
   and what fails (Section 2); the statements of Section 2 now name their hypotheses.
2. The remark after Proposition 1.9 ("plausible when $\min d\ge2$") was false for every
   cycle; it is replaced by Proposition 1.11 with proof: fibre-partition-preserving
   isomorphisms are over some $\sigma$ iff $G$ is not a cycle, and the classification holds
   for them in all cases. The audit's example was checked by hand and by Part E.
3. The conjecture "naturality in $t$" is withdrawn (Section 5.4), with the reason.
4. The "open" point on single sections over small covers is now Corollary 5.7, with the
   auditor's argument written out and checked by Part F; Section 7 item 6 is updated.
5. Prop. 16 of Abramsky and others: its proof is referred to their reference [2] (arXiv
   1502.03097, "the full version"), not [5]; corrected in Section 5.1, Section 8 and the
   source table. Re-read in the TeX source (the `\cite` key and the bibliography).
6. Theorem 5.4 used Abramsky's Def. 15 and the label $\mathrm{CSC}$ outside their stated
   setting (not flasque, not an empirical model); a paragraph "Scope" now says so, with
   explicit non-flasque sections.
7. Section 4 item 3: an argument is added that every colour-preserving isomorphism of
   CFI's graphs is over some $\sigma\in\mathrm{Aut}(G)$, using the middle colour; item 2
   got an argument for the four-vertex edge part.
8. Theorem 6.4 of the 1992 paper has no colour hypothesis; the colour class size one is
   assumed in its proof, and Corollary 6.5 colours $T_n$. Corrected; Corollary 6.5 was
   re-read on a rendering of p. 18.
9. The 1992 paper is now read in full (pp. 1–20; the reference list not read). Sections
   2–5 contribute the coloured-graph conventions, footnote 3, Theorem 5.2 and
   Observation 5.3, now in Section 4.
10. Small points: Lemma 2.2 now says the identification is for $\mathbb Z_2$-valued
    presheaves; Lemma 5.1 names the two closed gadgets; the "[open]" label on the
    ordered versus alternating Čech complex is replaced by "not proved here, nothing
    depends on it".
