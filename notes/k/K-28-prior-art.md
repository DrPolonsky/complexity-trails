# K-28. Prior art for the seeds N51 to N55 (scout run 1)

Scout run of 14 Dec 2026, run 339 on the board; items 2 to 5 completed by scout run 2,
run 343, the same day; repaired by scout run 3, run 395, on the audit
`ledger/2026-12-14-K-28-auditor-4.md` (fail): every change of run 3 is marked "run 3"
at its place, with what stood before. A prior-art note: one row per claim of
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
| Gavinsky, Meir, Weinstein, Wigderson (GMWW) | ECCC TR13-190; journal doi 10.1137/15M1018319 | identifiers and versions as resolved in `notes/k/K-03a-composition-table-part-1.md`, Sect. 0.4 (audited-pass); not resolved again in this run | ECCC revision 11 (23 Oct 2017), the held copy `Gavinsky-Meir-Weinstein-Wigderson-2017-universal-relation-ECCC-TR13-190-rev11.pdf` | Journal (SICOMP 46(1), 2017; held IAS copy): a term search of its text layer for "invertible", "binary search", "Karchmer's protocol" finds nothing, and its text has no "Proposition 3.5" with this content. So the passage below is in the ECCC report only (scout's reading of a term search, not of a full read of the journal). Added in run 3 (defect m5): Theorem 3.10, used in Sects. 2.1 and 4, is not in the journal file either (sheet K-03a, Sect. 0.4, which lists what rev. 11 contains and the journal does not); rev. 11 is the latest open version, so both statements are taken from it |
| Meir, "An Efficient Randomized Protocol for every Karchmer-Wigderson Relation with Three Rounds (An Alternative Proof)" | ECCC TR17-129 (no DOI or arXiv identifier found; so rule 5 of `CLAUDE.md` is not met for this source: it is cited by its ECCC report number only. Added in run 3 on defect m11. The same holds for Ignatiev, Mihajlin, Smal, ECCC TR22-016, Sect. 2.1, for which no registry search was made) | ECCC report page, fetched in this run: author Or Meir; original 27 Aug 2017; revisions 1 to 8, the last on 12 Feb 2018 with this title. Title, author and year match the file's first page ("Revision 8 of Report No. 129 (2017)", dated February 12, 2018) | revision 8, 9 pp., read in full (text layer), saved as `Meir-2018-efficient-randomized-protocol-every-KW-relation-three-rounds-ECCC-TR17-129-rev8.pdf` | original and revisions 1 to 7: not opened. The ECCC page shows that titles alternate between "two rounds", "three rounds" and "a constant number of rounds" across revisions |
| Raz, Wigderson, "Probabilistic communication complexity of Boolean relations" | doi 10.1109/SFCS.1989.63535 | Crossref: that title, Raz and Wigderson, 30th FOCS, 1989, pp. 562 to 567. Match | **not opened**: no open copy found (the IAS page of the paper answered 403; the publisher copy is not open) | none known |
| Kardeş, Rossman, "On Top-Down and Local Lower Bounds for $\mathsf{AC}^0$ Circuits" (added in run 3) | arXiv 2609.01759 | arXiv abstract page, run 3: that title, Gülce Kardeş and Benjamin Rossman, v1 of 1 Sep 2026; DOI 10.48550/arXiv.2609.01759 | v1, saved as `Kardes-Rossman-2026-top-down-local-lower-bounds-AC0-arXiv2609.01759v1.pdf`; Sects. 1 and 4 and the references read, pp. 3, 10, 11, 12 on page images; other sections by term search | none listed on arXiv; other versions not searched |
| Chakraborty, Gál, Laplante, Mittal, Sunny, "Certificate Games" (added in run 3) | doi 10.4230/LIPIcs.ITCS.2023.32 | DataCite, run 3: that title, Chakraborty, 2023. Match | the LIPIcs copy; abstract and Def. 1, text layer | not searched |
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
- Relation to the seed (scout's reading; rewritten in run 3 on defect m1; runs 1 and 2
  wrote "the same bound"). Side by side: printed, $RC(R_f)\le2\log n+4$ for every $f$
  on $n$ bits; seed, at most $2\lceil\log N\rceil+4$ for every $f$ on $N$ bits; the same
  model. The line: $2\log n\le2\lceil\log n\rceil$, with equality exactly when $n$ is a
  power of 2. So the two bounds are the same for $n$ a power of 2, and for other $n$
  the printed bound is the smaller. The printed step "at most $2\log n$ bits using
  binary search" (p. 21) is justified on the page only with a ceiling (scout's reading),
  so for other $n$ the relation is not determined. The protocol differs: the seed draws
  random sets $S$ and halves $S$; the source draws the rows of a random invertible
  matrix and then searches by parities inside the support of one row.

Set beside it (scout's reading, for context only):

- Meir, ECCC TR17-129 rev. 8, Sect. 1, p. 2 (text layer): "Håstad observed ... (see
  [RW89]): there is a randomized protocol that solves every Karchmer-Wigderson relation
  by transmitting $O(\log n)$ bits"; it "uses a logarithmic number of rounds"; footnote
  2, p. 4: it "solves the universal relation as well". Constant not stated in the
  source.
- Meir, rev. 8, Theorem 3 (p. 4; runs 1 and 2 wrote p. 3, corrected in run 3 on
  defect m4 after the audit's page image; credited to Jowhari, Săglam, Tardos 2011): a
  randomized three-round protocol solves the universal relation on $n$ bits "with
  probability at least $\frac23$" with $O(\log n)$ bits. Another model: bounded error,
  constant rounds. Sect. 4, p. 6: the two-round protocol of Theorem 4 "is a zero-error
  protocol, i.e., the parties always know whether they succeeded or not".

### 1.2 N53, claim 1, second sentence: the protocol (random $S$, parities, halving)

**The seed's protocol: no source found; another protocol for the same bound is
printed** (rewritten in run 3 on defect m2; runs 1 and 2 wrote "Found in print, in a
variant", and hand-in 1 counted this sentence as sourced, which it is not). GMWW rev.
11, proof of Proposition 3.5, p. 21 (page image), as in 1.1. Side by side: seed,
independent random sets $S$ until the parities differ, then halving $S$; printed, the
rows of one random invertible matrix in order until the parities differ, then binary
search by parities on the support of that row. Set beside, relation not determined:
the two protocols share the two phases, but neither is an instance of the other.
Meir rev. 8, Sect. 5, step 2 (begins on p. 6; its parts (a) to (c), with the random
sets and the parities, on p. 7; text layer; corrected in run 3 on defect m13, runs 1
and 2 wrote "p. 7") draws random sets $S$ with each
coordinate kept with probability $2^{-t}$ and exchanges the parities of $x|_S$ and
$y|_S$; that serves another purpose there (to isolate one differing coordinate).

### 1.3 N53, claim 1, third sentence: "with a guess the game costs $\lceil\log N\rceil+1$"

The queries word for word: R1-9 and R1-11 (Sect. 9.1) and, in run 3, Q1 to Q3 (Sect.
9.2); five in all. The search names below are run 1's summary of them (defect M1).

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

### 1.3a A reference of Kardeş, Rossman followed for N53, claim 1 (run 3)

- Chakraborty, Gál, Laplante, Mittal, Sunny, "Certificate Games", ITCS 2023, LIPIcs
  251, doi 10.4230/LIPIcs.ITCS.2023.32 (resolved at DataCite in run 3: that title,
  first author Chakraborty, 2023). The LIPIcs copy saved as
  `Chakraborty-Gal-Laplante-Mittal-Sunny-2023-certificate-games-ITCS-LIPIcs.ITCS.2023.32.pdf`.
  Read: abstract and Definition 1 (Sect. 1, text layer); term search for "Karchmer",
  "public coin", "log n", "randomized communication". Definition 1: one player gets
  $x\in f^{-1}(0)$, the other $y\in f^{-1}(1)$; "Their goal is to produce a common index
  $i$ such that $x_i\ne y_i$, without any communication"; the measure is the inverse of
  the best winning probability on the worst input pair, with private coins, public
  coins, shared entanglement or non-signaling strategies. Set beside N53, claim 1,
  relation not determined: zero communication and a success probability, not the
  expected cost of a zero-error protocol. No bound of the form $O(\log n)$ on the
  communication of the KW game was found in the text layer by the term search.
  Kardeş, Rossman cite it as a study of "zero-communication protocols for KW relations
  under several models of shared correlation" (p. 4, text layer).

### 1.4 N53, claim 2: $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$, and the game for $D_\oplus$

**No source found after a search under:** "Karchmer-Wigderson game" with "parity" and
"XOR at the leaves" and "linear functions at leaves"; "formulas with parity" or "XOR
leaves" or "parities at the leaves" with "De Morgan formula lower bound"; "Karchmer-
Wigderson game formulas whose leaves are parity functions" with "odd set S" and
"characterization"; "Karchmer-Wigderson" with "leaf gates" or "leaves labelled by";
"De Morgan formulas" with "affine" or "linear" leaves, "parity of variables", "depth 2
log n", "simulate XOR leaf", "Khrapchenko substitution". Five web queries, R1-2, R1-4,
R1-6, R1-7, R1-8, word for word in Sect. 9.1 (run 1 wrote "Four"; corrected in run 3
on M1); run 3 added Q7 to Q9 (Sect. 9.2). The text layers of GMWW rev. 11 and of
Kabanets and others v1 searched for "Karchmer", "XOR", "parities".

Passages set beside it (scout's reading on each relation):

- Kabanets, Koroth, Lu, Myrisiotis, Oliveira, arXiv 2002.08533 v1, Sect. 1, printed
  pp. 1 to 2 (text layer; the page break not checked on an image). The model
  $\mathrm{FORMULA}\circ\mathcal G$: "Boolean formulas whose leaves are labelled by an
  arbitrary function from a fixed class $\mathcal G$", with $\mathcal G=\mathrm{XOR}$ as
  a case. On formulas of size $n^{1+\varepsilon}$ over parity gates: "Note that de
  Morgan formulas of size $n^{3+\varepsilon}$ can simulate such devices." Set beside,
  relation not determined (run 3, on defect m8; runs 1 and 2 wrote "the size
  analogue"): the model is that of $D_\oplus$ (formulas whose leaves are parities), but
  the printed sentence is about size ($n^{1+\varepsilon}$ to $n^{3+\varepsilon}$), with
  no proof on the page, and the seed's inequality is about depth. The source names no
  Karchmer-Wigderson game for the model (term search: no "Karchmer" in the text layer).
- GMWW rev. 11, proof of Proposition 3.5, p. 21 (page image): once the players know a
  set (the support of a row of $A$) on which the parities of $x$ and $y$ differ, they
  finish "by transmitting at most $2\log n$ bits using binary search". Side by side:
  printed, from a set with differing parities to a differing coordinate, at most
  $2\log n$ bits; the seed's step behind the right-hand inequality, the same passage at
  $2\lceil\log N\rceil$ bits. Relation (scout's reading; run 3, on defect m8; runs 1 and
  2 wrote "a special case"): the same step, up to the ceiling discussed in Sect. 1.1.
  The source does not define $D_\oplus$ or a game for it.
- Chukhin, Kulikov, Mihajlin, arXiv 2410.10189 v3, Sect. 1.1, p. 3: $KW_{\mathrm{XOR}_m}$
  "can be solved in $2\log m$ bits", deterministic. Quoted from the unaudited note
  `notes/k/K-27-prior-art.md`, item 3a; not reread here: a lead only, relation not
  determined until the source is read.
- Added in run 3: Kardeş, Rossman, arXiv 2609.01759 v1, Proposition 4.6, p. 12
  (statement on a page image) with its proof, p. 13 (text layer): "For every odd $k$,
  the Distance-$k$ KW Game has a deterministic protocol of total cost at most
  $2\lceil\log n\rceil$"; the proof pads to a power of two, keeps "a block on which the
  two restricted strings have opposite parity", and halves it by one bit of each player
  per stage, "the usual binary-search protocol for the odd-parity part of the Universal
  Relation". In one notation: printed, given a set $S$ (the whole block) on which the
  parities of $x$ and $y$ differ, a differing coordinate is found with
  $2\lceil\log|S|\rceil\le2\lceil\log N\rceil$ bits; the seed's step behind the
  right-hand inequality is the same passage from an agreed set $S$ with differing
  parities to a coordinate, at $2\lceil\log N\rceil$ bits. Relation (scout's reading):
  the same step, with the seed's ceiling. It does not define $D_\oplus$ or a game for
  it, so the inequality itself is not printed there.

### 1.5 N53, claim 3: pairs at Hamming distance at most $d$, by a syndrome

**Found in print for the game at every distance, for pairs at distance exactly $k$,
with the seed's protocol: Kardeş, Rossman, arXiv 2609.01759 v1, Theorem 4.2, p. 11
(page image). For pairs at distance at most $d$ (the seed's promise) no upper bound
was found printed.**

Corrected in run 3 (run 395), on defect M4 of the audit
`ledger/2026-12-14-K-28-auditor-4.md`. Runs 1 and 2 wrote here: "Found in print for
$d=1$ (in the universal relation); for general $d$ found only in another setting
(document exchange), not for the game." That was wrong: the source below states the
claim for the game, for every fixed distance, and was posted on 1 Sep 2026, before run
1. The audit found it with one web query.

- **Kardeş, Rossman, "On Top-Down and Local Lower Bounds for $\mathsf{AC}^0$
  Circuits"**, arXiv 2609.01759 (resolved on the arXiv abstract page in run 3: that
  title, authors Gülce Kardeş and Benjamin Rossman, v1 of 1 Sep 2026, the only version
  listed; DOI 10.48550/arXiv.2609.01759 on the same page; the file's stamp reads
  "arXiv:2609.01759v1 [cs.CC] 1 Sep 2026"). Saved as
  `Kardes-Rossman-2026-top-down-local-lower-bounds-AC0-arXiv2609.01759v1.pdf`. Read in
  run 3: Sect. 1 (pp. 1 to 4; p. 3 on a page image), Sect. 4 (pp. 10 to 13; pp. 10, 11,
  12 on page images), the reference list (pp. 21 to 22); Sects. 2, 3, 5, 6, 7 by a term
  search only ("random", "public", "composition", "formula", "syndrome", "Universal
  Relation"). Read depth: sections, not in full.
  - Def. 4.1, p. 10 (page image). The $k$-Local KW Game: "the promise version of usual
    KW Game where Alice receives inputs $x$ and Bob receives input $y$ with the promise
    that $x,y$ have Hamming distance $\le k$". The Distance-$k$ KW Game: the exact
    version, "the only relevant input pairs $(x,y)$ are those of Hamming distance
    exactly $k$". P. 3 (page image): there the players "receive strings
    $x,y\in\{0,1\}^n$ at Hamming distance exactly $k$ and, following a deterministic
    communication protocol, must find a coordinate on which they differ"; no function
    is named. P. 10: "The rest of this section focuses on the exact distance-$k$
    problems, rather than the $k$-local problems".
  - Theorem 4.2 (Two-round upper bound), p. 11 (page image): "For every fixed $k$ and
    all sufficiently large $n$, the Distance-$k$ KW Game has a two-round deterministic
    protocol of total cost at most $(k+1)\lceil\log n\rceil$." Proof on the page: with
    $\ell=\lceil\log n\rceil$, coordinates labelled by distinct elements $a_j$ of
    $\mathbb F_{2^\ell}$ (zero included), the $k$ checks $\sum_jx_ja_j^r$,
    $r=1,3,\dots,2k-1$, give a $k\ell$-bit syndrome, injective on vectors of weight
    exactly $k$ (by the primitive BCH code of designed distance $2k+1$, Bose and
    Ray-Chaudhuri 1960). "Alice sends the syndrome of $x$. From it and $y$, Bob obtains
    the syndrome of $x+y$, recovers this weight-$k$ vector, and sends the name of any
    coordinate in its support." Messages of $k\ell$ and $\ell$ bits.
  - Sect. 1.2, p. 3 (page image), the same bound without the clause on $n$: "For every
    $k$, there is an elementary two-round protocol using at most $(k+1)\lceil\log
    n\rceil$ bits in total. Alice sends the syndrome of $x$ with respect to a
    parity-check matrix of a binary code of distance at least $2k+1$ [BRC60]; using
    $y$, Bob decodes $x+y$ and returns any one of its nonzero coordinates." P. 13 (text
    layer): a linear variant in which both players send the $k\lceil\log n\rceil$-bit
    syndrome.
  - Lower bounds on the same game, printed beside it: Theorem 4.4, p. 12 (page image):
    "For every fixed $k$, every two-round deterministic protocol for the Distance-$k$
    KW Game has total cost at least $(k+1)\log n-O_k(1)$." Theorem 4.5, p. 12 (page
    image): for every fixed even $k\ge2$, every deterministic protocol, with any number
    of rounds, has total cost at least $\frac k2\log n-O_k(1)$. Proposition 4.6, p. 12
    (statement on the page image; proof p. 13, text layer): for every odd $k$, a
    deterministic protocol of total cost at most $2\lceil\log n\rceil$ (binary search
    by parities, "the usual binary-search protocol for the odd-parity part of the
    Universal Relation").
  - Side by side, in one notation ($N$ variables; $\mathrm{dist}$ the Hamming
    distance). Seed: for every $f$ on $N$ bits and $d\ge1$, on the pairs
    $x\in f^{-1}(1)$, $y\in f^{-1}(0)$ with $1\le\mathrm{dist}(x,y)\le d$, cost at most
    $d\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$. Source (Thm 4.2 with $k=d$): for fixed
    $d$ and all large $N$, on all pairs with $\mathrm{dist}(x,y)=d$, cost at most
    $(d+1)\lceil\log N\rceil$, two rounds, deterministic.
  - The one line: $(d+1)\lceil\log N\rceil\le d\lceil\log(N+1)\rceil+\lceil\log
    N\rceil+1$, and the pairs at distance exactly $d$ of every $f$ are among the
    source's pairs; so Thm 4.2 implies the seed's claim restricted to distance exactly
    $d$ (fixed $d$, large $N$). It does not state the claim for pairs whose distance is
    only known to be at most $d$.
  - Relation (scout's reading, from the line above): a special case of the seed's
    claim in its set of pairs (exact distance in place of at most $d$; fixed $d$, large
    $N$), with a smaller bound; the same protocol (a syndrome of a code of distance
    $2d+1$, then one coordinate); the same model (deterministic). The seed's step for
    distance at most $d$ (decode $x+y$ of weight at most $d$ from the syndrome of a code
    of distance $2d+1$) is the step the source names on p. 3 ("a binary code of distance
    at least $2k+1$"), but the source states its bound for exact distance only.
  - What else in this source bears on the note (term search and the sections read):
    nothing on randomized or public-coin protocols (no "random" in the text layer of
    the protocol sections; "public" occurs only for the infinite tree of Sect. 6), on
    composition, or on formulas with parity leaves. Proposition 4.6 is set beside N53,
    claim 2 in Sect. 1.4. Its reference [CGLMS23] (Certificate Games) is set beside
    N53, claim 1 in Sect. 1.3a below. Its reference [TZ97] (Tardos, Zwick, "The
    communication complexity of the universal relation", CCC 1997) is cited for the
    $\Theta(n)$ deterministic bound of the universal relation and for the diagonal
    argument: not opened in run 3 (no open copy looked for; listed in Sect. 7).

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
  Mert Săglam (2011), not opened. Side by side at $d=1$: seed, cost at most
  $\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$ on pairs at distance 1; source, $O(\log
  n)$ with no constant, on pairs at distance exactly 1 (the same pairs, since $x\ne y$).
  Relation (scout's reading; corrected in run 3 on defect m3): a special case in $d$
  ($d=1$ only), and weaker in the bound ($O(\log n)$, no constant). Runs 1 and 2 wrote
  "a special case" only. Scout's reading: Alice's message (an index in
  $\{0,\dots,n\}$) carries the same information as the syndrome of $x$ in the Hamming
  code; the seed's protocol has Alice send the syndrome. Since the universal relation
  contains the game of every $f$, the source covers every $f$ at $d=1$ (the source says
  that every KW relation reduces to the universal relation, Sect. 2.1, p. 4; runs 1
  and 2 wrote p. 3, corrected on defect m4 after the audit's page image of p. 4).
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
  this and proves none of it here. Set beside, relation not determined (corrected in
  run 3 on defect m8; runs 1 and 2 wrote "the main step ... in another setting", which
  is not one of the five words): the printed problem is document exchange (Bob must
  learn $x$), not the game; the bound is $\Theta(k\log(n/k))$ with no constant; the KW
  game is not named. The seed's exact count $d\lceil\log(N+1)\rceil+\lceil\log
  N\rceil+1$ is not printed here; for exact distance $d$, Kardeş and Rossman above print
  a smaller bound.
- Searched under: "Karchmer-Wigderson relation inputs at Hamming distance at most d"
  with "syndrome" and "error-correcting code"; "Alice holds x Bob holds y Hamming
  distance at most d one message syndrome BCH code d log n"; "Săglam M.Sc. thesis"
  with "universal relation Hamming distance". Three web queries: R1-3, R1-10, R1-5,
  word for word in Sect. 9.1 (added in run 3 on M1). The second search name of the
  dispatch, "equality" with "syndrome", was folded into the first two queries. Run 3
  added Q4 to Q6 (Sect. 9.2); Q4 returned Kardeş, Rossman as well.
- Not opened: Săglam, M.Sc. thesis 2011 (Meir gives a URL on a university home page;
  not fetched in this run); Tardos, Zwick 1997; Jowhari, Săglam, Tardos 2011 (arXiv
  1012.4889 by a search extract; not resolved, not opened). Proposed for a second run.

**Queries for item 1:** 11 web searches, R1-1 to R1-11, word for word in Sect. 9.1
(run 1 wrote "9 web searches"; corrected in run 3 on M1); 2 page fetches (ECCC page of TR17-129; the IAS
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
outputs", "intermediate values", "one output bit". Three web queries, R1-12 to R1-14,
word for word in Sect. 9.1 (added in run 3 on M1), for: the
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
  relation would at best be "the same in another model". (Run 3: run 1's forecast;
  run 2, Sect. 2.1, row 3, claims no relation; relation not determined.)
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
| 3. $D(M)\ge\max(D(\rho),\max_jD(\nu_j))\ge D(h)/2$, by restriction | No source found after a search under the names (i) to (iv). The restriction step (fix all blocks but one) is printed for the outer function $\vee_m$ only, in the proof of GMWW rev. 11, Theorem 3.10, p. 22, read by the scout on a page image in run 3 (quoted in Sect. 4, row 1; corrected on M2: runs 1 and 2 cited the unaudited note K-27 and sheet K-03a, row GM-4, and GM-4 records the theorem, not the step). Set beside, relation not determined (run 3; runs 1 and 2 wrote "a special case of the restriction step"): the printed step bounds the leaves of one instance in a formula for $\vee_m\diamond f$; the seed's step turns a formula for $M$ into one for $\rho$ or $\nu_j$ and bounds depth; neither statement is an instance of the other. Ignatiev, Mihajlin, Smal, Def. 7: a game for maps with several output bits. Scout's reading: its cost (find $i$ when $f(x)\ne f(y)$) is not the seed's $D$ of a map (the largest depth of one output bit); the relation would be "the same in another model" at most, and is not claimed |
| 4. No factorization gives less than $(k+1)D(h)/2$ by claim 1; the scheme is circular for one bit | No source found after a search under the queries of Sect. 9.3. (Run 3, on defect m9: the forecast of runs 1 and 2 about what a source could print is withdrawn.) |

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
  records): for $f\colon\{0,1\}^*\to\{0,1\}^*$, $s(n),m(n)\colon\mathbb N\to\mathbb N$
  with $m(n)<n$ for all $n$, and an integer $d\ge1$, $f_n$ is downward self-reducible
  to $f_{m(n)}$ by a pure reduction of depth $d$ and size $s(n)$ if there is a family
  $\{C_n\}_{n\ge1}$ such that for each $n$, $C_n$ computes $f_n$, has depth at most $d$
  and size at most $s(n)$, and consists of fan-in-two AND and OR gates, unary NOT gates
  and oracle gates for $f$ on inputs of size at most $m(n)$. Propositions 3.3, 3.4,
  Corollary 3.5: for any $0<\epsilon<1$, AND and OR, the word problems of finite
  monoids, and MOD-$q$ are downward self-reducible to inputs of size $n^\epsilon$ by a
  Dlogtime-uniform pure reduction of depth $O(1/\epsilon)$ and size $O(n)$; the
  constants are not stated in the source. (Hypothesis $m(n)<n$, "for each $n$",
  uniformity and size added in run 3 on defect m6, from the sheet's lines 406 to 428.) Relation to N55 (scout's reading): none of the five words
  fits. The identity $h\diamond h=h\circ\sigma$ is a reduction of $h\diamond h$ to one
  call of $h$ above a map $\sigma$ of small depth; the source defines such reductions
  for families, proves them for structured families, and says nothing of random
  functions in the passage the sheet records.
- Sheet `notes/k/K-03a-composition-table-part-1.md` (status: sourced), Sect. 1: EI
  Theorem 2.7, p. 5, cited by EI from Riordan, Shannon: a random $f$ on $\{0,1\}^k$ has,
  with high probability, $D(f)\ge k-O(\log k)$. Set beside, relation not determined
(run 3; runs 1 and 2 wrote "Relation:"): the background fact behind
  N55, claim 4 ($D(h)\approx m-\log\log m$); not one of the claims named here.

Rows:

| N55 claim | Verdict |
| --- | --- |
| 1. $h$ uniform on $m\ge6$ bits, $\sigma\colon\{0,1\}^{m\times m}\to\{0,1\}^m$ fixed: $\Pr[h\diamond h=h\circ\sigma]\le2(3/4)^{2^{m-3}}$ | No source found after a search under the three queries above |
| 2. The proof: the strings $X(r,r';c)$, the forced equations $h(\tau(c))=h(c)$ or $h(\bar c)$, the rank of the equations | No source found after a search under the queries of Sect. 9.3. (Run 3, on defect m9: the forecast of run 2 is withdrawn.) |
| 3. At most $2^{m2^d(3+2\log m)}$ maps $\sigma$ with output bits of depth at most $d$; so for almost every $h$ no such $\sigma$ of depth at most $m-\log m-\log\log m-7$ | The identity part: no source found after a search under the three queries above. The count of formulas, a step of the claim, is in print in another form: Wegener 1987, Sect. 4.3, Lemma 3.1, p. 93 (at most $(n+2)^{b+1}16^b4^b$ functions in $B_n$ have $B_2$-formulas of size $b$), and Jukna 2012, proof of Theorem 1.23, p. 31 (at most $4^t(2n+2)^t\le(9n)^t$ de Morgan formulas of leafsize at most $t$, $n\ge8$), both as quoted in the unaudited note K-27, item 2a, and not reread here: a lead, not support. Set beside, relation not determined (run 3; run 2 gave no relation word but a derivation): a count by size; a count by depth $d$ would follow with $t=2^d$ by the scout's derivation, not printed; the seed's constant $3+2\log m$ is not printed there |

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
  assumes $f(\bar0)=0$ without loss of generality. The row records the theorem and that
  a proof is given; it does not record the bound per instance (run 3, on M2; the proof
  is quoted in row 1 below from the scout's own reading of p. 22).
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
| 1. $\sum_jo_{ij}\ge L(g)$ for every row $i$; $\sum_io_{ij}\ge L(f)$ for every column $j$ | Row half, **rewritten in run 3 on defect M2**: found for the outer function $\vee_m$ only, in the proof of GMWW rev. 11, Theorem 3.10, p. 22, read by the scout in run 3 on a page image: "Let $\phi$ be a formula that computes $\vee_m\diamond f$. Now, observe that if one fixes all the $m$ instances of $f$ to $\bar0$ except for the first instance, then $\phi$ becomes a formula that computes $f$ on the first instance, and therefore has at least $L(f)$ leaves that are associated with the first instance of $f$. By repeating this argument for each of the $m$ instances, and noting that leaves of $\phi$ that correspond to different instances must be distinct, it follows that $\phi$ must have at least $m\cdot L(f)$ leaves." Hypothesis on the page: $f(\bar0)=0$, "without loss of generality"; whether $f$ must be non-constant: not stated. In one notation (the seed's $f\diamond g$, row $i$ = instance $i$ of the inner $g$): printed, for outer $\vee_m$ and every $g$, $\sum_jo_{ij}\ge L(g)$ for every $i$; seed, the same for every outer $f$ that depends on all its inputs. The line: the printed statement is the seed's row half with $f=\vee_m$. Relation: a special case (outer $\vee_m$). What sheet K-03a, row GM-4 (audited) records: the theorem $L(\vee_m\diamond f)=m\cdot L(f)$, "called well known", "a proof is given (p. 22)", and the remark on $f(\bar0)=0$; it does not record the per-instance bound, which is in the proof only. Runs 1 and 2 named GM-4 and the unaudited note K-27 as the carriers; neither carries the step as read by the scout. The journal version (SICOMP) does not contain Thm 3.10 (sheet K-03a, Sect. 0.4); rev. 11 is the latest open version. For a general outer function: no source found (Sect. 9.3). Column half: no source found (Sect. 9.3) |
| 2. In the composed formula $o_{ij}=o^f_io^g_j$; a formula for $h\diamond h$ with at most $C\,m\,L(h)$ leaves has $\sum_jo_{ij}\le2C\,L(h)$ for at least half of the rows | No source found after a search under the queries of Sect. 9.3. (Run 3, on defect m9: the forecast of run 2 is withdrawn.) |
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
  layer, not checked on an image; the audit places the definition of $H_h$ in Sect.
  2.2, p. 5). $3\text{-}\mathrm{MAJ}_h$ is the read-once formula on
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
| Given the value $b$ of $v$, $z_v$ ranges over all of $h^{-1}(b)$, whatever the labels outside the subtree of $v$; given $z_v$, the subtrees of the children are independent | No source found after a search under the queries of Sect. 9.3, for any kernel. **Rewritten in run 3 on defect M3.** Set beside, relation not determined: Magniez and others, arXiv 1309.7565 v1, Sect. 2, p. 5 (text layer), print only a recursive definition, $H_0=\{0,1\}$ and $H_h=\{(x,y,z)\in H_{h-1}^3:$ the three values $3\text{-}\mathrm{MAJ}_{h-1}(x),3\text{-}\mathrm{MAJ}_{h-1}(y),3\text{-}\mathrm{MAJ}_{h-1}(z)$ not all identical$\}$, the sentence "The hard inputs consist of instances for which at each node $v$ in the ternary tree, one child of $v$ has value different from the value of $v$", and the uniform distribution on $H_h$. They print no statement that the string of a node ranges over its fibre whatever lies outside its subtree, and none on independence. In one notation for $h=\mathrm{MAJ}_3$: the seed says $z_v$ ranges over $\mathrm{MAJ}_3^{-1}(b)$ (four strings) on all inputs; the source's set gives $z_v\in\mathrm{MAJ}_3^{-1}(b)\setminus\{bbb\}$ (three strings) on a sub-family of inputs; neither is an instance of the other. Any product structure of $H_h$ is the scout's derivation from the definition, not printed. Runs 1 and 2 wrote "a special case in another model" and hand-in 2 claimed it sourced; both withdrawn. Versions (defect m10): the arXiv record lists v1 only; the search results of run 2 and run 3 also showed ECCC TR10-192 (original and revision 1) and a file `mnsx11.pdf` on Santha's page (the conference version, by its name); a journal version was not resolved. None of these was opened. The row claims no status beyond "set beside" |
| "A node passes one bit upward and nothing else" | A reading of the two sentences above (scout's reading); no row of its own |

Clock: item 5 done at 08:50 (`date`).

## 6. Seed check (items 1 and 2 only)

Each sentence of the named claims gets one verdict, for the sources read in this run.
"Found" means a printed statement with the relation given above; it does not mean that
the seed's proof is right.

| Seed sentence | Verdict |
| --- | --- |
| N53.1: public coins, no error, at most $2\lceil\log N\rceil+4$ in expectation, every $f$ | found: GMWW rev. 11, Def. 3.7 (p. 20) and proof of Prop. 3.5 (p. 21), $RC(R_f)\le2\log n+4$; ceilings not in the source |
| N53.1: protocol by random sets, parities, halving $\lceil\log N\rceil$ times | not found (run 3, on m2; runs 1 and 2 wrote "found in a variant"); another protocol for the bound is printed, set beside: rows of a random invertible matrix, then binary search (GMWW, p. 21) |
| N53.1: "with a guess the game costs $\lceil\log N\rceil+1$" | not found |
| N53, "claims 1 and 2 are folklore (memory)" | claim 1: printed in GMWW rev. 11, p. 21, as their "tight variant of Karchmer's protocol, which borrows ideas from [Bra12]"; GMWW credit "a non-tight version of this upper bound" to Håstad, with a proof of Karchmer in Raz, Wigderson 1989, Thm 1.4 (not opened). Corrected in run 3 on defect m7: runs 1 and 2 credited the bound itself to Håstad. Claim 2: not found |
| N53.2: $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$ | not found; set beside: a size sentence on the same model in Kabanets and others, pp. 1 to 2 (relation not determined); the parity-search step in GMWW, p. 21, and in Kardeş, Rossman, Prop. 4.6, p. 12 (the same step, scout's reading) |
| N53.2: $D_\oplus(f)$ is the cost of agreeing on a set with differing parities | not found |
| N53.3: distance at most $d$, cost at most $d\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$, by a syndrome | **corrected in run 3 (M4):** confirmed for distance exactly $d$, by the same protocol, with the smaller bound $(d+1)\lceil\log N\rceil$, for fixed $d$ and large $N$: Kardeş, Rossman, arXiv 2609.01759 v1, Thm 4.2, p. 11 (page image); for distance at most $d$: not found. Runs 1 and 2 wrote: "found for $d=1$ only (Meir rev. 8, Sect. 3, $O(\log n)$, constant not stated); the step "Bob learns $x$" for general $d$ found in document exchange (Cheng, Li v3, ...); the exact count not found" |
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
| N54, claim 1, rows | found for outer $\vee_m$ only: GMWW rev. 11, proof of Thm 3.10, p. 22, read by the scout on a page image in run 3 (M2; runs 1 and 2 cited sheet K-03a, GM-4, which records the theorem, not the per-instance step); general outer $f$: not found |
| N54, claim 1, columns | not found |
| N54, claim 2 | not found |
| N54, claim 3 | not found |
| N52, claim 1, the bijection with labellings | not found |
| N52, claim 1, the fibre and the independence of subtrees | not found, for any kernel. Set beside, relation not determined: the recursive definition of hard inputs of 3-majority in Magniez and others, Sect. 2, p. 5 (run 3, on M3; run 2 wrote "a special case in another model") |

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

Added by run 3 (run 395):

- Kardeş, Rossman v1: pp. 3, 10, 11, 12 on page images; the rest of Sects. 1 and 4
  and the references on the text layer; Sects. 2, 3, 5, 6, 7 by term search only. Its
  proofs were not checked step by step.
- Certificate Games: abstract and Def. 1 on the text layer; a term search.
- GMWW rev. 11, p. 22: page image (run 3).
- Not opened (for the owner, or for a later run): Tardos, Zwick 1997 (cited by Kardeş,
  Rossman and by Meir; no open copy looked for); "Infinite Communication Complexity and
  KW Games" (arXiv 2609.00633, named by Q4; not resolved); "The composition complexity
  of majority" (arXiv 2205.02374, named by Q10); "Distributional Quantum Query
  Complexity" (arXiv 2610.06835) and ECCC TR17-107 (named by Q20); the paper on
  Segoufin's page with Nečiporuk's bound (Q18). Karchmer, Kushilevitz, Nisan 1995: Q1
  to Q3 again found only the copy on a non-author page; not used.

## 9. Search records, word for word (run 3, on defect M1 and item 2 of its dispatch)

All web queries below went to one web search tool, anonymously. "Returned" gives what
the tool's extract named; an extract is not a source. The record stays open: a row
that says "no source found" is a search record, not a finding about the literature.

### 9.1 Run 1 (run 339): the queries, recovered word for word

Runs 1 and 2 wrote search names for run 1, not queries (defect M1). The exact queries
are on record in the session of runs 1 to 3, and are given here as sent. Run 1 sent 14
web queries, not the "9" of its line "Queries for item 1" plus 3 for N51: 11 for item 1
and 3 for item 2.

- R1-1 (identification of Raz, Wigderson): `Raz Wigderson "Probabilistic communication complexity of Boolean relations" 1989`
- R1-2 (row 1.4): `Karchmer-Wigderson game "parity" leaves formula "XOR" at the leaves depth lower bound communication "linear" functions at leaves`
- R1-3 (row 1.5): `Karchmer-Wigderson relation inputs at Hamming distance at most d communication protocol syndrome error-correcting code "d log n"`
- R1-4 (row 1.4): `"formulas with parity" OR "XOR leaves" OR "parities at the leaves" De Morgan formula lower bound "Karchmer-Wigderson"`
- R1-5 (row 1.5): `Saglam M.Sc. thesis "Tight bounds for data stream algorithms and communication problems" universal relation Hamming distance protocol`
- R1-6 (row 1.4): `Karchmer-Wigderson game formulas whose leaves are parity functions "odd" set S x and y differ parity communication depth "linear functions" leaves characterization`
- R1-7 (row 1.4): `"Karchmer-Wigderson" "leaf gates" OR "leaves labelled by" functions class G game characterization depth formula`
- R1-8 (row 1.4): `"De Morgan formulas" "affine" OR "linear" leaves "parity of variables" depth "2 log n" simulate XOR leaf formula size n^2 Khrapchenko substitution`
- R1-9 (row 1.3): `nondeterministic communication complexity Karchmer-Wigderson relation "log n" cover "2n" monochromatic rectangles x_i = 1 y_i = 0 rectangle covers useless formula lower bounds`
- R1-10 (row 1.5): `Alice holds x Bob holds y Hamming distance at most d one message syndrome BCH code "d log n" bits Bob recovers x communication complexity document exchange`
- R1-11 (row 1.3): `"Karchmer-Wigderson" relation covered by "2n" rectangles OR "2n monochromatic" nondeterministic complexity "log n + 1" guess coordinate`
- R1-12 (N51): `KRW conjecture composition multi-output functions "f ∘ g" where g has several output bits depth lower bound factorization intermediate encoding`
- R1-13 (N51): `iterated composition Boolean function depth "h = ρ ∘ ν" OR "factor through" wider alphabet tree evaluation formula depth composition telescoping encoding decoding cancel levels`
- R1-14 (N51): `Karchmer-Wigderson relation of a multi-output function composition "functions with multiple outputs" depth "intermediate values" composition lower bound "D(f) + D(g)" one output bit`

Counts per row of run 1, corrected: row 1.3, two queries (R1-9, R1-11; the third
"group" of the old row, "rectangle covers useless formula lower bounds", is part of
R1-9); row 1.4, five queries (R1-2, R1-4, R1-6, R1-7, R1-8; the old row said four);
row 1.5, three (R1-3, R1-5, R1-10); identification, one (R1-1); N51, three. Run 2
sent 10 (N51 two, N55 three, N54 three, N52 two), word for word in Sects. 2.1, 3, 4, 5.

### 9.2 Run 3 (run 395): 21 further queries, word for word

- Q1: `nondeterministic communication complexity of the Karchmer-Wigderson relation is at most log n + O(1)`. Returned: ECCC reports (Meir TR17-129 revisions; GMWW; Meir TR19-120; Mihajlin, Smal TR20-116; Ignatiev and others TR22-016), the copy of Karchmer, Kushilevitz, Nisan on a non-author page, lecture notes. The extract found no source for the bound.
- Q2: `Karchmer-Wigderson relation can be covered by 2n monochromatic rectangles nondeterministic protocol guesses the coordinate`. Returned: the same non-author copy, a chapter page of Kushilevitz, Nisan ("More on covers", Cambridge), lecture notes, arXiv cs/0208006, 1509.06257, quant-ph/0511025, "Karchmer-Wigderson Games for Hazard-free Computation" (arXiv 2107.05128). No source for the cover of size $2n$.
- Q3: `cover number of the KW relation rectangle covers cannot prove formula size lower bounds nondeterministic communication relation R_f`. Returned: the non-author copy of Karchmer, Kushilevitz, Nisan (extract: covers "cannot give superquadratic lower bounds for the formula size"), arXiv 0902.2146, 1012.5130, Hrubeš and others on convex measures, Håstad, Wigderson. No statement of the cover number of $R_f$.
- Q4: `k-local Karchmer-Wigderson game Hamming distance at most k upper bound protocol syndrome`. Returned: Kardeş, Rossman (arXiv 2609.01759; Thms 4.2, 4.4, exact distance), Meir TR17-129, Goldreich's note on KW games, Săglam's PhD thesis (UW repository), Kozachinskiy, Podolskii (arXiv 2002.07444), "Infinite Communication Complexity and KW Games" (arXiv 2609.00633, not opened). No upper bound for distance at most $k$.
- Q5: `universal relation promise Hamming distance at most k deterministic communication complexity O(k log n) find coordinate`. Returned: Meir TR17-129; Jowhari, Săglam, Tardos (arXiv 1012.4889); Kapralov and others (arXiv 1704.00633); Nelson, Pachocki, Wang (arXiv 1703.08139, one-way, randomized); a Gap-Hamming paper (ECCC TR16-173) whose extract describes a randomized protocol with $O(L\log n)$ bits that "never errs for inputs at distance at most $L$" (another problem). No deterministic statement for the game.
- Q6: `find a differing coordinate inputs at Hamming distance at most d syndrome decoding BCH communication protocol Alice Bob`. Returned: coding-theory pages on BCH syndrome decoding, a data-synchronization project page. Nothing on the game.
- Q7: `depth of formulas with parity gates at the leaves Karchmer-Wigderson game players agree on a set on which the parities of x and y differ`. Returned: Ignatiev and others; Kozachinskiy, Podolskii (ToC); Goldreich's note; Chakrabarti, Stoeckl (arXiv 2107.05810, a lemma on the KW game of parity); lecture notes; Chukhin and others (STACS 2025; arXiv 2611.36230). No $D_\oplus$ and no game for it.
- Q8: `AND-OR formulas over parities depth "formula depth" XOR leaves at most depth plus 2 log n De Morgan formula with parity leaves`. Returned: Cohen, Shinkar, "The complexity of DNF of parities" (doi 10.1145/2840728.2840734; depth 3), Mihajlin, Sofronova, Meir (arXiv 2306.00615), Wu, an ITCS 2026 paper, Chukhin and others. No depth inequality for parity leaves.
- Q9: `Karchmer-Wigderson theorem for formulas whose leaves are functions from a class G communication game ends at a leaf function separating the inputs`. Returned: Ignatiev and others, Krajíček ("grego.pdf"), Mihajlin, Smal (TR20-116 rev. 2), Chukhin and others, a survey of the adversary bound, ECCC TR16-202. No such theorem.
- Q10: `depth of iterated composition of a Boolean function that factors through a function with several output bits intermediate encoding formula depth per level`. Returned: decision-tree rank (arXiv 2209.12877), Wu, Chukhin and others, "The composition complexity of majority" (arXiv 2205.02374; extract: it bootstraps lower bounds for a multi-output function, the Hamming weight, into lower bounds for majority; not opened), decision-tree composition (arXiv 1302.4207), arXiv 2406.16015. No formula-depth statement for a factorized kernel.
- Q11: `formula depth of f(g(x_1),...,g(x_m)) is at least the depth of g and at least the depth of f restriction fixing all but one block`. Returned: Wu (ECCC TR24-086; arXiv 2404.15613), de Rezende and others, Chukhin and others, the GMWW ECCC page, arXiv 2411.09026, Meir (arXiv 2306.00615). No statement of $D(f\diamond g)\ge\max(D(f),D(g))$.
- Q12: `tree evaluation fixed node function with k-bit values formula depth of iterated composition upper bound sum over levels of depth of the node map composition of multi-output functions`. Returned: Cook, Mertz (cm24, cm25), Goldreich, other tree-evaluation papers. Space bounds; no formula-depth bound per level.
- Q13: `probability that a random Boolean function f satisfies f(f(x_1),...,f(x_m)) = f(L(x)) for a fixed map L composition identity random function`. Returned: Brodsky, Pippenger (arXiv cs/0302028), a paper on deep layered machines, "No Perfect Randomized Composition" (arXiv 2610.31638), others on composition. None states such a probability.
- Q14: `random Boolean function is not reducible to itself composed counting argument doubly exponential probability no shallow reduction from f∘f to f`. Returned: arXiv cs/0608053, a Pippenger report, papers on Kauffman networks, "Almost-Natural Proofs". None.
- Q15: `number of Boolean functions on n variables computed by formulas of depth d is at most counting formulas of depth d upper bound 2^d log n`. Returned: Chukhin, Kulikov, Mihajlin (arXiv 2410.10189; extract: at most $(17n)^l$ formulas with at most $l$ leaves), Rossman's lecture notes, Jukna's page on Shannon functions. No count by depth printed in the extracts.
- Q16: `in any formula for a block composition f∘g the leaves reading the variables of each block number at least L(g) formula size lower bound composition`. Returned: Mihajlin, Sofronova (ECCC TR22-033), Rossman's notes, Dinur, Meir (CCC 2016), Tal (ECCC TR16-179), slides of Meir on GMWW, STACS 2025. No per-block bound for a general outer $f$.
- Q17: `L(f∘g) ≥ L(f)·? lower bound formula size composition each column of variables carries at least L(f) leaves restriction to two strings differing in one position`. Returned: the same family; no column bound.
- Q18: `Nechiporuk lower bound formula size number of leaves labelled by variables of a block at least log of the number of subfunctions on that block statement constant 1/4`. Returned: a paper on Segoufin's page (neci.pdf), Klauck (arXiv cs/0111062), lecture notes. The extract quotes, for the full binary basis, $L_{B_2}(f)\ge\frac14\sum_i\log|\mathrm{sub}_{V_i}(f)|$. Not read in a full text in run 3.
- Q19: `inputs of iterated composition f^k correspond to labellings of the tree nodes consistent with f values of children independent subtrees given node value`. Returned: Gilmer, Saks (arXiv 1306.0630; a bottom-up labelling of a tree circuit), unrelated papers. None.
- Q20: `hard distribution for composed function f∘g given the outer input each inner input is uniform on the preimage g^{-1}(b) independently across blocks`. Returned: "Distributional Quantum Query Complexity" (arXiv 2610.06835; extract: the outer input from $\mu$, each inner input from a distribution conditioned on the outer bit), Waterloo lecture notes on query composition, ECCC TR17-107 (randomized query composition; $\mu_b$ conditioned on $g=b$). Distributions chosen in query complexity; not the structural statement. Not opened.
- Q21: `recursive Boolean function input distribution defined top down child values drawn from preimage of parent value independent subtrees read-once formula lower bound`. Returned: arXiv 2203.17168 (read-once threshold formulae), quant-ph/0201007, Magniez and others, Leonardos. None for a general kernel.

### 9.3 Each row "no source found", with its queries (at least three) and its verdict after run 3

| Row | Queries | Verdict after run 3 |
| --- | --- | --- |
| 1.3 N53.1, "with a guess ... $\lceil\log N\rceil+1$" | R1-9, R1-11, Q1, Q2, Q3 (Q1 names the object in a paper's words) | no source found after a search under these five queries. Unchanged |
| 1.4 N53.2, the two inequalities | R1-2, R1-4, R1-6, R1-7, R1-8, Q7, Q8 | no source found. Unchanged. Kardeş, Rossman, Prop. 4.6 added as a passage set beside (Sect. 1.4) |
| 1.4 N53.2, the game for $D_\oplus$ | R1-6, R1-7, Q7, Q9 | no source found. Unchanged |
| 1.5 N53.3, distance at most $d$ | R1-3, R1-10, Q4, Q5, Q6 | for exact distance: **changed**, found (Kardeş, Rossman, Thm 4.2); for distance at most $d$: no source found |
| N51.1 | R1-12, R1-13, R1-14, Q10, Q12 | no source found. Unchanged |
| N51.2 | R1-12, R1-14, Q10 | no source found. Unchanged |
| N51.3 | R1-14, run-2 query "D(f ∘ g) ≥ max", Q11 | no source found for $D(M)$; the restriction step for size and outer $\vee$ is in GMWW rev. 11, proof of Thm 3.10, p. 22 (Sect. 2.1, row 3, corrected on M2) |
| N51.4 | R1-12, R1-13, Q10 | no source found. Unchanged |
| N55.1 | the three run-2 queries, Q13, Q14 | no source found. Unchanged |
| N55.2 | the three run-2 queries, Q13, Q14 | no source found. Unchanged |
| N55.3, the identity part | run-2 queries, Q14 | no source found. Unchanged |
| N55.3, the count by depth | Q15, run-2 query 2, Q14 | the count by depth with the seed's constant: no source found; the count by size remains a lead (K-27, item 2a), not reread |
| N54.1, row half for a general outer $f$ | the three run-2 queries, Q16, Q17 | no source found. Unchanged |
| N54.1, column half | the three run-2 queries, Q17 | no source found. Unchanged |
| N54.2 | the three run-2 queries, Q16 | no source found. Unchanged |
| N54.3 | the three run-2 queries, Q16, Q18 | no source found. Nečiporuk's bound (Q18) by a search extract only |
| N52.1, the bijection | the two run-2 queries, Q19, Q21 | no source found. Unchanged |
| N52.1, the fibre and the independence | the two run-2 queries, Q20, Q21 | no source found for a general kernel. Unchanged; Sect. 5 corrected on M3 |

Totals of web queries: run 1, 14; run 2, 10; run 3, 21; in all 45.

## 8. Stopping point

Run 1: stopped at 08:45 by the clock, past its 45 minutes: item 1 written; item 2
searched (three queries) with the search record above; items 3, 4 and 5 not started.

Run 2 (run 343): started 08:46, all four items written (N51, N55, N54, N52), ended
08:51 by the clock.

Run 3 (run 395), on the audit `ledger/2026-12-14-K-28-auditor-4.md`: started 20:23.
M4 (Sect. 1.5 and Sect. 6), M1 (Sect. 9.1 and the rows that cite it), the further
searches (Sects. 9.2, 9.3), M2 (Sect. 4, row 1; Sect. 2.1, row 3), M3 (Sect. 5), the
relation words and the minor defects m1 to m11 and m13 fixed in place, each marked
"run 3" with what stood before; m12 answered in the hand-in. Every row that says "no source found after a search under:
..." is a search record and stays open.
