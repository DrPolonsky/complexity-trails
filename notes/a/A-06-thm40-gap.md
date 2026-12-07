# A-06. The gap in the proof of Thm 40 of Dawar, Richerby, Rossman 2008

Builder note, 7 Dec 2026. Status of the note as a whole: **derived** (not audited).
Each item carries its own label: *sourced* (identifier, page, read depth), *derived*
(argued here, gaps named), *computed* (script and log in `checks/`), *conjectured*.
Nothing here is proved in the sense of `ops/PROTOCOL.md`.

## 0. Sources and read depth

- **DRR.** Dawar, Richerby, Rossman, APAL 152 (2008) 31–50, doi 10.1016/j.apal.2007.11.011
  (resolved by the A-01 auditor). Reference copy: the journal text
  `sources/pdf/dawar et al -- choiceless ptime, counting etc..pdf`. Read here: journal
  pp. 43–49 (Cor. 21, Thm 22, Section 7, Section 8, Thm 40, Cor. 41) in full text through
  Ghostscript text extraction; p. 48 also as a page image. Proofs of Lemmas 34–39 and
  Thm 33 read step by step for the use of homogeneity. Thm 20 and its proof (p. 42):
  **not read in this run.**
- **Pago 2023.** arXiv 2302.05426v1, TeX source `fullVersion.tex` unpacked in the
  scratchpad. Read: the statement of Thm 29 (`thm:DRR_supportLowerBoundCFI`, TeX
  lines 1076–1085), the paragraph after it, the proof of Thm 31 (TeX line 1115), the
  statement of the CFI theorem (TeX line 641), the hypercube homogeneity paragraph and
  the commented draft proof (TeX lines 2025–2130). Full text of those passages.
- **Pago, PhD thesis**, "Limitations of Choiceless Computation", RWTH Aachen, oral exam
  12 July 2023 (title page: author Benedikt Pago; examiners Grädel and Dawar). Copy:
  `sources/pdf/Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf`, from
  `https://logic.rwth-aachen.de/pub/pago/diss.pdf` (saved by another run; the A-06 auditor
  re-downloaded it and found it byte-identical). **Identifier: none found.** No DOI, URN
  or library record was found after a web search under "Pago 'Limitations of Choiceless
  Computation' dissertation RWTH Aachen 2023 DOI" and a grep of the thesis text for
  "doi", "urn:", "18154", "publications.rwth". The RWTH publications server answered a
  scripted search with a challenge page; not pursued. The group page
  `logic.rwth-aachen.de/Publications/pago.html.en` lists it as "PhD thesis, RWTH Aachen
  University, 2023" without a DOI (seen in search results only). So the thesis is cited
  by title, author, institution, exam date and URL, which falls short of rule 5; the
  owner may want the library record. Read: Section 6.2 (thesis pp. 106–111) in full text
  through text extraction; Def. 3.0.4 (p. 41).
- **GGPP.** Grädel, Grohe, Pago, Pakusa, "A finite-model-theoretic view on propositional
  proof complexity", arXiv 1802.09377 (LMCS 15:1). Copy in `sources/pdf/`. Read: Section
  5.4, statement of Thm 5.7 and the first two paragraphs of its proof, Def. 5.11, Cor. 5.12,
  through text extraction. The class $\mathcal F$ and the structures
  $\mathrm{CFI}[G;p;\lambda]$ were **not** read.
- **Pago 2024**, "Choiceless computation and symmetry: limitations of definability",
  arXiv 2401.07147v1 (CSL 2021). Reference copy:
  `sources/pdf/Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf`
  (saved 01:50 by another run). **Duplicate:** the file I saved at 01:58,
  `sources/pdf/Pago-2024-choiceless-computation-symmetry-limitations-arXiv2401.07147.pdf`,
  is byte-identical to it (`cmp`, 818415 bytes each). The duplicate is left in place, for
  the chair or a scout to remove. Read: only the passages found by search (text lines
  227, 254–262).

## 1. The statements (journal text)

Notation of the paper: $\mathfrak G^0,\mathfrak G^1$ are the even and odd preordered CFI
graphs over an ordered base graph $G$; $\mathrm{HF}(I)$ the hereditarily finite sets over
$I$; supports are taken for a group acting on $I$ (Section 7, p. 43).

- **Supports (p. 43).** $S\subseteq I$ supports $x$ if every $g\in\Gamma$ that fixes $S$
  pointwise fixes $x$. $\sigma(x)$ is the least size of a support.
- **Active elements, $\mathrm{Active}^+$ (p. 43, before Cor. 21).** $\mathrm{Active}^+(I)$ is
  the set $\mathrm{Active}(I)$ of active objects of the run, together with the numbers up to
  $\max(\|I\|^p,\|I\|^q)$. **Active objects (p. 37, the paragraph before Def. 5; read in
  the second run, text extraction):** an object of $\mathrm{HF}(I\cup N)$ is *critical* at a
  stage if it is true or false, is in the range of a dynamic function, or is part of a
  tuple that some dynamic function maps to a value other than $\emptyset$. An object is
  *active* at a stage if it is in the transitive closure of a critical object.
  $\mathrm{Active}(I)$ is the substructure of $\mathrm{HF}(I\cup N)$ of the objects that
  become active in the run; it is closed under the automorphisms of $I$. Term values that
  are computed but never stored are not critical, hence need not be active.
- **Cor. 21 (p. 43).** For a program $\bar\Pi=(\Pi,p,q)$ there is an IFP+C formula
  $\varphi$ with $\mathrm{Active}^+(I)\models\varphi$ iff $\bar\Pi$ accepts $I$.
- **Cor. 31 (p. 45).** $\bar\Pi$ a $\widetilde{\mathrm{CPT}}(\mathrm{Card})$ program activating
  objects of rank $\le r$; fixed degree $k$; then there is $c$ such that for every large
  enough ordered $k$-regular $G$, every object activated on $\mathfrak G^0$ or
  $\mathfrak G^1$ has a support of size $O((c\log_2\|G\|)^r)$ for $\mathrm{Aut}(\mathfrak G^0)$.
- **Transitively $k$-supported part (p. 45).** $\bar I_k$: all $x\in\mathrm{HF}(I)$ such that
  every element of $\mathrm{TC}(x)$ has a support of size $\le k$; also the structure of
  vocabulary $\langle\sigma,\in,\emptyset\rangle$ on it.
- **Type (p. 46, the sentence before Def. 32).** "the $C^m$-type of a tuple $\bar a$ in a
  structure $I$ is the collection of $C^m$ formulae that are true in $(I,\bar a)$". So the
  entries of $\bar a$ are constants of an expanded structure; the $m$ variables are all
  free to be quantified. Call this the *constant reading*. The *free-variable reading*
  (formulas $\varphi(x_1,\dots,x_\ell)$ with at most $m$ variables in all) is coarser.
- **Def. 32 (p. 46).** $I$ is $C^m$-homogeneous if any two tuples $\bar a,\bar b$ with the same
  $C^m$-type are mapped onto each other by an automorphism. Tuples of every length.
- **Homogeneity remark (p. 46).** "every ordered CFI graph $\mathfrak G^0$ or $\mathfrak G^1$
  is $C^n$-homogeneous for any $n\ge2$ as there is an automorphism mapping $a$ to $b$ if
  and only if the two elements are in the same equivalence class of the pre-order". Linear
  orders such as $N$ are $C^n$-homogeneous. The input may be assumed to contain a linear
  order of sufficient length.
- **Thm 33 (p. 46).** $k\ge0$, $m>1$, $I,J$ $C^{mk}$-homogeneous of the same vocabulary.
  If $I\equiv_{C^{mk}}J$ then $\bar I_k\equiv_{C^m}\bar J_k$.
- **Where Thm 33 uses homogeneity.** Only in Lemma 38 ($\Rightarrow$), p. 47: from
  $\mathrm{tp}_I(\alpha,\beta)=\mathrm{tp}_I(\alpha,\alpha_y)$ it takes an automorphism with
  $\rho(\alpha\beta)=\alpha\alpha_y$. These are tuples of $2k$ atoms. The thesis of Pago
  (Section 6.2, text after Lemma 6.2.6, p. 109) says the same: "the only place where homogeneity is ever needed".
- **Thm 40 (p. 48).** The parity query for preordered CFI graphs is not accepted by any
  $\widetilde{\mathrm{CPT}}(\mathrm{Card})$ program that activates sets of rank at most
  $o(\log n/\log\log n)$.
- **Proof of Thm 40 (p. 48), in four steps.**
  (a) By Cor. 21 there is $m$ such that if $\bar\Pi$ accepts $I$ and
  $\mathrm{Active}^+(I)\equiv_{C^m}\mathrm{Active}^+(J)$ then $\bar\Pi$ accepts $J$.
  (b) By Cai, Fürer, Immerman, for large $n$ there is a 3-regular $G$ with $O(n)$ vertices
  and $\mathfrak G^0\equiv_{C^n}\mathfrak G^1$.
  (c) By Cor. 31, objects in $\mathrm{Active}^+(\mathfrak G^0)$ or
  $\mathrm{Active}^+(\mathfrak G^1)$ have supports of size $\le c(\log_2n)^r$.
  (d) "By Theorem 33, $\mathrm{Active}^+(\mathfrak G^0)\equiv_{C^m}\mathrm{Active}^+(\mathfrak G^1)$
  for all $m<n/(c(\log n)^r)$." If $r=o(\log n/\log\log n)$ the bound is unbounded, so
  $\bar\Pi$ also accepts $\mathfrak G^1$.
- **Cor. 41 (p. 49).** For each $r\in\mathbb N$ the parity query for preordered CFI graphs is
  not defined by any $\widetilde{\mathrm{CPT}}(\mathrm{Card})$ program activating only sets
  of rank $\le r$. (Given as a consequence of Thm 40.)

## 2. The gap, exactly

The step in question is (d). It has two independent defects. I checked both against the
text; the auditor's reading of A-01 is right on both.

**G1. From $\bar I_k$ to $\mathrm{Active}^+$ (a gap in the proof).**
- Needed: $\mathrm{Active}^+(\mathfrak G^0)\equiv_{C^m}\mathrm{Active}^+(\mathfrak G^1)$, to
  feed step (a).
- Proved: Thm 33 gives $\bar I_k\equiv_{C^m}\bar J_k$ for the whole transitively
  $k$-supported parts ($I=\mathfrak G^0$, $J=\mathfrak G^1$, with numbers).
- Difference: by (c), $\mathrm{Active}(I)\subseteq\bar I_k$. But $C^m$-equivalence does not
  pass to substructures unless they are definable, uniformly, with few variables.
  $\mathrm{Active}(I)$ is defined by the run of the program on $I$; nothing in the paper
  defines it inside $\bar I_k$. The paper has no lemma for this step. The conclusion of
  (d) is about the two runs; proving it requires showing that the runs correspond, which
  is what the theorem is to prove. As printed, the step does not follow.
- **The authors' route (sourced, p. 43, the sentence before Cor. 21).** "In fact, $\varphi$
  does not need access to the whole of $\mathrm{HF}(I\cup N)$ but only needs the elements of
  $\mathrm{Active}(I)$ along with the numbers up to the greater of $\|I\|^p$ and $\|I\|^q$"
  (short quotation). Read with Cor. 31 ($\mathrm{Active}(I)\subseteq\bar I_k$ on both inputs),
  this says what was meant: evaluate the formula $\varphi$ of Thm 20 on $\bar I_k$ and
  $\bar J_k$, and transfer its value by Thm 33. So the paper does point to the route; it
  does not carry it out. (The first run said "nothing in the paper defines it"; that is
  true of $\mathrm{Active}(I)$, but it missed this sentence.)
- **What a careful reader must add (derived).**
  (i) The formula $\varphi$ of Thm 20 gives the right answer on every transitive $U$ with
  $\mathrm{Active}^+(I)\subseteq U\subseteq\mathrm{HF}(I\cup N)$, not only on
  $\mathrm{HF}(I\cup N)$ and $\mathrm{Active}^+(I)$. Routine from the proof of Thm 20, if
  that proof locates each term value as an object (I have not read it; the A-06 auditor
  read it and calls this routine).
  (ii) Term values that are computed but never stored also lie in $U=\bar I_{k'}$. They
  are not active (p. 37), so Cor. 31 does not cover them. This needs a short lemma
  (Lemma S, §3d): supports grow by a factor that depends only on the program. Not in the
  paper.
  (iii) $\varphi$ uses a bounded number of variables, so $C^m$-equivalence with $m$ large
  enough decides it. Standard.
- **Verdict on G1.** Not merely exposition: the inference as printed is invalid, and
  item (ii) is a lemma the paper does not state. It is routine in kind: (i) and (iii) are
  routine, and (ii) is a short induction on terms. The bridge of §3e writes the three
  items as one lemma (derived; its step 2 is item (i) and is not written out).

**G2. Homogeneity (a false claim used as a hypothesis).**
- Needed: Thm 33 needs $I=\mathfrak G^0\sqcup N$ and $J=\mathfrak G^1\sqcup N$ to be
  $C^{mk}$-homogeneous, at least for tuples of length $\le2k$ (Lemma 38), with
  $k=c(\log n)^r$.
- Given in the paper: the remark of p. 46. Its reason concerns single elements (an
  automorphism maps $a$ to $b$ iff they are in one preorder class). It says nothing about
  tuples.
- Difference: for tuples the claim is false in general (Section 3a: exact counterexample
  for $n=2,3$, computed; for all $n$, derived). So step (b) must choose $G$ with more care
  than "3-regular with $\mathfrak G^0\equiv_{C^n}\mathfrak G^1$": two large 3-regular
  graphs joined by two edges satisfy (b) and fail homogeneity for pairs at every level
  below the treewidth of the halves (Section 3a). Repair: Section 3b.

**Minor points (derived, not checked in depth).**
- M1. Thm 33 is stated for $m>1$. Lemma 39 defines $\mathrm{Eq}$, $\mathrm{In}$ through a
  third molecule $\gamma$; for these to depend only on the binary type one needs the
  extension property of Lemma 34 for three molecules, i.e. $3k\le mk$, so $m\ge3$. Thm 40
  uses $m$ large, so this does not matter there.
- M2. (Auditor's (iv).) The proof uses $c(\log_2n)^r$; Cor. 31 gives $(c\log_2\|G\|)^r$.
  For $r=o(\log n/\log\log n)$, $\log\big(n/(c\log n)^r\big)=\log n-r\log c-r\log\log n\to\infty$.
  Harmless.
- M3. In (d) the number of variables $m$ of Cor. 21 is fixed by the program; the clause
  "for all $m<n/(c(\log n)^r)$" means: Thm 33 applies with that $m$ once $n$ is large.
  Harmless.

## 3. Counterexample and repair

### 3a. The tuple counterexample to the p. 46 remark (computed for $n=2,3$; derived for all $n$)

**Claim.** Let $G$ be connected, ordered, with a 2-edge cut $\{e,f\}=\delta(P)$. In the
preordered $\mathfrak G^T$ the pairs $(e^0,f^0)$ and $(e^1,f^0)$ lie in different orbits
of $\mathrm{Aut}(\mathfrak G^T)$.

*Proof (derived; rests on $\mathrm{Aut}(\mathfrak G^T)=\{\rho_F:F\in\ker\partial\}$, which the
paper states on journal p. 34 without proof and the A-01 auditor confirmed by computation).* A flip
$\rho_F$ maps $(e^0,f^0)$ to $(e^1,f^0)$ iff $e\in F$, $f\notin F$. An element of
$\ker\partial$ (an even subgraph) meets every cut evenly, so $|F\cap\{e,f\}|$ is even.
Hence no such $F$. $\square$

**Same types (computed).** Script `checks/A-06_tuple_homogeneity_check.py`, log
`checks/A-06_tuple_homogeneity_check.log`. Base graphs: two copies of a 3-regular graph,
each minus one edge $ab$, joined by $aa'$ and $bb'$ (3-regular, 2-edge cut). The script
builds the preordered CFI graph, encodes the preorder by class colours (classes are
$C^2$-definable from the preorder), individualises the pair, and runs colour refinement
($C^2$) and folklore 2-WL ($C^3$) in lockstep with a shared palette. It solves
$\partial F=0$, $F_e=1$, $F_f=0$ over $\mathbb F_2$ for the orbit question.

| Base | atoms | same orbit | same $C^2$-type | same $C^3$-type |
| --- | --- | --- | --- | --- |
| $(K_4-e)+(K_4-e)$ (control) | 56 | no | yes | no |
| $(K_{3,3}-e)+(K_{3,3}-e)$ | 84 | no | yes | **yes** |
| $(K_4-e)+(\text{Petersen}-e)$ (control) | 98 | no | yes | no |
| $(\text{Petersen}-e)+(\text{Petersen}-e)$ | 140 | no | yes | **yes** |

So the remark of p. 46 fails for pairs at $n=2$ (every row) and at $n=3$ (rows 2 and 4).
The controls show that 2-WL does separate the pair when one side of the cut is small.
The equivalence of folklore 2-WL with $C^3$ is the theorem of Cai, Fürer, Immerman
(memory, not re-read).

**All $n$ (derived, sketch).** Individualising $e^0,f^0$ freezes $e,f$. The rest splits
into the CFI structures over the two sides $A,B$ with pinned boundary. The two pinned pairs
give charge vectors that differ on both sides at once, one twist in $A$ and one in $B$.
If $\mathrm{tw}(A),\mathrm{tw}(B)$ are large compared with $n$, each side's twisted and
untwisted versions are $C^n$-equivalent (CFI theorem in treewidth form, as stated in
Pago 2023, TeX line 641, citing CFI 1992 and Atserias, Bulatov, Dawar), and the
duplicator plays the two strategies side by side. Not written out: the composition
lemma for the bijective game when the cross relations between $A$ and $B$ are fixed by
class colours and pinned atoms, and the CFI theorem for bases with pinned pendant edges.

### 3b. Homogeneity that Thm 40 can use

**Sourced.** GGPP, arXiv 1802.09377, Thm 5.7 (LMCS p. 4:31): there is $\ell\ge1$ (they take
$\ell\ge12/\varepsilon$, $\varepsilon$ the expansion constant) such that for every $k$ and
every CFI structure $A$ over a graph of the expander class $\mathcal F$, $k$-tuples have
the same $C^{\ell k}$-type iff they are in one $\Gamma$-orbit. Read depth: statement and
start of proof; whether $\mathrm{CFI}[G;2;\lambda]$ over ordered $G$ is the same structure as
the preordered $\mathfrak G^T$ of DRR was **not checked**. Pago 2023 says (TeX line 1085)
that homogeneity is "stated in [DRR] and proved in [ggpp]" for "certain ordered CFI-graphs".

**Lemma H (derived; my own argument for the case at hand).** Let $G$ be connected and
3-regular, with the preordered $\mathfrak G^T$. Let $\ell,s\ge1$ be such that every cut
$\delta(P)$ with $|\delta(P)|\le3\ell$ has $\min(|P|,|V\setminus P|)\le s$. Then
$\mathfrak G^T$ (and $\mathfrak G^T\sqcup N$) is $C^M$-homogeneous for tuples of length
$\le\ell$, for every $M\ge\max(4,\,4\ell+\tfrac52s+1)$.

*Proof.* Let $\bar a,\bar b$ have the same $C^M$-type.
1. Classes are $C^2$-definable ("exactly $j$ atoms strictly below"), so $a_i,b_i$ lie in
   the same class for all $i$. Number entries are equal (each number is $C^2$-definable).
2. For a position $i$ and an edge $e$ touched by it ($a_i\in e^*$, or $a_i\in v^*$ with
   $e\in E(v)$), let $\pi_{i,e}(\bar a)\in e^*$ be $a_i$ itself, or the neighbour of $a_i$ in
   $e^*$. Let $D$ be the set of touched edges; $|D|\le3\ell$. A flip $\rho_F$ maps $\bar a$
   to $\bar b$ iff $F_e=d_{i,e}:=[\pi_{i,e}(\bar a)\ne\pi_{i,e}(\bar b)]$ for all $(i,e)$
   (from $\rho_F(v^X)=v^{X\triangle(F\cap E(v))}$).
3. $d_{i,e}$ does not depend on $i$: "$x_i$ and $x_j$ pin the same atom of $e^*$" is a
   formula with at most 4 variables (e.g. $\exists z\,(z\in e^*\wedge z\sim x_i\wedge z\sim x_j)$),
   so it holds for $\bar a$ iff for $\bar b$; as $|e^*|=2$, this forces $d_{i,e}=d_{j,e}$.
   Write $d\in\mathbb Z_2^D$.
4. Some $F\in\ker\partial$ has $F|_D=d$ iff $d$ is orthogonal to every cut contained in
   $D$, because $(\ker\partial)^\perp=\operatorname{im}\partial^{\mathsf T}$ is the cut space.
5. Suppose no flip maps $\bar a$ to $\bar b$. Take $P$ with $\delta(P)\subseteq D$ and
   $\langle d,1_{\delta(P)}\rangle=1$. The cut of $P$ is the disjoint union of the cuts of the
   components of $G[P]$, so one component has odd sum; its cut has size $\le3\ell$, so it or
   its complement has $\le s$ vertices; in the second case repeat with the complement.
   We get $P$ with $G[P]$ connected, $|P|\le s$, $\delta(P)\subseteq D$, odd sum.
6. For each $e\in\delta(P)$ fix a position $i_e$ touching $e$. Let $\psi_P(\bar x)$ say:
   there are $z_e\in e^*$ ($e\in E[P]\cup\delta(P)$) and $z_v\in v^*$ ($v\in P$) with
   $z_v\sim z_e$ for $e\in E(v)$, and $z_e=\pi_{i_e,e}(x_{i_e})$ for $e\in\delta(P)$.
   Variables: $\le\ell+\tfrac32s+3\ell+s+1$.
7. In a fixed labelling, $\psi_P(\bar a)$ holds iff there are bits $\beta$ on
   $E[P]\cup\delta(P)$, equal to the pinned bits on $\delta(P)$, with
   $\sum_{e\in E(v)}\beta_e=t(v)$ for $v\in P$; as $G[P]$ is connected (solve on a spanning
   tree), iff $\sum_{e\in\delta(P)}\mathrm{bit}(\pi_{i_e,e}(\bar a))=\sum_{v\in P}t(v)$.
   For $\bar b$ the left side changes by $\langle d,1_{\delta(P)}\rangle=1$. So exactly one
   of $\psi_P(\bar a),\psi_P(\bar b)$ holds: contradiction. $\square$

Gaps named: step 4 uses the description of $\mathrm{Aut}(\mathfrak G^T)$ from DRR journal
p. 34 (stated without proof there). The variable count in step 6 is not optimised and not
checked by a second reader.

For a 3-regular family with edge expansion $h>0$ ($|\delta(P)|\ge h|P|$ for
$|P|\le|V|/2$) one may take $s=3\ell/h$, so the level is $M_0(\ell)=(4+7.5/h)\ell+1=O(\ell)$.
This is the shape of GGPP Thm 5.7.

### 3c. Thm 33 with types at a higher level (derived)

The proof of Thm 33 goes through with "type" meaning $C^M$-type for any $M\ge mk$, if
$I\equiv_{C^M}J$ and $I,J$ are $C^M$-homogeneous for tuples of length $\le2k$. Reason:
Lemma 34 and the bijection $g$ of the proof only need that $(m-1)k+k\le M$ pebbles fit in
the $M$-pebble bijective game, and $C^M$-types of tuples of length $\le M$ on finite
structures are isolated by single $C^M$ formulas (the paper's citation [11]). Needed
because homogeneity is upward closed in the level but not downward: Pago assumes
$C^{\mathrm{tw}_n}$-homogeneity, and $\mathrm{tw}_n$ need not equal $mk$.

**Which reading of "type" (added after the audit, derived).** This section, Lemma 38 and
the game invariant of Thm 33 use the **free-variable reading** (§1): the type of an
$\ell$-tuple at level $M\ge\ell$ is the set of formulas $\varphi(x_1,\dots,x_\ell)$ with at
most $M$ variables in all. In that reading, "same type of the $mk$ pebbled atoms" is "a
winning position of the $M$-pebble bijective game", and the invariant survives the
replacement of a molecule: lifting $k$ pebbles keeps a winning position, and placing $k$
new ones by the duplicator's bijections gives a winning position again, as long as
$mk\le M$. In DRR's literal **constant reading** (p. 46) the same step loses $k$ levels
per extension; that is why Lemma 34, "immediate" in the paper, needs about $mk+k$
variables under that reading (the auditor's observation O1). The two readings compare
as follows, for an $\ell$-tuple: the constant type at level $L$ determines the
free-variable type at level $L$; the free-variable type at level $L+\ell$ determines the
constant type at level $L$ (replace the constants by $\ell$ fresh variables). For
homogeneity (same type $\Rightarrow$ same orbit) this gives: constant-reading
homogeneity at level $L$ implies free-variable homogeneity at level $L+\ell$, and
free-variable homogeneity at level $L$ implies constant-reading homogeneity at level $L$.
Lemma H counts $\bar x$ among its variables, so it gives free-variable homogeneity
directly. Consequence for Thm 29: see §4, "the level of the homogeneity hypothesis".

### 3d. Lemma S: term values stay in a constant multiple of $k$ (derived)

**Lemma S.** For each program $\Pi$ there is $C_\Pi$ (depending only on the syntax of $\Pi$)
such that: if every object activated by $\Pi$ on $I$ has a support of size $\le k$ for
$\Gamma=\mathrm{Aut}(I)$, then every value of every term of $\Pi$ under every variable
assignment the run evaluates, and every element of its transitive closure, has a support of
size $\le C_\Pi\max(k,1)$. So all of them lie in $\bar I_{k'}$, $k'=C_\Pi\max(k,1)$.

*Proof sketch.* The state at each stage is $\Gamma$-invariant (the run is choiceless;
DRR p. 45 uses the consequence that activated sets are closed under $\Gamma$). So
$[\![s]\!](\rho\nu)=\rho[\![s]\!](\nu)$, and the union of supports of the variable values is a
support of $[\![s]\!](\nu)$. Let $F_s(K)$ bound the supports in $\mathrm{TC}(\{[\![s]\!](\nu)\})$
when all variable values have transitive supports $\le K$. Then $F_x(K)=K$; dynamic
function values, atoms, numbers, Booleans give $\max(k,1)$; $\bigcup$, TheUnique give
$F_s$; a pair gives $\max(vK,F_{s_1},F_{s_2})$; a comprehension
$\{t(x):x\in r:g\}$ gives $\max\big(vK,\;F_t(\max(K,F_r(K)))\big)$, with $v$ the number of
free variables. By induction on syntax $F_s(K)\le c_s\max(K,k,1)$ with $c_s$ a constant.
Rules and do-forall ranges are handled the same way. $\square$ Not written out: the
complete list of term and rule constructors of DRR Section 4 (I used the list in the A-01
note, not the paper).

### 3e. The bridge lemma: what replaces Cor. 21 in step (d) (derived, one step named)

**Bridge.** For each program $\Pi$ there are constants $C_\Pi$ (Lemma S) and $w_\Pi$ such
that: let $I,J$ be inputs of equal size with the same number sort $N$; suppose every object
activated by $\Pi$ **on $I$** has a support of size $\le k$; let $k'=C_\Pi\max(k,1)$. If
$\bar I_{k'}\equiv_{C^{w_\Pi}}\bar J_{k'}$ (with numbers), then $\Pi$ accepts $I$ iff $\Pi$
accepts $J$.

*Proof sketch.*
1. By Lemma S the whole run on $I$ (every term value and its transitive closure) lies in
   $U_I:=\bar I_{k'}$. $U_I$ is transitive.
2. **(Named, not written out.)** There are sentences $\mathrm{Acc}_\Pi$, $\mathrm{Rej}_\Pi$ of
   $C^{w_\Pi}$ such that for every input $X$ and every transitive $U\subseteq\mathrm{HF}(X\cup N)$
   containing the atoms and $\emptyset$: $U\models\mathrm{Acc}_\Pi$ iff the run of $\Pi$ on $X$
   computed inside $U$ never needs an object outside $U$ and accepts; the same for
   $\mathrm{Rej}_\Pi$ with rejection. Construction: the translation of Thm 20, with each term
   value located as an element of $U$ by extensionality, $y=t$ iff
   $\forall z\,(z\in y\leftrightarrow z\in t)$, and the stage induction unrolled over the
   $|N|$ numbers so the sentence is finite (variable count fixed by reuse).
3. If the computation inside a transitive $U$ never fails, it equals the true run: by
   induction on stages and term structure, an element of $U$ with the right elements
   (all in $U$ by transitivity) is the true value.
4. On $I$ the computation never fails (step 1), so $U_I$ satisfies $\mathrm{Acc}_\Pi$ or
   $\mathrm{Rej}_\Pi$ according to the answer. $C^{w_\Pi}$-equivalence (a winning bijective
   game, which on any structures implies agreement on all $C^{w_\Pi}$ sentences) transfers
   it to $U_J:=\bar J_{k'}$. By 3 the true run on $J$ gives the same answer. $\square$

Two remarks. The hypothesis is needed on one side only; this matters for Pago's Thm 29
(Section 4). And Cor. 21 is not used; whether Cor. 21 itself is correct as stated (its
proof handles term values that are never stored) is not checked here.

### 3f. The repaired proof of Thm 40 and Cor. 41 (derived)

Let $\bar\Pi$ activate sets of rank $\le r$, $r=o(\log n/\log\log n)$, and decide parity.
1. Choose base graphs $G$: 3-regular, $O(n)$ vertices, edge expansion $\ge h$ fixed, with
   $\mathfrak G^0\equiv_{C^{\varepsilon n}}\mathfrak G^1$. Such families: 3-regular
   expanders have treewidth $\Omega(n)$ (memory, not verified) and the CFI theorem in
   treewidth form (Pago 2023, TeX line 641; sourced only through Pago) gives the
   equivalence. GGPP Thm 5.6 (cited there to [13]) states the same for their expander class
   (statement seen, not read in context).
2. Cor. 31: activated objects on $\mathfrak G^0$ have supports $\le k=(c\log n)^r=n^{o(1)}$.
3. Lemma S: $k'=C_\Pi k$.
4. Lemma H with $\ell=2k'$: $\mathfrak G^i\sqcup N$ are $C^M$-homogeneous for tuples of
   length $\le2k'$, for $M\ge M_0=(8+15/h)k'+1$. (Or GGPP Thm 5.7.)
5. Thm 33 at level $M$ (3c) with $m=\max(w_\Pi,3)$, $M=\max(mk',M_0)=n^{o(1)}<\varepsilon n$
   for large $n$: $\bar I_{k'}\equiv_{C^m}\bar J_{k'}$.
6. Bridge: $\bar\Pi$ gives the same answer on $\mathfrak G^0$ and $\mathfrak G^1$.
   Contradiction. Cor. 41 follows as in the paper.

Status: derived. It stands or falls with step 2 of the bridge (not written out), Lemma S
(sketch), Lemma H (or the unchecked match with GGPP), and the existence of the expander
family with linear treewidth (memory).

## 4. The effect on Pago 2023

**What is cited (sourced, TeX lines 1076–1085).** Thm 29, "implicit in the proof of
Theorem 40 in [DRR]": $(G_n)$ base graphs, $\mathrm{tw}_n$ their treewidth,
$\mathfrak G^S_n,\mathfrak G^{S'}_n$ non-isomorphic CFI structures; $f(n)\le\mathrm{tw}_n$ such
that both are $C^{\mathrm{tw}_n}$-homogeneous for tuples of length $\le2f(n)$. Then any CPT
program that distinguishes them for all $n$ activates on $\mathfrak G^S_n$ a set whose
smallest support has size $\Omega(f(n))$. No proof is given; the thesis (Thm 6.2.7,
p. 110) gives one.

**Which parts of the gap it inherits.**
- G2 is **not** inherited: homogeneity, for bounded length, is a hypothesis. Pago says
  (TeX line 1083) that "by closer inspection" only tuples of bounded length are needed;
  this agrees with Section 1 (length $2k$). For the hypercubes Pago proves it separately
  (Lemma 63 and the claims after it; not checked here).
- The level: Pago's hypothesis is at level $\mathrm{tw}_n$, Thm 33 at level $mk$. The
  thesis applies Thm 33 with $m=\mathrm{tw}_n/f(n)$, so $mk=\mathrm{tw}_n$ up to rounding;
  3c removes the rounding issue.
- **G1 is inherited.** The thesis proof of Thm 6.2.7 rests on its Cor. 6.2.2 ("Let $k$ be
  such that $\Pi$ activates only sets with a support of size $\le k$ on input $I$. Then there
  is a formula $\varphi\in$ FPC such that $\bar I_k\models\varphi$ iff $\Pi$ accepts $I$"),
  justified by "This follows immediately from Lemma 6.2.1" (= DRR Cor. 21). That is the
  step G1.
- **A third point, G3 (derived), specific to the one-sided form.** Thm 29 bounds supports
  on $\mathfrak G^S_n$ only. The thesis proof assumes the bound for $I=\mathfrak G^0_n$ and
  then applies Cor. 6.2.2 to $I_{f(n)}$ **and** $J_{f(n)}$; Cor. 6.2.2 for $J$ needs the
  bound on the run on $J$, which is not assumed. In DRR this does not arise, because
  Cor. 31 bounds both runs.

**Does the repair cover Thm 29? (derived)** Yes, with a constant that depends on the
program, provided the homogeneity hypothesis is read at the right level (next paragraph; added
after the audit). Suppose all activated sets on $\mathfrak G^S_n$ have supports
$\le k=f(n)/(m C_\Pi)$ with $m=\max(w_\Pi,3)$. Then $k'=C_\Pi k\le f(n)$, so the homogeneity
hypothesis covers tuples of length $2k'\le2f(n)$; and $mk'\le f(n)\le\mathrm{tw}_n$. With
$\mathfrak G^S_n\equiv_{C^{\mathrm{tw}_n}}\mathfrak G^{S'}_n$ (Pago's CFI theorem), 3c gives
$\bar I_{k'}\equiv_{C^m}\bar J_{k'}$, and the one-sided bridge gives equal answers. So a
distinguishing program activates on $\mathfrak G^S_n$ a set of support
$>f(n)/(mC_\Pi)=\Omega(f(n))$. Two caveats: Pago's CPT is BGS-logic, not the ASM model of
DRR, so Lemma S and the bridge must be re-read for that syntax (the thesis, Def. 3.0.4 and
p. 41, says non-iteration terms "can only produce sets of constant complexity", which is
the content of Lemma S, without proof). And unordered inputs: Lemma S and the bridge use
only $\Gamma=\mathrm{Aut}(I)$, so the order plays no role.

**The level of the homogeneity hypothesis (added after the audit, derived, not
audited).** Pago defines the type with constants (TeX line 1083: "the collection of all
$C^{\mathrm{tw}_n}$-formulas that are true in $(\mathfrak G^S_n,\bar a)$"), so Thm 29
assumes constant-reading homogeneity at level $\mathrm{tw}_n$. The route of 3c needs
free-variable homogeneity at a level $M$ no higher than the equivalence level, and the
CFI theorem gives equivalence only at level $\mathrm{tw}_n$. By the comparison in 3c,
the hypothesis yields free-variable homogeneity for $2k'$-tuples only at level
$\mathrm{tw}_n+2k'$. The two levels miss by $2k'$. Shrinking $k'$ does not remove the miss,
because both levels are fixed: one by the hypothesis, one by the CFI theorem. So the
repair covers Thm 29 when its hypothesis holds in the free-variable reading at level
$\mathrm{tw}_n$, or in the constant reading at level $\mathrm{tw}_n-2f(n)$. Taken literally, at
level $\mathrm{tw}_n$ with constants, a gap of $2k'\le2f(n)$ levels remains. For the
hypercubes this needs Pago's homogeneity proof (Lemma 63, cops-and-robber transfer) to
work at a slightly lower level. It plausibly does, since that transfer has slack, but this
is not checked. What would refute this point: a proof of Thm 33 that runs with
constant-reading types at the equivalence level.

**If the repair failed: which results of Pago 2023 lose what (corrected after the audit;
read in the TeX source, lines 478–512, 1099–1160, 2145–2262).** The support lower bound
Thm 29 is cited once, in the proof of Thm 31 (TeX line 1115, the only `\ref` to it apart
from the motivating remark at line 857). It enters through $\mu_n$, "the CFI-symmetric h.f.
set with large support", whose support it bounds below.
- **Thm 31** (detailed main theorem, five items).
  - Item 3 (sensitivity $\Omega(f/g)$): uses Thm 29. Lost.
  - Items 1, 2 (gates, orbit): from Thm 21 and the polynomial bounds of CPT. Not lost.
  - Item 4 (restricted fan-in dimension): from Thm 21 and Lemma `XOR_maxOrbBound`. Not lost.
  - Item 5 (unrestricted fan-in dimension). Super-symmetric branch: Lemma
    `XOR_maxOrbBoundSuperSymmetric`, no use of Thm 29; not lost. Second branch (few
    components after removing $f(n)/g(n)$ edges): the proof applies it to
    $\sup_{\mathrm{CFI}}(\mu_n)$ through Cor. `XOR_relationOrbitSizesEdgeFlips`. The size
    $f/g$ is the lower bound that Thm 29 supplies, but the hypothesis is about removing
    a given number of edges, and the proof does not say how a lower bound on
    $|\sup_{\mathrm{CFI}}(\mu_n)|$ meets it. Dependence on Thm 29: **not assessed**.
- **Thm 1** (informal main theorem). It assumes super-symmetry. Item 3 (sensitivity
  $\Omega(\mathrm{tw}_n)$) comes from Thm 31 item 3: lost. Item 4 (fan-in dimension) is Thm 31
  item 5 in its super-symmetric branch: not lost. Items 1, 2: not lost.
- **Thm 33** (symmetric-basis version, TeX line 1142; proof omitted, "in the same way as"
  Thm 31). Item 3 (sensitivity $\Omega(f/(g\log|\mathfrak G^S_n|))$): lost. Item 4 (fan-in
  dimension, under "super-symmetric or few components"): as Thm 31 item 5. Items 1, 2:
  not lost.
- **Thm 67** (hypercubes, Thm 31 instantiated). Item 3 (sensitivity
  $\Omega(2^n/n^{1.5})$): lost. Item 4 (unrestricted fan-in $O(n)$): Thm 31 item 5,
  super-symmetric branch, since Thm 67 assumes super-symmetry: not lost. Items 1, 2: not
  lost.
- **The hypercube conclusion.** TeX line 2243: the circuits of Thm `XOR2_symmetricCircuitsDoNotCompute`
  "do not satisfy Property 3 from Theorem 31 and are therefore ruled out". That step uses
  item 3, so it is lost: without Thm 29 the circuit lower bound would no longer exclude a
  super- and CFI-symmetric program; it would only exclude one whose CFI-symmetric set has
  large support.
- **Do not use Thm 29:** Thm 21 (`XOR_mainCircuitTheorem`); **Thm 32**
  (`XOR_generalCircuitTheorem`, TeX line 1125: a translation theorem for any CPT-definable
  $\mu_n$, with no support hypothesis); Thm 2 (`mainLowerBound`), Thm
  `XOR2_symmetricCircuitsDoNotCompute` and its corollary (pure circuit statements).

The first run listed Thm 32 among the losses and omitted item 5 of Thm 31; both are
corrected here (audit defects D1, D2).

## 5. Is the gap known?

Searched: web search (two queries) under "Dawar Richerby Rossman Choiceless polynomial
time counting Cai-Fürer-Immerman graphs erratum OR correction OR gap Theorem 40
homogeneous" and "transitively k-supported / k-symmetric choiceless polynomial time CFI
support lower bound homogeneity active objects Pago thesis"; the texts of Pago 2023
(arXiv 2302.05426, TeX), Pago's thesis (RWTH 2023), Pago 2024 (arXiv 2401.07147), GGPP
(arXiv 1802.09377), for "homogen", "Theorem 40", "Active", "erratum", "mistake", "gap".

Findings.
- No erratum or correction of DRR found after a search under the terms above.
- The restriction of homogeneity to tuples of bounded length is known: Pago 2023 (TeX
  line 1083) and the thesis remark under Thm 6.2.3 ("sufficient to have $C^{mk}$-homogeneity
  for all tuples of length $\le2k$").
- Homogeneity of CFI structures over ordered expanders is proved in GGPP Thm 5.7; Pago 2023
  credits the proof of the DRR claim for "certain ordered CFI-graphs" to GGPP.
- That the p. 46 claim fails for tuples over general ordered bases (Section 3a): no source
  found after a search under the terms above plus "2-edge cut", "homogeneous CFI tuples".
- That the step from $\bar I_k$ to $\mathrm{Active}^+$ needs a lemma (G1), and the one-sided
  issue (G3): no source found after a search under the terms above. The thesis treats the
  step as immediate (Cor. 6.2.2).
- Not searched: Blass, Gurevich, Shelah 1999 for their version of the bridge for
  $k$-symmetric objects (copy in `sources/pdf/`, not opened); Rossman 2010 (not in the
  folder); Scholar citation lists of DRR.

## 6. Status of each item

| Item | Status |
| --- | --- |
| Statements of Section 1 | sourced, journal pp. 43–49, full text (extraction), p. 48 image |
| G1 is a gap in the proof | derived (reading of the text) |
| G2: p. 46 remark false for pairs, $n=2,3$ | computed (script, log) + derived (orbit argument) |
| G2 for all $n$ | derived, sketch; composition lemma not written |
| Lemma H | derived |
| GGPP Thm 5.7 | sourced, statement read; match of definitions not checked |
| Thm 33 at level $M$ | derived |
| Lemma S | derived, sketch |
| Bridge | derived; step 2 not written out |
| Repaired Thm 40, Cor. 41 | derived, conditional on the four items above |
| Pago Thm 29: statement | sourced (TeX lines 1076–1085) |
| Thm 29 inherits G1, G3; not G2 | derived |
| Repair covers Thm 29 | derived, conditional as above, plus re-reading for BGS-logic, plus the level of the homogeneity hypothesis (§4, added after the audit, not audited) |
| What Pago 2023 loses if Thm 29 fails | derived (reading of the TeX source); corrected after the audit (D1, D2) |
| Expanders: linear treewidth | memory, not verified |

## 7. Not verified

- DRR Thm 20 and its proof (p. 42): not read by me (the A-06 auditor read it). The bridge
  does not use it, but its step 2 imitates the translation of Thm 20. The definition of
  active objects (p. 37, the paragraph before Def. 5) was read in the second run.
- Thm 31 item 5, second branch: its dependence on Thm 29 is not assessed (§4).
- The level point for Thm 29 (§4): derived after the audit, not audited.
- Step 2 of the bridge: the simulating sentences are described, not written.
- The composition lemma behind "G2 for all $n$".
- The equivalence of folklore 2-WL with $C^3$ (used to read the computation).
- GGPP: the definitions of $\mathcal F$ and $\mathrm{CFI}[G;p;\lambda]$.
- Pago's Lemma 63 and the hypercube homogeneity.
- CFI 1992: the text extraction of the copy in `sources/pdf/` gave no usable hits; the CFI
  theorem is used only as stated in Pago 2023 and DRR p. 48.

## 8. Audited remarks

From the audit `ledger/2026-12-07-A-06-auditor-1.md` (verdict pass, defects D1–D8).
Statuses change only on the chair's ruling; this section records what the audit found.
- **Both defects of the published proof confirmed.** G1: step (d) of the proof of Thm 40
  (journal p. 48) does not follow from Thm 33. It is a missing lemma of a routine kind, and
  the intended route can be read from p. 43. G2: the p. 46 homogeneity remark is false for
  pairs, and the proof uses it as the hypothesis of Thm 33. Closing G2 needs expanders with
  GGPP Thm 5.7 or Lemma H, which the auditor judges not routine in 2008.
- **Counterexample reproduced by independent code** (`checks/audit_A-06_independent.py`
  and its log). That code does not use my script or the cycle-space description:
  orbits are found by brute force on the gadgets with backtracking; the preorder is a
  binary relation; types are taken with the tuple entries as constants. Both parities
  $T=\emptyset$, $T=\{v_0\}$ were run.
  - $(K_{3,3}-e)^{+2}$, $(Q_3-e)^{+2}$, $(\text{Petersen}-e)^{+2}$: different orbits, same
    $C^2$- and $C^3$-type.
  - $(K_4-e)^{+2}$ and $(K_4-e)+(K_{3,3}-e)$: same $C^2$-type, $C^3$ separates.
  - $C^4$ (folklore 3-WL, `checks/audit_A-06_c4_k33.py`) separates the $K_{3,3}$ pair.
  - $|\mathrm{Aut}|=2^{|E|-|V|+1}$ on all 10 structures. This confirms DRR's description of
    $\mathrm{Aut}(\mathfrak G^T)$ (p. 34) on these instances.
- **Lemma H checked step by step** (steps 1–7): no error found. Its only dependency is the
  description of $\mathrm{Aut}(\mathfrak G^T)$ (DRR p. 34). The proof holds under both readings
  of "type".
- **The rest of the repair stays derived.** This covers §3c (the level change; the audit's
  verdict is "unclear" because of the type reading, treated in §3c and §4 since), Lemma S
  (a sketch; no error found; the list of constructors is second-hand), the bridge, the
  repaired Thm 40, and the cover of Thm 29.
  - **Where it could fail:** step 2 of the bridge. It needs a $C^{w}$ sentence, with $w$
    independent of $|N|$, that simulates the run inside a transitive $U$, detects a
    missing term value, and counts active objects for the bound $q$. The auditor sees
    no conceptual obstacle.
- **On Pago:** G3 was confirmed in the thesis, p. 110; Thm 29 avoids G2 and inherits G1.
  The list of what would be lost was wrong; it is corrected in §4.

## 9. Changes after the audit

- D1. §4: Thm 32 removed from the list of results that depend on Thm 29. It is a
  translation theorem with no support hypothesis (TeX line 1125).
- D2. §4: the list is redone item by item for Thms 1, 31, 33, 67 and the hypercube
  conclusion. Thm 31 item 5 is added: its super-symmetric branch does not use Thm 29; for
  its second branch the dependence is not assessed.
- D3. §2, G1: the p. 43 sentence before Cor. 21 is added, with the three items a careful
  reader must add and the verdict "routine in kind; item (ii) is a lemma the paper does
  not state".
- D4. §3a, §3b: "DRR p. 7" corrected to journal p. 34.
- D5. §1: DRR's definition of type (p. 46, constants) recorded. §3c: the free-variable
  reading fixed for the repair, and the two readings compared. §4: the consequence for
  the level of Pago's hypothesis added (derived, not audited).
- D6. §0: no DOI or library record found for the thesis; the search is recorded.
- D7. §0: the duplicate is named
  (`sources/pdf/Pago-2024-choiceless-computation-symmetry-limitations-arXiv2401.07147.pdf`,
  saved by me, byte-identical to the earlier `...Pago-2021-...arXiv2401.07147v1.pdf`). Not
  deleted.
- D8. §1: active objects are defined in the paragraph before Def. 5 on p. 37, not in
  Def. 5. That paragraph has now been read, and its content is recorded.
