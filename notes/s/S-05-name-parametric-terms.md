# S-05. Name-parametric terms

Builder note, 7 Dec 2026; revised the same day after the first audit
(`ledger/2026-12-07-S-05-auditor-1.md`; changes listed in Section 6), and again after
the second audit (`ledger/2026-12-07-S-05-auditor-2.md`, pass; changes listed in
Section 7, not audited). Status of everything argued here: **derived** until the
chair rules. Inside the note, "complete proof written" means that a complete proof is
written below; it is not a protocol status (wording changed after the second audit,
M6).
Source statements carry their read depth. Check script:
`checks/S05_partial_injection_check.py` with its log.

## 0. Summary

- A first-order calculus $\mathcal N$ with a type of names $\alpha$ (equality only),
  finite sets, products, booleans, numbers, a cardinality primitive and a while
  loop, with a cost model and an explicit polynomial clock (Section 2).
- Sources (Section 1): BMT 1996 read in the sections that matter (author preprint
  from T. Milo's page, URL recorded); BKLT 2013 read in full; BNTW 1995 read in part
  by me and in full by a delegated reader. What each proves about name-independent
  terms is stated there.
- The free theorem holds for **partial injections** of names, and partial injections
  are the largest class of relations that the equality test and the cardinality
  primitive preserve (Section 3). It needs hypothesis (H) of 2.3: names are atoms,
  distinct from numbers, booleans, the unit value, pairs and sets. A complete proof is
  written for the sketch, under (H), by a logical relation; the second audit confirmed
  every step.
  Corollary: every term from CNF formulas to assignments is natural, and none is a
  selector, at any cost (E6 as a free theorem).
- On Q8 (Section 4): $\mathcal N$ has types of bounded depth, so its programs compile
  to CPT(Card) programs that activate sets of bounded rank. By Dawar, Richerby,
  Rossman 2008 (Thm 17, Cor 41) such programs miss a query that CPT defines. So
  $\mathcal N$-PTIME is strictly inside CPT(Card). This is derived and **conditional
  on the three compilation steps G1 to G3**, which are asserted, not written out.
  With an inductive type of hereditarily finite sets over $\alpha$ the calculus $\mathcal N^{\mathrm{hf}}$ matches CPT(Card) (derived sketch, gaps named),
  and the free theorem survives. The typed view adds no answer to whether CPT(Card)
  is all of P.

## 1. The three sources

### 1.1 Beeri, Milo, Ta-Shma 1996

- **Identifier.** doi 10.1145/237661.237689, resolved at Crossref on 7 Dec 2026:
  "On genericity and parametricity (extended abstract)", first author Beeri, 1996,
  PODS '96, pages 104 to 116. Matches the citation.
- **Copy read.** A 13-page PostScript file titled "On Genericity and Parametricity,
  Extended Abstract", authors Beeri (Hebrew University), Milo (Tel-Aviv University),
  Ta-Shma (Hebrew University), produced by dvips on 1 March 1996 (a pre-proceedings
  version; 13 pages, as the proceedings pages 104 to 116). **Origin (recorded after
  the first audit, D8):** T. Milo's publication page at Tel Aviv University,
  `https://www.cs.tau.ac.il/~milo/publications.php`, links
  `https://www.cs.tau.ac.il/~milo/projects/query_languages/papers/pods96.ps`. I
  fetched both on 7 Dec 2026 (HTTP 200, application/postscript, 238650 bytes). The
  fetched file is byte-identical to the PostScript the helper search had downloaded
  (sha256 prefix b15b0153 for both); the helper converted that file to PDF with
  Ghostscript, saved as
  `sources/pdf/Beeri-Milo-TaShma-1996-genericity-parametricity.pdf`
  (sha256 cd9ba87e...). **Version read: this author preprint**; page numbers below
  are its pages 1 to 13, not the proceedings pages. The ACM page answered a scripted
  request with a bot challenge and was not retried. **Published text (recorded after
  the second audit).** The owner's copy
  `sources/pdf/Beeri-Milo-TaShma-1996-genericity-parametricity-PODS96-published-ACM.pdf`
  (13 pages, ACM notice, printed pages 104 to 116) was compared with the preprint by
  the second audit: OCR word by word and the numbered statements page by page, p. 10
  by eye. Page breaks coincide; the only real differences are the ACM permission block
  and the page numbers. So preprint page $k$ is proceedings page $103+k$. The auditor
  checked every statement of this subsection in the published text. The comparison is
  the auditor's; I did not repeat it.
- **Read depth: sections.** Read from page images: pp. 2 to 5 (Section 2:
  Definitions 2.1, 2.3 to 2.5, 2.7, 2.9, Propositions 2.8, 2.10, 2.11, 2.13,
  Lemma 2.12), p. 7 (Theorem 3.9, start of Section 4), pp. 8 to 12 (Section 4 in
  full: Definitions 4.1 to 4.3, Theorem 4.4, Corollary 4.5, Section 4.2,
  Section 4.3 with Proposition 4.16, start of 4.4), p. 13 (Section 5). Page 1 read
  only through a text extraction; page 6 (Section 3.1) not read.

Statements that bear on this issue:

1. **Mappings** (Section 2.2, p. 3). Genericity is generalized from injective
   functions on base domains to arbitrary binary relations ("mappings"), not
   required to be total, surjective or functional. **Definition 2.5**: two
   extensions of a mapping $K$ to set types; the *rel* extension relates $R_1$ to
   $R_2$ iff every element of each is related to some element of the other, which is
   the Egli–Milner lifting of Section 3.2 below; the *strong* extension adds a
   maximality condition. **Proposition 2.8(iv)** (p. 4): extension commutes with
   taking inverses.
2. **Genericity** (Definition 2.9, p. 4): a query is $x$-generic for a class
   $\mathcal H$ of mappings if it is invariant under all extensions $H^x$,
   $H\in\mathcal H$. **Proposition 2.11** (p. 4): a query defined at all types is
   $x$-generic for all functional mappings iff for all mappings.
3. **Equality** (p. 5): only injective mappings preserve equality. Page 9: functions
   that use equality are not parametric in the plain sense. List difference "can be
   given the type $\forall X^=.\langle X^=\rangle\times\langle X^=\rangle\to\langle X^=\rangle$,
   where $X^=$ now ranges only over types with $=$". The parametricity theorem "can be
   adapted to deal with such functions, by restricting attention to mappings that
   preserve $=$, i.e., are injective", with the mapping variable $\mathcal X^=$ ranging
   over such mappings. So the type variable ranges over types with equality, and the
   mapping variable over injective mappings (corrected after the second audit, M2;
   p. 9 reread by me in the page image). This adaptation is stated, not proved.
4. **Theorem 4.4, Parametricity** (pp. 8 to 9, citing Reynolds and Wadler): an
   expression $f$ of a closed type $T$ in the second-order $\lambda$-calculus is
   related to itself by the mapping that $T$ determines. **Corollary 4.5**: list
   functions with polymorphic type are rel-fully generic.
5. **Sets** (Section 4.2, pp. 9 to 11). Sets cannot be represented in the
   $\lambda$-calculus, so parametricity is transferred from lists to sets through the
   map $\mathit{toset}$ (Lemma 4.6). **Theorem 4.13** and **Corollary 4.15**: for
   types of a restricted shape (L-to-S types, Definitions 4.8, 4.10, 4.12), a set
   value with an analogous list value is related to itself. Lemmas 4.9 and 4.11 have
   proof sketches only. The paper says the technique breaks down for types with
   complex combinations of bulk and function constructors (p. 10).
6. **Genericity against parametricity** (Section 4.3, pp. 11 to 12). Incomparable:
   **Proposition 4.16**, nest parity is fully generic but not parametric for any
   type $\forall X.\{^nX\}^n\to\mathsf{bool}$. Cardinality is generic only for the
   identity mapping, but by parametricity it is invariant under all mappings that
   are injective on its argument and the identity on its integer result (pp. 11
   to 12).
7. **Section 5** (p. 13): L-to-S types capture the nested relational algebra; its
   core constructs are fully generic; with equality the full algebra is generic for
   injective mappings.

What it proves about terms that cannot depend on names: invariance of polymorphic
list functions under all relations (from Reynolds and Wadler), and, by transfer, of
set queries of L-to-S types; with equality, invariance under injective mappings,
stated as an adaptation. It treats no iteration over sets and no cost.

### 1.2 Bojańczyk, Klin, Lasota, Toruńczyk 2013, "Turing machines with atoms"

- **Identifier.** doi 10.1109/LICS.2013.24, resolved at Crossref: "Turing Machines
  with Atoms", first author Bojańczyk, LICS 2013, pages 183 to 192.
- **Copy read.** Author copy from B. Klin's Oxford page, 10 pages, saved as
  `sources/pdf/Bojanczyk-Klin-Lasota-Torunczyk-2013-Turing-machines-with-atoms-LICS-authorcopy-Klin-Oxford.pdf`
  (sha256 1086f38d...). Pages below are pages of this copy; that copy page $k$ is
  published page $182+k$ was not checked.
- **Read depth: full text**, read through a text extraction. Some formulas and
  figures were garbled; the statements below were readable.

Statements that bear on this issue:

1. **Sets with atoms** (Section II, pp. 2 to 3). Atoms: a countably infinite set
   $\mathbb A$ with equality only; atom automorphisms are all permutations. A set
   $S\subseteq\mathbb A$ *supports* $X$ if every permutation that fixes $S$
   pointwise fixes $X$. *Legal* sets have finite support hereditarily. *Equivariant*:
   supported by $\emptyset$. *Orbit-finite*: finitely many $S$-orbits for a
   supporting $S$ (Fact II.1: independent of $S$).
2. **Equivariant functions** (p. 3, after the definitions). The only equivariant map
   $\mathbb A\to\mathbb A$ is the identity. There is no equivariant function from
   two-element sets of atoms to atoms. The relation $\{(\{a,b\},a)\}$ is equivariant.
   This is the no-selector fact of E6 in nominal form: $x\oplus y$ asks to pick one
   of two names.
3. **Machines** (p. 3). A Turing machine with atoms is the classical definition with
   finite sets replaced by legal orbit-finite sets; deterministic means the
   transition relation is a partial function. P and NP with atoms count steps as
   usual.
4. **Theorem III.1** (p. 5). With equality atoms some language is in NP with atoms
   but not deterministically semi-decidable; so P $\ne$ NP with atoms. The witness
   language $L$ (p. 5) is built from triangles of ordered pairs of atoms; the paper
   remarks that it is a variant of the Cai–Fürer–Immerman construction.
5. **Theorem III.2** (p. 6): every deterministic machine is simulated by an
   orbit-finite algebra; **Theorem III.3** (p. 6): no orbit-finite algebra
   recognizes $L$. **Lemma III.5** (p. 7): a term of the algebra on an $n$-torus
   ignores all but $k$ triangles, $k$ depending only on the algebra. Its proof uses
   equation (5) (p. 7): if $S$ supports all operations of the algebra and the value
   $t[\mathrm{val}]$, then $t[\pi(\mathrm{val})]=t[\mathrm{val}]$ for every
   $S$-automorphism $\pi$ (wording corrected after the second audit, T2; p. 7 reread
   by me in a text extraction). This
   is equivariance of terms, proved by induction on the term. The bound is
   $k=m^2$ with $m=2(k_1+k_2)$, where $k_1$ is the size of the least support of all
   (finitely many) operations of the algebra and $k_2$ the maximal size of a least
   support of an element of its universe (p. 7; corrected after the audit, D6).
   Since the universe is orbit-finite, $k_2$ is finite: **every value has bounded
   support**.
6. **Theorem IV.1 and IV.2** (p. 8). For an orbit-finite alphabet, recognizability by
   a nondeterministic machine with atoms equals recognizability of the encoded
   language by a classical machine, and equals recognizability by a program of the
   functional language N$\lambda$ (Bojańczyk, Braud, Klin, Lasota, POPL 2012) and by
   while programs with atoms (Bojańczyk, Toruńczyk, FSTTCS 2012). These are
   statements about computability, not about time.
7. **Propositions V.1 and V.2** (pp. 8 to 9). A deterministic machine with a
   fresh-atom oracle (V.1), or with a choice oracle called at most $n$ times in every
   run (V.2), is simulated by a deterministic machine without the oracle that
   accepts the same words, has the same supports, and uses the same time and space up
   to a constant factor. **Corollary V.3** (p. 9): for an orbit-finite index set $I$
   and a family $\{M_i\}_{i\in I}$ of deterministic machines over a common input
   alphabet, the union $\bigcup_{i\in I}L(M_i)$ is recognized by a deterministic
   machine. Corollary V.3 says nothing about time or space (corrected after the
   audit, D3).
8. **Theorems VI.1, VI.3** (p. 9): each alphabet is standard (determinization works)
   or nonstandard. **Theorem VII.1** (p. 10): with ordered atoms $(\mathbb Q,\le)$
   determinization works and P = NP has its classical answer. **Theorem VII.2**
   (p. 10): with bit-vector atoms (addition and zero test only) P $\ne$ NP, by
   testing linear dependence.

What it already proves about terms that cannot depend on names: equivariance of terms
over equivariant operations (eq. (5)); the absence of equivariant selectors (item 2);
a CFI-type lower bound for every model whose values have **bounded support**
(Lemma III.5). It does not treat values of unbounded support, such as arbitrary finite
sets of atoms, and it gives no time bounds for N$\lambda$. The input of a machine is a
word, so the letters of the input are ordered; only the atoms inside a letter are not.

### 1.3 Buneman, Naqvi, Tannen, Wong 1995

- **Identifier.** doi 10.1016/0304-3975(95)00024-Q, resolved at Crossref:
  "Principles of programming with complex objects and collection types", first
  author Buneman, Theoretical Computer Science 149(1), 1995, pages 3 to 48.
- **Copy read.** Author preprint dated January 95, 46 pages, scanned without a text
  layer, from L. Wong's NUS page; its first page says the invited paper appears in
  TCS 149(1). Saved as
  `sources/pdf/Buneman-Naqvi-Tannen-Wong-1995-complex-objects-collection-types-preprint-Jan95-Wong-NUS.pdf`
  (sha256 469460c4...). Pages below are pages of the preprint; the journal pagination
  was not compared.
- **Read depth.** All 46 pages were read from page images by a delegated reader, who
  reported statements with pages. I read myself, in the page images: pp. 1, 2, 20,
  25, 32, 33 (Theorem 4.4, Theorem 5.1 with its setting, Section 6.2 and
  Theorem 6.1 with the remarks after it), and in the second run pp. 18 (Section 4.2,
  Theorem 4.2 and its proof), 36 (Section 7.2) and 39 (references [36] to [52]). The
  other items below are from the delegated reading and are marked (d).

Statements that bear on this issue:

1. **Core calculus** (Section 3.1, pp. 10 to 12) (d). Types
   $\tau::=b\mid\mathit{unit}\mid\tau\times\tau\mid\{\tau\}$; terms: variables,
   pairs, projections, singleton, and the big union
   $\bigcup\{T\mid x\in S\}=\mathrm{ext}(\lambda x.T)(S)$. Variables range over
   complex objects only. Extensions: empty set and union (Section 4.1, p. 17);
   equality at every type (p. 18); conditional (Section 4.4, p. 23). Base types are
   examples such as integers or strings (p. 10) and the only primitive added on them
   in the pages read is equality. *Corrected after the audit (D7):* the earlier
   sentence "no order appears anywhere" is withdrawn. The proof of Theorem 4.2
   (p. 18, read by me) defines an ordering $\preceq^\sigma$ on complex objects, the
   identity at base types, as a device to show monotonicity; it is not a primitive
   of the language. Whether an order primitive appears on pages I did not open was
   not checked.
2. **Structural recursion** (Sections 2.2, 2.3, pp. 6 to 9) (d). On sets, the insert
   and union forms of structural recursion are well defined only if the step
   functions satisfy commutativity and idempotence conditions (table, p. 8). Whether
   a program phrase satisfies them is undecidable, indeed not recursively
   axiomatizable (p. 9). The paper therefore restricts to $\mathrm{ext}$, which is
   always well defined.
3. **Theorem 4.4** (p. 20, read). If the primitives run in polynomial time, every
   function definable in $\mathcal R(=,\Sigma)$ runs in polynomial time, for any
   reasonable measure of object size.
4. **Transitive closure and parity** (pp. 24 to 25, both read by me in the page
   images after the second audit). Not definable in $\mathcal R(=,\mathrm{cond})$
   (p. 24). Both are expressible in A&B with powerset (p. 24). For both, p. 24 says
   only that these powerset expressions "suggest exponential time algorithms (obvious
   implementations are even exponential space)". The lower bound is for transitive
   closure only: Suciu and Paredaens ([54]) show that under the usual eager evaluation
   any A&B expression for transitive closure must build an intermediate result of
   exponential size (p. 25). No such statement is made there for parity (corrected
   after the second audit, M1).
5. **Theorem 5.1** (p. 25, read). Cardinality is not *polymorphically* definable in
   A&B($\mathbb N$), the language with powerset and an arbitrary arithmetic
   signature on a base type of numbers. "Polymorphically" means one closed
   expression of type $\{\alpha\}\to\mathbb N$ that counts at every instance of the
   type variable $\alpha$.
6. **Section 6.2 and Theorem 6.1, Naturality** (pp. 32 to 33, read). Type
   expressions with type variables are functors $SET^n\to SET$, and their action on
   morphisms is defined inside the language $\mathcal M$ (p. 32). For a polymorphic
   expression $f:\theta_1\to\theta_2$ of A&B **without eq**, and morphisms
   $g_i:\sigma_i\to\tau_i$ of the language (corrected after the audit, D5: not
   arbitrary functions), the equation $f[\vec\tau/\vec\alpha]\circ\theta_1(\vec g)=
   \theta_2(\vec g)\circ f[\vec\sigma/\vec\alpha]$ "is true, and is in fact provable"
   from the equational theory of appendix A with naturality axioms for emptyset,
   union, cond and powerset (p. 33). After the theorem (p. 33): if the meanings of the
   $g_i$ are **injective** functions, the theorem holds semantically for all of A&B,
   equality included; with bijections, every A&B query is generic. These remarks are
   stated without proof.

What it already proves about terms that cannot depend on names: naturality under the
morphisms of the language for the equality-free fragment (Thm 6.1), and, stated
without proof, semantic naturality under injective functions with equality.
Polynomial time for the nested relational algebra (Thm 4.4). It shows two design
constraints for a calculus over abstract finite sets: a fold over sets cannot be
offered with a typing guarantee (item 2), and counting is not polymorphically
definable (item 5), so it must be a primitive. *Withdrawn after the audit (D7):* the
earlier remark that the word "parametricity" does not occur; the scan has no text
layer and this cannot be checked. "Parametric" occurs on p. 25 (read).

The statements marked (d) were confirmed by the auditor in page images (audit,
Evidence 2), not by me; I keep the mark.

### 1.4 Other sources used

- **Dawar, Richerby, Rossman 2008**, doi 10.1016/j.apal.2007.11.011 (resolved:
  "Choiceless polynomial time, counting and the Cai–Fürer–Immerman graphs", first
  author Dawar, APAL 2008). Copy: `sources/pdf/Dawar-Richerby-Rossman-2008-CPT-CFI-authorcopy.pdf`
  (preprint of 13 Aug 2007). **Read:** abstract, Section 1, Section 4 (definition of
  CPT(Card)), and the statements of Theorem 17, Theorem 22, Theorem 40,
  Corollary 41 and Section 9, from a text extraction. Proofs not read. Pages of the
  copy: Section 4 pp. 7 to 12, Theorem 17 p. 18, Theorem 22 p. 21, Theorem 40 and
  Corollary 41 p. 31.
- **Blass, Gurevich, Shelah 1999**, "Choiceless polynomial time", doi
  10.1016/S0168-0072(99)00005-6 (resolved at Crossref). **Not read.** Its definition
  of CPT and its polynomial simulation theorem are used here only as restated in
  Dawar, Richerby, Rossman 2008, Section 4.
- **Wadler 1989**, "Theorems for free!", doi 10.1145/99370.99404 (resolved). Not
  read; the logical-relation method below is written out in full and does not rely
  on it.
- The literature search of Section 4.6.

## 2. The calculus $\mathcal N$

### 2.1 Types

$$\sigma,\tau\;::=\;\alpha\mid\mathsf{unit}\mid\mathsf{bool}\mid\mathsf{nat}\mid
\sigma\times\tau\mid\{\tau\}$$

$\alpha$ is the one type variable, the type of names. $\{\tau\}$ is the type of finite
sets of elements of type $\tau$. There are no function types and no name constants.
Sums $\sigma+\tau$ are encoded as $\{\sigma\}\times\{\tau\}$ with exactly one
nonempty component; nothing below needs them as primitives.

Formulas: $\mathsf{Lit}=\alpha\times\mathsf{bool}$ (the pair $(x,\mathsf{tt})$ is the
literal $x$, $(x,\mathsf{ff})$ is $\neg x$), $\mathsf{Cnf}=\{\{\mathsf{Lit}\}\}$,
assignments $\mathsf{Asg}=\{\alpha\}$ (the names set true). Structures of a relational
signature with arities $r_1,\dots,r_k$:
$\mathsf{Str}=\{\alpha\}\times\{\alpha^{r_1}\}\times\dots\times\{\alpha^{r_k}\}$.

### 2.2 Terms and typing

$$\begin{aligned}
t\;::=\;& x\mid ()\mid \mathsf{tt}\mid\mathsf{ff}\mid \mathsf{if}\ t\ \mathsf{then}\ t\ \mathsf{else}\ t
\mid (t,t)\mid \pi_1 t\mid \pi_2 t\\
&\mid \emptyset_\tau\mid \{t\}\mid t\cup t\mid \textstyle\bigcup\{t\mid x\in t\}
\mid \mathsf{case}\ t\ \mathsf{of}\ \{x\}\Rightarrow t\ \mathsf{else}\ t\\
&\mid \mathsf{eq}_\tau(t,t)\mid \mathsf{card}(t)\mid 0\mid \mathsf{succ}\,t\mid t+t\mid t\le t
\mid \mathsf{iter}\ x:=t\ \mathsf{while}\ t\ \mathsf{do}\ t
\end{aligned}$$

Typing rules, $\Gamma$ a finite map from variables to types:

- $\Gamma\vdash x:\Gamma(x)$; $\Gamma\vdash():\mathsf{unit}$; $\Gamma\vdash\mathsf{tt},\mathsf{ff}:\mathsf{bool}$;
  $\Gamma\vdash 0:\mathsf{nat}$.
- If $\Gamma\vdash b:\mathsf{bool}$ and $\Gamma\vdash t_1,t_2:\tau$ then
  $\Gamma\vdash\mathsf{if}\ b\ \mathsf{then}\ t_1\ \mathsf{else}\ t_2:\tau$.
- Pairs and projections as usual.
- $\Gamma\vdash\emptyset_\tau:\{\tau\}$. If $\Gamma\vdash t:\tau$ then
  $\Gamma\vdash\{t\}:\{\tau\}$. If $\Gamma\vdash t_1,t_2:\{\tau\}$ then
  $\Gamma\vdash t_1\cup t_2:\{\tau\}$.
- If $\Gamma\vdash s:\{\sigma\}$ and $\Gamma,x:\sigma\vdash t:\{\tau\}$ then
  $\Gamma\vdash\bigcup\{t\mid x\in s\}:\{\tau\}$.
- If $\Gamma\vdash s:\{\sigma\}$, $\Gamma,x:\sigma\vdash t_1:\tau$ and
  $\Gamma\vdash t_2:\tau$ then $\Gamma\vdash\mathsf{case}\ s\ \mathsf{of}\ \{x\}\Rightarrow t_1\ \mathsf{else}\ t_2:\tau$.
- If $\Gamma\vdash t_1,t_2:\tau$ then $\Gamma\vdash\mathsf{eq}_\tau(t_1,t_2):\mathsf{bool}$.
- If $\Gamma\vdash t:\{\tau\}$ then $\Gamma\vdash\mathsf{card}(t):\mathsf{nat}$.
  $\mathsf{succ}$, $+$, $\le$ as usual on $\mathsf{nat}$.
- If $\Gamma\vdash t_0:\tau$, $\Gamma,x:\tau\vdash c:\mathsf{bool}$ and
  $\Gamma,x:\tau\vdash f:\tau$ then
  $\Gamma\vdash\mathsf{iter}\ x:=t_0\ \mathsf{while}\ c\ \mathsf{do}\ f:\tau$.

$\mathsf{eq}_\tau$ at every type is taken as primitive, as in BNTW (p. 18). The
operations on names are $\mathsf{eq}_\alpha$ and, through sets, $\mathsf{card}$ and
$\mathsf{case}$. Comprehension $\{t\mid x\in s,\ b\}$ abbreviates
$\bigcup\{\mathsf{if}\ b\ \mathsf{then}\ \{t\}\ \mathsf{else}\ \emptyset\mid x\in s\}$;
emptiness is $\mathsf{eq}(s,\emptyset)$.

### 2.3 Semantics and cost

**Hypothesis (H), names are atoms.** The values live in one universe $\mathcal U$
built from four disjoint sorts of basic objects: a fixed infinite set $\mathbb A$ of
*atoms*, the numbers $\mathbb N$, the booleans $\mathsf{tt},\mathsf{ff}$, and the unit
value $()$; and two constructors, *formal* pairs $(v,w)$ and finite sets $X$. Atoms are
urelements: an atom is not a number, a boolean, the unit value, a pair or a set.
Pairs are formal (tagged), not Kuratowski sets, so no pair is a set. Every object of
$\mathcal U$ thus has exactly one reading as an atom, a number, a boolean, $()$, a pair
or a set. Names are atoms: $A\subseteq\mathbb A$.

Fix a finite set $A\subseteq\mathbb A$ of names. Values: $V_A(\alpha)=A$,
$V_A(\mathsf{unit})=\{()\}$, $V_A(\mathsf{bool})=\{\mathsf{tt},\mathsf{ff}\}$,
$V_A(\mathsf{nat})=\mathbb N$, $V_A(\sigma\times\tau)=V_A(\sigma)\times V_A(\tau)$
(formal pairs), $V_A(\{\tau\})=\mathcal P_{\mathrm{fin}}(V_A(\tau))$. The names of a
value, $\mathrm{nm}(v)\subseteq A$, are the atoms occurring in it hereditarily; by (H)
this is well defined. Without (H) the free theorem below is false: if the name $0$ is
also the number $0$, renaming it changes the size of $(0,0)$ (audit, D2).

Size counts distinct hereditary components (sharing counted once, as in the
transitive closure used by CPT): $\mathrm{sub}(a)=\{a\}$ for an atom,
$\mathrm{sub}(n)=\{0,\dots,n\}$, $\mathrm{sub}(b)=\{b\}$ for a boolean,
$\mathrm{sub}(())=\{()\}$,
$\mathrm{sub}((v,w))=\{(v,w)\}\cup\mathrm{sub}(v)\cup\mathrm{sub}(w)$,
$\mathrm{sub}(X)=\{X\}\cup\bigcup_{u\in X}\mathrm{sub}(u)$, and
$|v|=|\mathrm{sub}(v)|$. By (H) the clauses do not overlap, so $\mathrm{sub}$ is well
defined. Numbers count in unary, so arithmetic cannot outrun the clock.

Big-step evaluation $\rho\vdash t\Downarrow_c v$, with $\rho$ an environment and $c$ a
cost. Each rule has the obvious value and the cost
$c=1+(\text{sum of the costs of its premises})+|v|$. The non-obvious rules:

- $\bigcup\{t\mid x\in s\}$: premises $\rho\vdash s\Downarrow_{c_0}S$ and, for each
  $u\in S$, $\rho[x:=u]\vdash t\Downarrow_{c_u}W_u$; value $\bigcup_{u\in S}W_u$.
- $\mathsf{case}\ s\ \mathsf{of}\ \{x\}\Rightarrow t_1\ \mathsf{else}\ t_2$: if
  $s\Downarrow S=\{u\}$, evaluate $t_1$ in $\rho[x:=u]$; otherwise evaluate $t_2$.
- $\mathsf{iter}\ x:=t_0\ \mathsf{while}\ c\ \mathsf{do}\ f$: $t_0\Downarrow v_0$; while
  $c$ evaluates to $\mathsf{tt}$ at $x:=v_i$, set $v_{i+1}$ to the value of $f$ at
  $x:=v_i$; the value is the first $v_i$ at which $c$ is $\mathsf{ff}$. No
  derivation exists if the loop does not stop.

Evaluation is deterministic: each term former has one rule, or two rules with
exclusive premises. The cost model charges unit time per rule plus the size of each
value built. That it is polynomially related to a RAM with shared (hash-consed)
values is **not verified**.

### 2.4 Polynomial-time name-parametric programs

A **program** of type $\sigma\to\tau$ is a pair $(t,p)$ with $x:\sigma\vdash t:\tau$
(no other free variables, $\alpha$ the only type variable) and $p$ a polynomial. Its
meaning on an input $v\in V_A(\sigma)$, for any finite $A$:
$$[\![t,p]\!]_A(v)=\begin{cases}w & \text{if } x:=v\vdash t\Downarrow_c w \text{ with } c\le p(|v|),\\
\bot & \text{otherwise.}\end{cases}$$
A **polynomial-time name-parametric term** is such a program. The clock is explicit,
as in CPT, where a program carries its polynomial bounds (DRR 2008, Definition 5,
p. 11). A Boolean query on structures is a program of type $\mathsf{Str}\to\mathsf{bool}$;
it defines the class of structures on which it returns $\mathsf{tt}$. Write
$\mathcal N$-PTIME for the class of queries so definable. A typing discipline that
enforces polynomial time without a clock (soft or light linear logic, as WP 3.6
proposes) is not attempted here; see Section 3.6.

## 3. The free theorem

### 3.1 Which maps, and why

The free theorem is stated for **partial injections** of names: relations
$R\subseteq A\times B$ that are graphs of injective partial functions. The reasons:

1. *They are the most the equality test allows.* If $R$ relates $a$ to $b$ and $b'$
   with $b\ne b'$, then $\mathsf{eq}_\alpha(a,a)=\mathsf{tt}$ while
   $\mathsf{eq}_\alpha(b,b')=\mathsf{ff}$; symmetrically for two names related to one.
   The same holds for $\mathsf{card}$: $\{a\}$ is related to $\{b,b'\}$ in the first
   case. So for every $R$ that is not a partial injection the term
   $\mathsf{eq}_\alpha(\pi_1x,\pi_2x)$ is not related to itself. (Complete proof written; checked
   for all $R$ with $|A|,|B|\le3$ in check 1 and check 2b of the script.) BMT 1996
   make the same observation for equality (p. 5) and use injective mappings for
   queries with equality (p. 9) and for cardinality (pp. 11 to 12).
2. *They contain what is wanted.* Bijections give equivariance. Total injections
   $A\hookrightarrow B$ give invariance under adding unused names. Partial identities
   give **no invention of names**: $\mathrm{nm}(\text{output})\subseteq\mathrm{nm}(\text{input})$,
   over a finite name set, without the infinite supply of fresh names that the
   nominal argument needs. Partial injections are the injective maps of contexts,
   with deletion of unused variables.
3. *Surjections are excluded.* Identifying two variables changes the value of
   $\mathsf{eq}_\alpha$. *Corrected after the first audit (D1).* For **clocked**
   programs no relation other than a partial injection works, even without
   $\mathsf{eq}$, $\mathsf{card}$ and $\mathsf{case}$: a non-injective relation can
   relate values of different sizes, hence of different costs. Counterexample (from
   the audit, rechecked in check 6): $x:\{\alpha\}\vdash x$, $p\equiv3$,
   $R=\{(a,b),(a',b)\}$; the input $\{a,a'\}$ has cost $1+3=4>3$ and gives $\bot$,
   the related input $\{b\}$ has cost $3$ and gives $\{b\}$. For **unclocked**
   evaluation, Lemma 2′ in 3.2 gives a weaker statement for every relation, for the
   fragment without $\mathsf{eq}$, $\mathsf{card}$ and $\mathsf{case}$ at types that
   contain $\alpha$; values are related, costs are not. The sources do not state
   this for $\mathcal N$: BNTW Theorem 6.1 (pp. 32 to 33) is naturality under
   *morphisms of their language* $g_i$, for the algebra A&B without eq, which has no
   loop and no clock; BMT Corollary 4.5 (p. 9) is invariance under all mappings for
   list functions of polymorphic type in the second-order $\lambda$-calculus.

### 3.2 The logical relation

For a partial injection $R\subseteq A\times B$ define
$[\![\tau]\!]_R\subseteq V_A(\tau)\times V_B(\tau)$ by induction on $\tau$:
$[\![\alpha]\!]_R=R$; identity on $\mathsf{unit},\mathsf{bool},\mathsf{nat}$;
componentwise on products; and for sets the Egli–Milner lifting
$$X\,[\![\{\tau\}]\!]_R\,Y\iff \forall x\in X\,\exists y\in Y\ x[\![\tau]\!]_Ry\ \wedge\ \forall y\in Y\,\exists x\in X\ x[\![\tau]\!]_Ry.$$
Let $R_\tau$ be the partial map on values induced by renaming: defined on $v$ iff
$\mathrm{nm}(v)\subseteq\mathrm{dom}R$, and then it replaces each name $a$ by $R(a)$
and leaves numbers, booleans and $()$ fixed. Formally, $\hat R$ is defined on all of
$\mathcal U$ by recursion on the unique reading (H): $\hat R(a)=R(a)$ for an atom in
$\mathrm{dom}R$, undefined for other atoms; $\hat R(n)=n$, $\hat R(b)=b$,
$\hat R(())=()$; $\hat R((v,w))=(\hat Rv,\hat Rw)$; $\hat R(X)=\hat R[X]$. Then
$R_\tau$ is $\hat R$ restricted to $V_A(\tau)$.

**Lemma 1 (complete proof written, under (H)).** For every $\tau$: $[\![\tau]\!]_R$ is the graph
of $R_\tau$; $R_\tau$ is injective; it preserves size, $|R_\tau v|=|v|$; on sets it
preserves cardinality; and $[\![\tau]\!]_{R^{-1}}=([\![\tau]\!]_R)^{-1}$.

*Proof.* First, under (H), $\hat R$ is injective where defined, and
$\mathrm{sub}(\hat Rv)=\hat R[\mathrm{sub}(v)]$. Both by induction on the
construction of $v$. [Use of (H): $\hat R$ is well defined because each object has
one reading; injectivity holds because $\hat R$ maps atoms to atoms and fixes the
other basic objects, so objects of different sorts never get the same image, and
an atom is never sent to a number, boolean or $()$; the equation for $\mathrm{sub}$
holds because $\hat R$ commutes with the clauses of $\mathrm{sub}$, which do not
overlap.] Hence $\hat R$ restricted to $\mathrm{sub}(v)$ is a bijection onto
$\mathrm{sub}(\hat Rv)$ and $|\hat Rv|=|v|$. This is the step that fails without
(H) (audit D2: $(0,0)$ with the name $0$ equal to the number $0$).

Then induction on $\tau$. At $\alpha$ the relation is $R$, the graph of
$\hat R$ on $A$. At $\mathsf{unit},\mathsf{bool},\mathsf{nat}$ the relation is the
identity, which is the graph of $\hat R$ there because these values contain no atom
[use of (H): a number or boolean is not a name]. Products are componentwise. For
sets, let $g=R_\tau$, by induction the relation $[\![\tau]\!]_R$. Then
$X[\![\{\tau\}]\!]_RY$ iff every $x\in X$ lies in $\mathrm{dom}\,g$ with $g(x)\in Y$
and every $y\in Y$ is some $g(x)$, that is, iff $X\subseteq\mathrm{dom}\,g$ and
$Y=g[X]$; this is the graph of $R_{\{\tau\}}$. If $g[X]=g[X']$ with
$X,X'\subseteq\mathrm{dom}\,g$ then $X=X'$ because $g$ is injective; and
$|g[X]|=|X|$. Inverse: $\widehat{R^{-1}}$ inverts $\hat R$, and the Egli–Milner
lifting commutes with taking converses. $\square$
(Checked for $|A|,|B|\le3$ and the types $\{\alpha\}$, $\mathsf{Lit}$,
$\{\mathsf{Lit}\}$, and $\mathsf{Cnf}$ restricted to at most two clauses with
$|A|,|B|\le 2$: check 3. The size part under (H), with tagged atoms, on six types
including $\alpha\times\mathsf{nat}$ and $\alpha\times\mathsf{unit}$, 1746 renamed
values, 0 changes; and its failure without (H): check 5.)

Environments: $\rho[\![\Gamma]\!]_R\rho'$ iff $\rho(x)[\![\Gamma(x)]\!]_R\rho'(x)$
for every $x$.

**Lemma 2 (fundamental lemma; complete proof written).** If $\Gamma\vdash t:\tau$,
$\rho[\![\Gamma]\!]_R\rho'$ and $\rho\vdash t\Downarrow_c v$, then
$\rho'\vdash t\Downarrow_c v'$ for some $v'$ with $v[\![\tau]\!]_Rv'$, with the
**same** cost $c$.

*Proof.* Induction on the derivation of $\rho\vdash t\Downarrow_cv$. In every case the
cost of the new derivation is $1$ plus the same premise costs plus $|v'|=|v|$
(Lemma 1), so only the values need checking.

- *Variable.* $v=\rho(x)$, $v'=\rho'(x)$, related by hypothesis.
- *Constants, $0$, $\mathsf{succ}$, $+$, $\le$.* The relation at $\mathsf{nat}$ and
  $\mathsf{bool}$ is the identity.
- *$\mathsf{if}$.* The condition evaluates to the same boolean on both sides, so the
  same branch is taken; apply the induction hypothesis to it.
- *Pairs, projections.* Componentwise.
- *$\emptyset$, $\{t\}$, $t_1\cup t_2$.* The Egli–Milner lifting relates $\emptyset$
  to $\emptyset$, $\{u\}$ to $\{u'\}$ when $u$ is related to $u'$, and unions of
  related pairs to each other.
- *$\bigcup\{t\mid x\in s\}$.* By induction $s$ gives $S$ and $S'$ with
  $S'=R_\sigma[S]$, and $R_\sigma$ restricted to $S$ is a bijection onto $S'$
  (Lemma 1). For $u\in S$ the environments $\rho[x:=u]$ and $\rho'[x:=R_\sigma u]$
  are related, so by induction the body gives related $W_u$ and $W'_{R_\sigma u}$
  with equal costs. The unions over the bijectively indexed families are related,
  and the sums of costs agree because the index sets correspond bijectively.
- *$\mathsf{case}$.* $S$ and $S'$ are related, so $|S|=|S'|$ (Lemma 1): both are
  singletons or neither is. If $S=\{u\}$ then $S'=\{R_\sigma u\}$; continue by
  induction in the extended environments. Otherwise both take the else branch.
- *$\mathsf{eq}_\tau$.* The arguments give $v_1,v_2$ and $v_1',v_2'$ with
  $v_i'=R_\tau v_i$. As $R_\tau$ is an injective function,
  $v_1=v_2\iff v_1'=v_2'$.
- *$\mathsf{card}$.* $|S'|=|S|$ by Lemma 1.
- *$\mathsf{iter}$.* Induction on the number of rounds: the initial values are
  related; if $v_i$ and $v_i'$ are related, the condition gives the same boolean and
  the body gives related $v_{i+1},v_{i+1}'$ with equal costs. Both loops stop at the
  same round. $\square$

*Where (H) is used in Lemma 2.* Only through Lemma 1. (i) The equality of costs in
every case uses $|v'|=|v|$, the size part of Lemma 1. (ii) The cases big union
(bijection between $S$ and $S'$), $\mathsf{case}$ and $\mathsf{card}$ (equal
cardinalities) and $\mathsf{eq}_\tau$ (injectivity of $R_\tau$) use the injectivity
part. (iii) The cases variable, constants, arithmetic, $\mathsf{if}$, pairs,
projections, $\emptyset$, singleton, union and $\mathsf{iter}$ use only the clauses of
the relation for their values; they need (H) only for the cost.

**Lemma 2′ (unclocked, all relations; derived, added after the first audit).** Let
$R\subseteq A\times B$ be any relation and define $[\![\tau]\!]_R$ by the same
clauses as above. Let $t$ use $\mathsf{eq}_\tau$, $\mathsf{card}$ and $\mathsf{case}$
only at types that do not contain $\alpha$. If $\rho[\![\Gamma]\!]_R\rho'$ and
$\rho\vdash t\Downarrow v$ then $\rho'\vdash t\Downarrow v'$ for some $v'$ with
$v[\![\tau]\!]_Rv'$. Costs may differ.

*Proof sketch.* At a type without $\alpha$ the relation is the identity (induction on
the type), so $\mathsf{eq}$, $\mathsf{card}$ and $\mathsf{case}$ at such types, the
conditions of $\mathsf{if}$ and $\mathsf{iter}$, and arithmetic see equal arguments.
The other cases are those of Lemma 2 without costs, except the big union: for
$u'\in S'$ choose $u\in S$ related to it (Egli–Milner); the premise for $u$ and the
induction hypothesis give a derivation for $u'$, so the body evaluates at every
$u'\in S'$; call its value $W'_{u'}$. Then apply the induction hypothesis to **every**
related pair $(u,u')$, $u\in S$, $u'\in S'$, not only to the chosen ones: it gives a
derivation for $u'$ whose value is related to $W_u$. Evaluation is deterministic
(2.3), so that value is $W'_{u'}$. Hence $W_u$ is related to $W'_{u'}$ for every
related pair (step made explicit after the second audit, M3). Every $u\in S$ has a
related $u'\in S'$ and conversely (Egli–Milner), so every $w\in W_u$ has a partner in
some $W'_{u'}$ and conversely, and the unions are related. The induction is on the
derivation on the left, and it builds the
derivation on the right; the converse direction follows with $R^{-1}$, since
$[\![\tau]\!]_{R^{-1}}=([\![\tau]\!]_R)^{-1}$ clause by clause. (H) is not needed for
the values here. The proof is a sketch: written case by case only for the big union.
Check 7 tests a **sub-fragment**: its term generator leaves out $\mathsf{eq}$,
$\mathsf{card}$ and $\mathsf{case}$ altogether (script lines 296 to 307), while
Lemma 2′ allows them at types without $\alpha$ (corrected after the second audit, M4).
On that sub-fragment: 18933 random well-typed terms with random related inputs, 17849
of them under relations that are not partial injections; 0 mismatches in definedness
and 0 unrelated outputs. A loop that runs 12 rounds is treated as divergent on both
sides. Power check: with an equality test on names added, the same test finds 28
failures in 3495 trials. The fragment as stated, with $\mathsf{eq}$, $\mathsf{card}$
and $\mathsf{case}$ at types without $\alpha$, was tested by the second audit
(`checks/audit2_S-05_check.py`, part D: 8393 trials, 0 failures); that test is the
auditor's, not rerun by me.

### 3.3 The theorem

**Theorem (free theorem for $\mathcal N$; complete proof written, under (H)).** Let $(t,p)$ be a
program of type $\sigma\to\tau$. Let $f:A\rightharpoonup B$ be an injective partial
map of finite sets of atoms and $v\in V_A(\sigma)$ with
$\mathrm{nm}(v)\subseteq\mathrm{dom}f$. Then
$[\![t,p]\!]_B(f_\sigma v)=f_\tau([\![t,p]\!]_A v)$, where $f_\tau\bot=\bot$.

*Proof.* $v[\![\sigma]\!]_ff_\sigma v$ and $|f_\sigma v|=|v|$ (Lemma 1; this uses (H),
and so does the comparison of $p(|v|)$ with $p(|f_\sigma v|)$). If $v$ evaluates with
cost $c\le p(|v|)$ to $w$, Lemma 2 gives the same cost and a related value, which is
$f_\tau w$ by Lemma 1. If $v$ has no derivation with cost $\le p(|v|)$, neither has
$f_\sigma v$: otherwise Lemma 2 applied to $f^{-1}$ (Lemma 1: the relation at
$\sigma$ for $f^{-1}$ relates $f_\sigma v$ to $v$) would give one for $v$. $\square$

**Consequences (complete proof written).**
(a) *Equivariance:* for a bijection $\pi$ of $A$, $[\![t,p]\!](\pi v)=\pi[\![t,p]\!](v)$.
(b) *No invented names:* $\mathrm{nm}([\![t,p]\!]v)\subseteq\mathrm{nm}(v)$; take $f$
the identity on $\mathrm{nm}(v)$.
(c) *Locality in the name set:* the result does not depend on $A$ beyond
$\mathrm{nm}(v)$.
(d) *Genericity:* a program of type $\mathsf{Str}\to\mathsf{bool}$ gives the same
answer on isomorphic structures, so it defines an isomorphism-closed class.
The theorem also holds without the clock, for the partial function defined by
evaluation. All four consequences inherit (H) from the theorem; (b) also needs (H)
for $\mathrm{nm}$ to be well defined.

*Relation to the sources.* The relation of 3.2 is the rel extension of BMT
Definition 2.5 restricted to partial injections. BMT obtain parametricity for sets
by transfer from lists, for L-to-S types of the second-order $\lambda$-calculus, and
state the case with equality as an adaptation (p. 9). BNTW state the injective case
for their algebra without proof (p. 33). The proof above is direct, on a set
semantics, for a language with a loop, a cardinality primitive and a clock, which
neither source covers. The method is the standard one of logical relations; no
claim is made that the theorem is not known in this or another form.

### 3.4 The corollary of E6

**Corollary (complete proof written, under (H)).** Let $(t,p)$ be a program of type
$\mathsf{Cnf}\to\mathsf{Asg}$, or $t$ alone without a clock. For every formula
$\varphi$ and every permutation $\pi$ of names with $\pi\varphi=\varphi$, the output
satisfies $\pi\,t(\varphi)=t(\varphi)$. So every such term is a natural
(equivariant) map from formulas to assignments, by typing alone: it is symmetric in
the sense of E6, but it need not solve anything (wording corrected after the audit,
D13). For
$\varphi=x\oplus y=\{\{(x,\mathsf{tt}),(y,\mathsf{tt})\},\{(x,\mathsf{ff}),(y,\mathsf{ff})\}\}$
the swap of $x$ and $y$ fixes $\varphi$. The models over any name set containing
$x,y$ are the sets containing exactly one of $x,y$, and none is fixed by the swap.
So $t(\varphi)$ is not a model, and **no term of this type is a selector**, whatever
its cost. (Check 4 lists the models over $\{x,y\}$ and $\{x,y,z\}$.) By (b) the
output names only variables of $\varphi$, so it is $\emptyset$, $\{x,y\}$ or $\bot$.
*Use of (H):* through (a) and (b), that is, through the theorem; the swap acts on the
atoms $x,y$ and fixes the booleans in the literals, which needs the booleans not to
be names. *What it does not exclude* (from the audit, agreed): deciders of type
$\mathsf{Cnf}\to\mathsf{bool}$, terms returning sets of models, selectors that
succeed only on formulas without such symmetric pairs, and selectors given an order
or labelling of the variables. It bounds nothing (charter test 4).

### 3.5 Where the proof would need more

- *Function types.* Adding $\sigma\to\tau$ with the usual clause (related arguments
  to related results) keeps Lemma 2. Lemma 1 then fails at function types: the
  relation is no longer a graph, so $\mathsf{eq}$ and $\mathsf{card}$ must stay at
  first-order types. The cost model must be redone. **Not done.**
- *Inductive types.* For $\mathsf{hf}=\mu X.\,\alpha+\mathsf{nat}+\{X\}$ (Section 4.4)
  define the relation by induction on rank: atoms by $R$, numbers by identity, sets
  by Egli–Milner. Lemma 1 holds by induction on rank and Lemma 2 gains one case for
  the eliminator. **Derived** (not written out).
- *Fresh names.* A primitive that creates a fresh name needs the relation to be
  indexed by the current partial injection, as in nominal logical relations. BKLT
  Proposition V.1 shows that a fresh-atom oracle adds nothing to deterministic
  machines with atoms. **Not done** for the calculus.
- *Implicit complexity.* With a soft or light linear type system in place of the
  clock, the logical relation must also be defined on the modal types. Over
  abstract finite sets a fold is not available (BNTW p. 9, item 2 above). *Corrected
  after the audit (D12):* the earlier sentence that the known characterizations of
  polynomial time in such systems work on encoded, hence ordered, data had no source
  and is withdrawn. The one related instance seen in this run is Hillebrand,
  Kanellakis, Mairson (4.6, item 4), whose database is coded as a list of tuples,
  according to the audit's reading of its abstract; I did not read it. **Open.**

## 4. Comparison with CPT (Q8)

### 4.1 CPT(Card), as read

From DRR 2008, Section 4 (pp. 7 to 12 of the copy; BGS 1999 not read). A program runs
on $\mathrm{HF}(I\cup N)$, the hereditarily finite sets over the elements of the
input structure $I$ and a linearly ordered set of numbers $N$. Terms: variables,
booleans (as $\emptyset$ and $\{\emptyset\}$), boolean connectives, equality, the
order of numbers, $\emptyset$, $\mathrm{Atoms}$, $\bigcup t$, $\mathrm{TheUnique}(t)$,
$t_1\in t_2$, $\{t_1,t_2\}$, $\mathrm{Card}(t)$, input predicates, dynamic functions,
and comprehension $\{t(v):v\in r:g(v)\}$. Rules: skip, update, conditional, parallel
$\mathbf{do\ forall}$; a clash leaves the state unchanged. A program with bounds
$(p,q)$ runs at most $\|I\|^p$ stages with at most $\|I\|^q$ active objects; objects
are active if they lie in the transitive closure of a critical object (Definition 5,
p. 11). DRR state (p. 11) that Blass, Gurevich and Shelah show a polynomial-time
Turing simulation of CPT, and that it extends to CPT(Card). **Rank:** atoms and
$\emptyset$ have rank 0, a nonempty set has rank one more than its members (p. 8).

Facts from DRR used below (statements read, proofs not read):

- **Theorem 17** (p. 18): a CPT program, without counting, outputs the parity of
  pre-ordered CFI graphs. Section 9 (p. 31): it activates sets of rank $O(n)$.
- **Theorem 40 and Corollary 41** (p. 31): for every $r$, no CPT(Card) program that
  activates only sets of rank at most $r$ defines the parity of pre-ordered CFI
  graphs (Theorem 40 allows rank $o(\log n/\log\log n)$).
- **Theorem 22** (p. 21): every formula of fixed-point logic with counting translates
  into a CPT(Card) program that uses sets of rank at most 1.

### 4.2 $\mathcal N$-PTIME is inside CPT(Card) of bounded rank (derived, conditional on G1 to G3)

The inclusion stated here is conditional on the compilation steps G1, G2, G3 named at
the end of this subsection; they are asserted, not written out.

Encode values as objects: a name as itself, $\mathsf{tt},\mathsf{ff}$ as
$\{\emptyset\},\emptyset$, a number as an element of $N$, a pair as the Kuratowski
pair, a set as the set of the codes. The code of a value of type $\tau$ has rank at
most $c_\tau$, a constant: 0 for $\alpha$, $\mathsf{nat}$ and $\mathsf{bool}$ (0 or 1),
$\max+2$ for pairs, $+1$ for sets. Every loop-free term is a CPT term:
$\bigcup\{t\mid x\in s\}$ is $\bigcup\{t(x):x\in s:\mathrm{true}\}$; $\mathsf{card}$ is
$\mathrm{Card}$; $\mathsf{eq}$ is equality; $\mathsf{case}$ uses $\mathrm{TheUnique}$
and a test that a set is a singleton; $\mathsf{if}$ on terms is
$\mathrm{TheUnique}$ of the union of two guarded singletons; $\mathsf{succ}$ and $+$
on $N$ are definable from the order by comprehension. The input structure is read by
comprehension over $\mathrm{Points}=\{a:a\in\mathrm{Atoms}:\neg(a\le_Na)\}$, since in
CPT(Card) $\mathrm{Atoms}$ denotes $|I|\cup N$ (DRR §4.2, p. 10 of the copy;
corrected after the audit, D10).

A loop becomes the outer iteration of CPT. A loop that occurs inside a big union runs
once for each element; CPT runs all copies in parallel, with a dynamic function
indexed by the element (or by a tuple of elements, for nested unions), until all
copies have stopped. Every object made by the simulation is the code of a value built
by the $\mathcal N$ evaluation, or a bounded tuple of such codes. So the number of
active objects and of stages is polynomial in the $\mathcal N$ cost, the rank is
bounded by a constant of the term, and the CPT program can carry its own clock to
return the same result as the clocked program.

**Gaps.** (G1) The compilation of all loops of the term into the single CPT
iteration is described, not written out: loops inside big unions, loops in sequence,
loops inside loop bodies or loop conditions, and loops under $\mathsf{case}$ or
$\mathsf{if}$ (widened after the second audit, M5). (G2) That the stage count and the
number of active objects of the compiled program are polynomial in the $\mathcal N$
cost depends on G1. (G3) The match between the $\mathcal N$ clock and the CPT bounds
(the compiled program must halt, not run out, when the $\mathcal N$ clock expires) is
by choosing the CPT bounds larger than a polynomial in $p$; and every number of the
$\mathcal N$ run must lie in the number sort $N=\{0,\dots,\lVert I\rVert^q\}$ of
CPT(Card) (DRR p. 11), which needs $q$ chosen from $p$ (widened after the second
audit, M5). Not written out.

### 4.3 The inclusion is strict (derived, conditional on G1 to G3)

**Conditional claim.** Everything in this subsection is conditional on the three
compilation steps G1, G2, G3 of 4.2, which are asserted and not written out. It is
derived, not proved.

By 4.2 every query in $\mathcal N$-PTIME is defined by a CPT(Card) program that
activates sets of rank at most a constant $r$. By DRR Corollary 41 no such program
defines the parity of pre-ordered CFI graphs. By DRR Theorem 17 a CPT program
defines it. Hence
$$\mathcal N\text{-PTIME}\subsetneq\mathrm{CPT}(\mathrm{Card}),$$
and the parity of pre-ordered CFI graphs is in $\mathrm{CPT}\setminus\mathcal N$-PTIME.
Status: derived; it rests on 4.2 (gaps G1 to G3) and on two DRR statements whose
proofs were not read. The reason is the type discipline: a simply typed calculus
fixes the nesting depth of its values; CPT needs nesting that grows with the input.

Conversely, a CPT(Card) program that activates only sets of rank at most $r$ can be
run in $\mathcal N$ with values of the type
$\mathsf{HF}_r=\alpha+\mathsf{nat}+\{\mathsf{HF}_{r-1}\}$ (sums encoded as in 2.1,
intermediate objects of rank at most $r$ plus the depth of the program's terms). This
gives $\mathcal N$-PTIME $=$ CPT(Card) restricted to bounded rank. **Derived sketch**,
with the gaps G1 to G3 in the other direction and (G4) the polynomial cost of one CPT
stage in $\mathcal N$, which rests on the polynomial simulation of BGS 1999, read
only as restated by DRR.

Fixed-point logic with counting lies inside: by DRR Theorem 22 it translates into
CPT(Card) of rank 1; directly, a $k$-ary relation is a value of type $\{\alpha^k\}$,
an inflationary fixed point is a loop, and counting quantifiers use $\mathsf{card}$.
Derived sketch.

### 4.4 With an inductive type: $\mathcal N^{\mathrm{hf}}$ (derived sketch)

Add the type $\mathsf{hf}=\mu X.\,\alpha+\mathsf{nat}+\{X\}$ with constructors
$\mathsf{atom}:\alpha\to\mathsf{hf}$, $\mathsf{num}:\mathsf{nat}\to\mathsf{hf}$,
$\mathsf{set}:\{\mathsf{hf}\}\to\mathsf{hf}$, a three-way case, and $\mathsf{eq}$ at
$\mathsf{hf}$ (equality of hereditarily finite sets needs recursion on rank, so it is
a primitive, as equality is in CPT). Size is the size of the transitive closure, as
in 2.3; tree size would make the rank-$O(n)$ objects of DRR Theorem 17 exponential.

- *Free theorem.* Extends as in 3.5. Derived.
- *CPT(Card) $\subseteq\mathcal N^{\mathrm{hf}}$-PTIME.* A state is a tuple of finite
  graphs of the dynamic functions, of type $\{\mathsf{hf}^k\times\mathsf{hf}\}$. Each
  CPT term is an $\mathcal N^{\mathrm{hf}}$ term of type $\mathsf{hf}$ (comprehension by
  big union, $\bigcup$ and $\in$ by case and big union, $\mathrm{TheUnique}$ by
  $\mathsf{case}$, $\mathrm{Card}$ by $\mathsf{card}$). A rule computes the set of
  updates; clashes are found with $\mathsf{eq}$; the outer iteration is a loop; the
  loop counts stages and active objects and stops as CPT does when a bound is
  passed. Gaps G4 and G3.
- *$\mathcal N^{\mathrm{hf}}$-PTIME $\subseteq$ CPT(Card).* As in 4.2, without the
  rank bound. Gaps G1 to G3.

So, on Boolean queries, $\mathcal N^{\mathrm{hf}}$-PTIME $=$ CPT(Card), derived with
the named gaps. This reproduces, as a free theorem, the invariance of CPT under
automorphisms that DRR note on p. 11 ("Active(I) is closed under all automorphisms
of I"). It says nothing about whether CPT(Card) captures polynomial time.

### 4.5 What the three sources settle

- **BNTW 1995** settles the design: big union instead of a fold (fold conditions
  undecidable, p. 9); counting as a primitive (Thm 5.1); naturality for the
  equality-free fragment under morphisms of the language (Thm 6.1), and under
  injective functions with equality (p. 33, stated without proof; Lemma 2 above
  gives a proof for $\mathcal N$, under (H)). Its loop-free fragment is in polynomial time (Thm 4.4). It says
  nothing about CPT.
- **BKLT 2013** settles that equivariance alone does not give the power of
  nondeterminism when values have bounded support (Lemma III.5, Thm III.1). Its
  machine model differs from $\mathcal N$ in two ways: its input is a word, so the
  letters are ordered; and every value has bounded support, whereas a value of type
  $\{\alpha\}$ can hold all names of the input. Its lower bound therefore does not
  apply to $\mathcal N$. The rank bound of DRR plays the part that bounded support
  plays in BKLT: DRR Section 7 (p. 3 summary, read) bounds the support of a rank-$r$
  object by $O((\log n)^r)$ with respect to Abelian groups.
- **BMT 1996** settles the relational form of the free theorem for list functions
  and, by transfer, for set queries of L-to-S types, and the restriction to injective
  mappings when equality or counting is used (items 3, 5, 6 of 1.1). It shows that
  parametricity and genericity are incomparable (Prop. 4.16). It says nothing about
  iteration over sets, about cost, or about CPT.

**Conjectured.** The language $L$ of BKLT Theorem III.1, restricted to $n$-tori, is
in CPT: the input order on letters orders the triangles, the side sets are then
ordered by the positions of their two triangles, and the parity question is that of
a pre-ordered CFI-type structure, which DRR Theorem 17 handles. Evidence: Lemma III.4
of BKLT (membership is a parity) and the remark there that $L$ is a CFI variant. It
would be refuted by a mismatch between the BKLT gadgets and the DRR CFI graphs that
the DRR algorithm cannot absorb. If it holds, deterministic polynomial-time machines
with atoms are strictly weaker than CPT on such inputs.

### 4.6 Literature search: calculi for CPT and symmetric polynomial time

Searches of 7 Dec 2026 (web search and Crossref): "choiceless polynomial time"
with "lambda calculus", "type system", "functional language", "nested relational
calculus", "characterization"; "choiceless polynomial time" with "sets with atoms",
"orbit-finite", "nominal"; "abstract state machines" "computationally complete query
languages"; "genericity and parametricity" with the author names; Crossref title
lookups for the works below. A helper search with a wider list of terms was cut off
before it reported; only the BMT copy it saved was used.

Found, with identifiers resolved at Crossref (title, first author, year compared):

1. **Blass, Gurevich, Van den Bussche 2002**, "Abstract state machines and
   computationally complete query languages", Information and Computation 174,
   pages 20 to 36, doi 10.1006/inco.2001.3067 (conference version LNCS 1912, doi
   10.1007/3-540-44518-8_3). **Read depth: not read by me**; I saw a search-engine
   summary, and the research lab's page did not answer a scripted request.
   *Corrected after the audit (D11):* the auditor read the abstract on the open
   Microsoft Research page (audit, Evidence 7). As quoted there: the BGS model is
   "strictly more powerful than both QL and while new" for polynomial-time
   computations, and with duplicate elimination "polynomial-time simulations
   between the language and BGS become possible". Polynomial-time *equivalence* is
   said of set-based invention, and only in the introduction of the preprint
   (MSR-TR-99-95), as read by the audit's helper, not by the auditor or me. If this
   holds, it is the nearest existing language to $\mathcal N^{\mathrm{hf}}$: a
   database language with object creation matched to CPT. **Unverified; not
   sourced.**
2. **Grädel, Kaiser, Pakusa, Schalthöfer 2015**, "Characterising Choiceless Polynomial
   Time with First-Order Interpretations", LICS 2015, doi 10.1109/LICS.2015.68.
   **Read: abstract and first page** (open copy from the RWTH logic group). Main
   result as stated in the abstract: polynomial-time interpretation logic, built from
   iterated first-order interpretations with Härtig quantifiers for counting, has
   exactly the expressive power of CPT, with and without counting; several earlier
   formalisms are fragments of it.
3. **Bojańczyk, Braud, Klin, Lasota 2012**, "Towards nominal computation", POPL 2012,
   doi 10.1145/2103656.2103704. Not read. Known here through BKLT Theorem IV.2 only:
   its language N$\lambda$ recognizes exactly what nondeterministic machines with
   atoms recognize (computability, not time).
4. **Hillebrand, Kanellakis, Mairson 1996**, "Database query languages embedded in the
   typed lambda calculus", Information and Computation 127(2), pages 117 to 144, doi
   10.1006/inco.1996.0055. Not read. *Corrected after the audit (D11):* the earlier
   memory claim ("express exactly the polynomial-time queries") is withdrawn. The
   auditor read the abstract of the Brown technical report CS-93-06 (revised Dec
   1995): the database is "a lambda-term coding a list of tuples", and every PTIME
   query has an embedding in the order-3 typed $\lambda$-calculus with equality
   (audit, Evidence 7). I did not read it. Not sourced.
5. **Suciu**, bounded fixpoints. *Corrected after the audit (D4):* BNTW p. 36 (read by
   me) says that [52] shows that adding a bounded fixed-point construct to
   $\mathcal R(=,\mathrm{cond})$ gives, at relational types, inflationary datalog; and
   p. 39 (read by me) gives [52] as D. Suciu, "Fixpoints and bounded fixpoints for
   complex objects", Proceedings of the 4th International Workshop on Database
   Programming Languages, pp. 263 to 281, Manhattan, New York, August 1993. That
   workshop paper has no DOI recorded here and was not read. The journal article
   Suciu, "Bounded fixpoints for complex objects", TCS 1997, doi
   10.1016/S0304-3975(96)00293-9 (resolved), is a different, later publication; BNTW
   do not cite it. Not read.
6. **Beeri, Milo, Ta-Shma 1998**, "Towards a language for the fully generic queries",
   DBPL 1997, LNCS, doi 10.1007/3-540-64823-2_14 (resolved). Copy: a 21-page
   PostScript preprint dated 8 Oct 1997. *Origin recorded after the audit (D8):*
   linked from T. Milo's page `https://www.cs.tau.ac.il/~milo/publications.php` as
   `https://www.cs.tau.ac.il/~milo/projects/query_languages/papers/dbpl97.ps`; I
   fetched it on 7 Dec 2026 (HTTP 200, 223336 bytes) and it is byte-identical to the
   helper's download (sha256 prefix e4c70dcc for both), which was converted to
   `sources/pdf/Beeri-Milo-TaShma-1998-towards-language-fully-generic-queries-DBPL97-preprint.pdf`
   (sha256 01f3d7a6...). **Version read: this author preprint. Read: introduction
   (pp. 1 to 2), from a text extraction.** It calls a query *fully generic* if it is invariant under all
   many-to-many mappings of the domain, so that it cannot use equality, and states
   that it gives a language complete for the fully generic queries over relational
   databases, and at certain complex-value types. This is the equality-free side of
   3.1, item 3 (Lemma 2′), at the level of computability, not of time.
7. Found by title only, not resolved or read: Lichter and Schweitzer, "Choiceless
   polynomial time with witnessed symmetric choice", arXiv 2205.14003; Bojańczyk,
   notes on "slightly infinite sets" (author page).

No source found, after the searches above, for a typed calculus over an abstract type
of names whose polynomial-time fragment is proved equal to CPT, nor for a statement
that relates the bounded-rank theorem of DRR to type depth. The search was short;
items 1 and 4 should be read in full before anything in 4.3 or 4.4 leaves the
repository.

### 4.7 What stays open

- Gaps G1 to G4 (the compilations), and the cost model of 2.3 against a RAM.
- Whether a clock-free type discipline (soft or light linear) over abstract finite
  sets reaches $\mathcal N$-PTIME or $\mathcal N^{\mathrm{hf}}$-PTIME.
- Whether CPT(Card), hence $\mathcal N^{\mathrm{hf}}$-PTIME, is all of polynomial time:
  the open question of BGS, unchanged by this note.

## 5. Claims

Statuses are those of `ops/PROTOCOL.md`. "Complete proof written" marks a derived
claim whose proof is written out in full and awaits audit (corrected after the
audit, D9: the column used to say "proved here").

| Claim | Status |
| --- | --- |
| Partial injections are the largest class preserved by $\mathsf{eq}_\alpha$ and by $\mathsf{card}$ (3.1, item 1) | derived (complete proof written; the first audit confirmed the proof); computed for $\lvert A\rvert,\lvert B\rvert\le3$ (checks 1, 2) |
| For clocked programs, non-injective relations fail even without eq, card, case (3.1, item 3) | derived (counterexample); computed (check 6) |
| Lemma 1, Lemma 2, the free theorem, consequences (a) to (d) (3.2, 3.3), all under (H) | derived (complete proof written; steps confirmed by the first audit given (H)); Lemma 1 computed on small types (checks 3, 5) |
| Lemma 2′, unclocked, all relations, fragment without eq, card, case at types with $\alpha$ (3.2) | derived (proof sketch; big-union step made explicit after the second audit, M3); computed on random terms of a sub-fragment without eq, card, case (check 7), and for the stated fragment by the second audit (part D) |
| Corollary of E6: no term $\mathsf{Cnf}\to\mathsf{Asg}$ is a selector (3.4), under (H) | derived (complete proof written) |
| Extensions to function types, inductive types, fresh names (3.5) | derived for $\mathsf{hf}$; not done for the others |
| $\mathcal N$-PTIME $\subseteq$ CPT(Card) of bounded rank (4.2) | derived, conditional on G1 to G3 (asserted, not written out) |
| $\mathcal N$-PTIME $\subsetneq$ CPT(Card) (4.3) | derived, conditional on G1 to G3; uses DRR Thm 17, Cor 41 (statements sourced, proofs not read) |
| $\mathcal N$-PTIME $=$ CPT(Card) of bounded rank; FPC inside (4.3) | derived sketch, conditional on G1 to G4 |
| $\mathcal N^{\mathrm{hf}}$-PTIME $=$ CPT(Card) (4.4) | derived sketch, conditional on G1 to G4 |
| BKLT language $L$ on tori is in CPT (4.5) | conjectured |
| Source statements of 1.1 (author preprint, URL recorded; checked in the published text by the second audit, proceedings page $=$ preprint page $+103$), 1.2, 1.3, 4.1 | sourced, with the read depths given there; BNTW items marked (d) read by a delegated reader and the auditor; 1.1 item 3 and 1.3 item 4 as corrected after the second audit (M2, M1) |
| Statements on the works of 4.6 | not sourced: abstract or audit reading only, as marked there |

## 6. Changes after the first audit

Audit: `ledger/2026-12-07-S-05-auditor-1.md` (verdict fail). One line per defect.
Numbering of statements is unchanged; Lemma 2′ and checks 5 to 7 are additions.

- **D1** (3.1 item 3): claim withdrawn for clocked programs, with the counterexample
  (check 6); replaced by Lemma 2′ (3.2), for unclocked evaluation only, derived with a
  proof sketch and tested (check 7); the credit to BNTW Thm 6.1 corrected (morphisms of
  the language, no loop, no clock) and BMT Cor. 4.5 named.
- **D2** (2.3, 3.2 to 3.4): hypothesis (H) stated in the semantics; $\mathrm{sub}(())$
  defined; renaming $\hat R$ defined on the whole universe; the uses of (H) marked in
  Lemma 1, Lemma 2, the theorem, the consequences and the corollary; checked in check 5.
- **D3** (1.2 item 7): BKLT Cor. V.3 restated as it stands (orbit-finite unions of
  deterministic languages, p. 9); the time and space clause given to Props V.1, V.2.
- **D4** (4.6 item 5): BNTW p. 36 cites [52] = Suciu, "Fixpoints and bounded fixpoints
  for complex objects", DBPL-4, 1993, pp. 263 to 281 (p. 39); the 1997 TCS article is
  separated from it.
- **D5** (1.3 item 6, 4.5): BNTW Thm 6.1 is for morphisms $g_i$ of the language and
  is provable in the equational theory (pp. 32 to 33).
- **D6** (1.2 item 5): BKLT Lemma III.5: $k=m^2$, $m=2(k_1+k_2)$ (p. 7).
- **D7** (1.3 item 1 and closing paragraph): "no order appears anywhere" and "the word
  parametricity does not occur" withdrawn; the ordering in the proof of Thm 4.2 (p. 18)
  described as a proof device.
- **D8** (1.1, 4.6 item 6): URLs of both BMT preprints recorded from T. Milo's page;
  my fetches are byte-identical to the copies read; the version read is named.
- **D9** (5, and the summary): status column uses protocol statuses; "proved here"
  explained as "complete proof written, derived until audited".
- **D10** (4.2): input read over $\mathrm{Points}$, not $\mathrm{Atoms}$.
- **D11** (4.6 items 1 and 4): paraphrases replaced by the audit's quotations, marked
  as the audit's reading; HKM volume 127(2) added; the memory claim withdrawn.
- **D12** (3.5): unsourced sentence on implicit complexity withdrawn.
- **D13** (3.4): "symmetric solver" replaced by "natural (equivariant) map"; what the
  corollary does not exclude is listed.
- **Chair item 5** (0, 4.2, 4.3, 5): the CPT comparison is stated as conditional on G1
  to G3 where it is made.

## 7. Changes after the second audit (7 Dec 2026, evening)

Audit: `ledger/2026-12-07-S-05-auditor-2.md` (pass; minor M1 to M6, trivial T1, T2).
No proof step is changed except the big-union step of Lemma 2′, which M3 asks to make
explicit.

- **M1** (1.3 item 4): the exponential lower bound under eager evaluation is credited
  to Suciu and Paredaens for transitive closure only (BNTW p. 25); for parity p. 24
  says only that the powerset expressions "suggest exponential time algorithms".
  BNTW pp. 24, 25 reread by me in the page images.
- **M2** (1.1 item 3): $X^=$ ranges over types with $=$; the mapping variable
  $\mathcal X^=$ ranges over the $=$-preserving (injective) mappings. BMT p. 9 reread
  by me in the page image.
- **M3** (3.2, Lemma 2′, big-union step): the induction hypothesis is applied to every
  related pair, and determinism of evaluation (2.3) is invoked.
- **M4** (3.2, after Lemma 2′; Section 5, Lemma 2′ row): check 7 is described as a
  test of a sub-fragment without eq, card and case; the audit's part D named as the
  test of the stated fragment.
- **M5** (4.2, Gaps): G1 covers loops in sequence, nested in loop bodies or
  conditions, and under case or if; G3 adds that every number must lie in
  $N=\{0,\dots,\lVert I\rVert^q\}$ (DRR p. 11).
- **M6** (preamble, Section 0, 3.1 item 1, Lemma 1, Lemma 2, the theorem, the
  consequences, the corollary): the label "proved here" replaced by "complete proof
  written".
- **T1** (1.1 item 5): the map is $\mathit{toset}$.
- **T2** (1.2 item 5): $S$ supports the operations and the value $t[\mathrm{val}]$.
  BKLT p. 7 reread by me in a text extraction.
- **Follow-up of the audit** (1.1, Copy read; Section 5): the published BMT copy is
  recorded, with proceedings page $=$ preprint page $+103$, on the auditor's
  comparison.
