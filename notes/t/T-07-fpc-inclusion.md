# T-07. A primary source for FPC $\subseteq C^\omega_{\infty\omega}$ on finite structures

Scout run 1 of 7 Dec 2026 (about 16:20 to 16:42). Not audited. Nothing here may be
built on before an audit.

**Summary.** A primary source states the inclusion and proves it: Otto, *Bounded
Variable Logics and Counting* (1997), Corollary 4.20, p. 108. An author's copy is on
Otto's page and is now held. The statement and proof were read in the full text,
together with the results the proof uses. A second, direct proof is sketched in
Grädel and Otto (CSL 1992), Lemma 3.2, pp. 11 to 12 of the authors' preprint, also
held now. A third sketch, by other authors, is in Cai, Fürer, Immerman (1992), proof of
Remark 7.2. The definition in Otto 1997 is the reference definition of FPC that both
sources of T-02 point to. Other formalizations in use differ in inessential ways; §4
gives a direct translation that covers them all. §4 is derived, not sourced.

**Marks** as in T-02: [sourced: identifier, number, page, read depth], [derived],
[not verified].

## 1. What T-02 needs

T-02 uses the inclusion at item 3.4, in step 7 of 6.3 (a sentence) and at the end of
6.4 (a formula $\chi(x)$ with one free element variable). The statement needed is:

> (I) For every FPC formula $\varphi(\bar x)$ whose free variables are element
> variables, there are $k$ and $\psi(\bar x)\in C^k_{\infty\omega}[\tau]$ such that for
> every finite $\tau$-structure $A$ and every tuple $\bar a$ from $A$:
> $A\models\varphi[\bar a]$ in the two-sorted sense iff $A\models\psi[\bar a]$.

$\tau$ is the finite relational vocabulary of systems (T-02 1.8). The value of $k$ is
never used: U is proved for every $k_0$. T-02 does not define FPC. Item 1.9 names
LFP+C (Atserias, Bulatov, Dawar, who point to Libkin) and IFP+C (Dawar, Richerby,
Rossman, who point to Otto 1997 for "a detailed account").

## 2. Sources that prove the inclusion

### 2.1 Otto 1997, Corollary 4.20 [sourced: proof read in the full text]

- **Source.** M. Otto, *Bounded Variable Logics and Counting. A Study in Finite
  Models*, Lecture Notes in Logic 9, Springer 1997, doi 10.1007/978-3-662-21676-7.
  Chapter 4, "Fixed-Point Logic with Counting", doi 10.1007/978-3-662-21676-7_5,
  pp. 97–114. Both DOIs resolved; title, author and year match. Reissued by Cambridge
  University Press in 2017, doi 10.1017/9781316716878 (resolved).
- **Copy.** Author's copy, dated 6 Nov 1996, from Otto's page at TU Darmstadt:
  `sources/pdf/Otto-1997-bounded-variable-logics-and-counting-LNL9-author-copy-TU-Darmstadt.pdf`
  (SHA-256 `411b96f6…88d8c5`). In this copy Chapter 4 runs from p. 97 to p. 114, as in
  the Crossref record of the print. That the text equals the print was not checked.
- **Read depth.** Text layer, with pp. 34 and 108 also read as page images. Read in full:
  Def. 1.17 (p. 29); §1.3.3–1.3.4, Defs 1.22–1.23, Lemmas 1.28–1.29, Cor. 1.30,
  Example 1.31 (pp. 30–34); Lemma 1.33 with proof (pp. 35–36); Thm 2.28, Lemma 2.29,
  Cor. 2.30 (pp. 75–77); §3.1–3.2, Defs 3.1 and 3.3, Prop. 3.6, Thm 3.7 with proof,
  Cor. 3.8 (pp. 80–84); §3.4.1, Lemmas 3.16, 3.17, Cor. 3.18, Lemma 3.19 (pp. 87–89);
  §4.1 and §4.2 up to p. 109 (pp. 97–109). The game analysis of Chapter 2 behind
  Thm 2.28 was not read.

**The logic** (Defs 4.1, 4.2, 4.5, 4.6, pp. 99–102).
- Two sorts. For a finite $\tau$-structure $A$ with $n=|A|$, the structure $A^*$ is the
  disjoint union of $A$ and the ordered set $(\{0,\dots,n\},<)$.
- Element variables range over $A$, number variables over $\{0,\dots,n\}$.
  Quantifiers of both sorts, unbounded (the number sort is finite).
- Fixed-point variables of any mixed type $(r_1,r_2)$, a subset of
  $A^{r_1}\times\{0,\dots,n\}^{r_2}$.
- Counting terms $\#_x\varphi$, with $x$ one element variable. Its value is
  $|\{a\in A: A^*\models\varphi[a]\}|$, a number in $\{0,\dots,n\}$. Counting terms
  may be substituted for number variables.
- The fixed-point operator is the inflationary one, written FP (Def. 1.23 and
  pp. 30–31; FP is read inside PFP as $\mathrm{PFP}_{X,\bar x}(X\bar x\vee\varphi)$).
  Fixed points may have parameters of either sort.
- FP+C is the smallest extension of two-sorted FP closed under forming and substituting
  counting terms (Def. 4.6). PFP+C uses partial fixed points instead.
- A formula defines a query only through its *standard part*: formulas whose free
  variables are element variables define global relations on $\mathrm{fin}[\tau]$
  (pp. 99–100). An inclusion such as "$\mathrm{FP{+}C}\subseteq C^\omega_{\infty\omega}$"
  means: every global relation that FP+C defines in this way is
  $C^\omega_{\infty\omega}$-definable.

$C^k_{\infty\omega}$ (Def. 1.17, p. 29) is the fragment of $L_{\infty\omega}$ with
variables $x_1,\dots,x_k$ and the counting quantifiers $\exists^{\ge m}$, $m\ge1$, in
place of $\exists$; $C^\omega_{\infty\omega}=\bigcup_k C^k_{\infty\omega}$. This is the
logic of T-02 1.9 (there $m\ge0$ is allowed; $\exists^{\ge0}$ is trivially true).

**Statement** (Cor. 4.20, p. 108): $\mathrm{FP{+}C}\subseteq\mathrm{PFP{+}C}
\subsetneq C^\omega_{\infty\omega}$. In words: for every formula of PFP+C, hence of
FP+C, whose free variables are element variables, there is $k$ such that the global
relation it defines on finite $\tau$-structures is defined by a formula of
$C^k_{\infty\omega}$. The hypotheses are: $\tau$ finite and relational; all structures
finite. This is (I).

**Proof as written** (p. 108). It suffices that every PFP+C-definable global relation
is closed under $\equiv_{C^k}$ for some $k$; then Lemma 1.33 gives a defining formula of
$C^k_{\infty\omega}$. Closure follows from Thm 4.18:
$\mathrm{PFP{+}C}\equiv\bigcup_k\mathrm{PFP}(I_{C^k})$. (The text says
"PFP-definable"; PFP+C is meant.) Strictness: PFP+C is in Pspace, and
$C^\omega_{\infty\omega}$ defines non-recursive queries.

**What the proof rests on**, each read as listed above.
1. Lemma 1.33 (pp. 35–36). If a logic $L$ is closed under negation and countable
   conjunctions and disjunctions and $\tau$ is finite, a global relation of arity at
   most $k$ on $\mathrm{fin}[\tau]$ is $L$-definable iff it is closed under $\equiv_L$.
   Proof: $\mathrm{fin}[\tau]$ is countable up to isomorphism; take the disjunction of
   the characteristic formulas of the classes. It applies to $L=C^k_{\infty\omega}$.
2. Thm 4.18, inclusion $\subseteq$ (p. 108), from Lemma 4.7 (FP+C and PFP+C equal the
   two-sorted extensions by the Härtig quantifier), Lemma 3.19 (a formula of
   $\mathrm{PFP}(Q_H)$ is captured, for large $k$, by a PFP formula over the
   invariant $I_{C^k}$), Lemma 4.15 ($I_{C^k}(A^*)$ is FP-interpretable over
   $I_{C^k}(A)$) and closure of FP under interpretations. The proofs of Lemmas 3.17,
   3.19 and Remark 4.3 are marked "sketch" in the book.
3. Thm 3.7 (pp. 83–84): $I_{C^k}(A)=I_{C^k}(A')$ iff $A\equiv_{C^k}A'$; Cor. 3.8
   extends this to structures with a $k$-tuple. Only the direction "$\equiv_{C^k}$
   implies equal invariants" is used. It rests on Cor. 2.30 (coherence of the type
   pre-order across structures).

So a query in $\mathrm{PFP}(I_{C^k})$ depends only on $I_{C^k}(A)$, hence is closed
under $\equiv_{C^k}$.

**Direct proof mentioned by the source** (p. 109). Otto adds that there is "a
straightforward direct proof" parallel to Lemma 1.29 and Cor. 1.30, more tedious:
a formula $\varphi(x,\nu)$ is split into a family $\varphi_{n,j}(x)$, $j\le n$, with
$\varphi[A^*]=\bigcup_{j\le n}\varphi_{n,j}[A]\times\{j\}$ for $|A|=n$. He does not
write it out. §4 below does.

### 2.2 Grädel and Otto, CSL 1992, Lemma 3.2 [sourced: proof sketch read in the full text]

- **Source.** E. Grädel, M. Otto, *Inductive definability with counting on finite
  structures*, in: Computer Science Logic, CSL '92, LNCS 702, Springer 1993,
  pp. 231–247, doi 10.1007/3-540-56992-8_15 (resolved; title, first author, year
  match).
- **Copy.** The authors' preprint, PostScript dated 19 Feb 1993, linked as
  `papers/CSL92.ps` from Otto's publication page:
  `sources/pdf/Gradel-Otto-1993-inductive-definability-counting-CSL92-preprint-Otto-page.ps`
  and a Ghostscript conversion `…-gs-converted.pdf`. The printed LNCS version was not
  opened. Holm's thesis cites this paper as "[29, Lemma 3.2]" for the same inclusion,
  which agrees with the preprint's numbering.
- **Read depth.** Page images of pp. 3, 10, 11, 12; text layer of the introduction and
  §2.1–2.2. Read in full: §2.1 with Def. 2.1 (pp. 3–4); Def. 3.1, Lemma 3.2 with its
  proof, Def. 3.3, Prop. 3.4 (pp. 11–12).

**The logic** (§2.1, Def. 2.1). $A^*=A\,\dot\cup\,(n;\le,0,e)$ with $n=|A|+1$, so the
number sort is $\{0,\dots,|A|\}$ with its order and end points. Counting terms
$\#_x[\varphi]$ over one element variable. Inflationary fixed points
$[\mathrm{IFP}_{R,\bar x,\bar\mu}\,\varphi](\bar u,\bar\nu)$ for relation variables of
mixed arity $(k,\ell)$. This is the logic of Otto 1997, with the constants $0,e$ added
(both are first-order definable from $\le$). The paper notes (p. 4) that Immerman's
variant with counting quantifiers $\exists^{\ge i}x$, $i$ a number variable, is
equivalent, and that counting over tuples, even of mixed type, adds no power.

**Statement** (Lemma 3.2, attributed to Immerman, p. 11):
$(\mathrm{FP}+\mathrm{C})\subsetneq C^\omega_{\infty\omega}$, with
$C^\omega_{\infty\omega}$ as in Def. 3.1 (variables $x_1,\dots,x_r$, quantifiers
$\exists^{\ge m}$, $m\in\omega$).

**Proof as written** (pp. 11–12). Every formula without free number variables is
translated into $\bigvee_{n}\big(\exists^{\ge n}x\,(x{=}x)\wedge\neg\exists^{\ge
n+1}x\,(x{=}x)\wedge\varphi_n\big)$, where $\varphi_n$ gives the meaning on structures
of size $n$. A formula $\psi(x,\nu)$ is expanded into a family $(\psi_\nu(x))_\nu$. One
step is shown: for $\psi(x,\nu)\equiv\nu\le\#_y\chi(x,y)$, take
$\psi_{n,\nu}:=\exists^{\ge\nu}y\,\chi'_n(x,y)$. The expansion of fixed points is
called "standard" and is not written out. So this is a sketch: one case of the number
sort is shown, the fixed-point case and the variable count are not.

### 2.3 Cai, Fürer, Immerman 1992, proof of Remark 7.2 [sourced: proof sketch; independent authors]

- **Source.** J.-Y. Cai, M. Fürer, N. Immerman, *An optimal lower bound on the number
  of variables for graph identification*, Combinatorica 12 (1992) 389–410, doi
  10.1007/BF01305232 (resolved; title, first author, year match).
- **Copy.** Held author copy
  `sources/pdf/Cai-Furer-Immerman-1992-optimal-lower-bound-Combinatorica-author-copy-Immerman-page.pdf`.
  Read: p. 19 (Cor. 7.1, Remark 7.2 and proof) as a page image; p. 6 (the description
  of FO+LFP+COUNT) in the text layer.
- **Logic.** FO+LFP+COUNT, described informally (p. 6): two-sorted, an unordered
  domain of vertices and an ordered domain of numbers, related by counting quantifiers.
  Least fixed points. No formal definition in this paper.
- **Sketch** (p. 19). For a sentence $\sigma$ and graphs of size $n$, rewrite each least
  fixed point of arity $a$ as the $n^a$-th iterate from $\emptyset$, and replace each
  quantified number variable by a disjunction (conjunction) over $0,\dots,n-1$. The
  result $\sigma_n$ is said to lie in the finitary $\mathcal C_k$, $k$ the number of
  distinct variables of $\sigma$, and to agree with $\sigma$ on structures of size at
  most $n$.
- **Defect in the sketch.** The claim "$\sigma_n\in\mathcal C_k$ with $k$ the number of
  variables of $\sigma$" fails in general when a fixed point has first-order
  parameters. Otto 1997, p. 34, says exactly this: the $L^k_{\infty\omega}$ are not
  closed under FP, since fixed points may involve first-order parameters, and their
  elimination may need extra variables (Example 1.31, a two-variable FP formula). The
  conclusion holds with a larger $k$ after the parameters are eliminated (Otto, Lemma
  1.28). T-02 never uses the value of $k$, so the defect does not matter here.

## 3. Sources that state the inclusion without proof

| Source | Identifier | Where | What it gives | Read depth |
|---|---|---|---|---|
| Immerman, Lander 1990, *Describing graphs* | doi 10.1007/978-1-4612-4478-3_5 (resolved) | printed p. 8 | informal: if FO+LFP+counting gave all of P, each P property would be in some $C_k$ on graphs of size $n$, for all $n$ | page image of p. 8; conclusion in text layer. Copy now held: `sources/pdf/Immerman-Lander-1990-describing-graphs-canonization-author-copy-Immerman-page.pdf` |
| Dawar, Pago 2024, *A Logic for P: Are we nearly there yet?*, ACM SIGLOG News 11(2) 35–60 | doi 10.1145/3665453.3665459 (resolved) | §3, pp. 41–42, Thm 3.1 | for every FPC sentence there is $k$ with invariance under $\equiv_{C^k}$; attributed to Immerman and Lander; one-sentence reason (finitary $C^k$ formula per size $n$); defines FPC with number sort $\{0,\dots,n\}$, $\#x\varphi$, bounded number quantifiers, inflationary fixed points (p. 41) | text layer of §3 opening |
| Pakusa, PhD thesis, RWTH 2015 | no identifier resolved | §2.3, pp. 27–28 | "FPC $\le C^\omega_{\infty\omega}$, see for example" Otto 1997; defines FPC with number sort $\mathbb N$, $+,\cdot$, bounded quantifiers, mixed counting terms | text layer |
| Holm, PhD thesis, Cambridge 2010 | no identifier resolved | Thm 2.13; proof of Thm 4.10 | IFP+C $\subsetneq C^\omega$ stated (reference number illegible in the text layer); Thm 4.10 sketches the rank-logic analogue "following the proof of Lemma 3.2 in" Grädel–Otto and Otto's Cor. 1.30 | text layer |
| Grädel, Grohe, Pago, Pakusa 2018 | arXiv 1802.09377 (resolved) | pp. 4:7–4:8, 4:22 | FPC $\le C^\omega_{\infty\omega}$; "the standard translation … does not increase the number of variables" (see 2.3 for why this needs parameter-free fixed points) | text layer |
| Anderson, Dawar 2014 | arXiv 1401.1125 (resolved) | §5 | "not difficult to show" for FPC with advice | text layer |
| Dawar, Richerby, Rossman, author copy | not resolved in this run | §2 | IFP+C "translates to" $C^\omega_{\infty\omega}$; number sort $\{0,\dots,n\}$ with order and arithmetic; $\#x\varphi$ over either sort, modulo $n+1$ | text layer |
| Grädel, *Algorithmic Model Theory*, lecture notes, RWTH 2010, ch. 6 | none (lecture notes) | Prop. 6.7, p. 97 | PFPC $\subseteq C^\omega_{\infty\omega}$, proof left to an exercise class | text layer; held as `sources/pdf/Gradel-2010-AMT-lecture-notes-ch6-FPC-RWTH.pdf` |
| Atserias, Bulatov, Dawar | doi 10.1016/j.tcs.2008.12.049 | p. 3 | LFP+C into $C^\omega_{\infty\omega}$, no proof | not re-read; from T-02 3.4 and T-03 |
| Bodirsky, Rydval v8 | arXiv 2002.09451v8 | p. 8 | "FPC forms a fragment of $C^\omega_{\infty\omega}$ (Corollary 4.20 in" Otto) | not re-read; from T-03. The pointer is now confirmed: Otto's Cor. 4.20 is this inclusion |

Nearby, not the statement: Hella 1996, doi 10.1006/inco.1996.0070 (resolved), Lemma
4.7, p. 8 (page image): $\mathrm{IFP}(\mathbf Q)\le\mathrm{PFP}(\mathbf Q)\le
L^\omega_{\infty\omega}(\mathbf Q)$ for any set $\mathbf Q$ of generalized quantifiers,
proof by reference to Kolaitis and Vardi. It is one-sorted. With $\mathbf Q$ the
counting quantifiers $\exists^{\ge i}$ ($i$ a constant) it does not reach FPC, whose
counting is through a number sort.

## 4. Definitions, and the bridge to other formalizations [derived]

**4.1 Comparison.** Otto 1997 and Grädel–Otto 1993 use the same logic (2.1, 2.2). It is
the definition both T-02 sources point to: Dawar, Richerby, Rossman refer to Otto 1997
for the details, and Dawar and Pago (2024, p. 41) name Grädel and Otto 1993 for the
rigorous definition and Otto 1997 for the full treatment. Other papers vary it:

| Feature | Otto 1997 / Grädel–Otto | Variants in use |
|---|---|---|
| number sort | $\{0,\dots,n\}$, order only | $\{0,\dots,n\}$ with $+,\cdot$ (DRR); $\mathbb N$ with $+,\cdot,0,1$ and bounded quantifiers (Pakusa, GGPP) |
| counting | $\#_x\varphi$, one element variable | over number variables, modulo $n+1$ (DRR); over mixed tuples with bounds (Pakusa) |
| fixed point | inflationary | least, for monotone operators (LFP+C; CFI); bounded number components (Pakusa) |

The source covers the first column. Otto (pp. 102–104) and Grädel–Otto (p. 4) say the
variants are equivalent, with partial proofs (Lemmas 4.7, 4.9). Rather than rely on
those, the lemma below translates every variant directly.

**4.2 Setting.** Call a two-sorted counting logic *admissible* if, for every finite
$\tau$-structure $A$ with $n=|A|\ge1$:
- (F1) formulas are evaluated in $A^\sharp=A\,\dot\cup\,(D_n;\dots)$, where $D_n\subseteq
  \mathbb N$ and the numeric relations, functions and constants on $D_n$ depend only
  on $n$;
- (F2) formulas are built from $\tau$-atoms and equalities on element variables, numeric
  atoms on number terms, atoms $R(\bar u,\bar\theta)$ of relation variables of mixed
  type, Boolean connectives, quantifiers over either sort (possibly bounded by a number
  term), and fixed points $[\mathrm{fp}_{R,\bar x\bar\mu}\,\chi](\bar u,\bar\theta)$ with
  $\mathrm{fp}\in\{\mathrm{ifp},\mathrm{lfp},\mathrm{pfp}\}$;
- (F3) number terms are number variables, numeric functions and constants, and counting
  terms over a tuple $\bar x'\bar\mu$ (possibly bounded) whose value is $g_n(N)$, where
  $N$ is the number of tuples in the counted range satisfying the body, the counted
  range is finite, and $g_n$ is fixed (identity, or $N\bmod(n+1)$);
- (F4) on each $A$ every fixed point ranges over a finite set of tuples, and lfp occurs
  only where the operator is monotone.

All the definitions in 4.1 are admissible. Immerman's counting quantifier
$\exists^{\ge\nu}x\,\varphi$, with $\nu$ a number variable (Grädel–Otto, p. 4; CFI), is
read as $\nu\le\#_x\varphi$.

**4.3 Lemma** [derived]. In an admissible logic, every formula $\varphi(\bar x)$ whose
free variables are element variables is equivalent on finite structures to a formula of
$C^k_{\infty\omega}$, for some $k$, with the same free variables.

*Proof.*
*Step 0 (normal form).* Rename bound variables apart. Remove element parameters from
fixed points as in Otto, Lemma 1.28 (p. 33): if $\chi$ has free element variables
$\bar z$ besides $\bar x$, use $[\mathrm{fp}_{R',\bar z\bar x\bar\mu}\,\chi'](\bar z\bar
u,\bar\theta)$, where $\chi'$ writes $R'(\bar z\,\cdot)$ for $R(\cdot)$. Stage by stage,
the $\bar z$-slice of $R'$ is the fixed point with parameters $\bar z$, for ifp, lfp
and pfp alike, and monotonicity is kept. Rewrite an atom or fixed-point application
with a repeated element variable, $R(\dots u_i\dots u_i\dots)$, as $\exists x_l\,(x_l=
u_i\wedge R(\dots u_i\dots x_l\dots))$ with $x_l$ fresh (Otto, p. 34). Number
parameters are kept. Let $k\ge1$ be the number of element variables now used, named
$x_1,\dots,x_k$.

*Step 1 (translation).* For $n\ge1$ and values $\bar j\in\mathbb N$ of the free number
variables, define $\varphi_{n,\bar j}\in C^k_{\infty\omega}$, and for a number term $t$
and $m\in\mathbb N$ a formula $[t{=}m]_{n,\bar j}$. A free relation variable $R$ of type
$(r,s)$, bound to the distinct tuple $\bar x_R$, is given a family
$\rho=(\rho_{\bar m})_{\bar m\in\mathbb N^s}$ with free variables among $\bar x_R$.
- (a) $\tau$-atoms and $x_i=x_l$ stay.
- (b) $[\nu{=}m]$ is $\top$ iff $j_\nu=m$; $[c{=}m]$ is $\top$ iff $c^{(n)}=m$;
  $[f(\bar t){=}m]:=\bigvee_{f^{(n)}(\bar m)=m}\bigwedge_i[t_i{=}m_i]$; a numeric atom
  $P(\bar t)$ becomes $\bigvee_{\bar m\in P^{(n)}}\bigwedge_i[t_i{=}m_i]$.
- (c) For a counting term $t$ over $\bar x'\bar\mu$ with body $\chi$, $|\bar x'|=r$:
  $[t{=}m]:=\bigvee_{\bar b}\big(\bigwedge_i[t_i{=}b_i]\wedge\bigvee_c\bigwedge_{\bar
  l\in M}\mathrm{Cnt}^{=c(\bar l)}[\bar x';\chi_{n,\bar j\bar l}]\big)$. Here $\bar b$
  runs over values of the bound terms, $M=M(n,\bar b)$ is the finite range of $\bar\mu$,
  and $c$ runs over maps $M\to\{0,\dots,n^r\}$ with $g_n(\sum_{\bar l}c(\bar l))=m$.
  $\mathrm{Cnt}^{=c}:=\mathrm{Cnt}_c\wedge\neg\mathrm{Cnt}_{c+1}$ with
  $\mathrm{Cnt}$ from T-02 3.1. T-02 states 3.1 for up to three variables; its proof is
  an induction on the length of the tuple and works for any length. It adds no variable.
- (d) Connectives commute. $\exists x_i\chi\mapsto\exists x_i\chi_{n,\bar j}$.
  $\exists\mu\,\chi\mapsto\bigvee_{l\in D_n}\chi_{n,\bar j[\mu\mapsto l]}$; a bound
  $\mu\le t$ adds the conjunct $\bigvee_{b\ge l}[t{=}b]$.
- (e) $R(\bar u,\bar\theta)$, $\bar u$ distinct: $\bigvee_{\bar m}\big(\bigwedge_i
  [\theta_i{=}m_i]\wedge\rho^\pi_{\bar m}\big)$, where $\pi$ is a permutation of
  $\{x_1,\dots,x_k\}$ with $\pi(\bar x_R)=\bar u$ and $\rho^\pi$ renames every variable,
  free and bound, by $\pi$ (Otto, proof of Lemma 1.29, p. 34).
- (f) $[\mathrm{fp}_{R,\bar x\bar\mu}\,\chi](\bar u,\bar\theta)$: the stage families are
  $\rho^0_{\bar m}:=\bot$ and $\rho^{i+1}_{\bar m}:=\chi_{n,\bar j[\bar\mu\mapsto\bar
  m]}[R\mapsto\rho^i]$, with $\rho^i_{\bar m}\vee$ in front for ifp, and $\bot$ outside
  the finite range. Put $F_{\bar m}:=\bigvee_{i\in\mathbb N}\rho^i_{\bar m}$ for ifp and
  lfp, and $F_{\bar m}:=\bigvee_i(\mathrm{Stab}_i\wedge\rho^i_{\bar m})$ for pfp, with
  $\mathrm{Stab}_i:=\bigwedge_{\bar m'}\forall\bar x\,(\rho^i_{\bar m'}\leftrightarrow
  \rho^{i+1}_{\bar m'})$. Then treat the application as in (e) with $\rho:=F$.

Finally $\varphi^\ast:=\bigvee_{n\ge1}\big(\exists^{\ge n}x_1(x_1{=}x_1)\wedge
\neg\exists^{\ge n+1}x_1(x_1{=}x_1)\wedge\varphi_{n,\emptyset}\big)$.

*Variables.* Every clause uses only $x_1,\dots,x_k$: $\mathrm{Cnt}$ adds none,
$\pi$ permutes them, $\forall\bar x$ uses $\bar x$. All conjunctions and disjunctions
are countable. So $\varphi^\ast\in C^k_{\infty\omega}$.

*Correctness.* Induction on formulas, for all $n$, $\bar j\in D_n$ and correct families
$\rho$ (that is, $A\models\rho_{\bar m}[\bar a]$ iff $(\bar a,\bar m)\in R$ whenever
$|A|=n$). (a)–(d) follow from (F1)–(F3) and T-02 3.1. (e): renaming every variable by
a permutation $\pi$ gives $A\models\rho^\pi[\beta]$ iff $A\models\rho[\beta\circ\pi]$,
and the free variables of $\rho^\pi$ are among $\bar u$, so nothing is captured. (f):
by induction on $i$, $\rho^i$ defines the $i$-th stage (inflationary for ifp, plain
iteration for lfp and pfp). By (F4) the candidate set is finite. For ifp the stages
increase, become stationary, and their union is the fixed point. For lfp the operator
$F$ is monotone, so $F^i(\emptyset)\subseteq F^{i+1}(\emptyset)$ by induction; the chain
becomes stationary at a fixed point, and $F^i(\emptyset)\subseteq P$ for every fixed
point $P$; so the union is the least fixed point. For pfp, once two consecutive stages
agree they agree forever, so the disjunction gives that stage, and $\emptyset$ if no
two agree. The outer disjunction selects $n=|A|$. $\square$

**4.4 Consequence for T-02.** For the definition of Otto 1997 and Grädel–Otto 1993,
(I) is sourced (2.1). For the variants in 4.1, (I) follows from Lemma 4.3, which is
derived here and not audited. In particular LFP+C, as named by Atserias, Bulatov,
Dawar, is covered as soon as its least fixed points are taken only for monotone
operators; Libkin's definition was not opened (§5).

## 5. Search record and what was not opened

Searched under: "Grädel Otto inductive definability with counting on finite
structures"; "Otto bounded variable logics and counting"; "Grohe descriptive
complexity canonisation definable graph structure theory draft"; "fixed-point logic
with counting $C^\omega_{\infty\omega}$ proof translation number variables counting
quantifiers"; "Martin Otto publications expressive power of fixed-point logic with
counting"; "Immerman Lander describing graphs"; "Grädel finite model theory and
descriptive complexity chapter". Local holdings were searched in the text layer for
"C^ω", "FPC", "IFP+C", "translat", "unwind", "Otto".

Not opened (none is needed now; listed for the owner):
- the printed LNCS version of Grädel–Otto 1993 (only the preprint was read);
- Project Euclid's copy of Otto 1997 (automated access refused by the site; the
  author's copy was used instead);
- Libkin, *Elements of Finite Model Theory*; Ebbinghaus and Flum, *Finite Model
  Theory*; Immerman, *Descriptive Complexity*; Grohe 2017 (Lecture Notes in Logic 47):
  no open copy was found or sought further;
- Otto, J. Symbolic Logic 61 (1996), doi 10.2307/2275602 (resolved): no open copy
  linked from the author's page.

## 6. Not verified

- That the author's copy of Otto 1997 and the preprint of Grädel–Otto equal the printed
  texts. Page numbers here are those of the copies.
- Otto's game analysis of Chapter 2 (behind Thm 2.28 and Cor. 2.30), and the details of
  the proofs marked "sketch" in the book (Remark 4.3, Lemmas 3.17, 3.19, 2.29).
- Lemma 4.3 is derived here and has not been audited. Its use of T-02 3.1 for tuples of
  any length rests on reading that proof as a general induction.
- Empty structures: the sources and Lemma 4.3 assume $|A|\ge1$. U uses only the
  nonempty systems $S_\pm$.
- Otto's Example 1.31 (p. 34) was used only for the remark on variable counts in 2.3.
  Its last sentence seems to need $\forall x\forall y(\varphi(x,y)\to Exy)$ for
  transitivity; this was not checked further.
- The identifiers of Dawar–Richerby–Rossman, of the two theses, and of the lecture notes
  were not resolved.

## 7. The sentence Proposition U may now carry

> "No sentence of fixed-point logic with counting decides solvability on $K_{\le1}$,
> and no formula $\chi(x)$ of it defines the solution on $K_{=1}$. This follows from the
> $C^\omega_{\infty\omega}$ forms of U(a) and U(b), because every formula of FP+C (the
> formalization of Grädel and Otto; Otto, Bounded Variable Logics and Counting, 1997,
> Defs 4.1–4.6) whose free variables are element variables is equivalent on finite
> structures to a formula of $C^\omega_{\infty\omega}$ (Otto 1997, Cor. 4.20, p. 108,
> statement and proof read in the full text of the author's copy; Grädel and Otto,
> CSL 1992, Lemma 3.2, proof sketch). For the other common formalizations of FPC
> (number sort $\mathbb N$ with $+,\cdot$, counting over tuples or modulo $n+1$, least
> fixed points of monotone operators) the same inclusion is derived in T-07,
> Lemma 4.3, and not yet audited."

**Status.** Item 3.4 of T-02: *sourced* (Otto 1997, Cor. 4.20, with read depth as in
2.1), pending the audit of this hand-in. Lemma 4.3: *derived*. The FPC form of U then
rests on exactly what the $C^\omega_{\infty\omega}$ form rests on (T-02 6.1, derived;
Thm 3.1, sourced; see the T-03 audit), and on nothing more.
