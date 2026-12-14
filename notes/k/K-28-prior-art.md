# K-28. Prior art for the seeds N51 to N55 (scout run 1)

Scout run of 14 Dec 2026, run 339 on the board; items 2 to 5 completed by scout run 2,
run 343, the same day. A prior-art note: one row per claim of
the seeds that the dispatch names, in the order of the dispatch. It proves nothing and
refutes nothing. The seeds are claims of an analysis session (`e2/STATE.md`, "Origin of
N47 to N57"); they are not sources. Every remark, reading or relation word below is
marked "scout's reading" and is unaudited. A row that says "no source found after a
search under: ..." is a search record. It stays open at the end of this run; it is not
a finding about the literature.

Notation as in `e2/STATE.md`: $D$ is formula depth over $\{\wedge,\vee\}$ with negations
at the leaves (de Morgan), $L$ is the number of leaves, $f\diamond g$ is block
composition (N4), $h^{\diamond k}$ the $k$-fold tree (N7). The game of $f$ is the
Karchmer-Wigderson game: Alice holds $x\in f^{-1}(1)$, Bob holds $y\in f^{-1}(0)$,
they name $i$ with $x_i\ne y_i$.

Read depth words: "page image" (formulas read on a rendered page), "text layer"
(extracted text only), "abstract", "search extract" (a search tool's summary; not
sourced).

## 0. Identification and versions

| Source | Identifier | Resolution | Version read | Other versions |
| --- | --- | --- | --- | --- |
| Gavinsky, Meir, Weinstein, Wigderson (GMWW) | ECCC TR13-190; journal doi 10.1137/15M1018319 | identifiers and versions as resolved in `notes/k/K-03a-composition-table-part-1.md`, Sect. 0.4 (audited-pass); not resolved again in this run | ECCC revision 11 (23 Oct 2017), the held copy `Gavinsky-Meir-Weinstein-Wigderson-2017-universal-relation-ECCC-TR13-190-rev11.pdf` | Journal (SICOMP 46(1), 2017; held IAS copy): a term search of its text layer for "invertible", "binary search", "Karchmer's protocol" finds nothing, and its text has no "Proposition 3.5" with this content. So the passage below is in the ECCC report only (scout's reading of a term search, not of a full read of the journal) |
| Meir, "An Efficient Randomized Protocol for every Karchmer-Wigderson Relation with Three Rounds (An Alternative Proof)" | ECCC TR17-129 (no DOI or arXiv identifier found) | ECCC report page, fetched in this run: author Or Meir; original 27 Aug 2017; revisions 1 to 8, the last on 12 Feb 2018 with this title. Title, author and year match the file's first page ("Revision 8 of Report No. 129 (2017)", dated February 12, 2018) | revision 8, 9 pp., read in full (text layer), saved as `Meir-2018-efficient-randomized-protocol-every-KW-relation-three-rounds-ECCC-TR17-129-rev8.pdf` | original and revisions 1 to 7: not opened. The ECCC page shows that titles alternate between "two rounds", "three rounds" and "a constant number of rounds" across revisions |
| Raz, Wigderson, "Probabilistic communication complexity of Boolean relations" | doi 10.1109/SFCS.1989.63535 | Crossref: that title, Raz and Wigderson, 30th FOCS, 1989, pp. 562 to 567. Match | **not opened**: no open copy found (the IAS page of the paper answered 403; the publisher copy is not open) | none known |
| Kabanets, Koroth, Lu, Myrisiotis, Oliveira, "Algorithms and Lower Bounds for de Morgan Formulas of Low-Communication Leaf Gates" | arXiv 2002.08533 | arXiv API: that title, first author Valentine Kabanets, v1 of 20 Feb 2020, one version listed. Match | v1, 44 pp., saved as `Kabanets-Koroth-Lu-Myrisiotis-Oliveira-2020-de-Morgan-formulas-low-communication-leaf-gates-arXiv2002.08533v1.pdf`; read: Sect. 1 opening (text layer) and a term search | conference or journal versions: not searched |

## 1. N53, claims 1 to 3

### 1.1 N53, claim 1, first sentence: public coins, no error, $2\lceil\log N\rceil+4$ in expectation, every $f$

**Found in print.** GMWW, ECCC rev. 11.

- Definition 3.7 (p. 20, text layer): a "(zero error) public coin protocol" is a
  distribution over deterministic protocols; $RC(\Pi)$ is "the expected length of the
  transcript of $\Pi$ for the worst pair of inputs, where the expectation is over the
  choice of the deterministic protocol"; $RC(R)$ is the least $RC(\Pi)$ over protocols
  for $R$.
- Proof of Proposition 3.5 (p. 21, page image). For $f\colon\{0,1\}^n\to\{0,1\}$ and
  its KW relation $R_f$: $RC(R_f)\le2\log n+4$. The protocol: the shared random string
  picks an invertible $n\times n$ matrix $A$ (over $\mathbb F_2$; the field is not
  stated on the page, scout's reading); $Ax\ne Ay$. Alice sends $(Ax)_1$, Bob replies
  $(Ay)_1$; if they differ they have found $j$; otherwise they go on with index 2, and
  so on. Then $x$ and $y$ differ in parity on the support of row $j$ of $A$, and they
  solve the KW relation of parity on those coordinates "by transmitting at most
  $2\log n$ bits using binary search". Finding $j$ costs at most
  $2\cdot\sum_{k\ge0}(1/2)^k=4$ bits in expectation.
- What the page prints and the seed does not: the source credits "a non-tight version
  of this upper bound" to Håstad, "see [RW89, Theorem 1.4] for a proof of Karchmer",
  and calls its protocol "a tight variant of Karchmer's protocol, which borrows ideas
  from [Bra12]" (p. 21). [RW89] is Raz, Wigderson 1989 above, not opened.
- On the page, verbatim: "the probability that $j$ will not be found after $k$
  iterations is at least $\left(\frac12\right)^k$". Scout's reading: the sum that
  follows needs "at most". Recorded as printed, not corrected.
- Rounding: the source writes $2\log n$ without a ceiling; whether $n$ must be a power
  of 2: not stated in the source.
- Model: zero-error public-coin protocols, cost = worst-case over input pairs of the
  expected transcript length; the relation of an arbitrary $f$ on $n$ bits.
- Relation to the seed (scout's reading): the same bound, $2\log n+4$, in the same
  model. The protocol differs in one point: the seed draws random sets $S$ and halves
  $S$; the source draws the rows of a random invertible matrix and then searches by
  parities inside the support of one row. The seed's ceilings are not in the source.

Set beside it (scout's reading, for context only):

- Meir, ECCC TR17-129 rev. 8, Sect. 1, p. 2 (text layer): "Håstad observed ... (see
  [RW89]): there is a randomized protocol that solves every Karchmer-Wigderson relation
  by transmitting $O(\log n)$ bits"; it "uses a logarithmic number of rounds"; footnote
  2, p. 4: it "solves the universal relation as well". Constant not stated in the
  source.
- Meir, rev. 8, Theorem 3 (p. 3; credited to Jowhari, Săglam, Tardos 2011): a
  randomized three-round protocol solves the universal relation on $n$ bits "with
  probability at least $\frac23$" with $O(\log n)$ bits. Another model: bounded error,
  constant rounds. Sect. 4, p. 6: the two-round protocol of Theorem 4 "is a zero-error
  protocol, i.e., the parties always know whether they succeeded or not".

### 1.2 N53, claim 1, second sentence: the protocol (random $S$, parities, halving)

**Found in print, in a variant.** GMWW rev. 11, proof of Proposition 3.5, p. 21 (page
image), as in 1.1. Relation (scout's reading): the same shape (exchange parities on
random sets until they differ, then binary search by parities on the set where they
differ), with rows of a random invertible matrix in place of independent random sets.
Meir rev. 8, Sect. 5, step 2 (p. 7, text layer) draws random sets $S$ with each
coordinate kept with probability $2^{-t}$ and exchanges the parities of $x|_S$ and
$y|_S$; that serves another purpose there (to isolate one differing coordinate).

### 1.3 N53, claim 1, third sentence: "with a guess the game costs $\lceil\log N\rceil+1$"

**No source found after a search under:** "nondeterministic communication complexity"
with "Karchmer-Wigderson" and "cover"; "Karchmer-Wigderson relation covered by 2n
rectangles" with "log n + 1" and "guess coordinate"; "rectangle covers useless formula
lower bounds"; and a term search ("nondetermin", "cover", "guess") in the text layers of
GMWW rev. 11 and Meir rev. 8. Scout's reading: the seed's "guess" is a nondeterministic
protocol (or a cover of the relation by monochromatic rectangles); none of the pages
read states its cost for the KW game. Nearest, not read: Karchmer, Kushilevitz, Nisan,
"Fractional covers and communication complexity", doi 10.1137/S0895480192238482; a
search extract places a copy on the personal page of a person who is not an author
(`web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf`). Not opened: it is not an author page, a
repository or the publisher. Listed for the owner (Section 7).

### 1.4 N53, claim 2: $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$, and the game for $D_\oplus$

**No source found after a search under:** "Karchmer-Wigderson game" with "parity" and
"XOR at the leaves" and "linear functions at leaves"; "formulas with parity" or "XOR
leaves" or "parities at the leaves" with "De Morgan formula lower bound"; "Karchmer-
Wigderson game formulas whose leaves are parity functions" with "odd set S" and
"characterization"; "Karchmer-Wigderson" with "leaf gates" or "leaves labelled by";
"De Morgan formulas" with "affine" or "linear" leaves, "parity of variables", "depth 2
log n", "simulate XOR leaf", "Khrapchenko substitution". Four web queries; the text
layers of GMWW rev. 11 and of Kabanets and others v1 searched for "Karchmer", "XOR",
"parities".

Passages set beside it (scout's reading on each relation):

- Kabanets, Koroth, Lu, Myrisiotis, Oliveira, arXiv 2002.08533 v1, Sect. 1, printed
  pp. 1 to 2 (text layer; the page break not checked on an image). The model
  $\mathrm{FORMULA}\circ\mathcal G$: "Boolean formulas whose leaves are labelled by an
  arbitrary function from a fixed class $\mathcal G$", with $\mathcal G=\mathrm{XOR}$ as
  a case. On formulas of size $n^{1+\varepsilon}$ over parity gates: "Note that de
  Morgan formulas of size $n^{3+\varepsilon}$ can simulate such devices." Relation: the
  same model as $D_\oplus$; the statement is the size analogue of the right-hand
  inequality, not the depth form. The source names no Karchmer-Wigderson game for the
  model (term search: no "Karchmer" in the text layer).
- GMWW rev. 11, proof of Proposition 3.5, p. 21 (page image): once the players know a
  set (the support of a row of $A$) on which the parities of $x$ and $y$ differ, they
  finish "by transmitting at most $2\log n$ bits using binary search". Relation: a
  special case, in game form, of the step behind the right-hand inequality (from an
  agreed set with differing parities to a differing coordinate, at $2\log n$ bits).
  The source does not define $D_\oplus$ or a game for it.
- Chukhin, Kulikov, Mihajlin, arXiv 2410.10189 v3, Sect. 1.1, p. 3: $KW_{\mathrm{XOR}_m}$
  "can be solved in $2\log m$ bits", deterministic. Quoted from the unaudited note
  `notes/k/K-27-prior-art.md`, item 3a; not reread here. Same step as above.

### 1.5 N53, claim 3: pairs at Hamming distance at most $d$, by a syndrome

**Found in print for $d=1$ (in the universal relation); for general $d$ found only in
another setting (document exchange), not for the game.**

- Meir, ECCC TR17-129 rev. 8, Sect. 3, pp. 4 to 5 (text layer, read in full). "A
  deterministic two-round protocol that solves the universal relation in the special
  case where Alice and Bob get inputs that disagree on exactly one coordinate. The
  protocol transmits $O(\log n)$ bits." Inputs $x\ne y\in\{0,1\}^n$; $n+1$ a power of 2
  (else pad with 0s, which "increases $n$ by a factor of at most 2"). Alice sends 0 if
  $x$ is the centre $c_x$ of its ball in the Hamming code, else the coordinate where
  $x$ and $c_x$ differ; Bob answers with the differing coordinate, using the Hamming
  code. The constant in $O(\log n)$: not stated in the source ("it is not hard to see").
  Remark 5 (p. 5): the protocol "was discovered independently by Mauricio Karchmer and
  Avi Wigderson, and by Benjamin Rossman"; Tardos and Zwick 1997 used the Hamming code
  for a deterministic protocol for the universal relation in general, of cost $n+2$.
  The first page adds that "a very similar protocol" appears in the M.Sc. thesis of
  Mert Săglam (2011), not opened. Relation: a special case ($d=1$; exactly one
  differing coordinate, where the seed allows $1\le$ distance $\le d$). Scout's
  reading: Alice's message (an index in $\{0,\dots,n\}$) carries the same information
  as the syndrome of $x$ in the Hamming code; the seed's protocol has Alice send the
  syndrome. Since the universal relation contains the game of every $f$, the source
  covers every $f$ at $d=1$ (the source says that every KW relation reduces to the
  universal relation, p. 3).
- Cheng, Li, "Efficient Document Exchange and Error Correcting Codes with Asymmetric
  Information", arXiv 2007.00870 v3 (arXiv API: that title, first author Kuan Cheng,
  v1 of 2 Jul 2020, v3 of 16 Nov 2020; the file's stamp reads v3, 16 Nov 2020), Sect.
  1, printed pp. 1 to 2 (text layer; page break not checked). Document exchange: Alice
  and Bob hold $x,y\in\{0,1\}^n$ with $D(x,y)\le k$, "the goal is for one party to
  learn the other party's string". "For both Hamming distance and edit distance, it is
  known that if $D(x,y)\le k$, then the optimal communication complexity in the
  document exchange problem is $\Theta(k\log(n/k))$, and this can be achieved by a
  deterministic one-round protocol"; for Hamming distance there are efficient
  deterministic one-round protocols "using checksum decoding of error-correcting codes
  such as Algebraic Geometry codes ..., BCH codes". The source cites earlier work for
  this and proves none of it here. Relation: the main step of the seed's protocol
  (after one message Bob knows $x$) in another setting, with the bound in
  $\Theta(\cdot)$ only; the KW game is not named. The seed's exact count
  $d\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$: not found.
- Searched under: "Karchmer-Wigderson relation inputs at Hamming distance at most d"
  with "syndrome" and "error-correcting code"; "Alice holds x Bob holds y Hamming
  distance at most d one message syndrome BCH code d log n"; "Săglam M.Sc. thesis"
  with "universal relation Hamming distance". Three web queries. The second search
  name, "equality" with "syndrome", was folded into the first two queries.
- Not opened: Săglam, M.Sc. thesis 2011 (Meir gives a URL on a university home page;
  not fetched in this run); Tardos, Zwick 1997; Jowhari, Săglam, Tardos 2011 (arXiv
  1012.4889 by a search extract; not resolved, not opened). Proposed for a second run.

**Queries for item 1:** 9 web searches; 2 page fetches (ECCC page of TR17-129; the IAS
page of Raz, Wigderson, which answered 403); 2 arXiv API queries; 1 Crossref query.
Opened: GMWW rev. 11 (pp. 20 to 21; p. 21 on a page image) and a term search of the
GMWW journal copy; Meir rev. 8 (read in full, text layer); Kabanets and others v1
(Sect. 1 opening and a term search); Cheng, Li v3 (Sect. 1 opening, text layer).

## 2. N51, claims 1 to 4 (searched; no row beyond the search record)

**No source found after a search under:** "KRW conjecture composition multi-output
functions" with "several output bits", "factorization", "intermediate encoding";
"iterated composition Boolean function depth" with "factor through" a wider alphabet,
"tree evaluation", "telescoping encoding decoding cancel levels"; "Karchmer-Wigderson
relation of a multi-output function composition" with "functions with multiple
outputs", "intermediate values", "one output bit". Three web queries, for: the
factorization $h=\rho\circ\nu$ of a one-bit kernel and the interface map
$M=\nu\circ\rho^{\times m}$ (claims 1 and 2); the bound
$D(M)\ge\max(D(\rho),\max_jD(\nu_j))\ge D(h)/2$ (claim 3); the reading of claim 4.

Leads for a second run, not read in this run:

- The unaudited note `notes/k/K-27-prior-art.md`, item 1b, records a larger search on
  composition of maps with many output bits (six web queries and a term search of 20
  held text layers); it reports no source, and names as nearest Ignatiev, Mihajlin,
  Smal, ECCC TR22-016 rev. 1 (held copy), Definition 7: the generalized KW game of a
  map $f\colon\{0,1\}^n\to\{0,1\}^r$ (given $x,y$ with $f(x)\ne f(y)$, find $i$ with
  $x_i\ne y_i$). Not reread here: the run stopped while extracting that page (the
  extraction finished; the text was not read). Scout's reading, unchecked: the cost of
  that game is not the seed's $D$ of a map (the largest depth of an output bit), so the
  relation would at best be "the same in another model".
- The restriction step of claim 3 (fix all blocks but one; the outer function becomes
  $\rho$ or its negation) is of the kind found printed for $\vee_m$ only, in GMWW rev.
  11, Theorem 3.10, p. 22, as quoted in the unaudited note K-27, item 6a. Not reread.

### 2.1 Run 2 (run 343): N51, one row per claim

Run 2 added two web queries and read the lead of run 1. Search names for N51 over both
runs: (i) "multi-output" or "several output bits" with "KRW" and "composition"; (ii)
"factor through" a wider alphabet, "factorization", "functional decomposition"
(Ashenhurst, Curtis) with "formula depth" and "iterated composition"; (iii)
"intermediate values" or "intermediate encoding" with "depth of composition"; (iv)
"$D(f\circ g)\ge\max$" or "at least $\max(D(f),D(g))$" with "restriction", "inner",
"outer", "trivial lower bound". Five web queries in all (three in run 1, two in run
2). The run-2 queries, verbatim: "Ashenhurst Curtis functional decomposition h(x) =
F(φ(x)) Boolean function formula depth iterated composition tree lower bound KRW";
""composition" Boolean functions depth "D(f ∘ g) ≥ max" OR "at least max(D(f), D(g))"
restriction lower bound inner outer function depth trivial lower bound". Neither
returned a passage on formula depth of a factorized kernel; the second returned
decision-tree composition results only (search extracts; not opened, another model).

The lead read in run 2:

- Ignatiev, Mihajlin, Smal, "Super-cubic lower bound for generalized Karchmer–Wigderson
  games", ECCC TR22-016 rev. 1, the held copy (title page: "Revision 1 of Report No. 16
  (2022)", dated December 6, 2022; identifier not resolved again in this run; the
  first-page header matches the title and the report number). Sect. 1.1 (text layer;
  the page numbers were not checked; the unaudited note K-27 gives pp. 3 to 4).
  - Definition 5 (credited to Mihajlin, Smal): for $k\mid n$, $f\colon\{0,1\}^n\to\{0,1\}$
    and $g_1,\dots,g_m\colon\{0,1\}^k\to\{0,1\}^k$, the XOR-composition
    $f\boxplus_m(g_1,\dots,g_m)$ applies $f$ to the $n/k$ blocks
    $g_1(x_{i,1})\oplus\dots\oplus g_m(x_{i,m})$, $i\le n/k$. Conjecture 6 (the XOR-KRW
    conjecture): there are $m\in\mathbb N$ and $\epsilon>0$ such that for all $n,k$ with
    $k\mid n$ and every non-constant $f$ there is $g\colon\{0,1\}^k\to\{0,1\}^k$ with
    $D(f\boxplus_mg)\ge D(f)+\epsilon k-O(1)$. The source says that the authors of
    the conjecture showed that it implies a separation of $\mathsf P$ and
    $\mathsf{NC}^1$.
  - Definition 7: the generalized KW game of $f\colon\{0,1\}^n\to\{0,1\}^r$: Alice gets
    $x$, Bob gets $y$, with the promise $f(x)\ne f(y)$; they find $i$ with $x_i\ne y_i$.
    The universal relation $U_n$ "is exactly the generalized Karchmer–Wigderson game for
    the identity function".

Rows:

| N51 claim | Verdict |
| --- | --- |
| 1. $h^{\diamond k}=\rho\circ M^{[k-1]}\circ\nu^{\times m^{k-1}}$ and $D(h^{\diamond k})\le D(\rho)+(k-1)D(M)+D(\nu)$ | No source found after a search under the names (i) to (iii) above, and the term search of 20 held text layers recorded in the unaudited note K-27, item 1b (not repeated). Nearest: Ignatiev, Mihajlin, Smal, Def. 5 and Conj. 6, a composition through inner maps with $k$ output bits. Relation (scout's reading): none of the five words fits. Def. 5 is one level, with XOR of the outputs of $m$ inner maps; it does not factor a one-bit kernel and does not iterate an interface map |
| 2. For a one-bit kernel, output bit $j$ of $M$ is $\nu_j\diamond\rho$ | No source found after a search under the names (i) to (iii) |
| 3. $D(M)\ge\max(D(\rho),\max_jD(\nu_j))\ge D(h)/2$, by restriction | No source found after a search under the names (i) to (iv). The restriction step (fix all blocks but one) is printed for the outer function $\vee_m$ only, in GMWW rev. 11, Theorem 3.10, p. 22, as quoted in the unaudited note K-27, item 6a, and in sheet K-03a, row GM-4 (audited-pass); not reread here. Relation: a special case of the restriction step, for size and $\vee$, not of the bound on $D(M)$. Ignatiev, Mihajlin, Smal, Def. 7: a game for maps with several output bits. Scout's reading: its cost (find $i$ when $f(x)\ne f(y)$) is not the seed's $D$ of a map (the largest depth of one output bit); the relation would be "the same in another model" at most, and is not claimed |
| 4. No factorization gives less than $(k+1)D(h)/2$ by claim 1; the scheme is circular for one bit | No source found after a search under the names (i) to (iii). A reading of claims 1 and 3, not a statement that a source could print as it stands (scout's reading) |

Clock: item 2 done at 08:47 (`date` read just after it).

## 3. N55, claims 1 to 3

Run 1 stopped before this item. Run 2 (run 343): three web queries, verbatim:

- "random Boolean function composition with itself f(f(x_1),...,f(x_m)) = f(σ(x))
  probability doubly exponentially small "self-similar" OR "self-reducible"";
- ""functional equation" random Boolean function probability satisfies identity
  composition counting argument "for almost all" Boolean functions no reduction
  projection";
- ""downward self-reducible" random function OR "random Boolean function" not
  self-reducible counting circuits oracle gate one query small depth reduction".

Names used: "self-similar", "self-reducible", "downward self-reducible", "functional
equation", "random Boolean function", "composition with itself", "for almost all". The
search extracts named: Brodsky, Pippenger on random Boolean formulas (iterated maps of
the probability of 1, not an identity in $h$); Gilmer, Saks on composition limits of
complexity measures; work on downward self-reducibility of structured problems (AND,
majority, TFNP). Read depth for all of these: search extract. None was opened; by the
extracts none states a probability bound for an identity of the form
$h\diamond h=h\circ\sigma$ (scout's reading of the extracts, not sourced).

Audited sheets searched by `grep` for "self-similar", "self-reduc", "functional
equation", "random function", "almost every", "Riordan", "number of formulas".

Passages set beside N55 from the audited sheets (not reread here):

- Sheet `notes/k/K-05-prior-art.md` (status claimed there: sourced for its Section 2),
  Sect. 2.10: Allender, Koucký, Definition 3.2 (p. 14:12, page image, as the sheet
  records): $f_n$ is downward self-reducible to $f_{m(n)}$ by a pure reduction of depth
  $d$ and size $s(n)$ if some circuit of depth at most $d$ and size at most $s(n)$, of
  fan-in-two AND and OR gates, NOT gates and oracle gates for $f$ on inputs of size at
  most $m(n)$, computes $f_n$. Propositions 3.3, 3.4, Corollary 3.5: AND, OR, word
  problems of finite monoids, MOD-$q$ have such reductions of depth $O(1/\epsilon)$ to
  inputs of size $n^\epsilon$. Relation to N55 (scout's reading): none of the five words
  fits. The identity $h\diamond h=h\circ\sigma$ is a reduction of $h\diamond h$ to one
  call of $h$ above a map $\sigma$ of small depth; the source defines such reductions
  for families, proves them for structured families, and says nothing of random
  functions in the passage the sheet records.
- Sheet `notes/k/K-03a-composition-table-part-1.md` (status: sourced), Sect. 1: EI
  Theorem 2.7, p. 5, cited by EI from Riordan, Shannon: a random $f$ on $\{0,1\}^k$ has,
  with high probability, $D(f)\ge k-O(\log k)$. Relation: the background fact behind
  N55, claim 4 ($D(h)\approx m-\log\log m$); not one of the claims named here.

Rows:

| N55 claim | Verdict |
| --- | --- |
| 1. $h$ uniform on $m\ge6$ bits, $\sigma\colon\{0,1\}^{m\times m}\to\{0,1\}^m$ fixed: $\Pr[h\diamond h=h\circ\sigma]\le2(3/4)^{2^{m-3}}$ | No source found after a search under the three queries above |
| 2. The proof: the strings $X(r,r';c)$, the forced equations $h(\tau(c))=h(c)$ or $h(\bar c)$, the rank of the equations | No source found after a search under the three queries above. The proof is not a statement that a source would print apart from claim 1 (scout's reading) |
| 3. At most $2^{m2^d(3+2\log m)}$ maps $\sigma$ with output bits of depth at most $d$; so for almost every $h$ no such $\sigma$ of depth at most $m-\log m-\log\log m-7$ | The identity part: no source found after a search under the three queries above. The count of formulas, a step of the claim, is in print in another form: Wegener 1987, Sect. 4.3, Lemma 3.1, p. 93 (at most $(n+2)^{b+1}16^b4^b$ functions in $B_n$ have $B_2$-formulas of size $b$), and Jukna 2012, proof of Theorem 1.23, p. 31 (at most $4^t(2n+2)^t\le(9n)^t$ de Morgan formulas of leafsize at most $t$, $n\ge8$), both as quoted in the unaudited note K-27, item 2a, and not reread here: a lead, not support. Relation (scout's reading): a count by size, from which a count by depth $d$ follows with $t=2^d$; the seed's constant $3+2\log m$ is not printed there |

Clock: item 3 done at 08:48 (`date`).

## 4. N54, claims 1 to 3

Run 1: no query (the paragraph below is from run 1). Run 2 (run 343) wrote this item.

Run 1 wrote: The unaudited note K-27, item 6, searched the neighbouring claim N47,
claim 3 (rows carry $L(g)$ leaves): found for the outer function $\vee$ only (GMWW rev.
11, Theorem 3.10; Wegener 1987, Ch. 10, Theorem 2.1); the column half not found. Not
reread here; a lead, not support.

Run 2: three web queries, verbatim:

- "formula size block composition each block "number of leaves" labelled by variables
  of the block at least L(g) restriction lower bound composed function columns L(f)";
- "Nechiporuk method subfunctions on a block leaves of the block formula lower bound
  composition f∘g "subfunctions" contexts copies of formula for inner function";
- "formula for composed function f⋄g every context fixing other rows restricted formula
  computes g or its negation leaves of row "at least L(g)" composed formula one copy per
  context lower bound amortization leaves shared".

Names used: "leaves per variable" or "per block" with "composition"; "formula size"
with "restriction" and "composition"; "subfunctions" (Nečiporuk) with "block"; "context"
with "subformula" and "copies of the formula". The extracts named lecture notes on the
count of leaves per variable (Khrapchenko-style), Nečiporuk's method (Beame, Grosshans,
McKenzie, Segoufin, arXiv 1608.01932; Klauck, arXiv cs/0111062), Wu 2024 and Mihajlin,
Sofronova 2022 (formulas with restrictions on top). Read depth: search extract, except
the held copy of Beame and others, arXiv 1608.01932 v1, whose Sect. 1 opening was read
on the text layer in this run: "Nečiporuk's method relies on counting subfunctions
induced on blocks in a partition of the input variables"; no bound with constants was
read there.

Passages from the audited sheets (not reread here):

- Sheet K-03a (status: sourced), row GM-4: GMWW rev. 11, Theorem 3.10, p. 22 (page
  image, as the sheet records): $L(\vee_m\diamond f)=m\cdot L(f)=L(\vee_m)\cdot L(f)$
  for any $f\colon\{0,1\}^n\to\{0,1\}$; called "well known (see, e.g., [Weg87, Chapter
  10])"; whether $f$ must be non-constant is not stated in the source; the proof
  assumes $f(\bar0)=0$ without loss of generality.
- Sheet K-18 (status claimed: sourced; scout's remarks there derived), Sect. on the
  table of N33, the row on $L(f\diamond g)\ge r\,L(g)$: the scout of K-18 calls the
  argument "fix all blocks but one so that the outer function is a literal of the
  remaining block", derived and unaudited, and records "No source found after a search
  under" the sheets K-02, K-03a, K-03b, K-04, K-05-PA and a web query; "GM-4 shows
  equality for $f=\vee_m$".
- Sheet R-02 (status as recorded there), the row on Nečiporuk's method in the model of
  decomposable randomized encodings: Ball and others, p. 86:3, "Nečiporuk showed that
  functions with many subfunctions cannot have small formulas or branching programs".

Rows:

| N54 claim | Verdict |
| --- | --- |
| 1. $\sum_jo_{ij}\ge L(g)$ for every row $i$; $\sum_io_{ij}\ge L(f)$ for every column $j$ | Row half: found for the outer function $\vee_m$ only, in the proof of GMWW rev. 11, Theorem 3.10, p. 22 (sheet K-03a, row GM-4; the proof as quoted in the unaudited note K-27, item 6a: fixing every instance but the first to 0 leaves a formula for $f$ on the first instance, so at least $L(f)$ leaves belong to it). Relation: a special case (outer $\vee$). For a general outer function: no source found after a search under the three queries above and the search recorded in sheet K-18. Column half: no source found after a search under the three queries above (and the search of the unaudited note K-27, item 6a) |
| 2. In the composed formula $o_{ij}=o^f_io^g_j$; a formula for $h\diamond h$ with at most $C\,m\,L(h)$ leaves has $\sum_jo_{ij}\le2C\,L(h)$ for at least half of the rows | No source found after a search under the three queries above. Scout's reading: the second sentence is an averaging step; no source would print it apart from a theorem that uses it |
| 3. Contexts: fixing a row $i$ and the other rows so that $f$ depends on input $i$ leaves a formula for $g$ or $\neg g$ on row $i$ with at least $L(g)$ leaves; in the composed formula a context can keep one copy of the formula for $g$; at the floor each context keeps at least the fraction $1/(2C)$ | No source found after a search under the three queries above. Nearest by name: Nečiporuk's method counts the distinct subfunctions on a block (the functions that the contexts of a row induce) and bounds the leaves of the block by them (Beame and others, Sect. 1, text layer, and R-02 as quoted above). Relation (scout's reading): none of the five words fits; Nečiporuk counts how many different contexts there are, the seed counts how many leaves one context keeps. The bound of Nečiporuk with its constants was not read in a full text in this run |

Clock: item 4 done at 08:49 (`date`). The R-02 passage is from its row "Nečiporuk's
method, in the model of decomposable randomized encodings" (status of R-02: sourced at
the depth "sections" for that source, as R-02 claims; text layer there).

## 5. N52, claim 1

Run 1: no query. Run 2 (run 343) wrote this item. Two web queries, verbatim:

- "recursive majority hard distribution defined top-down given the value of a node
  children inputs chosen independently conditioned subtrees independent iterated
  function composition";
- "Karchmer-Wigderson composition "hard distribution" product structure inputs of
  iterated composition tree labelling consistent node values "h(z_w)" fibre
  independent of rest of tree KRW".

Names used: "hard distribution" with "composition" and with "recursive majority";
"product structure" with "KRW"; "conditional independence" ("conditioned",
"independent") with "composition of functions" and "subtrees"; "labelling" with "tree".
The audited sheets were searched by `grep` for "hard distribution", "product
structure", "product distribution", "independen", "labelling".

Passages from the audited sheets (not reread here):

- Sheet K-02 (status: sourced), item 1.10: Karchmer, Raz, Wigderson, Sect. 6, p. 8 (of
  the author copy), the universal relation for composition $U_{k,n}$: on the balanced
  tree $T$ of degree $n$ and depth $k$, each player holds a labelling of all nodes by
  $\{0,1\}$; the pair is legal if the root labels differ and, if the labels differ at
  $v$, they differ at some son of $v$; on a legal pair the players agree on a leaf with
  different labels. The sheet's scout remark: condition (2) must be read for internal
  nodes only.
- Sheet K-03a (status: sourced), item 2.5: Edmonds and others, Def. 1.1, p. 3 and Def.
  2.8, p. 5 (page image, as the sheet records): the same device on the complete $k$-ary
  tree, "it composes $d$ universal relations and no function" (scout's remark of that
  sheet).

Printed passage read in this run:

- Magniez, Nayak, Santha, Sherman, Tardos, Xiao, "Improved bounds for the randomized
  decision tree complexity of recursive majority", arXiv 1309.7565 v1 (arXiv API: that
  title, first author Frédéric Magniez, v1 of 29 Sep 2013, one version listed; saved as
  `Magniez-Nayak-Santha-Sherman-Tardos-Xiao-2013-recursive-majority-randomized-decision-tree-arXiv1309.7565v1.pdf`).
  Sect. 2, printed pp. 4 to 5 (text layer; the page break inferred from the text
  layer, not checked on an image). $3\text{-}\mathrm{MAJ}_h$ is the read-once formula on
  the complete ternary tree of height $h$ with majority gates. The hard inputs are
  defined recursively: $H_0=\{0,1\}$; for $h>0$,
  $H_h=\{(x,y,z)\in H_{h-1}^3: 3\text{-}\mathrm{MAJ}_{h-1}(x),3\text{-}\mathrm{MAJ}_{h-1}(y),3\text{-}\mathrm{MAJ}_{h-1}(z)\text{ not all identical}\}$.
  In the source's words: "The hard inputs consist of instances for which at each node
  $v$ in the ternary tree, one child of $v$ has value different from the value of $v$.
  The hard distribution on inputs of height $h$ is defined to be the uniform
  distribution over $H_h$." The source attributes the use of this distribution to
  Jayram, Kumar, Sivakumar. Model: randomized decision trees (query complexity).

Rows:

| N52 claim 1, sentence | Verdict |
| --- | --- |
| The inputs of $h^{\diamond k}$ correspond one to one to the labellings $(z_v)_v$ with $h(z_w)=(z_v)_i$ whenever $w$ is the $i$-th child of $v$ | No source found after a search under the two queries and the names above. Nearest: the tree labellings of KRW Sect. 6 and of Edmonds and others, Defs. 1.1 and 2.8 (sheets K-02 and K-03a). Relation (scout's reading): none of the five words fits; there each player labels nodes by one bit, for a relation in which no function is computed; the seed labels each node by the string of its children's values, consistent with $h$ |
| Given the value $b$ of $v$, $z_v$ ranges over all of $h^{-1}(b)$, whatever the labels outside the subtree of $v$; given $z_v$, the subtrees of the children are independent | No source found after a search under the two queries and the names above, for a general kernel. Nearest: Magniez and others, Sect. 2, pp. 4 to 5: the recursive definition of $H_h$ builds an input of $3\text{-}\mathrm{MAJ}_h$ from three independent inputs of height $h-1$ whose values form a string of the fibre minus the two constant strings. Relation (scout's reading): a special case in another model: kernel $\mathrm{MAJ}_3$, a subset of each fibre (the strings that are not constant), query complexity; the source states the recursive definition and the uniform distribution, not the independence statement as such |
| "A node passes one bit upward and nothing else" | A reading of the two sentences above (scout's reading); no row of its own |

Clock: item 5 done at 08:50 (`date`).

## 6. Seed check (items 1 and 2 only)

Each sentence of the named claims gets one verdict, for the sources read in this run.
"Found" means a printed statement with the relation given above; it does not mean that
the seed's proof is right.

| Seed sentence | Verdict |
| --- | --- |
| N53.1: public coins, no error, at most $2\lceil\log N\rceil+4$ in expectation, every $f$ | found: GMWW rev. 11, Def. 3.7 (p. 20) and proof of Prop. 3.5 (p. 21), $RC(R_f)\le2\log n+4$; ceilings not in the source |
| N53.1: protocol by random sets, parities, halving $\lceil\log N\rceil$ times | found in a variant: rows of a random invertible matrix, then binary search (same place) |
| N53.1: "with a guess the game costs $\lceil\log N\rceil+1$" | not found |
| N53, "claims 1 and 2 are folklore (memory)" | claim 1: printed, credited by GMWW to Håstad with a proof of Karchmer in Raz, Wigderson 1989, Thm 1.4 (not opened); claim 2: not found |
| N53.2: $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$ | not found; nearest: size analogue in Kabanets and others, p. 1 to 2; the parity-search step in GMWW, p. 21 |
| N53.2: $D_\oplus(f)$ is the cost of agreeing on a set with differing parities | not found |
| N53.3: distance at most $d$, cost at most $d\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$, by a syndrome | found for $d=1$ only (Meir rev. 8, Sect. 3, $O(\log n)$, constant not stated); the step "Bob learns $x$" for general $d$ found in document exchange (Cheng, Li v3, Sect. 1, $\Theta(k\log(n/k))$, cited, not proved there); the exact count not found |
| N51, claims 1 to 4 | not found (three queries; see Section 2) |
| N55, N54, N52 | no verdict: not searched in this run |

Run 2 (run 343) adds these verdicts; the row "N55, N54, N52" above is run 1's and
stands for run 1 only.

| Seed sentence | Verdict (run 2) |
| --- | --- |
| N51, claims 1 to 4 | not found (five queries over both runs; Sect. 2.1) |
| N55, claim 1: $\Pr[h\diamond h=h\circ\sigma]\le2(3/4)^{2^{m-3}}$ | not found |
| N55, claim 2: the proof by forced equations and rank | not found |
| N55, claim 3: the count $2^{m2^d(3+2\log m)}$ and the conclusion for almost every $h$ | not found; the count of formulas by size is printed (Wegener, Lemma 3.1, p. 93; Jukna, p. 31), as quoted in the unaudited note K-27, item 2a, not reread |
| N54, claim 1, rows | found for outer $\vee_m$ only (GMWW rev. 11, Thm 3.10, p. 22; sheet K-03a, GM-4); general outer $f$: not found |
| N54, claim 1, columns | not found |
| N54, claim 2 | not found |
| N54, claim 3 | not found |
| N52, claim 1, the bijection with labellings | not found |
| N52, claim 1, the fibre and the independence of subtrees | not found for a general kernel; a special case in another model, Magniez and others, Sect. 2, pp. 4 to 5 (recursive 3-majority, query complexity) |

## 7. Not verified, and not opened

- GMWW rev. 11, Def. 3.7, p. 20: text layer only. P. 21: page image.
- Meir rev. 8: text layer only, no page image. Its formulas in Sect. 3 are words and
  indices; Claims 1 and 2 (p. 3) have fractions that the text layer garbles; they are
  not used here.
- Kabanets and others, Cheng and Li: text layer only; page numbers inferred from the
  text layer, not checked on an image.
- Not opened (for the owner): Raz, Wigderson 1989 (doi 10.1109/SFCS.1989.63535), no
  open copy found; Karchmer, Kushilevitz, Nisan 1995 (doi 10.1137/S0895480192238482),
  a copy seen only on a non-author's personal page, not used; Săglam, M.Sc. thesis
  2011 (URL in Meir rev. 8, not fetched); Tardos, Zwick 1997; Jowhari, Săglam, Tardos
  2011.
- Everything marked "scout's reading" is unaudited.

Added by run 2 (run 343):

- Ignatiev, Mihajlin, Smal rev. 1: text layer only; page numbers not checked.
- Magniez and others v1: text layer only; page break inferred from the text layer.
- Beame and others v1: Sect. 1 opening, text layer only.
- Passages quoted from the audited sheets K-02, K-03a, K-05-prior-art, K-18, R-02 were
  not reread in their sources. Passages quoted from the unaudited note K-27 (items 2a,
  6a) are leads, not support.
- Search extracts not opened: Brodsky, Pippenger; Gilmer, Saks; Klauck (arXiv
  cs/0111062); Wu 2024; Mihajlin, Sofronova 2022; the decision-tree composition papers
  named by the extracts of item 2.

## 8. Stopping point

Run 1: stopped at 08:45 by the clock, past its 45 minutes: item 1 written; item 2
searched (three queries) with the search record above; items 3, 4 and 5 not started.

Run 2 (run 343): started 08:46, all four items written (N51, N55, N54, N52), ended
08:51 by the clock. Every row that says "no source found after a search under:
..." is a search record and stays open.
