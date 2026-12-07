# T-01. Statement sheet: Gurevich and Shelah, On finite rigid structures

Scout run of 7 Dec 2026. Status of this sheet: sourced (statements read in the full
text, two versions). Remarks marked **[derived here]** are arguments of this run, not
statements of the paper; they are unaudited.

## 1. The source and its two versions

| Version | Identifier | Resolved to | Copy read (in `sources/pdf/`) |
| --- | --- | --- | --- |
| Preprint | arXiv math/9411236, v1 only, submitted 15 Nov 1994 | "On finite rigid structures", Yuri Gurevich, Saharon Shelah; arXiv journal ref. J. Symbolic Logic 61 (1996) 549–562 | `Gurevich-Shelah-1996-finite-rigid-structures-arXiv-math9411236.pdf` (15 pp.) and its TeX source `...-arXiv-math9411236-source.tex` (file `526.tex`, dated 4 Nov 1994) |
| Published | doi 10.2307/2275675 | Crossref: "On finite rigid structures", first author Yuri Gurevich, J. Symbolic Logic 61(2), June 1996, pp. 549–562, Cambridge University Press | `Gurevich-Shelah-1996-finite-rigid-structures-JSL-published-ShelahArchive.pdf`: the "published version" PDF linked from the author archive page https://shelah.logic.at/papers/526/ (a JSTOR scan, 1 cover page + pp. 549–562) |
| Preprint, author archive | "Version 1994-11-04_10" on the same archive page | same title and authors | `...-ShelahArchive-version-1994-11-04.pdf`: identified only (same date and opening text as the arXiv TeX); not compared line by line |

Title, first author and year agree for both identifiers. The arXiv preprint was never
updated, so it is the 1994 text, not the journal text.

**Read depth.** arXiv version: full text, Sections 1 to 4, read in the TeX source,
page numbers checked in the PDF. Published version: Sections 1 and 4 in full
(pp. 550, 558–562), Section 2 pp. 551 and 555–556 (Defs 2.1.1, 2.3.1, 2.4.1, Thm
2.3.1, Lemmas 2.4.1, 2.4.2, Thm 2.4.1), Thm 3.1 on p. 556. Not read in the published
version: pp. 552–554 (cycles, red and green vertices) and the probabilistic proof on
pp. 556–558.

**The two versions differ in substance in Section 4.** The numbering of the items on
this sheet is the same in both. The statements of Lemmas 4.2, 4.5, 4.6 and the proofs
of Lemma 4.2 and Thm 4.1 differ, and so does the variable-to-meagerness ratio (Section
5 below). The published acknowledgment (p. 551) adds that "Eric Rosen and Michael
Taitslin and a referee helped to debug the paper."

## 2. Locations

| Item | arXiv PDF page (of 15) | Published page |
| --- | --- | --- |
| Def 2.1.1 | 3 | 551 |
| Def 2.3.1 | 7 | 555 |
| Thm 3.1 | 9 | 556 |
| Defs 4.1, 4.2 | 11 | 558 |
| Def 4.3, Lemma 4.1, Lemma 4.2 | 12 | 559 |
| Defs 4.4, 4.5 | 13 | 560 |
| Lemma 4.5 | 14 | 561 |
| Thm 4.1 | 15 | 561–562 |

## 3. Background used by the statements

**Logic (Section 1, both versions).** $L^\omega_{\infty,\omega}$: infinitary logic,
arbitrary conjunctions and disjunctions of sets of formulas with finitely many
variables in total. Counting quantifiers $(\exists 2x), (\exists 3x),\dots$ ("there
are at least $m$"). $L^k_{\infty,\omega}$ and its counting extension use at most $k$
variables. Notation: arXiv writes $L^k_{\infty,\omega}(C)$; the journal writes
$L^k_{\infty,\omega}+C$. Below: $C^k$ for either.

**Game and Thm 1.1 (attributed to Immerman and Lander).** The counting pebble game
with $k$ pairs of pebbles: Spoiler picks a set on one side, Duplicator a set of the
same size on the other, Spoiler pebbles an element of Duplicator's set, Duplicator
pebbles an element of Spoiler's set; pebbles must define a partial isomorphism.
Thm 1.1: if Duplicator wins, no $C^k$ sentence distinguishes the two sides.
- arXiv: game $G^k(A,B)$ from the empty position only; Thm 1.1 for sentences. The
  arXiv text says "Spoiler wins a play of the game if the number of rounds in the
  play is infinite"; this is a slip (the journal: Duplicator wins infinite plays).
- Published (p. 550): game $G^k(A,a_1,\dots,a_l;B,b_1,\dots,b_l)$ with $l\le k$
  pebble pairs placed at the start; Thm 1.1 for formulas
  $\varphi(v_1,\dots,v_l)$ and the pairs $(A,\bar a)$, $(B,\bar b)$. The converse is
  noted and not used.

**Hypergraphs (Section 2.1).** A hypergraph is $H=(U,T)$, $U$ nonempty, $T$ a set of
3-element subsets of $U$ (so 3-uniform by definition). For nonempty $X\subseteq U$,
the weight $[X]$ is the number of hyperedges $h\subseteq X$; $\|X\|$ is the
cardinality.

**Attraction (Def 2.4.1).** $X$ attracts $y$ if $\{x_1,x_2,y\}$ is a hyperedge for some
$x_1,x_2\in X$. $X$ is closed if it contains everything it attracts; $\bar X$ is the
least closed superset.
- Lemma 2.4.1 (both): in an $l$-meager hypergraph, $\|X\|=k\le l$ implies
  $\|\bar X\|<2k$.
- Lemma 2.4.2 and Thm 2.4.1: arXiv states them for a **$2k$-meager** hypergraph;
  the journal for a **$k$-meager** one. Thm 2.4.1 (journal, p. 556): if
  $\|X\|<k$ in a $k$-meager hypergraph, $z_0\notin\bar X$, $Y=\bar X\cup\{z_0\}$,
  $Z=\bar Y$, $p=\|Z-Y\|$, then $p<k$ and $Z-Y$ has an ordering $z_1,\dots,z_p$ in
  which each $z_j$ is attracted by $Y\cup\{z_i: i<j\}$ through a **unique**
  hyperedge $h_j$.

## 4. The listed items

### Def 2.1.1 (dense, $l$-meager). Section 2.1. Read: full text, both versions.
A vertex set $X$ is *dense* if $\|X\|\le 2[X]$. A hypergraph is *$l$-meager* if it
has no dense vertex set of cardinality $\le 2l$. Identical in both versions. The
empty set is implicitly excluded ($[X]$ is defined for nonempty $X$). Since
$l$-meager forbids dense sets up to size $2l$, $2k$-meager implies $k$-meager.

### Def 2.3.1 (odd). Section 2.3. Read: full text, both versions.
A hypergraph is *odd* if for every nonempty vertex set $X$ some hyperedge $h$ has
$\|h\cap X\|$ odd. Identical in both versions.

### Thm 3.1 (existence). Section 3. Read: statement in both versions; proof in the arXiv version only.
For all integers $l\ge 2$ and $N>0$ there is an odd $l$-meager hypergraph of
cardinality $>N$. The exact-size claim is a remark, not proved: arXiv "there exists
an odd $l$-meager hypergraph of cardinality precisely $N$"; journal "for every
$l\ge2$ and every sufficiently large $N$ ... precisely $N$"; both add "we do not need
the stronger result". Proof: a random 3-uniform hypergraph with edge probability
$n^{-2+\varepsilon}$, $\varepsilon<1/(2l+3)$, then deletion of the red vertices (the
vertices of minimal dense sets of size $\le 2l$), via Thm 2.3.1.

### Def 4.1 (1-multipede). Section 4. Read: full text, both versions.
A directed graph $(U,E)$ with $D(E)\cap R(E)=\emptyset$, $D(E)\cup R(E)=U$, every
element of $D(E)$ with exactly one outgoing edge, every element of $R(E)$ with
exactly two incoming edges. If $xEy$, $x$ is a *foot* of $y$ and $y=S(x)$ is the
*segment* of $x$; $S(y)=y$ for a segment; $S(X)=\{S(x):x\in X\}$.

### Def 4.2 ($2^-$-multipede). Read: full text, both versions.
A structure $(U,E,T)$: $(U,E)$ a 1-multipede and $(U,T)$ a hypergraph on the whole
universe in which every hyperedge consists either of segments only or of feet only,
and for every foot hyperedge $h$, $S(h)$ is a hyperedge. (So a foot hyperedge has
feet of three distinct segments forming a segment hyperedge.) For a segment hyperedge
$X$, a *slave* is a 3-element foot set $A$ with $S(A)=X$; it is *positive* if
$A\in T$, else *negative*. Two slaves are *equivalent* if equal or one arises from
the other by swapping the feet of two segments; the 8 slaves of $X$ fall into two
classes of 4.

### Def 4.3 (2-multipede; odd). Read: full text, both versions.
A $2^-$-multipede in which, for every segment hyperedge $X$, exactly four slaves of
$X$ are positive and these four are equivalent (so the positive slaves form one of
the two classes). A 2-multipede is *odd* if its segment hypergraph $(R(E),T)$ is
odd.

### Lemma 4.1. Read: full text, both versions (identical).
Hypothesis: $M$ an odd 2-multipede, $\theta$ an automorphism of $M$ fixing every
segment. Conclusion: $\theta$ fixes every foot. Proof: let $X$ be the set of segments
whose feet $\theta$ swaps; if $X\ne\emptyset$, oddness gives a segment hyperedge $h$
with $\|h\cap X\|$ odd, and $\theta$ maps the positive slaves of $h$ to negative ones.

### Lemma 4.2. Read: full text, both versions, with proof.
**Journal version (p. 559), the one to cite.** Hypotheses: $k\ge1$; $M$ a
**$k$-meager** 2-multipede (oddness not assumed); $\Upsilon$ the vocabulary of $M$
extended by one individual constant for each segment of $M$. Conclusion: for every
segment $x$ of $M$ with feet $a,b$, and every $\Upsilon$-formula $\varphi(v)$ of
$L^k_{\infty,\omega}+C$ with one free variable, $M\models\varphi(a)$ iff
$M\models\varphi(b)$. Wording: "No $\Upsilon$-formula $\varphi(v)$ in
$L^k_{\infty,\omega}+C$ distinguishes between the two feet of any segment of $M$"
(Gurevich and Shelah 1996, p. 559).

**arXiv version (PDF p. 12).** First line: "Let $M$ is a $2k$-meager $2$-multipede
and $\Upsilon$ be the extension of the vocabulary of $M$ by means of individual
constants for every segment of $M$." Conclusion: no $L^k_{\infty,\omega}(C)$
**sentence** in $\Upsilon$ distinguishes $M$ from the 2-multipede $N$ "obtained from
$M$ by permuting the feet of one segment", explained as: pick a segment $x$ and, for
every segment hyperedge $h\ni x$, exchange the positive and negative slaves of $h$.

**[derived here] The arXiv statement holds trivially.** Let $\sigma$ swap the two
feet of $x$ and fix all else. $\sigma$ preserves $E$ and the segment hyperedges, and
maps each slave of a hyperedge $h\ni x$ into the other class. So $\sigma(M)=N$, and
$\sigma$ is an isomorphism $M\to N$ that fixes every segment, hence an isomorphism of
$\Upsilon$-structures. No sentence of any logic distinguishes them. The content of
the arXiv proof (the Duplicator strategy) is stronger than the arXiv statement; the
journal statement records that content.

**Proof (journal).** A set of segments and feet is *replete* if it contains a foot
iff it contains its segment; *closed* if replete and its segments form a closed set
(Def 2.4.1). A partial automorphism over $M$ is *regular* if it fixes segments and
maps each foot to a foot of the same segment; *safe* if it has a regular extension
to the closure of its domain. Claim 4.1: if $\alpha$ is safe, $D(\alpha)$ is replete
and $\|S(D(\alpha))\|\le k$, the regular extension $\bar\alpha$ to the closure is
unique (feet of newly attracted segments are forced by the positive slave of the
attracting hyperedge). Claim 4.2: if moreover $\|S(D(\alpha))\|<k$, then for every
element $a$ outside the closure there is a safe extension to the repletion of
$D(\alpha)\cup\{a\}$ fixing $a$ (Thm 2.4.1: each new segment is attracted through a
unique hyperedge, which fixes its feet without conflict). Main argument: by Thm 1.1
it suffices that Duplicator wins $G^k(M,a;M,b)$. The start $a\mapsto b$ is safe.
Duplicator keeps the pebbles a safe partial automorphism. Against a set $V$ she plays
$f(V)$, where $f=\bar\alpha$ on the closure of the repletion of the pebbled set and
$f=\mathrm{id}$ elsewhere; $f$ is a bijection of the universe, so the sizes match.

### Def 4.4 (3-multipede). Read: full text, both versions.
A 2-multipede with a linear order $<$ on its segments.

### Def 4.5 (4-multipede; odd; $l$-meager). Read: full text, both versions.
A 3-multipede plus a disjoint set $V$ of *super-segments* and a relation
$\varepsilon$ such that every set of segments is represented by exactly one
$y\in V$ ($x\in X\leftrightarrow x\,\varepsilon\,y$ for all segments $x$). arXiv
skips the details; the journal (p. 560) gives conditions 1 to 3. Odd and $l$-meager
refer to the segment hypergraph.

### Lemma 4.5. Read: full text, both versions.
- Journal (p. 561): $M$ a $k$-meager 4-multipede, **no constants**. No formula
  $\varphi(v)$ of $L^k_{\infty,\omega}+C$ distinguishes the two feet of any segment.
  The proof is that of Lemma 4.2; a super-segment is always left fixed.
- arXiv (p. 14): $M$ a $2k$-meager 4-multipede, constants for all segments; no
  sentence distinguishes $M$ from $N$ (one segment's feet permuted). Trivial for the
  same reason as arXiv Lemma 4.2.

### Thm 4.1. Read: full text, both versions.
There is a finitely axiomatizable class of rigid structures on which no sentence of
$L^\omega_{\infty,\omega}$ with counting defines a linear order. ("Sentence" is the
paper's word for a formula with two free variables.) Class: odd 4-multipedes. It is
finitely axiomatizable (Lemma 4.3) and rigid (Lemma 4.4, via Lemma 4.1).

How Lemma 4.2 is used:
- **Journal.** Lemma 4.2 → Lemma 4.5 (4-multipedes) → Lemma 4.6: no $C^k$ formula
  $\varphi(v_1,v_2)$ defines a linear order on any $k$-meager 4-multipede. Proof: if
  it did, $\psi(v_1)=\exists v_2[\varphi(v_1,v_2)\wedge\exists v_3(E(v_1,v_3)\wedge
  E(v_2,v_3))]$, with $v_3$ reused from $\varphi$, picks the first foot of each
  segment and so distinguishes the two feet, against Lemma 4.5. Thm 3.1 then gives
  odd $l$-meager 4-multipedes for every $l$.
- **arXiv.** The proof cites "Lemma 4.7", which does not exist; it means Lemma 4.6:
  there is $j$ such that no $C^k$ formula defines a linear order on any
  $2(j+k)$-meager 4-multipede. That proof expands $M$ by constants for **all**
  elements, takes a $j$-variable sentence $\psi_N$ describing the ordered expansion
  up to isomorphism (citing Hella, Kolaitis, Luosto 1994), replaces $<$ by
  $\varphi$, and says "This contradicts the preceding lemma".
- **[derived here] The arXiv step does not close as written.** Lemma 4.5 (arXiv)
  provides constants for segments only. With constants for feet, $M'$ and $N'$ are
  told apart by an atomic sentence. With constants for segments only, $M_\Upsilon\cong
  N_\Upsilon$, so a sentence that describes $M_\Upsilon$ up to isomorphism yields no
  contradiction. The journal replaced this argument by the one above.

## 5. Lemma 4.2 settled (dispatch item 4)

1. **Exact statement, first line included.** Journal: "Let $M$ be a $k$-meager
   2-multipede and $\Upsilon$ be the extension of the vocabulary of $M$ by means of
   individual constants for every segment of $M$." arXiv: the same with "is" for
   "be" and "$2k$-meager". The rest is in Section 4 above.
2. **The constants.** One constant symbol per segment of $M$, interpreted as that
   segment. The game is played on $M$ against itself, so both sides interpret them
   alike. They cost nothing in the proof, because every partial automorphism
   Duplicator uses is regular and fixes every segment. The paper does not say why
   they are there. **[derived here]** They make the lemma hold even when every
   segment is nameable, as in 3- and 4-multipedes, where the order on segments
   names them; Lemma 4.5 (journal) drops the constants because the order and the
   super-segments do that job.
3. **The logic.** $L^k_{\infty,\omega}$ with counting quantifiers: at most $k$
   variables, infinitary conjunctions and disjunctions allowed, in the vocabulary
   $\Upsilon$. In the journal version, formulas have one free variable $v$, which
   counts among the $k$ (one pebble pair starts on $a,b$).
4. **Variables and meagerness.** Journal: $k$ variables, $k$-meager (no dense set of
   size $\le 2k$). arXiv: $k$ variables, $2k$-meager (none of size $\le 4k$).
   Section 2.4 changes to match. **[derived here]** A $2k$-meager multipede, as in
   E2 step 1, meets the hypothesis of both versions, since $2k$-meager implies
   $k$-meager.
5. **What is indistinguishable.** Journal: the expansions $(M_\Upsilon,a)$ and
   $(M_\Upsilon,b)$, for the two feet $a,b$ of any one segment. arXiv: the
   structures $M_\Upsilon$ and $N_\Upsilon$, which are isomorphic (Section 4 above).
6. **Use in Thm 4.1.** Through Lemma 4.5 and Lemma 4.6, as in Section 4.
7. **Counting.** It is inside the lemma, for the same multipedes. It is handled by
   the bijective form of the game: Duplicator answers Spoiler's set $V$ with $f(V)$,
   where $f$ is a bijection of the universe ($\bar\alpha$ on a closed set, the
   identity elsewhere). There is no separate argument for counting and no other kind
   of multipede.

## 6. Defects of the text noted on reading

- arXiv: "Let $M$ is" (both Lemmas 4.2, 4.5); Spoiler wins infinite plays (Section
  1); in Claim 4.1's proof $Z_{i-1}=Y\cap\{y_i\}$ for
  $Z_{j-1}=Y\cup\{z_i:i<j\}$; in Claim 4.2 "cardinality $<n$" ($n$ undefined;
  read $<k$), "$1\le j\le k$" (read $\le p$), "$y_j$" (read $z_j$); "Now use the
  previous Lemma" (read Claim 4.2); Lemma 4.5's proof cites "Theorem 4.1", "Lemma
  4.2", "Lemma 4.3" for Lemma 4.2's proof and Claims 4.1, 4.2; Thm 4.1 cites
  "Lemma 4.7". **[derived here]** arXiv Claim 4.1 (uniqueness) fails when the domain
  contains a segment without its feet: both maps on that segment's feet are regular.
  The journal adds the hypothesis "replete", which removes this.
- Journal: Lemma 4.5's proof still says "the proof of Theorem 4.1" for Lemma 4.2;
  Thm 4.1's proof says "odd $l$-meager 4-hypergraph" (read hypergraph); Thm 4.1 says
  "sentence" for a formula with two free variables.
- None of these affects the statements on this sheet once corrected as indicated.

## 7. Check of `STATE.md` E2 against the text

| E2 item | Text | Difference |
| --- | --- | --- |
| odd (Def 2.3.1) | Def 2.3.1 | none ("3-uniform" is part of the paper's definition of hypergraph) |
| dense, $l$-meager (Def 2.1.1) | Def 2.1.1 | none (nonempty $X$ implicit) |
| Thm 3.1, "of every large size" | Thm 3.1 proves size $>N$ for every $N$, $l\ge2$ | exact sizes are an unproved remark; Prop U needs existence only |
| 2-multipede (Defs 4.1–4.3) | Defs 4.1–4.3 | E2 omits that $T$ lives on the whole universe, that a hyperedge is all segments or all feet, that a foot triple can be a hyperedge only over a segment hyperedge, and $E$ as the foot-to-segment relation (two feet per segment). Content otherwise right. |
| Lemma 4.1 | Lemma 4.1 | none |
| "Oddness makes the incidence map injective" (step 1) | not in the paper | the paper uses the same fact inside the proof of Lemma 4.1; the linear-algebra form is E2's |
| "standard form" (step 1) | not in the paper | the paper allows any admissible choice of positive slaves (Thm 4.1's proof) |
| Step 4 as "Lemma 4.2" | arXiv Lemma 4.2, word for word in content | The journal Lemma 4.2 differs: one free variable, $k$-meager. See the verdict. |
| Source line "arXiv math/9411236" | the arXiv text is the unrevised 1994 preprint | Lemma 4.2 must be cited from the journal version |

## 8. Verdict on step 4 of Proposition U

**Yes after these changes.** As written, step 4 cites the arXiv statement: no
*sentence* distinguishes $M_\Upsilon$ from $N_\Upsilon$. That statement is trivially
true ($M_\Upsilon\cong N_\Upsilon$). A formula $\psi(v)$ that separates the two feet is
not such a sentence. So step 4's conclusion does not follow from the lemma as E2
states it. It follows from the journal statement.

- **Change 1.** Cite Lemma 4.2 of the journal version (J. Symbolic Logic 61 (1996),
  p. 559, doi 10.2307/2275675), and state it as: for a $k$-meager 2-multipede
  with constants for all segments, no formula $\varphi(v)$ of
  $L^k_{\infty,\omega}$ with counting distinguishes the two feet of any segment.
  Drop "sentence" and "the multipede obtained by permuting the feet".
- **Change 2.** Fix $k$ as the number of variables of the formula $\psi(v)$ on
  multipedes obtained by composing the solvability formula with the interpretation
  of $\Sigma(M)+[z_v=1]$ in $(M,v)$, the free variable $v$ included. It is not the
  variable count of the solvability formula. The hypergraph must be $k$-meager for
  this $k$. Step 1's "$2k$-meager" is then harmless but more than needed. This is
  audit point (b) and belongs to T-02.
- **Change 3.** Spell out the inference. In standard form the unique solution sets
  $z_{(s,0)}=1$ and $z_{(s,1)}=0$, so $\psi((s,0))$ holds and $\psi((s,1))$ fails for
  every segment $s$. That contradicts the lemma. For "defines the solution", use
  $\chi(v)$: "$z_v=1$ in the solution". The lemma needs neither oddness nor standard
  form. Steps 2 and 3 need them, for uniqueness and existence of the solution.
- **Change 4.** For FPC, add the fact that every FPC formula is equivalent on finite
  structures to a formula of $L^k_{\infty,\omega}$ with counting for some $k$. This
  is not in this paper. It needs its own source in T-02.

## 9. Other points bearing on Proposition U and audit point (c)

- The paper says nothing about linear equation systems, solvability or orientations.
  Its nearest statements are three. Lemma 4.1 is the uniqueness mechanism of step 2.
  Journal Lemma 4.2 is the core of step 4. Lemma 4.6 uses the same move as step 4: a
  formula that picks one foot per segment contradicts the lemma.
- **[derived here]** For multipedes, the "no formula defines the solution" half of U
  is: no $C^k$ formula is true of exactly one foot of each segment of a $k$-meager
  2-multipede. That is an immediate consequence of journal Lemma 4.2, and the paper
  does not state it. The search for U in other sources is T-05. This sheet makes no
  claim about it.
- **[derived here]** Journal Lemma 4.5 covers 4-multipedes, where segments are
  linearly ordered and all sets of segments are elements. Lemma 4.2 with constants
  for all segments does the same for 2-multipedes. So the FPC entry of row 2 of E2's
  table appears to hold even when the segments, that is the pairs
  $\{z_f,z_{f'}\}$, are linearly ordered. That bears on E2's CPT entry "definable
  when segments are linearly ordered" and on Q3. T-02 should check it.
