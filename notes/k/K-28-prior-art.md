# K-28. Prior art for the seeds N51 to N55 (scout run 1)

Scout run of 14 Dec 2026, run 339 on the board. A prior-art note: one row per claim of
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

## 3. N55, claims 1 to 3: not started

The run stopped before any search for this item. No query was run.

## 4. N54, claims 1 to 3: not started

No query was run. The unaudited note K-27, item 6, searched the neighbouring claim N47,
claim 3 (rows carry $L(g)$ leaves): found for the outer function $\vee$ only (GMWW rev.
11, Theorem 3.10; Wegener 1987, Ch. 10, Theorem 2.1); the column half not found. Not
reread here; a lead, not support.

## 5. N52, claim 1: not started

No query was run.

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

## 8. Stopping point

The run stopped at 08:45 by the clock, past its 45 minutes: item 1 written; item 2
searched (three queries) with the search record above; items 3, 4 and 5 not started.
