# A-10. The scheme of A-04 and the program of A-07 in Pago's convention, and in two others

Builder note, 7 Dec 2026. First run; corrected in a second run after audit 1
(`ledger/2026-12-07-A-10-auditor-1.md`). The corrections are listed in §9.

**Status.**
- Part 1 (the definitions): **sourced**, read depth given per source.
- Parts 3 and 4 (translation, program, theorem): **derived**. Audit 1 found the proofs
  of §2, F1–F3, L1, L2, L5 complete and L3, L4 complete given A-07. The status on the
  board is the chair's to set.
- Part 5 (the run): **computed**, `checks/A-10_literature_convention.py`, log
  `checks/A-10_literature_convention.log`.
- Part 7 (three other presentations): the definitions **sourced** (read depth in §7);
  Lemma L6 and the verdicts **derived**, not audited; the checks **computed**,
  `checks/A-10_presentations.py`, log `checks/A-10_presentations.log`.
- The theorem rests on A-04 Lemmas A and B (two audits, pass) and on A-07 (under its
  second audit). Everything taken from A-07 is **derived** here.

**Scope of the words.** "Pago's convention" means the CFI graph of Pago 2023 §3 and of
the dissertation §5.1, the only two works whose definition this note read in the first
run. The subscript "lit" ($\mathfrak G^S_{\mathrm{lit}}$, $K^{\mathrm{lit}}$,
$\Pi_{\mathrm{lit}}$) is kept from the first version so that the references of audit 1
stay valid. It denotes Pago's convention and nothing wider. The sources read use at
least three conventions (§1.5): Pago's; the E1 graph (Pakusa, Schalthöfer, Selman 2018;
and Dawar, Richerby, Rossman 2008 without their preorder, a reading of their pp. 3 and 31,
§7.1); and the vector presentation of the 2024 survey.

**Outcome in one paragraph.** Pago's CFI graph over $Q_n$ is the graph of
`STATE.md` E1 with one more edge $\{e_0,e_1\}$ for each base edge, on the same universe,
with the charge given as a set $S$ of odd vertex gadgets. For $n\ge3$ the two graphs are
first-order interdefinable on the same universe without parameters: the extra edges are the
edges between two edge atoms, and the edge atoms are defined by the formula P1 of A-07,
which still works when the extra edges are present (Lemmas L1 to L3). So route (a) of the
issue works. The program of A-07 runs unchanged after one preliminary step and one
substitution in the term $N(x)$. Steps grow by one, active objects by at most one. The
theorem carries over for $n\ge3$ (Theorem A, part 4). At $n=2$ that first step fails: no atom has four
neighbours (computed). The $n=2$ obstruction of E1 does not exist here, because the extra
edge raises the degree of edge atoms to 3. Route (b) uses this. It replaces the first two
modes of A-07 by a uniform definition of edge atoms and pairs, and gives the same theorem
for $n\ge2$, with the step bound raised to $p(N)=N+25$ (Theorem B, derived; computed on
all 16 inputs at $n=2$). The CFI graph of Pakusa, Schalthöfer, Selman 2018 over an
unordered base graph is the E1 graph itself. So is that of Dawar, Richerby, Rossman 2008
without its preorder; this is a reading of their pp. 3 and 31, since they define only the
preordered graph (§7.1). The translation leaves them unchanged for $n\ge3$ (Lemma L6), so $\Pi_{\mathrm{lit}}$ decides
the query on them as well (§7.4, derived; computed for $n=3,\dots,6$). Route (b) does not:
on them it stores no pairs and its output does not depend on the parity (computed). The
2024 survey fixes no presentation for unordered base graphs (printed p. 43), so nothing
there can be translated (§7.3).

## 1. The definitions in the sources

### 1.1 Pago 2023

**Source.** B. Pago, "Lower bounds for Choiceless Polynomial Time via Symmetric
XOR-circuits", arXiv 2302.05426v1. Identifier resolved on 7 Dec 2026 through the arXiv API:
title and sole author match. Local copy `sources/pdf/Pago2023-arXiv2302.05426v1.pdf` and
its TeX source. Page numbers are PDF pages.

**Read depth.** Full text of Section 3 (pp. 8–9) and Section 3.1 (pp. 9–10). Full text of
the start of Section 3.2 (p. 10), the CPT paragraph (p. 6), Theorems 1 and 2 (pp. 3–4), the
statement of Theorem 31 with its proof and the support lemma before it (pp. 21–22), the
first page of Section 7 (p. 43) and Theorem 67 (p. 46). Read in the TeX source and checked
against the PDF text for the page numbers. Other proofs not read.

- **Base graph** (p. 8). An undirected, unordered, connected graph $G=(V,E)$.
- **Twist** (p. 8). A set $S\subseteq V$ of vertices that receive the *odd* gadget. The
  others receive the even gadget. The twist is a charge on vertices, not a twisted edge.
- **Universe** (p. 8). $V(\mathfrak G^S)=\widehat V_S\cup\widehat E$, where
  - $\widehat E=\{e_0,e_1:e\in E\}$, two vertices per edge gadget;
  - $v^*_S=\{v^X: X\subseteq E(v),\ |X|\text{ even}\}$ if $v\notin S$, and the same with
    $|X|$ odd if $v\in S$;
  - $\widehat V_S=\bigcup_vv^*_S$.
- **Relation** (p. 8). One edge relation,
  $$E(\mathfrak G^S)=\{\{v^X,e_i\}: v^X\in\widehat V_S,\ e_i\in\widehat E,\ |X\cap\{e\}|=i\}\ \cup\ \{\{e_0,e_1\}:e\in E\}.$$
  The pair condition is read with $e\in E(v)$, as the next sentence of the source says.
- **The two atoms of a pair are adjacent** (p. 8): the source connects $e_0$ and $e_1$ "to
  ensure that no automorphism of $\mathfrak G^S$ can tear apart the edge-gadgets".
- **No colours, no further vertices** (p. 8): the graphs are unordered, and the edge
  relation is the only relation of the structure.
- **The CFI query** (p. 9). Given a CFI graph $\mathfrak G^S$, output the parity of $|S|$.
  The source states $\mathfrak G^S\cong\mathfrak G^R$ iff $|S|\equiv|R|\bmod2$ for two CFI
  graphs over the same base graph (attributed to Cai, Fürer, Immerman and to Dawar,
  Richerby, Rossman). The source calls this essentially the same as the isomorphism
  problem on these instances.
- **Given as what.** The structure itself: its universe and the one binary relation
  (p. 8). The source adds (p. 10) that a gadget vertex is determined by its neighbourhood,
  so it may pretend that a program uses only sets over $\widehat E$.
- **CPT** (p. 6): "By CPT we always mean Choiceless Polynomial Time with counting."
- **Hypercubes** (Section 7, p. 43). $\mathcal H_n$ has universe $\{0,1\}^n$ and Hamming
  distance one as edges. The source does not distinguish isomorphic CFI structures. It
  considers "the even and the odd CFI-structure over $\mathcal H_n$", written
  $\mathcal H_n^0,\mathcal H_n^1$.
- **The open question** (p. 2): it is open whether the CFI query is CPT-definable on
  unordered instances.

### 1.2 The dissertation

**Source.** B. Pago, *Limitations of choiceless computation*, dissertation, RWTH Aachen,
2023, doi 10.18154/RWTH-2023-08153 (resolved in A-04 §4, not again here). Local copy
`sources/pdf/Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf`. Printed and PDF page
numbers coincide on the pages read.

**Read depth.** Full text (extracted) of pp. 89–92 (Chapter 5 opening and §5.1) and
pp. 96–97 (§5.3).

- **§5.1, p. 90.** The same definition as the 2023 paper, word for word in content:
  $\widehat E$, $v^*_S$ by the parity of $|X|$ and $v\in S$, the same two kinds of edges,
  and the same sentence on connecting $e_0$ and $e_1$.
- **P. 91.** "If not stated otherwise", $\mathfrak G^S$ is unordered: its only relation is
  $E(\mathfrak G^S)$. Ordered or preordered versions add a relation $\prec$, inherited from
  the base graph. The CFI query asks for the parity of $|S|$ (Theorem 5.1.1, the same
  isomorphism statement).
- **P. 92.** "Whether CPT can decide the CFI-query on unordered instances is open,
  however."
- **§5.3, pp. 96–97.** $\mathcal H_n=(\{0,1\}^n,E_n)$. For $S\subseteq\{0,1\}^n$ the
  unordered CFI structure over $\mathcal H_n$ is written $\mathcal H_n^S$. The author
  conjectures that the CFI query on $(\mathcal H_n^S)_{n\in\mathbb N}$ is "a particularly
  hard problem for CPT" (p. 97).
- **P. 89.** The thesis says its CFI graphs differ from the usual presentation in that
  they carry no order.

### 1.3 Cai, Fürer, Immerman 1992, for comparison

**Source.** J.-Y. Cai, M. Fürer, N. Immerman, "An optimal lower bound on the number of
variables for graph identification", Combinatorica 12(4) (1992) 389–410,
doi 10.1007/BF01305232. The DOI was resolved on 7 Dec 2026 through doi.org: title, journal,
volume, pages and the three authors match. Local author copy
`sources/pdf/Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf`.

**Read depth.** Full text of Section 6 from the definition of $X_k$ to Corollary 6.5,
pp. 16–18 of the author copy (the copy's own page numbers). The rest not read.

- **Gadget $X_k$** (p. 16). For a vertex of degree $k$: $2^{k-1}$ middle vertices, and
  pairs $\{a_i,b_i\}$, $1\le i\le k$. Each middle vertex is joined to one vertex of each
  pair and to an even number of the $a_i$.
- **Colours** (p. 16). The middle vertices get a colour of their own. The pairs "should
  be able to recognize their mates". If necessary, add vertices $c_i$ of another colour,
  joined to $a_i$ and $b_i$. In Lemma 6.1 the pair $\{a_i,b_i\}$ gets colour $i$.
- **$X(G)$** (p. 16). $G$ is finite, connected, of minimum degree at least two. Each
  vertex $v$ becomes a copy $X(v)$ of $X_{\deg v}$. Each edge $(v,w)$ gets a pair of $X(v)$
  and a pair of $X(w)$, joined $a$ to $a$ and $b$ to $b$. A coloured $G$ passes its colours
  on.
- **Twist** (p. 16). $\tilde X(G)$ twists one edge: $a$ to $b$ and $b$ to $a$. Lemma 6.2
  (p. 17): with $t$ twisted edges the graph is isomorphic to $X(G)$ iff $t$ is even.
- **Theorem 6.4** (p. 17) uses a base graph with colour class size one, so the CFI graphs
  there are coloured.

### 1.4 What the lower-bound theorems of the 2023 paper assume about the structures

- Theorems 1, 31 and 67 are stated for the CFI graphs $\mathfrak G^S_n$ of Section 3, over
  a family of base graphs, for CPT with counting (pp. 3, 21–22, 46). Theorem 2 (p. 4) is a
  statement about XOR circuits over hypercubes, not about programs.
- They concern hereditarily finite sets over $\widehat E_n$ (p. 10 and throughout).
- They use the automorphism group of the structure, written
  $\mathrm{Aut}_{\mathrm{CFI}}\rtimes\mathrm{Aut}(G)$ for the full CFI graph (Section 3.1,
  p. 10).
- Theorem 31 assumes $\mathcal C^{\mathrm{tw}_n}$-homogeneity of $\mathfrak G^S_n$ for
  tuples of bounded length, and a bound on the CFI-support gap (pp. 21–22). Section 7
  claims both for hypercubes (homogeneity proof in an appendix, not read).
- The program is assumed CFI-symmetric; item 5 and Theorem 67 also assume
  super-symmetric.

### 1.5 Differences among the sources: three conventions, and the 1992 one

The sources read use at least three conventions for the CFI graph over a base graph $G$.
- **(C1) Pago's.** The E1 graph plus the edge $e_0e_1$ for each base edge; unordered; one
  binary relation; twist by a set $S$ of odd vertex gadgets. Pago 2023 §3 and the
  dissertation §5.1 (§1.1, §1.2). Audit 1 reports the same definition in the MFCS 2023
  version and in arXiv 2107.03778; those were not read here.
- **(C2) The E1 graph.** Two atoms per base edge, no edge $e^0e^1$, twist by a set $T$
  of odd vertex gadgets. Pakusa, Schalthöfer, Selman 2018 §3 (pp. 7:6–7:7) define it for
  any connected base graph, with a preorder only when the base graph has one (p. 7:7).
  Dawar, Richerby, Rossman 2008 Def. 1–3 (pp. 6–7) define it only for an ordered base
  graph, with a linear preorder. Their unordered CFI graph, which they name (pp. 3,
  31–32) but do not define, is read here as Def. 3 without the preorder; this is a
  reading (§7.1). Read in the second run (§7.1, §7.2).
- **(C3) The survey's vector presentation.** $\mathrm{CFI}[G,m,\lambda]$ over the
  vocabulary $(N,C,I,\preccurlyeq)$, $N,C$ of arity 4: no edge atoms, every vertex gadget
  even, the twist $\lambda$ on the edges, and an ordered base graph. Dawar and Pago 2024
  §3 (printed pp. 42–43). For unordered base graphs the survey fixes no presentation
  (printed p. 43). Read in the second run (§7.3).
- **The 1992 presentation** differs from (C1) and (C2) in four points: four vertices per
  base edge (two per end) instead of two; twisted edges instead of odd vertex gadgets;
  colours, and possibly extra vertices $c_i$, instead of the edge $e_0e_1$; minimum
  degree two (§1.3). It is not treated in this note.
- The 2023 paper says it follows the notation of Dawar, Richerby and Rossman for
  $\mathfrak G^S$. Against DRR's unordered CFI graph, in the reading of §7.1 (DRR pp. 3,
  31), the two differ exactly by the edge $e_0e_1$. Against the structure DRR define
  (Def. 3), Pago's graph also lacks the preorder $\preccurlyeq$.

In this note, the phrase "Pago's convention" means (C1) only.

## 2. Comparison with `STATE.md` E1

| Item | E1 | Pago (2023 §3; dissertation §5.1) |
| --- | --- | --- |
| Edge atoms | $e^0,e^1$ per edge | $e_0,e_1$ per edge: the same |
| Gadget vertices | one per $X\subseteq E(v)$ with $\lvert X\rvert\equiv t(v)$ | one per $X\subseteq E(v)$ with $\lvert X\rvert\equiv[v\in S]$: the same, with $t=1_S$ |
| Gadget edges | $X$ joined to $e^1$ if $e\in X$, else to $e^0$ | $v^X$ joined to $e_i$ with $i=\lvert X\cap\{e\}\rvert$: the same |
| Edge $e_0e_1$ | absent | **present** |
| Colours, order, extra vertices | none | none |
| Twist | charge $t:V\to\mathbb Z_2$ | set $S$ of odd gadgets: the same as $t=1_S$ |
| Query | total charge $\sum_vt(v)$ | parity of $\lvert S\rvert$: the same |
| Size | $N=2^n(n+2^{n-1})$ | the same universe, the same $N$ |
| Degrees over $Q_n$ | edge atom $2^{n-1}$, gadget vertex $n$ | edge atom $2^{n-1}+1$, gadget vertex $n$ |

So, with $t=1_S$, $\mathfrak G^S_{\mathrm{lit}}=(U,\,R\sqcup M)$, where $(U,R)=\mathfrak G^t$
of E1 and $M=\{\{e_0,e_1\}:e\in E\}$. **Derived here** by comparing the two definitions
line by line as in the table; audit 1 checked the comparison row by row and found it
correct.

## 3. The translation (route (a))

Notation. Pago's input is $(U,R')$ with one symmetric binary relation $R'$.
$N'(x)=\{y\in U:R'(x,y)\}$. E1's relation is $R$, with $N(x)$. (A-07 writes $R(w,A)$ for a
reachability set in P6; in its program that function is called R4 and is unrelated.)

### 3.1 Facts about $\mathfrak G^S_{\mathrm{lit}}$ over $Q_n$ (derived here; complete proof)

- F1. A gadget vertex $v^X$ has exactly $n$ neighbours: one atom of each edge at $v$, and
  nothing else. They are atoms of $n$ distinct edges.
- F2. An edge atom $e_b$, $e=uw$, has as neighbours its mate $e_{1-b}$, and the gadget
  vertices $u^X$, $w^Y$ with $[e\in X]=[e\in Y]=b$. For $n\ge2$ there are $2^{n-2}$ of these
  at each end. Degree $2^{n-1}+1$.
- F3. Two edge atoms are adjacent iff they are the two atoms of one edge. Two gadget
  vertices are never adjacent.

*Proof.* Read off the definition (§1.1). At $u$, fixing $[e\in X]=b$ and the parity of
$|X|$ leaves $2^{n-2}$ choices of $X\subseteq E(u)$ for $n\ge2$. $\square$

### 3.2 Lemma L1 (edge atoms; $n\ge3$; derived here; complete proof)

Let
$$\mathrm{EA}'=\{x\in U:\ \mathrm{Four}'(x)\wedge\exists y,z\in N'(x)\,(y\ne z\wedge N'(y)\cap N'(z)=\{x\})\},$$
where $\mathrm{Four}'(x)$ says that $x$ has four pairwise distinct $R'$-neighbours (an
existential formula). This is the formula P1 of A-07 with $R'$ in place of $R$. For
$n\ge3$, $\mathrm{EA}'=\widehat E$.

*Proof.*
- $x=e_b$, $e=uw$. Its degree is $2^{n-1}+1\ge5$, so $\mathrm{Four}'(x)$ holds. Take
  $y=u^X$ and $z=w^Y$ adjacent to $e_b$ (F2). By F1, $N'(y)$ consists of one atom of each
  edge at $u$, and $N'(z)$ of one atom of each edge at $w$. The only edge at both $u$ and
  $w$ is $e$, and both contain $e_b$. So $N'(y)\cap N'(z)=\{e_b\}$.
- $x=v^X$, $n=3$. Its degree is 3 (F1), so $\mathrm{Four}'(x)$ fails.
- $x=v^X$, $n\ge4$. Take any distinct $y,z\in N'(x)$. By F1, $y=e_b$ and $z=f_c$ with
  $e\ne f$, both at $v$.
  - Mates do not help: $e_{1-b}\in N'(e_b)$, but $e_{1-b}\notin N'(f_c)$ by F2 and F3.
    Likewise for $f_{1-c}$.
  - The common neighbours are the gadget vertices adjacent to both. Since $e\ne f$ share
    only the end $v$, these are the $v^{X'}$ with $[e\in X']=b$, $[f\in X']=c$ and
    $|X'|\equiv[v\in S]$. There are $2^{n-3}\ge2$ of them.
  - So $N'(y)\cap N'(z)\ne\{x\}$, and $x\notin\mathrm{EA}'$. $\square$

### 3.3 Lemma L2 (the translation is exact; $n\ge3$; derived here; complete proof)

Let
$$\varphi(x,y)\ :=\ R'(x,y)\wedge\neg(x\in\mathrm{EA}'\wedge y\in\mathrm{EA}').$$
For $n\ge3$ and every $S\subseteq V(Q_n)$, $\varphi$ defines on $\mathfrak G^S_{\mathrm{lit}}$
exactly the relation $R$ of $\mathfrak G^{1_S}$ of E1, on the same universe. Hence for
every structure $(U,R')\cong\mathfrak G^S_{\mathrm{lit}}$ over $Q_n$, $n\ge3$, the structure
$(U,\varphi^{(U,R')})$ is isomorphic to $\mathfrak G^{1_S}$, by the same bijection.

*Proof.* By §2, $R'=R\sqcup M$. Every edge of $R$ joins a gadget vertex to an edge atom,
so by L1 it is not inside $\mathrm{EA}'$. Every edge of $M$ joins two edge atoms, so it is
inside $\mathrm{EA}'$. So $\varphi$ keeps $R$ and removes $M$. The second sentence holds
because $\varphi$ is a first-order formula without parameters, and isomorphisms preserve
first-order definable relations. $\square$

### 3.4 Lemma L3 (the converse; $n\ge3$; derived, resting on A-07 Lemmas 1 and 2)

On $\mathfrak G^t$ of E1, $n\ge3$, let $\mathrm{EA}$ and $P$ be defined by P1 and P2 of
A-07. Then $R'(x,y)\iff R(x,y)\vee\{x,y\}\in P$ defines $\mathfrak G^S_{\mathrm{lit}}$ with
$S=t^{-1}(1)$.

*Proof.* A-07 Lemma 2 gives $P=M$. With §2, $R\cup P=R'$. $\square$

**Consequences (derived).** For $n\ge3$ the two structures on $U$ define each other by
first-order formulas without parameters. So:
- they have the same automorphism group, as a subgroup of $\mathrm{Sym}(U)$;
- every hereditarily finite object over $U$ has the same orbit in both;
- a program for either convention becomes a program for the other, by substituting the
  defining formula for the input relation.

In particular, the description of $\mathrm{Aut}$ in Pago 2023 §3.1 and the one in A-04 §1
describe the same group for $n\ge3$. That A-04 §1 is right rests on A-07 Lemmas 1 to 3.

### 3.5 The program $\Pi_{\mathrm{lit}}$ (derived)

Start from the program $\Pi$ of A-07 §4. Make two changes.
1. **An added first mode M0.** It fires
   $\mathrm{EA0}:=\{x\in\mathrm{Atoms}:\mathrm{Four}'(x)\wedge\exists y,z\in N'(x)\,(y\ne z\wedge N'(y)\cap N'(z)=\{x\})\};\ \mathrm{mode}:=\mathrm{M1}$.
   - The initial value of `mode` is $\emptyset$ (BGS §4.7: every dynamic function starts
     empty). So M0 takes the constant $\emptyset$, and the 15 mode constants of A-07
     (M1 to M12, M13a, M13b, M14) are renamed.
   - **The renaming, fixed.** A-07 §1 now fixes $\mathrm{M1}=\emptyset$ and takes the
     von Neumann ordinals in the order of its code: $\mathrm{M1}=0$, $\mathrm{M2}=1$, …,
     $\mathrm{M12}=11$, $\mathrm{M13a}=12$, $\mathrm{M13b}=13$, $\mathrm{M14}=14$ (read in
     the A-07 note as it stood at 17:16 on 7 Dec 2026). The renaming is the shift
     $k\mapsto k+1$ on these ordinals, and M0 takes $0=\emptyset$. So the modes of
     $\Pi_{\mathrm{lit}}$ are the ordinals $0,\dots,15$, all distinct.
   - EA0 is an added nullary dynamic function.
2. **One substitution.** In A-07 the input relation occurs only inside the term
   $N(x)=\{y:y\in\mathrm{Atoms}:R(x,y)\}$. Four, $M$ and the rules M1 to M5 use $N$ (A-07
   §3 and §4; read there, not re-derived). Replace it by
   $$N(x):=\{y:y\in\mathrm{Atoms}:\ R'(x,y)\wedge\neg(x\in\mathrm{EA0}\wedge y\in\mathrm{EA0})\}.$$

Nothing else changes. No choice and no counting is added: M0 uses only the input
relation, comprehension, equality and the Boolean operations.

**Lemma L4 (the runs agree).** Let $n\ge3$ and $(U,R')\cong\mathfrak G^S_{\mathrm{lit}}$
over $Q_n$. Let $R=\varphi^{(U,R')}$. For every $s\ge0$, the state of $\Pi_{\mathrm{lit}}$
on $(U,R')$ after $s+1$ steps agrees with the state of $\Pi$ on $(U,R)$ after $s$ steps on
every dynamic function of $\Pi$, up to the renaming of the mode constants.

*Proof.* After M0, $\mathrm{EA0}=\mathrm{EA}'=\widehat E$ by L1, and it is never written
again. Then for atoms $x,y$ the substituted formula holds iff $\varphi(x,y)$ holds, iff
$R(x,y)$ (L2). For non-atoms both sides are false: input relations hold of atoms only
(BGS §4.2), and $y$ ranges over Atoms anyway. So the substituted $N(x)$ and the original
$N(x)$ of $\Pi$ on $(U,R)$ have the same value in every state, for every $x$. All other
terms of $\Pi$ are the same. By induction on $s$, every term and guard has the same value
in corresponding states, so the same updates fire. The renamed mode constants are
compared through the renaming. $\square$

**Cost (derived).**
- Steps: one more than A-07, so $5n+\lceil\log_2(n-1)\rceil+16$. This is at most $N$ for
  $n\ge3$ (32 against 56 at $n=3$).
- Active objects. EA0 equals the set EA that A-07 stores at M1, so it adds no object.
  By L4 the values of every dynamic function of $\Pi$ agree, so the only other source of
  new objects is the value of `mode`.
  - M0's constant is $0=\emptyset$, which is always active. It adds nothing.
  - Under the shift, the mode values of $\Pi_{\mathrm{lit}}$ are $0$ and the $k+1$ for
    the mode values $k$ of $\Pi$'s run. Let $m$ be the largest of the latter. It is
    active in $\Pi$'s run, and every $j<m$ is an element of the ordinal $m$, so it is
    active there too. So every value $k+1\le m$ is active in $\Pi$'s run already. The
    only mode constant that can be new is $m+1=m\cup\{m\}$.
  - So the count is at most A-07's count plus one. The argument uses one property of the
    encoding: every constant lies in the transitive closure of each later one. The von
    Neumann ordinals have it. For an encoding without it the shift can add more than one
    object, but at most the 15 shifted constants and their transitive closures, a number
    that does not depend on $n$; the bound $20N^2$ below has a slack of more than $40000$
    at $n=3$. Audit 2 computed the difference as exactly one object, both for the von
    Neumann shift and for a chain encoding, $n=3,\dots,6$
    (`checks/audit2_A-10_independent.log`, Q3).
  - A-07 §5.2 gives at most $20n^25^n$, and $20n^25^n<20N^2$ for $n\ge3$: at $n=3$,
    $22500<62720$; for $n\ge4$ by A-07's $4n^2\le3.2^n$ and $N^2>16^n/4$.
  - Both sides are integers, so the count stays at most $20N^2$.
- Work (A-07 §5.3, the naive cost $W$). M0 costs about what M1 costs. The substituted $N(x)$ adds
  two membership tests and a lookup per element, so each evaluation costs a constant
  factor more. $W$ stays $\Theta(N^3\log N)$. Not part of the theorem.

### 3.6 The range of $n$ re-examined

- **$n\ge3$.** L1 to L4 hold. The A-07 lemmas then apply to $(U,R)$, which is an E1 input.
- **$n=2$.** Degrees in Pago's graph: edge atoms 3, gadget vertices 2 (F1, F2;
  computed). No atom has four neighbours, so $\mathrm{EA0}=\emptyset$ (computed). **Route
  (a) fails at its first step, M0.** Then $\varphi=R'$, and the A-07 preprocessing
  receives a graph with the pair edges still in it.
  - The obstruction of E1 at $n=2$ does not exist here. E1 at $n=2$ is 2-regular, and edge
    atoms cannot be told from gadget vertices (A-07 §2). Here they have degrees 3 and 2,
    so "has three distinct neighbours" separates them.
  - A-07 Lemma 2 (pairs by $M(x)=M(y)$) also fails at $n=2$ in E1. In Pago's
    convention it is not needed: the pairs are the $R'$-edges between edge atoms (F3).
    Route (b), §3.7, uses both facts.
- **$n=1$.** $Q_1$ has minimum degree one, outside the hypothesis of the 1992 paper. The
  even and odd structures still differ (degree sequences $\{3,1,1,1\}$ and
  $\{2,2,1,1\}$). For a fixed $n$ the query is a finite problem, decided by one
  first-order sentence. $n=1$ is not treated further.
- **Automorphisms.** For $n\ge3$ they are equal in the two conventions (L3). At $n=2$ they
  differ.
  - In E1 the graph is 2-regular: one 16-cycle if $|S|$ is odd, two 8-cycles if $|S|$ is
    even (computed, all 16 charge sets, `checks/A-10_presentations.log`, P5). Along each
    cycle edge atoms and gadget vertices alternate, since every edge joins one of each.
    So the rotation of every cycle by one step is an automorphism that maps each edge atom
    to a gadget vertex (computed, 16 of 16).
  - In Pago's graph no automorphism does, since the degrees differ.

### 3.7 Route (b): a uniform preprocessing for $n\ge2$

**The change.** In A-07's program, replace M1 and M2, and nothing else:
- M1: $\mathrm{EA}:=\{x\in\mathrm{Atoms}:\ \psi'(x)\wedge\mathrm{Three}'(x)\wedge(\mathrm{Four}'(x)\vee\neg\exists w\in\mathrm{Atoms}\ \mathrm{Four}'(w))\}$;
  mode := M2.
  - $\psi'(x)$ is $\exists y,z\in N'(x)\,(y\ne z\wedge N'(y)\cap N'(z)=\{x\})$.
  - $\mathrm{Three}'$ and $\mathrm{Four}'$ say that there are three, or four, pairwise
    distinct $R'$-neighbours. Both are existential formulas, not counts.
- M2: $P:=\bigcup\{\{\mathrm{Pair}(x,y):y\in N'(x):y\in\mathrm{EA}\wedge y\ne x\}:x\in\mathrm{EA}\}$;
  $\mathrm{GV}:=\mathrm{Atoms}\setminus\mathrm{EA}$; mode := M3.
- $N(x)$ in M4 and M5 is applied only to $g\in\mathrm{GV}$. There it is read as $N'(g)$.

**Lemma L5 ($n\ge2$; derived here; complete proof).** On $\mathfrak G^S_{\mathrm{lit}}$ over $Q_n$,
$n\ge2$: $\mathrm{EA}=\widehat E$, $P=M$ (the pairs), $\mathrm{GV}$ is the set of gadget
vertices, and $N'(g)=N(g)$ for $g\in\mathrm{GV}$, where $N$ is taken in $\mathfrak G^{1_S}$
of E1.

*Proof.*
- $\psi'$ holds at every edge atom for $n\ge2$: the proof of L1, first bullet, needs one
  gadget vertex at each end adjacent to $e_b$, and there are $2^{n-2}\ge1$ (F2).
- $n=2$. Degrees are 3 and 2 (F1, F2), so no atom satisfies $\mathrm{Four}'$ and the last
  conjunct is true everywhere. $\mathrm{Three}'$ holds exactly at the edge atoms.
- $n=3$. Edge atoms have degree 5, so some atom satisfies $\mathrm{Four}'$, and the last
  conjunct is $\mathrm{Four}'(x)$. Gadget vertices have degree 3 and fail. Edge atoms
  satisfy all three conjuncts.
- $n\ge4$. The last conjunct is again $\mathrm{Four}'(x)$. Gadget vertices fail $\psi'$
  (L1, third bullet). Edge atoms satisfy all conjuncts.
- $P=M$ by F3. A gadget vertex has no $M$-edge, so $N'(g)=N(g)$. $\square$

**What follows (derived).**
- For $n\ge3$: after M2 the stored EA, P and GV are the very sets that A-07 stores on the
  E1 graph $(U,R)$, $R=\varphi^{(U,R')}$ (A-07 Lemmas 1, 2 and L5). From M3 on the program
  reads the input only through $N(g)$, $g\in\mathrm{GV}$. So the run is the run of A-07 on
  $(U,R)$, step for step, with the same mode constants. Steps and active objects are those
  of A-07 exactly.
- For $n=2$: from M3 on the run is that of A-07's M3–M14 on the E1 graph at $n=2$, started
  with the right P and GV. A-07's theorem does not cover this, because its range is
  $n\ge3$. But the proofs of A-07 Lemmas 3 to 8 and Fact S, and of A-04 Lemmas A and B,
  do not use $n\ge3$, as I read them: Lemma 3 and Lemma 4 are stated for $n\ge2$; Lemmas 5,
  6 and Fact S are coordinate arguments; Lemmas A, B and 7 are inductions on dimension;
  Lemma 8 is a check mode by mode.
  Only Lemmas 1 and 2 need $n\ge3$, and route (b) replaces them. This reading is
  **derived and not audited**. At $n=2$ the step count is $5\cdot2+0+15=25$: the squaring
  of M7 stops at once, since the $\mathrm{Opp}$-graph of each direction is $Q_1$.
- The active-object bound $20N^2$ at $n=2$ is computed only (A-07's row bounds are
  derived for $n\ge3$).

## 4. The theorem in Pago's convention

**Theorem A (derived; route (a)).** Let $K^{\mathrm{lit}}$ be the class of finite structures $(U,R')$,
with $U$ a set of atoms and $R'$ one symmetric binary relation, that are isomorphic to
$\mathfrak G^S$ of Pago 2023 §3 (dissertation §5.1) over $Q_n$, for some $n\ge3$ and some
$S\subseteq\{0,1\}^n$. Nothing else is given: no colour, no order, no gadget partition.
Let $K_0^{\mathrm{lit}}$ hold the structures with $|S|$ even and $K_1^{\mathrm{lit}}$ those
with $|S|$ odd. Then:
- the program $\Pi_{\mathrm{lit}}$ of §3.5 is a rule of the model of BGS §4, without the
  counting function;
- on every input in $K^{\mathrm{lit}}$ it halts after exactly
  $5n+\lceil\log_2(n-1)\rceil+16$ steps, with every action consistent, and with Output
  true iff $|S|$ is even;
- at most $20N^2$ objects are active, $N=|U|=2^n(n+2^{n-1})$;
- with $p(N)=N$ and $q(N)=20N^2$, the triple $(\Pi_{\mathrm{lit}},p,q)$ accepts
  $K_0^{\mathrm{lit}}$ and rejects $K_1^{\mathrm{lit}}$ in the sense of BGS §5.1 (p. 17);
- so $(K_0^{\mathrm{lit}},K_1^{\mathrm{lit}})$ is $\widetilde{\mathrm{CPTime}}$ separable.

**Pago's notion of CPT (not verified here).** Pago 2023 (pp. 6–7) means by CPT
Choiceless Polynomial Time with counting. It sketches CPT as BGS-logic: a program with
one polynomial $p$ that bounds both the number of steps and the total size of the
transitive closures of the stages. It says that several slightly different definitions
in the literature "all essentially describe the same concept" (p. 7). Theorem A is stated
for the PTime programs of BGS 1999 §5.1, without counting. That it yields a CPT sentence
in Pago's form, with one polynomial and with Pago's size measure in place of the count of
active objects, is not shown here. It is plausible, since a program without counting is
a program with counting and both bounds are polynomial in $N$, but the transfer between
the two models was not checked.

*Proof.* Let $(U,R')\in K^{\mathrm{lit}}$ with parameters $n,S$. By L2,
$(U,\varphi^{(U,R')})\cong\mathfrak G^{1_S}$ of E1, over $Q_n$ with $n\ge3$. So it lies in
$K$ of A-07 §8, and in $K_0$ iff $|S|$ is even, since $\sum_v1_S(v)=|S|$. By L4 the run of
$\Pi_{\mathrm{lit}}$ is the run of $\Pi$ on it, after one step. The A-07 Theorem then gives
halting, output, consistency, the step count plus one, and the active objects plus at most
one (§3.5, Cost). $\square$

**Theorem B (derived; route (b)).** Let $K^{\mathrm{lit}}_{\ge2}$ be defined as
$K^{\mathrm{lit}}$ but with $n\ge2$. The program of §3.7 (A-07 with M1 and M2 replaced)
uses no counting. On every input in $K^{\mathrm{lit}}_{\ge2}$ it halts after exactly
$5n+\lceil\log_2(n-1)\rceil+15$ steps with Output true iff $|S|$ is even. For $n\ge3$ its
active objects are exactly those of A-07's run on the translated E1 input, so at most
$20N^2$.

*Proof.* For $n\ge3$: L5 and the first consequence in §3.7, then the A-07 Theorem. For
$n=2$: L5 and the second consequence in §3.7, which rests on a reading of the A-07 and
A-04 proofs at $n=2$. $\square$

**The bounds at $n=2$.** There $N=16$ and the run takes 25 steps, so the step bound
$p(N)=N$ of A-07 **fails** at $n=2$. With $p(N)=N+25$ it holds for all $n\ge2$, since
$5n+\lceil\log_2(n-1)\rceil+15\le N$ for $n\ge3$. The active objects at $n=2$ are
computed in §5 and lie below $q(N)=20N^2=5120$. With these $p,q$ the triple is a PTime
program on $K^{\mathrm{lit}}_{\ge2}$ that separates the two parities (derived).

**Which parts are which.**

| Part | Status |
| --- | --- |
| A-04 Lemmas A, B, the Theorem of A-04 §3.2, the gluing | audited, pass, two audits |
| A-07 Lemmas 1 to 8, Fact S, the program, the step and object counts, the A-07 Theorem | derived; first audit done, second audit running |
| §1 (the definitions) | sourced, read depth in §1 |
| §2 (comparison), F1–F3, L1, L2 | derived here (complete proofs); audit 1 found them complete |
| L3 and its consequences | derived here; rests on A-07 Lemmas 1, 2 |
| §3.5 (program, L4, cost) | derived here; rests on A-07 §3–§5; the "+1 object" rests on the von Neumann encoding of the mode constants fixed in A-07 §1 |
| §3.6 (range) | the $n=2$ failure of route (a) and the $n=2$ cycle structure of E1 computed; the rest derived |
| L5 | derived here (complete proof); audit 1 found it complete |
| §3.7 consequences, Theorem B | derived; for $n=2$ rests on my reading that the A-07 and A-04 proofs do not use $n\ge3$; computed for all 16 inputs at $n=2$ |
| Theorem A | derived; it holds if A-07's Theorem holds (L1, L2, L4 were found complete by audit 1) |
| Transfer to Pago's BGS-logic form of CPT | not verified (see after Theorem A) |
| §7 (other presentations): definitions | sourced, read depth in §7 |
| §7: L6, the verdicts, $\Pi_{\mathrm{lit}}$ on E1 inputs | derived, not audited; computed for $n\le8$ (L6) and $n\le6$ (runs) |

The status on the board is set by the chair, not by this table.

## 5. The run (computed)

`checks/A-10_literature_convention.py`, log `checks/A-10_literature_convention.log`. Plain
Python, seed fixed, run with `python3 -I checks/A-10_literature_convention.py 2 3 4 5 6`,
about 150 s (132 s of it at $n=6$).

**What it does.**
- A generator builds $\mathfrak G^S_{\mathrm{lit}}$ over $Q_n$ from the text of §1.1. Atoms
  are opaque objects hashed by identity, created in random order. The edge list is
  shuffled. Labels are kept for the checks only.
- The translation T computes EA0 and $\varphi$ from $(U,R')$ alone.
- It imports, without changing them, the reference procedure
  `checks/audit_A-04_impl_procedure.py` and the A-07 state machine
  `checks/A-07_bgs_program.py`.

**Checks per input** (charges random, both parities):
- C1: EA0 is the set of edge atoms; the removed edges are exactly the $e_0e_1$ edges; and
  $\varphi$ equals the E1 graph for $t=1_S$, built separately on the same atoms from the
  text of E1.
- C2: the reference procedure on T$(U,R')$ gives the right output.
- C3: its objects $\nu_C$, the points, and the set of all built objects equal those of the
  reference procedure run on the directly built E1 graph.
- C4: the A-07 state machine with M0 prepended and $N$ substituted (subclass `RunLit`).
  - Checked: right output; every $\mathrm{nu}(C)$ and $\mathrm{pts}(\beta)$ equal to the
    reference; steps against the formula plus one; TheUnique failures and clashes.
  - Its active objects are compared with the A-07 run on the E1 graph. The mode constant
    of M0 is not modelled, so this compares everything except that one object.
- C5 (for $n\le5$): renaming. A fresh random bijection $\sigma$ of the atoms is applied to
  $(U,R')$. The translated procedure on the renamed input builds exactly $\sigma$ of the
  objects built before.
- C6: L3. The pairs defined by A-07 P2 on the E1 graph, added as edges, give $R'$ exactly.
- C7: route (b) (subclass `RunLitB`, §3.7) on the same inputs. Checked: right output,
  objects equal to the reference, steps equal to the A-07 formula, active objects equal to
  the A-07 run on the E1 graph, no TheUnique failure, no clash.
- At $n=2$: the degrees, EA0, and route (b) on all 16 charge sets $S\subseteq V(Q_2)$,
  each also run on a renamed copy. The renaming check maps every $\mathrm{nu}(C)$ through
  $\sigma$. At $n=2$ there is no reference procedure to compare with: its preprocessing is
  that of E1, which fails at $n=2$.

**Route (a)** (C1 to C6), with C7 for route (b) on the same inputs:

| $n$ | $N$ | degrees (edge atom, gadget) | inputs | C1 | C2 | C3 | C4 | steps (= A-07 + 1) | active objects (equal to A-07 on E1) | C5 | C6 | C7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 16 | 3, 2 | 1 | EA0 $=\emptyset$: route (a) fails | – | – | – | – | – | – | – | see below |
| 3 | 56 | 5, 3 | 8 | 8 | 8 | 8 | 8 | 32 | 480, 486 | 8 | 8 | 8 |
| 4 | 192 | 9, 4 | 4 | 4 | 4 | 4 | 4 | 38 | 2248, 2256 | 4 | 4 | 4 |
| 5 | 672 | 17, 5 | 2 | 2 | 2 | 2 | 2 | 43 | 10090, 10100 | 2 | 2 | 2 |
| 6 | 2432 | 33, 6 | 2 | 2 | 2 | 2 | 2 | 49 | 44398, 44410 | not run | 2 | 2 |

**Route (b) at $n=2$:** EA is the set of edge atoms in 16 of 16 inputs. The output is right
for all 16 charge sets. Every run takes 25 steps, the A-07 formula. There are no TheUnique
failures and no clashes. Renaming maps every $\mathrm{nu}(C)$ exactly in 16 of 16. Active
objects: 106 or 110, against $20N^2=5120$.

TheUnique failures 0 and clashes 0 in every run. The active objects equal those of the A-07
run on the E1 input in every case (difference 0). $n=7$ was not run: the A-07 machine
takes about 10 minutes there.

**What this shows and what it does not.** It checks L1, L2, L3 and L5 on these
instances. It also checks that the existing procedure and program, after the
translation, behave as on E1 inputs. Small cases prove nothing for all $n$. The proofs of
L1 to L5 are what carry the claim.

## 6. What this does and does not give for the question as the sources state it

**It gives, if the audits pass.** Pago 2023 (p. 2) and the dissertation (p. 92) ask
whether CPT decides the CFI query on unordered instances. For hypercubes the dissertation
conjectures that the query on $(\mathcal H_n^S)$ is particularly hard for CPT (p. 97).
Theorem A is stated for those structures, exactly as §1.1 defines them, for $n\ge3$:
unordered, one relation, the $e_0e_1$ edge present. Theorem B extends it to $n\ge2$.
With L3, Pago's convention and E1 are equivalent for CPT over $Q_n$, $n\ge3$. By §7 the
E1 graph is also the CFI graph of Pakusa, Schalthöfer, Selman 2018 over an unordered base
graph, and that of Dawar, Richerby, Rossman 2008 without its preorder (a reading of DRR
pp. 3 and 31, §7.1), and $\Pi_{\mathrm{lit}}$ decides the query on it too. So for
conventions (C1) and (C2) of §1.5 the convention is no longer a gap between the
repository's result and the question about hypercubes as Pago 2023 §7 and the
dissertation §5.3 (pp. 97, 113, as audit 1 reports p. 113) state it.

**Where this stops.**
- The 2024 survey states the hypercube question (printed p. 54) without a fixed
  presentation for unordered base graphs (printed p. 43; §7.3). Its formal presentation
  (C3) needs an ordered base graph. So for the survey's wording the gap is not "closed";
  there is no fixed structure to close it on.
- A presentation in the style of the 1992 paper (four vertices per base edge, a–a and
  b–b edges, mates told apart by colours or by extra vertices $c_i$) is not treated. No
  translation of it to E1 is in the repository.
- Pago CSL 2021 (arXiv 2401.07147v1), which the survey cites for the hypercube question,
  was not read here. Audit 1 reports (p. 5) that it fixes no definition and refers to the
  1992 paper.

**It does not give.**
- **Not fully audited.** A-07 is under its second audit. This note passed audit 1 with
  defects; the corrections (§9) and the new §7 are not audited. The theorem is derived
  and conditional on the A-07 Theorem.
- **No claim about other base graphs.** The general question for unordered CFI graphs
  over arbitrary base graphs is untouched.
- **No contradiction with the lower bounds read.** Pago 2023 Theorems 1, 31 and 67 assume
  a CFI-symmetric program. A-04 §4 (check 7, computed) found that the scheme's objects
  fail condition (1) of the source's Def 17 at even dimensions. That comparison was made
  in E1. By L3 the objects and the automorphism group are the same in Pago's
  convention, so it carries over. It was not re-checked against the "necessary" clause of
  Def 19 (A-04 §8).
- **The sources read lean the other way, or leave it open.** The dissertation's
  conjecture (p. 97) and the CSL 2021 abstract (A-08 §2.1) lean towards hardness. The
  2024 survey says that a CPT definition of the CFI query over unordered base graphs
  "seems presently out of reach and may well not be true" (printed p. 53), and that
  whether the hypercube instance "beats CPT as a whole is unknown so far" (printed
  p. 54). That is a reason for close scrutiny of A-04 and A-07, not evidence either way.
- **No novelty claim.** Whether the result is known is the subject of A-08. Rule 6
  applies, and the owner decides.

## 7. Three other presentations: Dawar, Richerby, Rossman 2008; Pakusa, Schalthöfer, Selman 2018; the 2024 survey

Added in the second run, after audit 1 (D1, D2). Text was extracted with Ghostscript
(`txtwrite`); the definition pages of DRR (pp. 6–7) and of the survey (printed p. 42)
were also read as rendered page images.

### 7.1 Dawar, Richerby, Rossman 2008 (DRR)

**Source.** A. Dawar, D. Richerby, B. Rossman, "Choiceless polynomial time, counting and
the Cai–Fürer–Immerman graphs", Annals of Pure and Applied Logic 152(1–3) (2008) 31–50,
doi 10.1016/j.apal.2007.11.011. The DOI was resolved on 7 Dec 2026 through doi.org: title,
three authors, journal, volume, issue and pages match. Local copy: the author copy
`sources/pdf/Dawar-Richerby-Rossman-2008-CPT-CFI-authorcopy.pdf`, marked "Preprint
submitted to Elsevier Science, 13 August 2007". Page numbers are the copy's own, which
equal the PDF pages. The copy was not compared with the published version.

**Read depth.** Full text of §3 (pp. 6–7: Definitions 1–3, the maps $\rho_H$,
Proposition 4); the introduction on p. 3; the first paragraph of §5 (p. 12); the remark
after Corollary 41 and §9 (pp. 31–32). The rest not read.

**The presentation.**
- Def. 1 (p. 6). $G=(V,E)$ connected with at least two vertices.
  $\widehat V=\{v^X:v\in V,\ X\subseteq E(v)\}$, $\widehat E=\{e^0,e^1:e\in E\}$, new atoms.
  $G^*$ has universe $\widehat V\cup\widehat E$ and the edges $\{v^X,e^1\}$ for $e\in X$ and
  $\{v^X,e^0\}$ for $e\in E(v)\setminus X$.
- Def. 2 (p. 6). For an *ordered* base graph $(V,E,\le)$, the structure is
  $(G^*,\preccurlyeq)$ with a linear preorder: $v^X\preccurlyeq w^Y$ iff $v\le w$; every
  $v^X$ below every $e^i$; $e^i\preccurlyeq f^j$ iff $e\le f$ in the lexicographic order.
- Def. 3 (p. 7). For $T\subseteq V$: $v^T$ is the set of $v^X$ with $|X|$ odd if $v\in T$
  and even if $v\notin T$. The CFI graph is the substructure induced on
  $\widehat E\cup\bigcup_vv^T$. It is even iff $|T|$ is even.
- Unordered. The paper defines only the preordered version. On p. 3 it says that the
  construction gives, "for each finite connected graph $G$ with at least two vertices, a
  pair of graphs" $G^0,G^1$, and that "for ordered graphs $G$" these "are equipped with a
  linear pre-order". It says that its lower bounds "continue to apply in the absence of
  the pre-order" (p. 31), and leaves open the parity of "unordered CFI graphs"
  (pp. 31–32). I read the unordered CFI graph as Def. 3 without $\preccurlyeq$: the
  subgraph of $G^*$ induced on $\widehat E\cup\bigcup_vv^T$. The paper gives no separate
  definition; this is a reading, supported by pp. 3 and 31. Audit 2 found it correct.

**Differences.**
- From E1: none, for the unordered version as read above (pp. 3, 31). Its universe is
  that of E1 with $t=1_T$. Its
  edges inside that universe join $v^X$ to $e^1$ for $e\in X$ and to $e^0$ for the other
  edges at $v$, which is the edge rule of E1. Computed for $n=2,\dots,8$ (P1). The ordered
  version adds one binary relation $\preccurlyeq$, which makes it a different problem
  (DRR solve it in CPT).
- From Pago's: no edge $e^0e^1$. Otherwise the same universe, gadgets and twist.

### 7.2 Pakusa, Schalthöfer, Selman 2018 (PSS)

**Source.** W. Pakusa, S. Schalthöfer, E. Selman, "Definability of Cai-Fürer-Immerman
problems in Choiceless Polynomial Time", ACM Transactions on Computational Logic 19(2)
(2018), Article 7, 27 pp., doi 10.1145/3154456. The DOI is printed on the copy and was
resolved on 7 Dec 2026 through doi.org: title, three authors, journal, volume and issue
match. Local copy: the published version,
`sources/pdf/Pakusa-Schalthoefer-Selman-2018-definability-CFI-CPT-TOCL19-published-ACM.pdf`.
Page numbers are the printed article pages $7{:}n$. The CSL 2016 version, which audit 1
read, was not read here.

**Read depth.** Full text of the abstract (p. 7:1), the contributions on p. 7:4, the end
of §2 and all of §3 (pp. 7:5–7:7), and the opening of §6 with Theorem 6.1
(pp. 7:11–7:12). The rest not read.

**The presentation (§3, pp. 7:6–7:7).**
- $G=(V,E)$ undirected and connected. A graph $\mathbf G$ has, for each $v$, the vertex
  gadget $v^*=\{v^X:X\subseteq E(v)\}$ and, for each $e$, the edge gadget
  $e^*=\{e^0,e^1\}$. Its edges are $\{v^X,e^1\}$ for $e\in X$ and $\{v^X,e^0\}$ for
  $e\in E(v)\setminus X$.
- For $T\subseteq V$: $v^*_T$ is the set of $v^X$ with $|X|$ odd if $v\in T$ and even
  otherwise. $G^T$ is the subgraph of $\mathbf G$ induced by $\widehat E\cup\bigcup_vv^*_T$.
  It is even iff $|T|$ is even.
- The order is optional: "If $G$ is preordered by $\preccurlyeq$, then $\preccurlyeq$
  induces an order on" the CFI graph "in the obvious way" (p. 7:7). The class of CFI
  graphs over a class $\mathcal C$ is the class of all $G^T$, $G\in\mathcal C$ (p. 7:7).
  §6 (p. 7:11) applies the construction to "classes of graphs that do not possess any
  order".

**Differences.**
- From E1: none, for an unordered base graph. The same universe and edges with $t=1_T$.
  Computed with the DRR generator, since the two texts give the same construction (P1).
- From Pago's: no edge $e^0e^1$.

### 7.3 Dawar and Pago, the 2024 survey

**Source.** A. Dawar, B. Pago, "A logic for P: are we nearly there yet?", ACM SIGLOG News
11(2) (April 2024) 35–60, doi 10.1145/3665453.3665459. The DOI was found through the
Crossref search API and resolved through doi.org on 7 Dec 2026: title, both authors,
venue, volume, issue and pages match. Local copy: the whole issue,
`sources/pdf/SIGLOG-News-11-2-April-2024-issue-with-Dawar-Pago-logic-for-P.pdf`. Printed
page $=$ PDF page $-3$. Printed pages are cited.

**Read depth.** Full text of the title page and abstract (p. 35), printed pp. 39–44
(the end of §1, §2, §3 with the construction and Lemma 3.2, the start of §4) and printed
pp. 51–55 (§6 from the semantics of BGS-logic to the start of §6.2). The rest not read.

**The presentation (§3, printed pp. 42–43).** Taken from Dawar et al. 2023, which was not
read.
- An ordered base graph $G=(V,E,\le)$, an integer $m\ge2$, and $\lambda:E\to\mathbb Z_m$.
  The vocabulary is $\chi=(N,C,I,\preccurlyeq)$: $N,C$ of arity 4, $I,\preccurlyeq$
  binary. "The structures we construct are not graphs."
- Universe $B=\biguplus_vB_v$, with $B_v=\{\vec a\in\mathbb Z_m^{N_G(v)}:\sum\vec a=0\}$.
  There are no edge atoms.
- $\vec a\preccurlyeq\vec b$ for $\vec a\in B_u$, $\vec b\in B_v$ iff $u\le v$.
- $N$ and $C$ code the binary relations $N_{u,v}=\{(\vec a,\vec b)\in B_u^2:\vec a(v)=\vec b(v)\}$
  and $C_{u,v}=\{(\vec a,\vec b)\in B_u^2:\vec a(v)+1=\vec b(v)\}$ into arity 4, through the
  order on $V$.
- $I=\{(\vec a,\vec b)\in B_u\times B_v:(u,v)\in E,\ \vec a(v)+\vec b(u)=\lambda(u,v)\}$.
  The twist sits on the edges.
- Lemma 3.2: $\mathrm{CFI}[G,m,\lambda]\cong\mathrm{CFI}[G,m,\mu]$ iff
  $\sum_e\lambda(e)=\sum_e\mu(e)$, for connected ordered $G$.

**Unordered base graphs: no presentation is fixed.**
- Printed p. 43: "we can define a similar construction starting from any graph, without
  an order", but "the details are not needed here".
- Printed p. 52, on DRR's algorithm: its CFI graphs "are again the classical ones from
  [Cai et al. 1992], which have edge and vertex gadgets"; and "the construction from [Cai
  et al. 1992] also works with preorders or no order at all".
- Printed p. 54: the hypercube question, "the CFI query over unordered hypercubes",
  citing Pago 2021 and Pago 2023. No structure is defined there.
- Remark. DRR's definition (§7.1) has two atoms per base edge, not the four of the 1992
  paper (§1.3). So "the classical ones" on p. 52 does not choose between (C2) and the 1992
  presentation.

**Differences of the ordered presentation, $m=2$, over $Q_n$.**
- From E1: no edge atoms; every vertex gadget is even, $|B_v|=2^{n-1}$; the twist is
  $\lambda$ on the edges instead of a charge on the vertices; gadgets of adjacent
  vertices are joined directly by $I$; the relations $N$, $C$ (arity 4) and
  $\preccurlyeq$ are added; the base graph is ordered. The universe has $2^{2n-1}$
  elements against $N=2^{2n-1}+n2^n$ (P6).
- From Pago's: the same, and Pago's edge $e_0e_1$ has no counterpart.

### 7.4 Does the translation cover them? Unordered $Q_n$, $n\ge3$

**Lemma L6 ($n\ge3$; derived here, complete proof; not audited).** On the E1 graph
$\mathfrak G^t=(U,R)$ over $Q_n$, $n\ge3$, any charge $t$, the formula $\mathrm{EA}'$ of
L1, read with $R$ in place of $R'$, defines exactly $\widehat E$. Hence the formula
$\varphi$ of L2 defines $R$ itself.

*Proof.*
- Edge atom $e^b$, $e=uw$. In E1 its neighbours are the $u^X$ and $w^Y$ with
  $[e\in X]=[e\in Y]=b$, $2^{n-2}\ge2$ at each end, and nothing else. So its degree is
  $2^{n-1}\ge4$ and $\mathrm{Four}$ holds. Take $y=u^X$ and $z=w^Y$ among them. $N(y)$
  holds one atom of each edge at $u$, and $N(z)$ one atom of each edge at $w$. The only
  edge at both $u$ and $w$ is $e$, and both hold $e^b$. So $N(y)\cap N(z)=\{e^b\}$.
- Gadget vertex, $n=3$. Its degree is 3, so $\mathrm{Four}$ fails.
- Gadget vertex $v^X$, $n\ge4$. Two distinct neighbours are $e^b$ and $f^c$ with $e\ne f$,
  both at $v$. In E1 no two atoms are adjacent, so a common neighbour is a gadget vertex
  adjacent to both. It lies at an end of $e$ and at an end of $f$, so at $v$. These are
  the $v^{X'}$ with $[e\in X']=b$, $[f\in X']=c$, $|X'|\equiv t(v)$: there are
  $2^{n-3}\ge2$. So $N(e^b)\cap N(f^c)\ne\{v^X\}$.
- So $\mathrm{EA}'=\widehat E$. Every $R$-edge joins a gadget vertex to an edge atom, so
  none lies inside $\mathrm{EA}'$, and $\varphi=R$. $\square$

The first part is the statement of A-07 Lemma 1. L6 gives its own argument (derived)
because it is L1's with the mates removed, and so that L6 does not rest on A-07. Computed for
$n=3,\dots,8$ (P2).

**Corollary ($n\ge3$; derived, conditional on the A-07 Theorem).** On every E1 input over
$Q_n$, $n\ge3$, the run of $\Pi_{\mathrm{lit}}$ is the run of A-07's $\Pi$ after one step,
with the right output, $5n+\lceil\log_2(n-1)\rceil+16$ steps and at most $20N^2$ active
objects.

*Proof.* The proof of L4 uses only two facts about the input: after M0,
$\mathrm{EA0}=\widehat E$, and $\varphi$ defines the E1 relation. On an E1 input both hold
by L6, with $R'=R$. So L4 holds for E1 inputs, and the A-07 Theorem and §3.5 (Cost) give
the rest. $\square$

Computed (P3): for $n=3,\dots,6$, 16 inputs of both parities, $\Pi_{\mathrm{lit}}$ and
$\Pi$ give the right output, $\Pi_{\mathrm{lit}}$ takes one step more, every
$\mathrm{nu}(C)$ and $\mathrm{pts}(\beta)$ agree, and the active objects agree (the mode
constants are not modelled).

So one program, $\Pi_{\mathrm{lit}}$, decides the query on Pago's structures and on the
E1 structures, for $n\ge3$, given the A-07 Theorem.

**The verdicts.**

| Presentation | Its structures against E1 | Against Pago's | Covered for unordered $Q_n$, $n\ge3$? |
| --- | --- | --- | --- |
| DRR 2008, Def. 1–3 | the defined structure is the E1 graph plus the preorder $\preccurlyeq$, for ordered base graphs only; without $\preccurlyeq$ (a reading, pp. 3, 31) it is the E1 graph | no $e^0e^1$ edge; against the defined structure, Pago's graph also lacks $\preccurlyeq$ | **Yes.** The unordered version, as read in §7.1 (DRR pp. 3, 31; DRR define only the preordered graph), is the E1 graph. The note's translation leaves it unchanged (L6). $\Pi$ and $\Pi_{\mathrm{lit}}$ both decide it (Corollary). Derived; computed $n\le6$. |
| PSS 2018, §3 | the same graph; the preorder optional | no $e^0e^1$ edge | **Yes**, by the same proof. |
| Survey 2024, §3 | no edge atoms; even gadgets only; twist on edges; relations $N,C$ of arity 4, $I$, $\preccurlyeq$; ordered base | the same, and no $e_0e_1$ | **Not applicable.** The survey fixes no presentation for unordered base graphs (printed p. 43). Its fixed presentation needs an ordered base graph. |

**The step that fails for the survey's presentation.** The first one. $\mathrm{EA}'$
needs one symmetric binary relation joining gadget vertices to edge atoms, and the
survey's structure has no edge atoms. No variant of the translation on the same universe
can exist: the survey's universe has $2^{2n-1}$ elements and E1 has $2^{2n-1}+n2^n$. A
translation would need an interpretation that creates the $n2^n$ edge atoms, for
instance from pairs of elements. None was attempted. An aside, used by no conclusion:
the survey's Theorem 6.3 (printed p. 52, read) states, after DRR, that CPT defines the
CFI query over linearly ordered base graphs. It is stated in §6, where the CFI graphs
are "the classical ones from [Cai et al. 1992], which have edge and vertex gadgets"
(p. 52), not for $\mathrm{CFI}[G,2,\lambda]$. The survey links it to its §3 structures
only by the remark that DRR's construction works when the base graph is linearly
ordered, "like it is the case with the CFI structures in Section 3" (p. 52). That the
theorem covers the §3 structures is therefore not stated by the survey, and is not
claimed here.

**Route (b) does not cover E1 inputs.** Its M2 reads the pairs off the $R'$-edges between
edge atoms, and E1 has none. On E1 inputs, $n=3,\dots,6$, the script finds
$\mathrm{EA}=\widehat E$ and $P=\emptyset$, and then Output true for both parities
(computed, P4; the script's model of route (b), not a proof). So Theorem B holds for
Pago's convention only. Route (a) is the one that covers both (C1) and (C2).

**At $n=2$.** E1 at $n=2$ is 2-regular, and $\mathrm{EA0}=\emptyset$ (computed, P2), so
route (a) fails there, as in §3.6. The issue asks for $n\ge3$ only.

## 8. Not verified

- The second audit of A-07 is running. L4 and the theorem use the A-07 program, Lemmas 1
  to 8, Fact S and the counts as derived statements.
- That the input relation occurs in A-07's program only inside $N(x)$ was read from the
  A-07 note (§3, §4), not re-derived from the concrete BGS syntax. A-07 itself says that the
  expansion of its abbreviations into concrete syntax was not written.
- The renaming of the mode constants for M0 is fixed in §3.5 (the shift $k\mapsto k+1$
  on the von Neumann ordinals of A-07 §1), not written out as program text. A-07 §1
  fixes $\mathrm{M1}=\emptyset$ in the program and states the von Neumann ordinals as the
  encoding of its script; §3.5 takes that encoding for all 15 constants. A-07 was being
  edited during this run; its §1 should be checked again against its final text.
- The extra mode constant is not counted by this note's scripts (C4, P3). The bound "at
  most one more object" is derived, and rests on the von Neumann encoding; audit 2
  computed it with the constants modelled.
- That Theorem A gives a CPT sentence in Pago's BGS-logic form (one polynomial for steps
  and for the total size of transitive closures) is not shown (§4, after Theorem A).
  Pago 2023 (p. 7) says only that the definitions in the literature "all essentially
  describe the same concept".
- Route (b) at $n=2$ (Theorem B) rests on my reading that the proofs of A-07 Lemmas 3–8,
  Fact S and A-04 Lemmas A, B do not use $n\ge3$. The run covers all 16 inputs at $n=2$,
  but there is no independent reference procedure at $n=2$ to compare objects with.
- At $n=2$ the A-07 step bound $p(N)=N$ fails; $p(N)=N+25$ is proposed (§4).
- Sources not read, although §6 touches them: Pago CSL 2021 (arXiv 2401.07147v1; its
  content is known here only from audit 1 and A-08); the CSL 2016 version of PSS (the
  journal version was read instead); the MFCS 2023 version of Pago's paper and arXiv
  2107.03778 (reported by audit 1 to have Pago's definition); Dawar et al. 2023, from which
  the survey takes its construction; the published APAL version of DRR (the author copy
  was read). The dissertation p. 113 is cited from audit 1, not read here.
- DRR define only the preordered CFI graph. That their unordered CFI graph is Def. 3
  without $\preccurlyeq$ is a reading of their p. 3 (the construction for every finite
  connected graph, with a preorder "for ordered graphs") and p. 31 ("in the absence of
  the pre-order").
- The survey's construction for unordered base graphs is not given in the survey, so it
  could not be checked. The 1992-style presentation is not treated.
- Route (b) on E1 inputs (P4) was run on the script's model of route (b), not on program
  text.
- The appendix proofs of Pago 2023 (homogeneity of hypercube CFI structures) were not
  read. They play no role in the theorem here.
- C5 (renaming) was run for $n\le5$ only, and $n=7$ not at all.
- L6 and the Corollary of §7.4 are not audited.

## 9. Changes after the audits

### 9.1 After audit 1 (second run)

Line numbers in this subsection refer to the version of the second run. Later runs shifted them; §9.2 gives the locations in the present version.

Audit 1 (`ledger/2026-12-07-A-10-auditor-1.md`) passed the note with two moderate and five
minor defects. Each change below names the defect it answers and its location (section,
and line in this version). Nothing in the proofs of F1–F3, L1–L5 or in Theorems A and B was
changed, except the cost argument of §3.5 (D5).

| # | Defect | Location | Change |
| --- | --- | --- | --- |
| 1 | D1 | title, line 1 | "the literature's convention" replaced by "Pago's convention, and in two others" |
| 2 | — | lines 3–4 | header states the second run and points here |
| 3 | D3 | Status, lines 7–9 | parts 3–4: "derived", with what audit 1 found; the board status is the chair's |
| 4 | — | Status, lines 13–15 | Part 7 added with its statuses |
| 5 | D1 | new paragraph "Scope of the words", lines 19–25 | "Pago's convention" defined as Pago 2023 §3 and dissertation §5.1 only; the subscript "lit" kept, meaning Pago's convention only; the three conventions named |
| 6 | D1 | Outcome, line 27 | "The literature's CFI graph" replaced by "Pago's CFI graph" |
| 7 | D1, D2 | Outcome, lines 40–46 | sentences added on DRR and PSS (E1 itself; covered), route (b) (not covering E1), the survey (no presentation fixed) |
| 8 | D1 | §1 heading, line 48 | "The literature's definition" replaced by "The definitions in the sources" |
| 9 | D1, D2 | §1.5, lines 161–184 | rewritten: conventions (C1) Pago's, (C2) the E1 graph of DRR and PSS, (C3) the survey's vector presentation, and the 1992 presentation as not treated; "Pago's convention" means (C1) only |
| 10 | D1 | §2 table header, line 188 | column "Literature (...)" renamed "Pago (2023 §3; dissertation §5.1)" |
| 11 | D3 | §2, line 201 | "Proved here" replaced by "Derived here", with audit 1's finding |
| 12 | D1 | §3 notation, line 207 | "The literature's input" replaced by "Pago's input" |
| 13 | D3 | §3.1, §3.2, §3.3 headings (lines 211, 224, 247) and L5 (line 375) | "proved here" replaced by "derived here; complete proof" |
| 14 | D5 | §3.5 item 1, lines 285–293 | the renaming of the mode constants fixed: the shift $z_i\mapsto z_{i+1}$ along $z_0=\emptyset$, $z_{i+1}=\{z_i\}$; M0 takes $z_0$ |
| 15 | D5 | §3.5 Cost, lines 319–329 | M0's constant is $\emptyset$ and adds nothing; the only possibly new object is $z_{m+1}$; "plus one" holds for the chain encoding only; the $20N^2$ slack noted |
| 16 | D1 | §3.6, lines 340, 347 | "the literature's graph/convention" replaced by "Pago's" |
| 17 | D4 | §3.6 Automorphisms, lines 354–361 | the $n=2$ E1 graph is one 16-cycle for odd charge and two 8-cycles for even charge; the rotation of every cycle by one step swaps edge atoms and gadget vertices; computed (P5) |
| 18 | D1 | §4 heading, line 410 | "in the literature's convention" replaced by "in Pago's convention" |
| 19 | D6 | §4 after Theorem A, lines 428–437 | the transfer to "CPT with counting, the notion of Pago 2023" withdrawn as a claim; stated as not verified, with Pago's own words (pp. 6–7) |
| 20 | D3, D5, D6 | table "Which parts are which", lines 463–481 | "proved here" replaced; the "+1 object" condition; the CPT transfer row; rows for §7; the board status is the chair's |
| 21 | D1, D2 | §6 heading and first paragraph, lines 546–558 | scoped to Pago 2023 and the dissertation, and by §7 to DRR and PSS; "the literature asks" removed |
| 22 | D2 | §6 "Where this stops", lines 560–570 | added: the survey fixes no presentation; the 1992 presentation is not treated; CSL 2021 not read |
| 23 | — | §6, lines 573–575 | "this note is not audited at all" updated to the state after audit 1 |
| 24 | D1 | §6, line 581 | "the literature's convention" replaced by "Pago's convention" |
| 25 | D1, D2 | §6, lines 584–589 | "The literature leans the other way" replaced; the survey's words (printed pp. 53, 54) added |
| 26 | D1, D2 | new §7, lines 593–789 | the definitions of DRR 2008, PSS 2018 and the 2024 survey, read in full text on the pages named; differences from E1 and from Pago's; Lemma L6; the Corollary on $\Pi_{\mathrm{lit}}$; the verdicts; route (b) on E1 inputs |
| 27 | — | §7 to §8 | "Not verified" renumbered from §7 to §8 |
| 28 | D5 | §8, lines 798–803 | the renaming item updated; "+1" rests on the chain encoding |
| 29 | D6 | §8, lines 804–807 | the CPT transfer listed as not verified |
| 30 | D7 | §8, lines 812–823 | the sources not read listed: CSL 2021, PSS CSL 2016, MFCS 2023, arXiv 2107.03778, Dawar et al. 2023, the APAL version of DRR, dissertation p. 113; the DRR reading of "unordered"; the survey's unordered construction; route (b) on E1 run on the script's model |
| 31 | — | §8, line 827 | L6 and the §7.4 Corollary not audited |
| 32 | — | `checks/A-10_presentations.py`, `checks/A-10_presentations.log` | new script and log for P1–P6 |

Defect D1 also names the summary of the first hand-in (`ledger/2026-12-07-A-10-builder-1.md`,
line 8). That file is a record of the first run and was not edited. The hand-in of this
run (`ledger/2026-12-07-A-10-builder-2.md`) uses the scoped wording.

### 9.2 After audit 2 (third run)

Audit 2 (`ledger/2026-12-07-A-10-auditor-2.md`) passed the note with four minor defects
(E1–E4) and one trivial one (E5). This run changes wording only. No theorem and no proof
step was changed; the cost argument of §3.5 is restated for the encoding that A-07 now
fixes, as audit 2 asked. Line numbers refer to the present version.

| # | Defect | Location | Change |
| --- | --- | --- | --- |
| 33 | E1 | §3.5 item 1, lines 295–300 | the chain $z_0=\emptyset$, $z_{i+1}=\{z_i\}$ and the citation of A-07's removed "$0,1,\{1\},\dots$" replaced by A-07 §1's current encoding: $\mathrm{M1}=\emptyset$, von Neumann ordinals $\mathrm{M1}=0,\dots,\mathrm{M14}=14$; the renaming is $k\mapsto k+1$, M0 $=0$ |
| 34 | E1 | §3.5 Cost, lines 330–343 | the "+1 object" argument restated for von Neumann ordinals; the property it uses stated (each constant lies in the transitive closure of each later one); "for another renaming '+1' can fail" replaced by the precise condition and a bound independent of $n$; audit 2's computation cited |
| 35 | E1 | table "Which parts are which", line 486 | "chain encoding" replaced by "von Neumann encoding ... fixed in A-07 §1" |
| 36 | E1 | §8, lines 823–830 | the renaming item and the "+1" item restated for the von Neumann encoding; A-07 to be checked again against its final text |
| 37 | E2 | "Scope of the words", lines 24–26 | DRR listed under (C2) only "without their preorder, a reading of their pp. 3 and 31" |
| 38 | E2 | Outcome, lines 41–44 | PSS stated as the E1 graph; DRR stated as the E1 graph only without its preorder, as a reading of pp. 3 and 31; "optional preorder" no longer said of DRR |
| 39 | E2 | §1.5 (C2), lines 170–176 | PSS: preorder only for a preordered base graph (p. 7:7); DRR: defined only for ordered base graphs, with a preorder; their unordered graph named on pp. 3, 31–32 and read here as Def. 3 without the preorder |
| 40 | E2 | §1.5 last bullet, lines 186–189 | "differ exactly by the edge $e_0e_1$" limited to DRR's unordered graph in the reading of §7.1 (pp. 3, 31); against DRR's defined structure Pago's graph also lacks $\preccurlyeq$ |
| 41 | E2 | §6, lines 567–570 | DRR's graph cited as a reading of DRR pp. 3 and 31 |
| 42 | E2 | §7.1 "Unordered", lines 639–646 | DRR p. 3 quoted and cited; the reading said to rest on pp. 3 and 31; audit 2's finding noted |
| 43 | E2 | §7.1 "Differences", line 649 | "for the unordered version as read above (pp. 3, 31)" |
| 44 | E2 | §7.4 verdict table, row DRR, line 788 | the defined structure (with $\preccurlyeq$) and the read unordered version told apart; the verdict cites the reading (pp. 3, 31) |
| 45 | E2 | §8, lines 845–848 | the reading cited to DRR p. 3 as well as p. 31 |
| 46 | E3 | §3.7, lines 421–422 | "A-07's row bounds are proved" replaced by "derived" |
| 47 | E3 | §7.4 after L6, lines 762–763 | "It is proved again here" replaced by "L6 gives its own argument (derived)" |
| 48 | E4 | §7.4 "The step that fails", lines 797–805 | the sentence "the question is in any case answered" by Theorem 6.3 replaced: an aside, used by no conclusion; Theorem 6.3 is stated for "the classical" CFI graphs with edge and vertex gadgets (p. 52), not for $\mathrm{CFI}[G,2,\lambda]$; the survey's only link to its §3 structures is the remark on p. 52; no claim is made that the theorem covers them |
| 49 | — | §9, lines 858–862 | heading "Changes after the audits"; subsection 9.1 marked as using the second run's line numbers |

E5 concerns the evidence list of the second run's hand-in (`ledger/2026-12-07-A-10-builder-2.md`,
P1: "all inputs" means all generated inputs, not all charge sets; P1 shares its encoding with
the E1 generator). That file was not edited. Audit 2's Q1, with separate generators and all
charge sets at $n=2,3$, covers the point. E1 also named that hand-in's "Not verified" and
second follow-up; they are superseded by items 33–36.
