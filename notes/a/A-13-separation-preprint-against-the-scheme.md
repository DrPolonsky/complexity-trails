# A-13. An unrefereed separation preprint, tested against the scheme of A-04

Scout note, 7 Dec 2026. Two runs.
- First run: audited, **pass with two major and nine minor defects**
  (`ledger/2026-12-07-A-13-auditor-1.md`).
- Second run: corrects them. The corrections are listed in §9 and are **not audited**.

**Status of this note.**
- **Sourced**, with the read depth given each time: what the two preprints and the
  repository that holds them state (§1 to §3).
- **Search outcome**, recorded with its terms and places: what is released about the
  hypercube result named by Liston (§6). This is the result of a search, not a statement
  read.
- **Derived**: the answer to the decisive question (§4) and the converse (§5). The first
  audit checked Lemma R step by step and found it correct; the answer is not ruled.
  - **The answer holds for box regions only.** For an arbitrary split system in the sense
    of A-09 the obstruction is not shown (§4.4).
- **Computed**: the checks of §4.6, script `checks/A-13_heisenberg_scheme_check.py`, log
  `checks/A-13_heisenberg_scheme_check.log`. Small cases decide nothing asymptotic.
- Rule 6 applies. No sentence below says that anything is new.

**Status of the repository's own results, as used here.**
- The hypercube theorem (A-07; Theorem A of A-10 with it): **derived, audited four times
  with no error found; the status "proved" is suspended** until the gluing lemma is
  written out and audited (`ledger/2026-12-07-A-07-chair-2.md`).
- A-09 (which base graphs admit the scheme): second version, **derived and conditional**
  on (D), definability from the bare graph, which is proved for $Q_n$ only; not audited.
  Its first version failed its audit (`ledger/2026-12-07-A-09-auditor-1.md`). Below,
  A-09's list of properties is used only as a checklist. Invariance and definability on
  the preprint's structures are argued here directly (§4.3).

**All claims of the two preprints are claims.** They are unrefereed. The repository that
holds them states that its manuscripts were produced by an AI model (§1.3).

## 1. The two preprints: identifiers, copies, standing

### 1.1 Resolution of the identifiers (DataCite API, 7 Dec 2026)

| | Preprint P1 | Preprint P2 |
| --- | --- | --- |
| DOI | 10.83295/w6f2-js7n | 10.83295/pybe-sguw |
| Title (DataCite) | "Choiceless polynomial time with counting does not capture polynomial time" | "Witnessed symmetric choice is strictly stronger than choiceless polynomial time with counting" |
| Creator | "OpenAI", organisational (ROR 05wx9n238) | the same |
| Publisher | Valency | Valency |
| Issued | 2026-10-06 | 2026-10-06 |
| Record created | 2026-10-31 | 2026-10-31 |
| Resource type | Preprint, version 1 | Preprint, version 1 |
| Date on p. 1 of the PDF | September 23, 2026 | September 24, 2026 |
| Landing page | hub.valency.io/works/W_saynj5yk_v1 | hub.valency.io/works/W_qrd62hnd_v1 |

- Title, author and year on p. 1 of each PDF agree with the record.
- **P2 is the second preprint the auditor reported.** It was found by a DataCite query of
  the prefix 10.83295 with the term "choiceless" (2 hits: P1 and P2). The prefix holds 722
  records, all with "OpenAI" as creator in the samples seen.
- Both records point to the same repository: `github.com/openai/math`, commit
  `adc7f1241b42e322a6451854ab7e4b4c146bf78a` (6 Oct 2026, "Initial commit"). Each has a
  folder `preprints/<title>-September-2x-2026/` with `paper.pdf`, a `README.md` and the
  LaTeX source in `build/`.
- The commit history of both folders on `main` (checked 7 Dec 2026; head `231fff3d`, 5 Dec
  2026) contains only that commit. There is no later version.

### 1.2 Copies

- `sources/pdf/OpenAI-2026-CPT-with-counting-does-not-capture-P-preprint-doi10.83295-w6f2-js7n.pdf`
  (P1, 34 pages, sha256 `3e16a83b…cbf10f`).
- `sources/pdf/OpenAI-2026-witnessed-symmetric-choice-stronger-than-CPT-preprint.pdf`
  (P2, 45 pages, sha256 `d648a0d8…ddb9f`).
- Another scout saved these files one minute before I did. My downloads from the commit
  above had the same sha256. I removed my two duplicate copies.
- The LaTeX sources were read from the same commit (folder `build/sections/`). They are not
  saved in the repository. Statements quoted below were compared with the PDF where a
  page is given.

### 1.3 The standing the texts give themselves

- **The PDFs** say nothing about refereeing, verification or how they were produced. P1
  says "We prove" (abstract); P2 likewise.
- **The DOI records**: resource type "Preprint".
- **The repository README** (commit above), read in full:
  - the repository "contains mathematical manuscripts and supporting proof artifacts"
    produced by an AI model of the organisation;
  - "This collection includes results at different stages of verification. Not all have
    accompanying Lean formalizations";
  - "Some of the unformalized results could have issues."
  - No human referee is mentioned.
- **Lean.** A formalization is claimed for P1.
  - `lean/formalization.yaml` lists the declaration `OAI.CPTSeparation.main` in
    `lean/OAI/ModelTheory/Choiceless/Separation.lean`, with the checking configuration
    `lean/ComparatorChallenges/ChoicelessPolynomialTime.json` (permitted axioms
    `propext`, `Quot.sound`, `Classical.choice`).
  - The statement file `ComparatorChallenges/ChoicelessPolynomialTime.lean` (560 lines)
    defines the query, hereditarily finite sets, a BGS-style program syntax with `card`,
    and `FullCPT.EvaluationDefinable`. The theorem `main` says: the query is
    isomorphism-invariant, it is decided by a polynomial-time machine on ordered
    encodings, and it is not `EvaluationDefinable`.
  - `lean/docs/243.md` says of P2 both "The separate witnessed-symmetric-choice result is
    not included" and, in the next paragraph, that "The formalization proves" it. The two
    sentences contradict each other. A folder `lean/OAI/Computability/WitnessedChoice/`
    (29 files) and a configuration `WitnessedChoice.json` exist.
  - **Not done here:** I did not build the Lean files or run the comparator. I did not
    compare the Lean definitions with Blass, Gurevich, Shelah. So nothing here is
    "checked".
- **The Liston deposit** (A-08 §2.8(a)) calls P1 "the recent OpenAI preprint" and says
  that none of the works it cites from that source were "refereed by humans" (p. 1, as
  recorded in A-08).

## 2. Preprint P1: what it states

**Read depth.** From the LaTeX source, with the statements checked on the PDF pages
named:
- §1 (introduction, the query, the main result, background, proof overview): full text.
- §2 (the grid structures): full text.
- §3 (the support bound): full text, with proofs.
- §4: §4.1 and §4.2 in full (Lemma 10 and Proposition 11 with proofs); Lemma 12 and
  Proposition 13: statements only.
- §5 (transfer): statements of Theorem 14 and Lemmas 15 to 18 only.
- §6 (encoding of computations): full text, with proofs.
- §7 (proof of the separation): full text.
- §8 (solvability and rank logic): not read.

### 2.1 The query (§1.1, PDF p. 2–3)

- Field $\mathbb F=\mathbb F_3$. Vocabulary of eight binary relations
  $\tau=\{\mathsf{Ed},\mathsf{Cf},\mathsf{EB},\mathsf{VB},\mathsf I,\mathsf Z_0,\mathsf Z_1,\mathsf Z_2\}$.
- On any finite $\tau$-structure $A$: $Y$ is the set of $y$ with $\mathsf{Ed}(y,y)$; $X$
  the set of $a$ with $\mathsf{Cf}(a,a)$; $X_t=\{a\in X:\mathsf{VB}(t,a)\}$.
- Coefficient: $C(y,a)$ is the sum, over $x\in Y$ with $\mathsf I(a,x)$, of every
  $\delta$ with $\mathsf Z_\delta(y,x)$.
- Unknowns $\lambda_a$ ($a\in X$) and $\mu_y$ ($y\in Y$), separate families.
- Equations: $\sum_{a\in X_t}\lambda_a=1$ for each $t\in X$; and
  $\mu_y=\sum_{a\in X_t}\lambda_aC(y,a)$ for each $(t,y)$ such that some $a\in X_t$ and
  $x\in Y$ have $\mathsf I(a,x)$ and $\mathsf{EB}(y,x)$.
- $Q(A)$: the system is consistent over $\mathbb F_3$. It is defined on all finite
  $\tau$-structures, with no promise.

### 2.2 The main theorem and its companions

- **Theorem 1 (PDF p. 3).** $Q$ is isomorphism-invariant and decidable in deterministic
  polynomial time, but it is not definable in "full choiceless polynomial time with
  counting".
- **Proposition 2 (p. 3).** Polynomial time: at most $2n$ unknowns and $n+n^2$ equations;
  Gaussian elimination.
- **Corollary 3 (p. 3).** On nonempty structures, $Q$ is definable in FPC with the
  solvability operator over $\mathbb F_3$ and in FPC with the rank operator over
  $\mathbb F_3$; so neither logic is contained in CPT. (Proof in §8, not read.)

### 2.3 The witness structures (§2, PDF pp. 7–9)

- **Base graph.** The box grid $G$ on $V=\{0,\dots,L-1\}^3$, $L\ge2$, every edge oriented
  in its positive direction. $\epsilon_{ve}=+1$ at the head, $-1$ at the tail.
- **Faces.** The unit squares. A face in directions $i<j$ is traversed from its lower
  corner along $+i,+j,-i,-j$. Its signed boundary $c^f\in\mathbb F^E$ satisfies
  $\partial c^f=0$. $F(e)$ is the set of faces at $e$ ($\le4$); $F(v)$ those at $v$
  ($\le12$).
- **Edge groups.** $P_e=(\mathbb F^2)^{F(e)}\times\mathbb F$, with the Heisenberg product
  $(u,z)(u',z')=(u+u',\,z+z'+\tfrac12\sum_{f\in F(e)}c^f_e\,\omega(u_f,u'_f))$, where
  $\omega((a,b),(a',b'))=ab'-ba'$ and $\tfrac12=2$.
- **Atoms of $A_b$**, for a charge $b\in\mathbb F^V$:
  - an edge atom $(e,u,z)$ for every $(u,z)\in P_e$;
  - at each vertex $v$, a configuration atom for every choice of states $(u_e,z_e)$ on
    the edges at $v$ such that the two edges of each face $f\in F(v)$ at $v$ carry the
    same face coordinate $u_{e,f}=u_{e',f}$, and $\sum_{e\ni v}\epsilon_{ve}z_e=b_v$.
- **Relations.** $\mathsf{Ed},\mathsf{Cf}$: the two sorts. $\mathsf{EB}$: same edge.
  $\mathsf{VB}$: same vertex. $\mathsf I(a,x)$: $x$ is the state that configuration $a$
  selects on an incident edge. $\mathsf Z_\delta(x,x')$, for $x,x'$ on one edge: the
  scalar coordinate of $x^{-1}x'$ in $P_e$ equals $\delta$.
- **Lemma 4 (§2.2).** $|A_b|=N_L=\sum_e3^{2|F(e)|+1}+\sum_v3^{2|F(v)|+d(v)-1}$,
  independent of $b$; $L^3\le N_L\le(3^{10}+3^{29})L^3$.
- **Proposition 5 (p. 9).** $Q(A_{b^0})$ holds and $Q(A_{b^1})$ fails, for $b^0=0$ and
  $b^1=\mathbf 1_{v_*}$. More generally, $Q(A_b)$ implies $\sum_vb_v=0$.
- **In the language of this repository** (my reading, derived): $A_b$ is a CFI-type
  structure over the grid with group $\mathbb F_3$ on the scalar coordinates, in which
  every edge state also carries an $\mathbb F_3^2$-coordinate for each face at the edge,
  shared around the face. The scalar coordinates are coupled to the face coordinates
  through the cocycle $\omega$. P1 itself says the CFI construction is "an antecedent of
  our charge-based witnesses, not an identification of those witnesses with the original
  CFI graphs" (§1.3, PDF p. 4).

### 2.4 The model of computation

- P1 §1 (PDF p. 2): CPT "always includes counting" (Card, returning a von Neumann
  ordinal) "and has no imposed bound on the rank of its sets".
- P1 §6.1 (PDF pp. 24–25): the lower bound does not work with BGS programs directly. It
  uses as an **external input** the interpretation characterization: Grädel, Pakusa,
  Schalthöfer, Kaiser 2015, Theorem 1, in the binary formulation of Grohe, Schweitzer,
  Wiebking 2020, §6, Theorem 18 (arXiv v1).
  - In that form a program is an initialization interpretation and a step
    interpretation (first-order with the Härtig quantifier, parameter-free, 2-dimensional,
    quotient by the generated equivalence) plus halt and output sentences.
  - A deciding program halts at a stage $h$ with $h+\sum_{j\le h}|V(A_j)|$ bounded by a
    fixed polynomial.
  - The cited theorem says that every property definable in full CPT with counting is
    decided by such a program.
- P1 p. 2 first describes CPT informally: "polynomial bounds on its computation and on
  the number of recursively occurring objects". It then adopts "the established equivalent
  formulation by interpretation programs". P1 states no bound on active objects in the
  sense of Blass, Gurevich, Shelah. That bound enters P1 only through the cited
  equivalence. (Corrected after the audit, m4.)
- **The cited sources** appeared in refereed proceedings, according to the audit (P1
  references, pp. 32–33):
  - Grädel, Pakusa, Schalthöfer, Kaiser, LICS 2015, pp. 677–688;
  - Grohe, Schweitzer, Wiebking, SODA 2021, pp. 2600–2614. P1 takes the theorem number
    from arXiv 2003.10935v1, which is not refereed.

  Neither was read here or in the audit.
- **Indirect evidence** (from the audit; not read by me): Schalthöfer's dissertation,
  Theorem 3.9 (p. 49), states $\mathrm{PIL}\equiv\mathrm{CPT}$ and
  $\mathrm{PIL}^-\equiv\mathrm{CPT}^-$, citing GPSK 2015. Its CPT bounds the transitive
  closure of every stage of an iteration (Def. 3.3, p. 43). The dissertation notes (p. 43)
  that BGS bound "the number of objects activated" instead.
- **The two logics are comparable, not the same** (finding of the audit, item 1; not
  checked here).
  - The repository's theorem (A-07) is stated in BGS's model without counting, with
    bounds on steps and on active objects.
  - That model is contained in P1's CPT with counting by two standard steps:
    - a program without counting is a program with counting;
    - a bound on active objects bounds the transitive closure of every state.
  - These steps were not checked, by the audit or by me.
  - So P1's Theorem 1, if correct, also applies to the repository's model on P1's query.
    A program of the repository that decided the total charge on the family $A_b$ would
    contradict P1. The conflict test of §4 and §5 is therefore meaningful.
- The Lean statement (§1.3) uses instead a BGS-style program with `card`. It bounds the
  number of steps, and the number of "occurring" objects: all objects active in the
  states, plus all values that arise while terms are evaluated. Whether this equals the
  BGS bound on active objects was not checked.
- P2 (§2, PDF pp. 4–6) uses the BGS syntax with Card, iteration from $\emptyset$, and a
  polynomial annotation bounding the number of iterations and the size of the transitive
  closure of every iterate.

### 2.5 The lower-bound proof, in outline

1. **A nonabelian group** (§3.1, Lemma 6, PDF p. 11). $H=C_F\times K$ with
   $C_F=(\mathbb F^2)^F$ (face translations) and $K=\ker\partial$ (divergence-free scalar
   flows), multiplied by $(a,k)(a',k')=(a+a',k+k'+B(a,a'))$, where
   $B(a,a')=\tfrac12\sum_f\omega(a_f,a'_f)c^f$. $K$ is central and
   $[(a,k),(a',k')]=(0,\sum_f\omega(a_f,a'_f)c^f)$. $(a,k)$ acts on an edge state by
   $(u,z)\mapsto(u+a|_{F(e)},\ z+k_e+\tfrac12\sum_{f\in F(e)}c^f_e\omega(a_f,u_f))$, and on
   configurations statewise. Lemma 6: these are automorphisms of $A_b$.
2. **Sparse cochains** (Lemma 7, p. 11). An edge cochain whose face curl is nonzero on $t$
   faces equals, up to a gradient, a cochain supported on at most $2Lt$ edges.
3. **Small orbits have short supports** (Proposition 8, p. 13). If an h.f. object $x$ has
   $H$-orbit at most $N^q$, it has a $K$-support (a tuple of atoms whose pointwise
   stabilizer in $K$ fixes $x$) of at most $2L(q\log_3N)^2$ edge atoms. The argument:
   - let $S$ be the stabilizer, $U$ its image in $C_F$, $K_0=S\cap K$; then
     $\operatorname{codim}U+\operatorname{codim}K_0\le q\log_3N$;
   - for a functional $\lambda$ on $K$ vanishing on $K_0$, with cochain $\ell$, commutators
     of lifts of $U$ lie in $K_0$, so $U$ is totally isotropic for the form
     $\sum_f(D\ell)(f)\,\omega$;
   - that form has rank twice the number $t$ of faces with $(D\ell)(f)\ne0$, so
     $t\le\operatorname{codim}U$; then Lemma 7.
   - Corollary 9: the same for every member of an $H$-invariant transitive family of size
     $\le N^q$, padded to $s=O_q(L(1+\log L)^2)$.
4. **Counting equivalence** (§4). For the analysis only, an expansion $\bar A_b$ adds a
   preorder on the classes $(e,u)$ and $(v,(u_f))$ and relations $\mathsf D_\delta$
   comparing raw scalar differences; $K$ preserves it, $H$ need not.
   - Proposition 11 (p. 16): $\bar A_{b^0}\equiv_{C^M}\bar A_{b^1}$ for
     $M=\lfloor L^{7/4}\rfloor$, by charge-moving bijections through the giant component
     left after deleting at most $6M$ edges (Lemma 10, a Loomis–Whitney bound).
   - Proposition 13 (p. 17): if $7r+7(6r/c)^{3/2}+1\le M$, two $r$-tuples with equal
     $C^M$-types lie in one $K$-orbit (the width hypothesis (18) was missing in the first
     run).
5. **Transfer** (Theorem 14, §5; the section begins on PDF p. 19). If $A_0\equiv_{C^M}A_1$ and short tuples with
   equal types are $K_i$-conjugate, then the domains of objects all of whose
   constituents have $K_i$-supports of length $\le s$ are $C^m$-equivalent, when
   $\max\{4,m+1\}s\le M$. No rank bound.
6. **The run fits** (§6). Lemma 19 (p. 25): the codes of all states up to halt lie in an
   $H$-invariant transitive family of at most $9B^3$ objects. Lemmas 20, 21: each state
   and the halt and output tests are defined by $C^m$ formulas, $m$ depending on the
   program only.
7. **Conclusion** (§7, PDF p. 29). Fix the program, take $L$ large: supports
   $O(L\log^2L)$, width $O(L^{3/2}\log^3L)=o(L^{7/4})$; both runs halt at the same stage
   with the same output; this contradicts Proposition 5.

P1's own description of the role of step 3: "Commutators in $H$ force the linear
functionals detecting a stabilizer to have nonzero curl on few faces … This is the role
of the nonabelian group; central flows alone do not supply this argument" (§1, PDF p. 5).

## 3. Preprint P2: what it states

**Read depth.** §1 (introduction) and §2 (the computation model): full text. §3 (the
structures): through the definition of the action of $H$, full text. §4: first page.
The statements of "Opposite grid answers" (PDF p. 22) and "Eventual equality for every CPT
sentence" (PDF p. 43), the latter with its proof. The rest not read.

- **Theorem 1.1 (PDF p. 2).** There are a vocabulary of eight binary relations, a
  polynomial $p$ and a CPT+WSC sentence $(\Phi,p)$ with one WSC occurrence such that
  $(\Phi,p)$ has a Boolean value on every finite structure, and no CPT sentence (with
  counting, unbounded rank) has the same true-model class.
- CPT and CPT+WSC are taken from Lichter and Schweitzer, version 3, §§2–3.
- **The same structures** as P1 (§3 cites P1 §§2–3), with $v_*=(0,0,0)$.
- **The sentence.** It "first uses a tuple of four vertex blocks to define an order of the
  underlying graph and a spanning tree", chooses edge atoms outside the tree with
  witnessed automorphisms, and tests extendability by elimination along the tree.
- **The lower bound** reuses P1's support estimate, base equivalence, homogeneity and
  transfer (P1 Propositions 8, 11, 13, Theorem 14). It describes CPT evaluation directly
  instead of using the interpretation characterization.
- It says nothing about hypercubes beyond restating Pago's preorder theorem (§1).

## 4. The decisive question: does the scheme apply to the witness structures?

### 4.1 What the scheme uses

From A-04 §3.2 and A-09 §2 (second version), as a checklist:
- a family $\mathcal F$ of vertex sets of the base graph, containing $V$ and the
  singletons, closed under halving ((A0));
- an edge labelling; the blocks of a region are the label classes of its boundary; cut
  labels never occur on the parent's boundary ((A1), (A2)); block splits glue ((A4));
- sizes polynomial, $|\Pi(C)|\le c\log N$ ((S));
- invariance under the automorphisms ((I)) and definability without choice ((D));
- **and, not listed in A-09 because it is a lemma for CFI graphs over $\mathbb Z_2$:
  Lemma A.** Every block $\beta$ has a fixed small number of canonical point objects. They
  are the classes of labellings of $\beta$ by their total value, and an automorphism moves
  them only among themselves. In A-04 there are two, with flip orbit 2. Lemma B and the
  equality join need exactly this: a cut-block point must determine the value of the cut.

### 4.2 The change from $\mathbb Z_2$ to $\mathbb F_3$ on a plain CFI structure (derived, not computed)

On a CFI structure over a base graph with group $\mathbb F_3$ (three atoms per edge, a
cyclic structure on them given by the input, edges oriented):
- **Points.** Each block has three points: the classes of labellings by signed sum. The
  value of a labelling is $\sum_{e\in\beta}s_e\,z_e$ with $s_e=\pm1$ the orientation of
  $e$ seen from the region.
- **Split step.** Between the point 3-sets of two halves there are 6 perfect matchings.
  Three of them pair $a$ with $b$ when the values add up to a fixed sum; they are the
  three split elements. Picking these three needs the cyclic structure on each 3-set
  ("which point is $a+1$"), which is definable from the input's cyclic structure on the
  atoms. Over $\mathbb Z_2$ both perfect matchings are split elements, and no structure is
  needed. **This is the one real change.**
- **Gluing.** Quarter transversals with a given sum: $3^4/3=27$ in place of 8.
- **Entries.** $|\nu_C|=3^{|\Pi(C)|-1}$ by the analogue of Lemma B.
- **Join.** Still an equality test on the shared point of the cut block. The cut enters
  the two halves with opposite signs $s_e$, so the two equations add to the equation of the
  union. The join projects the shared point out, as before.
- **Read-out.** $\nu_V\ne\emptyset$ iff the total charge is $0$.

On plain $\mathbb F_3$-CFI structures over the box grid the scheme would therefore run,
with boxes as regions (derived). There, the base grid has at most 48 automorphisms, and
the ordered methods of Dawar, Richerby, Rossman and of Abu Zaid, Grädel, Grohe, Pakusa
are also candidates; I did not check them for this case.

### 4.3 The properties, one by one, on the preprint's structures $A_b$

The base graph of $A_b$ is the box grid $P_L^{\square3}$. The regions to try are the boxes
(products of intervals), as in A-09's grid row.

| Property | On $A_b$ | Status |
| --- | --- | --- |
| Input form | $A_b$ is not a CFI graph of `STATE.md` E1. A-09's theorem does not apply to it formally. Its preprocessing (G0) is not needed: the edge blocks and vertex blocks are the $\mathsf{EB}$- and $\mathsf{VB}$-classes, and the base grid is the incidence graph between them (P2 §3, after Lemma 3.1, PDF pp. 8–9) | sourced (P2); first-order definable, derived |
| (A0)–(A2) | Boxes contain $V$ and the singletons; every box with two vertices splits along a coordinate; a cut is one full face layer of the box, with a label (direction, position) not on the parent's boundary | derived; A-09 grid row |
| (A4) gluing | Holds at the base level for intervals of paths (A-09 §2.1, (R) for $P_m$); invariance computed on $P_3^{\square3}$ by A-09's audit | derived |
| (S) | $(L(L+1)/2)^3\le L^6\le N_L^2$ boxes; at most 6 blocks per box | derived |
| (I) | Every automorphism of $A_b$ permutes the blocks and so induces an automorphism of the box grid. The box family and the labels are invariant under all 48 symmetries of the box. $H$ acts trivially on the base grid. So (I) holds whatever the image of $\mathrm{Aut}(A_b)$ is | derived; $\mathrm{Aut}(A_b)$ itself not computed |
| (D) | Direction classes: the 4-cycles of the block graph are the unit squares; opposite sides are parallel; transitive closure. Layers: components after deleting one direction. Intervals: connected unions of consecutive layers. Boxes: intersections of three slabs. All fixed points over polynomially many objects | sketch, derived; **not written as a program, not checked** |
| **Lemma A** (block points) | **Fails.** §4.4 | derived; computed at side 2 and, for the stabiliser, sides 3–5 |

So, with box regions, the scheme fails on the per-block objects, not on the base graph.

### 4.4 Why Lemma A fails: the rim of a block

**Definitions.** Let $\beta$ be a block of a region $C$: a set of boundary edges. Let
$\varphi_\beta\in\mathbb F^E$ be its signed indicator, with $s_e=\epsilon_{v e}$ for the
endpoint $v\in C$ of $e$. A labelling $\ell$ of $\beta$ picks one edge atom on each edge
of $\beta$. Its value is $\sigma(\ell)=\sum_{e\in\beta}s_e\,z(\ell_e)$. The **rim**
$r(\beta)$ is the number of faces $f$ with $(D\varphi_\beta)(f)\ne0$: the faces that
contain exactly one edge of $\beta$ in the way that matters. For a face layer of a box, the
rim faces are the faces at the edge of the layer that leave it sideways.

**Lemma R (derived; it is P1's own argument of Proposition 8, applied to one functional).**
Let $x$ be any h.f. object over $A_b$ whose stabiliser in $K$ lies in
$\ker(\varphi_\beta|_K)$. That is, $x$ determines the value of the block, as a point of
A-04 must. If $r(\beta)>0$, the $H$-orbit of $x$ has at least $3^{\,r(\beta)+1}$ elements.

*Proof.*
- Let $S=\mathrm{Stab}_H(x)$, $U$ its image in $C_F$, $K_0=S\cap K$. Then
  $|H:S|=3^{\operatorname{codim}U}\cdot|K:K_0|$.
- For $(a,k),(a',k')\in S$ the commutator $(0,\sum_f\omega(a_f,a'_f)c^f)$ lies in
  $K_0\subseteq\ker\varphi_\beta$. Evaluating gives
  $\sum_f(D\varphi_\beta)(f)\,\omega(a_f,a'_f)=0$.
- So $U$ is totally isotropic for an alternating form of rank $2r(\beta)$. Hence
  $\operatorname{codim}U\ge r(\beta)$.
- A rim face $f$ gives $\varphi_\beta(c^f)=(D\varphi_\beta)(f)\ne0$, and $c^f\in K$. So
  $\varphi_\beta|_K\ne0$ and $|K:K_0|\ge3$. $\square$

**The value classes themselves.** For the class
$S_c=\{\ell:\sigma(\ell)=c\}$, taken over the labellings that occur as restrictions of
sections over $C$, the orbit is exactly $3\cdot9^{\,r(\beta)}$ (derived, and computed
below). The reason is visible in the action: a face translation $a$ shifts the value by
$\tfrac12\sum_f(D\varphi_\beta)(f)\,\omega(a_f,u_f)$. On a face with two edges of
$\beta$ that are joined through $C$ the two shifts cancel. On a rim face they do not, and
the shift depends on the face coordinate $u_f$ of the labelling, which is not fixed by
the class.

**Rims in the box family** (computed, sides 3 to 7; §4.6). Along the halving chain
$V\to$ half $\to$ quarter, the half box has one block, a full cross-section, with rim 0.
The quarter box already has two blocks with rim $L$. The largest rim over all blocks of all
boxes is $4(L-2)$ at sides 4 to 7 (a face layer whose four sides are interior). That the
quarter box has rim $L$ for every $L$ is clear from the picture (one rim face per position
along the free direction); it is computed for $L\le7$ only.

**Consequence.** The scheme needs point objects for every block of every region, and
Lemma B needs each of them to determine the block's value. By Lemma R, the blocks of the
quarter box alone force objects with orbits of size at least $3^{L+1}$. The set of active
objects is closed under automorphisms (BGS; A-04 §1). $N_L=\Theta(L^3)$. For each fixed
$q$, $3^{L+1}>N_L^q$ once $L$ is large. So the scheme on the box family is not a
polynomial-time program on these structures. The bound is asymptotic (§4.6, "Scale").

**Every split system made of boxes** (finding of the audit, `ledger/2026-12-07-A-13-auditor-1.md`,
item 3; **derived**, not audited). The audit adds two short arguments.
- **(F1) Clean cuts.** Let a region $C$ be split into connected halves $C^0,C^1$. Then
  $\varphi_{\rm cut}|_K=0$ (equivalently, the cut has rim 0, by P1 Lemma 7 with $t=0$) iff no
  component of $V\setminus C$ touches both halves.
  - If none does, let $\psi$ be the indicator of $C^0$ together with the components that
    touch $C^0$. Then $\partial^T\psi=\varphi_{\rm cut}$.
  - If one does, a cycle through it crosses the cut exactly once.
  - The regions of a split system are connected; this follows from (A0) by induction.
- **(F2) Box regions.** Every split system whose regions are boxes has a cut with rim at
  least $L$, whatever its splits.
  - The first split of $V$ gives slabs with an interior side.
  - A slab must be split along a second direction at some point, because its leaves are
    single vertices. Until then it stays full in the other two directions.
  - At that split, each of the $L$ faces on the interior side meets one cut edge.
  - If a labelling refines that cut into at most $c\log N$ blocks, some block has rim at
    least $L/(c\log N)$, which is still $\omega(\log N)$.

**Answer: (i), for box regions** (derived; Lemma R checked step by step by the first audit;
not ruled). With regions that are boxes, the scheme does not apply to the preprint's
witness structures: by (F2) and Lemma R, every such split system needs block points of
super-polynomial orbit. The property that fails is Lemma A: a block with a long rim has no
point objects of polynomial orbit. The bound is asymptotic.

**Other families: the obstruction is not shown for every family.** Lemma R applies to every
block of every split system. The scheme would need a family in which every block of every
region has rim $O(\log N)$. The audit tried other families (item 3, Part D of
`checks/audit_A-13_rims_orbits.py`; **derived and computed by the audit**, credited to it, not
rechecked here):

| Family | Outcome (audit) |
| --- | --- |
| Thin slabs, one axis only | Rim 0 down to single layers (F1). A layer is not a leaf, and its splits cost rim $\ge L$ (F2) |
| Slabs, then rows, then points | Largest contact rim $2L$ (a row against the layer above), at $L\le16$ |
| Boxes, longest side halved | Largest contact rim about $1.25L$ (20 at $L=16$) |
| Growing balls | $\ell_1$ spheres are independent sets, so the regions are disconnected, against (A0). $\ell_\infty$ balls give an onion of thin shells: largest contact rim about $3.6L$ (58 at $L=16$) |
| Sweeps (peeling vertices) | Every contact has rim $\le6$, but a region has up to $L^2$ contacts, hence at least $L^2$ blocks, and entries of $3^{\Omega(L^2)}$ tuples. (S) fails |
| Parity bipartition | Every contact is a gradient (rim 0), but the regions are independent sets, against (A0) |

Every family tried either keeps a rim linear in $L$ or breaks (A0) or (S). There is no
proof for all split systems, by the audit or by me. My own isoperimetric sketch (a region
between a quarter and a half of $V$ has a boundary of $\Omega(L^2)$ edges in $O(\log N)$
label classes, so the seams between them should be long) is not a proof. If P1 is correct,
no CPT program decides $Q$ on these structures, so no family can work.

### 4.5 Why the structures defeat exactly this kind of scheme

- The base grid of $A_b$ has at most 48 automorphisms. P2's sentence orders it from four
  vertex blocks. The base graph is not where the difficulty lies.
- What the hypercube scheme overcomes is the opposite case: a base graph with a large
  automorphism group ($2^nn!$), and edge groups $\mathbb Z_2$ that are abelian. Its block
  points have orbit 2 even though their $K$-support is large.
- P1 is built so that **small orbit forces short $K$-support** (Proposition 8). A block
  point detects a flux functional $\varphi_\beta$; its $K$-support is at least the least
  number of edges on which a cochain cohomologous to $\varphi_\beta$ can live. The face
  coordinates turn the rim of the block into a cost of $9$ per face in the orbit. This is
  the mechanism P1 names: the commutators of the face translations are the face cycles.
- In $A_b$ the flows alone move $S_c$ among at most 3 classes (computed at side 2: the
  $K$-orbit, §4.6 Part 3). The plain $\mathbb F_3$ structure, without face coordinates,
  was **not built**; that $S_c$ has orbit at most 3 there is derived only (corrected after
  the audit, m8).

### 4.6 Computation

Script `checks/A-13_heisenberg_scheme_check.py`, log
`checks/A-13_heisenberg_scheme_check.log`, run with `python3 -I -u` (Python 3.15.2, no
external packages). Everything is built from the definitions of P1 §2 and §3.1, read from
the source; no file of the preprint is executed or read by the script.

**Part 1 (side 2; the 2×2×2 grid is $Q_3$).** The structure has $N_2=55404$ atoms, equal to
Lemma 4's formula. After a random relabelling of the atoms, the query is decided from the
relations alone ($X,Y,X_t,C(y,a)$, the incidence test, the equations; the
$\lambda$-part is reduced to the affine hull of the vectors $C(\cdot,a)$ per vertex class,
dimension 8 at every vertex). Results:
- $b^0=0$: $Q$ true. $b^1=\mathbf 1_{(0,0,0)}$: $Q$ false.
- Six further charges (four random, one with sum 0, one with sum 2): $Q$ true exactly when
  $\sum_vb_v=0$.
- This agrees with Proposition 5 and with my reading of the query.

**Part 2 (side 2).** Three random $(a,k)\in H$ with $k\in\ker\partial$: each maps
configurations to configurations, is injective and preserves $\mathsf I$ and every
$\mathsf Z_\delta$ (all pairs). A non-cycle $k$ (one edge) fails, as it should. This
agrees with Lemma 6.

**Part 3 (side 2).** All 54 blocks of the subcube family of $Q_3$. The labellings were
obtained as follows (corrected after the audit, m2):
- vertices and 1-subcubes: the restrictions of sections over the region, enumerated. For
  the 1-subcubes they equal the labellings given by the face rule;
- 2-subcubes: the face rule **without** the scalar constraint, 531441 labellings. The
  restrictions of sections there number only $3^{11}=177147$ (audit), because the region
  has a single block and every section has $\sigma=b(C)$. For $b=0$ they are exactly $S_0$.
  The orbit results are unaffected.

The class $S_0$ is taken, and its orbit is computed by breadth-first search over
generators: 12 face-translation generators and 6 face-cycle flows for $H$, the flows alone
for $K$.

| Region | Blocks | Labellings | $\lvert S_0\rvert$ | Rim | Orbit under $H$ | Orbit under $K$ | $3^{[\varphi\vert_K\ne0]}9^{r}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vertex | 24 (one edge each) | 243 | 81 | 2 | 243 | 3 | 243 |
| 1-subcube | 24 (two edges) | 6561 | 2187 | 2 | 243 | 3 | 243 |
| 2-subcube | 6 (four edges, a full cross-section) | 531441 by the face rule; 177147 restrictions of sections | 177147 | 0 | 1 | 1 | 1 |

The orbit under $H$ equals the prediction in every block. The flows alone never give more
than 3. The audit's independent code (`checks/audit_A-13_rims_orbits.py`, Part A) gives
the same orbits on all 54 blocks for $b=0$ and on 14 blocks for $b=\mathbf 1_{(0,0,0)}$.

**Part 4 (sides 3 to 7; no atoms built).** For every block of every box, the rim. For a
sample of blocks at sides 3, 4 and 5 (14 each, including the halving chain), the
codimension of the face translations fixing $S_0$. It is computed as the rank over
$\mathbb F_3$ of the matrix of $\sigma(h_{a,0}\ell_i)-\sigma(\ell_i)$, with $a$ running
over a basis of the face translations at the block and $\ell_i$ over random consistent
labellings (30 more rows than columns).

| $L$ | $\log_3N_L$ | Boxes | Blocks | Max rim | Rims along $V$, half, quarter, eighth | Codim $=2\cdot$rim on the sample |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 29.0 | 216 | 648 | 6 | –, 0, (3,3), (4,4,4) | yes (14 blocks) |
| 4 | 30.9 | 1000 | 3600 | 8 | –, 0, (4,4), (4,4,4) | yes (14 blocks) |
| 5 | 32.0 | 3375 | 13500 | 12 | –, 0, (5,5), (6,6,6) | yes (14 blocks) |
| 6 | 32.8 | 9261 | 39690 | 16 | –, 0, (6,6), (6,6,6) | not run |
| 7 | 33.4 | 21952 | 98784 | 20 | –, 0, (7,7), (8,8,8) | not run |

- The quarter box has two blocks of rim exactly $L$ at every side computed. The maximal rim
  is $4(L-2)$ at sides 4 to 7.
- The audit computed the codimension exactly, without sampling, from the tie classes of the
  face coordinates. It equals $2r$ on **every** block of every box at sides 3 to 6 (648,
  3600, 13500 and 39690 blocks). It also found $\varphi_\beta|_K\ne0$ iff $r>0$ on every
  block for $L\le5$, and quarter-box rim $L$ for $L=2,\dots,20,30,40$ (audit, Parts B, C).
- **Scale.** The constant in $N_L$ is large: a configuration block has up to $3^{29}$
  atoms, so $\log_3N_L\approx29+3\log_3L$. With Lemma 4's upper bound for $N_L$, the bound
  $3^{L+1}$ of Lemma R exceeds $N_L$ only from $L\approx40$, and $N_L^q$ only from $L$ of
  the order of $40q$. The obstruction is asymptotic. At every side that can be computed,
  the orbits are far below $N_L$.

**What the computation does not show.** Side 2 is a single instance, and the orbits there
are constants. The growth with $L$ rests on the rim counts (Part 4), the codimension
check (Part 4, sides 3 to 5) and Lemma R. No adapted scheme was run on a relabelled
copy, as asked for case (ii): for box regions the case is (i), and at side 2 every orbit
is small, so a run there would decide nothing.

## 5. The converse: does the preprint's technique say anything about hypercubes?

- **The support bound needs the face translations.** Proposition 8 uses a group in which
  the commutators of non-central elements span the face cycles. For CFI graphs of E1 over
  $Q_n$ the automorphism group is the flips $\ker\partial$ extended by the lifts of
  $\mathrm{Aut}(Q_n)$ (A-04 §1). Nothing there plays the role of $C_F$: two canonical lifts
  commute to a lift, not to a flip, so no commutator form arises (audit, item 4; derived).
  P1 does not claim a support bound for any other structure. P1 says itself that its
  argument "must exploit the particular action of its nonabelian group, rather than
  noncommutativity alone" (PDF p. 4).
- **The repository's objects contradict any such bound for hypercubes, and P1 claims
  none.** The block points of A-04 have flip orbit 2 (A-04 §3.2, "Orbits") but are moved
  by every flip that crosses the block an odd number of times, so their $K$-supports are
  large (derived; not quantified here). If the hypercube theorem stands, "small orbit implies short $K$-support" is
  false for hypercube CFI graphs. P1 says nothing that implies it.
- **The transfer theorem (Theorem 14) is general**, but its hypothesis is that every
  object of the run has a $K$-support of length at most $s$ with
  $\max\{4,m+1\}s\le M$. The program of A-07 activates objects with large supports, so
  the hypothesis fails for it (derived). No contradiction.
- **Every passage on hypercubes** in P1 and P2 (full LaTeX sources searched for
  "hypercube", "cube", "CFI", "Cai"):
  - P1 §1.3 (PDF p. 4) restates Pago's theorem: no CPT program constructs, on every
    hypercube with $N$ vertices, "a total preorder with classes of size $O(\log N)$". P2
    §1 (PDF p. 2) says Pago "ruled out sufficiently fine total preorders of hypercubes".
    Both call these functional obstructions, not non-definability of a Boolean query
    (corrected after the audit, m1: the first run wrote "a preorder with $O(\log N)$
    classes");
  - P1 §1.3 says Pago's circuit approach "does not establish nondefinability for the entire
    restricted algorithm class".
  - Neither text states anything about the CFI query over hypercubes.
- **Conflict.** I found no statement in P1 or P2 that the repository's theorem would
  contradict. The two concern different queries on different structures. The repository's
  theorem is about CPT without counting deciding a $\mathbb Z_2$ query over hypercubes;
  P1 is about CPT with counting failing on an $\mathbb F_3$ query over three-dimensional
  grids with non-abelian edge groups.
  - The two logics are comparable (§2.4): the repository's model is contained in P1's, by
    two standard steps not checked. So a conflict was possible in principle: a program of
    the repository's kind that decided the total charge on $A_b$ would contradict P1.
  - §4 shows that the scheme does not give such a program with box regions. For other
    families it is not decided.

## 6. Liston's hypercube result: what a search finds released

This section records a **search**, with its places and terms (corrected after the audit,
m9). It is not a statement read in a source. Searched on 7 Dec 2026:
- **Zenodo**, concept record 24048226 (the deposit of A-08 §2.8(a)): one version only (v1,
  10.5281/zenodo.24048227, 2026-11-07).
- **Zenodo, "Matthew Liston"**: 10 records; the CPT-related ones, all version 1 and all
  produced in the same way as the deposit of A-08:
  - 10.5281/zenodo.24024481, "Choiceless polynomial time with counting and finite-field
    linear algebra does not capture polynomial time" (2026-11-06);
  - 10.5281/zenodo.24025833, "The A-group dichotomy for choiceless polynomial time on
    bounded colour classes" (2026-11-06);
  - 10.5281/zenodo.23996260, "Rank logic captures polynomial time on structures with
    bounded colour classes" (2026-11-06);
  - 10.5281/zenodo.24048227, the deposit of A-08.
  These were not read. Their archives (LaTeX, proof texts, referee reports, check scripts)
  were downloaded into a scratch folder and searched as text for "hypercube", "subcube",
  "CFI quer" and "cube". No script was run.
- **Result of that search.** "Hypercube" occurs only in the deposit of A-08: its README and
  check script (already recorded in A-08), and two of its referee reports, which restate
  Pago's preorder theorem ("Characteristic 2" report §8.3; "tower" report, near line
  1062). The other three archives contain "cube" only for unit cubes of grids and for
  $Q_3$ as a test graph.
- **Zenodo searches** `hypercube AND "Cai-Fürer-Immerman"`, `hypercube AND choiceless`,
  `hypercubes AND CFI`: 0 hits.
- **The repository linked from the OpenAI DOI records** (`github.com/openai/math`, at the
  commit of the records and at `main` of 5 Dec 2026): the manuscript map `CONTENTS.md`,
  the overview source `overview.tex` and the 722 (now 767) preprint folder names. The word
  "hypercube" occurs only for the Ramsey result (family 171, "The hypercube Ramsey number
  has linear order"); "cube" also in "Sharp binary information contraction on the discrete
  cube". "CFI" and "Cai" do not occur. Nothing there concerns the CFI query over
  hypercubes.
- **DataCite**, prefix 10.83295: "CFI" 0 hits, "Cai" 0, "hypercube" 1 (the Ramsey
  preprint).
- **arXiv API**, `all:choiceless`, newest first: no item on choiceless polynomial time
  after A-08's search.

**Outcome.** No statement of the hypercube result found after a search under: hypercube,
subcube, "CFI quer", cube (in the text of four Liston archives); `hypercube AND
"Cai-Fürer-Immerman"`, `hypercube AND choiceless`, `hypercubes AND CFI` (Zenodo); "CFI",
"Cai", "hypercube" (DataCite prefix 10.83295; `CONTENTS.md`, `overview.tex` and the folder
names of the release repository); `all:choiceless` (arXiv). As far as this search reaches,
what is released is what A-08 §2.8(a) records: the sentence on p. 33 of the degree-three
deposit, its README line, the small check for $m\le3$ with its output and rerun, and the
citation of a "Hypercube referee, Section 8.2" report. The result, its direction, its logic
and the referee's verdict were not found.

## 7. Proposed wording (not edited; for the chair and the owner)

The sentences of the first run did not pass the audit (M2, m3, m5, m6). Below are the
sentences the audit allows (`ledger/2026-12-07-A-13-auditor-1.md`, item 5), copied
exactly. I did not edit `CHARTER.md` or A-11.

**`CHARTER.md`, lines 26–28:**

> - The open half: can choiceless polynomial time (CPT)? Blass, Gurevich and Shelah
>   conjectured that CPT with counting does not capture polynomial time (arXiv
>   math/9705225, p. 3). No refereed text read here settles the question (7 Dec 2026).
> - A preprint of 23 September 2026 with OpenAI as organisational author (doi
>   10.83295/w6f2-js7n) claims a proof of that conjecture. Its query is the consistency of
>   a system of linear equations over $\mathbb F_3$. Its witness structures are
>   three-dimensional grids whose edge states form Heisenberg groups over $\mathbb F_3$.
>   A companion preprint of 24 September 2026 (doi 10.83295/pybe-sguw) claims that CPT with
>   witnessed symmetric choice is strictly more expressive than CPT with counting, on the
>   same grids. Neither is refereed. The repository that holds them states that they were
>   produced by an AI model. It also announces a Lean formalization of the first, which is
>   not checked here. Here they are recorded as claims and change no status.
> - The CFI query over unordered base graphs such as hypercubes was proposed as a test
>   case. It is not the query of these preprints. For hypercubes this repository has a
>   choiceless algorithm without counting (A-07: derived, audited four times with no error
>   found; "proved" suspended until Lemma G of A-04 is audited).

**A-11 §3, after "Where the question is posed":**

> Two preprints of 23 and 24 September 2026, with OpenAI as organisational author (doi
> 10.83295/w6f2-js7n and 10.83295/pybe-sguw), claim, respectively, that CPT with counting
> does not capture polynomial time, and that CPT with witnessed symmetric choice is strictly
> more expressive than CPT with counting. They are not refereed and not checked here. The
> repository that holds them states that they were produced by an AI model. Their witness
> structures are three-dimensional grids whose edge states form Heisenberg groups over
> $\mathbb F_3$. They do not treat the CFI query over hypercubes. If the first is correct,
> the hypercube query is not needed to separate CPT with counting from polynomial time.

**A-11 §8, "Relation to known work":**

> With box regions, the scheme does not run on the witness structures of these preprints.
> There a face translation shifts the value of a boundary block by a term that depends on
> the face coordinates at the block's rim. So any object that determines a block's value
> has an orbit of at least $3^{r+1}$, with $r$ the number of rim faces, and for boxes $r$
> reaches the side $L$ of the grid (A-13, Lemma R). The bound is asymptotic. Whether
> another family of regions keeps every rim at $O(\log N)$ is not decided here; if the first
> preprint is correct, none does. The two texts do not conflict: they concern different
> queries on different structures, and the preprints state nothing about the CFI query over
> hypercubes.

**A-11 §11, question 9:**

> Do you know of any assessment of the preprints doi 10.83295/w6f2-js7n and
> 10.83295/pybe-sguw, or of the Lean formalization announced for the first?

**The text already in A-11.** According to the audit, the worktree's A-11 was changed after
the first hand-in. It already contains versions of these passages, marked not audited: its
lines 232–247, its lines 725–733 (where the sentence lacks the limit to box regions), and a
question 9. Bringing them into line with the sentences above is for the builder of A-11. An
auditor is working on A-11, so I did not touch it.

## 8. Not verified

- The correctness of P1 and P2. I read the statements and the outline; I did not check
  the proofs of Propositions 11 and 13, of Theorem 14, or of §8 of P1, nor anything after
  the first page of P2 §4 except the two statements named.
- The Lean formalization: not built, not run, its definitions not compared with BGS.
- The two cited characterization theorems (GPSK 2015, GSW 2020) on which P1 rests: not
  read, here or in the audit. Their refereed venues are taken from P1's reference list, as
  the audit reports it.
- The containment of BGS's model without counting in P1's CPT with counting (§2.4): two
  standard steps, not checked.
- Lemma R and the answer (i) for box regions: derived. The first audit checked Lemma R step by step and
  found it correct; nothing is ruled. Lemma R repeats P1's argument; if that argument has
  an error, Lemma R inherits it. The orbit formula for $S_c$ is computed at side 2 only;
  the codimension $2r$ on every box block for sides 3 to 6 is the audit's computation.
- (F1), (F2) and the table of other families (§4.4) are the audit's arguments and
  computations. They are derived and not audited. I did not rerun the audit's script.
- (D) for boxes on $A_b$: a sketch.
- §4.2 (the $\mathbb F_3$ version on plain CFI structures): not computed.
- Whether any split system on the box grid has all rims $O(\log N)$: not decided. The
  answer (i) is for box regions only.
- The Liston deposits other than the one in A-08 were searched as text, not read.
- The README's statement about how the manuscripts were produced is the repository's own
  statement.

## 9. Changes after the audit

The first audit (`ledger/2026-12-07-A-13-auditor-1.md`) passed the note with the defects
below. This run corrects them. The corrections are not audited.

| Defect | Correction |
| --- | --- |
| M1 (scope of (i) dropped; "provably") | Status block at the head: (i) holds for box regions only. §4.4: "provably" removed; the answer is stated "for box regions" with its status (derived; Lemma R checked by the audit; not ruled). The audit's (F1), (F2) and its table of other families are added, credited and marked derived, with the sentence that the obstruction is not shown for every family. §4.6, §5 and §8 repeat the limit. The proposed A-11 sentence is replaced (M2 row) |
| M2 (charter and A-11 proposals) | §7 replaced by the exact sentences of the audit, item 5. They separate P1's claim from P2's, keep the question open in the refereed literature, and say that unrefereed claims change no status |
| m1 (Pago's preorder theorem) | §5: "a total preorder with classes of size $O(\log N)$" (P1 p. 4); "sufficiently fine total preorders" (P2 p. 2). The width hypothesis of Proposition 13 is added in §2.5 |
| m2 (count at side 2) | §4.6 Part 3: for the 2-subcubes the script used the face rule without the scalar constraint (531441). The restrictions of sections are $3^{11}=177147$ and equal $S_0$ for $b=0$. The orbits are unaffected |
| m3 (A-11 section numbers) | §7: A-11 §3, §8 and §11 (question 9) |
| m4 (model of P1) | §2.4: P1's informal description on p. 2 quoted; the refereed venues of the cited sources; the audit's finding that the two logics are comparable, not the same, with the containment by two standard steps not checked; the characterization not read here |
| m5 (BGS conjecture without identifier) | §7: arXiv math/9705225, p. 3 |
| m6 (Lean in the charter sentence) | §7: the sentence names the repository as the source of the announcement |
| m7 (P2 §2 pages) | §2.4: PDF pp. 4–6 |
| m8 (plain $\mathbb F_3$ structure) | §4.5: what was computed is the $K$-orbit in $A_b$; the plain structure was not built |
| m9 (Liston: sourced) | Status block and §6: recorded as a search outcome with its terms and places, in the form "No statement … found after a search under: …" |

Other changes:
- The header records both runs.
- §5 adds the audit's remark that canonical lifts commute to lifts, and P1's own sentence
  on "the particular action of its nonabelian group".
