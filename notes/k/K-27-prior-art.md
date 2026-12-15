# K-27: prior art for the seeds N47 to N49

Scout run 1 (board run 307), 13 Dec 2026. Issue K-27 of `e2/BOARD.md`. A prior-art
note: one row per claim of the seeds N47, N48 and N49 of `e2/STATE.md`. The seeds are
claims of an analysis session, not facts. This note neither proves nor refutes them.
Status claimed: see the hand-in `ledger/2026-12-13-K-27-scout-1.md`.

**Conventions of this note.**

- Every remark, reading or inference of mine is marked "scout's reading" or "scout's
  remark" where it is used. It is unaudited.
- "Found in print" names the source, the version read, the place, and the statement in
  our notation with its hypotheses and its model. The relation to the seed is one of:
  the same; the same in another model; weaker; stronger; a special case. Where none of
  these fits, the row says so. Since run 2, each of these five words stands with the
  printed statement and the seed's claim in one notation and the one line that shows
  it; where I cannot show it, the row says "set beside, relation not determined" or
  marks the word as my reading. The lines are my arithmetic, unaudited until the next
  audit.
- A row "no source found after a search under: ..." is a search record. It is open at
  the end. It says nothing about what is in print beyond the queries listed.
- A passage taken from an audited sheet of this repository is quoted with the sheet's
  name, place and status on `e2/BOARD.md`. I did not reread its source unless I say so.
- Read depths, in the words of `ops/PROTOCOL.md`, "Sources": full text, sections,
  abstract, memory; and "search extract" for a search engine's summary. No source was
  read in full in this run. Every statement marked "sourced" here was read in the full
  text of the named version at the page named, on its page image or on its text layer
  as stated; the read depth is "sections", meaning those pages only. A statement seen
  only in an abstract or a search extract is not "sourced".
- Notation as in `e2/STATE.md`, N4: $f$ on $m$ bits, $g$ on $n$ bits,
  $(f\diamond g)(x_1,\dots,x_m)=f(g(x_1),\dots,g(x_m))$. $D$ is depth over fan-in 2
  $\wedge,\vee$ with negations at the leaves (de Morgan), unless a row names another
  basis. $L$ is formula size (leaves), unless a row names another measure.

## 0. Sources opened in this run

| Source | Identifier | Resolved | Version read; copy | Read depth |
| --- | --- | --- | --- | --- |
| Wegener, *The Complexity of Boolean Functions*, Wiley–Teubner 1987 | no DOI; ISBN 0 471 91555 6 (printed on the copyright page of the copy). The repository cites it the same way (`notes/k/K-11-prior-art-kernel-K1.md`, Sect. 0) | not applicable (book); title, author and year checked on the title and copyright pages of the copy | ECCC online edition, `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (held before this run). One edition known to me | page images: pp. 51 to 52 (Sect. 3.2), p. 93 (Sect. 4.3), p. 97 and p. 98 (Sect. 4.4), p. 303 (Sect. 10.2); p. 96 (Sect. 4.4, in run 2). Text layer: pp. 40 to 41 (Sect. 3.1), p. 302 (Sect. 10.2). (Run 2, audit D11: run 1 listed p. 94, which no row uses, and omitted pp. 40 to 41, 98, 302, 303) |
| Mertz, *The Complexity of Composition: New Approaches to Depth and Space*, PhD thesis, University of Toronto, 2022 | author page `https://iuuk.mff.cuni.cz/~iwmertz/notes/m22.complexity_of_composition.pdf`. No DOI, arXiv identifier or repository handle found in run 2 (audit D10) after: one web search, word for word "Mertz "The Complexity of Composition: New Approaches to Depth and Space" thesis University of Toronto TSpace handle" (it returned no record of the thesis), and one query of the search interface of the Toronto repository TSpace (no parseable reply). Used only as a nearest passage | title, author, year and kind read on its title page and abstract (text layer) | the author-page copy, fetched in this run; saved as `sources/pdf/Mertz-2022-complexity-of-composition-PhD-thesis-Toronto-authorpage-iuuk-m22.pdf` | abstract and a term search of the text layer |
| Chukhin, Kulikov, Mihajlin, Smal, "Solving one of many instances is almost as hard as solving one" | arXiv 2611.36230 v1 | resolved in `notes/k/K-11-prior-art-kernel-K1.md`, Sect. 0, row Chukhin and others 2026 (audited-pass): that title, first author Nikolai Chukhin, submitted 26 Nov 2026, only v1 listed (run 2, audit D10; not resolved again here). Used only as a nearest passage | `sources/pdf/Chukhin-Kulikov-Mihajlin-Smal-2026-solving-one-of-many-instances-arXiv2611.36230v1.pdf`, text layer | two passages (Sect. 1, Sect. 7) |
| Jukna, *Boolean Function Complexity*, Springer 2012 | doi 10.1007/978-3-642-24508-4 | Crossref, this run: "Boolean Function Complexity", Jukna, 2012, book, Springer. Matches | chapter 1 on the author's page, `sources/pdf/Jukna-2012-Boolean-Function-Complexity-chapter1-authorpage.pdf` (held). Whether it equals the printed chapter: not determined | page images pp. 31 to 32 |
| Gavinsky, Meir, Weinstein, Wigderson | ECCC TR13-190 rev. 11; SICOMP doi 10.1137/15m1018319 (listed by the Crossref query of this run with that title) | versions as in `notes/k/K-03a-composition-table-part-1.md`, Sect. 0.4: rev. 11 (23 Oct 2017) is the latest open version. Caution carried from K-03a, Sect. 0.4 (run 2, audit D4): Conjecture 1.10, Theorem 1.11 and Theorem 3.10 are in rev. 11 and not in the journal file (SICOMP 46(1), pp. 114 to 131); K-03a saw both files. This note uses Thm 1.11 (Sect. 3b) and Thm 3.10 (Sect. 6a) | held ECCC rev. 11 | text layer: Thm 1.11 (p. 9); passages on pp. 19 to 22 (after Thm 3.3; Prop. 3.5 and its proof; Thm 3.10 and its proof); Sect. 4.1 (p. 24) |
| Meir, "Toward better depth lower bounds: a KRW-like theorem for strong composition" | ECCC TR23-078 rev. 5 | versions as in `notes/k/K-03b-composition-table-part-2.md`, Sect. 0 | held rev. 5 | text layer: pp. 4 to 5, Sect. 1 after Lemma 1.8 |
| Chukhin, Kulikov, Mihajlin, "... strong composition of XOR and a random function" | arXiv 2410.10189 v3 | versions as in `notes/k/K-04-prior-art.md`, Sect. 0 | held v3 | text layer: pp. 2 to 3 |
| Dinur, Meir, "Toward the KRW composition conjecture: cubic formula lower bounds via communication complexity" | ECCC TR16-035 rev. 2 | versions as in `notes/k/K-03a-composition-table-part-1.md`, Sect. 0 | held rev. 2 | text layer: one paragraph of Sect. 7.1 |
| Ignatiev, Mihajlin, Smal, "Super-cubic lower bound for generalized Karchmer–Wigderson games" | ECCC TR22-016 rev. 1 (title page, 6 Dec 2022); conference version doi 10.4230/LIPIcs.ISAAC.2022.66 | run 2 (audit D10): DataCite, "Super-Cubic Lower Bound for Generalized Karchmer-Wigderson Games", Ignatiev, Mihajlin, Smal, 2022. Matches. Crossref holds no record (one bibliographic query). The ISAAC version was not opened; whether it differs from rev. 1: not determined; which is later: not determined. Used only as a nearest passage | held rev. 1 | text layer: pp. 1 to 4 |
| Håstad, Wigderson, "Composition of the universal relation" | doi 10.1090/dimacs/013/07 | Crossref, this run: that title, Hastad, Wigderson, 1993. Matches | author copy dated 26 Sep 1997 from the KTH page, saved as `sources/pdf/Hastad-Wigderson-1997-composition-universal-relation-authorcopy-KTH-universal.pdf`; the printed DIMACS text was not opened | text layer: Sect. 1, the statement of the main results; term search of the rest |
| Tal, "Properties and applications of Boolean function composition" | ECCC TR12-163 (title page) | not resolved further | original report, saved as `sources/pdf/Tal-2012-properties-applications-Boolean-function-composition-ECCC-TR12-163-original.pdf` | abstract; term search |
| Wu, "A nearly-$4\log n$ depth lower bound for formulas with restriction on top" | arXiv 2404.15613 | arXiv API, this run: that title, Hao Wu, 2024. Matches | not opened | abstract (API) |
| He, Rossman, "Symmetric formulas for products of permutations" | arXiv 2211.15520 | arXiv API, this run: that title, William He, 2022. Matches | not opened | abstract (API) |
| Mihajlin, Sofronova, "A better-than-$3\log n$ depth lower bound for De Morgan formulas with restrictions on top gates" | doi 10.4230/LIPIcs.CCC.2022.13 | doi.org redirects to the Dagstuhl page of that DOI; title and authors read on p. 13:1 of the copy; year 2022 (CCC 2022). Matches | Versions (run 2, audit D5; list taken from `notes/k/K-32-opening-of-the-game.md`, row Mihajlin, Sofronova, which fetched the ECCC record on 14 Dec 2026): ECCC TR22-033 original (1 Mar 2022, published 6 Mar 2022); CCC 2022 (LIPIcs); ECCC rev. 1 and rev. 2, both 4 Jan 2023; rev. 2 is the latest. Read: run 1 the LIPIcs copy (held); run 2 rev. 2, `sources/pdf/Mihajlin-Sofronova-2023-better-than-3logn-depth-restrictions-on-top-ECCC-TR22-033-rev2.pdf` (held; title page "Revision 2 of Report No. 33 (2022)", dated January 4, 2023). The original report and rev. 1 not opened | LIPIcs: page image p. 13:3, text layer pp. 13:1 to 13:4. Rev. 2: page image p. 3 (Thm 1), text layer pp. 1 to 3 and the restatement on p. 7 |

## 1. N49, claims 1 and 3: a wide interface whose iterate is shallow

**The seed.** $\pi$ is a permutation of $\{0,1\}^c$ and
$H(u,v)=\pi(\pi^{-1}(u)\oplus\pi^{-1}(v))$. Claim 1:
$H^{\diamond k}(x)=\pi(\bigoplus_i\pi^{-1}(x_i))$, so
$D(H^{\diamond k})\le2c+2\lceil\log c\rceil+2k$. Claim 3: $D(H)=\Theta(c)$, the depth per
level is at most 2, and the hardness "telescopes". The seed itself names addition by
carry-save adders as "the classical relative", from memory.

**1a. Carry-save addition (the relative the seed names).** Found in print.

- Wegener 1987, Sect. 3.2, pp. 51 to 52 (page images). Definition 2.1 (p. 51): the
  multiplication function $f^{\mathrm{mult}}_n\in B_{2n,2n}$. Lemma 2.1 (p. 51): the
  school method "implemented with efficient addition circuits" gives size $O(n^2)$ and
  depth $O(\log^2n)$; the $n$ summands are added in $\lceil\log n\rceil$ addition steps.
  P. 51: "Since the addition of $n$-bit numbers requires depth $\Omega(\log n)$", Ofman
  (63) and Wallace (64) used carry save adders: a CSA gate maps three $n$-bit numbers
  $a,b,c$ to two $(n+1)$-bit numbers $u,v$ with $|a|+|b|+|c|=|u|+|v|$. Lemma 2.2
  (p. 51): CSA gates may be realized in size $5n$ and depth 3. P. 52: with $k$ CSA gates
  in parallel, $3k+i$ summands become $2k+i$; after $\lfloor\log_{3/2}n\rfloor+1$ steps
  two summands are left; then one Krapchenko adder. Theorem 2.1 (p. 52): the school
  method "implemented with CSA gates and a Krapchenko adder" gives size $O(n^2)$ and
  depth $O(\log n)$. Model: circuits over $B_2$ (Wegener's standard model; scout's
  reading of the chapter, not checked on these pages); non-uniform; size measure gates.
  The bound $\Omega(\log n)$ for addition is not proved on these pages; where Wegener
  proves it was not read.
- Relation to the seed: none of the five relation words fits. Scout's reading: this is
  a different kernel (addition, with a redundant code that is not a bijection) with the
  same shape of statement: one level costs $\Theta(\log n)$, a tree of
  $\Theta(\log n)$ levels costs $O(\log n)$ and not $\Theta(\log^2n)$, because the
  levels pass a recoded value. What is in print (Wegener) is carry-save addition and
  its depth. That it is a "relative" of the kernel $H$ is the seed's comparison and
  mine; Wegener makes no such comparison (run 2, audit D7: run 1 put this comparison
  "in print").
- Also seen, not read: Paterson, Pippenger, Zwick, "Optimal carry save networks", in
  *Boolean Function Complexity*, LMS Lecture Note Series 169 (1992), pp. 174 to 201;
  Warwick research report CS-RR-166 (1990). Search extracts only (Warwick report page,
  Cambridge Core page). Read depth: search extract. Not opened.

**1b. Composition of functions with many output bits; the encoding cancels.** No source
found after a search under: "KRW conjecture fails for functions with multiple output
bits composition depth"; "Karchmer Raz Wigderson composition "non-Boolean" functions
depth additivity counterexample"; "composition conjecture depth "multi-output" inner
function permutation encoding counterexample D(f∘g) much smaller than D(f)+D(g)";
""KRW conjecture" "multi-output" OR "multiple outputs" OR "non-Boolean" composition
depth relation" (extended search); "depth of composition of functions with many output
bits change of encoding cancels "f∘g" easy although f and g hard bijection circuit
depth"; "composition theorem depth "inner function" outputs several bits permutation π
"π^{-1}" depth not additive Karchmer-Wigderson"; and a term search ("multi-output",
"multiple output", "non-Boolean", "output bits", "permutation", "bijection", "is false",
"counterexample", "does not hold") in the text layers of 20 held copies: Karchmer,
Raz, Wigderson (author copy); Edmonds and others (author copy); Gavinsky and others
(ECCC rev. 11); Meir (ECCC TR23-078 rev. 5); de Rezende and others (journal, NSF
copy); Mihajlin, Smal (ECCC rev. 2); Koroth, Meir (APPROX-RANDOM 2018); Dinur, Meir
(ECCC rev. 2); Håstad 1998; Tal 2014; Chukhin, Kulikov, Mihajlin (arXiv v3); Ignatiev,
Mihajlin, Smal; Meir 2020 (multiplexor, rev. 2); Filmus, Meir, Tal (arXiv v3); Gál,
Tal, Trejo Nuñez; Koroth's lecture 1; Mihajlin's slides; Hrubeš, Rao 2015; Chukhin,
Kulikov, Mihajlin, Smal 2026; Mertz 2022. Every statement of the KRW conjecture itself
that these searches showed takes $f$ and $g$ Boolean (one output bit). A variant with a
multi-output inner map is in print: the XOR-KRW conjecture, the first of the nearest
passages below (added in run 2, audit D6; run 1 read its page and left it out). Scout's
remark: a term search of a text layer can miss a passage worded otherwise.

Nearest passages, and how each differs:

- The XOR-KRW conjecture: a composition statement in formula depth with a multi-output
  inner map. Mihajlin, Smal: versions as in `notes/k/K-03b-composition-table-part-2.md`,
  Sect. 0.3 (audited-pass; not resolved again): ECCC TR20-116 report, rev. 1, rev. 2 (19
  May 2021), and CCC 2021, doi 10.4230/LIPIcs.CCC.2021.38 (DataCite; available 8 Jul
  2021, the latest by date). Read in run 2, text layer: rev. 2, Definition 10 (p. 4) and
  Conjecture 11 (p. 5); CCC 2021, Conjecture 11 (p. 38:5), worded the same. For $k\mid n$,
  $f\colon\{0,1\}^n\to\{0,1\}$ and $g\colon\{0,1\}^k\to\{0,1\}^k$, the XOR-composition
  $(f\boxplus_mg)(x_{1,1},\dots,x_{n/k,m})=f\big(g(x_{1,1})\oplus\dots\oplus
  g(x_{1,m}),\dots,g(x_{n/k,1})\oplus\dots\oplus g(x_{n/k,m})\big)$, with $\oplus$
  bitwise. Conjecture 11: there exist $m\in\mathbb N$ and $\epsilon>0$ such that for all
  $n,k$ with $k\mid n$ and every non-constant $f$ there is $g$ with
  $D(f\boxplus_mg)\ge D(f)+\epsilon k$; the authors call it "the following
  generalization of the KRW conjecture"; Theorem 12: it implies
  $\mathsf P\ne\mathsf{NC}^1$. Ignatiev, Mihajlin, Smal, rev. 1, Conjecture 6, p. 4
  (text layer) restates it with "$-O(1)$" added on the right. Relation to N49, claims 1
  and 3: set beside, relation not determined. Scout's reading: the conjecture asks for
  some inner map that makes depth grow, under an outer Boolean $f$; the seed exhibits one
  multi-output kernel whose iterated block composition does not; as worded, the two do
  not contradict each other.
- Direct sum of relations, communication. Sheet K-02 (audited-pass), item H, Open
  Question 3.3, p. 4 of the author copy of Karchmer, Raz, Wigderson: $C(R\otimes
  R')\le C(R)+C(R')$, and Feder, Kushilevitz, Naor give an example with $C(R\otimes
  R)=C(R)+O(1)$ where $C(R)=O(\log n)$. Not reread. Differs: a direct sum (two
  independent instances), not a composition; no encoding.
- Space, tree evaluation. Sheet K-18 (audited-pass), row 12: Cook, Mertz, Theorem 1.1
  (author copy cm25, p. 3): TreeEval in space $O(\log n\cdot\log\log n)$; their
  Conjecture 6.1 is the KRW conjecture for formula depth. Not reread. Mertz 2022,
  abstract (title page and abstract read on the text layer): Buhrman and others
  "used it to show that composition does not hold for space-bounded computation in
  some settings", and the thesis gives further evidence "against composition" for
  space. Read depth: abstract. Differs: space, not depth; in TreeEval the node functions
  are part of the input, not a fixed kernel (K-18, row 12, scout's remark there).
- Circuit size, direct sum. Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv 2611.36230
  v1, Sect. 1, text layer): the direct sum "fails for Boolean circuits, since by a
  theorem of Uhlig", many copies of a function of near-maximal complexity have a
  circuit of about the size of one copy. Read depth: one sentence of the introduction;
  Uhlig not opened. Differs: circuit size and copies side by side, not depth and
  composition.
- Multi-output functions inside KW games (none of these passages states a
  composition bound for multi-output maps in formula depth). Ignatiev, Mihajlin, Smal, "Super-cubic lower
  bound for generalized Karchmer–Wigderson games", ECCC TR22-016 rev. 1 (held copy; title
  page dated 6 Dec 2022; identifier not resolved again in this run), Sect. 1.1, pp. 3 to
  4 (text layer, found by a search made for item 5). Definition 5 quotes the
  XOR-composition of Mihajlin, Smal, with inner functions $g_j\colon\{0,1\}^k\to\{0,1\}^k$
  of $k$ output bits. Definition 7: the generalized KW game of
  $f\colon\{0,1\}^n\to\{0,1\}^r$: given $x,y$ with $f(x)\ne f(y)$, find $i$ with
  $x_i\ne y_i$. The page notes that the universal relation $U_n$ is the generalized KW
  game of the identity $\mathrm{Id}_n\colon\{0,1\}^n\to\{0,1\}^n$. Differs: lower bounds
  for one level; nothing read there says that depth fails to add up for multi-output
  maps. Scout's remark: for $\pi$ the identity, the seed's kernel is
  $H(u,v)=u\oplus v$.

**1c. Iterated products in a group under a hidden encoding; conjugation.** No source
found after a search under: "iterated group multiplication formula depth representation
of group elements encoding Boolean circuit depth "iterated product""; ""redundant
representation" iterated addition depth O(log n) versus addition depth Ω(log n) "carry
save" circuit depth lower bound composition". The extracts named Miles, "Iterated group
products and leakage resilience against NC1" (arXiv 1312.3193) and Barrington's theorem;
neither was opened. Scout's remark: by the extract, Miles studies whether shallow
circuits can tell products of group elements apart; that is not a depth bound for
an iterated product under a hidden encoding. Not verified.

Two further searches: ""iterated multiplication" "formula depth" group elements
encoding conjugation permutation hidden representation depth composition"; "tree
evaluation fixed node function "f_v" depth formula composition multi-bit values "k-bit"
upper bound depth less than height times depth of node function". Nearest, by abstract
only:

- He, Rossman, "Symmetric formulas for products of permutations", arXiv 2211.15520
  (resolved at the arXiv API in this run: that title, first author William He, v1 of
  28 Nov 2022, one version as far as the API shows). Abstract: the word problem
  $\mathsf{Word}_{S_n,k}$ (the $(1,1)$-entry of a product of $k$ permutation matrices
  of size $n$) is invariant under
  $(M_1,\dots,M_k)\mapsto(M_1\pi_1^{-1},\pi_1M_2\pi_2^{-1},\dots,\pi_{k-1}M_k)$; the
  smallest known unbounded fan-in formulas have size $n^{O(\log k)}$; the paper proves
  $n^{\Omega(\log k)}$ for formulas invariant under that action. Read depth: abstract.
  Relation: none of the five relation words fits. Scout's reading: the action is a
  change of encoding at every interface that cancels in the product, the mechanism
  that N49, claim 3, calls telescoping; the result is a lower bound for one function
  under that symmetry, not a depth bound for an iterate of a fixed kernel.

**Queries for item 1:** 10 web searches, 1 fetch (Mertz 2022), 1 arXiv API query; 20
held text layers searched by term; Wegener read on page images at the pages named;
Ignatiev, Mihajlin, Smal read on the text layer at the place named.

## 2. N49, claim 2: the depth of almost every kernel, by counting

**The seed.** For all but a vanishing fraction of $\pi$, $D(H)\ge c-\log\log c-O(1)$.
The count: two permutations give the same kernel only if they differ by a linear map, so
there are at least $2^{c2^c-1.45\cdot2^c-c^2}$ kernels; there are at most
$2^{cs\log(32c)+c\log s}$ tuples of $c$ formulas of size $s$ on $2c$ variables.

**2a. The count of formulas of a given size.** Found in print, two texts.

- Wegener 1987, Sect. 4.3, Lemma 3.1, p. 93 (page image). At most
  $F(b,n)=(n+2)^{b+1}\,16^b\,4^b$ functions $f\in B_n$ can be computed by
  $B_2$-formulas of size $b$. Model: formulas over the basis $B_2$ of all 16 binary
  functions; size $b$ counts gates; constants allowed at leaves; single output.
  Proof on the page: fewer than $4^b$ binary trees with $b$ inner nodes, two choices per
  predecessor, 16 labels per gate, $n+2$ labels per leaf.
- Jukna 2012, *Boolean Function Complexity*, Sect. 1.4, proof of Theorem 1.23, p. 31
  (page image of the chapter on the author's page; book doi 10.1007/978-3-642-24508-4,
  resolved at Crossref in this run: "Boolean Function Complexity", Jukna, Springer,
  2012, type book). The number of different de Morgan formulas of leafsize at most $t$
  is at most $4^t(2n+2)^t\le(9n)^t$ for $n\ge8$. Model: formulas over
  $\{\wedge,\vee,\neg\}$ with negations at the leaves; $2n$ input literals; size =
  leaves; single output. Theorem 1.23 (p. 31): for every constant $\epsilon>0$ and large
  $n$, $\mathsf L(n)\ge(1-\epsilon)\,2^n/\log_2n$, where $\mathsf L(f)$ counts gates of a
  formula over $\{\wedge,\vee,\neg\}$. P. 32 cites Riordan, Shannon (1942) for
  $\mathsf L(n)>(1-\delta_n)2^n/\log n$ with $\delta_n=O(1/\log n)$, and Lupanov (1960),
  Lozhkin (1996) for the upper bound. Those papers were not opened.
- Relation to the seed, for Jukna's count: **stronger** (it gives the seed's count).
  Corrected in run 2 (audit `ledger/2026-12-14-K-27-auditor-2.md`, D1); run 1 wrote
  "weaker", which was wrong. One notation: $N_{dM}(t,n)$ is the number of de Morgan
  formulas on $n$ variables with at most $t$ leaves; the seed's quantity is the number
  $T(s,c)$ of $c$-tuples of formulas of size $s$ on $2c$ variables, size read as leaves
  (the convention of this note, Sect. 0; the seed does not say).
  - Printed (Jukna, p. 31, page image, checked again in run 2): $N_{dM}(t,n)\le4^t(2n+2)^t$.
  - Seed (N49, claim 2): $T(s,c)\le2^{cs\log(32c)+c\log s}$.
  - The line: with $n=2c$, $t=s$ and $c\ge1$, $N_{dM}(s,2c)\le(16c+8)^s\le(32c)^s$, so
    $T(s,c)\le N_{dM}(s,2c)^c\le2^{cs\log(32c)}\le2^{cs\log(32c)+c\log s}$ for $s\ge1$.
    The printed count gives the seed's count; the factor $s^c=2^{c\log s}$ of the seed
    is not needed.
  - If the seed's size counts gates (scout's arithmetic, not printed): $s$ gates means
    $s+1$ leaves, so $T(s,c)\le(16c+8)^{c(s+1)}\le2^{c(s+1)\log(24c)}$, and this is at
    most the seed's bound iff $\log(24c)\le s\log\frac43+\log s$; it holds for all
    $s\ge3\log(24c)$, not for every $s$.
  - What the reader should do: take the seed's count of tuples from Jukna's printed
    count by the substitution above. Nothing is left to derive but that line. The words
    "is for the builder to derive" of run 1 are withdrawn.
- Relation to the seed, for Wegener's count: set beside, relation not determined.
  Printed (p. 93): at most $F(b,n)=(n+2)^{b+1}64^b$ functions of $B_n$ have
  $B_2$-formulas with $b$ gates. With $n=2c$, $b=s$:
  $F(s,2c)=(2c+2)(128c+128)^s>(32c)^s\,s$, since $(128c+128)^s\ge4^s(32c)^s\ge
  s\,(32c)^s$. So its $c$-th power exceeds the seed's bound: the printed count does not
  give the seed's count. Neither statement gives the other as written: Wegener counts
  functions over the basis $B_2$ by gates, the seed counts tuples of formulas.

**2b. The depth of almost all functions.** Found in print.

- Wegener 1987, Sect. 4.4, pp. 96 to 97. Lemma 4.1 (p. 96, page image, run 2):
  $D(f)\ge\lceil\log(L(f)+1)\rceil$ for all Boolean functions (run 1 lost the ceiling;
  audit D2). Theorem 3.1 (p. 93, page image): for
  large $n$, at least $|B_n|(1-2^{-s(n)})$ of the functions in $B_n$, with
  $s(n)=2^n\log^{-1}n$, have formula size at least $2^n\log^{-1}n\,(1-(\log\log
  n)^{-1})$. Theorem 4.1 (p. 97, page image): "The depth of almost all $f\in B_n$ is at
  least $n-\log\log n-o(1)$." Theorem 4.2 (p. 97, page image): every $f\in B_n$ has
  depth at most $n+\lceil\log n\rceil-1$. P. 97 lists Gaskov (78) for the upper bound
  $n-\log\log n+2+o(1)$ on $D(B_n)$, and Spira, Muller and Preparata, McColl and
  Paterson for earlier ones; not opened. Model: $B_2$-circuits (fan-in 2, all 16
  binary functions); single output; non-uniform; "almost all" as in Theorem 3.1.
- Relation to the seed: none of the five relation words fits exactly. Scout's reading:
  Wegener's theorem is for a uniformly random $f\in B_n$; the seed's claim is for one
  output bit of $H$ for a random $\pi$, a family of about $2^{c2^c}$ maps on $2c$ input
  bits, far smaller than $|B_{2c}|=2^{2^{2c}}$. The printed method (count of formulas
  against count of functions, then $D\ge\lceil\log(L+1)\rceil$) is the seed's method
  (scout's reading of the seed). The seed's
  bound $c-\log\log c-O(1)$ has the shape of Theorem 4.1 with $n=c$, not $n=2c$; it is
  not printed for this family.
- The number of distinct kernels $H$, that is, the number of group structures on
  $\{0,1\}^c$ transported from $(\mathbb F_2^c,\oplus)$ by a bijection: no source opened.
  One search ("number of distinct group structures on a set of size n isomorphic to a
  given group G equals n!/|Aut(G)| transported structure"); its extract names OEIS
  A034383 (labeled groups, with the formula $a(n)=\sum n!/|\mathrm{Aut}(G)|$ over the
  abelian groups $G$ of order $n$, as the extract reports it), arXiv 2305.00269 on
  counting finite magmas, and a forum post. Read depth: search extract; none opened.
  Scout's remark: for $G=(\mathbb F_2^c,\oplus)$, $|\mathrm{Aut}(G)|=|\mathrm{GL}(c,2)|$,
  so the count would be $2^c!/|\mathrm{GL}(c,2)|$ (memory; not sourced). The seed's
  sentence "two permutations give the same kernel only if they differ by a linear map"
  is this statement; it is for the builder.

**Queries for item 2:** 1 web search; held copies of Wegener and Jukna read at the
pages named; Crossref queried once (Jukna's DOI).

## 3. N48, claim 4: the superposition of rows

**The seed.** Alice sends $\bigoplus_iX_i\in\{0,1\}^n$; Bob compares it with
$\bigoplus_iY_i$; on a column where the two sums differ, an odd number of entries differ,
and a search by parities on that column finds one. On inputs of the hard family of N47
where some column has an odd number of differing entries, the game of $f\diamond g$
costs at most $n+\lceil\log n\rceil+2\lceil\log m\rceil$, for every $f$ and $g$.

**3a. The search by parities (the last step of the seed's protocol).** Found in print.

- Chukhin, Kulikov, Mihajlin, "Toward better depth lower bounds: strong composition of
  XOR and a random function", arXiv 2410.10189 v3 (the held copy; identifiers and
  versions as resolved in `notes/k/K-04-prior-art.md`, Sect. 0, audited-pass; not
  resolved again), Sect. 1.1, p. 3 (text layer): $KW_{\mathrm{XOR}_m}$ "can be solved
  in $2\log m$ bits of communication", by "the standard divide-and-conquer approach":
  Alice sends the parity of the first half, Bob names the half in which the parity
  differs; 2 bits halve the input. Model: deterministic communication, KW game of
  parity on $m$ bits. Rounding: not stated in the source.
- Gavinsky, Meir, Weinstein, Wigderson, ECCC TR13-190 rev. 11 (held copy; identifiers in
  `notes/k/K-03a-composition-table-part-1.md`, Sect. 0, audited-pass), Sect. 3.1.1,
  after Theorem 3.3 (text layer): the bound for $R_{\oplus_n}$ "is tight, since there is
  a simple protocol that solves $R_{\oplus_n}$ by binary search". Proof of Proposition
  3.5 (pp. 20 to 21, text layer; the page break was not checked on an image): players with a shared random invertible matrix $A$ exchange
  the bits $(Ax)_j$, $(Ay)_j$ until they differ at some $j$; then $x$ and $y$ differ in
  parity on the support of row $j$ of $A$, and they solve the KW relation of parity
  there "by transmitting at most $2\log n$ bits using binary search"; expected cost at
  most $2\log n+4$. Model: public-coin randomized protocol, expected cost, for the KW
  relation of any $f$ on $n$ bits.
- Relation to the last step of the seed's protocol: **the same**, up to rounding.
  Corrected in run 2 (audit D3); run 1 wrote "a special case", with the direction
  reversed. One notation: column $j$ gives Alice $X^{(j)}=(X_{1j},\dots,X_{mj})$ and Bob
  $Y^{(j)}$, with $\bigoplus_iX_{ij}\ne\bigoplus_iY_{ij}$.
  - Printed (Chukhin, Kulikov, Mihajlin, p. 3): $CC(KW_{\mathrm{XOR}_m})\le2\log m$.
  - Seed's step: find $i$ with $X_{ij}\ne Y_{ij}$ in $2\lceil\log m\rceil$ bits.
  - The line: the pair $(X^{(j)},Y^{(j)})$ is an input of $KW_{\mathrm{XOR}_m}$ (or of
    $KW_{\neg\mathrm{XOR}_m}$, the same game with the players' roles exchanged), and an
    answer of that game is an $i$ with $X_{ij}\ne Y_{ij}$. So the step is the printed
    protocol run on one column. The rounding to $2\lceil\log m\rceil$ is not stated in
    the source.
- Relation to claim 4 as a whole: set beside, relation not determined. The printed
  statement is one step of the seed's protocol; the claim's first two steps ($n$ bits,
  then $\lceil\log n\rceil$ bits) and its restriction to a subfamily are not in it.
- GMWW, Proposition 3.5, against claim 4: set beside, relation not determined. Scout's
  reading (a comparison of mine, not printed): the proof has the shape of the seed's
  protocol (compare parities, then search by parities where they differ), with random
  parities of one string in place of the column sums of a matrix, expected cost in
  place of worst case, and randomness in place of the seed's restriction to a
  subfamily.

**3b. A lower bound for parity composed with the universal relation.** Found in print.
(Run 2: the heading of run 1, "The same costs, ...", put a comparison of mine in a
heading; removed.)

- Gavinsky and others, rev. 11, Theorem 1.11 (p. 9; restated in Sect. 4.1, p. 24; text
  layer, read in run 1) and sheet K-03a, row GM-3 (audited-pass). Not in the journal
  version (K-03a, Sect. 0.4 and row GM-3; run 2, audit D4); rev. 11 is the latest open
  version: for every
  $m,n\in\mathbb N$, $C(R_{\oplus_m\diamond U_n})\ge\log L(R_{\oplus_m\diamond
  U_n})\ge2\log m+n-O(\log\log m)$. The relation (Sect. 4.1, p. 24): Alice gets
  $X\in\{0,1\}^{m\times n}$ and $a\in\{0,1\}^m$ of even weight, Bob gets $Y$ and $b$ of
  odd weight; they must find an entry where $X$ and $Y$ differ, and may reject if some
  $j$ has $a_j\ne b_j$ and $X_j=Y_j$. The page calls the bound an "almost tight
  analogue" of their Conjecture 1.10 (p. 8).
- Relation to the seed: none of the five relation words fits. Scout's reading: the
  seed's upper bound $n+\lceil\log n\rceil+2\lceil\log m\rceil$ for every $f,g$ on a
  subfamily has the form of the lower bound $n+2\log m-O(\log\log m)$ for the outer
  function $\oplus_m$; the inputs differ (the seed's subfamily requires an odd column;
  in GMWW the vectors $a,b$ are free and need not be the row values of any $g$).

**3c. The full protocol (sum of all rows, then a column, then parities) for $f\diamond
g$.** No source found after a search under: "Karchmer-Wigderson game composition
protocol Alice sends XOR of all rows Bob compares column parity binary search
differing entry"; ""universal relation" composition upper bound protocol "parity" rows
matrix "sum of the rows" OR "xor of the rows" communication complexity depth"; and a
term search ("xor of the rows", "parity of the rows", "sum of the rows", "binary
search", "sends the parity") in the held text layers of item 1 other than Mertz 2022
(19), and in Håstad,
Wigderson, "Composition of the universal relation" (author copy of 26 Sep 1997 from
the KTH page, saved in this run; doi 10.1090/dimacs/013/07, resolved at Crossref:
same title, Hastad, Wigderson, 1993). Håstad, Wigderson (text layer): lower bounds for
$U^{(k)}$; the remark after their Theorem 2 (page not determined) asks to "exhibit a
better protocol for some $k>n$"; no parity-of-rows protocol found there.

**Queries for item 3:** 2 web searches; 20 text layers searched by term; Crossref
queried once.

## 4. N48, claims 1 and 2: guessing the interface, and its price

**The seed.** Claim 1: with $f_c$ the function $f$ with its first $t$ inputs fixed to
$c\in\{0,1\}^t$,
$D\big(f(g(X_1),\dots,g(X_t),y)\big)\le t+\lceil\log(t+1)\rceil+\max\big(D(g),\max_cD(f_c)\big)$.
Claim 2: with $C_1(f)$ the least number of subcubes that cover $f^{-1}(1)$, a formula of
the shape "OR over $\ell$ of AND over $i$ of ($g$ or $\neg g$ applied to row $i$)" has at
least $C_1(f)$ terms, and $\lceil\log C_1(f)\rceil\ge D(f)-\lceil\log m\rceil$.

**4a. Case analysis over the values of a block of inputs.** Found in print.

- Wegener 1987, Sect. 4.4, p. 98 (page image), formula (4.1): for each partition of the
  variables into an $m$-element set $Z$ and an $(n-m)$-element set $Y$,
  $f(y,z)=\bigvee_{c\in\{0,1\}^m}m_c(z)\wedge f(y,c)=\bigwedge_{c\in\{0,1\}^m}(s_c(z)\vee
  f(y,c))$, with $m_c$ the minterm and $s_c$ the maxterm of $c$ (scout's reading of the
  symbols; Wegener defines them earlier, not read in this run). Wegener introduces
  (4.1) as a generalization of his own (2.5), while he discusses "some ideas of the
  construction of McColl and Paterson" (77); they "smuggled" the computation of
  "$m_c(z)$ or $s_c(z)$" into that of $f(y,c)$ (page image p. 98, as read in run 1;
  run 1 dropped "or $s_c(z)$" and credited (4.1) itself to McColl and Paterson, audit
  D8). No depth bound is stated with (4.1) on p. 98. Theorem 4.2 (p. 97,
  page image) uses the case $m=n$: depth at most $n+\lceil\log n\rceil-1$ from the DNF of
  minterms (minterms in depth $\lceil\log n\rceil$, their OR in depth $n-1$).
- Wegener 1987, Sect. 3.1, pp. 40 to 41 (text layer): the Conditional Sum Adder of
  Sklansky "(60 a) and (60 b)" (run 1 wrote "(60)", audit D8): "we compute the sum under the condition that the carry bits have
  certain values. Afterwards we select the right output." Theorem 1.2 (p. 41, text
  layer): for $n=2^k$ it has depth $2\log n+1$ and size $3n\log n+10n-6$. Model:
  circuits over $B_2$; the $n$-bit addition function.
- Relation of (4.1) to claim 1: set beside, relation not determined. Run 1 wrote
  "weaker"; (4.1) is an identity and claim 1 a depth bound, so neither is an instance
  of the other (run 2, item 2 of the dispatch).
  - Printed (p. 98): $f(y,z)=\bigvee_{c\in\{0,1\}^t}m_c(z)\wedge f(y,c)$, here with $m=t$.
  - Seed: $D\big(f(g(X_1),\dots,g(X_t),y)\big)\le t+\lceil\log(t+1)\rceil+\max\big(D(g),\max_cD(f_c)\big)$.
  - The line (scout's derivation, not printed): put $z=(g(X_1),\dots,g(X_t))$ and
    $f(y,c)=f_c(y)$; each term $m_c(z)\wedge f_c(y)$ is an AND of $t+1$ formulas of depth
    at most $\max(D(g),D(f_c))$, so of depth at most $\lceil\log(t+1)\rceil+\max(\dots)$,
    and the OR of $2^t$ terms adds $t$. This is a proof of claim 1 from (4.1), for the
    builder to check; Wegener prints no depth bound with (4.1).
- Relation of the Conditional Sum Adder (Theorem 1.2) to claim 1: set beside, relation
  not determined. Run 1 wrote "a special case in another setting". Printed: one
  addition function, depth $2\log n+1$ for $n=2^k$. Scout's reading: it uses the
  technique of claim 1 (compute under each value of a guessed carry bit, then select),
  applied recursively; Theorem 1.2 is not an instance of the inequality of claim 1.
- Claim 1 with its constants: no source found after a search under: "circuit depth
  guess intermediate values "all possible values" select parallel composition depth t +
  log t Shannon expansion block of variables depth of f(g(x),y)"; and the names
  "conditional sum", "carry select", "(4.1)" in Wegener's text layer. The search extract
  named notes by Slote ("precomputation") and slides of R. Williams on guessing
  intermediate values; neither was opened. Read depth for both: search extract.

**4b. The price: DNF size, subcube covers, depth.**

- The inequality $\lceil\log C_1(f)\rceil\ge D(f)-\lceil\log m\rceil$: no source found
  that states it after a search under: "formula depth at most log of DNF size plus log n
  "cover number" subcubes f^{-1}(1) depth lower bound composition "log m""; and the
  terms "DNF" with "depth" in the text layers of Wegener and of Jukna, Chapter 1. The
  nearest printed statement: Wegener, Theorem 4.2 (p. 97, page image). Relation:
  **weaker** (run 1 wrote "the special case"; run 2 gives the line).
  - Printed: every $f\in B_m$ has depth at most $m+\lceil\log m\rceil-1$ (over $B_2$; the
    proof on p. 97 uses only $\wedge,\vee$ and literals, scout's reading).
  - Seed (the depth half of claim 2): $D(f)\le\lceil\log C_1(f)\rceil+\lceil\log m\rceil$.
  - The line: $C_1(f)\le|f^{-1}(1)|$ (one subcube per point); if
    $|f^{-1}(1)|\le2^{m-1}$ the seed's inequality gives
    $D(f)\le(m-1)+\lceil\log m\rceil$; otherwise apply it to $\neg f$, which has the same
    de Morgan depth. A de Morgan formula is a $B_2$-formula of the same depth. So the
    seed's inequality gives Theorem 4.2. Not conversely: for $f=\bigwedge_m$,
    $C_1(f)=1$ and the seed's inequality gives $\lceil\log m\rceil$, Theorem 4.2 only
    $m+\lceil\log m\rceil-1$.
- The lower bound on the number of terms of a formula "OR of ANDs of $g$ or $\neg g$ on
  rows": no source found after the searches above.
- Scout's remark on notation, for the builder: in `notes/k/K-05-prior-art.md`, Sect. 2.6
  (Laplante, Lee, Szegedy, Lemma 33, p. 11; the note belongs to issue K-05, which the
  board lists as proved; not reread here) $C_1(f)$ is the certificate complexity of $f$
  on 1-inputs (scout's reading of the context there), a different quantity from the
  seed's cover number. The seed's $C_1(f)$ is
  the least number of terms of a DNF for $f$ (scout's reading of the seed's
  definition: a subcube is a term).

**Queries for item 4:** 3 web searches (the third: "depth of composition "case
analysis" on values of inner functions formula f(g_1(x),...,g_t(x),y) depth t + log t +
max lower bound DNF size certificate cover"; nothing nearer found); Wegener read on page images (pp. 97, 98) and on
the text layer (pp. 40 to 41); term searches in the held text layers of Wegener and
Jukna.

## 5. N47, claim 1: the hard family, where composition and strong composition agree

**The seed.** On the inputs where $g(X_i)=g(Y_i)$ implies $X_i=Y_i$, every valid answer
lies in a live row, so a protocol that beats the rule beats it on this family, "where
composition and strong composition are the same game". The rest of claim 1 (mute rows
are the obstacle of the prover; the refuter may use the correlation) is a reading, not
a statement with a printed counterpart; it was not searched.

**5a. The definitions.** Found in print.

- Meir, ECCC TR23-078 rev. 5 (held copy; identifiers and versions in
  `notes/k/K-03b-composition-table-part-2.md`, Sect. 0, audited-pass), Definition 1.5,
  p. 5 (text layer read in this run; K-03b Sect. 2.5 read it on the page image): for
  non-constant $f$ on $m$ bits and $g$ on $n$ bits, $KW_f\circledast KW_g$ gives Alice
  $X\in(f\diamond g)^{-1}(1)$ and Bob $Y\in(f\diamond g)^{-1}(0)$; with $a=g(X)$,
  $b=g(Y)$ the goal is $(i,j)$ with both $a_i\ne b_i$ and $X_{i,j}\ne Y_{i,j}$. P. 5:
  every protocol for $KW_f\circledast KW_g$ solves $KW_f\diamond KW_g$. P. 4: in
  $KW_f\diamond KW_g$ "in any other row" (a row with $a_i=b_i$) "there is no guarantee
  that a solution even exists".
- Relation to the seed: none of the five relation words fits; the seed's sentence
  restricts these definitions to a subfamily of inputs. Scout's reading: on pairs with $X_i=Y_i$ whenever $a_i=b_i$, the
  set of legal answers of the two games is the same, by Definition 1.5 alone. The line
  (mine, run 2): an answer of $KW_f\diamond KW_g$ is $(i,j)$ with $X_{ij}\ne Y_{ij}$; on
  the family, $X_i\ne Y_i$ forces $a_i\ne b_i$ (the contrapositive of its condition), so
  the answer is legal in $KW_f\circledast KW_g$; the converse holds on every input (Meir,
  p. 5). No source read prints that sentence.

**5b. Where printed sources make the two games agree.** Found in print; each differs.

- Monotone setting. Meir rev. 5, p. 5 (text layer): "In the setting of monotone
  circuits, strong composition is equivalent to standard composition [KRW91,
  dRMN+20]", because "the min-terms and max-terms of $f\diamond g$ force the condition
  of strong composition", with a pointer to de Rezende and others, Sect. 3.1.1. Sheet
  K-03b (audited-pass), row dR-2: de Rezende and others, Theorem 3.2, p. 33 (page image
  there): $mKW_f\circledast mKW_g$ reduces to $mKW_f\diamond mKW_g$ for monotone $f,g$;
  Alice keeps row $X_i$ if $g(X_i)=1$ and sets it to $0^n$ otherwise, Bob keeps $Y_i$ if
  $g(Y_i)=0$ and sets it to $1^n$ otherwise; Remark 3.3 (p. 34): the reduction does not
  work in the non-monotone setting. Sheet K-02 (audited-pass), Lemma 8.1, p. 11:
  $R^m_f\otimes R^m_g\le R^m_{f\diamond g}$ for monotone $f,g$. Not reread. Relation: none
  of the five relation words fits. Scout's reading: the reduction does not produce the
  seed's family (a row with $a_i=b_i=0$ becomes $0^n$ on Alice's side and stays $Y_i$ on
  Bob's); it works because a monotone answer needs $X_{ij}=1$ and $Y_{ij}=0$, and no
  such entry lies in a row with $a_i=b_i$ after the reduction. N38, claim 4, of
  `e2/STATE.md` (a seed, not a source) describes the same reduction.
- Intersection properties. Meir rev. 5, Sect. 1 (text layer), after Lemma 1.8: a "Weak
  Intersection Property" asks for $X$, $Y$ with $X_i=Y_i$ for every $i$ with $a_i\ne
  b_i$; the original property asks $X_i=Y_i$ for every $i$. Differs: a condition on
  graphs of inner functions in Meir's proof, not on the inputs of one game.
- Dinur, Meir, ECCC TR16-035 rev. 2 (held copy; identifiers in sheet K-03a), in the
  proof for $KW_{f\diamond\oplus_n}$, inner parity on $n$ bits (run 2, audit D9; run 1
  wrote $f\diamond\oplus_m$) (text layer, Sect. 7.1, "Basic idea" of the proof of the
  Main Lemma): the "revealed rows" $R$ are made to
  satisfy $X_i=Y_i$ for every $i\in R$, by choosing $a,b$ that agree on $R$. Differs: a
  step inside one proof, for parity as inner function. Read depth: one paragraph.
- Search record for the sentence itself: no source found after a search under:
  ""strong composition" KRW inputs where rows with equal inner value are identical
  standard composition equivalent restricted inputs hard distribution";
  "Karchmer-Wigderson composition "X_i = Y_i" whenever "g(X_i) = g(Y_i)" protocol must
  answer in row where values differ lower bound composition"; and the terms "same
  game", "coincide", "hard distribution", "$X_i=Y_i$", "identical rows" in the text
  layers of Meir rev. 5 and Dinur, Meir rev. 2.

**Queries for item 5:** 2 web searches; term searches in Meir rev. 5 and Dinur, Meir
rev. 2; sheets K-02, K-03b quoted.

## 6. N47, claims 2 and 3: the cut, and the leaves of rows and columns

**The seed.** Claim 2: cut a formula for $f\diamond g$ at depth $\tau$ below the root, so
that it reads $\mathrm{Top}(G_1,\dots,G_r)$ with $\mathrm{Top}$ of depth $\tau$; then
some $G_\ell$ depends on at least $D(f)-\tau-\lceil\log m\rceil$ rows, and for every row
some $G_\ell$ depends on at least $D(g)-\tau-\lceil\log n\rceil$ entries of that row; it
uses "a function of $t$ variables has depth at most $t+\lceil\log t\rceil$". Claim 3:
every row of variables carries at least $L(g)$ leaves, every column at least $L(f)$
leaves, so $L(f\diamond g)\ge\max(m\,L(g),\,n\,L(f))$.

**6a. Leaves per block: the restriction that fixes all blocks but one.** Found in print,
for special outer functions.

- Gavinsky, Meir, Weinstein, Wigderson, ECCC TR13-190 rev. 11, Sect. 3.2.1, Theorem
  3.10, p. 22 (text layer read in run 1; sheet K-03a, row GM-4, audited-pass; not in the
  journal version, K-03a, Sect. 0.4; run 2, audit D4):
  $L(\vee_m\diamond f)=m\cdot L(f)=L(\vee_m)\cdot L(f)$ for $f\colon\{0,1\}^n\to\{0,1\}$,
  called "well known (see, e.g., [Weg87, Chapter 10])". Proof on the page: assume
  $f(0)=0$; fixing every instance but the first to $0$ turns a formula for
  $\vee_m\diamond f$ into one for $f$ on the first instance, so at least $L(f)$ leaves
  belong to it; leaves of different instances are distinct. Model: de Morgan formulas,
  size = leaves. Whether $f$ must be non-constant: not stated in the source (as K-03a
  notes).
- Wegener 1987, Ch. 10, Sect. 10.2, Theorem 2.1, p. 302 (text layer), proof p. 303
  (page image): (i) $L_\Omega(f\times g)=L_\Omega(f)+L_\Omega(g)$ for all $f$, $g$ and
  bases $\Omega$ (direct product, two outputs); (ii) $L_\Omega(\vee(f\times
  g))=L_\Omega(f)+L_\Omega(g)+1$ if $\vee\in\Omega$ and $f,g$ are not constant. Proof of
  (ii): fix $x=a\in f^{-1}(0)$; the formula then computes $g$, so it has at least
  $L_\Omega(g)+1$ leaves labelled by $y$-variables; the same for $x$. Wegener's $L$
  counts gates, so $L+1$ is the number of leaves.
- Relation of GMWW, Theorem 3.10, to the row half of claim 3: its lower-bound half is
  **a special case** (run 2 gives the line).
  - Printed: $L(\vee_m\diamond h)\ge m\,L(h)$ (with equality) for
    $h\colon\{0,1\}^n\to\{0,1\}$.
  - Seed: $L(f\diamond g)\ge m\,L(g)$ for every $f$ on $m$ bits and $g$ on $n$ bits that
    depend on all their inputs.
  - The line: $f=\vee_m$ depends on all its inputs; put $g=h$. The equality of Theorem
    3.10 (the upper bound) is not part of the seed's claim.
- Relation of Wegener, Ch. 10, Theorem 2.1 (ii), to the row half of claim 3: set beside,
  relation not determined in general. Printed: $L_\Omega(\vee(f\times
  g))=L_\Omega(f)+L_\Omega(g)+1$ (gates) for two non-constant functions on disjoint
  variables. For $f=g$ it reads $L(\vee_2\diamond f)=2L(f)+1$ gates, that is
  $2(L(f)+1)$ leaves: then it is the case $m=2$, outer $\vee_2$, of the seed's row half
  (with equality). For $f\ne g$ the seed's claim (one inner function) does not cover it.
- Scout's reading on both: for a general outer $f$ depending on all inputs,
  the seed fixes the other rows so that row $i$ decides; this general form, and the
  bound $L(f\diamond g)\ge m\,L(g)$ for every such $f$, was not found printed.
- The column half ($n\,L(f)$, by restricting each row to two strings that differ in one
  position): no source found after the searches below.

**6b. The cut at depth $\tau$; formulas with a restricted top.** No source found that
states claim 2 after a search under: "formula size of block composition lower bound
L(f⋄g) ≥ m·L(g) restriction fix other blocks each block carries L(g) leaves "n L(f)"
column"; "formula for composed function cut at depth top formula subformulas depend on
many blocks "top" "bottom" composition depth lower bound restriction two strings
differing in one position". Nearest, by abstract only:

- Hao Wu, "A nearly-$4\log n$ depth lower bound for formulas with restriction on top",
  arXiv 2404.15613 (resolved at the arXiv API in this run: that title, Hao Wu, published 24
  Apr 2024, entry updated the same day, so one version as far as the API shows; the
  other date in the reply is the time of the query). Abstract: Mihajlin and Sofronova (CCC 2022) proved that for some
  $f\colon\{0,1\}^n\to\{0,1\}$ and $g\colon\{0,1\}^n\to\{0,1\}^n$ the XOR composition
  $f(g(x)\oplus y)$ is not computable by an AND of $2^{(\alpha-\varepsilon)n}$ formulas
  of size at most $2^{(1-\alpha/2-\varepsilon)n}$, for constants $0<\alpha<0.4$,
  $0<\varepsilon<\alpha/2$. Read depth: abstract. Differs (by the abstract): lower bounds
  for formulas whose top is an AND of many formulas; not a statement on how many rows a
  part below the cut depends on.
- Mihajlin, Sofronova, "A better-than-$3\log n$ depth lower bound for De Morgan formulas
  with restrictions on top gates", CCC 2022, doi 10.4230/LIPIcs.CCC.2022.13 (printed on
  p. 13:1; doi.org redirects to the Dagstuhl page of that DOI, checked in run 1).
  Versions: see Sect. 0; the latest is ECCC TR22-033 rev. 2 of 4 Jan 2023, read in run 2
  (audit D5). **Rev. 2, Theorem 1 (Main lemma), p. 3 (page image, run 2):** with
  probability $1-o(1)$ for a random $f\colon\{0,1\}^n\to\{0,1\}$ there is
  $g\colon\{0,1\}^n\to\{0,1\}^n$ such that $f\boxplus g$ (Definition 4, p. 3:
  $(f\boxplus g)(x,y)=f(g(x)\oplus y)$) is not computable by an AND (or OR) of
  $2^{(2\alpha-\varepsilon)n}$ formulas of size at most $2^{(1-\alpha-\varepsilon)n}$,
  "for constant $0<\alpha<\frac15$ and constant $0<\varepsilon<\alpha$" (the quantifier
  on $\alpha,\varepsilon$ stands last in rev. 2; restated on p. 7, text layer). The
  earlier CCC version, read in run 1, states the same bound as Theorem 7 (p. 13:3, page
  image), with the quantifier on $\alpha,\varepsilon$ first and "AND" only; p. 13:4
  (text layer) adds that AND could be replaced by OR. The CCC wording, for the record:
  Theorem 7 (Main lemma), p. 13:3: for any
  $0<\alpha<\frac15$ and any constant $0<\varepsilon<\alpha$, with probability $1-o(1)$
  for a random $f\colon\{0,1\}^n\to\{0,1\}$ there is $g\colon\{0,1\}^n\to\{0,1\}^n$ such
  that $f\boxplus g$, with $(f\boxplus g)(x,y)=f(g(x)\oplus y)$ (Definition 6, p. 13:3),
  is not computable by an AND of $2^{(2\alpha-\varepsilon)n}$ formulas of size at most
  $2^{(1-\alpha-\varepsilon)n}$. P. 13:4 (text layer): AND may be replaced by OR; the
  proof walks down the formulas tracking a subadditive measure ("top-down approach",
  abstract). Model: De Morgan formulas, size; non-uniform. Read depth: pp. 13:1 to 13:4;
  the proofs not read. Relation to claim 2: none of the five relation words fits.
  Scout's reading: it bounds the size of the parts below a cut of a special shape (a top
  of AND gates), for one XOR composition with a multi-output inner $g$; it says nothing
  on how many rows a part depends on. Scout's remark: the inner $g$ has $n$ output bits,
  so this is also a multi-output composition (item 1), in which a lower bound holds.
- The fact the seed uses: Wegener 1987, Theorem 4.2, p. 97 (page image): every $f\in
  B_n$ has depth at most $n+\lceil\log n\rceil-1$ (over $B_2$). Relation (the line:
  $n+\lceil\log n\rceil-1<t+\lceil\log t\rceil$ at $n=t$; the transfer to the de Morgan
  basis is the reading below, since a $B_2$ bound alone does not bound de Morgan
  depth): stronger than
  the seed's "$t+\lceil\log t\rceil$" by 1, over the basis $B_2$; for the de Morgan basis
  the count of the proof (minterms in depth $\lceil\log n\rceil$, OR of at most
  $2^{n-1}$ of them in depth $n-1$) also uses only $\wedge,\vee$ and literals (scout's
  reading of the proof on p. 97).
- Also opened, not nearer: Tal, "Properties and applications of Boolean function
  composition", ECCC TR12-163 (original; title page read; saved in this run): the
  abstract treats sensitivity, block sensitivity, degree, certificate complexity and
  decision-tree complexity under composition; a term search of its text layer found no
  passage on formula size.

**Queries for item 6:** 2 web searches; 1 arXiv API query; 1 DOI resolution; GMWW,
Wegener and Mihajlin, Sofronova read at the places named; Tal 2012 term search.

## 7. Summary, one row per claim

Relation words and verdicts are the scout's reading, with the reasons given in the
sections above. "Search record" rows are open at the end.

| Seed, claim | Nearest printed statement | Relation (scout's reading) | Row status |
| --- | --- | --- | --- |
| N49, 1 (iterate of $H$ shallow) | Wegener, Sect. 3.2, Lemma 2.1, Lemma 2.2, Thm 2.1, pp. 51 to 52: carry-save adders, iterated addition in depth $O(\log n)$ against $O(\log^2n)$ | none fits; scout's reading (not printed): a different kernel with the same shape of statement | sourced (page images) for Wegener's statements; search record for the claim |
| N49, 1 (depth fails to add up for multi-output maps, as a statement) | none; nearest: K-02 item H (direct sum of relations), K-18 row 12 and Mertz 2022 (space), Ignatiev and others Defs 5, 7 and the XOR-KRW conjecture (Ignatiev and others Conj. 6; Mihajlin, Smal Conj. 11: depth is expected to grow, for a multi-output inner map) | differs (each in Sect. 1b) | search record |
| N49, 3 (telescoping of encodings) | He, Rossman, abstract (invariance under $M_i\mapsto\pi_{i-1}M_i\pi_i^{-1}$) | none fits | search record; He, Rossman at abstract depth |
| N49, 2 (count of formulas) | Jukna, proof of Thm 1.23, p. 31: $N_{dM}(t,n)\le4^t(2n+2)^t$; Wegener, Lemma 3.1, p. 93: $F(b,n)=(n+2)^{b+1}64^b$ | Jukna: stronger, it gives the seed's count: $N_{dM}(s,2c)^c\le(32c)^{cs}\le2^{cs\log(32c)+c\log s}$ (size read as leaves; Sect. 2a; run 2, D1). Wegener: set beside, relation not determined ($B_2$, gates, functions) | sourced (page images) |
| N49, 2 (depth of almost all) | Wegener, Thm 4.1, p. 97; Lemma 4.1, p. 96 | none fits: random $f\in B_n$, not the family of kernels | sourced (page images pp. 96, 97; p. 96 in run 2, audit D2) |
| N49, 2 (number of kernels) | none opened (OEIS A034383 by search extract) | — | search record |
| N48, 4 (last step: search by parities) | Chukhin and others, Sect. 1.1, p. 3; GMWW rev. 11, Sect. 3.1.1 and Prop. 3.5 | the step: the same, up to rounding ($CC(KW_{\mathrm{XOR}_m})\le2\log m$ run on one column; run 2, D3); claim 4 as a whole: set beside, relation not determined; Prop. 3.5: set beside (its shape is my reading) | sourced (text layer) |
| N48, 4 (cost $n+\lceil\log n\rceil+2\lceil\log m\rceil$) | GMWW rev. 11, Thm 1.11, p. 9 and Sect. 4.1, p. 24: $C(R_{\oplus_m\diamond U_n})\ge2\log m+n-O(\log\log m)$ | none fits: a lower bound for another relation | sourced (text layer; rev. 11 only, not in the journal version, D4); search record for the protocol |
| N48, 1 (guessing $t$ bits) | Wegener (4.1), p. 98; Conditional Sum Adder, Thm 1.2, p. 41 | (4.1): set beside, relation not determined (an identity; claim 1 follows from it by a depth count of mine, Sect. 4a); Thm 1.2: set beside, relation not determined | sourced (page image p. 98; text layer p. 41); search record for the constants |
| N48, 2 (DNF terms; $\lceil\log C_1\rceil\ge D-\lceil\log m\rceil$) | Wegener, Thm 4.2, p. 97 (minterm DNF) | Thm 4.2 is weaker than the depth half of claim 2: $C_1(f)\le|f^{-1}(1)|$ turns the seed's inequality into $D(f)\le m+\lceil\log m\rceil-1$ (Sect. 4b) | search record |
| N47, 1 (composition = strong composition on the family) | Meir rev. 5, Def. 1.5, p. 5; p. 5 (monotone equivalence); K-03b dR-2; K-02 Lemma 8.1 | none fits; scout's reading: the seed's sentence restricts Def. 1.5 to a subfamily; the monotone passages differ | sourced (text layer; K-03b read Def. 1.5 on the image); search record for the sentence |
| N47, 2 (the cut at depth $\tau$) | Mihajlin, Sofronova, ECCC TR22-033 rev. 2 (latest), Thm 1, p. 3 (= CCC 2022 Thm 7, p. 13:3; formulas with an AND or OR on top); Wu 2024 (abstract); Wegener Thm 4.2 for the fact used | none fits; Wegener Thm 4.2 against the fact used: stronger by 1 (Sect. 6b) | search record; rev. 2 Thm 1 sourced (page image p. 3, run 2, D5) |
| N47, 3 (rows carry $L(g)$ leaves) | GMWW rev. 11, Thm 3.10, p. 22 ($\vee_m\diamond f$; rev. 11 only, not in the journal version, D4); Wegener Ch. 10, Thm 2.1, pp. 302 to 303 | the lower-bound half of Thm 3.10 is a special case (outer $f=\vee_m$); Wegener Thm 2.1 (ii): for equal inner functions the special case $m=2$, otherwise set beside (Sect. 6a) | sourced (text layer; Wegener proof on page image) |
| N47, 3 (columns carry $L(f)$ leaves) | none | — | search record |

Claims of the seeds that the dispatch did not list, and that this run did not search:
N47, claim 4; N48, claims 3 and 5; N49, claim 4. They are readings or rest on other
seeds (N51, N53).

## 8. Not verified

- Text-layer readings (formulas not checked on a page image): GMWW rev. 11, pp. 9, 20
  to 22, 24; Chukhin and others, p. 3; Meir rev. 5, pp. 4, 5 and Sect. 1 after Lemma
  1.8; Dinur, Meir rev. 2, Sect. 7.1; Ignatiev and others, pp. 3 to 4; Wegener,
  pp. 40 to 41, 302; Mertz 2022, abstract; Chukhin, Kulikov, Mihajlin, Smal
  2026, Sects 1 and 7. Subscripts and exponents there were read from extracted text.
- Versions: for every held copy I used the version named in the audited sheet that
  cites it; I did not list versions again. Run 2 added two cautions: GMWW Thm 1.11 and
  Thm 3.10 are in ECCC rev. 11 and not in the journal version (K-03a, Sect. 0.4; audit
  D4); Mihajlin, Sofronova is now read in its latest version, ECCC TR22-033 rev. 2
  (Thm 1, p. 3), the original report and rev. 1 not opened (audit D5). For Wegener and Jukna one edition is known
  to me. Whether later versions of Ignatiev and others (ECCC TR22-016) exist was not
  checked.
- Sources named by the sources read and not opened: Paterson, Pippenger, Zwick 1992
  (carry save networks); Ofman 1963; Wallace 1964; Sklansky 1960; McColl, Paterson
  1977; Gaskov 1978; Riordan, Shannon 1942; Lupanov 1960; Uhlig 1974; Feder,
  Kushilevitz, Naor; Buhrman and others (catalytic computation); Miles (arXiv
  1312.3193); Mihajlin, Sofronova, ECCC TR22-033 (the CCC version was opened); notes of
  Slote and slides
  of R. Williams (search extracts).
- Term searches of text layers can miss passages worded otherwise. Every "no source
  found" row rests on the queries listed in its section and on nothing else.
