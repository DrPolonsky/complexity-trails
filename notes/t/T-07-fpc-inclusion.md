# T-07. A primary source for FPC $\subseteq C^\omega_{\infty\omega}$ on finite structures

Scout run 1 of 7 Dec 2026 (about 16:20 to 16:42). Audited:
`ledger/2026-12-07-T-07-auditor-1.md`, verdict pass, one major defect confined to
Lemma 4.3 and six minor ones. Scout run 2 (about 16:57 to 17:05) made the corrections
listed in §8. The corrections of run 2 have not been audited.

**Summary.** A primary source states the inclusion and proves it: Otto, *Bounded
Variable Logics and Counting* (1997), Corollary 4.20, p. 108. An author's copy is on
Otto's page and is now held. The statement and its two-line proof were read in the full
text, together with the lemmas the proof uses; several of those are only sketched in
the book (2.1). A second, direct proof is sketched in Grädel and Otto (CSL 1992), Lemma
3.2, pp. 11–12 of the authors' preprint, also held now. A third sketch, by other
authors, is in Cai, Fürer, Immerman (1992), proof of Remark 7.2. The definition in Otto
1997 is the definition of FPC that both sources of T-02 point to. The audit wrote out a
direct proof for it (4.4). Lemma 4.3 extends the direct translation to variants with
inflationary fixed points, or least fixed points of monotone operators, whose number
ranges depend only on the size of the structure. It does not cover partial fixed points
(4.5), fixed points with bounds that depend on the structure, or the definitions in
sources not opened (4.6).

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

### 2.1 Otto 1997, Corollary 4.20 [sourced: statement and two-line proof read in the full text; the proof rests on a chain of lemmas, several of them sketched]

- **Source.** M. Otto, *Bounded Variable Logics and Counting. A Study in Finite
  Models*, Lecture Notes in Logic 9, Springer 1997, doi 10.1007/978-3-662-21676-7.
  Chapter 4, "Fixed-Point Logic with Counting", doi 10.1007/978-3-662-21676-7_5,
  pp. 97–114. Both DOIs resolved; title, author and year match. Reissued by Cambridge
  University Press in 2017, doi 10.1017/9781316716878 (resolved).
- **Copy.** Author's copy, dated 6 Nov 1996, from Otto's page at TU Darmstadt:
  `sources/pdf/Otto-1997-bounded-variable-logics-and-counting-LNL9-author-copy-TU-Darmstadt.pdf`
  (SHA-256 `411b96f6…88d8c5`). In this copy Chapter 4 runs from p. 97 to p. 114, as in
  the Crossref record of the print; the PDF page is the printed page plus 6 (audit).
  That the text equals the print was not checked.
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
finite. For FP+C this is (I).

**Proof as written** (p. 108). Two lines. It suffices that every PFP+C-definable global
relation is closed under $\equiv_{C^k}$ for some $k$; then Lemma 1.33 gives a defining
formula of $C^k_{\infty\omega}$. Closure follows from Thm 4.18:
$\mathrm{PFP{+}C}\equiv\bigcup_k\mathrm{PFP}(I_{C^k})$. (The text says
"PFP-definable"; PFP+C is meant.) Strictness: PFP+C is in Pspace, and
$C^\omega_{\infty\omega}$ defines non-recursive queries.

**What the proof rests on**, each read as listed above. Several links are sketches or
informal arguments in the book.
1. Lemma 1.33 (pp. 35–36), proof complete. If a logic $L$ is closed under negation and
   countable conjunctions and disjunctions and $\tau$ is finite, a global relation of
   arity at most $k$ on $\mathrm{fin}[\tau]$ is $L$-definable iff it is closed under
   $\equiv_L$. It applies to $L=C^k_{\infty\omega}$. The arity bound is harmless, since
   $k$ may be raised.
2. Thm 4.18, inclusion $\subseteq$ (p. 108). The proof is written out for FP+C ("the
   arguments for FP+C and PFP+C are completely analogous"). Its inputs:
   - Lemma 4.7 (FP+C and PFP+C equal the two-sorted extensions by the Härtig
     quantifier): an informal proof, leaning on Remark 4.3 (a sketch) extended to the
     Härtig quantifier;
   - Lemma 3.19, a sketch, on top of Lemma 3.17, also a sketch;
   - Lemma 4.15 ($I_{C^k}(A^*)$ is FP-interpretable over $I_{C^k}(A)$): a short proof,
     "obviously in Ptime". It hides the step
     $(A,\bar a)\equiv_{C^k}(A',\bar a')\Rightarrow(A^*,\bar a)\equiv_{C^k}(A'^*,\bar a')$,
     which the audit checked (Duplicator plays her strategy on the first sort and the
     identity on the number sort);
   - closure of FP under interpretations.
3. Thm 3.7 (pp. 83–84): $I_{C^k}(A)=I_{C^k}(A')$ iff $A\equiv_{C^k}A'$. Only the
   direction "$\equiv_{C^k}$ implies equal invariants" is used. It rests on Lemma 2.29
   (a sketch) and Cor. 2.30.
4. Cor. 3.8 extends Thm 3.7 to structures with a $k$-tuple. It is needed, because (I)
   concerns formulas with free variables. Its justification in the book is one
   sentence, "The proof also shows …".
5. For PFP+C with first-order parameters, Lemma 3.17 needs parameter elimination
   (Lemma 1.28). See 4.5 for the PFP case. T-02 needs only FP+C.

So a query in $\mathrm{FP}(I_{C^k})$ depends only on $I_{C^k}(A)$, hence is closed
under $\equiv_{C^k}$. The audit judged each sketch for the FP case completable in a
paragraph. The direct proof in 4.4 bypasses the chain.

**Direct proof mentioned by the source** (p. 109). Otto adds that there is "a
straightforward direct proof" parallel to Lemma 1.29 and Cor. 1.30, more tedious:
a formula $\varphi(x,\nu)$ is split into a family $\varphi_{n,j}(x)$, $j\le n$, with
$\varphi[A^*]=\bigcup_{j\le n}\varphi_{n,j}[A]\times\{j\}$ for $|A|=n$. He does not
write it out. 4.3 and 4.4 below do.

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
  parameters. Otto 1997, p. 34, says that the $L^k_{\infty\omega}$ are not closed under
  FP, since fixed points may involve first-order parameters, and that their elimination
  may need extra variables (Example 1.31). The audit confirmed the failure by
  computation: $\sigma=\forall x\forall y\,[\mathrm{lfp}_{X,x}(x{=}y\vee\exists
  y(Xy\wedge Eyx))](x)$ has two variables and expresses connectivity; the 6-cycle and
  two disjoint triangles are $C^2$-equivalent, and $\sigma$ separates them
  (`checks/audit_T-07_param_and_varcount.py`, part B, log 0 failures). For least and
  inflationary fixed points the conclusion holds with a larger $k$ after the parameters
  are eliminated (4.3, Step 0). T-02 never uses the value of $k$.

## 3. Sources that state the inclusion without proof

| Source | Identifier | Where | What it gives | Read depth |
|---|---|---|---|---|
| Immerman, Lander 1990, *Describing graphs* | doi 10.1007/978-1-4612-4478-3_5 (resolved) | printed p. 8 | informal: if FO+LFP+counting gave all of P, each P property would be in some $C_k$ on graphs of size $n$, for all $n$ | page image of p. 8; conclusion in text layer. Copy now held: `sources/pdf/Immerman-Lander-1990-describing-graphs-canonization-author-copy-Immerman-page.pdf` |
| Dawar, Pago 2024, *A Logic for P: Are we nearly there yet?*, ACM SIGLOG News 11(2) 35–60 | doi 10.1145/3665453.3665459 (resolved) | §3, pp. 41–42, Thm 3.1 | for every FPC sentence there is $k$ with invariance under $\equiv_{C^k}$; attributed to Immerman and Lander; one-sentence reason (finitary $C^k$ formula per size $n$); defines FPC with number sort $\{0,\dots,n\}$, $\#x\varphi$, bounded number quantifiers, inflationary fixed points (p. 41) | text layer of §3 opening |
| Pakusa, PhD thesis, RWTH 2015 | no identifier resolved | §2.3, pp. 27–28 | "FPC $\le C^\omega_{\infty\omega}$, see for example" Otto 1997; defines FPC with number sort $\mathbb N$, $+,\cdot$, bounded quantifiers, mixed counting terms, fixed points bounded by closed numeric terms | text layer |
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

## 4. Definitions, the direct proof, and variants

**4.1 Comparison.** Otto 1997 and Grädel–Otto 1993 use the same logic (2.1, 2.2). It is
the definition both T-02 sources point to: Dawar, Richerby, Rossman refer to Otto 1997
for the details, and Dawar and Pago (2024, p. 41) name Grädel and Otto 1993 for the
rigorous definition and Otto 1997 for the full treatment. Other papers vary it:

| Feature | Otto 1997 / Grädel–Otto | Variants in use |
|---|---|---|
| number sort | $\{0,\dots,n\}$, order only | $\{0,\dots,n\}$ with $+,\cdot$ (DRR); $\mathbb N$ with $+,\cdot,0,1$ and bounded quantifiers (Pakusa, GGPP; Holm) |
| counting | $\#_x\varphi$, one element variable | over number variables, modulo $n+1$ (DRR); over mixed tuples with bounds (Pakusa) |
| fixed point | inflationary | least, for monotone operators (LFP+C; CFI); number components bounded by terms (Pakusa: closed numeric terms, possibly counting terms; Holm: terms that may have free variables) |

Otto (pp. 102–104) and Grädel–Otto (p. 4) say the variants are equivalent, with partial
proofs (Lemmas 4.7, 4.9). The lemma below translates some of the variants directly; 4.6
lists what it does not cover.

**4.2 Setting.** Call a two-sorted counting logic *admissible* if, for every finite
$\tau$-structure $A$ with $n=|A|\ge1$:
- (F1) formulas are evaluated in $A^\sharp=A\,\dot\cup\,(D_n;\dots)$, where $D_n\subseteq
  \mathbb N$ and the numeric relations, functions and constants on $D_n$ depend only
  on $n$;
- (F2) formulas are built from $\tau$-atoms and equalities on element variables, numeric
  atoms on number terms, atoms $R(\bar u,\bar\theta)$ of relation variables of mixed
  type, Boolean connectives, quantifiers over either sort (possibly bounded by a number
  term), and fixed points $[\mathrm{fp}_{R,\bar x\bar\mu}\,\chi](\bar u,\bar\theta)$ with
  $\mathrm{fp}\in\{\mathrm{ifp},\mathrm{lfp}\}$;
- (F3) number terms are number variables, numeric functions and constants, and counting
  terms over a tuple $\bar x'\bar\mu$ (possibly bounded, $|\bar x'|\ge0$) whose value is
  $g_n(N)$, where $N$ is the number of tuples in the counted range satisfying the body,
  the counted range is finite, and $g_n$ is fixed (identity, or $N\bmod(n+1)$);
- (F4) for each fixed-point operator of type $(r,s)$, the number components range over
  a finite set $E_n\subseteq\mathbb N^s$ that depends only on $n$ (for example
  $\{0,\dots,n\}^s$); lfp occurs only where the operator is monotone on every
  structure.

Admissible: FP+C of Otto 1997 and of Grädel–Otto 1993; IFP+C of Dawar, Richerby,
Rossman; FPC as defined by Dawar and Pago 2024; and each of these with lfp of monotone
operators in place of ifp. Immerman's counting quantifier $\exists^{\ge\nu}x\,\varphi$,
with $\nu$ a number variable (Grädel–Otto, p. 4; CFI), is read as $\nu\le\#_x\varphi$.
Not admissible: partial fixed points (4.5) and fixed points whose number bounds are
terms with structure-dependent values (Pakusa, GGPP, Holm; 4.6).

**4.3 Lemma** [derived; audited in the run-1 form for ifp and lfp; the run-2
corrections are not audited]. In an admissible logic, every formula $\varphi(\bar x)$
whose free variables are element variables is equivalent on finite structures to a
formula of $C^k_{\infty\omega}$, for some $k$, with the same free variables.

*Proof.*
*Step 0 (normal form).* Rename bound variables apart. Remove element parameters from
fixed points: if $\chi$ has free element variables $\bar z$ besides $\bar x$, use
$[\mathrm{fp}_{R',\bar z\bar x\bar\mu}\,\chi'](\bar z\bar u,\bar\theta)$, where $\chi'$
writes $R'(\bar z\,\cdot)$ for $R(\cdot)$. For ifp and lfp, by induction on $i$ the
$i$-th stage of $R'$ is $\bigcup_{\bar c}\{\bar c\}\times X^i_{\bar c}$, where
$X^i_{\bar c}$ is the $i$-th stage with parameters $\bar c$: the maps $Z\mapsto Z\cup
F(Z)$ and, for monotone $F$, $Z\mapsto F(Z)$ act slice by slice. Monotonicity is kept.
(This is the construction of Otto's Lemma 1.28, p. 33. It fails for pfp; see 4.5.)
Rewrite an atom or fixed-point application with a repeated element variable,
$R(\dots u_i\dots u_i\dots)$, as $\exists x_l\,(x_l=u_i\wedge R(\dots u_i\dots
x_l\dots))$ with $x_l$ fresh (Otto, p. 34). Number parameters are kept. Let $k\ge1$ be
the number of element variables now used, named $x_1,\dots,x_k$.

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
  $\mathrm{Cnt}^{=c}:=\mathrm{Cnt}_c\wedge\neg\mathrm{Cnt}_{c+1}$. For $r\ge1$,
  $\mathrm{Cnt}$ is that of T-02 3.1. T-02 states 3.1 for up to three variables; its
  proof is an induction on the length of the tuple, with
  $N=\sum_a n(a)=\sum_{j\ge1}|\{a:n(a)\ge j\}|$, and works for any length (confirmed by
  the audit). It adds no variable. For $r=0$ (counting number variables only, as in
  DRR) put $\mathrm{Cnt}_c[\,;\chi]:=\top,\ \chi,\ \bot$ for $c=0$, $c=1$, $c\ge2$.
- (d) Connectives commute. $\exists x_i\chi\mapsto\exists x_i\chi_{n,\bar j}$.
  $\exists\mu\,\chi\mapsto\bigvee_{l\in D_n}\chi_{n,\bar j[\mu\mapsto l]}$; a bound
  $\mu\le t$ adds the conjunct $\bigvee_{b\ge l}[t{=}b]$.
- (e) $R(\bar u,\bar\theta)$, $\bar u$ distinct: $\bigvee_{\bar m}\big(\bigwedge_i
  [\theta_i{=}m_i]\wedge\rho^\pi_{\bar m}\big)$, where $\pi$ is a permutation of
  $\{x_1,\dots,x_k\}$ with $\pi(\bar x_R)=\bar u$ and $\rho^\pi$ renames every variable,
  free and bound, by $\pi$ (Otto, proof of Lemma 1.29, p. 34).
- (f) $[\mathrm{fp}_{R,\bar x\bar\mu}\,\chi](\bar u,\bar\theta)$ with range $E_n$ as in
  (F4): put $\rho^0_{\bar m}:=\bot$; for $\bar m\in E_n$ put $\rho^{i+1}_{\bar
  m}:=\rho^i_{\bar m}\vee\chi_{n,\bar j[\bar\mu\mapsto\bar m]}[R\mapsto\rho^i]$ for ifp,
  and $\rho^{i+1}_{\bar m}:=\chi_{n,\bar j[\bar\mu\mapsto\bar m]}[R\mapsto\rho^i]$ for
  lfp; for $\bar m\notin E_n$ put $\rho^{i}_{\bar m}:=\bot$. Since $E_n$ depends only on
  $n$, each $\rho^i_{\bar m}$ is a formula. Put $F_{\bar m}:=\rho^{N}_{\bar m}$ with
  $N:=n^{|\bar x|}\cdot|E_n|$. Then treat the application as in (e) with $\rho:=F$.

Finally $\varphi^\ast:=\bigvee_{n\ge1}\big(\exists^{\ge n}x_1(x_1{=}x_1)\wedge
\neg\exists^{\ge n+1}x_1(x_1{=}x_1)\wedge\varphi_{n,\emptyset}\big)$.

*Variables.* Every clause uses only $x_1,\dots,x_k$: $\mathrm{Cnt}$ adds none, and
$\pi$ permutes them. All conjunctions and disjunctions are countable. So
$\varphi^\ast\in C^k_{\infty\omega}$.

*Correctness.* By induction on formulas. The claim is: for every $A$ with $|A|=n$, every
assignment $\beta$ to the element variables, all values $\bar j\in D_n$, every
interpretation $P$ of the free relation variables on $A$, and every family $\rho$ that
is correct for $P$ on this $A$ (that is, $A\models\rho_{R,\bar m}[\bar a]$ iff $(\bar
a,\bar m)\in P_R$, for all $\bar a,\bar m$), we have $A\models\varphi_{n,\bar
j,\rho}[\beta]$ iff $A^\sharp\models\varphi[\beta,\bar j,P]$, and $A\models[t{=}m][\beta]$
iff $t$ has value $m$. Cases:
- (a)–(d) follow from (F1)–(F3), T-02 3.1 for $r\ge1$, and the definition for $r=0$.
- (e): renaming every variable by a permutation $\pi$ gives $A\models\rho^\pi[\beta]$
  iff $A\models\rho[\beta\circ\pi]$, and the free variables of $\rho^\pi$ are among
  $\bar u$, so nothing is captured.
- (f): by induction on $i$, $\rho^i$ is correct for the $i$-th stage on $A$
  (inflationary for ifp, plain iteration for lfp); apply the hypothesis to $\chi$ with
  $\rho[R\mapsto\rho^i]$. The candidate set $A^{|\bar x|}\times E_n$ has $N$ elements.
  For ifp the stages increase, so stage $N$ is the fixed point. For lfp the operator $F$
  is monotone, so $F^i(\emptyset)\subseteq F^{i+1}(\emptyset)$ by induction; stage $N$
  is a fixed point, and $F^i(\emptyset)\subseteq P$ for every fixed point $P$; so stage
  $N$ is the least fixed point.
- The outer disjunction selects $n=|A|$. $\square$

**4.4 Direct proof of (I) for FP+C, written by the audit.** The following is taken from
`ledger/2026-12-07-T-07-auditor-1.md`, Point 5, with light editing. It covers FP+C as
in Otto (Defs 4.1–4.6) and Grädel–Otto (Def. 2.1), and the same syntax with lfp of
monotone operators. The audit wrote it independently of Lemma 4.3 and found that it
agrees with Lemma 4.3 restricted to these cases. It was checked by hand there.

Let $\varphi(\bar x)$ have only element variables free.

*Normal form.*
1. Rename bound variables apart.
2. Working outermost first, replace $[\mathrm{ifp}_{R,\bar x\bar\mu}\chi](\bar
   u,\bar\theta)$ by $[\mathrm{ifp}_{R',\bar z\bar x\bar\mu}\chi'](\bar z\bar
   u,\bar\theta)$. Here $\bar z$ are the free element variables of $\chi$ outside
   $\bar x$, and $\chi'$ writes $R'(\bar z\bar v,\bar\vartheta)$ for $R(\bar
   v,\bar\vartheta)$. By induction on $i$ the $i$-th stage of $R'$ is $\bigcup_{\bar
   c}\{\bar c\}\times X^i_{\bar c}$, because $Z\mapsto Z\cup F(Z)$ acts slice by slice.
   The same holds for monotone iteration.
3. Replace an atom or application with a repeated element variable $u$ by
   $\exists x'(x'{=}u\wedge\dots x'\dots)$ with $x'$ fresh.
4. Let $x_1,\dots,x_k$ ($k\ge1$) be the element variables now used.

*Translation.* Fix $n\ge1$ and number values $\bar j\in\{0,\dots,n\}$. A free relation
variable $R$ of type $(r,s)$ with bound tuple $\bar x_R$ receives a family
$\rho_R=(\rho_{R,\bar m})_{\bar m\in\{0,\dots,n\}^s}$ of $C^k$ formulas, each with free
variables among $\bar x_R$. Define $\varphi^n_{\bar j,\rho}$, and $[t{=}m]$ for $m\le
n$:
- Number terms. $[\nu{=}m]$ is $\top$ iff $j_\nu=m$. For the constants of Grädel–Otto,
  $[0{=}m]$ is $\top$ iff $m=0$, and $[e{=}m]$ is $\top$ iff $m=n$.
  $[\#_y\psi{=}m]:=\exists^{=m}y\,\psi^n_{\bar j,\rho}$, with
  $\exists^{=0}y:=\neg\exists^{\ge1}y$.
- Atoms. $\tau$-atoms and $x_i=x_l$ stay. $t_1\le t_2$ and $t_1=t_2$ become
  $\bigvee_{(a,b)}[t_1{=}a]\wedge[t_2{=}b]$, over the pairs $a\le b$ (resp. $a=b$) in
  $\{0,\dots,n\}$.
- Connectives and quantifiers. $\neg,\wedge,\vee$ commute. $\exists y\,\psi\mapsto
  \exists^{\ge1}y\,\psi^n$. $\exists\nu\,\psi\mapsto\bigvee_{l\le n}\psi^n_{\bar
  j[\nu\mapsto l],\rho}$.
- $R(\bar u,\bar\theta)$ with $\bar u$ distinct becomes $\bigvee_{\bar m}\bigwedge_i
  [\theta_i{=}m_i]\wedge\pi(\rho_{R,\bar m})$. Here $\pi$ is a permutation of
  $\{x_1,\dots,x_k\}$ with $\pi(\bar x_R)=\bar u$, applied to every variable, free and
  bound.
- $[\mathrm{ifp}_{R,\bar x\bar\mu}\chi](\bar u,\bar\theta)$: $\sigma^0_{\bar m}:=\bot$
  and $\sigma^{i+1}_{\bar m}:=\sigma^i_{\bar m}\vee\chi^n_{\bar j[\bar\mu\mapsto\bar
  m],\rho[R\mapsto\sigma^i]}$; $N:=n^{|\bar x|}(n+1)^{|\bar\mu|}$; treat the
  application as an $R$-atom with $\rho_R:=\sigma^N$. For lfp, drop
  "$\sigma^i_{\bar m}\vee$".
- $\varphi^\ast:=\bigvee_{n\ge1}\big(\exists^{\ge n}x_1\,x_1{=}x_1\wedge\neg\exists^{\ge
  n+1}x_1\,x_1{=}x_1\wedge\varphi^n_{\emptyset,\emptyset}\big)$.

*Variables.* No clause introduces a variable, and $\pi$ permutes $x_1,\dots,x_k$. Each
$\varphi^n$ is a finite $C^k$ formula: finitely many values and $N$ stages. So
$\varphi^\ast\in C^k_{\infty\omega}$, a countable disjunction.

*Correctness.* By induction on formulas. Take $A$ with $|A|=n$, an assignment $\beta$,
values $\bar j$, relations $P$, and families $\rho$ with $A\models\rho_{R,\bar m}[\bar
a]\iff(\bar a,\bar m)\in P_R$. The claims are $A\models\varphi^n_{\bar
j,\rho}[\beta]\iff A^*\models\varphi[\beta,\bar j,P]$ and $A\models[t{=}m][\beta]\iff
t^{A^*}=m$. Atoms, connectives and quantifiers are immediate; counting values are $\le
n$. $R$-atoms: $A\models\pi(\psi)[\beta]\iff A\models\psi[\beta\circ\pi]$, and the free
variables of $\rho_{R,\bar m}$ lie in $\bar x_R$. ifp: $\sigma^i$ defines the $i$-th
stage, by the hypothesis applied to $\chi$ with $\rho[R\mapsto\sigma^i]$; the stages
increase inside a set of $N$ tuples, so stage $N$ is the fixed point. lfp: monotonicity
makes the chain increase, and every stage lies inside every fixed point. The outer
disjunction selects $n=|A|$. $\square$

For DRR's IFP+C the audit adds two clauses: arithmetic atoms become finite disjunctions,
as for $\le$; and $[\#_\nu\psi{=}m]:=\bigvee_{L}\big(\bigwedge_{l\in L}\psi_{\bar
j[\nu\mapsto l]}\wedge\bigwedge_{l\notin L}\neg\psi_{\bar j[\nu\mapsto l]}\big)$, over
the sets $L\subseteq\{0,\dots,n\}$ with $|L|\bmod(n+1)=m$.

**4.5 Partial fixed points: a counterexample** (from the audit, defect 1). The run-1
Lemma 4.3 also claimed the pfp case. That claim is false, because parameter elimination
fails for partial fixed points. The slices of the combined operator follow the
parametrized sequences, but the combined sequence becomes stationary only when every
slice does; one oscillating slice makes the combined partial fixed point empty on every
slice.
- Example (audit, script part A1). $\varphi(X,x,z)=(Ezz\wedge\neg Xx)\vee(\neg
  Ezz\wedge x{=}x)$ on $(\{0,1\},E=\{(0,0)\})$. For $z=0$ the stages oscillate between
  $\emptyset$ and $\{0,1\}$, so the partial fixed point is $\emptyset$. For $z=1$ the
  stages are $\emptyset,\{0,1\},\{0,1\},\dots$, so it is $\{0,1\}$. The combined
  operator never becomes stationary, so both of its slices are $\emptyset$. The slice
  $z=1$ is wrong.
- Random test (part A2): 2000 operator families; slice mismatches 0 for ifp, 0 for
  monotone lfp, 550 for pfp. Log: `checks/audit_T-07_param_and_varcount.log`, 0
  failures.

*Otto's Lemma 1.28, a reading to be confirmed.* The audit reads Otto's Lemma 1.28
(p. 33) as making the same claim. The lemma states that any PFP formula, and any FP
formula, is equivalent to one whose fixed-point operators have no first-order
parameters. Its sketch uses the slice construction above and asserts, "easily seen",
that the parametrized fixed point equals the slice of the combined one. On this reading
the sketched identity fails for PFP by the example above. I read the sketch on p. 33 in
the text layer (run 1); it is worded as stated here. Two things are not determined here: whether
the statement of Lemma 1.28 (existence of some parameter-free equivalent) fails for
PFP, or only the sketched construction; and whether the book repairs this elsewhere.
This should be confirmed by a second reader before it is cited as a defect of the book.
It does not touch FP+C: there the construction is correct (4.3, Step 0), and Thm 4.18 is
written out for FP+C.

**4.6 What Lemma 4.3 does not cover.**
- Partial fixed points (4.5). T-02 does not need PFP+C.
- Fixed points whose number components are bounded by terms with structure-dependent
  values: Pakusa 2015 and GGPP (bounds are closed numeric terms, which may be counting
  terms) and Holm 2010 (bound terms may have free variables, which become tuple
  components after Step 0). In (f), "$\bot$ outside the range" is then not a formula.
  The audit suggests a repair: conjoin $[\bar m\le\bar t]_{n,\bar j}$ in $\rho^{i+1}_{\bar
  m}$ and let $\bar m$ range over a finite superset bounded in $n$ and $\bar j$. It is
  not carried out here. Counting terms and quantifiers with such bounds are covered by
  (c) and (d).
- One-sorted (untyped) formalizations, as in Otto's Remark 4.3, and simultaneous fixed
  points. Both reduce by routine steps that are not written out.
- The definitions in Libkin (ABD's pointer for LFP+C), Ebbinghaus–Flum, Immerman 1999
  and Grohe 2017, which were not opened. Whether their lfp is applied only to monotone
  operators is not checked.

**4.7 Consequence for T-02.** For the definition of Otto 1997 and Grädel–Otto 1993, (I)
is sourced (2.1) and proved directly (4.4, written by the audit). For DRR's IFP+C,
Dawar–Pago's FPC and the lfp variants of 4.2, (I) follows from Lemma 4.3 and from 4.4
with the DRR clauses.

## 5. Search record and what was not opened

Searched under: "Grädel Otto inductive definability with counting on finite
structures"; "Otto bounded variable logics and counting"; "Grohe descriptive
complexity canonisation definable graph structure theory draft"; "fixed-point logic
with counting $C^\omega_{\infty\omega}$ proof translation number variables counting
quantifiers"; "Martin Otto publications expressive power of fixed-point logic with
counting"; "Immerman Lander describing graphs"; "Grädel finite model theory and
descriptive complexity chapter". Local holdings were searched in the text layer for
"C^ω", "FPC", "IFP+C", "translat", "unwind", "Otto".

Not opened (none is needed for T-02; listed for the owner):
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
  the proofs marked "sketch" in the book (Remark 4.3, Lemmas 2.29, 3.17, 3.19). Not
  needed for the direct proof (4.4).
- The run-2 changes to Lemma 4.3 (the restriction, the case $r=0$, the per-structure
  correctness hypothesis, the stage bound $N$) have not been audited.
- The reading of Otto's Lemma 1.28 in 4.5 is the audit's and mine; it is to be
  confirmed.
- Empty structures. Otto (p. 15) does not exclude the empty structure, and Grädel–Otto
  take $n\in\omega$. Lemma 4.3 and 4.4 assume $|A|\ge1$. This is harmless for T-02,
  since U uses only the nonempty systems $S_\pm$.
- Otto's Example 1.31 (p. 34): its last sentence seems to need $\forall x\forall
  y(\varphi(x,y)\to Exy)$ for transitivity. The variable-count failure in 2.3 is now
  shown directly by the audit's computation, so the example is not relied on.
- The identifiers of Dawar–Richerby–Rossman, of the two theses, and of the lecture notes
  were not resolved.

## 7. The sentence Proposition U may now carry

The sentence allowed by the audit (`ledger/2026-12-07-T-07-auditor-1.md`, Point 6):

> Let FPC be fixed-point logic with counting as defined by Grädel and Otto (CSL 1992,
> Def. 2.1) and Otto (*Bounded Variable Logics and Counting*, 1997, Defs 4.1–4.6). No FPC
> sentence decides solvability on $K_{\le1}$, and no FPC formula $\chi(x)$ defines the
> solution on $K_{=1}$. This follows from the $C^\omega_{\infty\omega}$ forms of U(a) and
> U(b), because every FPC formula whose free variables are element variables is
> equivalent on finite structures to a formula of $C^\omega_{\infty\omega}$ (Otto 1997,
> Cor. 4.20, p. 108; proved directly in T-07, Lemma 4.3, ifp and lfp case). The same
> holds for every variant with inflationary fixed points, or least fixed points of
> monotone operators, whose number ranges depend only on the size of the structure, for
> instance IFP+C as in Dawar, Richerby, Rossman. Like the $C^\omega_{\infty\omega}$
> form, the statement rests on T-02 6.1 (derived) and on Gurevich–Shelah Thm 3.1
> (sourced; proof unchecked).

**Status** (as ruled by the audit; the chair records it): proved, conditional on T-02
6.1. This is exactly the status of the $C^\omega_{\infty\omega}$ form. Item 3.4 is no
longer a condition: it is sourced (Otto 1997, Cor. 4.20, read depth as in 2.1) and
proved directly (4.4, and Lemma 4.3 in its ifp and lfp case).

## 8. Changes after the audit

Run 2 answers the defects of `ledger/2026-12-07-T-07-auditor-1.md`.
1. *Major: pfp parameter elimination false.* Lemma 4.3 is restricted to ifp and lfp
   ((F2), Step 0, (f)); the global $\mathrm{Stab}_i$ is removed. The counterexample is
   recorded in 4.5. The audit's reading that Otto's Lemma 1.28 makes the same claim is
   recorded in 4.5 as a reading to be confirmed. The Lemma 1.28 citation in Step 0 now
   says it is valid for ifp and lfp only.
2. *Bounds depending on the structure.* (F4) now requires number ranges $E_n$ that
   depend only on $n$; (f) uses $E_n$ and the finite stage bound $N$. Pakusa, GGPP and
   Holm are listed as not covered (4.6), with the audit's suggested repair, not carried
   out.
3. *Counting with $r=0$; correctness hypothesis.* (c) now defines $\mathrm{Cnt}_c[\,;\chi]$
   for $r=0$. The correctness claim is stated per structure $A$ and per interpretation
   $P$ of the free relation variables.
4. *"Statement and proof read in the full text".* The heading and text of 2.1 now say
   that the proof is a two-line corollary resting on a chain; the list names Cor. 3.8
   (one sentence), Lemmas 4.7 and 4.15 (informal), the hidden step in Lemma 4.15, and
   the PFP case of Lemma 3.17.
5. *Sentence of §7.* Replaced by the sentence the audit allows, with its status.
6. *"Covers them all".* Removed from the summary and 4.1. 4.6 lists what is not
   covered, including the unopened definitions, one-sorted formalizations and
   simultaneous fixed points.
7. *Empty structures.* §6 corrected: Otto does not exclude the empty structure; the
   lemma assumes $|A|\ge1$; harmless for T-02.

Also: the audit's direct proof is taken into the note as 4.4, with attribution; 2.3
cites the audit's computation for the CFI variable count.
