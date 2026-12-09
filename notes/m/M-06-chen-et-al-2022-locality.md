# M-06. Statement sheet: Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam 2022, locality

Scout runs of 8 Dec 2026: run 1 wrote the sheet from the accepted manuscript; run 2
(this text) brings it to the journal version of record. Status claimed: sourced, with
the read depth per part in Section 9. Everything marked "scout's remark", "scout's
reading" or "scout's doubt" is the scout's own. It is unaudited. No proofs are
reproduced here.

**Version read: Journal of the ACM 69(4), Article 25, 2022, doi 10.1145/3538391, the
version of record**, in the open copy of DSpace@MIT (hdl 1721.1/146303). Item numbers
and pages below are those of the journal. Pages are written "p. 25:N", as printed. The
PDF has a repository cover sheet, so PDF page = $N+1$. Section 0.3 maps the numbers of
the earlier versions to the journal's.

## 0. Identification and versions

### 0.1 Versions

| Version | Identifier | Dates | Open copy | Status here |
| --- | --- | --- | --- | --- |
| arXiv preprint | arXiv 1911.08297, only version **v1** (arXiv API and abstract page, checked 8 Dec 2026) | submitted 19 Nov 2019, 14:35:26 UTC; PDF metadata CreationDate 2019-11-19 21:00 (-05:00); title page "November 20, 2019"; 52 PDF pages | yes | opened in run 1; letters compared with the manuscript (0.2) |
| ECCC report | TR19-168 | posted 20 Nov 2019; PDF metadata 2019-11-24 07:59 (+02:00); title page "November 20, 2019"; 52 pages; the report page lists no revision (checked 8 Dec 2026) | yes | opened in run 1; letters compared with arXiv v1 (0.2) |
| ITCS 2020 | doi 10.4230/LIPIcs.ITCS.2020.70 | LIPIcs vol. 151, article 70, pp. 70:1 to 70:48; PDF metadata 2019-12-10 | yes (CC-BY) | opened in run 1; item numbers spot-checked; not compared in full |
| **Journal of the ACM, version of record** | doi 10.1145/3538391 | vol. 69, no. 4, Article 25, 49 pages; printed on p. 25:49: "Received July 2021; revised January 2022; accepted May 2022"; Crossref: online 23 Aug 2022, print 31 Aug 2022; PDF XMP CreateDate 2022-08-15T13:48:45+05:30 | **yes**: DSpace@MIT, hdl 1721.1/146303, file `3538391.pdf`, labelled "Version: Final published version" on the item page and on the cover sheet | **read** (Section 9 gives the depth per part) |
| Accepted manuscript (WRAP 170343) | wrap.warwick.ac.uk/170343, labelled "Accepted Version" | title page "November 1, 2022"; PDF metadata 2022-11-01; 53 PDF pages | yes | opened in run 1 (read in full there); in run 2 compared letter by letter with the journal (0.2) |
| Corrections | none registered | Crossref lists no update, erratum or relation for 10.1145/3538391 (query `filter=updates:10.1145/3538391`, 0 results, 8 Dec 2026) | | |

DOI check, run 2. Crossref gives for 10.1145/3538391: "Beyond Natural Proofs: Hardness
Magnification and Locality", first author Lijie Chen, issued 23 Aug 2022, Journal of
the ACM 69(4), pp. 1 to 49, 61 references. Title, first author and year match the seed
in `EXPEDITION-2.md`, Appendix D. The journal PDF's first page gives the same title,
the six authors, and "J. ACM 69, 4, Article 25 (August 2022), 49 pages".

How the journal copy was obtained. The DSpace item page links bitstream
`0ce27b40-495a-498a-a950-8378ecf6e8bc` (`3538391.pdf`, "Size 883.25 KB"). Its content
endpoint returned a 50-page PDF of 789 617 bytes (MD5 `3b6033eb7c5d46e79465efdc4b02ff22`).
The bitstream record gives 904 443 bytes and MD5 `4936c5b7c0a95dc704c524a4ed89f426`.
The two differ. Why: not determined. Scout's reading, not checked: the repository adds
or rewrites the cover sheet when it serves the file. Pages 25:1 to 25:49 carry the
ACM running heads and footers of the published article.

### 0.2 Comparisons made, and how

Method for every comparison below. Text layers by Ghostscript `txtwrite`. Each text is
reduced to its ASCII letters after Unicode NFKD decomposition, lower-cased, one letter
per line; ACM running heads and footers are dropped. The two letter streams are
compared with `diff`. Digits, symbols, sub- and superscripts are not compared this way.
Scripts and outputs: scratch folder of run 2 (Section 9).

- arXiv v1 against the WRAP manuscript (run 2). 104 256 letters (arXiv, all 52 pages)
  against 104 234 (manuscript, PDF pages 2 to 53). All hunks of six or more letters are
  the arXiv stamp, the title-page date, or pairs of equal size that are the same
  letters in another order (footnote and formula placement). The first audit made the
  same counts. Scout's reading: the WRAP "accepted manuscript" has the text of arXiv v1.
- arXiv v1 against ECCC TR19-168 (run 2). 104 256 against 104 320 letters. Hunks of
  six or more letters: the ECCC stamp and the same reordered pairs as above. Scout's
  reading: the ECCC report has the text of arXiv v1.
- **WRAP manuscript against the journal (run 2).** 104 234 against 114 338 letters
  (journal PDF pages 2 to 50). Appendix A was compared separately, because the
  manuscript prints the references before Appendix A and the journal after it. Read on
  both sides: every hunk of 25 or more letters; every hunk of 8 to 24 letters on pp.
  25:1 to 25:44, except that on pp. 25:29 to 25:44 hunks on a line with a "Reference
  [n]" key were set aside as key changes; every hunk of Appendix A. What differs is in
  0.3 and 0.4. Differences inside formulas (digits, exponents) are not caught by this
  method; the statements quoted in this sheet were read on journal page images instead
  (Section 9).

### 0.3 Numbering: manuscript to journal

Items 1 to 35 have the same numbers in all versions. The journal inserts "Theorem 36
(Theorem 1 Recalled)" (p. 25:25). Every later item is one higher. Footnotes: the
journal adds footnotes 6 and 7 (p. 25:5 to 25:6), so manuscript footnotes 6 to 15 are
journal footnotes 8 to 17. Citation keys change from alphabetic ([OPS19]) to numeric
([43]).

| Manuscript (arXiv v1, ECCC, ITCS, WRAP) | Journal | Journal page |
| --- | --- | --- |
| (none) | Theorem 36 (Theorem 1 Recalled) | 25:25 |
| Proposition 36 | Proposition 37 (hypothesis changed, see 0.4) | 25:27 |
| Definition 37, Proposition 38 | Definition 38, Proposition 39 | 25:28 |
| Proposition 39 (frontier A) | Proposition 40 | 25:28 |
| Lemma 40, Lemma 41 | Lemma 41, Lemma 42 | 25:28, 25:29 |
| Proposition 42 ([OS15, Corollary 5.3]) | Proposition 43 ([44, Corollary 5.3]) | 25:29 |
| Proposition 43 (frontier B) | Proposition 44 | 25:29 |
| Lemma 44, Lemma 45 | Lemma 45, Lemma 46 | 25:30 |
| Theorem 46 (frontier C) | Theorem 47 | 25:31 |
| Theorem 47 (frontier D) | Theorem 48 | 25:32 |
| Claim 48 | Claim 49 | 25:33 |
| Theorem 49 | Theorem 50 | 25:34 |
| Proposition 50 (frontier E) | Proposition 51 | 25:34 |
| Corollary 51 | Corollary 52 | 25:35 |
| Theorem 52, Remark 53 | Theorem 53, Remark 54 | 25:36 |
| Lemmas 54 to 56, Remark 57 | Lemmas 55 to 57, Remark 58 | 25:36, 25:37 |
| Proposition 58, Theorem 59, Remark 60 | Proposition 59, Theorem 60, Remark 61 | 25:39 |
| Corollary 61 | Corollary 62 | 25:40 |
| Definition 62, Proposition 63 | Definition 63, Proposition 64 | 25:46, 25:46 to 25:47 |
| footnotes 9, 10, 11, 12 (cited in run 1) | footnotes 11, 12, 13, 14 | 25:8, 25:9, 25:10, 25:11 |

Unchanged numbers used below, with journal pages: Theorem 1 (25:6), Theorem 2 (25:8),
Definition 11 (25:13), Theorem 14 (25:14), Theorems 24, 25 (25:19), Remark 26 (25:20),
Theorem 29 (25:22 to 25:23), Theorem 30 (25:23), Proposition 31 (25:24).

### 0.4 What the journal changes or adds

Each line was seen in both files. "Added" means: present in the journal, absent from
the manuscript.

1. Section 1.3, p. 25:8: the belief now reads "we believe that this barrier applies
   more broadly (and can be seen as a circuit-complexity analog of Relativization)".
   The parenthesis is added.
2. Section 1.3, p. 25:9: added paragraph on why the localizations hold (algebraic
   methods for A3 to C3; random restrictions for A4 to D4 and D3 to E3; "the
   localization of B4 is technically the most involved contribution of the article";
   "it seems rather surprising" that the oracles can be placed where the magnification
   theorem places them). Quoted in Section 3.
3. Section 1.3, p. 25:9: added paragraph on [12] (Chen, Jin, Williams, STOC 2020) and
   [17] (Cheraghchi, Hirahara, Myrisiotis, Yoshida, STACS 2021) with [40] (McKay,
   Murray, Williams, STOC 2019). Quoted in Sections 2 and 3.
4. Section 1.3, p. 25:10: added paragraph "Locality versus Natural Proofs and
   Relativization". Quoted in Section 5.
5. Section 1.4, p. 25:11: added two "potential ways of bypassing the locality barrier"
   ([12], [25]) and an added open problem (a provably non-naturalizable HM frontier).
   Quoted in Section 5.
6. Section 5.2, p. 25:35: added "(because such hardness magnification theorems are
   false)" and a sentence on what the localizations rule out. Section 5.2.1, p. 25:35:
   added sentence "Consequently, this excludes magnification theorems ...". Quoted in
   Section 3.
7. Theorem 2 (B1$^{\mathcal O}$), p. 25:8: adds "for some oracle $\mathcal O$" and
   reads "every oracle gate has fan-in at most $N^{\varepsilon}$" (manuscript: "every
   oracle $\mathcal O$ has fan-in"). The label of B3$^{\mathcal O}$ adds "above
   Magnification Threshold"; the label of B4$^{\mathcal O}$ already said "Below
   Magnification Threshold" in the manuscript. Proposition 44 (p. 25:29) keeps the manuscript wording, without "for some oracle".
8. Appendix A.1, pp. 25:45 to 25:46: added a sentence on [40] and [17] (one-pass
   streaming, one-tape Turing machines); an added item "Chen-Jin-Williams [12]" with an
   unconditional $N^{2-\varepsilon}$ bound for probabilistic formulas; an added sentence
   on magnification in proof complexity [41] and for non-commutative arithmetic
   circuits [9]. Quoted in Section 2.
9. Footnote 7, p. 25:6 (added): "We remark that lower bounds from HM frontiers A3–E3 and
   A4–D4 do naturalize." Quoted in Section 5.
10. Theorem 24, p. 25:19: the journal statement ends "Then either QP $\not\subseteq$
    P/poly or NP $\not\subseteq$ NC$^1$." The manuscript adds "In particular, NQP
    $\not\subseteq$ NC$^1$." The journal drops that sentence from the statement.
11. Proposition 37 (manuscript 36), p. 25:27: the hypothesis changes. Manuscript: "for
    every $\gamma\in(0,1)$ there is $d\ge2$ such that NP $\not\subseteq$
    Circuit$[2^{O(n^{\gamma})}]$ implies hardness of learning Circuit$[n^d]$ by
    $2^{n^{\gamma}}$-size circuits". Journal: "there is $d\ge2$ such that NP
    $\not\subseteq$ Circuit$[2^{O(n^{1/d})}]$ implies hardness of learning
    Circuit$[n^d]$ by $2^{n^{1/d}}$-size circuits with error $1/n^d$". The conclusion is
    the same in both. Read from the text layer only (outside the items of this issue).
    Section 4.2 also adds two paragraphs (pp. 25:27 to 25:28).
12. Other additions outside the items of this issue: Theorem 36 and a paragraph
    explaining the proof of Lemmas 34 and 35 (pp. 25:25 to 25:26); Figures 1 and 2
    (pp. 25:22 to 25:23); a longer footnote 4 and an added footnote 6 (p. 25:5); a
    reworded history of HM frontiers in Section 1.1 (p. 25:2 to 25:3: Oliveira,
    Santhanam [46] "did not obtain Item 4"; "A striking example ... appeared in
    Reference [43] (see also Reference [11])"); a pointer on p. 25:1 to Reference [47]
    (Rajgopal, D.Phil. thesis, Oxford 2021) "for an alternative exposition".
13. References: 61 in the journal against 56 in the manuscript (both counted entry by
    entry). Added: [9] Carmosino, Impagliazzo, Lovett, Mihajlin, CCC 2018; [17]
    Cheraghchi, Hirahara, Myrisiotis, Yoshida, STACS 2021; [25] Hirahara, CCC 2020;
    [34] Kabanets, Koroth, Lu, Myrisiotis, Oliveira, ACM TOCT 2021; [47] Rajgopal,
    thesis 2021. Manuscript [CJW19b], "Sharp threshold results for computational
    complexity. In Unpublished manuscript, 2019", is journal [12], the STOC 2020 paper
    of the same title. Manuscript [MP17] is journal [41] (Ann. Pure Appl. Log. 2020).
14. Unchanged although an item moved: p. 25:10 still says "In Section 3.2, we identify
    one specific lower bound related to HM frontier D ... cf. Theorem 50". Theorem 50 is
    in Section 5.1.4 (p. 25:34). Recorded as printed.

No difference was found in: Definition 11 (= Definition 63), the frontier boxes A to E,
Theorems 14, 25, 29, 30, Propositions 31, 40, 43, 44 (apart from 7), 51, Lemmas 42, 46,
Theorems 47, 48, 50, 53, 60, Remarks 54 (the citation key only), 61, Corollaries 52, 62,
Proposition 64 (citation keys only), the A.2 prose. Within the limits of the method in
0.2, and with the statements read on page images.

## 1. The locality barrier as the paper defines it

**There is no formal definition of "the locality barrier".** The paper formally defines
local circuit classes (Definition 11). The barrier is described in prose (Section 1.3).
The journal calls it "a circuit-complexity analog of Relativization" (p. 25:8, 25:10).

### 1.1 Definition 11 (Local Circuit Classes), p. 25:13 (Section 2.5); repeated as Definition 63, p. 25:46

Let $\mathcal C$ be a circuit class (the source's examples: $\mathsf{AC}^0[s]$,
$\mathsf{TC}^0_d[s]$, $\mathsf{Circuit}[s]$). Let $q,\ell,a:\mathbb N\to\mathbb N$. A
language $L$ is in $[q,\ell,a]\text{–}\mathcal C$ if there is a sequence $\{E_n\}$ of
oracle circuits such that:

1. each $E_n$ is a circuit from $\mathcal C$;
2. $E_n$ has at most $q(n)$ oracle gates, each of fan-in at most $\ell(n)$, and every
   path from an input gate to an output gate meets at most $a(n)$ oracle gates;
3. there is a language $\mathcal O\subseteq\{0,1\}^*$ such that $\{E_n^{\mathcal O}\}$
   ($E_n$ with its oracle gates set to $\mathcal O$) computes $L$.

The source names the parameters: $q$ "quantity", $\ell$ "locality", $a$ "adaptivity".
Order of quantifiers as printed: there exist $\{E_n\}$, and then one language
$\mathcal O$ for the whole sequence and all its oracle gates. Not stated in the source:
how an oracle gate counts towards the size or the depth of $E_n$ as a member of
$\mathcal C$; whether $\{E_n\}$ is uniform. Section 2.5 says the definition is
"somewhat similar to some definitions appearing in Reference [61]" (Yao 1989).

A.2 (p. 25:46): "In a magnification theorem, it is important to upper bound the uniform
complexity of the oracle gates. For our discussion, this is not going to be relevant."
Section 1.3 (p. 25:8): "we only need the fact that there is some way of setting these
oracles gates so that the resulting circuit or formula solves the original problem."

### 1.2 The barrier in prose

- Abstract (p. 25:2): "existing magnification theorems unconditionally show that the
  problems Q considered above admit highly efficient circuits extended with small fan-in
  oracle gates, while lower-bound techniques against weak circuit models quite often
  easily extend to circuits containing such oracles."
- Section 1.3 (pp. 25:7 to 25:8): the paper presents "a general argument to explain why
  the lower-bound techniques behind A3–E3, A4–D4 in the magnification frontiers from
  Section 1.1 cannot be adapted (without significantly new ideas) to establish the
  required lower bounds in Items A1–E1, respectively. We refer to it as the locality
  barrier."
- Section 1.3 (p. 25:8): the arguments of Items A3 to E3 "quite easily handle (in the
  respective models) the presence of oracles of small fan-in, regardless of the function
  computed by these oracles. Using a more involved argument, we can also localize lower
  bounds from items A4–D4. Consequently, these methods do not seem to be refined enough
  to prove the lower bounds required by A1–D1 without excluding oracle circuits that are
  unconditionally known to exist for the corresponding problems." (Scout's remark: the
  sentence says A1–D1, not A1–E1, as printed.)
- Footnote 13 (p. 25:10): whether a technique avoids the barrier "is relative to a
  particular magnification theorem", since it depends on "number of oracles and their
  fan-ins".
- Footnote 12 (p. 25:9): "we are interested in the regime of barely super-linear size
  circuits and formulas, and our results do not impose a monotonicity constraint on the
  oracle."

### 1.3 Other forms of oracle models used in the paper

The paper uses these forms without a single definition. "Not stated" means the source
gives no formal definition.

| Notation in the source | Meaning as stated | Where |
| --- | --- | --- |
| $\mathsf{AND}_{O(N)}\text{-}L_{O(\theta(N))}\text{-}\mathsf{XOR}$ | output AND of fan-in $O(N)$; middle layer of $L$-oracle gates of fan-in $O(\theta(N))$; bottom layer XOR gates. "Here the subscript denotes the fan-in of a gate." | p. 25:14 (proof of Theorem 14) |
| $\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | "circuits with $N^{1.01}$ gates" of that three-layer form; oracle fan-in $\mathrm{poly}(n)$ | p. 25:28 (Proposition 40) |
| depth-$d$ oracle $\mathsf{AC}^0[\oplus]$, "oracle gates on the $i$th level have fan-in at most $O_i$" | polynomial size | pp. 25:28 to 25:29 (Proposition 40, Lemma 42) |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}[\mathrm{poly}(n)]$, $(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ | polynomial size; the lower bounds add a separate condition on "the total number of input wires in the circuit feeding the $\mathcal O$-gates" | p. 25:29 (Proposition 43), p. 25:34 (Proposition 51) |
| $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}[s]$ | De Morgan formula with XOR leaves; every oracle gate is "in the layer right above the XOR leaves". In the proof of Lemma 46 the oracle gates have the leaves as inputs and $t\le s/n^{\delta}$ (p. 25:30) | pp. 25:8, 25:29 to 25:30 |
| almost-formulas "with oracles of fanin $2^{O(n^{1/2})}$ at the bottom layer of principal formulas computing gates with fanout larger than 1" | a principal formula of a gate $G$ of fan-out $>1$ is a maximal formula computing $G$ from inputs of $F$ and gates of $F$ of fan-out $>1$ | pp. 25:23, 25:31 (Theorem 47) |
| $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[s]$ | not stated in the source. Scout's reading: a top $\mathsf{GapAND}$ of fan-in $O(N)$ over formulas of size $s$ containing oracle gates of fan-in $N^{\beta}$ | p. 25:32 (Theorem 48) |
| $(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$ | depth-$d$ $\mathsf{AC}^0$ with oracle gates; in Proposition 51 "a single oracle gate" | p. 25:34 |
| $\mathsf{AC}^0_d[O_1,\dots,O_d]$ | "$\mathsf{AC}^0_d$ circuits extended with arbitrary oracles, such that oracle gates on the $i$th level (the gates whose distance from the inputs is $i$) have fan-in at most $O_i$" | p. 25:35 |
| oracle formula $F$ with $\mathrm{SIZE}_t(F)$ and adaptivity | Section 6 below; adaptivity: "on any path from root to a leaf, there are at most $o(\log N/\log\log N)$ oracles" (footnote 11, p. 25:8; Theorem 60, p. 25:39) | pp. 25:8 to 25:9, 25:39 |

### 1.4 For N8 and K-05 (recorded, not argued)

What a later issue needs from this source:

- As the source states it: Definition 11 has three parameters, number $q$, fan-in
  $\ell$, adaptivity $a$. It has no parameter for a depth or size charge per oracle
  gate. The only other condition is that $E_n$ is "a circuit from $\mathcal C$".
- As the source states it: on p. 25:35 the $i$th level is "the gates whose distance from
  the inputs is $i$"; in the proof of Theorem 53 (p. 25:37) $S_i$ is "the number of gates
  at level $i$ (i.e., the gates whose distance from the input gates is $i$)". The source
  does not define "distance" (shortest or longest path).
- **Scout's reading, not stated in the source:** in these level counts an oracle gate
  occupies one level, like any other gate. K-05 must treat this as a reading to be
  argued, not as a sourced statement.
- As the source states it: in the proof sketch of Lemma 42 (p. 25:29) an oracle gate at
  level $i$ is represented by its multilinear extension, of degree at most $O_i$, and
  the resulting polynomial has degree $\prod_{i=1}^d\max\{O(\log N),O_i\}$; the lemma
  states degree $\le O(\log N)^d\cdot\prod_{i=1}^dO_i$.
- The paper states nothing about oracle gates of fan-in $\log N$ charged depth
  $O(\log\log N)$, nothing about depth lower bounds for $\mathsf P$, and nothing about
  iterated composition $h^{\diamond k}$ (searched the journal text layer for "depth"
  near "oracle", for "log log" and for "composition").

## 2. Which magnification theorems are shown local

Three lists. Table 2A: the five frontiers A to E, each with an item that gives a circuit
with oracle gates. Table 2B: Proposition 64 (A.2), which restates results of earlier
papers as members of $[q,\ell,a]\text{–}\mathcal C$. Table 2C: further magnification
results that the journal says are subject to the barrier, without a statement.

The general claim of A.2 (p. 25:46): "We can view the results from Appendix A.1 as
unconditional upper bounds on the size of small fan-in oracle circuits solving the
corresponding problems, for a certain choice of oracle gates." And: "The fact that
existing magnification theorems produce such circuits is a consequence of the
algorithmic nature of the underlying proofs, which show how to reduce an instance of a
problem to shorter instances of another related problem. By inspection of each proof, it
is possible to establish a variety of upper bounds. We explicitly state some of them
below." A.1 lists, besides the rows of Table 2B, [55] (Srinivasan, informal), [13] and
[11] (sparse languages, informal) and [12] (probabilistic formulas). Proposition 64
gives no parameters for these.

Conventions of the paper (pp. 25:3, 25:4, 25:12): $N=2^n$ is the input length for MCSP
and MKtP; $\mathsf{Circuit}[s]$: fan-in-two circuits over AND, OR, NOT, counting gates;
$\mathsf{Formula}[s]$: formulas over $U_2$ (fan-in-two AND and OR), counting leaves,
leaves labelled by literals or constants; $\mathsf{AC}^0\text{-}\mathsf{XOR}[s]$: size
"measured as the number of gates"; $\mathsf{Formula}\text{-}\mathsf{XOR}[s]$: at most $s$
leaves, each an XOR of arbitrary arity; a $\gamma$-$\mathsf{Almost}$-$\mathsf{Formula}[s]$
is a circuit with at most $s$ AND, OR, NOT gates of fan-in at most 2, at most $\gamma$ of
them of fan-out $>1$; $\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[s]$: a top
$\mathsf{GapAND}_{O(N)}$ gate "with formulas of size $s$ being inputs of the top gate"
(whether $s$ bounds each formula or their total: not stated in the source). For clique,
$m=\Theta(n^2)$ is the input length. Uniformity of the oracle circuits: not stated in
the source for any row; scout's reading: the classes are non-uniform.

### Table 2A. Frontiers A to E

| Frontier | Problem | Magnification threshold (number, page) | Circuit with oracle gates (number, page) | Oracle fan-in | Number of oracle gates | Size | Depth or placement | How the source supports it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | $\mathsf{MKtP}[n^c,2n^c]$; Theorem 14 has $\mathsf{MKtP}[(\log N)^d,(\log N)^d+c\log N]$ | A1 (p. 25:3): if $\mathsf{MKtP}[n^c,2n^c]\notin\mathsf{AC}^0\text{-}\mathsf{XOR}[N^{1.01}]$ for large $c>1$, then $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$. Theorem 14 (p. 25:14): there is a constant $c$ such that for every large enough constant $d>1$, $\mathsf{MKtP}[(\log N)^d,(\log N)^d+c\log N]\notin\mathsf{AC}^0\text{-}\mathsf{XOR}[N^{1.01}]$ implies $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$. Size: gates. Depth of the $\mathsf{AC}^0$ part: not stated in the statement | (A1$^{\mathcal O}$) Proposition 40, p. 25:28: $\mathsf{MKtP}[n^c,2n^c]\in\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | $\mathrm{poly}(n)$ | not stated in the source (scout's reading: at most the fan-in $O(N)$ of the top AND) | $N^{1.01}$ gates | three layers: AND of fan-in $O(N)$, oracle gates, XOR gates | "The first item is immediate from the proof of Theorem 14 in Section 3.1." (p. 25:28). That proof cites [43] for $\mathsf{AND}_{O(N)}\text{-}L_{O(\theta(N))}\text{-}\mathsf{XOR}$ with $L\in\mathsf{EXP}$, $\theta(N)\ge\log N$ (p. 25:14) |
| B | $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]$ | B1 (p. 25:3): $\notin\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1.01}]$ implies $\mathsf{NQP}\not\subseteq\mathsf{NC}^1$. Theorem 24 (p. 25:19): if $\notin\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1+\varepsilon}]$ for some constant $\varepsilon>0$, then $\mathsf{QP}\not\subseteq\mathsf{P/poly}$ or $\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Theorem 25 (p. 25:19): if $\mathsf{MCSP}[2^{n^{1/3}}]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}\text{-}\mathsf{XOR}[N^{\varepsilon}]$ for some constant $\varepsilon>0$, then $\mathsf{NQP}\not\subseteq\mathsf{NC}^1$; Remark 26 (p. 25:20): this implies B1 and D1 | (B1$^{\mathcal O}$) Theorem 2, p. 25:8: for any $\varepsilon>0$, $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]\in\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ for some oracle $\mathcal O$, every oracle gate of fan-in at most $N^{\varepsilon}$ and in the layer right above the XOR leaves. Same as Proposition 44, p. 25:29 (without "for some oracle") | at most $N^{\varepsilon}$ | not stated in the source | $N^{1.01}$ (scout's reading: leaves, by the Formula-XOR convention) | every oracle "in the layer right above the XOR leaves" | proof sketch, p. 25:31: "The first item follows from an inspection of the proof of Theorem 25 in Section 3.2. Theorem 24 gives the same oracle circuit construction (with different oracles) under the assumption QP $\subseteq$ P/poly." |
| C | $\mathsf{MCSP}[2^{n^{1/2}}/10n,2^{n^{1/2}}]$ in the frontier (p. 25:4); $\mathsf{MCSP}[2^{n^{1/2}}/2n,2^{n^{1/2}}]$ in Theorems 29 and 47 | C1 (p. 25:4): $\notin N^{0.01}\text{-}\mathsf{Almost}\text{-}\mathsf{Formula}[N^{1.01}]$ implies $\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Theorem 29 (pp. 25:22 to 25:23): if the problem is hard for circuits $C$ (with $2^n$ inputs) of size $2^{n+O(n^{1/2})}$ of a stated form (subcircuits generate $y_1,\dots,y_{2^{O(n^{1/2})}}$ and $f(y_i)$, each pair from earlier ones and $\mathrm{tt}(f)$ with only $y_j,f(y_j)$ of fan-out $>1$; then a formula of size $2^{O(n^{1/2})}$ on top), then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | (C1$^{\mathcal O}$) Theorem 47, p. 25:31: computable by $2^{O(n^{1/2})}$-almost-formulas of size $2^{n+O(n^{1/2})}$ with oracles of fan-in $2^{O(n^{1/2})}$ | $2^{O(n^{1/2})}$ | not stated in the source | $2^{n+O(n^{1/2})}$. Size measure with oracles: not stated in the source (without oracles the definition counts AND, OR, NOT gates, p. 25:4; the proof of C3$^{\mathcal O}$ counts leaves, p. 25:32) | oracles "at the bottom layer of principal formulas computing gates with fanout larger than 1" | "The first item follows by inspecting the proof of Theorem 29", with a modification described in the proof (p. 25:32) |
| D | $\mathsf{MCSP}[2^{\sqrt n}]$ | D1 (p. 25:4): $\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{2.01}]\Rightarrow\mathsf{NQP}\not\subseteq\mathsf{NC}^1$ (via Theorem 25 and Remark 26) | (D1$^{\mathcal O}$) Theorem 48 (1), p. 25:32: $\mathsf{MCSP}[2^{\sqrt n}]\in\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$ | $N^{o(1)}$ (scout's reading of the subscript) | not stated in the source | $N^2$ | top $\mathsf{GapAND}$ of fan-in $O(N)$ | "Item 1 of the theorem above follows directly from Theorem 25." (p. 25:32) |
| E | $(n-k)$-$\mathsf{Clique}$, $k=(\log n)^C$ | E1 (p. 25:4): if $(n-k)$-$\mathsf{Clique}\notin\mathsf{AC}^0[m^{1.01}]$ for some $k=(\log n)^C$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Proposition 31 (p. 25:24): let $k(n)=(\log n)^C$ for some constant $C$; if there exists $\varepsilon>0$ such that for every depth $d\ge1$, $(n-k)$-$\mathsf{Clique}\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ (stated "in a slightly weaker form just for simplicity") | (E1$^{\mathcal O}$) Proposition 51, p. 25:34: for each $k=(\log n)^C$ and every large enough depth $d$, $(n-k)$-$\mathsf{Clique}\in(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$, where $\varepsilon_d\to0$ as $d\to\infty$ | at most $O((\log n)^{4C})$ | "a single oracle gate" | $m^{1+\varepsilon_d}$ (measure not stated in the source) | depth $d$ | "by inspection of the proof of Proposition 31", which uses [46]'s kernelization circuit; the oracle input is a kernel $(H,k_H)$ of length $O(k^4)$ (p. 25:34) |

Scout's remarks on Table 2A. (1) The frontier box for C writes $/10n$; Theorems 29 and
47 write $/2n$. Both recorded as printed (pp. 25:4, 25:22, 25:31). (2) Proposition 31
has "there exists $\varepsilon$ for every $d$"; the [46] item of A.1 (p. 25:45) has
"for every $d\ge1$ there exists $\varepsilon>0$". (3) The A1$^{\mathcal O}$ gap
$[n^c,2n^c]$ differs from the gap $[\theta,\theta+c\log N]$ of Theorem 14; the paper
writes A1 and A1$^{\mathcal O}$ with $[n^c,2n^c]$.

### Table 2B. Proposition 64 (A.2, pp. 25:46 to 25:47): earlier magnification theorems as local circuits

The source states these "by inspection of each proof" and gives no proofs (p. 25:46).
The threshold column is the source's own summary in A.1 (pp. 25:44 to 25:46). A.1 marks
the [55] item, the [43] and [40] item, the [13] and [11] item "(Informal)".

| Source cited (journal key; manuscript key) | Threshold as stated in A.1 | Local circuit as stated in Proposition 64: $[q,\ell,a]\text{–}\mathcal C$ |
| --- | --- | --- |
| [3] (AK10); A.1 lists it with [14] (CT19) | for $\Pi\in\{\mathsf{BFE},\mathsf W_{S_5},\mathsf{W5\text{-}STCONN}\}$: if for each $c>1$ there are infinitely many $d\in\mathbb N$ such that $\mathsf{TC}^0$ circuits of depth $d$ need more than $n^{1+c^{-d}}$ wires to solve $\Pi$, then $\mathsf{NC}^1\not\subseteq\mathsf{TC}^0$. Also: MAJ and $\mathsf{ACC}^0$ with $n^{1+c^{-d}}$ wires | for every $\Pi$ as stated and every $\beta>0$: $\Pi_n\in[O(n^{1-\beta}),\,n^{\beta},\,O(1/\beta)]\text{–}\mathsf{TC}^0[O(n)]$. Size measure of $\mathsf{TC}^0[O(n)]$ in Proposition 64: not stated (p. 25:10 says "number of wires" for the parity form) |
| [39] (LW13) | if there is $\varepsilon>0$ such that for every $\delta>0$, $\mathsf{CircEval}\notin\mathsf{Size\text{-}Depth}[n^{1+\varepsilon},n^{1-\delta}]$, then for every $k\ge1$ and $\gamma>0$, $\mathsf{CircEval}\notin\mathsf{Size\text{-}Depth}[n^k,n^{1-\gamma}]$ (in particular $\mathsf P\not\subseteq\mathsf{NC}$) | for every $\delta>0$: $\mathsf{CircEval}_n\in[n\cdot\mathrm{poly}(\log n),\,n^{\delta},\,n^{1-\delta}]\text{–}\mathsf{Circuit}[n\cdot\mathrm{poly}(\log n)]$. Depth of the oracle circuit: not stated in the source |
| [46] (OS18) | $s(n)=n^k$, $\delta(n)=n^{-k}$, $k\in\mathbb N$: if $\mathsf{MCSP}[(s,0),(s,\delta)]\notin\mathsf{Formula}[N^{1+\varepsilon}]$ for some $\varepsilon>0$, then there are $L\in\mathsf{NP}$ on $m$-bit inputs and $\delta>0$ with $L\notin\mathsf{Formula}[2^{m^{\delta}}]$. Also: if there is $k\ge1$ such that for every $d\ge1$ there is $\varepsilon_d>0$ with $\mathsf{MCSP}[(s,0),(s,\delta)]\notin\mathsf{AC}^0_d[N^{1+\varepsilon_d}]$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | for every constructive $n\le s(n)\le2^n/\mathrm{poly}(n)$ and $0<\delta(n)<1/2$: $\mathsf{MCSP}[(s,0),(s,\delta)]\in[N,\,\mathrm{poly}(s/\delta),\,1]\text{–}\mathsf{Formula}[N\cdot\mathrm{poly}(s/\delta)]$ |
| [46] (OS18) | $k(n)=(\log n)^C$, $C\in\mathbb N$ arbitrary: if for every $d\ge1$ there is $\varepsilon>0$ with $k$-$\mathsf{Vertex\text{-}Cover}\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Also: for $k(n)=n^{o(1)}$, if there is $\varepsilon>0$ with $k$-$\mathsf{Vertex\text{-}Cover}\notin\mathsf{DTISP}[m^{1+\varepsilon},m^{o(1)}]$, then $\mathsf P\ne\mathsf{NP}$ | $k=(\log n)^C$, $C\in\mathbb N$: $k$-$\mathsf{Vertex\text{-}Cover}\in[1,\,(\log n)^{4C},\,1]\text{–}\mathsf{AC}^0_d[m^{1+\varepsilon}]$, "where $\varepsilon_d\to0$ as $d\to\infty$" (printed with $\varepsilon$ in the class and $\varepsilon_d$ in the text) |
| [43] (OPS19) | (informal) if there exists $\varepsilon>0$ such that for every small enough $\beta>0$: $\mathsf{MKtP}[2^{\beta n}]\notin\mathsf{TC}^0[N^{1+\varepsilon}]$, or $\notin U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$, or $\notin B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$, or $\notin\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1+\varepsilon}]$, or $\notin\mathsf{BP}[N^{2+\varepsilon}]$, or $\notin(\mathsf{AC}^0[6])[N^{1+\varepsilon}]$, then $\mathsf{EXP}$ is not in the corresponding polynomial-size class | for every $\beta>0$ and every constructive $s(n)\le2^{\beta n}$: $\mathsf{Gap\text{-}MKtP}\in[N,\,\mathrm{poly}(s),\,1]\text{–}\mathsf{Formula}\text{-}\mathsf{XOR}[N\cdot\mathrm{poly}(s)]$ |
| [43] (OPS19) | (informal) if there exists $\varepsilon>0$ such that for every small enough $\beta>0$, $\mathsf{MCSP}[2^{\beta n}]\notin\mathsf{Circuit}[N^{1+\varepsilon}]$, then $\mathsf{NP}\not\subseteq\mathsf{Circuit}[\mathrm{poly}]$ | for every constructive $s(n)\le2^n/\mathrm{poly}(n)$: $\mathsf{Gap\text{-}MCSP}\in[N\cdot\mathrm{poly}(s),\,\mathrm{poly}(s),\,\mathrm{poly}(s)]\text{–}\mathsf{Circuit}[N\cdot\mathrm{poly}(s)]$ |
| [40] (MMW19) | A.1 lists [43] and [40] together, with the quantifiers of the two rows above | for every constructive $s(n)\le2^n/\mathrm{poly}(n)$: $\mathsf{MCSP}[s(n)]\in[O(N/\mathrm{poly}(s)),\,\mathrm{poly}(s),\,O(n/\log(s))]\text{–}\mathsf{Circuit}[N/\mathrm{poly}(s)]$ |

Also stated, in prose, p. 25:10: by [3] (and [14]), $\mathsf{Parity}_n$ "can be computed
by a $\mathsf{TC}^0$ circuit of size $O(n)$ (number of wires) containing $\le
n^{1-\varepsilon}$ oracle gates of fan-in $\le n^{\varepsilon}$, provided that its depth
$d=O(1/\varepsilon)$."

### Table 2C. Further magnification results said to be subject to the barrier (journal only)

| Result | What the journal says | Page |
| --- | --- | --- |
| HM frontier of [12] for $\mathsf{MCSP}[2^{\sqrt n}]$ and two-sided error randomised formulas | "is also subject to the locality barrier based on ideas analogous to the barrier for HM Frontier D (cf. Section 5.1.4)". No statement or parameters are given | p. 25:9 |
| [17] (and [40]): magnification for $\mathsf{MCSP}[2^{o(n)}]$ against one-tape Turing machines | proved "by constructing highly efficient *uniform* oracle algorithms that make short oracle queries". No local-circuit parameters are given | p. 25:9 |
| [12] in A.1: $\mathsf{MCSP}[2^{\beta n}]$ or $\mathsf{MKtP}[2^{\beta n}]$ without $N^{2+\varepsilon}$-size probabilistic formulas implies $\oplus\mathsf P\not\subseteq\mathsf{NC}^1$, resp. $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$ ("If there exists $\varepsilon>0$ such that for every small enough $\beta>0$") | covered only by the general A.2 sentence above; Proposition 64 has no row for it | pp. 25:46 |

## 3. Which lower-bound techniques are shown to localize

| Technique | Bound with oracles (number, page) | Model | Oracle parameters under which it holds | Proof in the paper |
| --- | --- | --- | --- | --- |
| Razborov, Smolensky polynomial method ([49, 54]) | (A3$^{\mathcal O}$) Proposition 40, p. 25:28: for a constant $d$, if $O_1,\dots,O_d\in\mathbb N$ satisfy $\prod_{i=1}^dO_i\le\sqrt N/\omega(\log N)^d$, then $\mathsf{Majority}$ cannot be computed by a depth-$d$ polynomial-size oracle $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ circuit whose oracle gates on the $i$th level have fan-in at most $O_i$. Via Lemma 41 (p. 25:28) and Lemma 42 (p. 25:29) | $\mathsf{AC}^0[\oplus]$, depth $d$, polynomial size | fan-in per level, product bounded as stated; the number of oracle gates is bounded only by the size; any oracle | Lemma 42 has a "Proof Sketch"; the proof of A3$^{\mathcal O}$ combines Lemmas 41 and 42 (p. 25:29) |
| Interactive compression games ([44]) | Proposition 43, p. 25:29 ([44, Corollary 5.3]): (A3$^{\mathcal O}$) $\mathsf{Majority}\notin(\mathsf{AC}^0[\oplus])^{\mathcal O}[\mathrm{poly}(n)]$ "if the total number of input wires in the circuit feeding the $\mathcal O$-gates is $N/(\log N)^{\omega(1)}$" | $\mathsf{AC}^0[\oplus]$, polynomial size | total oracle fan-in, as a condition separate from the size | cited, not proved here; called "an incomparable bound" (p. 25:29) |
| Tal's Formula-XOR bounds ([57]: sign rank; discrepancy; correlation with a parity) | (B3$^{\mathcal O}$) Theorem 2, p. 25:8 = Proposition 44, p. 25:29: for any $\delta>0$, $\mathsf{InnerProduct}$ over $N$ input bits cannot be computed by $N^{2-3\delta}$-size $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ circuits with at most $N^{2-3\delta}$ oracle gates of fan-in $N^{\delta}$ in the layer right above the XOR leaves, for any oracle $\mathcal O$. Via Lemma 46, p. 25:30: for any $\delta>0$, a $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ formula $F$ of size $s$ with every oracle of fan-in at most $n^{\delta}$ right above the XOR leaves (1) has a multilinear $p$ over $\mathbb R$ with at most $s^{O(\sqrt s)}\cdot2^{n^{\delta}\cdot O(\sqrt s)}$ monomials and $\mathrm{sign}(p(x))=F(x)$ on $\{-1,1\}^n$; (2) has some parity that is at least $1/(s^{O(\sqrt s)}\cdot2^{n^{\delta}O(\sqrt s)})$-correlated with $F$ | De Morgan formulas with XOR leaves | oracles only directly above the XOR leaves; fan-in $N^{\delta}$; at most $N^{2-3\delta}$ of them | Proposition 44: "Proof Sketch" (p. 25:31). It says "three different techniques used to show Formula-XOR lower bounds localize" |
| Almost-formula bound for PARITY (polynomial approximation; Theorem 30) | (C3$^{\mathcal O}$) Theorem 47, p. 25:31: for every $\varepsilon<1$, $\mathsf{PARITY}$ is not in $n^{\varepsilon}$-$\mathsf{almost}$-$\mathsf{Formula}[n^{2-9\varepsilon}]$ even if the almost-formulas may use arbitrary oracles of fan-in $<n^{\varepsilon}$ at the bottom layer of principal formulas computing gates with fan-out larger than 1 | almost-formulas | oracle fan-in $<n^{\varepsilon}$; placement as stated | "proved analogously to Theorem 30" (p. 25:32). Without oracles: Theorem 30, p. 25:23: $\mathsf{PARITY}\notin n^{\varepsilon}$-almost-$\mathsf{Formula}[n^{2-9\varepsilon}]$ if $\varepsilon<1$ |
| Shrinkage for Andreev's function ([23, 56]) | (D3$^{\mathcal O}$) Theorem 48 (2), p. 25:32: for $0<\beta<\varepsilon<1$, $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ | formulas under a top $\mathsf{GapAND}_{O(N)}$ | oracle fan-in $N^{\beta}$ with $\beta<\varepsilon$ | proof given (p. 25:33) |
| Pseudorandom generator for MCSP ([18]) | (D3$^{\mathcal O}$) Theorem 48 (3), p. 25:32: $\mathsf{MCSP}[2^n/n^4]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$ | as above | as above | relies on Claim 49 (p. 25:33), for which the source writes "(We omit the details of this proof.)" |
| Random restrictions for $\mathsf{AC}^0$, through compression games ([10], [44, Section 5]) | (E3$^{\mathcal O}$) Proposition 51, p. 25:34: $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ "if the total number of input wires in the circuit feeding the $\mathcal O$-gates is $n/(\log n)^{\omega(1)}$" | $\mathsf{AC}^0$, polynomial size | total oracle fan-in, as a condition separate from the size | "The second item easily follows by simulating oracle circuits via interactive compression games"; the bound "follows immediately from the main result from Reference [10]" (pp. 25:34 to 25:35); no detailed proof |
| Pseudorandom restrictions for MCSP in $\mathsf{AC}^0$ ([18]), below the threshold | Theorem 53, p. 25:36: there is a constant $c$ such that for all $\varepsilon>0$, constants $d$, and $O_1,\dots,O_d$ with $\prod_{i=1}^dO_i\le N/(\log N)^{\omega(1)}$, $\mathsf{MCSP}[n^c,n^{2c}]\notin\mathsf{AC}^0_d[O_1,\dots,O_d][\mathrm{poly}(N)]$ ($\varepsilon$ does not occur in the conclusion as printed) | $\mathsf{AC}^0_d$, polynomial size | fan-in per level, product bounded | proof given (pp. 25:36 to 25:38). It proves "the stronger claim that $S=\Omega(N^{\log N})$" for the number $S$ of gates (p. 25:37) |
| Near-quadratic formula bound for MCSP ([26]), below the threshold | (B4$^{\mathcal O}$) Theorem 2, p. 25:8 = Theorem 60, p. 25:39: there is a universal constant $c$ such that for all constants $\varepsilon>0$ and $\alpha>2$, $\mathsf{MCSP}[n^c,2^{(\varepsilon/\alpha)\cdot n}]$ cannot be computed by oracle formulas $F$ with $\mathrm{SIZE}_3(F)\le N^{2-\varepsilon}$ and adaptivity $o(\log N/\log\log N)$ | De Morgan formulas with oracle gates anywhere | oracle of fan-in $\beta$ charged by $\mathrm{SIZE}_3$ (Section 6); adaptivity $o(\log N/\log\log N)$ | proof given (pp. 25:40 to 25:44) |
| [17] (and [40]): sub-quadratic time lower bound for $\mathsf{MCSP}[2^{(1-o(1))n}]$ against one-tape Turing machines (journal only) | "show that this technique can be localised; it is impossible to extend this technique to $\mathsf{MCSP}[2^{o(n)}]$, with the intention of obtaining magnification (or obtaining magnification from $\mathsf{MCSP}[2^{(1-o(1))n}]$ lower bounds against one-tape Turing machines using similar ideas)" | one-tape Turing machines | not stated in this paper | attributed to [17]; not proved here; [17] not opened |
| Lower bounds through reductions | Corollary 52, p. 25:35: $\mathsf{PARITY}$ is not computable by subquadratic-size $n^{\varepsilon}$-almost-formulas with $n^{\varepsilon'}$ oracle gates computing $\mathsf{MCSP}[2^{n^{1/2}}/2n,2^{n^{1/2}}]$, assuming that after replacing all oracles by $n^{\varepsilon}$-almost-formulas of size $N^{1.1}$ the total size of the resulting circuit remains $<N^{2-9(\varepsilon+\varepsilon')}$, for $\varepsilon+\varepsilon'<1$. On p. 25:10: by the first two items of Theorem 2, a reduction of the kind described from $\mathsf{InnerProduct}$ to $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]$ "does not exist" | almost-formulas; Formula-XOR | as stated | Corollary 52 proved from Theorems 29 and 47 (p. 25:35). "Analogous arguments rule out ... also in other HM frontiers" is said without proof (p. 25:35) |
| Monotone bounds (Razborov [48] for $k$-Clique; Karchmer, Wigderson [35] for ST-CONN) | cited from [61] (Yao): they "extend to Boolean devices with monotone oracles of bounded fan-in" (p. 25:9) | monotone circuits, monotone formulas | monotone oracles of bounded fan-in | not proved here; [61] not opened |

Why the localizations hold, as the journal says (p. 25:9, added): "localizations of
lower bounds A3–C3 based on algebraic methods boil down to the fact that any local
oracle (computing any function over a small number of variables) can be simulated by
low-degree polynomials over finite fields or the reals. Lower bounds from A4–D4 and
D3–E3 based on random restrictions localize, typically, because random restrictions
simplify local oracles". Also: "the localization of B4 is technically the most involved
contribution of the article", and "it seems rather surprising that we are always able
to localize lower bounds with the right position of oracles".

General claims of the paper on this item. "While Theorem 2 does not specify that, we
actually localize all proofs of the lower bounds from B3 and B4 we are aware of" (p.
25:9). Section 5.2 (p. 25:35): the localizations below the threshold "show that one
cannot obtain strong circuit lower bounds by 'lowering the threshold' in certain hardness
magnification proofs (because such hardness magnification theorems are false)"; the
parenthesis and the next sentence are added in the journal. Section 5.2.1 (p. 25:35,
added sentence): the $\mathsf{AC}^0$ lower bounds for MCSP (MKtP) via pseudorandom
restrictions "localize in a very strong sense. Consequently, this excludes magnification
theorems that can be proved by approaches that unconditionally give $\mathsf{AC}^0$
circuit constructions with local oracles for MCSP or MKtP." Section 5.2.2 (p. 25:39):
"This excludes magnification theorems obtained by approaches that unconditionally
produce circuits with oracles".

Where the paper proves "A4–D4" localize (scout's reading of the statements, not a claim
of the source). The paper claims that the bounds of A4 to D4 localize (p. 25:8). The
statements below the threshold are Theorem 53 and Theorem 60.
- Theorem 53 is about $\mathsf{MCSP}[n^c,n^{2c}]$ in $\mathsf{AC}^0_d$. A4 is about
  $\mathsf{MKtP}[n^c,2n^c]$ (p. 25:3; Theorem 15, p. 25:14). The text says "MCSP (MKtP)"
  (p. 25:35); I found no statement for MKtP.
- Theorem 60 is about $\mathsf{MCSP}[n^c,2^{(\varepsilon/\alpha)n}]$ and [26]. B4 and C4
  cite the same source [26] with the parameters $[2^{n^{1/3}},2^{n^{2/3}}]$ and
  $[2^{n^{1/2}}/10n,2^{n^{1/2}}]$ (pp. 25:3, 25:4). The paper does not state the
  localization at those parameters.
- D4 is $\mathsf{MCSP}[2^{\sqrt n}]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{1.99}]$
  from [12] (p. 25:4). I found no statement that localizes it. [12] occurs in the
  journal on pp. 25:4, 25:9, 25:11, 25:46 (searched the text layer).

Corollary 62 (p. 25:40) uses Theorem 60: "The Antichecker Hypothesis is false." The
hypothesis (p. 25:40, restated from [43]): for every $\lambda\in(0,1)$ there are
$\varepsilon>0$ and a collection $\mathcal Y=\{Y_1,\dots,Y_\ell\}$ of sets
$Y_i\subseteq\{0,1\}^n$, $\ell=2^{(2-\varepsilon)n}$, each $|Y_i|=2^{n^{1-\varepsilon}}$,
such that for every $f\notin\mathsf{Circuit}[2^{n^{\lambda}}]$ some $Y\in\mathcal Y$ is an
antichecker for $f$: every circuit of size $2^{n^{\lambda}}/10n$ errs on some $y\in Y$.

## 4. The stated exceptions

| What | What the source says | Number, page |
| --- | --- | --- |
| [28] (IPS97) wire bound for Parity in $\mathsf{TC}^0_d$ | $\mathsf{Parity}_n\notin\mathsf{TC}^0_d[n^{1+c^{-d}}]$ for a constant $c>0$ (wires). Since by [3, 14] Parity has $O(n)$-wire $\mathsf{TC}^0$ circuits with at most $n^{1-\varepsilon}$ oracle gates of fan-in at most $n^{\varepsilon}$ at depth $O(1/\varepsilon)$, "it cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$ that depends on $\varepsilon$." Also: the magnification theorems of [3, 14] "do not achieve a magnification frontier" | prose, p. 25:10 |
| A non-localizable bound above the threshold, frontier D | Theorem 50 (p. 25:34): there is $L\in\mathsf E$ such that $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all constants $\varepsilon>0$, but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$. On p. 25:34: "this lower bound does not localize in the sense of Theorem 48." On p. 25:10 it is "both above the magnification threshold and provably non-localizable" | Theorem 50, p. 25:34 |
| The uniform lower bound of [42] (Oli19) | footnote 14 (p. 25:11): the magnification theorem of [42] has a form for uniform randomized algorithms whose proof gives an algorithm with oracle gates of small fan-in; "the unconditional lower bound established in the same paper does not extend to algorithms with such oracle gates." Section 1.4 cites this as a case where the Item 3 bound is "sensitive to the presence of small fan-in oracles" | footnote 14, p. 25:11 |
| $\mathsf{AC}^0$ with parity gates and per-level fan-in | Remark 54 (p. 25:36): a lower bound for an explicit problem with parameters similar to Theorem 53 "is not known for $\mathsf{AC}^0$ oracle circuits extended with parity gates (see Reference [44] for results in this direction)" | Remark 54, p. 25:36 |
| Adaptivity in Theorem 60 | Theorem 60 needs adaptivity $o(\log N/\log\log N)$. Remark 61: adaptivity "can be at most $O(\log N)$" given $\mathrm{SIZE}_3(F)\le N^{2-\varepsilon}$. The paper calls this "a moderate constraint on the adaptivity" (p. 25:39). Adaptivity between these: not treated in the source | Theorem 60, Remark 61, p. 25:39 |
| Magnification without oracle circuits | A.2 (p. 25:47): "We stress, however, that not every hardness magnification theorem needs to lead to an unconditional construction of efficient oracle circuits. (All the proofs that we know of produce such circuits though.)" Section 1.4 (p. 25:11): "it might be possible to establish magnification theorems using a technique that does not produce circuits with small fan-in oracles" | A.2, p. 25:47; Section 1.4, p. 25:11 |
| Possible ways around (journal only) | Section 1.4 (p. 25:11): "recent works suggest approaches such as the Explicit Obstructions framework by Reference [12], or the meta-computational view of PRG constructions by Reference [25], as potential ways of bypassing the locality barrier." [12] and [25] not opened | Section 1.4, p. 25:11 |
| Parameters | footnote 13 (p. 25:10): whether a technique avoids the barrier "is relative to a particular magnification theorem" | footnote 13, p. 25:10 |

Scout's remark. Page 25:10 says "In Section 3.2, we identify one specific lower bound
related to HM frontier D, which is both above the magnification threshold and provably
non-localizable, cf. Theorem 50". Theorem 50 is in Section 5.1.4 (p. 25:34). The
manuscript, arXiv v1 and ITCS 2020 say "Section 3.2" and "Theorem 49". Recorded as
printed.

## 5. The thesis

The paper states no thesis, conjecture or hypothesis about locality under that name.
What it states:

- A belief. Section 1.3 (p. 25:8): "we believe that this barrier applies more broadly
  (and can be seen as a circuit-complexity analog of Relativization)." The parenthesis
  is in the journal only.
- An assessment. Section 1.4 (p. 25:11): "locality provides a unified explanation for
  the difficulty of adapting combinatorial lower-bound techniques to exploit most (if not
  all) known magnification frontiers".
- A view. A.2 (p. 25:46): "We can view the results from Appendix A.1 as unconditional
  upper bounds on the size of small fan-in oracle circuits solving the corresponding
  problems, for a certain choice of oracle gates."
- An observation. A.2 (p. 25:47): "All the proofs that we know of produce such circuits
  though." Paired with: "not every hardness magnification theorem needs to lead to an
  unconditional construction of efficient oracle circuits."
- Ways out, as possibilities (Section 1.4, p. 25:11): new frontiers whose Item 3 bound
  is sensitive to small fan-in oracles (achieved for uniform bounds in [42]);
  magnification by a technique that produces no circuits with small fan-in oracles; and
  (journal only) the Explicit Obstructions framework of [12] and the meta-computational
  view of PRG constructions of [25].
- Open problems (Section 1.4, p. 25:11): (i) "is hardness magnification for worst-case
  $\mathsf{MCSP}[n^c,2^{n^{\gamma}}]$ with $\gamma<1$ non-naturalizable?" (ii) journal
  only: "It would be thus desirable to obtain an HM frontier that is provably
  non-naturalizable, or at least a non-naturalizable hardness magnification theorem that
  would not require a non-naturalizable lower bound." (iii) whether "hardness
  magnification overcomes natural proofs in a much broader sense", for
  non-meta-computational problems. (iv) "it would be useful to investigate the locality
  of additional lower-bound techniques. Can we, for example, come up with
  non-localizable lower bounds similar to Theorem 50 that would be above the
  magnification threshold and work for a problem more closely related to the one from
  the corresponding HM frontier?" I found no later item of the paper that settles any of
  these. Section 4.2 (pp. 25:27 to 25:28) relates (i) to basing hardness of learning on
  worst-case assumptions (Proposition 37); it does not settle it.

Locality compared with natural proofs and relativization (journal only).
- Section 1.3, p. 25:10, paragraph "Locality versus Natural Proofs and Relativization":
  "How does the formal 'strength' of the natural proofs and relativization barriers
  compare to that of the locality barrier? Locality can be seen as a circuit-complexity
  analog of the relativization barrier. While natural proofs are based on a global
  condition (cryptographic conjectures), relativization and locality show that some
  proof techniques 'sweep in' additional results that are not true relative to
  appropriate oracles."
- Footnote 7, p. 25:6: "We remark that lower bounds from HM frontiers A3–E3 and A4–D4 do
  naturalize." It gives B3 (learning algorithms of [34]) and C3 (Lemma 52 of [34]) as
  examples. [34] not opened.

In our notation, the A.2 observation reads (scout's paraphrase, not the source's
statement): for each magnification theorem known to the authors, with problem $Q$,
model $\mathcal C$ and threshold $s$, the proof yields $Q\in[q,\ell,a]\text{–}\mathcal C$
with size about $s$ and $\ell$ small. The paper gives parameters only for the rows of
Tables 2A and 2B, some "by inspection". It does not state it as a claim about every
threshold.

## 6. Cost conventions: how an oracle gate is charged

| Model | Charge of an oracle gate | Where |
| --- | --- | --- |
| $[q,\ell,a]\text{–}\mathcal C$ (Definition 11) | not stated in the source. Oracle gates are bounded separately by $q$, $\ell$, $a$; $E_n$ must be "a circuit from $\mathcal C$" | p. 25:13 |
| $\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | the circuit has "$N^{1.01}$ gates"; scout's reading: an oracle gate counts as one gate | p. 25:28 |
| $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ | the number of oracle gates is bounded separately (B3$^{\mathcal O}$: at most $N^{2-3\delta}$; proof of Lemma 46: $t\le s/n^{\delta}$). How size is counted with oracles: not stated in the source. Scout's reading: size counts leaves, as for Formula-XOR, and an oracle gate costs nothing in size | pp. 25:8, 25:30 |
| almost-formulas with bottom oracles | "Let $L'(f)$ be the size (i.e., the number of leafs) of the smallest formula with local oracles at the bottom computing $f$" (proof of C3$^{\mathcal O}$); scout's reading: oracle gates cost nothing in size there | p. 25:32 |
| $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[s]$ | not stated in the source | p. 25:32 |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ and $(\mathsf{AC}^0)^{\mathcal O}$ in Propositions 43, 51 | size $\mathrm{poly}(n)$; separately, "the total number of input wires in the circuit feeding the $\mathcal O$-gates" is bounded ($N/(\log N)^{\omega(1)}$, resp. $n/(\log n)^{\omega(1)}$). How an oracle gate counts towards the size: not stated in the source | pp. 25:29, 25:34 |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ in Proposition 40; $\mathsf{AC}^0_d[O_1,\dots,O_d]$ | the fan-in at level $i$ is bounded by $O_i$; size is polynomial. Levels are "the gates whose distance from the inputs is $i$" (p. 25:35; also p. 25:37). Scout's reading, not stated: an oracle gate occupies one level | pp. 25:28, 25:35, 25:37 |
| oracle formulas, $\mathrm{SIZE}_t$ | by fan-in: "if we replace every oracle $\mathcal O$ with fan-in $\beta$ in $F$ by a formula of size $\beta^t$ that reads all its inputs exactly $\beta^{t-1}$ times". Formally (p. 25:39): $\mathrm{SIZE}_t(F)=\mathrm{SIZE}_t(F_1)+\mathrm{SIZE}_t(F_2)$ for $F=F_1\wedge F_2$ or $F=F_1\vee F_2$, and $\mathrm{SIZE}_t(F)=\beta^{t-1}\cdot\sum_{i=1}^{\beta}\mathrm{SIZE}_t(F_i)$ for $F=\mathcal O(F_1,\dots,F_\beta)$. Theorem 60 uses $t=3$. Size of a leaf: not stated in the source (scout's reading: 1) | pp. 25:9, 25:39 |
| $\mathsf{TC}^0[O(n)]$ for [3] | "number of wires" on p. 25:10; not stated in Proposition 64 | pp. 25:10, 25:46 |

## 7. Seed check (against the journal text)

### `e2/STATE.md`, N14

| # | Sentence of the seed | Verdict |
| --- | --- | --- |
| 1 | "The problems that magnify have, without any assumption, small circuits once oracle gates of small fan-in are allowed." | **Corrected.** The paper gives parameters for the five frontier problems (Table 2A: Proposition 40, Theorem 2 = Proposition 44, Theorems 47, 48, Proposition 51; pp. 25:8, 25:28 to 25:34) and for seven earlier results (Proposition 64, pp. 25:46 to 25:47, "by inspection", no proofs). It states the view that the results of A.1 are "unconditional upper bounds on the size of small fan-in oracle circuits ... for a certain choice of oracle gates" (p. 25:46). It does not claim this for every problem that magnifies: "not every hardness magnification theorem needs to lead to an unconditional construction of efficient oracle circuits. (All the proofs that we know of produce such circuits though.)" (p. 25:47) |
| 2 | "The usual lower-bound techniques for weak models extend to circuits with such gates." | **Corrected.** The source says they "quite often easily extend" (abstract, p. 25:2). It shows it for the techniques of Section 3 above, each under stated limits on oracle fan-in, number, placement or adaptivity (pp. 25:28 to 25:44) |
| 3 | "Not every technique does." | **Confirmed.** p. 25:10 (the [28] wire bound against [3, 14]); Theorem 50, p. 25:34; footnote 14, p. 25:11 |
| 4 | "For the self-reducible problems of N10 the reason is visible: the self-reduction to instances of size $n^{\varepsilon}$ is itself a nearly linear circuit with oracle gates of fan-in $n^{\varepsilon}$ (derived)." | **Corrected.** It is in print, not only derived. Proposition 64, first item (p. 25:46): for $\Pi\in\{\mathsf{BFE},\mathsf W_{S_5},\mathsf{W5\text{-}STCONN}\}$ and every $\beta>0$, $\Pi_n\in[O(n^{1-\beta}),\,n^{\beta},\,O(1/\beta)]\text{–}\mathsf{TC}^0[O(n)]$, stated "by inspection" without proof. For $\mathsf{Parity}_n$ (p. 25:10, from [3, 14]): size $O(n)$ wires, at most $n^{1-\varepsilon}$ oracle gates of fan-in at most $n^{\varepsilon}$, depth $O(1/\varepsilon)$. The size is linear, $O(n)$, not only nearly linear. The paper's reason (p. 25:46): the proofs "reduce an instance of a problem to shorter instances of another related problem"; the word "self-reduction" does not occur in its text (searched the text layer; it occurs only in the title of [3]). N10 names formula evaluation; $\mathsf{BFE}$ is in the list (scout's reading: $\mathsf{BFE}$ is Boolean formula evaluation; the journal does not expand the name; it occurs only on pp. 25:45 and 25:46, text-layer search) |

### `e2/STATE.md`, N8

| Item | Verdict |
| --- | --- |
| "Consequence: a lower-bound method for depth that stays valid when arbitrary gates of fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for such $t$." | **Not found** in this source. The paper has no depth charge per oracle gate as a parameter (Definition 11, p. 25:13), no oracle gates of fan-in $\log N$ at cost $O(\log\log N)$, and no statement on depth methods or on $H(t)$. What the paper does have is in Section 1.4 above, for K-05. I neither prove nor refute N8 |
| "Audit. K-05, against the formal definition of the locality barrier (M-06)" | **Corrected.** The paper has no formal definition of the barrier. It has a formal definition of local circuit classes $[q,\ell,a]\text{–}\mathcal C$: Definition 11, p. 25:13, repeated as Definition 63, p. 25:46 (Section 1.1 above). The barrier is prose (Section 1.2 above) |

### `e2/CHARTER.md`, X1

Sentence: "In print as a thesis for the problems that Chen and others 2022 treat".

**Corrected.** The paper does not state a thesis. For the problems it treats it proves,
or states by inspection, circuits with small fan-in oracle gates: the five frontier
problems (Table 2A) and the seven items of Proposition 64 (Table 2B). Beyond these it
states a view ("We can view the results from Appendix A.1 as unconditional upper bounds
on the size of small fan-in oracle circuits", p. 25:46), an observation ("All the
proofs that we know of produce such circuits", p. 25:47) and a belief ("this barrier
applies more broadly", p. 25:8). Scout's remark: in Table 2A the oracle circuit's size,
as printed, is at or below the threshold of the same row, in the same model with the
oracle placement restricted; this is my comparison of the printed parameters, not a
statement of the source. In Table 2B the depth of the [39] circuit is not stated in the
source. Scout's remark: X1 as a hypothesis about "every amplification threshold in the
ledger" is not a statement of this source.

### `e2/CHARTER.md`, X2: what the paper says on locality and relativization (no verdict)

- p. 25:8: the barrier "can be seen as a circuit-complexity analog of Relativization"
  (journal only).
- p. 25:10: "Locality can be seen as a circuit-complexity analog of the relativization
  barrier. While natural proofs are based on a global condition (cryptographic
  conjectures), relativization and locality show that some proof techniques 'sweep in'
  additional results that are not true relative to appropriate oracles." (journal only)
- The paper gives no formal statement relating the two barriers. It names no technique
  that relativizes and fails to localize, or the reverse (searched the text layer for
  "elativiz": pp. 25:8 and 25:10 only).
- On naturalness, for comparison only: footnote 7 (p. 25:6) says the lower bounds of
  A3 to E3 and A4 to D4 "do naturalize"; Theorem 1 (p. 25:6) and Section 1.2 treat
  natural proofs. No verdict on X2 is given here.

## 8. Abstract against full text

- The abstract says the magnification theorems "unconditionally show" efficient oracle
  circuits for "the problems Q considered above". The full text gives parameters for
  frontiers A to E with oracle placement restricted, mostly "by inspection" of a proof
  (pp. 25:28 to 25:34), and lists earlier results without proof (pp. 25:46 to 25:47).
- The abstract says lower-bound techniques "quite often easily extend". The full text
  needs parameter limits: per-level fan-in products (Proposition 40, Theorem 53), total
  oracle fan-in (Propositions 43, 51), adaptivity $o(\log N/\log\log N)$ (Theorem 60),
  $\beta<\varepsilon$ (Theorem 48). One proof step is omitted (Claim 49). It gives one
  non-localizable bound above a threshold (Theorem 50) and the [28] exception (p.
  25:10).
- The abstract says slightly superlinear bounds for "certain versions" of MCSP imply
  that there are no natural proofs. Theorem 1 (p. 25:6) fixes these versions:
  approximate $\mathsf{MCSP}[(n^c,0),(2^{n^{\gamma}},n^{-c})]$ and worst-case
  $\mathsf{MCSP}[n^c,2^n/n^c]$ against $\mathsf{Circuit}[N^{1+\varepsilon}]$, each with
  "There exist" quantifiers on $c,\gamma,\varepsilon$. Left open: p. 25:7 says Theorem
  1 "leaves open whether hardness magnification for worst-case versions of MCSP such as
  $\mathsf{MCSP}[n^c,2^{n^{\varepsilon}}]$ refutes natural proofs as well"; p. 25:11
  asks it for $\mathsf{MCSP}[n^c,2^{n^{\gamma}}]$ with $\gamma<1$.
- The journal abstract adds the phrase "As the non-existence of natural proofs implies
  the non-existence of efficient learning algorithms" (p. 25:1); the full text gives
  this as Theorem 1 (c) $\Leftrightarrow$ (d) (p. 25:6).

## 9. Not verified, and read depth

Read depth in the journal version of record (run 2):

| Part | Depth |
| --- | --- |
| Abstract, Section 1 (pp. 25:1 to 25:11), Section 2.5 (p. 25:13), Section 5.1 statements and short proofs (pp. 25:28 to 25:35), Section 5.2 opening and 5.2.1 statements (pp. 25:35 to 25:36), Section 5.2.2 up to Corollary 62 (pp. 25:39 to 25:40), Appendix A (pp. 25:44 to 25:47), references (pp. 25:47 to 25:49) | full text, read in run 2 |
| Statements of Theorems 14, 15, 24, 25, 29, 30, Remark 26, Proposition 31, Theorem 36, Proposition 37 | full text of the statement, run 2 |
| Sections 2.1 to 2.4, 2.6, 2.7, the rest of Sections 3 and 4 (pp. 25:11 to 25:28), the proof of Theorem 53 (pp. 25:36 to 25:38) and of Theorem 60 (pp. 25:40 to 25:44) | not reread in full in run 2. Compared letter by letter with the manuscript (Section 0.2), whose text run 1 read (with the proofs of Theorem 15, Corollary 19, Lemma 27, Claim 28, Lemmas 34, 35 and Theorem 60 skimmed there). Every difference of 8 or more letters on these pages was read in the journal |

Journal page images read in run 2 (150 dpi; some as crops): pp. 25:3, 25:4, 25:6 (lower
half), 25:7 (lower half), 25:8, 25:9 (middle), 25:10 (upper half), 25:11 (upper part), 25:13 (lower half),
25:14 (lower half), 25:19, 25:20, 25:22 (lower part), 25:23 (upper part and Theorem 30),
25:24 (upper part), 25:28, 25:29, 25:30, 25:31, 25:32, 25:33, 25:34, 25:35, 25:36,
25:37, 25:39, 25:40, 25:45, 25:46. Formulas on other journal pages were taken from the
text layer only: pp. 25:1, 25:2, 25:5, 25:7 (upper half), 25:12, 25:15 to 25:18, 25:21, 25:25 to
25:27 (Theorem 36, Proposition 37), 25:38, 25:41 to 25:44, 25:47 (the last three rows
of Proposition 64), 25:48, 25:49.

Not verified:

1. The served journal file differs in size and checksum from the repository's bitstream
   record (Section 0.1). Why: not determined. Its pages 25:1 to 25:49 carry the
   publisher's layout and the DOI.
2. The letter comparison does not compare digits, exponents or symbols. A change inside
   a formula on a page that was not read on an image would not be seen. The statements
   in this sheet were read on page images, apart from the pages listed above.
3. Proposition 37 and the Section 4.2 additions were read from the text layer only;
   they are outside the items of this issue.
4. ITCS 2020 was spot-checked in run 1, not compared in full.
5. The meaning of $\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}$ (Theorems 48, 50) is
   the scout's reading; the source does not define it.
6. That an oracle gate occupies one level in $\mathsf{AC}^0_d[O_1,\dots,O_d]$ is the
   scout's reading (Sections 1.4 and 6).
7. All works cited inside the paper ([3], [10], [12], [14], [17], [18], [25], [26], [28],
   [34], [39], [40], [42], [43], [44], [46], [57], [61] and the others) were not opened.
   Their content is recorded only as this paper states it.
8. Proposition 64 and the "by inspection" items of Table 2A have no proof in the source.
   Claim 49 has its proof omitted.
