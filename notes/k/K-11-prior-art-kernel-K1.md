# K-11. Prior art for kernel K1 (seeds N24 to N30)

Scout run 1 of 13 Dec 2026. Status claimed: see the hand-in
`ledger/2026-12-13-K-11-scout-1.md`. Everything marked "scout's remark" or "scout's
reading" is mine and is unaudited. No proofs. The seeds N24 to N34 of `e2/STATE.md` are
claims of an analysis session; nothing below treats them as sources. `WP-K1.md` is cited
nowhere as a source.

**Notation.** $T_2^n$ is threshold 2 on $n$ bits. $L$ is De Morgan formula size (leaves;
$\wedge,\vee$ gates of fan-in 2, leaves labelled by literals); $L_m$ the same with no
negations. $D$, $D_m$ the corresponding depths. Where a source uses another convention,
the row says so. $f\diamond g$ has the outer function first. "Read on the page image"
means that I read the formula on a rendered image of the page, not only in the text
layer.

## 0. Identification and versions

Registries queried on 13 Dec 2026: Crossref (`api.crossref.org/works/<doi>` and its
bibliographic search) and the arXiv abstract pages. Title, first author and year compared
with the citation in each case.

| Source | Identifier | Registry record | Versions found | Version read; depth |
| --- | --- | --- | --- | --- |
| Wegener 1987, *The Complexity of Boolean Functions* (Wiley–Teubner) | no DOI; the ECCC online edition held in `sources/pdf/` | not queried (book) | one edition known to me | ECCC online copy; Ch. 8, pp. 235 to 238 (§8.1) and pp. 258 to 260 (§8.8, to Theorem 8.1) read on page images |
| Newman, Ragde, Wigderson 1990, "Perfect hashing, graph entropy, and circuit complexity" | doi:10.1109/SCT.1990.113958 | Crossref: same title, Newman, Ragde, Wigderson, Proc. Fifth Annual Structure in Complexity Theory Conf., pp. 91 to 99; year empty in the record. Matches | proceedings version only ("preliminary version" on its title page); no journal version found (not searched further) | author copy, IAS: `https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NRW90/nrw90.pdf`, a scan without text layer, file ModDate 2002-08-14. Read on page images: pp. 91 to 96. Pp. 97 to 99 (with the reference list) not read |
| Krichevskii 1964, Soviet Physics Doklady 8, 770 to 772 (as cited by Wegener and by Churchill, Nagle) | no identifier found | Crossref bibliographic search: no record | | **not opened**: no open copy found |
| Hansel 1964, C. R. Acad. Sci. Paris 258, 6037 to 6040 (as cited by Wegener) | no identifier found | Crossref bibliographic search: no record | an open scan of the Comptes rendus may exist on Gallica; one search found none | **not opened** |
| Bollobás, Scott 2007, "On separating systems", European J. Combin. 28 | doi:10.1016/j.ejc.2006.04.003 | Crossref: same title, Bollobás, Scott, Eur. J. Combin. 28, 1068 to 1071, May 2007. Matches | | **not opened**: no open copy searched for; its Theorem is read only as cited by Churchill, Nagle |
| Churchill, Nagle 2020, "Bipartite Hansel results for hypergraphs" | doi:10.1016/j.ejc.2020.103136 | Crossref: same title, Churchill, Nagle, Eur. J. Combin. 89, article 103136, Oct 2020. Matches | accepted manuscript on NSF PAR (`https://par.nsf.gov/servlets/purl/10204791`, file date 2020-12-07); journal version not opened | NSF PAR copy; §1 (pp. 1 to 2) read in the text layer; rest not read |
| Khrapchenko 1971, "Method of determining lower bounds for the complexity of P-schemes", Math. Notes 10 | doi:10.1007/BF01747074 | Crossref: same title, Khrapchenko, Math. Notes Acad. Sci. USSR 10(1), 474 to 479, Jul 1971. Matches | | **not opened**: paywalled; no open copy found |
| Karchmer, Raz, Wigderson 1995, comput. complexity 5 | doi:10.1007/BF01206317 | Crossref: same title, Karchmer, Raz, Wigderson, Computational Complexity 5(3-4), 191 to 204, Sep 1995. Matches | as in sheets K-02 and K-10 | owner's copy of the printed journal text, p. 196 read on the page image; the rest as in K-02 and K-10 |
| Laplante, Lee, Szegedy 2006, comput. complexity 15 | doi:10.1007/s00037-006-0212-7; arXiv quant-ph/0501057 | Crossref: "The quantum adversary method and classical formula size lower bounds", Laplante, Lee, Szegedy, Computational Complexity 15(2), 163 to 196, Jun 2006. arXiv: same title and authors, v1 12 Jan 2005, v2 listed. Match | arXiv v1, v2; journal | arXiv v2 (held). Read on page images: pp. 6 (Lemma 16, Corollary 17), 9 (§5.1, Theorem 27), 12 (§7.1); the definition of formula size on p. 3 in the text layer. Journal version not opened |
| Ueno 2009 / 2012 | arXiv 0902.2146; doi:10.1016/j.tcs.2012.02.005 | arXiv: "A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints", Kenya Ueno, v1 12 Feb 2009, only v1 listed; the PDF carries STACS 2009 page numbers (pp. 685 to 696). Crossref: same title, Ueno, Theoret. Comput. Sci. 434, 87 to 97, May 2012. Match | arXiv v1 (= STACS 2009 text); journal 2012 | arXiv v1. Read on page images: pp. 687 (intro), 694 (Theorem 6.2). Theorem 6.1 (p. 692 to 693) in the text layer only. Journal version not opened |
| Chukhin, Kulikov, Mihajlin, Smal 2026 | arXiv 2611.36230 | arXiv: "Solving One of Many Instances Is Almost as Hard as Solving One", Nikolai Chukhin, Alexander S. Kulikov, Ivan Mihajlin, Alexander V. Smal; submitted 26 Nov 2026; only v1 listed. Matches the dispatch | v1 only | v1 (28 pp., saved). Read on page images: printed pp. 2 to 5 (all of §1, Theorems 1.1 to 1.8) and pp. 19 to 20 (Lemma 6.5 to Lemma 6.9). In the text layer: §3 (Definitions 3.3, 3.4, Remark 3.5, Lemmas 3.6, 3.7), the list of statements of §4 to §6, and §7 (open problems). §2, §4, §5, §6.1 to §6.2, §6.5 beyond Lemma 6.9, the proofs, and the references not read. **Partial** |
| Newman 1991, Inform. Process. Lett. 39 | doi:10.1016/0020-0190(91)90157-D | Crossref: "Private vs. common random bits in communication complexity", Newman, IPL 39(2), 67 to 71, Jul 1991. Matches | | see §4 |
| Feder, Kushilevitz, Naor, Nisan 1995, SIAM J. Comput. 24 | doi:10.1137/S0097539792235864 | Crossref: "Amortized Communication Complexity", Feder, Kushilevitz, Naor, Nisan, SICOMP 24(4), 736 to 750, Aug 1995. Matches | | see §4 |
| Karchmer, Kushilevitz, Nisan 1995, SIAM J. Discrete Math. 8 | doi:10.1137/S0895480192238482 | Crossref: "Fractional Covers and Communication Complexity", Karchmer, Kushilevitz, Nisan, SIDMA 8(1), 76 to 92, Feb 1995. Matches | | see §4 |

A guessed identifier for Bollobás, Scott (doi:10.1016/j.ejc.2006.01.007) resolved to
another paper (Oxley, Semple, Whittle) and was discarded; the identifier above came from
the bibliographic search.

## 1. The one-level bound for threshold 2 (N24 claim 2, N25 (a))

### 1.1 Wegener 1987, Ch. 8, §8.1 (pp. 235 to 238; page images)

- Convention (p. 235). $L^*(f)$ is the least number of gates of a formula; Wegener
  defines $L(f)=L^*(f)+1$, the number of leaves. $L_m$ is the monotone version.
- **Theorem 1.1** (p. 235). $L_m(T_2^n)=O(n\log n)$. If $n=2^k$, then
  $L_m(T_2^n)\le n\log n$. Proof by the recursion (1.1) to (1.2) (p. 236); for $n$ not a
  power of two the proof adds 0-inputs.
- Attribution (p. 236), the source's words: "This simple approach is optimal if
  $n=2^k$. We prove this claim for the monotone basis (Hansel (64)). For the complete
  basis $\{\wedge,\vee,\neg\}$ we refer to Krichevskii (64)."
- **Definition 1.1** (p. 236). A monotone formula is *single-level* if no directed path
  combines $\wedge$-gates.
- **Lemma 1.1** (p. 236). There is an optimal monotone formula for $T_2^n$ that is
  single-level.
- **Theorem 1.2** (p. 237). $L_m(T_2^n)\ge n\log n$. Hypotheses: none beyond $n$; the
  statement has no restriction to powers of two. Model: monotone formulas over
  $\{\wedge,\vee\}$, size in leaves. Proof on pp. 237 to 238 (AM–GM over a partition of
  $\{1,2\}^p$).
- **Corollary 1.1** (p. 238). $L_m(T_k^n)=\Omega(n\log n)$ if $1<k<n$.
- Wegener states no bound with negations for $T_2^n$ in §8.1; he refers to Krichevskii.

### 1.2 Newman, Ragde, Wigderson 1990 (pp. 92, 94 to 96; page images of a scan)

- Formula model (§3, p. 94). Leaves labelled by variables or their negations, inner nodes
  AND, OR. Size is the number of leaves. $L(f)$ the least size; $L_M(f)$ the least size
  of a monotone formula, for monotone $f$.
- Intro (p. 92), the source's words: "The $n\log n$ lower bound of Krichevskii [21] for
  the size of any formula computing the function $Th_2^n$", set beside "the
  $\Omega(nk\log(n/k))$ lower bound of Snir [28] for the size of any monotone
  $\wedge,\vee$ formula computing $Th_k^n$". Also p. 92: graph entropy "yields
  non-monotone lower bounds".
- **Theorem 3.1** (p. 95). If $g$ is monotone on $n$ variables, then
  $L_M(g)\ge n\,\mu(g)$, where $\mu(g)=H(G(g))+|(g)_1|/n$, $(g)_k$ the minterms of size
  $k$, $G(g)$ the graph of the minterms of size 2, $H$ the graph entropy (Körner) for the
  uniform distribution.
- **Lemma 3.1** (p. 96), attributed: "Krichevskii [21] proved the following lemma by
  induction on the number of variables." For every Boolean $f$ with $f(S)=0$ for all
  $|S|=1$ there is a monotone $\psi_f$ with (1) $\psi_f(S)=0$ for all $|S|=1$;
  (2) $\psi_f(S)\ge f(S)$ for all $|S|=2$; (3) $L_M(\psi_f)\le L(f)$. No proof is given
  in NRW.
- **Theorem 3.2** (p. 96). If $f(S)=0$ for every $|S|=1$, then $L(f)\ge n\,\mu(f)$.
  Proof from Lemma 3.1 and Theorem 3.1.
- **Corollary 3.1** (p. 96). $L(Th_2^n)\ge n\log n$. Introduced as "a simple proof of a
  theorem originally due to Krichevskii ([21], see also [15])". Hypotheses: none on $n$.
  Model: De Morgan formulas with negated leaves, size in leaves. The source adds: "it is
  simple to prove that there is a matching upper bound"; no exact value is stated.
- The reference [21] of NRW was not read in the reference list (p. 99 not read).
  Scout's remark: Wegener and Churchill, Nagle cite Krichevskii 1964 with the title
  "Complexity of contact circuits realizing a function of logical algebra", Sov. Phys.
  Dokl. 8, 770 to 772.

### 1.3 Hansel and the exact value: Churchill, Nagle 2020 (§1, text layer)

- Definition (p. 1). For disjoint $A,B\subseteq V$, $|V|=n$, the pair $\{A,B\}$ covers an
  edge $K$ if $K\subseteq A\cup B$ and $K$ meets both. $h(n,2)$ is the least value of
  $\sum_{\{A,B\}\in\mathcal C}(|A|+|B|)$ over all families $\mathcal C$ covering all pairs.
- **Theorem 1.1** (cited as Hansel (1964)). For all integers $n\ge2$:
  $\lceil n\log_2n\rceil\le h(n,2)\le n\lceil\log_2n\rceil$.
- The source's words: "Independently, Krichevskii [10] proved a result similar to
  Theorem 1.1".
- **Theorem 1.2** (cited as Bollobás and Scott (2007)). For an integer $n\ge2$, with
  $p=\lfloor\log_2n\rfloor$ and $R=n-2^p$: $h(n,2)=np+2R$. Read in the text layer only:
  the exponent of $2^p$ is lost there ("R = n−2p"); the reading $2^p$ is mine, and it is
  the only reading under which $R\ge0$ for all $n$. Not checked on a page image.
- Churchill, Nagle say nothing about formulas (searched in the text layer for "formula",
  "circuit", "Boolean": only the title of Hansel's note).

### 1.4 Answers for item 1 of the dispatch

- **For which formulas is $L(T_2^n)\ge n\log n$ proved?** In print, read: monotone
  formulas, all $n$ (Wegener, Theorem 1.2, p. 237, with proof). De Morgan formulas with
  negated leaves, all $n$ (NRW, Corollary 3.1, p. 96), with a proof that rests on
  Krichevskii's Lemma 3.1, which NRW state and attribute but do not prove. The
  originals of Krichevskii and Hansel were not opened. Wegener attributes the monotone
  case to Hansel and the case of the basis $\{\wedge,\vee,\neg\}$ to Krichevskii.
- **Consequence for N24 claim 2 and N25 (a).** Scout's reading: the bound holds in print
  for De Morgan formulas (NRW), so claim 2 is not restricted to $L_m$ for want of a
  source. It is sourced only through NRW's attribution of Lemma 3.1 to an unread
  original.
- **The exact value for $n$ not a power of two.** Not found in print for formula size.
  Found for the covering number: $h(n,2)=n\lfloor\log n\rfloor+2(n-2^{\lfloor\log
  n\rfloor})$ (Bollobás, Scott 2007, as cited by Churchill, Nagle; not read in the
  original). Scout's remark, to be checked by a builder: Wegener's Lemma 1.1 reduces
  $L_m(T_2^n)$ to single-level formulas, whose leaf count is a covering weight of this
  kind; whether $L_m(T_2^n)=h(n,2)$ exactly, and whether the same holds for $L$, is not
  stated in any source read. Proposed as a follow-up.
- **The depth consequence.** N24 claim 2 passes from $L(T)\ge n\log n$ to
  $a(1)\ge\lceil\log L(T)\rceil$. In print: LLS p. 3, "It is clear that
  $L(f)\le2^{d(f)}$" (text layer only, where the exponent is flattened; my reading of
  the exponent).

## 2. Khrapchenko's bound in the degree form (N25 (b))

- **Wegener 1987, §8.8** (pp. 258 to 260; page images). Model (p. 259): the basis
  $U=B_2\setminus\{\oplus,\equiv\}$; leaves labelled by literals; by De Morgan's rules all
  inner nodes are $\wedge$ or $\vee$. $L_U$ counts leaves ($L_U(x_i)=1$, Lemma 8.1).
  **Definition 8.2** (p. 260): $H(A,B)$ is the set of neighbours $(a,b)\in A\times B$
  (Hamming distance 1); $K_{AB}=|H(A,B)|^2|A|^{-1}|B|^{-1}$; $K(f)=\max\{K_{AB}:
  A\subseteq f^{-1}(1),B\subseteq f^{-1}(0)\}$. **Theorem 8.1** (p. 260):
  $L_U(f)\ge K(f)$ for all Boolean $f$. Wegener presents a proof due to Paterson, not
  Khrapchenko's.
- **Laplante, Lee, Szegedy, arXiv v2, Theorem 27** (p. 9; page image). For
  $S\subseteq\{0,1\}^n$, $f\colon S\to\{0,1\}$, $A\subseteq f^{-1}(0)$,
  $B\subseteq f^{-1}(1)$, $C=\{(x,y)\in A\times B: d_H(x,y)=1\}$:
  $L(f)\ge\mathrm{sumPI}(f)^2\ge|C|^2/(|A||B|)$. Formulas: De Morgan, leaves are literals,
  size in leaves (p. 3, text layer). Partial functions allowed. The text before it says:
  "The bound given is the product of the average degree of the right and left hand
  sides."
- **The degree form** (every $a\in A$ has at least $d_A$ neighbours in $B$, every
  $b\in B$ at least $d_B$ in $A$; then $L(f)\ge d_Ad_B$): not found stated as such in the
  sources read. Nearest in print: the average-degree reading of LLS above, and the use in
  LLS, proof of Lemma 35 (p. 12): for $\mathrm{MAJ}_3$, "every vertex has degree 2. Thus
  Khrapchenko's method gives a bound of 4 for the base function." Scout's remark: the
  degree form follows from the printed form in one line, because $|C|\ge d_A|A|$ and
  $|C|\ge d_B|B|$; this is my inference, not a printed statement.
- Khrapchenko's original (doi:10.1007/BF01747074) was not opened.

## 3. The two-level examples in Karchmer, Raz, Wigderson 1995

Read on the page image of the owner's copy of the printed journal text, p. 196 (journal
pagination; p. 6 of the article). Context: Section 4, after Open Question 4.1 ("What is
the relation between $C(R_{f\circ g})$ and $C(R_f)+C(R_g)$?"). Here $R_f$ is the
Karchmer–Wigderson relation of $f$ with $x\in f^{-1}(1)$, $y\in f^{-1}(0)$ and answer
$i$ with $x_i\ne y_i$ (not the monotone one), and $C$ is deterministic communication
complexity (sheet K-02, §1.3); so the statements concern De Morgan depth $d(f)=C(R_f)$.

- Sipser, the source's words: "As pointed out by Sipser [20], we can have strict
  inequality if we let $f=g=x_1\oplus x_2\oplus x_3$." No value of the gap, no proof.
- Pudlák, the source's words: "Pudlák [17] gave an example with an additive gap that
  tends to infinity. He shows that taking $f=g=T_2^n$ (where $T_2^n$ is the threshold 2
  function) gives $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$. We know of no example
  that achieves a bigger gap."
- What is claimed: an upper bound on $C(R_{T\circ T})$, with gap $\log\log n$ (no
  "about", no $O(\cdot)$ in the printed inequality). No proof and no protocol in the
  paper. No range of $n$ and no rounding stated. Not stated in the source whether $n$ is
  a power of two. Model: general (non-monotone) KW relation. Reference [17] is a personal
  communication of 1992 (sheet K-10, p. 204 of the print).
- Scout's remark: N24 claim 4 says "below $2a(1)$ by about $\log\log n$". The print says
  "$\le C(R_f)+C(R_g)-\log\log n$" with no "about", and in the non-monotone model; N27
  with $k=2$ is a monotone statement. The two are compatible but not the same claim.

## 4. N27 and N29 in print?

### 4.1 The searches

Web queries (13 Dec 2026; a general web search engine; "ext." marks the extended mode):

- Q1: `Karchmer-Wigderson game threshold-2 function composition depth "log log n" Pudlák protocol iterated`
- Q2: `"recursive threshold" OR "iterated threshold" OR "composed threshold" "threshold-2" formula size depth lower bound monotone tree`
- Q3: `"separating system" OR "perfect hashing" Karchmer-Wigderson game threshold function composition formula depth "log n + O(1)" per level`
- Q4: `"Krichevskii" OR "Hansel" lower bound iterated composition threshold-2 "T_2^n" Karchmer-Wigderson monotone depth "witness tree"`
- Q5 (ext.): `monotone formula depth composition of threshold functions "k log n" "log log n" Karchmer-Wigderson protocol hash colouring announced once iterated threshold tree`
- Q6: `communication protocol randomness known to one player "Karchmer-Wigderson" derandomization union bound over inputs "log log" additive cost relation`
- Q7: `communication complexity protocol "random string" "good for" Alice's input only, family of strings covering all inputs, index costs "log log" "number of inputs" deterministic simulation`
- Q8: `Krichevskii theorem formula size threshold 2 "n log n" De Morgan formula graph entropy proof`
- Q9: `exact formula size threshold-2 function "n \lfloor \log n \rfloor" OR "n⌊log n⌋" "2(n-2" Krichevskii Hansel bipartite covering`

Local full-text search (text layers) for "Pudl", for "threshold 2", "threshold-2", "T_2",
"Th_2", "TH2", "threshold two", and for "Krichev", "Hansel", in 14 composition papers
held in `sources/pdf/`: Dinur, Meir (ECCC TR16-035 rev. 2); Gavinsky, Meir, Weinstein,
Wigderson (ECCC TR13-190 rev. 11); de Rezende and others (journal, NSF PAR); Meir (ECCC
TR23-078 rev. 5); Mihajlin, Smal (ECCC TR20-116 rev. 2); Koroth, Meir (LIPIcs); Filmus,
Meir, Tal (ToC); Edmonds, Impagliazzo, Rudich, Sgall (York copy); Chukhin, Kulikov,
Mihajlin (arXiv 2410.10189v3); Ignatiev, Mihajlin, Smal (ECCC TR22-016 rev. 1); Meir
(ECCC TR19-120 rev. 2); Gál, Tal, Trejo Nuñez (LIPIcs); Håstad 1998 (KTH copy); Wigderson,
*Mathematics and Computation* (2019 online copy). Hits for "Pudl": reference lists only
(other papers of Pudlák), and one personal communication in Gál, Tal, Trejo Nuñez on
monotone functions, not on threshold 2. No hit for threshold 2, Krichevskii or Hansel.
The same search in the text layer of Chukhin and others 2026 (§5): no hit.

### 4.2 N27: the $k$-level protocol and the $\log\log n$ term paid once

**Verdict.** No source found after a search under Q1 to Q5 and the local search above,
for: a protocol or formula for $(T_2^n)^{\diamond k}$ of depth
$k\log n+O(k)+\log\log n$; any bound on $D$ or $D_m$ of $(T_2^n)^{\diamond k}$ for
$k\ge3$; any statement that the $\log\log n$ term of threshold 2 is paid once under
iteration.

Nearest sources, and how each differs:

- **Karchmer, Raz, Wigderson 1995, p. 196** (§3 above). Two levels only; the general
  (non-monotone) relation; an upper bound with gap $\log\log n$ reported from a personal
  communication, without proof. N27 is monotone, for all $k$, with a proof.
- **Feder, Kushilevitz, Naor, Nisan, author copy dated 7 Sep 1995, §3, pp. 4 to 6** (pp. 4
  and 5 on page images; p. 6 in the text layer). The function (p. 4): $t\ge2$ a parameter;
  $P_1$ holds $S\subseteq M=\{0,1,\dots,m-1\}$ with $|S|=t$ ($n=t\log m$ bits), $P_2$
  holds $x\in S$; output the rank of $x$ in $S$; if $x\notin S$ any output in
  $\{0,\dots,t-1\}$ is allowed. The source's words: "Orlitsky [16] showed that the
  communication complexity of this function is $C(f)=\Theta(\log t+\log\log m)$." The
  single-instance protocol (credited to Orlitsky):
  $P_1$ names a hash function $h\in H$ (the family of Fredman, Komlós, Szemerédi,
  $h(x)=(ax\bmod p)\bmod2t^2$, $p\simeq t^2\log m$) that is one-to-one on $S$, at a cost of
  $O(\log t+\log\log m)$ bits; $P_2$ sends $h(x)$. **Lemma 1** (p. 5): for every $S$ of
  size $t$, at least $\frac12$ of the functions in $H$ are good for $S$. **Claim 1**
  (p. 5): for any $\ell$ sets $S_1,\dots,S_\ell$ there are $\log\ell+1$ functions
  $h_1,\dots$ in $H$ such that $h_j$ is good for at least $\frac12$ of the $S_i$ for which
  $h_1,\dots,h_{j-1}$ are all bad (proof by averaging, greedy). **Claim 2** (p. 6, text
  layer): $\ell$ instances cost $O(\ell\log t+\log\ell\,(\log t+\log\log m))$ bits.
  **Theorem 1** (p. 6, text layer): a partial function with $C(f)=\Theta(\log n)$ and
  amortized complexity $O(1)$. How it differs from N27: a direct sum of independent
  instances, not a composition; the good hash function depends on one player's input
  only, as in N27 and N29, but the instances are not nested; bounds in $O(\cdot)$ only;
  deterministic. Scout's reading: this is the nearest printed case of "a naming cost of
  order $\log\log$ that is shared among many instances". Scout's reading, unchecked, for
  K-12 and K-13: for $t=2$ this function looks like the monotone KW game of $T_2^m$ with
  the output reduced to one bit (Alice's pair $S$; Bob's 1, if any, at $x$; when
  $x\in S$, knowing the rank of $x$ is knowing which element of $S$ to output). If that
  reading holds, Orlitsky's $\Theta(\log\log m)$ for $t=2$ is the one-instance cost of
  the $\lceil\log b\rceil$ part of N24 claim 1, and FKNN Theorem 1 says that this part is
  amortized away in a direct sum. Not a statement about composition.
- **Wegener 1987, p. 239** (page image): Khasin's non-constructive bound
  $L_m(T_k^n)=O(n\log n)$ by a mean count over $O(\log n)$ random permutations, and
  Friedman's constructive $O(n\log n)$ for constant $k$. One level, size; not iterated.
- **Laplante, Lee, Szegedy, Proposition 37** (p. 12): $L(f)\le s\Rightarrow L(f^d)\le
  s^d$. Level by level, in size; no saving.

### 4.3 N29: Lemma 29.1 and Corollary 29.2

**Verdict.** No source found after a search under Q6, Q7 and the reading of FKNN §3, of
NRW pp. 91 to 96, and of Chukhin and others §1 and §3, for: the definition of a protocol
with one-sided coins as in N29; the bound $D(R)\le D^1(R)+\log\ln|X|+2$; the ceiling of
Corollary 29.2 for $h^{\diamond k}$. Searched also under the names "advice", "private
coins of one player", "one-sided randomness", "derandomization by a union bound over one
player's inputs" (in Q6, Q7 and in the reading).

Nearest sources, and how each differs:

- **FKNN, Claim 1** (p. 5, page image). A covering of $\ell$ given inputs of one player
  by $\log\ell+1$ hash functions, each good with probability at least $\frac12$, by
  averaging. Scout's reading: the same counting as Lemma 29.1 with $p=\frac12$, applied
  to $\ell$ given inputs rather than to all of $X$, and in the direct-sum setting. Not
  stated for general relations, and no statement of the form of Lemma 29.1.
- **Chukhin and others 2026, Lemma 3.7** (text layer; attributed to Valiant 1984). A
  distribution over depth-$d$ formulas, correct with probability $\ge\frac12+\varepsilon$
  at every point of $Z$, gives one formula of depth
  $d+O(\log(1/\varepsilon)+\log\log|Z|)$. A union bound over all of $Z$ with two-sided
  correctness and majority amplification, not a selection by one player. The additive
  term $\log\log|Z|$ has the same shape as $\log\ln|X|$ in Lemma 29.1 (scout's remark).
- **Newman 1991** (doi:10.1016/0020-0190(91)90157-D). Not opened (§10). By search
  extracts only (not read): public coins can be replaced by private coins at an additive
  cost $O(\log n+\log(1/\delta))$. That is a union bound over input pairs with two-sided
  error, not over one player's inputs with zero error.
- **Karchmer, Kushilevitz, Nisan 1995** (doi:10.1137/S0895480192238482). Not opened: no
  open copy on an author page or repository was found (§10).
- **N29 Remark (shared coins).** By a search extract only, not read: Jowhari, Săglam,
  Tardos 2011 give a randomized three-round protocol with $O(\log n)$ bits for every KW
  relation (reported in the extract of an ECCC report found under Q6). Not sourced.

## 5. Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv 2611.36230v1)

Conventions (p. 2, page image). $\mathrm{CC}$ is deterministic communication complexity.
For a partial $f\colon\{0,1\}^n\to\{0,1,*\}$, $D(f)$ and $L(f)$ are the least depth and
the least leaf count of a fan-in-two De Morgan formula for $f$; $D(f)=\mathrm{CC}(KW_f)$
[KW90]. $\mathrm{KW}_f$ gives Alice $f^{-1}(0)$, Bob $f^{-1}(1)$ (§3.1, text layer).
$\mathrm{choose}^k_F$: Alice gets pairwise distinct $x_1,\dots,x_k\in A$, Bob pairwise
distinct $y_1,\dots,y_k\in B$; output $i\in[k]$ and $F(x_i,y_i)$. For a total relation
$\mathcal R\subseteq A\times B\times O$, $\mathrm{choose}^k_{\mathcal R}$ asks for
$(i,o)$ with $(x_i,y_i,o)\in\mathcal R$. $\mathrm{agree}^k_f$: $k$ distinct inputs
promised to lie all in $f^{-1}(0)$ or all in $f^{-1}(1)$; output the common value
(Definition 3.3). Remark 3.5: $D(\mathrm{agree}^k_f)=\mathrm{CC}(\mathrm{choose}^k_{KW_f})$.

Main statements (§1, printed pp. 2 to 5, page images):

- **Theorem 1.1** (p. 2). For every total $F\colon A\times B\to\{0,1\}$ with
  $|A|,|B|\le2^n$ and every $1\le k\le\min\{|A|,|B|\}$:
  $\mathrm{CC}(F)\le\mathrm{CC}(\mathrm{choose}^k_F)+O(\log k+\log n)$.
- **Theorem 1.2** (p. 2). Let $\mathcal R\subseteq A\times B\times O$ be total, with
  $1\le|A|,|B|\le2^n$. For every $1\le k\le\min\{|A|,|B|\}$:
  $\mathrm{CC}(\mathcal R)\le\max\{\mathrm{CC}(\mathrm{choose}^k_{\mathcal R}),
  \lceil\log_2|O|\rceil\}+O(\log k+\log n)$.
- **Corollary 1.3** (p. 3). For every $k\ge1$ and every partial $f$ with
  $|f^{-1}(0)|,|f^{-1}(1)|\ge k$: $D(f)\le D(\mathrm{agree}^k_f)+O(\log k+\log n)$.
- **Corollary 1.4** (p. 3). For $F,k$ as in Theorem 1.1 and $f,k$ as in Corollary 1.3:
  $\mathrm{CC}(\mathrm{choose}^k_F)\ge\Omega(\mathrm{CC}(F))-O(\log n)$ and
  $D(\mathrm{agree}^k_f)\ge\Omega(D(f))-O(\log n)$.
- **Theorem 1.5** (p. 3). For every partial $f$ with $|f^{-1}(0)|,|f^{-1}(1)|\ge2$:
  $D(f)\le D(\mathrm{agree}^2_f)+\lceil\log_2n\rceil+1$ and
  $L(f)\le2n\cdot L(\mathrm{agree}^2_f)$. The text adds that both losses are attained up
  to constants, by $f_n(x)=\neg x_1\wedge(x_2\vee\dots\vee x_n)$, $n\ge3$.
- **Theorem 1.6** (p. 4). With probability $1-o(1)$ as $n\to\infty$, a uniformly random
  $g\colon\{0,1\}^n\to\{0,1\}$ satisfies, for all $m\le n^2$:
  $\mathrm{CC}(U_m\diamond KW_g)\ge m+n-O(\log n)\ge m+D(g)-O(\log n)$.
- **Theorem 1.7** (p. 5). For every nonconstant $g$ there is a nonempty
  $S\subseteq\{0,1\}^n$ such that for every $m\ge2$ and every $\mathcal X\subseteq S^m$ of
  relative density at least $(1+2^{1-m})/3$:
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge D(g)-O(\log n)$.
  The text says the $O(\log n)$ loss is tight up to a constant factor (§6.5, not read).
- **Theorem 1.8** (p. 5). For every sufficiently large even $m$ there is a balanced $g_m$
  on $n=2^{\Theta(m)}$ bits such that for every nonempty core
  $\mathcal X_0\subseteq\{0,1\}^{m\times n}$ and every integer $0\le\sigma\le m-1$, some
  $\mathcal X\subseteq\mathcal X_0$ with $|\mathcal X|\ge2^{-m+\sigma}|\mathcal X_0|$ has
  $\mathrm{CC}((U_m\diamond KW_{g_m})|_{\mathcal X\times\mathcal X})\le
  D(g_m)-m/2+\sigma+O(\log m)$. The text says this refutes the uniform formulation of
  [DM16, Conjecture 9.4].
- **Lemma 3.7** (§3.3, text layer; attributed to Valiant 1984). $Z$ finite,
  $f\colon Z\to\{0,1\}$, $\mathcal F$ a set of functions on $Z$, $0<\varepsilon\le1/2$.
  If a distribution over formulas of depth at most $d$ with AND and OR gates and leaves
  from $\mathcal F$ is correct with probability at least $1/2+\varepsilon$ at every
  $z\in Z$, then some formula of depth $d+O(\log(1/\varepsilon)+\log\log|Z|)$ with
  leaves from $\mathcal F$ is correct on all of $Z$.
- **Open problems** (§7, text layer): Question 7.1 (direct sum $\mathrm{CC}(F^k)\ge
  c\,k\,\mathrm{CC}(F)$), Question 7.2 (exponentially many instances; Conjectures 9.7 and
  9.6 of [DM16]), Question 7.3 (a corrected dense-core conjecture).

**Row for the composition table** (format of K-03b; "outer" first):

| Row | Outer | Inner | Model | Bound | Range | Source; read depth |
| --- | --- | --- | --- | --- | --- | --- |
| CKMS-1 | $U_m$ | $KW_g$, $g$ uniformly random on $n$ bits | deterministic communication (De Morgan depth through KW) | $\mathrm{CC}(U_m\diamond KW_g)\ge m+n-O(\log n)\ge m+D(g)-O(\log n)$ with probability $1-o(1)$ | all $m\le n^2$; $n\to\infty$ | Theorem 1.6, p. 4; statement read on the page image; proof (§6) not read |
| CKMS-2 | $U_m$ restricted to a core | $KW_g$, every nonconstant $g$ | the same | $\mathrm{CC}((U_m\diamond KW_g)\lvert_{\mathcal X\times\mathcal X})\ge D(g)-O(\log n)$ for every $\mathcal X\subseteq S^m$ of relative density $\ge(1+2^{1-m})/3$ | every $m\ge2$ | Theorem 1.7, p. 5; statement only |
| CKMS-3 | the same | a constructed balanced $g_m$, $n=2^{\Theta(m)}$ | the same | upper bound $D(g_m)-m/2+\sigma+O(\log m)$ on some subset of relative density $2^{-m+\sigma}$ of every core | $m$ large and even, $0\le\sigma\le m-1$ | Theorem 1.8, p. 5; statement only |
| CKMS-5 | $U_m$ | $KW_g$, $g$ uniformly random on $n$ bits | the same | for fixed $0<\varepsilon<1/3$, with probability $1-o(1)$: $\mathrm{CC}(U_m\diamond KW_g)\ge m+(1-3\varepsilon)n-O(\log\log n)$ | simultaneously for every $1\le m\le2^{\varepsilon n}$ | Corollary 6.8, printed p. 20; statement read on the page image; proof read (it applies Lemmas 6.5 and 6.7) |
| CKMS-4 | 1-out-of-$k$ (not a composition) | any total relation | deterministic communication; De Morgan depth for $\mathrm{agree}^k_f$ | loss at most $O(\log k+\log n)$ against one instance | $1\le k\le\min(|A|,|B|)$, $|A|,|B|\le2^n$ | Theorems 1.1, 1.2, Corollary 1.3, p. 2 to 3; statements only |

Further statements of §6, read on page images (printed pp. 19, 20):

- **Lemma 6.5** (p. 19). Let $n\ge4$ and $1\le M\le\sqrt{2^n}/2$. With probability at
  least $1-M2^{-\Omega(2^n/M^4)}$ a uniformly random $g$ satisfies
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge n-3\log_2m-O(\log\log n)$
  simultaneously for every $1\le m\le M$ and every $\mathcal X\subseteq\{0,1\}^{m\times n}$
  of relative density at least $2^{1-m}$.
- **Theorem 6.6** (p. 19). With probability $1-o(1)$, a uniformly random $g$ satisfies,
  for every $1\le m\le n^2$ and every $\mathcal X$ of relative density at least
  $2^{1-m}$: $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge n-O(\log n)$.
- **Lemma 6.7** (p. 19). For nonconstant $g$, $m\ge1$, $d>0$: if every
  $\mathcal X\subseteq\{0,1\}^{m\times n}$ of density at least $2^{1-m}$ has
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge d$, then
  $\mathrm{CC}(U_m\diamond KW_g)\ge m-1+d$.
- After Theorem 1.6 (p. 20), the source's words: "The bound of Theorem 1.6 is tight up to
  the logarithmic term, since for every $g$ there is a natural protocol solving
  $U_m\diamond\mathrm{KW}_g$ using $m+\lceil\log_2(m+1)\rceil+\mathrm D(g)$ bits."
- **Lemma 6.9** (p. 20). For every integer $r\ge2$ there is a balanced total $g$ on
  $n=2^r+2r+1$ bits with $D(g)\ge3r-O(\log r)$; and for every integer $q\ge1$ there is a
  distribution over formulas $h$ of depth $2r+O(\log r+\log q)$ with
  $\Pr_h[h(x)\ne g(x)]\le2^{-q}$ for every $x$. Scout's remark: a printed case in which
  randomized formulas (two-sided, shared coins in the formula sense) are shallower than
  every deterministic formula by about $r\approx\log n$; compare the remark on shared
  coins in N29. Not a statement about one-sided coins.

Scout's remark: none of the main statements concerns $T_2^n$, threshold functions or
self-composition $h^{\diamond k}$. The text layer has no occurrence of "threshold" in
that sense (the one hit, p. 18 printed, is "the trivial threshold" of a density), nor of
"Pudlák".

## 6. The recursive majority of three

| Statement | Model | Source, place | Read |
| --- | --- | --- | --- |
| $L^\varepsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\varepsilon)4^h$; $Q_\varepsilon\ge(1-2\sqrt{\varepsilon(1-\varepsilon)})2^h$ | De Morgan formulas, leaves are literals, size in leaves; $L^\varepsilon$ is the size of probabilistic formulas with error $\varepsilon$ (§4.3, not read); $\varepsilon=0$ gives $L$ | LLS arXiv v2, Theorem 36, p. 12 | page image |
| $\mathrm{sumPI}(\mathrm{R\text{-}MAJ}_3^h)=\mathrm{maxPI}(\mathrm{R\text{-}MAJ}_3^h)=2^h$ | adversary measure | LLS, Lemma 35, p. 12; the proof uses Khrapchenko's degree count for $\mathrm{MAJ}_3$ and Lemma 16 | page image |
| $\mathrm{sumPI}(f^d)\ge\mathrm{sumPI}(f)^d$ (Lemma 16, attributed to Ambainis); $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$ (Corollary 17) | adversary measure, any Boolean $f$ | LLS, p. 6 | page image |
| If $L(f)\le s$ then $L(f^d)\le s^d$ (Proposition 37); $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$ (Proposition 38), from the formula $(x_1\wedge x_2)\vee((x_1\vee x_2)\wedge x_3)$ with 5 leaves | De Morgan (the formula is monotone) | LLS, p. 12 | page image |
| $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$ | both | Ueno, Theorem 3.1 | text layer only |
| $L_m(\mathrm{BRecMAJ}_3^2)\ge20$ | monotone only | Ueno, Theorem 6.1, pp. 692 to 694 | text layer only |
| $L_m(\mathrm{BRecMAJ}_3^h)\ge4^h+\frac{13}{36}\left(\frac83\right)^h$ for $h\ge2$ | monotone only | Ueno, Theorem 6.2, p. 694 | page image |
| $L_m(\mathrm{BRecMAJ}_3^h)\le5^h$, "as noted in [15]"; $4^h\le L(\mathrm{BRecMAJ}_3^h)$ from the adversary bound | as stated | Ueno, p. 687 | page image |
| The source's words after Theorem 6.1: "we need a much more complicated argument to look at the non-monotone case, which we do not investigate in this paper" | | Ueno, p. 694 | page image |
| $L(\mathrm{URecMAJ}_3^h)=L_m(\mathrm{URecMAJ}_3^h)=4h+1$ (unbalanced recursion) | both | Ueno, Theorem 5.1 | text layer only |

Scout's remarks. (1) Depth bounds for the $k$-fold composition (the "depth between $2k$
and $3k$" of N33 row 6) are not stated in either source read; they are not checked here.
(2) The journal versions (LLS 2006, Ueno 2012) were not opened; whether their numbering
or constants differ is not determined.

## 7. One row per claim of N24 to N30

"No source found (Qi)" means: no source found after a search under the queries Qi of
§4.1, the local full-text search of §4.1, and the reading of the sources of §0 at the
depth given there. "Nearest" names the closest printed statement; how it differs is in
the cited section. Model: M = monotone, DM = De Morgan (negated leaves).

| Seed, claim | In print? | Source, place, statement, model | Read depth |
| --- | --- | --- | --- |
| N24 definitions; $a(j+k)\le a(j)+a(k)$ | the general inequality: yes | KRW p. 196: "Clearly, $C(R_{f\circ g})\le C(R_f)+C(R_g)$"; DM (general KW relation) | page image |
| N24.1 one level, $a_m(1)\le b+\lceil\log b\rceil$, protocol $P_1$ | not as a depth bound or a protocol: no source found (Q1, Q3, Q8). Nearest: the covering of $K_n$ by $\lceil\log_2n\rceil$ bipartite cliques by binary digits (Churchill, Nagle p. 1, credited to Rényi), and $L_m(T_2^n)\le n\log n$ for $n=2^k$ (Wegener Thm 1.1, p. 235, M) | | text layer; page image |
| N24.2 $L(T)\ge n\log n$ | yes | DM: NRW Corollary 3.1, p. 96, all $n$, via Krichevskii's Lemma 3.1 (stated, not proved in NRW). M: Wegener Theorem 1.2, p. 237, all $n$, with proof | page images |
| N24.2 $a(1)=a_m(1)=b+\lceil\log b\rceil$ | no source found (Q1, Q8) | | |
| N24.3 level by level, $a_m(k)\le k(b+\lceil\log b\rceil)$ | the general subadditivity only (row 1) | | |
| N24.4 the two-level example | yes, with qualifications | KRW p. 196, Pudlák: $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$ for $f=g=T_2^n$; DM; no proof; no range of $n$; personal communication 1992 (§3) | page image |
| N24.4 $a_m(2)\le2b+\lceil\log b\rceil+13$ | no source found (Q1 to Q5) | | |
| N25 (a) $L(T^{\diamond k})\ge n\,L(T^{\diamond(k-1)})$ | no source found (Q2, Q4; not searched further) | | |
| N25 (a) $a(k)\ge kb+\lceil\log b\rceil$ | no source found (Q2, Q4) | | |
| N25 (b) Khrapchenko in degree form | not in that form | printed form $L(f)\ge|C|^2/(|A||B|)$: Wegener Thm 8.1, p. 260 (basis $U$, DM); LLS Thm 27, p. 9 (DM, partial $f$). The degree form is a one-line consequence (scout's remark, §2) | page images |
| N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ | for $n=3$ only: yes; general $n$: no source found (Q2, Q4) | $n=3$: LLS Thm 36, p. 12: $L^\varepsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\varepsilon)4^h$, and $4=2(3-1)$; DM. Scout's remark: LLS Thm 27 (with $A$ the inputs of weight 1 and $B$ those of weight 2, $|C|^2/(|A||B|)=2(n-1)$), Lemma 16 ($\mathrm{sumPI}(f^d)\ge\mathrm{sumPI}(f)^d$) and Thm 24 ($\mathrm{sumPI}^2\le L$, text layer) look sufficient for general $n$; my combination, not checked | page images; Thm 24 text layer |
| N25 open question | no source found (Q2, Q4) | | |
| N26.1 count of witness trees | not searched (elementary) | | |
| N26.2 Lemma 26.1 | no source found (Q3, Q5) | nearest: FKNN Lemma 1 (a fixed $S$: half of $H$ is good), p. 5 | page image |
| N26.3 Lemma 26.2 (a covering family of systems) | no source found (Q3, Q5, Q6, Q7) | nearest: FKNN Claim 1, p. 5 (greedy covering of $\ell$ inputs by $\log\ell+1$ functions); Khasin's random permutations (Wegener p. 239) | page images |
| N26.4 linear colourings | no source found (Q3) | nearest: the coordinate colourings of the separating system (Churchill, Nagle p. 1); the FKS family $(ax\bmod p)\bmod k^2$ (NRW Lemma 2.1, p. 93; FKNN p. 5) | text layer; page images |
| N27 Theorem 27 and protocol | no source found (Q1 to Q5) | nearest: §4.2 | |
| N27 remark 1 (size) | no source found (Q2) | | |
| N27 remarks 2, 3 | not searched (internal constants) | | |
| N28.1, N28.2 ($\varepsilon(n)$ bounded) | no source found (Q1 to Q5) | | |
| N28.3 ($\lceil\log\log n\rceil$ paid once) | for composition: no source found (Q1 to Q5). For a direct sum: the nearest printed case is FKNN §3 (§4.2) | FKNN Claim 2, Thm 1, p. 6; deterministic | text layer |
| N28.4 to N28.6 | no source found (Q1 to Q5) | | |
| N29 definition, Lemma 29.1, Corollary 29.2 | no source found (Q6, Q7) | nearest: FKNN Claim 1; Chukhin and others Lemma 3.7 (Valiant 1984); Newman 1991 by search extract only (§4.3) | page image; text layer |
| N29 Reading | no source found | | |
| N29 Remark (shared coins) | search extract only; not sourced | Jowhari, Săglam, Tardos 2011, as reported in a search extract (§4.3) | not read |
| N30 claim | no source found (Q2, Q3, Q5) | | |
| N30 test case, threshold $t$ | one level only | the partition idea for $T_k^n$: $f_\pi=\bigwedge_{j\le k}\bigvee_{i\in A(j)}x_{\pi(i)}$ and Khasin's $O(\log n)$ random permutations, $L_m(T_k^n)=O(n\log n)$ (Wegener p. 239, M); Friedman's constructive $O(n\log n)$ for constant $k$ (same page; dependence on $k$ not stated there). Perfect hashing gives threshold circuits for $k\le(\log n)^r$ (NRW Thm 2.2, p. 94, circuits, not formulas) | page images |
| N30 "one-level bounds in print (Friedman 1986; Boppana 1985; Radhakrishnan 1997)" | not read | by search extracts only: Boppana, monotone formulas of size $O(k^{4.3}n\log n)$ for $T_k^n$; Radhakrishnan, every monotone formula for $T_k^n$, $2\le k\le n/2$, has size at least $\lfloor k/2\rfloor\,n\log(n/(k-1))$; Khrapchenko, $k(n-k+1)$. Not sourced | search extracts |
| N30 general case | no source found | | |

## 8. Seed check

The mathematical claims of N24 to N30 have their verdict per row in §7. Here: every
sentence of N24 to N30, and of N31 items 5 and 6 and N33 rows 5 and 6 (named by items 5
and 6 of the dispatch), that says something about print or about a source.

| Seed sentence | Verdict | Where |
| --- | --- | --- |
| N24 status: claim 2 "rests on a bound stated from memory (Krichevskii 1964; not read)" | corrected: the bound is in print for De Morgan formulas, NRW Corollary 3.1 (p. 96), attributed to Krichevskii, proof via Krichevskii's Lemma 3.1 stated without proof; monotone: Wegener Theorem 1.2 (p. 237). The original is still not read | §1 |
| N24.2 "$L(T)\ge n\log n$" | confirmed, for $L$ (DM) and for $L_m$ | NRW Cor. 3.1, p. 96; Wegener Thm 1.2, p. 237 |
| N24.2 "The bound on $L$ is Krichevskii's" | confirmed as an attribution in print: NRW p. 92, p. 96; Wegener p. 236 assigns the basis $\{\wedge,\vee,\neg\}$ to Krichevskii and the monotone case to Hansel | §1 |
| N24.2 "If monotone only, claim 2 and N25 (a) hold for $L_m$ and $a_m$ only" | the condition fails in print: the bound is printed for DM formulas (NRW). The restriction is not needed for want of a source | §1.4 |
| N24.4 "Karchmer, Raz and Wigderson 1995 give $T\diamond T$ as an example, credited to Pudlák" | confirmed | KRW p. 196 (journal), p. 6 of the article |
| N24.4 "in which the cost is below $2a(1)$ by about $\log\log n$" | corrected: the print states $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$, for the non-monotone relation, with no "about", no proof, no range of $n$ | §3 |
| N25 status: "(a) uses Krichevskii's bound, (b) uses Khrapchenko's bound; both from memory" | corrected: both bounds are in print in sources read here (NRW, Wegener for (a); Wegener Thm 8.1 and LLS Thm 27 for (b)); the originals are not read | §1, §2 |
| N25 (b) "Khrapchenko's bound in degree form: ... then $L(f)\ge d_Ad_B$" | not found in that form; the printed form is $|C|^2/(|A||B|)$ | Wegener p. 260; LLS p. 9 |
| N27 status: "In print: two queries, nothing found" | not found after a wider search (Q1 to Q5 and the local search) | §4.2 |
| N29 status: "First places to look: Newman 1991; Feder, Kushilevitz, Naor, Nisan 1995 (both memory)" | FKNN's Section 3 read: no Lemma 29.1 there; the nearest printed case is its Claim 1 (p. 5). Newman 1991 not opened | §4.3 |
| N30: "The one-level bounds in print (Friedman 1986; Boppana 1985; Radhakrishnan 1997: memory) suggest $O(\log t)$ in place of $O(t)$" | not found in the sources read; Wegener p. 239 gives Friedman's $O(n\log n)$ for constant $k$ with no dependence on $k$ stated; the bounds of Boppana and Radhakrishnan were seen in search extracts only | §7, last rows |
| N31.5 "size at most $5^k$" | confirmed | LLS Prop. 38, p. 12; Ueno p. 687 ($L_m\le5^h$, "as noted in [15]") |
| N31.5 "at least $4^k$ by the adversary bound, which is multiplicative under composition (Laplante, Lee, Szegedy 2006)" | confirmed in arXiv v2 (journal not opened): Thm 36 ($L^\varepsilon\ge(1-2\varepsilon)4^h$, DM), Lemma 16 and Cor. 17 ($\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$) | LLS pp. 6, 12 |
| N31.5 "a monotone lower bound slightly above $4^k$, with $20\le L_m$ for $k=2$, by a linear-programming method (Ueno 2009; journal version 2012)" | confirmed in arXiv v1 (= STACS 2009; journal not opened): Thm 6.1 $L_m(\mathrm{BRecMAJ}_3^2)\ge20$ (text layer), Thm 6.2 $L_m(\mathrm{BRecMAJ}_3^h)\ge4^h+\frac{13}{36}(\frac83)^h$, $h\ge2$; monotone only | Ueno pp. 692 to 694 |
| N31.5 "The exact base seems to be open" | not found stated in these words; Ueno p. 687 calls "seeking the true bound of the monotone formula size of $\mathrm{BRecMAJ}_3^h$" "a very interesting research question" | Ueno p. 687 |
| N31.6 CKMS "choosing one of $k$ instances to solve saves at most $O(\log k+\log n)$ bits, for communication and for formula depth" | confirmed, with hypotheses: $F$ total, $|A|,|B|\le2^n$, $1\le k\le\min(|A|,|B|)$; for depth, partial $f$ with $|f^{-1}(0)|,|f^{-1}(1)|\ge k$ | Thm 1.1, Cor. 1.3, pp. 2 to 3 |
| N31.6 "this proves conjectures of Dinur and Meir (2016)" | confirmed as the paper's claim, with a range: for $k\le2^{\mathrm{polylog}(n)}$ (p. 2, p. 3, §7: Conjectures 9.7 and 9.6 of [DM16]) | pp. 2, 3, §7 |
| N31.6 "and improves a square-root bound of Feder and others (1995)" | confirmed: p. 2, "$\mathrm{CC}(F)\le O((\mathrm{CC}(\mathrm{choose}^k_F)+\log n)^2)$ [FKNN95]" | p. 2 |
| N31.6 "and there are bounds for $U_m\diamond\mathrm{KW}_g$ that improve Wu (2023)" | confirmed: Thm 1.6, random $g$, all $m\le n^2$, probability $1-o(1)$ | p. 4 |
| N31.6 "It is not in the composition table (K-03a, K-03b)" | confirmed: a search of both sheets for "Chukhin", "2611" and "one of many" finds one line (K-03b, line 884), and it concerns another paper, arXiv 2410.10189. Rows CKMS-1 to CKMS-4 are given in §5 | |
| N33 row 5, "two levels: Karchmer, Raz, Wigderson 1995, p. 6, credited to Pudlák" | confirmed | KRW p. 196 |
| N33 row 6, "size 5" (one level) | confirmed: Ueno Thm 3.1 $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$ (text layer); the 5-leaf formula in LLS p. 12 | |
| N33 row 6, "size between $4^k$ and $5^k$" | confirmed (rows above) | |
| N33 row 6, "3" (one level, depth) and "depth between $2k$ and $3k$" | not found in the sources read | |
| N33, mixed compositions: "$m+n-O(\log n)$ by the abstract of Chukhin and others 2026" | confirmed in the full text, with hypotheses: Thm 1.6 | p. 4 |

## 9. Abstract against full text

- **Chukhin and others 2026.** The abstract says "for every Boolean function $F$ on
  $n$-bit inputs and every $k\le2^n$". Theorem 1.1 needs $F$ total,
  $|A|,|B|\le2^n$ and $1\le k\le\min\{|A|,|B|\}$. The abstract says the core bound holds
  for "any half of $S^m$"; Theorem 1.7 has relative density at least
  $(1+2^{1-m})/3$, $m\ge2$, which is at most $\frac12$ (scout's arithmetic), so the full
  text is the stronger statement. The abstract's "$m+n-O(\log n)$" holds in Theorem 1.6
  for a uniformly random $g$, with probability $1-o(1)$ as $n\to\infty$, for all
  $m\le n^2$. The abstract's "any $2^{1-m}$ fraction ... when $m\le n^2$" is Theorem 6.6,
  not read.
- **Ueno.** The abstract (text layer) speaks of "monotone formula size lower bounds of
  balanced recursive ternary majority functions"; the full text states them for $L_m$
  only and says the non-monotone case is not investigated (p. 694).
- **NRW.** The abstract claims "superlinear lower bounds on the formula size of threshold
  and other simple Boolean functions". The full text states Corollary 3.1 for DM formulas
  with a proof that uses Lemma 3.1, attributed to Krichevskii and not proved there.
- **FKNN.** The abstract's partial function with $\Theta(\log n)$ and amortized $O(1)$ is
  Theorem 1 (p. 6, text layer). The abstract's general lower bound
  $\Omega(\sqrt{C(f)}-\log n)$ (Corollary 8) was not read.
- **LLS.** The abstract was not compared in this run.

## 10. Not verified

- Krichevskii 1964 and Hansel 1964 were not opened. The De Morgan bound is sourced only
  through NRW, whose proof rests on Lemma 3.1, stated and attributed but not proved
  there. Wherever §1 and §7 say "DM", this applies.
- NRW is a scan without a text layer; pp. 93 (Theorem 2.1, Lemma 2.1), 94, 95, 96 were
  read on page images at 90 to 130 dpi; pp. 97 to 99, including the reference list, were
  not read. So the identity of NRW's [21] with Krichevskii 1964 is my inference from the
  name.
- Bollobás, Scott, Theorem (the exact $h(n,2)$): read only as cited by Churchill,
  Nagle, in the text layer, where the exponent of $2^p$ is lost.
- Churchill, Nagle: §1 in the text layer only.
- LLS: the definition of formula size (p. 3) and Theorem 24 in the text layer only; the
  journal version not opened.
- Ueno: Theorems 3.1, 5.1, 6.1 in the text layer only; the journal version not opened.
- Chukhin and others: §1 and printed pp. 19 to 20 on page images; §3 (Lemma 3.7) and §7
  in the text layer; the rest not read (§0). Their proofs are not checked. The sheet
  does not claim a full read.
- FKNN: pp. 4 and 5 on page images; p. 6 (Claim 2, Theorem 1) in the text layer; §4 to
  §6 not read. The journal version (SICOMP 1995) not opened.
- KRW: p. 196 on the page image; the reference [17] taken from sheet K-10.
- Wegener: pp. 235 to 239 and 258 to 260 on page images. Corollary 1.1's proof and §8.8
  beyond p. 260 not read.
- Search extracts, not sourced: Boppana's $O(k^{4.3}n\log n)$; Radhakrishnan's
  $\lfloor k/2\rfloor n\log(n/(k-1))$; Khrapchenko's $k(n-k+1)$ for $T_k^n$; Newman's
  $O(\log n+\log(1/\delta))$; Jowhari, Săglam, Tardos.
- Every "scout's remark" and "scout's reading" above is mine and unaudited, in
  particular: the degree form as a one-line consequence (§2); the reading of FKNN's
  function for $t=2$ as the threshold-2 game (§4.2); the combination of LLS statements
  for N25 (b) (§7); the question whether $L_m(T_2^n)=h(n,2)$ (§1.4).
- A guessed DOI for Bollobás, Scott resolved to another paper and was discarded (§0).
