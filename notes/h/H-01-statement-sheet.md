# H-01. Statement sheet: Pago 2023

Scout run of 7 Dec 2026. Status claimed: sourced, with the read depth given per item
in Section 9. Everything marked "scout's remark" is my own reading and is unaudited.

## 0. Identification and versions

| Identifier | Resolves to | Check |
| --- | --- | --- |
| arXiv 2302.05426 | "Lower bounds for Choiceless Polynomial Time via Symmetric XOR-circuits", Benedikt Pago. Only version: **v1**, submitted 8 Feb 2023, 16:02:39 UTC | title, author, year match |
| doi 10.4230/LIPIcs.MFCS.2023.73 | "Lower Bounds for Choiceless Polynomial Time via Symmetric XOR-Circuits", Benedikt Pago, MFCS 2023, LIPIcs vol. 272, pp. 73:1 to 73:15 (DOI metadata and the DROPS landing page) | title, author, year match |

Copies read (shared folder `sources/pdf/`):

- `Pago2023-arXiv2302.05426v1-source.tar.gz`: the TeX source of v1 (`fullVersion.tex`). This
  is the copy I read.
- `Pago2023-arXiv2302.05426v1.pdf`: the v1 PDF, 79 pages. I used its text (extracted
  with Ghostscript) to check every item number and page below.
- `Pago2023-MFCS-LIPIcs.MFCS.2023.73.pdf`: the conference version, 15 pages.

Unless marked "MFCS", every number below is an arXiv v1 number. In v1, all theorem-like
items share one counter (Theorem, Lemma, Definition, Corollary, Proposition, Example).

**Scope of the two versions.** The MFCS version is an extended abstract. It has
Theorems 1 and 2, the CFI material, CFI-symmetry, the fan-in dimension, the circuit
construction (MFCS Thm 11, the counterpart of arXiv Thm 21) and the support bound (MFCS
Thm 16, the counterpart of arXiv Thm 29). The pairs differ in content (corrected after
the audit, defect D1). MFCS Thm 16 (p. 73:12) assumes that the even and odd structures
are $\mathcal C^{\mathrm{tw}_n}$-homogeneous with no bound on the tuple length, and
concludes support $\Omega(\mathrm{tw}_n)$; arXiv Thm 29 bounds the length by $2f(n)$ and
concludes $\Omega(f(n))$. MFCS Thm 11 (p. 73:10) has no clause on the restricted fan-in
dimension, and its leaves are written $[e_i]$, not $[e_0]$. The MFCS version refers to
"Theorem 31 in the full version" for the precise form of Theorem 1.
It does not contain: the generalised construction for non-CFI-symmetric sets (arXiv
Section 6, Thms 32, 33, Def 56, Lemmas 59, 61), the hypercube instantiation (arXiv
Section 7, Lemmas 62 to 66, Thm 67), or the proof of Theorem 2 (arXiv Section 8). Its
Section 6 is a one-page outline of that proof. Its conclusion (Section 7) lists other
future work than the arXiv conclusion (see Section 7 below).

### Numbering check

| Issue item | In arXiv v1 | In MFCS |
| --- | --- | --- |
| Def 6 | **No Definition 6.** Item 6 is Theorem 6 (CFI graphs are $\mathcal C^t$-equivalent) | Def 6 = CFI-support = arXiv **Def 11** |
| Def 8 | **No Definition 8.** Item 8 is Lemma 8 (bound on $\mathrm{maxOrb}$) | Def 8 = minimal CFI-support = arXiv **Def 13** |
| Def 9 | Def 9, super-symmetric objects, p. 11 | Def 5 |
| Def 17 | Def 17, CFI-symmetric components and objects, p. 14 | Def 10 |
| Def 19 | Def 19, CFI-symmetric and super-symmetric algorithms, p. 15 | unnumbered paragraph after Def 10 |
| Thm 1 | Thm 1, "Main Theorem, informal", p. 3 | Thm 1 |
| Thm 2 | Thm 2, p. 4 | Thm 2 |
| Thm 31 | Thm 31, detailed form of Thm 1, p. 21 | not present |
| Thm 67 | Thm 67, Thm 31 for hypercubes, p. 46 | not present |
| Thm 75 | Thm 75, singleton parts of alternating supporting partitions, p. 51; proof in the appendix, p. 78 | not present |

So the item list of the issue mixes the two versions: Defs 6 and 8 are MFCS numbers,
the rest are arXiv numbers. Below I give both readings of 6 and 8: arXiv Thm 6 and
Lemma 8, and the two CFI-support definitions (arXiv Defs 11 and 13).

## 1. Setting and notation (arXiv Sections 3 and 5)

- **Base graph and CFI graph.** $G=(V,E)$ is an undirected, connected, unordered base
  graph. For $S\subseteq V$ the CFI graph $\mathfrak G^S$ has edge-gadget vertices
  $\widehat E=\{e_0,e_1: e\in E\}$ and, for each $v$, gadget vertices $v^X$ for
  $X\subseteq E(v)$ with $|X|$ even if $v\notin S$ and odd if $v\in S$. $v^X$ is joined to
  $e_1$ if $e\in X$ and to $e_0$ otherwise; $e_0$ is joined to $e_1$. The only relation is
  the edge relation. The CFI query asks for the parity of $|S|$ (Thm 5:
  $\mathfrak G^S\cong\mathfrak G^R$ iff $|S|\equiv|R| \pmod 2$).
- **Full CFI graph** $\mathfrak G$: every vertex gadget has all $v^X$, $X\subseteq E(v)$.
- **Flips.** $\rho_F$ for $F\subseteq E$ swaps $e_0,e_1$ for $e\in F$ and maps
  $v^X\mapsto v^{X\triangle (F\cap E(v))}$. $\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G)=\{\rho_F\}\cong\mathbb F_2^E$.
  $\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G^S)=\{\rho_F:\deg_F(v)\text{ even for all }v\}$, the
  cycle space. $\mathrm{Aut}(\mathfrak G)\cong \mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G)\rtimes\mathrm{Aut}(G)$;
  $\mathrm{Aut}(\mathfrak G^S)$ is a subgroup.
- **H.f. sets.** The paper works in $\mathrm{HF}(\widehat E)$ only; atoms $v^X$ are
  replaced by their neighbourhoods. $\mathrm{tc}(x)$ is the transitive closure.
- **Orbits and stabilisers of a set $x\in\mathrm{HF}(\widehat E)$** (Section 3.2):
  $\mathrm{Orb}_E(x)$ under all flips $\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G)$;
  $\mathrm{Stab}_E(x)\le\mathbb F_2^E$ the flips fixing $x$, a subspace;
  $\mathrm{Orb}_{\mathrm{CFI}}$, $\mathrm{Stab}_{\mathrm{CFI}}$ the same for cycle flips
  $\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G^S)$; $\mathrm{Orb}_{\mathfrak G^S}$,
  $\mathrm{Stab}_{\mathfrak G^S}$ under $\mathrm{Aut}(\mathfrak G^S)$; $\mathrm{Orb}_G$,
  $\mathrm{Stab}_G$ under the pairs $(\rho_\emptyset,\pi)$, $\pi\in\mathrm{Aut}(G)$.
  $\mathrm{maxOrb}_E(x)=\max_{y\in\mathrm{tc}(x)}|\mathrm{Orb}_E(y)|$, and
  $\mathrm{maxOrb}_{\mathrm{CFI}}$ likewise.
- **Supports.** A support of $\Gamma\le\mathrm{Sym}(A)$ is $S\subseteq A$ whose pointwise
  stabiliser lies in $\Gamma$; a support of a set is a support of its stabiliser (Section
  3.2, unnumbered). $s(\mu)$ is the size of a smallest $\mathrm{Aut}(\mathfrak G^S)$-support
  of $\mu$ (Def 30).

## 2. CPT as the paper models it (Section 2, unnumbered)

- CPT means Choiceless Polynomial Time with counting. The paper gives no formal
  definition and refers to the literature. It sketches BGS logic.
- A **program** is $\Pi=(\Pi_{\mathrm{step}}(x),\Pi_{\mathrm{halt}}(x),\Pi_{\mathrm{out}}(x),p(n))$:
  a BGS term, two BGS formulas and a polynomial. On a structure $A$ the program iterates
  $x_{i+1}=\Pi_{\mathrm{step}}(x_i)$ from $x_0=\emptyset$ until $A\models\Pi_{\mathrm{halt}}(x_i)$;
  then $\Pi_{\mathrm{out}}(x_i)$ decides acceptance. If the number of steps or
  $|\mathrm{tc}(x_i)|$ exceeds $p(|A|)$, the run is aborted and $A\not\models\Pi$.
- The **activated** sets are the union of $\mathrm{tc}(x_i)$ over all stages. The paper
  says the precise definition does not matter.
- **Prop 3 (symmetry).** If a program activates $x$ on $\mathfrak A$ and
  $\pi\in\mathrm{Aut}(\mathfrak A)$, it activates $\pi(x)$. Proof omitted as well known.
  Consequence: an activated set has orbit size polynomial in $|A|$.
- **"CPT-definable"** for a set $\mu_n$ (used in Thms 21, 32) means: activated by one
  fixed program on every $\mathfrak G^S_n$.

## 3. Definitions

**Theorem 6 (arXiv; cited to Cai, Fürer, Immerman 1992 and Atserias, Bulatov, Dawar).**
Let $G$ be connected with treewidth $t$. For all $S,S'\subseteq V$,
$\mathfrak G^S\equiv_{\mathcal C^t}\mathfrak G^{S'}$, even when they are not isomorphic.

**Lemma 8 (arXiv).** For $x\in\mathrm{HF}(\widehat E)$:
$\mathrm{maxOrb}_E(x)\le|\mathrm{Orb}_E(x)|\cdot|\mathrm{tc}(x)|$ and
$\mathrm{maxOrb}_{\mathrm{CFI}}(x)\le|\mathrm{Orb}_{\mathrm{CFI}}(x)|\cdot|\mathrm{tc}(x)|$.

**Def 9, super-symmetric objects (p. 11; MFCS Def 5).** Fix a family of CFI graphs
$(\mathfrak G^S_n)_n$ and $\mu_n\in\mathrm{HF}(\widehat E_n)$ for each $n$. The family
$(\mu_n)$ is super-symmetric if $|\mathrm{Orb}_E(\mu_n)|\le\mathrm{poly}(|\mathfrak G^S_n|)$
(MFCS: for some polynomial $p$). The orbit is under **all** flips, including flips that
are not automorphisms of $\mathfrak G^S_n$. The paper notes this relaxes the notion of
Dawar, Richerby, Rossman 2008, where the orbit under all flips has size one.

**Def 11, CFI-support (p. 12; MFCS Def 6).** $S\subseteq E$ is a CFI-support of $x$ if
every $\rho_F\in\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G)$ with $F\cap S=\emptyset$ fixes $x$.
Lemma 12: the intersection of two CFI-supports is a CFI-support.

**Def 13, minimal CFI-support (p. 12; MFCS Def 8).** $\sup_{\mathrm{CFI}}(x)\subseteq E$ is
the unique minimal CFI-support of $x$.

**Connected components (Section 4, unnumbered).** For $\mu$ fixed and $x,x'\in\mathrm{tc}(\mu)$:
$x\sim_E x'$ iff $x'=\rho_F(x)$ for some flip. For $x\in\mathrm{tc}(\mu)$,
$\mathcal C(x)=\{[z]_{\sim_E}\cap x: z\in x\}$; its members are the connected components of
$x$ (term from Dawar, Richerby, Rossman 2008).

**Def 17, CFI-symmetric components and objects (p. 14; MFCS Def 10).** Let
$\mu\in\mathrm{HF}(\widehat E)$, $x\in\mathrm{tc}(\mu)$, $\gamma\in\mathcal C(x)$.
- $\gamma$ is CFI-symmetric if (i) $|\mathrm{Orb}_E(\gamma)|=2$, and (ii) for every flip
  $\rho_F$: $\rho_F(\gamma)=\gamma$ iff, for each (equivalently any, Lemma 18)
  $y\in\gamma$, the number $|\{\gamma'\in\mathcal C(y):\rho_F(\gamma')\ne\gamma'\}|$ is even.
- $\mu$ is CFI-symmetric if (1) for every flip $\rho_F$: $\rho_F(\mu)=\mu$ iff
  $|\{\gamma\in\mathcal C(\mu):\rho_F(\gamma)\neq\gamma\}|$ is even; and (2) for every
  $x\in\mathrm{tc}(\mu)$ every $\gamma\in\mathcal C(x)$ is CFI-symmetric.

**Def 19, CFI-symmetric and super-symmetric algorithms (p. 15).** A CPT program $\Pi$
that decides the CFI query on a class $\mathcal K$ of base graphs is CFI-symmetric if on
every input $\mathfrak G^S$ over $G\in\mathcal K$ it activates a CFI-symmetric
$\mu\in\mathrm{HF}(\widehat E)$, "and this set $\mu$ is necessary for deciding the CFI-query"
(quoted). It is super-symmetric if it "necessarily activates" a super-symmetric set. If
both, one and the same set has both properties. The paper glosses "necessary" informally:
$\Pi$ could not succeed without activating $\mu$, in the light of Thm 29. The MFCS text
says it precisely: $\mu$ must have the support size that Thm 29 (MFCS Thm 16) demands.
In the proof of Thm 31, $\mu_n$ is "the CFI-symmetric h.f. set with large support that
$\Pi$ activates". The paper asserts, without proof, that every known CPT algorithm for
the CFI query is CFI-symmetric (and super-symmetric).

**XOR-circuit over a graph (Section 5, unnumbered).** A connected DAG
$C=(V_C,E_C)$ with a unique root $r$. Internal nodes are XOR gates; leaves are input
gates. $(g,h)\in E_C$ means the output of $h$ is an input of $g$; $gE_C$ are the
children of $g$, $E_Cg$ its parents. $C$ is over $G=(V,E)$ if there is an
**injective** labelling $\ell:L\to E$ of the leaves $L$. Variables
$\mathcal V(G)=\{X_e:e\in E\}$; leaf $g$ reads $X_{\ell(g)}$.

**The sets $\mathcal X(g)$ (Section 5, unnumbered).** $\mathcal X(g)=\{\ell(g)\}$ for a
leaf; $\mathcal X(g)=\triangle_{h\in gE_C}\mathcal X(h)$ for an internal gate. Gate $g$
computes $\bigoplus_{e\in\mathcal X(g)}X_e$; the circuit computes $\bigoplus_{e\in\mathcal X(r)}X_e$.

**Sensitivity (Section 1 and 5).** $C$ is sensitive to an input bit if flipping that
bit alone changes the output. For XOR circuits: $C$ is sensitive to $e$ iff
$e\in\mathcal X(r)$. Lemma 77: $C$ is sensitive to input gate $g$ iff the number of
distinct root-to-$g$ paths is odd.

**Symmetry and orbit of a circuit (Section 5.1, unnumbered).** $\pi\in\mathrm{Aut}(G)$ acts
by relabelling leaves. $\pi$ extends to an automorphism of $C$ if there is a graph
automorphism $\sigma$ of $(V_C,E_C)$ with $\ell(\sigma(g))=\pi(\ell(g))$ for all leaves.
$\mathrm{Stab}_G(C)=\{\pi\in\mathrm{Aut}(G):\pi\text{ extends}\}$,
$\mathrm{Orb}_G(C)=\{\pi(C):\pi\in\mathrm{Aut}(G)\}$. "Symmetric" is not one fixed notion:
in Thms 1, 21, 31, 67 it means polynomial $\mathrm{Orb}_G(C)$; in Thms 2 and 68 it means
orbit size one.

**Circuit automorphisms over hypercubes (Section 8, unnumbered).**
$\mathrm{Aut}(C_n)$ is the set of automorphisms $\sigma$ of the rooted DAG for which some
$\pi\in\mathrm{Sym}_n$ satisfies $\ell(\sigma g)=\pi(\ell g)$ on all leaves. The circuit
may be non-rigid. For a wire with $h$ a parent of $g$:
$\mathrm{Orbit}_{(g)}(h)=\{\sigma h:\sigma\in\mathrm{Aut}(C_n),\sigma g=g\}\subseteq E_Cg$ and
$\mathrm{Orbit}_{(h)}(g)=\{\sigma g:\sigma\in\mathrm{Aut}(C_n),\sigma h=h\}\subseteq hE_C$.
$\mathrm{Stab}_n(g)=\{\pi\in\mathrm{Sym}_n:\pi\text{ extends to some }\sigma\in\mathrm{Aut}(C_n)\text{ with }\sigma g=g\}$.

**Def 20, fan-in dimension (p. 17).** The gate matrix $M(g)\in\mathbb F_2^{gE_C\times E}$
has row $\chi(\mathcal X(h))^{\mathsf T}$ for each child $h$; for a leaf it is the one row
$\chi(\{\ell(g)\})^{\mathsf T}$. Fan-in dimension of $g$: $\mathrm{rk}\,M(g)$.
Restricted fan-in dimension: $\dim\{M(g)v: v\in\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G^S)\}$,
with the cycle space as a subspace of $\mathbb F_2^E$. For the circuit: the maximum over
gates. It is at most the number of children.

**Def 30, CFI-support gap (p. 21).** $\alpha(\mu)=s(\mu)/|\sup_{\mathrm{CFI}}(\mu)|$.

**Supporting partitions (Section 8.1).** Anderson and Dawar (cited, not read by me):
every $G\le\mathrm{Sym}_n$ has a unique coarsest partition $\mathrm{SP}(G)$ of $[n]$ such
that every permutation fixing each part setwise lies in $G$.
**Def 70, alternating supporting partition (p. 49).** For $\mathfrak G\le\mathrm{Sym}(A)$,
a partition $\mathcal P$ of $A$ with
$\prod_{P\in\mathcal P,|P|<5}\mathrm{Sym}(P)\times\prod_{P\in\mathcal P,|P|\ge5}\mathrm{Alt}(P)\le\mathfrak G$.
Lemma 71: a unique coarsest one exists, $\mathrm{SP}_A(\mathfrak G)$. Lemma 72:
$\sigma\,\mathrm{SP}_A(\mathfrak G)=\mathrm{SP}_A(\sigma\mathfrak G\sigma^{-1})$. Lemma 73:
$\mathfrak G$ lies between the product above (for $\mathrm{SP}_A$) and the setwise
stabiliser of $\mathrm{SP}_A(\mathfrak G)$. For a gate, $\mathrm{SP}_A(g):=\mathrm{SP}_A(\mathrm{Stab}_n(g))$,
a partition of the $n$ directions. Size profile: $\zeta[g](i)=|\{P\in\mathrm{SP}_A(g):|P|=i\}|$.

## 4. Theorems

**Theorem 1 (p. 3, labelled "Main Theorem, informal").** Let $(G_n=(V_n,E_n))_n$ be base
graphs (MFCS: connected), $\mathfrak G^S_n$ a CFI graph over $G_n$, $\mathrm{tw}_n$ the
treewidth of $G_n$. **If** some CPT program $\Pi$ is super-symmetric and CFI-symmetric
and decides the CFI query on $\mathfrak G^S_n$ for all $n$, **then** there is a family
$(C_n)_n$ of XOR circuits (leaves labelled by edges of $G_n$) with:
1. the number of gates of $C_n$ is polynomial in $|\mathfrak G^S_n|$;
2. the $\mathrm{Aut}(G_n)$-orbit of $C_n$ has size polynomial in $|\mathfrak G^S_n|$;
3. $C_n$ is sensitive to $\Omega(\mathrm{tw}_n)$ input bits;
4. the fan-in dimension of $C_n$ is $O(\log|\mathfrak G^S_n|)$.

The text says the detailed version is Thm 31. It says two hypotheses were omitted:
homogeneity, and the relation between two notions of support.

**Theorem 29 (p. 20; counterpart MFCS Thm 16), "implicit in the proof of Theorem 40" of Dawar,
Richerby, Rossman 2008.** Let $\mathfrak G^S_n,\mathfrak G^{S'}_n$ be non-isomorphic CFI
structures over $G_n$, and $f(n)\le\mathrm{tw}_n$ such that both are
$\mathcal C^{\mathrm{tw}_n}$-homogeneous for tuples of length $\le 2f(n)$. Then every CPT
program that distinguishes them for all $n$ activates on $\mathfrak G^S_n$ a set whose
smallest support has size $\Omega(f(n))$. Homogeneity for length $\ell$: tuples of length
$\le\ell$ with the same $\mathcal C^{\mathrm{tw}_n}$-type are in one automorphism orbit.
MFCS Thm 16 is the counterpart, not the same statement: full homogeneity, conclusion
$\Omega(\mathrm{tw}_n)$ (see Section 0; audit defect D1).

**Theorem 21 (p. 17; counterpart MFCS Thm 11, which lacks the restricted fan-in clause).** Fix $(G_n)$, $\mathfrak G^S_n$, and a CFI-symmetric
$\mu_n\in\mathrm{HF}(\widehat E_n)$ that one CPT program activates on every
$\mathfrak G^S_n$. Then for each $n$ there is an XOR circuit $C(\mu_n)$ over $G_n$ with:
(1) $|V_C|$ polynomial in $|\mathfrak G^S_n|$; (2) $|\mathrm{Orb}_G(C(\mu_n))|$ polynomial;
(3) $C(\mu_n)$ is sensitive to $e$ iff $e\in\sup_{\mathrm{CFI}}(\mu_n)$; (4) fan-in
dimension $O(\log\mathrm{maxOrb}_E(\mu))$, restricted fan-in dimension
$O(\log\mathrm{maxOrb}_{\mathrm{CFI}}(\mu))$. The circuit is $(\mathrm{tc}(\mu),\in)$ modulo
$\sim_E$: gates are the classes $[x]$, wires $([x],[y])$ when some $y'\in[y]$ lies in $x$,
leaves $[e_0]$ labelled $e$, root $[\mu]$.

**Theorem 31 (p. 21), detailed Theorem 1.** Let $(G_n)$, $\mathfrak G^S_n$, $\mathrm{tw}_n$
be as above. Let $f(n)\in O(\mathrm{tw}_n)$ be such that every $\mathfrak G^S_n$ is
$\mathcal C^{\mathrm{tw}_n}$-homogeneous for tuples of length $\le 2f(n)$. Let $g(n)$ bound
the CFI-support gap of every $\mu\in\mathrm{HF}(\widehat E_n)$ with $s(\mu)\in\Omega(f(n))$.
**If** some **CFI-symmetric** CPT program decides the CFI query on all $\mathfrak G^S_n$,
**then** for every $n$ there is an XOR circuit $C_n$ over $G_n$ with:
1. the number of gates is polynomial in $|\mathfrak G^S_n|$;
2. $|\mathrm{Orb}_{G_n}(C_n)|$ is polynomial in $|\mathfrak G^S_n|$;
3. $C_n$ is sensitive to $\Omega(f(n)/g(n))$ edges of $E_n$;
4. the **restricted** fan-in dimension is $O(\log|\mathfrak G^S_n|)$;
5. if $\Pi$ is also **super-symmetric**, or if $G_n$ falls into at most
   $O(\sqrt{\log|\mathfrak G^S_n|})$ components whenever any $f(n)/g(n)$ edges are removed,
   then the unrestricted fan-in dimension is $O(\log|\mathfrak G^S_n|)$.

Note: Thm 29 asks $f(n)\le\mathrm{tw}_n$; Thm 31 writes $f(n)\in O(\mathrm{tw}_n)$.
Thm 32 and Thm 33 (pp. 22 to 23) are the analogues without CFI-symmetry, under a
"symmetric basis" condition (Def 56); sensitivity then drops to
$\Omega(f(n)/(g(n)\log|\mathfrak G^S_n|))$. Lemma 59: CFI-symmetric sets have symmetric
bases. Lemma 61: there are invariant spaces of codimension $O(\log n)$ with no basis
pair whose stabiliser has polynomial index. MFCS Section 7 states that the symmetric
basis class "is still not the full class of all CPT-definable sets". This overstates
the arXiv text (audit defect D3): arXiv pp. 40 and 42 to 43 say only that objects
without symmetric bases "may a priori be CPT-definable", "We do not know if this ideal
situation is in fact reality", and Lemma 61 is an example "that suggests it is not". No
CPT-definable set without a symmetric basis is exhibited.

**Theorem 67 (p. 46).** **If** some super-symmetric and CFI-symmetric CPT program decides
the CFI query on all hypercube CFI structures $(\mathfrak H^i_n)_n$, **then** for every
$n$ there is an XOR circuit $C_n$ over $H_n$ with:
1. the number of gates is polynomial in $2^n$;
2. $|\mathrm{Orb}_{H_n}(C_n)|$ is polynomial in $2^n$;
3. $C_n$ is sensitive to $\Omega(2^n/n^{1.5})$ edges;
4. the unrestricted fan-in dimension is $O(n)$.

It is Thm 31 with $f(n)=\Theta(\mathrm{tw}_n/n)$ (Lemma 64), $g(n)=O(1)$ (Cor 66) and
$|\mathfrak H^i_n|=\mathrm{poly}(2^n)$. Since $\mathrm{tw}_n=\Theta(2^n/\sqrt n)$ (Lemma 62),
item 3 is $\Omega(\mathrm{tw}_n/n)$, **not** $\Omega(\mathrm{tw}_n)$.

**Theorem 2 (p. 4).** Let $(H_n)_n$ be the hypercubes, $\mathrm{tw}_n$ the treewidth,
$\mathfrak H^S_n$ a CFI structure over $H_n$. There is **no** family $(C_n)_n$ of symmetric
XOR circuits with:
1. the number of gates of $C_n$ is polynomial in $|\mathfrak H^S_n|$;
2. the $\mathrm{Aut}(H_n)$-orbit of $C_n$ has size exactly one;
3. $C_n$ is sensitive to $\Omega(\mathrm{tw}_n)$ input bits;
4. for any gates $g,h$ with $h$ a parent of $g$: $|\mathrm{Orbit}_{(h)}(g)|\in O(\log|\mathfrak H^S_n|)$
   and $|\mathrm{Orbit}_{(g)}(h)|\in O(\log|\mathfrak H^S_n|)$, where $\mathrm{Orbit}_{(h)}(g)$
   is the orbit of $g$ under the subgroup of $\mathrm{Aut}(H_n)$ that fixes $h$, and
   conversely.

**Theorem 68 (p. 48), the detailed form.** Let $(C_n)$ be XOR circuits over $H_n$ such
that for all $n$: (1) $|V_{C_n}|$ is polynomial in $2^n$; (2) **every**
$\pi\in\mathrm{Sym}_n$ (acting on positions of words in $\{0,1\}^n$) extends to a circuit
automorphism, so the $\mathrm{Sym}_n$-orbit of $C_n$ is one; (3) there is $f(n)\in O(n)$
such that, for all large $n$, every gate $g$ and every parent $h$ of $g$ satisfy
$|\mathrm{Orbit}_{(g)}(h)|\le f(n)$ and $|\mathrm{Orbit}_{(h)}(g)|\le f(n)$ (orbits under
$\mathrm{Aut}(C_n)$). **Then** for every constant $\epsilon>0$ and all large $n$: $C_n$
is sensitive to an input gate $g$ only if the endpoints of $\ell(g)$ have fewer than
$\epsilon n$ ones or fewer than $\epsilon n$ zeros.
**Cor 69 (p. 49):** such $C_n$ is sensitive to $o(2^n/n^{1.5})$ inputs (the source
writes "strictly less than $o(2^n/n^{1.5})$"). The text says this proves Thm 2.

**Lemma 74 (p. 51; proof in appendix).** If $G_n\le\mathrm{Sym}_n$ and
$[\mathrm{Sym}_n:G_n]\le 2^{nk}$ for a constant $k$ and large $n$, then there is a constant
$0<c\le1$ such that, for all large $n$, $G_n$ has a subgroup $H_n$ with an $H_n$-orbit
$A$, $|A|\ge cn$, and $\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}$ (pointwise stabiliser of
the complement). The paper compares this lemma with Dixon and Mortimer Thm 5.2B: there
the index bound is $n^k$, here $2^{nk}$ (p. 51).

**Theorem 75 (p. 51; restated and proved p. 78).** Let $k\in\mathbb N$ be constant and
$G_n\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:G_n]\le 2^{nk}$ for all large $n$. Then the
number of singleton parts of $\mathrm{SP}_A(G_n)$ grows at most sublinearly. Stated form:
there is **no** constant $c$ ("$0<c\le n$" in the source, evidently $0<c\le1$) such that
**for all large** $n$ some $\Delta_n\subseteq[n]$ with $|\Delta_n|\ge cn$ consists of
singleton parts of $\mathrm{SP}_A(G_n)$. The index bound $2^{nk}$ enters through
Lemma 74. (Corrected after the audit, defect D5: the comparison with Dixon and
Mortimer Thm 5.2B is made for Lemma 74, not for Thm 75.)

## 5. Theorems 1 and 2 against `STATE.md` E4

E4, Thm 1: "A CPT program for the CFI query that is super-symmetric and CFI-symmetric
yields XOR-circuits over the base graph with polynomially many gates, polynomial orbit,
sensitivity to $\Omega(\mathrm{tw})$ edges, and fan-in dimension $O(\log N)$."

| # | Difference | Source |
| --- | --- | --- |
| 1a | Thm 1 is labelled informal. The proved form is Thm 31. It has two more hypotheses: $\mathcal C^{\mathrm{tw}_n}$-homogeneity for tuples of length $\le 2f(n)$, $f\in O(\mathrm{tw}_n)$, and a bound $g(n)$ on the CFI-support gap | p. 3, p. 21 |
| 1b | In Thm 31 the sensitivity is $\Omega(f(n)/g(n))$, not $\Omega(\mathrm{tw}_n)$. For hypercubes (Thm 67) it is $\Omega(2^n/n^{1.5})=\Omega(\mathrm{tw}_n/n)$. E4's "$\Omega(\mathrm{tw})$" holds only in the informal statement. MFCS p. 73:12 says "it is shown in the long version that Theorem 1 really holds in this shortened formulation" for hypercubes; Thm 67, as I read it, gives a factor $n$ less | p. 46; MFCS 73:12 |
| 1c | "Super-symmetric" is the relaxed Def 9: polynomial orbit under all flips, not orbit one as in Dawar, Richerby, Rossman | p. 11 |
| 1d | Def 19 attaches both properties to one set, the set that is "necessary" (MFCS: of large support, per Thm 29). E4 does not say which set | p. 15; MFCS p. 73:8 |
| 1e | Super-symmetry is needed only for the unrestricted fan-in dimension (Thm 31 item 5). Without it Thm 31 gives items 1 to 3 and a bound on the restricted fan-in dimension. Item 5 also holds without super-symmetry if few components remain after removing $f/g$ edges. (Audited: CFI-symmetry implies Def 9 super-symmetry, with flip orbit exactly 2; Section 11, A1.) | p. 21 |
| 1f | Theorem 1 rests on Thm 29, which is read off from a proof in Dawar, Richerby, Rossman 2008, not a stated theorem there | p. 20 |
| 1g | All sizes are measured in $|\mathfrak G^S_n|$; E4's $N$ must be read as $|\mathfrak G^S_n|$. The orbit is of the circuit under relabelling by $\mathrm{Aut}(G_n)$ | p. 3 |
| 1h | MFCS version requires connected base graphs; arXiv Thm 1 does not say so, but Section 3 fixes $G$ connected | MFCS 73:3; p. 8 |

E4, Thm 2: "Over hypercubes no family has polynomially many gates, orbit size one, the
same sensitivity, and logarithmic orbits of each gate under the stabilizer of each
parent and child."

| # | Difference | Source |
| --- | --- | --- |
| 2a | Item 4 is about each wire $(h,g)$: both the orbit of the child under the stabiliser of the parent and the orbit of the parent under the stabiliser of the child are $O(\log|\mathfrak H^S_n|)=O(n)$. E4 says this in brief; it matches | p. 4 |
| 2b | The detailed form Thm 68 assumes less symmetry: only $\mathrm{Sym}_n\le\mathrm{Aut}(H_n)$ must extend, not the translations $\mathbb F_2^n$ | p. 43, p. 48 |
| 2c | In Thm 68 the orbits in item 4 are taken under circuit automorphisms $\mathrm{Aut}(C_n)$, which may be non-rigid; Thm 2 speaks of "the subgroup of $\mathrm{Aut}(H_n)$ that fixes the gate". The bound is $f(n)\in O(n)$ "for all large enough $n$" | p. 48 |
| 2d | "The same sensitivity" is $\Omega(\mathrm{tw}_n)$ in Thm 2. What is proved is stronger: sensitivity $o(2^n/n^{1.5})=o(\mathrm{tw}_n/n)$, and only to edges between words with fewer than $\epsilon n$ ones or zeros. So Thm 68 with Cor 69 also excludes the sensitivity $\Omega(\mathrm{tw}_n/n)$ that Thm 67 actually delivers. Thm 2 as stated, with item 3 $\Omega(\mathrm{tw}_n)$, does not (corrected after the audit, defect D4) | p. 48, 49 |
| 2e | Thm 2 and Thm 68 have no fan-in dimension hypothesis and say nothing about CPT, CFI-symmetry or super-symmetry. They are pure circuit statements | p. 48 |

E4 also says "Open questions listed in its appendix". In arXiv v1 they are in
**Section 9, "Conclusion and future research"** (pp. 59 to 61), not in the appendix. The
appendix (Section 10, from p. 64) holds proofs only. See Section 7 for the list check.

## 6. The gap between Theorem 1 and Theorem 2 over hypercubes

Rows compare what Thm 67 (Thm 1 instantiated) delivers with what Thm 68 (detailed Thm 2)
assumes. $|\mathfrak H^i_n|=2^n(n+2^{n-1})$, so $\log|\mathfrak H^i_n|=\Theta(n)$ and
$\mathrm{poly}(|\mathfrak H^i_n|)=\mathrm{poly}(2^n)$.

| Parameter | Thm 67 produces | Thm 68 excludes circuits with | In the gap? |
| --- | --- | --- | --- |
| Gates | $\mathrm{poly}(2^n)$ | $\mathrm{poly}(2^n)$ | no |
| Group acting | $\mathrm{Aut}(H_n)$ by relabelling (the paper treats it as $\mathrm{Sym}_n$ in Section 7) | $\mathrm{Sym}_n$ only | no; Thm 68 needs less |
| Orbit of the circuit | $\mathrm{poly}(2^n)$, i.e. $[\mathrm{Sym}_n:\mathrm{Stab}(C_n)]\le 2^{O(n)}$ | exactly 1 | **yes** |
| Sensitivity | $\Omega(2^n/n^{1.5})$ | any sensitivity not $o(2^n/n^{1.5})$; precisely, any input gate on an $\epsilon$-balanced edge | no; Thm 68 covers it |
| Fan-in measure | fan-in dimension $\mathrm{rk}\,M(g)\le O(n)$ (stated with super-symmetry; CFI-symmetry suffices, Section 11, A1) | no fan-in dimension bound; instead $|\mathrm{Orbit}_{(h)}(g)|\le O(n)$ (children of $h$ per orbit of the stabiliser of $h$) | **yes**; no implication known either way (p. 4, p. 60) |
| Fan-out measure | none | $|\mathrm{Orbit}_{(g)}(h)|\le O(n)$ (parents of $g$ per orbit of the stabiliser of $g$) | **yes** |
| Restricted fan-in dimension | $O(n)$ even without super-symmetry (Thm 31 item 4) | not used | n/a |
| Origin | from a super- and CFI-symmetric CPT program | any XOR circuit family | n/a |

So the gap has exactly three entries: orbit one against polynomial orbit; an orbit-wise
child bound against a fan-in dimension bound; and an orbit-wise parent bound that Thm 67
does not supply. The paper's own wording (p. 4): the gap "concerns how symmetric the
circuits have to be and how restricted the connectivity between two consecutive circuit
layers is". Sensitivity is not in the gap.

## 7. Open questions as the paper lists them

arXiv v1, Section 9 (pp. 59 to 61). Order and content as in the text; statements in my
words.

| # | Statement | Depends on | What an answer gives, per the paper |
| --- | --- | --- | --- |
| P1 | "The first problem": lift the lower bound to circuits whose orbit is polynomial in $2^n$, not 1. Then $\mathrm{SP}_A$ of the root may have several parts; the argument that the number of linear-size parts cannot drop along a path (unless an even parent orbit occurs) then gives no contradiction. Lemma 80 gives more cases with even parent numbers than were used; it is "not clear" how to make this formal | Thm 68, Lemma 80, Cor 81, Thm 78, Def 70, Thm 75; Thm 67 item 2 | The paper states (p. 46): if the circuits of Thm 67 do not exist, then "no super- and CFI-symmetric choiceless algorithm can solve the hypercube CFI-problem". It also states the contrapositive form (p. 60): if a CFI-symmetric algorithm exists, its circuits have orbit $>1$ or break the orbit-wise child or parent bound. My inference, not the paper's statement (audit defect D5): P1 together with P2 and P3 would exclude the circuits of Thm 67 |
| P2 | "The second problem": does a logarithmic fan-in dimension imply a logarithmic number of children per orbit (or conversely)? "Probably" the parent bound is unrelated to fan-in dimension, the child bound might be. If the gates in $\mathrm{Orbit}_{(h)}(g)$ have distinct, linearly independent $\mathcal X(g')$, then $|\mathrm{Orbit}_{(h)}(g)|\le$ fan-in dimension; "it is unclear how to reason about the properties of these sets $\mathcal X(g')$" | Def 20, sets $\mathcal X(g)$, Thm 68 item 3, Thm 67 item 4 | Positive: the child condition of Thm 68 would follow from Thm 67, "we would have this covered with our lower bound" |
| P3 | Remove the $O(n)$ bound on parents per orbit. Rough idea: a single-rooted circuit narrows towards the root, so near the root gates should have few parents; Thm 78 applies to any gate, not only inputs, so one could show cancellation in the top part | Thm 78, Lemma 84, Thm 68 item 3 | Positive: the parent condition drops; this "would suffice to show that the circuit is not sensitive to enough input bits" (for that part of the gap) |
| P4 | The even-paths technique may work for less restricted circuit classes, "perhaps even for all circuits" of Thm 67 | Thm 78, Lemma 77, Lemma 80 | Would close the gap; same consequence as P1 |
| P5 | Improve Thm 75 (no linearly many singleton parts); get a finer description of $\mathrm{SP}_A$ for groups of index $\le 2^{nk}$ | Def 70, Lemmas 71 to 74, Thm 75 | "could be useful" for P1 to P4 |
| P6 | Prove that no tree-like circuit satisfies the conditions of Thm 67. Known (from Thm 68): no tree-like circuit with logarithmic fan-in degree has orbit one, since trees cancel nothing. Open: tree-like circuits with orbit $>1$ "or fewer degree restrictions" | Thm 67, Thm 68, Lemma 77 | The paper hopes the answer is negative (no such trees). Tree-like circuits were the "first idea" for a construction, "we suspect that trees are not symmetric enough" (p. 47; corrected from p. 46, audit defect D6) |
| P7 | Apply the technique elsewhere: symmetric arithmetic circuits for permanent and determinant under weaker symmetry groups (Dawar and Wilsenach). Even paths is "probably only useful" for XOR circuits; the fact that $\mathrm{SP}_A$ changes little between layers "could lead to new insights" | Def 70, Lemma 80 | No consequence claimed |
| B | A belief, not a question: for polynomial-size circuits with hypercube symmetries "a support theorem in that strong form does not hold" (strong form: every gate supported by a constant number of points). The technique uses no support theorem | Def 70 | Motivates alternating supporting partitions in place of supports |

Open problems stated elsewhere in v1:
- S1 (p. 4): is every CPT algorithm for the CFI query equivalent to a CFI-symmetric one?
  If so, Thm 1 "would in principle be sufficient" to separate CPT from P via circuit
  lower bounds.
- S2 (Section 6, p. 23 after Thm 32, and p. 43 after Lemma 61): is the symmetric basis condition necessary
  for polynomial size of the general circuit? Do the spaces of Lemma 61 occur as
  $\mathrm{Stab}_E([y]\cap x)$ in some CPT-definable set? "This could a priori be the case."
- S3 (p. 5): does the approach apply to CPT with witnessed symmetric choice? The paper
  notes that this logic defines the CFI query on unordered CFI graphs with a single
  orbit, "precisely the example for which we have the circuit lower bound".
- S4 (p. 42; added after the audit, defect D3). The question the paper calls "the most
  important question": are there objects that are neither CFI-symmetric nor have
  symmetric bases? Ideally every CPT-definable $\mu$ would satisfy the symmetric basis
  condition (Def 56). Depends on: Def 17, Def 56, Lemma 59, Thms 32, 33, Lemma 61.
  Positive answer (every CPT-definable object has symmetric bases), per the paper:
  super-polynomial lower bounds against suitable circuits "would actually separate CPT
  from P" because they would rule out every CPT algorithm for the CFI query, not only
  CFI-symmetric ones. The paper: "We do not know if this ideal situation is in fact
  reality. However, we have an example that suggests it is not." The example leads to
  Lemma 61: invariance and logarithmic codimension alone do not give a symmetric basis.
  S2's second part (do the Lemma 61 spaces occur in a CPT-definable set) is the open
  sub-question.

Only in MFCS Section 7: close the gap between Thms 1 and 2; then lift the approach to
all CPT algorithms, not only CFI-symmetric ones; the symmetric-basis class is not all
CPT-definable sets; and an alternative route via the isomorphism problem of multipedes,
"of particular interest" if the unordered CFI query turns out to be CPT-definable.
The third item overstates the arXiv text (audit defect D3): arXiv pp. 40, 42 and 43 say
only that objects without symmetric bases "may a priori be CPT-definable"; S4 is open
there.

**Check of E4's list.** E4's seven items match P6, P3, P4, P5, part of P2, P7 and B.
- Missing: **P1**, the paper's first-listed problem (polynomial orbit in general, not
  only for trees).
- Incomplete: E4's "reasoning about the sets $X(g)$" is a sub-point of **P2**; the main
  question, fan-in dimension against the orbit-wise child bound, is missing.
- P6 in E4 omits "or fewer degree restrictions".
- B is a belief, not a question; E4 lists it among the questions.
- Location: conclusion, not appendix. S1 to S3 and the MFCS-only items are not in E4.

## 8. What the paper says about base graphs and hypercubes

- **Coverage.** Thms 1, 21, 31 hold for any family of connected base graphs, given
  homogeneity and the support gap. Only hypercubes are instantiated (Section 7). Known
  CPT algorithms cover linearly ordered bases, preorders with logarithmic colour
  classes, and bases of linear degree (Dawar, Richerby, Rossman 2008; Pakusa,
  Schalthöfer, Selman 2018).
- **Pago 2021** (cited): hypercube CFI graphs have non-linear degree and admit no
  CPT-definable preorder to which the preorder algorithm applies.
- **Symmetry used.** $\mathrm{Aut}(H_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n$; the paper
  ignores $\mathbb F_2^n$ and uses $\mathrm{Sym}_n$ acting on positions (p. 43). E3 counts
  $|\mathrm{Aut}(Q_n)|=2^nn!$; the lower bound works with $n!$ alone. Polynomial orbit
  means index $\le 2^{nk}$ in $\mathrm{Sym}_n$ (Thm 75 hypothesis).
- **Size.** Only the even and odd structures $\mathfrak H^0_n,\mathfrak H^1_n$ are
  considered; $|\mathfrak H^i_n|$ is polynomial in $2^n$.
- **Treewidth** (Lemma 62, cited to Chandran and Kavitha, "Theorem 5", not read):
  $\mathrm{tw}(H_n)=\Theta(2^n/\sqrt n)$.
- **Homogeneity** (Lemmas 63, 64): $\mathfrak H^i_n$ is $\mathcal C^{\mathrm{tw}_n}$-homogeneous
  for tuples of length $\le\mathrm{tw}_n/n-n-1$. This is why $f(n)=\Theta(\mathrm{tw}_n/n)$
  and the sensitivity loses a factor $n$. The proof uses Lemma 34 of Dawar, Richerby,
  Rossman 2008 and a star (all $n$ edges at one vertex) to kill the $\mathrm{Sym}_n$ part.
- **Support gap** (Lemma 65, Cor 66): a CFI-support $S$ yields an
  $\mathrm{Aut}(\mathfrak H^i_n)$-support of size $\le|S|+n$, so $g(n)=O(1)$.
- **Halved hypercube** (p. 47): the top half of $H_n$ as a circuit (root $0^n$, leaves
  the middle layer) has orbit one, degree $n$, polynomial size, and is sensitive to no
  input: every input reaches the root an even number of times. Trees and halved
  hypercubes are the two extremes; the lower bound rules out circuits "too similar to
  the halved hypercube".
- **Input gate partitions** (proof of Thm 68): for the edge
  $\{0^a1^{n-a},0^{a-1}1^{n-a+1}\}$, $\mathrm{SP}_A=\{\{1..a-1\},\{a\},\{a+1..n\}\}$. The
  root has $\mathrm{SP}_A=\{[n]\}$ because of orbit one.
- **Witnessed choice** (p. 5): CPT with witnessed symmetric choice defines the CFI
  query on unordered CFI graphs with a single orbit; the circuit approach exploits a
  weakness that this extension does not have.

Not in E3 or E4: the $\mathrm{Sym}_n$ reduction; the factor $n$ lost in homogeneity; the
support gap $O(1)$; the halved hypercube; the partitions of input gates; the witnessed
choice remark. For H-03: the supporting partitions the paper uses are partitions of the
$n$ directions, attached to gate stabilisers in $\mathrm{Sym}_n$, not partitions of
vertices or edges.

## 9. Proofs: outline and read depth

**Theorem 1 via Thm 31.** (i) Thm 29 gives an activated set of support $\Omega(f(n))$;
Def 19 assumes it CFI-symmetric (and super-symmetric). (ii) The support gap converts to
$|\sup_{\mathrm{CFI}}(\mu_n)|=\Omega(f/g)$. (iii) Thm 21 builds $C(\mu_n)$. Lemma 22: wires
well defined. Lemma 23, Cor 24: $\mathrm{Stab}_G(\mu)\le\mathrm{Stab}_G(C(\mu))$, so
$|\mathrm{Orb}_G(C(\mu))|\le|\mathrm{Orb}_G(\mu)|$. Prop 25 and Lemma 26 (kernel lemma,
the one use of CFI-symmetry): $\mathrm{Ker}\,M[x]=\mathrm{Stab}_E(x)$ and each row has
kernel $\mathrm{Stab}_E([y]\cap x)$. Lemmas 27, 28: fan-in dimension $=\log\mathrm{maxOrb}_E$,
restricted $\le\log\mathrm{maxOrb}_{\mathrm{CFI}}$. Sensitivity: $e\in\mathcal X(r)$ iff
$\rho_e(\mu)\ne\mu$ iff $e\in\sup_{\mathrm{CFI}}(\mu)$. (iv) Lemma 8 and Lemma 10 (or
Cor 15 via Lemma 14) make $\mathrm{maxOrb}$ polynomial.
Read depth: Sections 1 to 5 read in full, statements and proofs, including Lemmas 7 to
14, 18, 22 to 28 and the proofs of Thms 21 and 31. Thm 29 is not proved in the paper.

**Theorem 67.** Lemmas 64, 65, Cor 66 read in full. Lemma 63: main-text proof sketch
read; I also read the draft full proof that the TeX source keeps in a comment block;
the appendix version (p. 67) not compared. Lemma 62 is cited, not proved.

**Theorem 2 via Thm 68 and Cor 69.** (i) Lemma 77: sensitivity iff odd number of
root-to-input paths. (ii) Alternating supporting partitions: Lemmas 71 to 73 (proofs
read). (iii) Lemma 74 and Thm 75: groups of index $\le 2^{nk}$ contain a large
alternating group on a linear orbit, so $\mathrm{SP}_A$ has sublinearly many singletons.
(iv) Lemma 76: $\mathrm{SP}_A(\sigma g)=\pi\,\mathrm{SP}_A(g)$. (v) Lemma 79: a partition of
$[n]$ has $\Omega(n^2)$ images under $\mathrm{Alt}_n$ unless it is $\{[n]\}$, one point
against the rest, or all singletons. (vi) Lemma 80, the key: with orbit-wise fan-in and
fan-out $O(n)$, the parts of size $\ge\epsilon n$ of child and parent correspond by a
bijection that moves at most one point in at most one part each way; size profiles
change by at most 2 at one size, and certain parity cases force
$|\mathrm{Orbit}_{(g)}(h)|$ even. (vii) Cor 81: if that orbit is odd, the number of parts
of size $\ge s$ ($s$ even) does not drop from child to parent. (viii) Lemmas 82, 83:
paths with a fixed orbit profile number $\prod_i|\mathrm{Orbit}_{(h_i)}(h_{i-1})|$.
(ix) Lemma 84 and Thm 78: an input gate with two parts $\ge\epsilon n$ cannot reach the
root's profile $\{[n]\}$ through odd orbits only, so each profile class has an even
number of paths. (x) Proof of Thm 68 from the input partitions; Cor 69 by the entropy
bound on $\sum_{k\le\epsilon n}\binom nk$.
Read depth: statements of Thm 68, Cor 69, Def 70, Lemmas 71 to 84, Thm 75, 78 read in
full. Proofs read: Cor 69, Lemmas 71 to 73, 76, 77, 80, Cor 81, Lemmas 83, 84, Thm 78,
Thm 68, Thm 75 (appendix version; identical to a draft kept in the source), Lemma 82,
Cor 90 and the final step of Lemma 74. Lemma 79: sketch only. **Not read:** the core
of Lemma 74 (appendix Lemmas 86 to 88, Thm 85); Lemma 89 is cited (Babai, Cameron,
Pálfy).

**Not read at all:** Section 6 proofs (Lemmas 34 to 58, 59, 61; Thms 32, 33 beyond
their statements); appendix Sections 10.1 to 10.3 except as noted; the cited sources
(Dawar, Richerby, Rossman 2008; Anderson and Dawar; Chandran and Kavitha; Babai and
others; Dixon and Mortimer).

## 10. Points for the auditor (scout's remarks, unaudited)

1. **Sensitivity in Thm 1.** Thm 1 says $\Omega(\mathrm{tw}_n)$; Thm 31 gives
   $\Omega(f/g)$; for hypercubes Thm 67 gives $\Omega(\mathrm{tw}_n/n)$. The MFCS claim
   that Thm 1 "really holds in this shortened formulation" for hypercubes does not match
   Thm 67 as read. It does not affect the gap, because Thm 68 excludes
   $\Omega(\mathrm{tw}_n/n)$ too.
2. **Thm 21 item 2.** The proof uses $|\mathrm{Orb}_G(\mu)|\le|\mathrm{Orb}_{\mathrm{Aut}(\mathfrak G^S)}(\mu)|$
   as a fact. The pairs $(\rho_\emptyset,\pi)$ need not be automorphisms of
   $\mathfrak G^S$. I could not confirm the inequality. A weaker bound holds by my own
   argument: for each $\pi$ there is $F$ with $(\rho_F,\pi)\in\mathrm{Aut}(\mathfrak G^S)$
   ($G$ connected, $|S\triangle\pi S|$ even), and then
   $|\mathrm{Orb}_G(\mu)|\le|\mathrm{Orb}_{\mathrm{Aut}(\mathfrak G^S)}(\mu)|\cdot|\mathrm{Orb}_E(\mu)|$,
   which is polynomial under super-symmetry. By point 9 below, a CFI-symmetric $\mu$
   has $|\mathrm{Orb}_E(\mu)|\le2$, so for the CFI-symmetric sets of Thm 21 item 2 would
   hold anyway, up to a factor 2. Unaudited.
3. **Quantifier in Thm 75.** The stated conclusion is "not eventually $\ge cn$
   singletons". Lemma 80 uses "$o(n)$ singletons for all large $n$". The proof by
   contradiction seems to give the stronger form along subsequences; not checked.
4. **Index hypothesis.** Lemma 80 applies Thm 75 to $\mathrm{Stab}_n(h)$. The text, as
   read, does not state why $[\mathrm{Sym}_n:\mathrm{Stab}_n(h)]\le 2^{nk}$; presumably the
   orbit of $h$ lies in $V_{C_n}$, of size $\mathrm{poly}(2^n)$.
5. **Thm 29** is extracted from a proof in Dawar, Richerby, Rossman 2008; the paper adds
   that homogeneity for bounded-length tuples suffices "by closer inspection". Theorem 1
   depends on it. The PDF of that paper is in `sources/pdf/` for A-01.
6. **Def 19** is informal in arXiv ("necessary"); the MFCS version makes it a support
   condition. "Every known algorithm is CFI-symmetric" is asserted without proof.
7. **Typos in the source:** Thm 75 "$0<c\le n$"; Lemma 80 proof "size $\ge g(n)-1$" for
   $\epsilon n-1$; Cor 69 "strictly less than $o(\cdot)$"; the conclusion says "fan-in
   degree" where Thm 67 has fan-in dimension.
8. **Page numbers** are those of the arXiv v1 PDF headers (XX:n), located through
   extracted text; off by one is possible near page breaks.
9. **Is super-symmetry implied by CFI-symmetry?** My reading of Def 17: every component
   $\gamma\in\mathcal C(\mu)$ is CFI-symmetric (condition 2 with $x=\mu\in\mathrm{tc}(\mu)$),
   so $\mathrm{Stab}_E(\gamma)$ has index 2 and "$\rho_F$ flips $\gamma$" is a homomorphism
   $\mathbb F_2^E\to\mathbb Z_2$. Condition 1 says $\mathrm{Stab}_E(\mu)$ is the kernel of
   their sum, so $|\mathrm{Orb}_E(\mu)|\le2$. Then Lemma 8 gives
   $\mathrm{maxOrb}_E(\mu)\le2|\mathrm{tc}(\mu)|$, polynomial for an activated set. If this
   is right, a CFI-symmetric set is super-symmetric in the sense of Def 9, the
   super-symmetry hypothesis of Thms 1 and 67 and of Thm 31 item 5 is redundant. The
   remark "or vice versa" on p. 3 (CFI-symmetric but not super-symmetric) has no
   instance **only if super-symmetry is read as Def 9**. On p. 3 super-symmetry means
   fixed by all flips; in that sense every nonempty CFI-symmetric set is an instance,
   since its flip orbit is exactly 2 (corrected after the audit, defect D2; see
   Section 11, A1 and A7). This would widen the class of programs covered, not change
   the gap. Derived here; audited in `ledger/2026-12-07-H-01-auditor-1.md`, confirmed.

After the audit: points 1, 2, 4 and 9 are confirmed and point 3 is confirmed as a
mismatch with the repair open. The audited forms are in Section 11; the text of this
section is kept as first written, apart from the D2 correction in point 9.

## 11. Audited remarks

Added after the audit `ledger/2026-12-07-H-01-auditor-1.md` (verdict pass). Each item
below was checked again by me against the TeX source of v1 before it was written here.
Where I could not confirm something, I say so.

**A1. CFI-symmetry gives flip orbit exactly 2 (sheet point 9, sharper form; audit
Evidence 7).** Let $\mu\neq\emptyset$ be CFI-symmetric. By the paper's definition of
$\mathrm{tc}$ (p. 6), $\mu\in\mathrm{tc}(\mu)$, so Def 17 condition 2 applies to
$\mathcal C(\mu)$ and each $\gamma\in\mathcal C(\mu)$ has $|\mathrm{Orb}_E(\gamma)|=2$.
Hence $\varphi_\gamma(F)=[\rho_F\gamma\neq\gamma]$ is a nonzero homomorphism
$\mathbb F_2^E\to\mathbb Z_2$. Condition 1 gives
$\mathrm{Stab}_E(\mu)=\ker\sum_\gamma\varphi_\gamma$; Prop 25 gives
$\mathrm{Stab}_E(\mu)=\bigcap_\gamma\ker\varphi_\gamma$. The second has index
$2^{\dim\mathrm{span}\{\varphi_\gamma\}}$, the first index at most 2. So all
$\varphi_\gamma$ equal one functional $\varphi\neq0$, and $|\mathcal C(\mu)|$ is odd
(otherwise the sum is 0 and $\mu$ would be fixed by all flips, against
$\ker\varphi\neq\mathbb F_2^E$). Therefore $|\mathrm{Orb}_E(\mu)|=2$ exactly; for
$\mu=\emptyset$ it is 1. Consequences: Lemma 8 gives
$\mathrm{maxOrb}_E(\mu)\le2|\mathrm{tc}(\mu)|$, and Lemma 27 bounds the unrestricted
fan-in dimension by $\log(2|\mathrm{tc}(\mu)|)$. So a CFI-symmetric activated set is
super-symmetric in the sense of Def 9, and the super-symmetry hypothesis of Thms 1, 67
and of Thm 31 item 5 is redundant. MFCS p. 73:12 says super-symmetry is required for
exactly this step. Also checked by me: $\sup_{\mathrm{CFI}}(\mu)=\{e:\varphi(\chi(e))=1\}$,
so by Thm 21 item 3, $\mathcal X(r)=\sup_{\mathrm{CFI}}(\mu)$. The auditor's exhaustive
check over three edges is `checks/audit_H-01_cfi_symmetry.py` with its log; I did not
rerun it.

**A2. The inequality in the proof of Thm 21 fails in general; Thm 21 stands for
CFI-symmetric sets (sheet point 2; audit Evidence 7).** The proof of Thm 21 (p. 20)
asserts $|\mathrm{Orb}_G(\mu)|\le|\mathrm{Orb}_{\mathrm{Aut}(\mathfrak G^S)}(\mu)|$.
Counterexample (the auditor's, checked by hand): path $a$–$b$–$c$, $e=ab$, $f=bc$,
$S=\{a\}$, $\mu=\{e_0,f_1\}$. $\mathrm{Aut}(G)=\{\mathrm{id},\pi\}$ with $\pi$ swapping $a,c$.
$(\rho_\emptyset,\pi)\mu=\{f_0,e_1\}\neq\mu$, so $|\mathrm{Orb}_G(\mu)|=2$. The cycle space
is trivial, and the only automorphism of $\mathfrak G^S$ over $\pi$ is
$(\rho_{\{e,f\}},\pi)$, which maps $e_0\mapsto f_1$, $f_1\mapsto e_0$ and fixes $\mu$; so
$|\mathrm{Orb}_{\mathrm{Aut}(\mathfrak G^S)}(\mu)|=1$. This $\mu$ is not CFI-symmetric
(flipping both edges flips two components but moves $\mu$). The general bound
$|\mathrm{Orb}_G(\mu)|\le|\mathrm{Orb}_{\mathrm{Aut}(\mathfrak G^S)}(\mu)|\cdot|\mathrm{Orb}_E(\mu)|$
holds, because for each $\pi$ some $(\rho_F,\pi)$ lies in $\mathrm{Aut}(\mathfrak G^S)$
($G$ connected, $|S\triangle\pi S|$ even) and flips are normal. With A1 the factor is 2,
so Thm 21 item 2, and Thm 31 item 2, stand for CFI-symmetric sets. Theorem 32 (general
sets) was not examined.

**A3. Quantifier mismatch between Thm 75 and Lemma 80 (sheet point 3; audit Evidence
7).** Confirmed by reading both statements. Thm 75 as stated negates only "for all large
$n$, at least $cn$ singleton parts". The proof of Lemma 80 (statement p. 54, use of
Thm 75 p. 55) needs, for every gate at every
large $n$, fewer singleton parts than $|Q|\ge\epsilon n$, i.e. $o(n)$ uniformly over the
gates. A sequential form ($o(n)$ along every sequence of groups of index $\le2^{nk}$)
would give the uniform form by choosing a worst gate for each $n$; the stated form does
not. Whether the proof gives the sequential form (padding the other indices with
$\mathrm{Sym}_n$) depends on the proof of Lemma 74 (appendix Thm 85, Lemmas 86 to 88),
which neither the auditor nor I read. **Repair: not confirmed.** Status of Thm 68 as
proved rests on this point.

**A4. The index hypothesis in Lemma 80 (sheet point 4; audit Evidence 7).** Confirmed:
no sentence in Section 8 states $[\mathrm{Sym}_n:\mathrm{Stab}_n(h)]\le2^{nk}$. It
follows from Thm 68 items 1 and 2. Choose for each $\pi\in\mathrm{Sym}_n$ an extension
$\sigma_\pi\in\mathrm{Aut}(C_n)$. If $\sigma_\pi h=\sigma_{\pi'}h$, then
$\sigma_\pi^{-1}\sigma_{\pi'}$ fixes $h$ and extends $\pi^{-1}\pi'$, so
$\pi^{-1}\pi'\in\mathrm{Stab}_n(h)$. Hence the index is at most
$|\{\sigma_\pi h\}|\le|V_{C_n}|=\mathrm{poly}(2^n)\le2^{nk}$ for some $k$.

**A5 (audit O1). An estimate in the proof of Thm 75 (p. 78) is wrong; the conclusion
still follows.** The proof writes
$\frac{n!}{(dn)!((1-c)n)!}\approx(1/d)^{dn}(1/(1-c))^{(1-c)n}/\sqrt{2\pi d(1-c)n}$.
Stirling's formula gives an extra factor $n^{(c-d)n}e^{(d-c)n}$, which tends to 0 since
$c<d$. My own computation for $c=0.1$, $d=0.9$, $n=100$: $\log_2$ of the left side
$=-393.2$, of the right side $=22.9$ (the auditor reports the same). The contradiction
does not need the estimate: the line before it reads
$[\mathrm{Sym}_n:G_n]>\frac{n!\,2^{nk}}{|\Delta_n|!(n-|\Delta_n|)!}=\binom{n}{|\Delta_n|}2^{nk}\ge2^{nk}$.

**A6 (audit O2). Convention for atoms; later computations (H-03) must use it.** Read
literally, Def 17 fails at atoms: $\mathcal C(e_i)=\{[z]\cap e_i:z\in e_i\}=\emptyset$, so a
component $\{f_0\}$ of $\{f_0,g_0\}$ (Example 16) would have to be fixed by every flip,
yet flipping $f$ moves it. The paper calls Example 16 CFI-symmetric (p. 14, and again in
Example 60). The base case of the kernel lemma (Lemma 26: leaf $[e_0]$, row
$\chi(e)^{\mathsf T}$, kernel $=\mathrm{Stab}_E(e_0)$) shows the intended convention:
**an atom $e_i$ counts as having one component, flipped by $\rho_F$ iff $e\in F$.**
Equivalently, in Def 17 (ii) with $y=e_i$, the number of flipped components of $y$ is
$|F\cap\{e\}|$. A related point of notation: arXiv labels leaves $[e_0]$, MFCS $[e_i]$;
the class $[e_i]$ contains whichever of $e_0,e_1$ lie in $\mathrm{tc}(\mu)$.

**A7 (audit O3). Strict super-symmetry and CFI-symmetry exclude each other for
nonempty sets.** By A1, a nonempty CFI-symmetric set has flip orbit 2, so it is not
fixed by all flips. On p. 3 ("fixed by all edge flips") and p. 11 (Dawar, Richerby,
Rossman's notion) super-symmetry is the strict notion. So p. 3's statement that the
known algorithms use sets that are "both super-symmetric and CFI-symmetric" holds only
with super-symmetry read as Def 9. Not checked: which set in Dawar, Richerby, Rossman
2008 or Pakusa, Schalthöfer, Selman 2018 plays the role of $\mu$; those papers were not
read.

## 12. Changes after the audit

- D1: Section 0 and Section 4 (headers of Thms 21, 29) now call MFCS Thms 11 and 16
  counterparts and state how they differ (homogeneity without length bound and
  $\Omega(\mathrm{tw}_n)$ in MFCS Thm 16; no restricted fan-in clause in MFCS Thm 11).
- D2: Section 10, point 9: the "or vice versa" clause is now restricted to Def 9; under
  the p. 3 sense every nonempty CFI-symmetric set is an instance.
- D3: Section 7: S4 added, the "most important question" of p. 42, with dependencies
  and the paper's stated consequence; the MFCS sentence on the symmetric-basis class is
  flagged as an overstatement, in Section 4 and Section 7.
- D4: Section 5, row 2d: the exclusion of $\Omega(\mathrm{tw}_n/n)$ is attributed to
  Thm 68 with Cor 69, not to Thm 2 as stated.
- D5: Section 7, P1: the claim that P1 with P2 and P3 excludes the circuits of Thm 67
  is marked as my inference; the paper's own statements (p. 46, p. 60) are quoted.
  Section 4: the Dixon and Mortimer comparison moved from Thm 75 to Lemma 74.
- D6: Section 7, P6: page corrected to p. 47. The ledger defects of D6 (six-line
  summary, Run section) concern the first hand-in, which is left as filed; the second
  hand-in follows the format.
- Also: Section 5 row 1e, Section 6 fan-in row and Section 10 point 9 now point to
  Section 11.
