# T-01. Statement sheet: Gurevich and Shelah, On finite rigid structures

Scout runs 1 and 2 of 7 Dec 2026. Run 2 revised this sheet after the first audit
(`ledger/2026-12-07-T-01-auditor-1.md`). See the last section.

**Status by part.**
- Sourced: the statements of the listed items, as read in the full text.
- Derived: every passage marked **[derived here]**. These are arguments of these
  runs, not statements of the paper. They are unaudited.
- Derived: the verdict on step 4 (Section 8), as a whole.

## 1. The source and its two versions

| Version | Identifier | Resolved to | Copy read (in `sources/pdf/`) |
| --- | --- | --- | --- |
| Preprint | arXiv math/9411236, v1 only, submitted 15 Nov 1994 | "On finite rigid structures", Yuri Gurevich, Saharon Shelah; arXiv journal ref. J. Symbolic Logic 61 (1996) 549–562 | `Gurevich-Shelah-1996-finite-rigid-structures-arXiv-math9411236.pdf` (15 pp.) and its TeX source `...-arXiv-math9411236-source.tex` (file `526.tex`, dated 4 Nov 1994) |
| Published | doi 10.2307/2275675 | Crossref: "On finite rigid structures", first author Yuri Gurevich, J. Symbolic Logic 61(2), June 1996, pp. 549–562, Cambridge University Press | `Gurevich-Shelah-1996-finite-rigid-structures-JSL-published-ShelahArchive.pdf`: the PDF labelled "published version" on the author archive page https://shelah.logic.at/papers/526/ (a JSTOR scan, 1 cover page + pp. 549–562) |
| Preprint, author archive | "Version 1994-11-04_10 (15p)" on the same archive page | same title and authors | `...-ShelahArchive-version-1994-11-04.pdf`, 15 pages. Its text layer has the arXiv wording: Claims 4.1 and 4.2 on its p. 12 were checked ("cardinality $<n$"). The auditor also found "Let M is a 2k-meager" and "By Lemma 4.7". It was not compared line by line. |

Title, first author and year agree for both identifiers. The arXiv preprint was never
updated, so it is the 1994 text, not the journal text. Page 549 of the journal copy
says "Received August 23, 1994; revised April 25, 1995".

**Volume misprint.** The printed head of p. 549 reads "Volume 62, Number 2, June
1996". Three other records give volume 61: Crossref, the copyright line on the same
page ("0022-4812/96/6102-0010"), and the arXiv journal reference. Cite volume 61.

**Read depth.**
- arXiv version: full text, Sections 1 to 4, in the TeX source. Page numbers were
  checked in the PDF.
- Journal version, read on page images:
  - Section 1 in full, pp. 549–551, read in both runs.
  - Section 2: p. 551 (Defs 2.1.1, 2.1.2, 2.2.1–2.2.3), p. 555 (Def 2.3.1, Thm
    2.3.1, Def 2.4.1, Lemmas 2.4.1, 2.4.2), p. 556 (Thm 2.4.1).
  - Section 3: p. 556 (Thm 3.1) and p. 558 (end of its proof).
  - Section 4 in full, pp. 558–562, read in both runs.
- Not read by the scout in the journal version: pp. 552–554 (cycles; red and green
  vertices) and p. 557 (probabilistic estimates). The auditor read pp. 552–554 and
  found nothing there that changes this sheet.

**Differences between the versions.** These were found on the pages read. This is
not a full line-by-line collation: pp. 552–554 and 557 were not compared. The
numbering of the items on this sheet is the same in both versions.
- Section 1. The journal game starts from $l\le k$ pebbled pairs, and its Thm 1.1 is
  for formulas with free variables. Duplicator wins infinite plays; the arXiv text
  says Spoiler does. P. 549 adds the remark on FO+FP quoted in Section 3.
- Thm 2.3.1, condition 4. The journal adds $h_1\cap h_2=\{x\}$ (p. 555; arXiv TeX
  ll. 482–484 has only $h_1\cap X=h_2\cap X=\{x\}$).
- Lemma 2.4.2 and Thm 2.4.1: $2k$-meager in arXiv, $k$-meager in the journal.
- Thm 3.1, the remark after it: "precisely $N$" in arXiv; "every sufficiently large
  $N$ ... precisely $N$" in the journal.
- Lemmas 4.2, 4.5, 4.6 differ in statement. The proofs of Lemma 4.2 and Thm 4.1
  differ too.
- Def 4.5 gets three explicit conditions in the journal. The journal proof of Lemma
  4.3 adds that oddness is first-order expressible using super-segments.
- Proof of Thm 4.2: $2k$-meager in arXiv (TeX ll. 994–995), $k$-meager in the
  journal (p. 562). The journal adds "By Lemma 4.4, every model of $\varphi$ is
  rigid".
- The journal acknowledgment (p. 551) adds: "Eric Rosen and Michael Taitslin and a
  referee helped to debug the paper."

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

**Logic (Section 1, both versions).** $L^\omega_{\infty,\omega}$ is infinitary logic.
It allows conjunctions and disjunctions of arbitrary sets of formulas, provided the
total number of variables is finite. The counting quantifiers are $(\exists 2x),
(\exists 3x),\dots$. $L^k_{\infty,\omega}$ and its counting extension use at most $k$
variables. arXiv writes $L^k_{\infty,\omega}(C)$; the journal writes
$L^k_{\infty,\omega}+C$. Below, $C^k$ means either. On p. 549 the journal remarks: "It
is well-known that every global relation definable in FO+FP is definable in
$L^\omega_{\infty,\omega}$." That remark is about the logic without counting. The
paper states no counting analogue.

**Game and Thm 1.1 (attributed to Immerman and Lander, reference [3] / [IL]).**
- Scope. Both versions define the game only for "structures of the same purely
  relational vocabulary" (journal p. 550; arXiv TeX ll. 118–119). Thm 1.1 is stated
  for that game.
- A round. Spoiler picks a nonempty set on one side. Duplicator picks a set of the
  same size on the other side. Spoiler pebbles an element of Duplicator's set, and
  Duplicator pebbles an element of Spoiler's set.
- Positions. The pebbles must define a partial isomorphism. This includes the
  condition that two pebbles cover the same element on one side iff their twins do
  on the other.
- arXiv version. The game $G^k(A,B)$ starts from the empty position, and Thm 1.1 is
  for sentences. The text says that Spoiler wins infinite plays, a slip.
- Journal version (p. 550). The game is $G^k(A,a_1,\dots,a_l;B,b_1,\dots,b_l)$, with
  $l\le k$ pebble pairs on the board at the start. "$A$ and $B$ may be the same
  structure." Duplicator wins infinite plays. Thm 1.1: "No sentence
  $\varphi(v_1,\dots,v_l)$ in $L^k_{\infty,\omega}+C$ distinguishes between
  $(A,a_1,\dots,a_l)$ and $(B,b_1,\dots,b_l)$ if Duplicator has a winning strategy in
  the game $G^k(A,a_1,\dots,a_l;B,b_1,\dots,b_l)$." The paper calls $\varphi$ a
  sentence although it has free variables. The converse is noted and not used.

**Hypergraphs (Section 2.1).** A hypergraph is $H=(U,T)$, with $U$ nonempty and $T$ a
set of 3-element subsets of $U$, so it is 3-uniform by definition. For nonempty
$X\subseteq U$, the weight $[X]$ is the number of hyperedges $h\subseteq X$, and
$\|X\|$ is the cardinality of $X$.

**Attraction (Def 2.4.1).** $X$ attracts $y$ if $\{x_1,x_2,y\}$ is a hyperedge for some
$x_1,x_2\in X$. $X$ is closed if it contains everything it attracts. $\bar X$ is the
least closed superset of $X$.
- Lemma 2.4.1 (both versions): in an $l$-meager hypergraph, $\|X\|=k\le l$ implies
  $\|\bar X\|<2k$.
- Lemma 2.4.2 and Thm 2.4.1: arXiv states them for a $2k$-meager hypergraph, the
  journal for a $k$-meager one.
- Thm 2.4.1 (journal, p. 556). Hypotheses: $\|X\|<k$ in a $k$-meager hypergraph,
  $z_0\notin\bar X$, $Y=\bar X\cup\{z_0\}$, $Z=\bar Y$, $p=\|Z-Y\|$. Conclusion:
  $p<k$, and $Z-Y$ has an ordering $z_1,\dots,z_p$ in which each $z_j$ is attracted
  by $Y\cup\{z_i: i<j\}$ through a unique hyperedge $h_j$.

## 4. The listed items

### Def 2.1.1 (dense, $l$-meager). Section 2.1. Read: full text, both versions.
A vertex set $X$ is *dense* if $\|X\|\le 2[X]$. A hypergraph is *$l$-meager* if it
has no dense vertex set of cardinality $\le 2l$. The two versions agree. The empty
set is implicitly excluded, since $[X]$ is defined for nonempty $X$ only. Since
$l$-meager forbids dense sets up to size $2l$, a $2k$-meager hypergraph is $k$-meager.
The paper defines "$l$-meager" for hypergraphs here and for 4-multipedes (p. 561). It
does not define it for 2-multipedes (see Lemma 4.2 below).

### Def 2.3.1 (odd). Section 2.3. Read: full text, both versions.
A hypergraph is *odd* if, for every nonempty vertex set $X$, some hyperedge $h$ has
$\|h\cap X\|$ odd. The two versions agree.

### Thm 3.1 (existence). Section 3. Read: statement in both versions; proof in the arXiv version only.
For all integers $l\ge 2$ and $N>0$ there is an odd $l$-meager hypergraph of
cardinality $>N$.

The exact-size claim is a remark and is not proved. arXiv: "there exists an odd
$l$-meager hypergraph of cardinality precisely $N$". Journal: "for every $l\ge2$ and
every sufficiently large $N$ ... precisely $N$". Both add that "we do not need the
stronger result".

Proof: take a random 3-uniform hypergraph with edge probability $n^{-2+\varepsilon}$,
where $\varepsilon<1/(2l+3)$. Then delete the red vertices, the vertices of minimal
dense sets of size $\le 2l$, using Thm 2.3.1.

### Def 4.1 (1-multipede). Section 4. Read: full text, both versions.
A 1-multipede is a directed graph $(U,E)$ with these properties:
- $D(E)\cap R(E)=\emptyset$ and $D(E)\cup R(E)=U$;
- every element of $D(E)$ has exactly one outgoing edge;
- every element of $R(E)$ has exactly two incoming edges.

If $xEy$, then $x$ is a *foot* of $y$ and $y=S(x)$ is the *segment* of $x$. For a
segment $y$, $S(y)=y$, and $S(X)=\{S(x):x\in X\}$.

### Def 4.2 ($2^-$-multipede). Read: full text, both versions.
A $2^-$-multipede is a structure $(U,E,T)$ with these properties:
- $(U,E)$ is a 1-multipede;
- $(U,T)$ is a hypergraph on the whole universe;
- every hyperedge consists of segments only or of feet only;
- for every foot hyperedge $h$, $S(h)$ is a hyperedge.

So a foot hyperedge consists of feet of three distinct segments, and those segments
form a segment hyperedge.

Slaves. For a segment hyperedge $X$, a *slave* is a 3-element foot set $A$ with
$S(A)=X$. It is *positive* if $A\in T$ and *negative* otherwise. Two slaves are
*equivalent* if they are equal or one arises from the other by swapping the feet of
two segments. The 8 slaves of $X$ fall into two classes of 4.

### Def 4.3 (2-multipede; odd). Read: full text, both versions.
A 2-multipede is a $2^-$-multipede in which, for every segment hyperedge $X$,
exactly four slaves of $X$ are positive and these four are equivalent. So the
positive slaves form one of the two classes. A 2-multipede is *odd* if its segment
hypergraph $(R(E),T)$ is odd (journal p. 559; TeX l. 756).

### Lemma 4.1. Read: full text, both versions (identical).
Hypotheses: $M$ is an odd 2-multipede, and $\theta$ is an automorphism of $M$ that
fixes every segment. Conclusion: $\theta$ fixes every foot.

Proof: let $X$ be the set of segments whose feet $\theta$ swaps. If $X\ne\emptyset$,
oddness gives a segment hyperedge $h$ with $\|h\cap X\|$ odd. Then $\theta$ maps the
positive slaves of $h$ to negative ones, which is impossible for an automorphism.

### Lemma 4.2. Read: full text, both versions, with proof.
**Journal version (p. 559), the one to cite.** The hypotheses of the source:
- $M$ is a "$k$-meager 2-multipede". The term is undefined (see below).
- $\Upsilon$ is the vocabulary of $M$ extended by one individual constant for each
  segment of $M$.
- Oddness is not assumed.
- The sheet adds $k\ge1$. This is the sheet's own hypothesis, not the source's.

Conclusion: for every segment $x$ of $M$ with feet $a,b$, and every
$\Upsilon$-formula $\varphi(v)$ of $L^k_{\infty,\omega}+C$ with one free variable,
$M\models\varphi(a)$ iff $M\models\varphi(b)$.

Wording: "No $\Upsilon$-formula $\varphi(v)$ in $L^k_{\infty,\omega}+C$
distinguishes between the two feet of any segment of $M$" (Gurevich and Shelah 1996,
p. 559).

**arXiv version (PDF p. 12).** First line: "Let $M$ is a $2k$-meager $2$-multipede
and $\Upsilon$ be the extension of the vocabulary of $M$ by means of individual
constants for every segment of $M$." Conclusion: no $L^k_{\infty,\omega}(C)$
**sentence** in $\Upsilon$ distinguishes $M$ from the 2-multipede $N$ "obtained from
$M$ by permuting the feet of one segment". The paper explains $N$ as follows: pick a
segment $x$, and for every segment hyperedge $h\ni x$ exchange the positive and the
negative slaves of $h$.

**"$k$-meager 2-multipede" is not defined in the paper.** The paper defines
"$l$-meager" for hypergraphs (Def 2.1.1) and for 4-multipedes ("if the hypergraph of
segments is so", journal p. 561; TeX l. 915). It defines "odd" for 2-multipedes
through the segment hypergraph (p. 559; TeX l. 756). It never defines "$l$-meager"
for 2-multipedes. This was checked against every occurrence of "meager" in the TeX
source and on journal pp. 558–559.

**[derived here]** The whole-hypergraph reading of "$k$-meager" is vacuous for
$k\ge3$. Read on the whole hypergraph $(U,T)$, the hypothesis fails as soon as there
is a segment hyperedge:
- The six feet over a segment hyperedge contain its four positive slaves.
- That set has weight at least 4 and cardinality $6\le 2\cdot 4$, so it is dense.
- Its size $6$ is at most $2k$ when $k\ge3$.

The proof works only with the segment hypergraph. It takes closures of the segments
of a set (Def 2.4.1) and applies Lemma 2.4.2 and Thm 2.4.1 to sets of segments. The
reading consistent with the proof, and with the paper's definitions for odd
2-multipedes and $l$-meager 4-multipedes, is this: a 2-multipede is $k$-meager iff
its segment hypergraph is $k$-meager. This is the repository's reading, not the
paper's.

**[derived here] The arXiv statement holds trivially.**
- Let $\sigma$ swap the two feet of $x$ and fix every other element.
- $\sigma$ preserves $E$ and the segment hyperedges.
- Each slave of a hyperedge $h\ni x$ contains exactly one foot of $x$, so $\sigma$
  moves it into the other class.
- Hence $\sigma(M)=N$, and $\sigma$ is an isomorphism $M\to N$ that fixes every
  segment. It is therefore an isomorphism of $\Upsilon$-structures, and no sentence
  of any logic distinguishes the two.

The auditor confirmed this and checked it by computation
(`checks/audit_T-01_multipede_checks.py`, check A).

**Proof (journal, pp. 559–560), as written.**
- Definitions. A set of segments and feet is *replete* if it contains a foot iff it
  contains the foot's segment. It is *closed* if it is replete and its segments form
  a closed set (Def 2.4.1). A partial automorphism over $M$ (a partial isomorphism
  from $M$ to $M$) is *regular* if it fixes segments and maps each foot to a foot of
  the same segment. It is *safe* if it has a regular extension to the closure of its
  domain.
- Claim 4.1. If $\alpha$ is safe, $D(\alpha)$ is replete and
  $\|S(D(\alpha))\|\le k$, then the regular extension $\bar\alpha$ to the closure is
  unique.
- Claim 4.2. If moreover $\|S(D(\alpha))\|<k$, then every element $a$ outside the
  closure has a safe extension of $\alpha$ to the repletion of $D(\alpha)\cup\{a\}$
  that fixes $a$. The proof uses Thm 2.4.1: each new segment is attracted through a
  unique hyperedge.
- Main argument. "By Theorem 1.1, it suffices to prove that Duplicator has a winning
  strategy in $G^k(M,a;M,b)$." The initial state $a\mapsto b$ is safe. Duplicator
  keeps the pebbles a safe partial automorphism. Against a set $V$ on the left she
  plays $\{f(y):y\in V\}$, where $f=\bar\alpha$ on the closure of the repletion of
  the pebbled set and $f(y)=y$ elsewhere.

**What the paper does not treat: the constants.** Thm 1.1 is stated for purely
relational vocabularies. $\Upsilon$ has individual constants. The proof applies Thm
1.1 to $(M,a)$ and $(M,b)$ as $\Upsilon$-structures. It never says how the constants
enter the game, and the paper does not say why they are in the statement.

**[derived here] How the gap can be closed.** The argument has three steps.
1. **Extend Thm 1.1 to constants.** Let a position be a map $\alpha$ on the pebbled
   elements. Require that $\alpha$ together with $c^A\mapsto c^B$, for every constant
   $c$, is a partial isomorphism, including the equality clause. The proof of Thm 1.1
   by induction on $\varphi$ then also covers atomic formulas with constants. This
   extension is standard, but it is not in this paper. No source for it was opened
   in these runs.
2. **The strategy meets the stronger condition.** Every map $\alpha$ that Duplicator
   uses is regular. Then $\alpha\cup\mathrm{id}_{\mathrm{Seg}}$ is a partial
   automorphism of $M$:
   - $E$ is preserved, because $\alpha$ maps a foot to a foot of the same segment.
   - Segment hyperedges are preserved, because segments are fixed.
   - Foot hyperedges contain no segment, and no hyperedge mixes feet and segments
     (Def 4.2).
   - The map is injective, because $\alpha$ is injective, keeps feet and segments
     apart, and fixes segments.
3. **Keep the constants out of the domain.** The constants must not be counted in
   $D(\alpha)$. Claims 4.1 and 4.2 need $\|S(D(\alpha))\|\le k$ and $<k$
   respectively, and the closure of the set of all segments is the whole multipede.
   With $D(\alpha)$ taken as the pebbled elements only, the paper's strategy also
   wins the game with constants.

Step 1 needs a source; steps 2 and 3 are unaudited arguments of this run.

Another route would replace each constant by a unary predicate. That route costs
extra variables (up to three per atomic formula), so it does not keep $k$.

For formulas without constants, the game $G^k(M,a;M,b)$ is played on the purely
relational structure $M$. That case lies inside the stated scope of Thm 1.1. Step 4
of Proposition U uses only this case.

### Def 4.4 (3-multipede). Read: full text, both versions.
A 3-multipede is a 2-multipede with a linear order $<$ on its segments.

### Def 4.5 (4-multipede; odd; $l$-meager). Read: full text, both versions.
A 4-multipede is a 3-multipede plus a disjoint set $V$ of *super-segments* and a
relation $\varepsilon$. Every set of segments is represented by exactly one $y\in V$:
$x\in X\leftrightarrow x\,\varepsilon\,y$ for all segments $x$. arXiv skips the
details. The journal (p. 560) gives conditions 1 to 3. A 4-multipede is odd, or
$l$-meager, if its hypergraph of segments is (journal p. 561; TeX l. 915).

### Lemma 4.5. Read: full text, both versions.
- Journal (p. 561). Hypothesis: $M$ is a $k$-meager 4-multipede, with no constants.
  Conclusion: no formula $\varphi(v)$ of $L^k_{\infty,\omega}+C$ distinguishes the
  two feet of any segment. The proof is that of Lemma 4.2, with every super-segment
  left fixed. The vocabulary $(E,T,<,\varepsilon)$ is purely relational, so Thm 1.1
  applies as stated.
- arXiv (p. 14). Hypothesis: $M$ is a $2k$-meager 4-multipede, with constants for
  all segments. Conclusion: no sentence distinguishes $M$ from $N$, the copy with one
  segment's feet permuted. **[derived here]** This holds trivially, for the same
  reason as arXiv Lemma 4.2.

### Thm 4.1. Read: full text, both versions.
Statement: there is a finitely axiomatizable class of rigid structures on which no
sentence of $L^\omega_{\infty,\omega}$ with counting defines a linear order. Here
"sentence" is the paper's word for a formula with two free variables. The class is
the odd 4-multipedes. It is finitely axiomatizable (Lemma 4.3), and its members are
rigid (Lemma 4.4, via Lemma 4.1).

How Lemma 4.2 is used:
- **Journal.** Lemma 4.2 gives Lemma 4.5 (for 4-multipedes), which gives Lemma 4.6:
  no $C^k$ formula $\varphi(v_1,v_2)$ defines a linear order on any $k$-meager
  4-multipede. Suppose one did. Let
  $\psi(v_1)=\exists v_2[\varphi(v_1,v_2)\wedge\exists v_3(E(v_1,v_3)\wedge
  E(v_2,v_3))]$, with $v_3$ reused from $\varphi$. Then $\psi$ picks the first foot
  of each segment, so it distinguishes the two feet, against Lemma 4.5. Thm 3.1 then
  gives odd $l$-meager 4-multipedes for every $l$.
- **arXiv.** The proof cites "Lemma 4.7", which does not exist; it means Lemma 4.6.
  That lemma says: there is $j$ such that no $C^k$ formula defines a linear order on
  any $2(j+k)$-meager 4-multipede. Its proof does the following:
  - it expands $M$ by constants for all elements;
  - it takes a $j$-variable sentence $\psi_N$ that describes the ordered expansion up
    to isomorphism (citing Hella, Kolaitis, Luosto 1994);
  - it replaces $<$ by $\varphi$, and says "This contradicts the preceding lemma".
- **[derived here] The arXiv step does not close as written.** arXiv Lemma 4.5
  provides constants for segments only. With constants for the feet as well, $M'$ and
  $N'$ are told apart by an atomic sentence. With constants for the segments only,
  $M_\Upsilon\cong N_\Upsilon$, so a sentence that describes $M_\Upsilon$ up to
  isomorphism gives no contradiction. The journal replaced this argument by the one
  above.

## 5. Lemma 4.2 settled (dispatch item 4)

1. **Exact statement, first line included.** Journal: "Let $M$ be a $k$-meager
   2-multipede and $\Upsilon$ be the extension of the vocabulary of $M$ by means of
   individual constants for every segment of $M$." arXiv: the same, with "is" for
   "be" and "$2k$-meager". Section 4 gives the rest.
2. **The constants.** There is one constant symbol per segment of $M$, interpreted as
   that segment. Both sides of the game are $M$, so both interpret the constants
   alike.
   - **The paper does not treat them.** It states Thm 1.1 for purely relational
     vocabularies only, applies it to $\Upsilon$, and says nothing about the
     constants in the proof or about why they are there.
   - **[derived here] The gap can be closed** as in Section 4: by Thm 1.1 for
     vocabularies with constants (unsourced), and because regular maps fix every
     segment.
   - **[derived here] A guess at their purpose.** They make the lemma cover the case
     where every segment can be named. In 3- and 4-multipedes the order on segments
     names them, and journal Lemma 4.5 drops the constants.
3. **The logic.** $L^k_{\infty,\omega}$ with counting quantifiers, in the vocabulary
   $\Upsilon$: at most $k$ variables, with infinitary conjunctions and disjunctions.
   In the journal version a formula has one free variable $v$. That variable is one
   of the $k$, since by Thm 1.1 one pebble pair starts on $a$ and $b$.
4. **Variables and meagerness.**
   - Journal: $k$ variables, $k$-meager (no dense set of size $\le 2k$).
   - arXiv: $k$ variables, $2k$-meager (no dense set of size $\le 4k$).
   - Section 2.4 of each version is stated to match.
   - In both versions "$k$-meager 2-multipede" is undefined, as shown in Section 4.
   - **[derived here]** Under the segment-hypergraph reading, a multipede over a
     $2k$-meager hypergraph, as in E2 step 1, meets the hypothesis of both versions,
     because $2k$-meager implies $k$-meager.
5. **What is indistinguishable.**
   - Journal: the expansions $(M_\Upsilon,a)$ and $(M_\Upsilon,b)$, for the two feet
     $a,b$ of any one segment.
   - arXiv: the structures $M_\Upsilon$ and $N_\Upsilon$, which are isomorphic
     (Section 4).
6. **Use in Thm 4.1.** Through Lemma 4.5 and Lemma 4.6, as in Section 4.
7. **Counting.** The source handles counting inside Lemma 4.2, for the same
   multipedes; there is no separate argument and no other kind of multipede. The
   logic is $L^k_{\infty,\omega}+C$, and the game is the set game of Section 1.
   Duplicator answers $V$ with $\{f(y):y\in V\}$.
   - **[derived here]** This answer is legal because $f$ is a bijection of the
     universe: $\bar\alpha$ is a bijection of a replete closed set, and $f$ is the
     identity elsewhere. So $\|f(V)\|=\|V\|$. The paper does not say this.

## 6. Defects of the text noted on reading

**arXiv version:**
- "Let $M$ is", in both Lemmas 4.2 and 4.5.
- Spoiler is said to win infinite plays (Section 1).
- In Claim 4.1's proof, $Z_{i-1}=Y\cap\{y_i\}$ stands for $Z_{j-1}=Y\cup\{z_i:i<j\}$.
- In Claim 4.2: "cardinality $<n$", where $n$ is undefined (read $<k$); "$1\le j\le
  k$" (read $\le p$); "$y_j$" (read $z_j$); "Now use the previous Lemma" (read Claim
  4.2).
- Lemma 4.5's proof cites "Theorem 4.1", "Lemma 4.2" and "Lemma 4.3" for Lemma 4.2's
  proof and Claims 4.1 and 4.2.
- Thm 4.1 cites "Lemma 4.7".
- **[derived here]** arXiv Claim 4.1 (uniqueness) is false as stated. If the domain
  is a single segment $\{x\}$, the closure is $x$ with its two feet. Both the
  identity and the swap of the feet are then regular extensions (auditor's check B1).
  It does not fail whenever a segment without its feet is in the domain. Example: the
  domain is a segment hyperedge $\{x,y,z\}$ with the feet of $y$ and $z$; then the
  feet of $x$ are forced (auditor's check B2). The journal adds the hypothesis that
  the domain is replete, which excludes the counterexample.

**Journal version:**
- Lemma 4.5's proof still says "the proof of Theorem 4.1" where it means Lemma 4.2.
- Thm 4.1's proof says "odd $l$-meager 4-hypergraph"; read "hypergraph".
- Thm 4.1 and Thm 1.1 say "sentence" for formulas with free variables.
- The volume number on p. 549 is misprinted (Section 1).
- Thm 1.1 is applied outside its stated scope in Lemma 4.2 (Section 4).
- "$k$-meager 2-multipede" is undefined (Section 4).

Once corrected as indicated, none of these changes a statement on this sheet.

**[derived here] On the proof of Thm 4.2** (not a listed item). The arXiv proof gets
a structure that is $k$-equivalent to $M$ but not isomorphic to it from arXiv Lemma
4.5. That lemma's $N$ is isomorphic to $M$ by $\sigma$, so the proof does not close as
written; this agrees with the auditor's observation. The journal proof (p. 562) cites
journal Lemma 4.5, which is about two feet in one structure. It does not write out
how a non-isomorphic $k$-equivalent structure follows from that. Whether the step
closes was not checked.

## 7. Check of `STATE.md` E2 against the text

| E2 item | Text | Difference |
| --- | --- | --- |
| odd (Def 2.3.1) | Def 2.3.1 | none ("3-uniform" is part of the paper's definition of hypergraph) |
| dense, $l$-meager (Def 2.1.1) | Def 2.1.1 | none (nonempty $X$ implicit) |
| Thm 3.1, "of every large size" | Thm 3.1 proves size $>N$ for every $N$, $l\ge2$ | exact sizes are an unproved remark; Prop U needs existence only |
| 2-multipede (Defs 4.1–4.3) | Defs 4.1–4.3 | E2 leaves out four things: $T$ lives on the whole universe; a hyperedge is all segments or all feet; a foot triple can be a hyperedge only over a segment hyperedge; $E$ is the foot-to-segment relation (two feet per segment). Otherwise the content is right. |
| Lemma 4.1 | Lemma 4.1 | none |
| "Oddness makes the incidence map injective" (step 1) | not in the paper | the paper uses the same fact inside the proof of Lemma 4.1; the linear-algebra form is E2's |
| "standard form" (step 1) | not in the paper | the paper allows any admissible choice of positive slaves (Thm 4.1's proof) |
| "$2k$-meager 2-multipede" (step 4) and "the multipede over" a $2k$-meager hypergraph (step 1) | the paper does not define meagerness for 2-multipedes | E2 identifies the two without comment; see change 5 |
| Step 4 as "Lemma 4.2" | arXiv Lemma 4.2, word for word in content | journal Lemma 4.2 differs: one free variable, $k$-meager; see the verdict |
| Source line "arXiv math/9411236" | the arXiv text is the unrevised 1994 preprint | cite Lemma 4.2 from the journal version |

## 8. Verdict on step 4 of Proposition U

**[derived here] The whole verdict is derived: it is an argument of these runs and
is unaudited.**

**Verdict: yes after these changes.** As written, step 4 cites the arXiv statement:
no *sentence* distinguishes $M_\Upsilon$ from $N_\Upsilon$. That statement is trivially
true, because $M_\Upsilon\cong N_\Upsilon$. A formula $\psi(v)$ that separates the two
feet is not such a sentence. So step 4 does not follow from the lemma as E2 states
it. It follows from the journal statement, under the reading fixed by change 5.

- **Change 1. Cite the journal lemma.** Cite Lemma 4.2 of the journal version (J.
  Symbolic Logic 61 (1996), p. 559, doi 10.2307/2275675). State it as: no formula
  $\varphi(v)$ of $L^k_{\infty,\omega}$ with counting distinguishes the two feet of
  any segment of a $k$-meager 2-multipede. Drop "sentence" and "the multipede
  obtained by permuting the feet". Step 4 needs only formulas without the segment
  constants. For those, the proof stays inside the stated scope of Thm 1.1 (Section
  4), so the gap about the constants does not touch step 4.
- **Change 2. Fix $k$ after the interpretation.** Let $\psi(v)$ be the formula on
  multipedes obtained by composing the solvability formula with the interpretation of
  $\Sigma(M)+[z_v=1]$ in $(M,v)$. Then $k$ is the number of variables of $\psi(v)$,
  with $v$ counted. It is not the variable count of the solvability formula. The
  hypergraph must be $k$-meager for this $k$. Step 1's "$2k$-meager" is then harmless
  but more than needed. This is audit point (b) and belongs to T-02.
- **Change 3. Spell out the inference.** In standard form the unique solution sets
  $z_{(s,0)}=1$ and $z_{(s,1)}=0$. So $\psi((s,0))$ holds and $\psi((s,1))$ fails for
  every segment $s$, which contradicts the lemma. The auditor's check C confirms this
  on five odd hypergraphs. For the clause "nor does one define the solution", use
  $\chi(v)$: "$z_v=1$ in the solution". E2's step 4 does not treat this clause. The
  lemma needs neither oddness nor standard form. Steps 2 and 3 need them, for the
  uniqueness and the existence of the solution.
- **Change 4. Source the passage from FPC.** Add that every FPC formula is
  equivalent, on finite structures, to a formula of $L^k_{\infty,\omega}$ with
  counting for some $k$. This is not in the paper. P. 549 states only the
  non-counting fact, FO+FP into $L^\omega_{\infty,\omega}$. It needs its own source
  in T-02.
- **Change 5. Fix the meaning of "$k$-meager 2-multipede".** State that a 2-multipede
  counts as $k$-meager when its segment hypergraph is $k$-meager. Mark this as the
  repository's reading, not the paper's. The paper does not define the term for
  2-multipedes. Read on the whole hypergraph, it would exclude every multipede with a
  segment hyperedge once $k\ge3$ (Section 4).
  - **Alternative, not worked out.** Apply journal Lemma 4.5 to the 4-multipede over
    the same hypergraph, where "$k$-meager" is defined. That route requires
    relativizing $\psi$ to the feet and segments and counting the variables this
    costs.

**A lemma that still needs a source: the composition lemma for counting logics.**
Change 2 assumes that composing a $C^{k_0}$ sentence over systems with the
interpretation of $\Sigma(M)+[z_v=1]$ in $(M,v)$ gives a $C^k$ formula $\psi(v)$
over multipedes. It should also give a bound on $k$ in terms of $k_0$, the dimension
of the interpretation and the variable width of its formulas. The interpretation
uses one parameter $v$. It may have dimension greater than 1, a domain formula and a
quotient by a definable equivalence. In that case each counting quantifier over the
system counts tuples or classes of $M$, and it must be expressed in $C^k$.

The FPC route needs the same kind of lemma: FPC is closed under such interpretations,
and change 4 is then applied to $\psi$. No source for either form was opened in these
runs. T-02 should name and source it, beside change 4.

## 9. Other points bearing on Proposition U and audit point (c)

- The paper says nothing about linear equation systems, solvability or orientations.
  Its nearest statements are three. Lemma 4.1 is the uniqueness mechanism of step 2.
  Journal Lemma 4.2 is the core of step 4. Lemma 4.6 uses the same move as step 4: a
  formula that picks one foot per segment contradicts the lemma.
- **[derived here]** For multipedes, the half of U that says no formula defines the
  solution becomes this: no $C^k$ formula is true of exactly one foot of each segment
  of a $k$-meager 2-multipede (in the sense of change 5). It follows at once from
  journal Lemma 4.2, without constants. The paper does not state it. The search for U
  in other sources is T-05, and this sheet makes no claim about it.
- **[derived here]** **Ordered segments.**
  - Journal Lemma 4.5 covers 4-multipedes, where the segments are linearly ordered
    and every set of segments is an element. It has no constants, and "$l$-meager" is
    defined for 4-multipedes, so it avoids both gaps of Lemma 4.2.
  - It suggests that the FPC entry of row 2 of E2's table holds even when the
    segments, that is the pairs $\{z_f,z_{f'}\}$, are linearly ordered.
  - That bears on E2's CPT entry "definable when segments are linearly ordered" and
    on Q3. T-02 should check it, including the relativization noted under change 5.
  - Basing the same remark on Lemma 4.2 with constants would also need the
    constants gap closed (Section 4).

## Changes after the first audit

- **Defect 1 (fail).** Section 3 now gives the hypothesis "purely relational
  vocabulary" for the game and Thm 1.1, and the journal's wording of Thm 1.1.
  Section 4 now reports that the proof of Lemma 4.2 applies Thm 1.1 to $\Upsilon$
  without treating the constants. It gives a closing argument marked
  [derived here], with the extension of Thm 1.1 flagged as unsourced. It also says
  why step 4 is untouched. In Section 5 item 2, the account of the constants is
  split into what the paper says and what is derived. The ordered-segments remark in
  Section 9 is rebased on journal Lemma 4.5.
- **Defect 2 (fail).** Section 4 (Def 2.1.1 and Lemma 4.2) now says the paper never
  defines "$k$-meager 2-multipede". It shows that the whole-hypergraph reading is
  vacuous for $k\ge3$ [derived here] and adopts the segment-hypergraph reading as
  the repository's. Change 5 is added in Section 8, and a row is added to the table
  of Section 7.
- **Defect 3.** The status line now separates the parts. The verdict (Section 8) is
  marked derived as a whole. Section 5 items 2 and 7 now mark their derived parts.
- **Defect 4.** Section 6 now says arXiv Claim 4.1 fails as stated, with the
  one-segment counterexample. It notes, with the auditor's example, that the
  failure is not general.
- **Defect 5.** The 1994 archive file is now given as 15 pages, and its arXiv wording
  is recorded (Section 1).
- **Defect 6.** The read depth now lists Section 1 as pp. 549–551. The FO+FP remark
  of p. 549 is quoted in Section 3 and used in change 4.
- **Defect 7.** Section 1 now lists the further differences: Thm 2.3.1 condition 4,
  the proof of Thm 4.2, Def 4.5, the proof of Lemma 4.3, Section 1. The list is
  marked as not a full collation.
- **Defect 8.** "$k\ge1$" in Lemma 4.2 is now marked as the sheet's own hypothesis.
- **Auditor's remark on change 2.** A paragraph after the verdict names the
  composition lemma for counting logics and states that it needs a source.
- **Auditor's observation on Thm 4.2.** Section 6 now records it, adds that the
  journal proof of Thm 4.2 does not write out the step, and says that step was not
  checked.
- **Added in this run.** The volume misprint on p. 549 (Section 1).
- **Disagreements with the auditor.** None. Every defect was checked against the
  source passages before editing: journal pp. 549–551, 555, 558–562 on page images,
  and TeX ll. 106–160, 474–487, 756, 773–779, 915, 978–999.
