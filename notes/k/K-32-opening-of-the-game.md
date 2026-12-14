# K-32. The opening of the game: prior art for N58 and N59

Scout run 1 of 14 Dec 2026 (run 334 on the board); revised in scout run 2 (run 363),
after the first audit (`ledger/2026-12-14-K-32-auditor-1.md`), with section 10 added on
the requests of round 1 of the game. Status claimed: see the hand-ins
`ledger/2026-12-14-K-32-scout-1.md` and `ledger/2026-12-14-K-32-scout-2.md`. A prior-art note with one section per item of the
dispatch, in the dispatch's order of work. No proofs. Everything marked "scout's
remark" or "scout's reading" is mine and is unaudited. The seeds N58 and N59 of
`e2/STATE.md`, the files `notes/k/game/*.md` and `WP-K2.md` are claims and designs of
an analysis session; nothing below uses them as sources. A row "no source found after a
search under: ..." is a search record. It stays open at the end.

**Notation.** As in N59. $h$ on $m$ bits; $h^{\diamond k}$ its $k$-fold composition, on
$N=m^k$ bits. $D$ is depth over $\wedge,\vee$ of fan-in 2 with negations at the leaves;
$L$ the number of leaves (De Morgan formula size). Where a source uses another
convention, the item says so. $\log$ is base 2.

## 0. Identification and versions

Registries queried on 14 Dec 2026: Crossref (`api.crossref.org/works/<doi>` and its
bibliographic search), DataCite (LIPIcs), the arXiv API, the ECCC report pages, the
Wayback Machine availability API. Title, first author and year were compared with the
citation in each case. Web query to locate an open copy of Hrubeš and others: `"On
convex complexity measures" Hrubeš Jukna Kulikov Pudlák ECCC pdf`.

| Source | Identifier; registry record | Versions found | Version read; depth |
| --- | --- | --- | --- |
| Hrubeš, Jukna, Kulikov, Pudlák, "On convex complexity measures" | doi:10.1016/j.tcs.2010.02.004. Crossref: same title; authors Hrubeš, Jukna, Kulikov, Pudlák; Theoret. Comput. Sci. 411(16-18), 1842 to 1854, March 2010; Crossref records the Elsevier open-archive user licence on the version of record from 2014-03-28. Match | (a) ECCC TR09-040, received 20 Apr 2009, published 6 May 2009; no revision listed on the ECCC page; file metadata CreationDate 2009-05-06; 18 pp. Opened, saved. (b) Author copy on Pudlák's page `www.math.cas.cz/~pudlak/measures.pdf`, "Preprint submitted to Elsevier January 8, 2010" (its p. 1); file CreationDate 2010-01-08; 19 pp. The live page and the Czech web archive copy answered 403; opened through the Wayback snapshot of 1 Apr 2011; saved. (c) Journal version, 2010: not opened (no scripted open copy found; the Wayback API has no snapshot of the ScienceDirect PDF) | (b), the author copy (a preprint). The journal version is open by the registry record (Elsevier open-archive licence on the version of record from 2014-03-28), but the publisher's site answered 403 to scripted requests in run 1 and in the audit; it was not opened, and it is on the list for the owner. Status of every statement taken from this source: **sourced (version read: the preprint)**. **Read in full** in the text layer (all sections, the open problems and the reference list; the appendix, the proof of Lemma 5.3, skimmed). On page images: pp. 3 and 7 of (b); pp. 5 and 6 of (a). |
| Bonet, Buss, "Size-depth tradeoffs for Boolean formulae", Inform. Process. Lett. 1994 | doi:10.1016/0020-0190(94)90093-0. Crossref (bibliographic search): same title; Bonet, Buss; Inform. Process. Lett. 49, 151 to 155, Feb 1994. Match. (The author page prints the volume as "11"; Crossref gives 49.) | author copy on Buss's page (`mathweb.ucsd.edu/~sbuss/ResearchWeb/fmlarestructure/paper.pdf`), dated "July 3, 2002" on its p. 1, 9 pp.; journal version not opened | author copy; Sects. 1 and 2 (Theorems 2, 4, 5 with proofs) in the text layer; no page image |
| Wegener, *The Complexity of Boolean Functions*, Wiley-Teubner 1987 | a book; no DOI or arXiv identifier; the ECCC online edition held as `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (as in sheets K-11 and K-18). PDF page = book page + 11 | one edition | Ch. 4, Sect. 4.4, pp. 96 to 98 (pp. 97, 98 on page images); Ch. 7, Sect. 7.1, pp. 218 to 220 (pp. 219, 220 on page images; p. 218 in the text layer only) |

Held copies of `sources/pdf/` read in this run at the places named in sects. 5 and 6;
identifiers resolved again on 14 Dec 2026:

| Source | Identifier; registry record | Copy read |
| --- | --- | --- |
| Meir, "Toward better depth lower bounds: a KRW-like theorem for strong composition" | arXiv 2306.00615: same title, Or Meir, v1 1 Jun 2023, latest v5 updated 12 Feb 2025; journal doi:10.1137/23M158615X (Crossref: same title, Meir, SIAM J. Comput., online 5 Sep 2025). Match | ECCC TR23-078 rev. 5 (held; K-03b records it with arXiv v5); journal not opened (K-03b: no open copy) |
| Dinur, Meir, "Toward the KRW composition conjecture: cubic formula lower bounds via communication complexity" | doi:10.1007/s00037-017-0159-x (Crossref: same title, Dinur, Meir, computational complexity, online 27 Jul 2017). Match | ECCC TR16-035 rev. 2 (held; versions in K-03a sect. 0.3) |
| Chukhin, Kulikov, Mihajlin, "Toward better depth lower bounds: strong composition of XOR and a random function" | arXiv 2410.10189: same title and authors, v1 14 Oct 2024, latest v3 29 Jan 2025. Match | arXiv v3 (held) |
| Mihajlin, Sofronova, "A better-than-$3\log n$ depth lower bound for De Morgan formulas with restrictions on top gates" | doi:10.4230/LIPIcs.CCC.2022.13 (DataCite: same title, Mihajlin, Sofronova, 2022). Match. Versions (run 2, from the ECCC record of TR22-033, fetched 14 Dec 2026): ECCC TR22-033, received 1 Mar 2022, published 6 Mar 2022; CCC 2022 (LIPIcs, names TR22-033 as "Previous Version", p. 13:1); revision 1, 4 Jan 2023 18:41 ("Important reference added; minor changes in abstract and acknowledgments"); revision 2, 4 Jan 2023 18:52, the latest; all open | run 1: LIPIcs (held), p. 13:1 (page image). Run 2: revision 2 (saved), abstract (p. 1), Theorems 2, 3 (p. 5) and Theorem 1 (p. 7), text layer; the original report and revision 1 not opened. Difference seen in both files: the LIPIcs abstract leads with the Andreev-type bound; revision 2 leads with $f(g(x)\oplus y)$ and calls the Andreev-type bound "a corollary"; the bounds are the same ($0<\alpha<\frac15$; depths $(3+\alpha-\varepsilon)\log n$ and $(1+\alpha-\varepsilon)n$) |
| Raviv, "Truth table minimization of computational models" | arXiv 1306.3766: same title, Netanel Raviv, v1 17 Jun 2013, only version. Match | arXiv v1 (downloaded in this run), sect. 3.1.3, p. 23 (page image), and the reference [Khr78] (text layer) |
| Ignatiev, Mihajlin, Smal, "Super-cubic lower bound for generalized Karchmer-Wigderson games" | ECCC TR22-016 (ECCC page: same title and authors; revision 1 of 6 Dec 2022) | rev. 1 (held), p. 1 and the term search of sect. 5 |

Not opened, for the owner: the journal version of Hrubeš and others (TCS 2010);
Razborov 1992, "On submodular complexity measures" (named by Hrubeš and others as [15];
not searched for an open copy in this run); Karchmer, Kushilevitz, Nisan 1995 (as in
K-11: not opened); Gaskov 1978, "The depth of Boolean functions", Probl. Kibernet. 34
(cited by Wegener and by Lozhkin 1983; no identifier; searched in run 2, sect. 10, no copy found); Khrapchenko 1978, "On a relation
between the complexity and the depth", Metody Diskretnogo Analiza 32, 76 to 94 (as
cited by Raviv; the constant 1.73): no identifier; the web queries of sect. 2 found no
copy. "Krapchenko (81)", named by Wegener on p. 219, does not resolve inside the book:
its reference list has only Krapchenko (70), (71), (72a), (72b) (audit, defect 21;
rechecked in run 2 by a search of the text layer of the whole ECCC edition: the entries
"Krapchenko(70)" to "Krapchenko(72b)" and no other), so it is no lead for the owner as
it stands. Not for the owner, since
open copies exist: Wu, ECCC TR23-151 (original and revision 1 are held in
`sources/pdf/`; rows Wu-1 to Wu-7 are in the audited sheet K-03b; three of them are in
sect. 5) and Hirahara, ECCC TR17-092 (named in a search display only; not opened). A set of slides "On convex complexity measures" on an IAS page
(`www.ias.edu/.../phrubes_on_convex_complexity_measures.pdf`, display only, not opened).

## 1. Item (i), N59 claim 5: the ceiling of convex measures

**Source.** Hrubeš, Jukna, Kulikov, Pudlák (HJKP), author copy of 8 Jan 2010 (version
(b) above). Places are pages of that copy unless said. Status of this section:
sourced (version read: the preprint); the journal version was not opened (sect. 0).

**Model** (Sect. 2, p. 2). Formulas "with tight negations over the de Morgan basis
$\{\wedge,\vee,\neg\}$": inputs are literals, gates $\wedge$ and $\vee$; size is the
number of input literals; $L(f)$ is the least size. This is our $L$. The paper treats
only this basis (Sect. 1).

**Definitions** (Sects. 2 and 3, pp. 2 to 5).

- An $n$-dimensional *rectangle* is $S=S^0\times S^1\subseteq\{0,1\}^n\times\{0,1\}^n$,
  non-empty, with $S^0\cap S^1=\emptyset$. $S_f=f^{-1}(0)\times f^{-1}(1)$. A rectangle
  is *monochromatic* if some $i$ and $\varepsilon$ have $x_i=\varepsilon$, $y_i=1-\varepsilon$
  on all of it (p. 3, page image).
- A *rectangle function* is a map $\mu$ from the subrectangles of a fixed ambient
  rectangle $S$ to $\mathbb R$. It is *normalized* if $\mu(M)\le1$ for every
  monochromatic $M$; *subadditive* if $\mu(R)\le\mu(R_1)+\mu(R_2)$ for every partition of
  $R$ into two rectangles. A *rectangle measure* is both (p. 3, page image).
- Prop. 2.1 (p. 4): for every $f$ and every subadditive rectangle measure $\mu$,
  $L(f)=\Gamma(S_f)\ge\mu(S_f)$, with $\Gamma$ the least number of leaves of a
  Karchmer-Wigderson protocol.
- A *fractional partition* of $R$: subrectangles $R_1,\dots,R_m$ with weights
  $r_i\in[0,1]$ and $\chi_R=\sum_ir_i\chi_{R_i}$ (p. 5, where Sect. 3 begins; run 1 had
  "p. 4").
- **(iv) Convexity** (p. 5): $\mu$ is *convex* if $\mu(R)\le\sum_ir_i\,\mu(R_i)$ for every
  rectangle $R$ and every fractional partition $R=\sum_ir_iR_i$. The source adds: "in
  results about convex measures it often suffices to assume condition (2) only for
  fractional partitions consisting of monochromatic rectangles. In particular this
  concerns Proposition 3.1 and Theorem 3.5."
- $D^*(R)$, the *fractional partition number* (KKN's "deterministic fractional cover
  number"): the least $\sum_ir_i$ over fractional partitions of $R$ into monochromatic
  rectangles (p. 5).

**Statements.**

- **Prop. 3.1** (pp. 5 to 6): $D^*$ is convex, and $\mu(R)\le D^*(R)$ for every convex
  measure $\mu$ and every rectangle $R$.
- **Thm 3.2**, credited to [7] = Karchmer, Kushilevitz, Nisan 1995 (p. 6): for every
  $n$-dimensional rectangle $S$, $D^*(S)\le4n^2$. The source: "Consequently every
  convex measure is bounded by $4n^2$."
- **Thm 3.5** (p. 7, page image): if $\mu$ is a convex rectangle measure, then for every
  $n$-dimensional rectangle $S$, $\mu(S)\le\frac98(n^2+n)$. Hypotheses: $\mu$ normalized,
  subadditive and convex; $S$ any rectangle in dimension $n$. Proof by the fractional
  partition of $S$ into the parity rectangles $P_{I,\varepsilon}\cap S$, each of weight
  $2^{-(n-1)}$ (Lemma 3.3), and the bound $\mu(P_{I,\varepsilon}\cap S)\le\frac98|I|^2$
  from a parity formula of size at most $\frac98|I|^2$ (Lemma 3.4, credited to [17, 12]).
- **Measures shown convex** in the source: the Khrapchenko measure
  $|R\cap Y|^2/|R|$, $Y$ the pairs at Hamming distance 1 (Sect. 4, Cor. 4.3, p. 10); in
  general $s(R)\varphi(w(R)/s(R))$ with $\varphi$ convex, $s$ additive and positive, and
  $w$ additive, or $w$ convex and $\varphi$ nondecreasing (Cor. 4.3); Koutsoupias'
  measure (Sect. 6); measures from matrix norms, among them the factorization norm
  $\gamma_2$ (Sect. 6.3); the spectral measure $\sigma_A$, Prop. 6.2 (p. 16), credited
  to Lee [12], Theorem 7. After Prop. 6.2 (p. 17): "The convexity of $\sigma_A(R)$
  together with Theorem 3.5 implies that $SA(f)^2\le9/8n^2$. Note, however, that in [11]
  Laplante, Lee and Szegedy proved a little more: $SA(f)^2\le n^2$." P. 16 defines $SA$
  after Barnum, Saks, Szegedy and gives $SA(f)^2$ as a maximum over $A\ne0$ of
  $\sigma_A(S_f)/\max_M\sigma_A(M)$. The identity $SA=\mathrm{sumPI}$ is **not** printed
  in the author copy (no occurrence of "sumPI" in its text layer). It is printed only in
  the earlier version, ECCC TR09-040, p. 14 (text layer): "Laplante, Lee and Szegedy [10]
  studied a parameter of boolean functions called sumPI(f) which is known to be equal to
  SA(f)", with no reference for the identity.
- **Polynomial measures** $\mu(R)=w(R)^k/|R|^{k-1}$ (Sect. 5). Thm 5.2 (p. 12): for
  $k\ge2$, $w$ subadditive, and either $w\ge0$ or $k$ an integer, and $\mu$ normalized:
  $\mu(S)\le n^2$ if $k=2$; $\mu(S)=O(n)$ if $k>2$. Sect. 5.1 (p. 11): for $1\le k<2$
  and $w$ subadditive and non-negative, polynomial measures "can give exponential lower
  bounds" (with $w=L(R)$).

**What the source says of subadditive, submodular and LP measures, with the place.**

- Subadditive measures in general are not bounded: "$L$ is a formal complexity measure,
  hence we are not losing anything by using formal complexity measures" (p. 2);
  "every rectangle measure is a polynomial measure of degree one. This shows that
  polynomial measures can in principle give exponential lower bounds" (Sect. 5, p. 11; run
  1 had "p. 10").
- Submodular measures (Sect. 6.2, p. 15): the rank measures of Razborov [14] are not
  convex (Prop. 6.1, p. 14). Then: "Still, Razborov in [15] proved that these measures
  belong to the class of so-called submodular measures, and none of them can yield
  larger than $O(n)$ lower bound." [15] = Razborov, "On submodular complexity measures",
  in *Boolean Function Complexity*, LMS Lecture Note Series 169 (1992) 76 to 83. Also
  p. 2: the rank measure "is not convex but still, as shown by Razborov in [15], cannot
  even yield super-linear lower bounds." Scout's reading: the sentence of p. 15 can be
  read as "no submodular measure" or as "none of the rank measures"; the source does
  not define submodular measures. Razborov 1992 was not opened.
- The LP bound (Sect. 4, p. 9): $D^*$ was introduced in [7] (KKN) "in order to apply the
  linear programming duality"; by duality
  $D^*(S)=\max_w\sum_{e\in S}w(e)$ over $w\colon S\to\mathbb R$ with
  $\sum_{e\in M}w(e)\le1$ for every monochromatic $M$. The source: "whenever a lower
  bound can be proved using a convex measure, it can be proved using an additive
  measure", and KKN gave a proof of Khrapchenko's $n^2$ bound by an additive measure
  with "positive and negative values". The upper bound on convex measures "is based on
  the upper bound on the fractional cover number of Karchmer, Kushilevitz, and Nisan"
  (Sect. 1, p. 2). KKN was not opened (as in K-11).
- Open problems (Sect. 7, p. 17): 7.1 (subadditive $F$ of additive $w,s$); 7.2; 7.3
  (monotone, equivalent to the KKN question whether the monotone fractional covering
  number can be super-polynomial); 7.4: "Prove a super-quadratic lower bound using formal
  complexity measures."

**Versions compared** (seen in both files). Thm 3.5: ECCC (a), p. 6 (page image):
$\mu(S)\le1.25(n^2+n)$, with "$c=9/8=1.25$" in the proof; author copy (b), p. 7 (page
image): $\mu(S)\le\frac98(n^2+n)$, "$c=9/8$". Prop. 4.1: (a) "Any linear combination";
(b) "Any non-negative linear combination". Thm 5.2 (corrected in run 2): (a) reads "Let
$\mu$ be a rectangle measure of the form" $w(R)^k/|R|^{k-1}$ with $w$ subadditive, and a
rectangle measure is normalized and subadditive by definition in (a) (Sect. 2.1); (b)
reads "Let $k\ge2$ and let $w(R)$ be a subadditive rectangle function. Suppose that
either $w(R)$ is nonegative, or $k$ is an integer. Suppose that the rectangle function
defined by ... is normalized." So (b) replaces "$\mu$ is a rectangle measure" by "$\mu$
is normalized" (it no longer assumes $\mu$ subadditive) and adds "$w$ nonnegative, or $k$
an integer"; it does not add normalization (text layers; run 1 said it did). Prop. 6.2
(added in run 2): (a) p. 15, "$SA^2(f)\le D^*(S_f)$", proved there; (b) p. 16, "For every
matrix $A$, the rectangle function $\sigma_A(R)$ is convex", credited to [12] (Lee), with
the bound on $SA$ derived after it (p. 17). Open problems (added in run 2): (a) has five,
its 7.1 on polynomial measures of degree $1\le k<2$ with additive weights, and its 7.5 is
(b)'s 7.4; (b) has four (text layers). The identity $SA=\mathrm{sumPI}$ is in (a) only
(above). The journal version: not determined.

**Seed check, N59 claim 5, sentence by sentence.**

1. "A convex formal complexity measure is at most of order $N^2$ on $N$ variables
   (Hrubeš and others 2010)." **Corrected.** Convexity is defined for rectangle
   functions, not for formal complexity measures on Boolean functions (p. 5, (iv)). The
   statement is Thm 3.5: a convex rectangle measure is at most $\frac98(N^2+N)$ on every
   $N$-dimensional rectangle (author copy p. 7; $1.25(N^2+N)$ in ECCC TR09-040, p. 6);
   also $4N^2$ through Thm 3.2 (KKN). Model: De Morgan formulas, size in leaves.
2. "So no such measure gives a rate above $2\log m$." **Not found** in the source. The
   source speaks of no composition. Scout's reading: with $N=m^k$ and Prop. 2.1, a
   convex rectangle measure gives at most $L(h^{\diamond k})\ge\frac98(m^{2k}+m^k)$, hence
   at most $\log L\le2k\log m+O(1)$; and a depth bound obtained through $D\ge\log L$ is at
   most the same. This is an application by the seed, not a printed statement. Whether
   a convex measure could bound depth directly, not through $L$: the source does not
   say.

## 2. Item (i), N59 claim 3: balancing

**What is in print, in the sources read.**

- **Wegener, Ch. 7, Thm 1.1** (p. 219, page image). For $f\in B_n$ and a complete basis
  $\Omega\subseteq B_2$, or $f$ monotone and $\Omega=\Omega_m$:
  $\log(L_\Omega(f)+1)\le D_\Omega(f)\le k(\Omega)\log(L_\Omega(f)+1)$, with
  $k(\Omega)=(D_\Omega(\mathrm{sel})+1)/(\log3-1)$ and
  $\mathrm{sel}(x,y,z)=\bar xy\vee xz$ (Def. 1.1, p. 218, text layer only). Here
  $L_\Omega$ counts gates (p. 219: "the number of gates (inner nodes) of $F$ is bounded by
  $2^d-1$"), so $L_\Omega+1$ is the number of leaves. The text layer of p. 218 gives
  $k(B_2)=3/(\log3-1)\approx5.13$ (page image not read). Credits (p. 219): "proved for
  complete bases by Spira (71 a) and for the monotone basis by Wegener (83). Krapchenko
  (81) improved the constant factor of the upper bound for several bases." The improved
  constant is not stated there.
- **Bonet, Buss, Thm 2** ("Spira [4]"; author copy, text layer). A $B_2$-formula of leaf
  size $m$ has an equivalent $\{\wedge,\vee,\neg\}$-formula of depth at most
  $2\log_{3/2}m\approx3.419\log m$ and leaf size at most $m^\alpha$, $\alpha\approx2.1964$.
  Depth counts gates of arity at least 2 on a branch; negations do not count.
- **Bonet, Buss, Thm 4** ("See also Bshouty-Cleve-Eberly [2]"; text layer). A
  $\{\wedge,\vee,\neg\}$-formula of leaf size $m$ has, for every $k\ge2$, an equivalent
  $\{\wedge,\vee,\neg\}$-formula of depth at most $(3k\ln2)\log m\approx2.079\,k\log m$ and
  leaf size at most $m^{1+1/(1+\log(k-1))}$. Restated with credit to Bonet, Buss by
  Chukhin, Kulikov, Mihajlin (arXiv 2410.10189 v3, Thm 7, text layer): "For any $k\ge2$
  and any formula $F$, there exists an equivalent formula $F'$ satisfying
  $D(F')\le3\ln2\cdot k\cdot\log L(F)$ and $L(F')\le L(F)^\gamma$". Thm 5: the same depth bound $(3\ln2)\log m$
  as printed, for $\{\oplus,\wedge,1\}$-formulas (scout's remark: Thm 5 prints no factor
  $k$ in the depth; not checked on the page image).

**Seed check, N59 claim 3.** "$\delta(h)\le c\,\lambda(h)$ for a constant $c<2$, by
balancing (memory)."

1. "by balancing": **confirmed** as a reading for some constant: Wegener Thm 1.1 gives
   $D_\Omega\le k(\Omega)\log(L_\Omega+1)$ for every complete $\Omega\subseteq B_2$
   (whether the passage read covers our model, with negations at the leaves, is not
   stated there: scout's doubt); Bonet, Buss Thm 2 gives the constant $2\log_{3/2}2\approx3.419$ from a
   $B_2$-formula to a De Morgan formula. Applied to $h^{\diamond k}$ and divided by $k$,
   this gives $\delta(h)\le c\lambda(h)$ with that $c$ (scout's application).
2. "a constant $c<2$": **found as cited only**, not in a primary source. Raviv, "Truth
   table minimization of computational models", arXiv 1306.3766 (arXiv API: same title,
   Netanel Raviv, v1 17 Jun 2013, the only version; the title page of the PDF prints
   "November 27, 2024", a compile date; saved), sect. 3.1.3, p. 23 (page image):
   "According to [Khr78], given a formula of size $l$ for a function $f$, we may balance
   it to get an equivalent formula of depth $c\cdot\log(l)$ for $c=1.73$. Therefore, if
   we denote by FSIZE($f$) and FDEPTH($f$) the optimal formula size and depth of $f$, we
   have FDEPTH($f$) $\le c\log$(FSIZE($f$))." The model there: formulas of fan-in at most
   2 (the footnote on p. 23); the basis and whether size counts leaves or gates: not
   stated in the passage. [Khr78] = "Valentine M. Khrapchenko. On a relation between the
   complexity and the depth. Metody Diskretnogo Analiza in Synthezis of Control Systems,
   32:76–94, 1978" (Raviv's reference list); no identifier; not opened. So
   $c=1.73<2$ rests on one secondary citation. The smallest constant read in a source
   with its proof is $2\log_{3/2}2\approx3.42$ (Bonet, Buss Thm 2, Spira). Wegener names
   "Krapchenko (81)" without the value. To be sourced by a second run: Khrapchenko 1978
   (Russian; an open copy is for the owner to provide); Preparata, Muller 1975/1976
   (named in a survey display only); Bshouty, Cleve, Eberly 1995.

Search record for item 2: web queries (1) `Bonet Buss "Size-depth tradeoffs for Boolean
formulae" Information Processing Letters pdf depth log n constant Spira Brent`; (2)
`formula balancing "depth" "1.73 log" OR "2.465 log" De Morgan formula size Khrapchenko
Preparata Muller Bshouty Cleve Eberly`; (3) `"Khr78" balance formula depth "1.73"`
(nothing relevant); (4) `Khrapchenko 1978 "relation between complexity and depth"
formulas constant depth at most "log" formula size De Morgan basis improved Spira
constant` (nothing on the constant); (5) `"1.73" "log" formula depth size balancing
Boolean formula Khrapchenko depth "L(f)"` (display: Raviv, arXiv 1306.3766, opened).
Files opened from the displays and searched for "1.73", "Khr",
"Spira", "balanc": Rossman, lecture notes `2429-L1.pdf` (Thm 10, "Spira 1971", depth
$2\log_{3/2}s$) and `formulas.pdf`; Bathie, Williams, ECCC TR23-184 and ITCS 2024
(they cite Spira, Brent, Bonet, Buss without a constant); ECCC TR26-127; arXiv
2406.16015. Jukna, chapter 1, searched: no constant. None of these gives a constant
below 3.4 in the passages found.

## 3. Item (ii), rung L1: rates above $2\log m$; measures that multiply

Status of this section: mostly from audited sheets, quoted with the sheet's name and
place; I did not reread their sources unless said. Sheets and their board status:
K-02 (audited-pass, run 194; sourced, read in full in an author copy); K-11
(audited-pass, run 288); K-18 (audited-pass, run 280); K-03a (audited-pass, run 208;
row Ta-1 read in "Revision 1 only (Sect. 0.2)" of Tal 2014); K-03b (audited-pass, run
236, "sourced at the depth 'sections'", and each row with its own depth: Me-3 "Proof:
Sects. 5, 6 (not read)", dR-3 "Sects. 4.1 to 4.3 not read", Wu-5 proof "not read
beyond p. 15"); the prior-art sheet `notes/k/K-05-prior-art.md`
(K-05-PA; pass on its third audit, `ledger/2026-12-09-K-05-auditor-3.md`, under the
ruling `2026-12-09-K-05-chair-1.md`: "sourced" for the statements read, LLS with the
wording "version read: the preprint"); the K-05 note (**proved** by the ruling
`2026-12-09-K-05-chair-2.md` for the statements listed there; "the lemma on adversary
bounds stays derived").

### 3(a) A rate above $2\log m$ for the iterated composition of one kernel

**No source found** after a search under: "iterated composition" with "formula size" and
"super-quadratic"; "Andreev function" with "iterated", "recursive" and "composed with
itself" (web queries Q3a-1, Q3a-2 below); "self-composition" with "KRW" (web query
Q3a-3, run 2; run 1 named this term without a query that contained it); and in the
repository: K-18 sect. 3 (its own search for "iterat", "self-compos", "adversary",
"recursive maj", "$f^{(k)}$", "$U_{k,n}$" in K-02, K-03a, K-03b, K-05, M-07, M-08 and the
text layers of Wegener, LLS, HLS, GTT, Ueno). This row is a search record and stays open.

Nearest printed passages:

- Not a printed passage but a search verdict of K-18 (sect. 2, audited), recorded
  here for its scope: the sentence "No kernel is known whose factors stay away from 2 as
  $m\to\infty$" is **not found** there; "no sheet states it, and no source read states
  the contrary." It concerns K-18's doubling factors $g_j$ (the ratio of $a(j+1)$ to
  $a(j)$ for the kernels of its table), not rates above $2\log m$ as such (scout's
  remark, run 2).
- Gál, Tal, Trejo Nuñez (ITCS 2019), as recorded in K-05-PA sect. 2.8: Thm 3.1,
  $\mathcal L(h\circ\mathrm{Maj}_m)\ge\mathcal L(h)\,m^2/\mathrm{polylog}(bm)$ for every
  non-constant $h$ on $b$ bits; Thm 4.2 (two majority-like levels under a hardest
  function, $n^3/\mathrm{polylog}(n)$); p. 35:10: "The argument extends to repeated
  iterations. As the proof shows, we lose a $\mathrm{polylog}(n)$ factor from the $n^3$
  lower bound at each iteration." No theorem for more than two levels. Relation (scout's
  reading): about $2\log m$ per inner majority level, not above it; and not an iterate
  of one kernel.
- K-18 row A2: $L(h^{\diamond k})\ge\mathrm{Adv}^\pm(h)^{2k}$ (scout's combination there,
  derived); with $\mathrm{Adv}^\pm(h)=O(m)$ it gives at most $2\log m+O(1)$ per level
  (K-05 note, sect. 8.2, derived, with one ingredient without source).
- Filmus, Meir, Tal, Thm 8.1 (K-03b; K-18 row 4): every non-constant $f$ on $m$ bits
  and $g$: $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge L(f)\mathrm{Adv}_s^2(g)/O(m^4)$;
  Remark 8.6: "our methods cannot prove formula lower bounds that are better than cubic"
  (K-05-PA 5.1 item 7). K-18 row 4: per level on iterates "not determined".

### 3(b) Khrapchenko's bound, or an adversary bound, under composition

- **Khrapchenko's bound.** No source found that states that Khrapchenko's bound
  $K(f)=\max|C|^2/(|A||B|)$ multiplies under composition $\diamond$. Searched: the
  sheets K-02, K-11, K-18, K-03b, K-05-PA by grep for "Khrapchenko" with "compos",
  "multipl", "iterat"; this run's HJKP (full text); and, in run 2, the web queries
  Q3b-1 and Q3b-2 below, under the names "Khrapchenko bound" with "composition" and
  "multiplicative", "Khrapchenko measure" with "block composition" and "tensor
  product", and "Khrapchenko's method" with "composed functions" and "product". Their
  displays named only: Chukhin, Kulikov, Mihajlin (STACS 2025; arXiv 2410.10189);
  Filmus, Meir, Tal (arXiv 2012.02210; ECCC TR20-180; ITCS 2021), whose display says
  that the KRW conjecture holds "for inner functions with a tight Khrapchenko bound" (the
  inner-level statement recorded below as FMT Cor. 8.3); de Rezende and others (NSF
  PAR); Ignatiev, Mihajlin, Smal; Rossman's lecture notes `2429-L2.pdf`; a file
  `khrapch73.pdf` on Jukna's page (by its name a paper of Khrapchenko; not opened). None
  states, by its display, a multiplication law for $K$. The audit's own queries 3 and
  4 and term searches (audit, defect 17) found none either. What is printed nearby:
  - K-02 / K-18 row 2: KRW 1995 p. 13: "Khrapchenko's bound is additive under
    $\otimes$, $\Phi(R_{\oplus_n})\ge2\log n$": a direct-sum statement, stated without
    proof (K-18: "not a statement about composition").
  - LLS journal Thm 5.1, p. 180 (K-11 sect. 2, page image): $L(f)\ge\mathrm{sumPI}(f)^2\ge
    |C|^2/(|A||B|)$. So Khrapchenko's bound is below $\mathrm{sumPI}^2$, and sumPI
    multiplies on iterates (next item). Scout's reading: this gives
    $L(h^{\diamond k})\ge K(h)^k$, not a multiplication law for $K$ itself.
  - FMT Cor. 8.3 (K-05-PA 5.1 item 6, from K-03b): with the min-entropy Khrapchenko
    bound of the inner function, $L(f\diamond g)^{1+o(1)}\ge L(f)\,\mathrm{Khr}(g)/O(m^4)$.
    An inner-level bound, not a multiplication law.
- **Adversary bounds** (all from K-05-PA sects. 2.6, 2.7, 2.13, 2.14 and row B7, and K-18
  rows A, A2; sources not reread by me):
  - sumPI: LLS Cor. 17 (preprint p. 6; journal Cor. 3.6, p. 174 per K-11):
    $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$ for the $d$-th iterate of any Boolean $f$;
    LLS Lemma 14: $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$ (upper direction); LLS
    Thm 24: $\mathrm{sumPI}^2\le\mathrm{maxPI}^2\le CD(R_f)\le L(f)$. Model: De Morgan
    formulas, leaves.
  - ADV (non-negative weights): HLS 2005/06 Thm 2 (p. 2, credited to Ambainis and LLS):
    $\mathrm{ADV}(f^d)=\mathrm{ADV}(f)^d$; Thm 3 and Cor. 4 (p. 3): for
    $h=f\circ(g_1,\dots,g_k)$ on disjoint inputs, $a\,\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le
    b\,\mathrm{ADV}(f)$ when $a\le\mathrm{ADV}(g_i)\le b$.
  - $\mathrm{ADV}^\pm$ (general adversary): HLS 2007 Thm 13, p. 15 (lower direction;
    "We have not yet been able to show the upper bound"); LMRSS 2011, as K-05-PA
    sect. 2.14 records it: Lemma 5.1, p. 11, an upper bound
    $\mathrm{Adv}^\pm(f\circ g^n)\le\mathrm{Adv}^\pm(f)\,\gamma_2(J-G|\Delta)$, with the
    same $g$ on $n$ disjoint blocks; $\gamma_2(J-G|\Delta)=\mathrm{Adv}^\pm(g)$ by Thm 3.4,
    p. 5, when $g$ has Boolean output; Lemma 5.2, p. 11, the lower bound
    $\mathrm{Adv}^\pm(f\circ g^n)\ge\mathrm{Adv}^\pm(f)\mathrm{Adv}^\pm(g)$ for
    $g\colon\mathcal C\to\{0,1\}$, $f\colon\{0,1\}^n\to E$. The equality for Boolean $f,g$ is
    K-05-PA's "Scout's reading, unaudited": "The source states the two directions as
    separate lemmas." HLS 2007 Thm 7, p. 10:
    $L(f)\ge(\mathrm{ADV}^\pm(f))^2$.
  - maxPI: "no composition statement in the sources read" (K-05-PA row B7).

### 3(c) The ceiling of such measures for a rate

- HJKP (this run, sect. 1 above): convex rectangle measures are at most
  $\frac98(n^2+n)$. Their Prop. 6.2 (p. 16): the rectangle function $\sigma_A$ is convex
  for every matrix $A$; $SA(f)^2$ is a maximum over $A$ of normalized values of $\sigma_A$
  (p. 16); hence "$SA(f)^2\le9/8n^2$", and LLS proved "$SA(f)^2\le n^2$" (p. 17). That
  $SA=\mathrm{sumPI}$ is printed only in the ECCC report TR09-040, p. 14 ("known to be
  equal", no reference); the author copy does not state it (sect. 1).
- LLS Lemma 33 (K-05-PA 2.6): $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$ for total $f$;
  LLS sect. 6.1, p. 10: the bounds of Khrapchenko's method, Koutsoupias' method and
  Håstad's lemma are at most $s_0(f)s_1(f)$; Schürfeld: Khrapchenko's method gives at
  most $C_0(f)C_1(f)$. HLS 2007 p. 2: $\mathrm{ADV}\le\sqrt{C_0C_1}$; sect. 7.2: $\mathrm{ADV}^\pm$
  breaks that barrier. GTT p. 35:2: "Khrapchenko's method cannot give larger than
  quadratic lower bounds." FMT Remark 7.8: $\mathrm{Adv}_s(f)\le n$.
- K-05 note, Lemma A ("derived from sourced statements; one definition without
  source", the note's status table, sect. 9; the ruling `2026-12-09-K-05-chair-2.md`:
  "rests on sourced statements and on one definition that no sheet records", the
  definition of $C_0,C_1$): for $\mu\in\{\mathrm{sumPI},\mathrm{ADV}\}$
  and total $h$ on $m$ bits, $\mu(h^{\diamond k})\le m^k$, so the bound $\mu^2\le L$
  certifies at most $D(h^{\diamond k})\ge2k\log m$; for $\mathrm{ADV}^\pm$ the same up to
  $O(1)$ per level, with one ingredient without source ($Q_\epsilon(h)\le m$).

### 3(d) The candidate of N59 claim 8: $h=g\diamond\oplus_b$, $g$ hardest on $\log b$ bits

- One level, in print (K-03a, audited): Ta-1, Tal 2014 Lemma 7.1, p. 12: for every
  $h\colon\{0,1\}^r\to\{0,1\}$, $L(h\circ\oplus_m)=\Theta(L(h)\,m^2)$; Ta-2, Thm 7.2:
  Andreev's function $L(A)\ge\Omega(n^3/(\log^2n\log\log n))$; Hå-1, Håstad Thm 8.1:
  $\Omega(n^3/((\log n)^{7/2}(\log\log n)^3))$; DM-4: $n^{3-o(1)}$. Model: De Morgan,
  leaves. For fixed $H$, Andreev's function is $H\diamond\oplus_{n/\log n}$ (K-03a,
  scout's reading there).
- Iterated, $(g\diamond\oplus_b)^{\diamond k}$: **no source found** after the searches of
  3(a). GTT p. 35:9 (K-05-PA 2.8): "Since the composed function 'Parity of Parities' is
  just Parity, considering iterated compositions in place of Parity ... did not give new
  functions." Scout's reading, not printed: Ta-1 with outer function
  $(g\diamond\oplus_b)^{\diamond(k-1)}\diamond g$ gives
  $L((g\diamond\oplus_b)^{\diamond k})=\Theta\big(L((g\diamond\oplus_b)^{\diamond(k-1)}\diamond g)\,b^2\big)$;
  a lower bound on the first factor for a composed outer function is what is missing.
  This agrees with the sentence of claim 8 that the argument "loses the factor of $g$
  at every level but one"; it is not a source for it.

**Seed check, N59 claims 6 to 8** (run 1 gave verdicts only to the sentences that cite
print; run 2 adds the others, after the audit's defect 11).

- Claim 6, "To the knowledge of the analysis session L1 and U1 are both open (memory)":
  for L1, no source found that proves it (3(a)); for U1, see sect. 4. No source read
  calls either open in these words: **not found**.
- Claim 7, "With $n=2^m$, size $n\,(\log n)^k$ is size rate $\log m$: the floor"
  (added in run 2): **not found** in print; an arithmetic remark of the seed
  ($\frac1k\log(2^m m^k)\to\log m$), no source read states it.
- Claim 7, "Parity has size rate $2\log m$": confirmed, by the route (run 2, scout's
  combination): $L(\oplus_N)\ge N^2$ for every $N$ (Wegener Thm 8.2, as K-18 row 2
  records it; K-18's row is headed "$\oplus_m$, $m$ a power of 2" and its $k$-level cell
  is about depth, so the row alone does not give the claim for every $m$);
  $L(\oplus_N)\le\frac98N^2$ (the proof of HJKP Lemma 3.4, p. 7 of the author copy, page
  image: parity of $n=2^l+k$ variables has a formula of size $2^l(2^l+3k)\le\frac98n^2$,
  credited to [17, 12]); and $\oplus_m^{\diamond k}=\oplus_{m^k}$ (GTT p. 35:9, via
  K-05-PA 2.8). Hence $\lambda(\oplus_m)=2\log m$ for every $m\ge2$. "Every proved lower bound on a rate that the analysis session knows is at
  most $2\log m$": not a statement about print; the sources read here give none above
  (3(a)).
- Claim 7, "So to exclude size $n^{O(1)}(\log n)^{ck}$ for some $c>2$ and one kernel is
  rung L1, and it is already beyond the measures of claim 5" (added in run 2): **not
  found** as a statement in print. Its last clause is the application of HJKP Thm 3.5
  that sect. 1 records as not printed (sentence 2 of the seed check there).
- Claim 8, "One level has size about $b^3$ up to lower-order factors (memory: Andreev's
  function; Håstad 1998; Tal 2014)": **confirmed** with $n=b\log b$ inputs: Ta-2,
  Hå-1, DM-4 above (K-03a). Scout's remark: the cubic is in the number of inputs $n$ of
  Andreev's function; for $h=g\diamond\oplus_b$ on $m=b\log b$ bits, Ta-1 gives
  $L(h)=\Theta(L(g)\,b^2)$, which is $b^{3-o(1)}$ when $L(g)\ge b^{1-o(1)}$; the
  bound $L(g)$ for a hardest $g$ on $\log b$ bits is not recorded in this note (GTT
  p. 35:6 cites "at least $\frac n{2\log\log n}$ [15]", K-05-PA 2.8). "The argument by
  random restrictions gives the factor $b^2$ at every level": **not found** in print
  for iterates; Ta-1 gives it at one level for every outer function.
- Claim 8, "To keep it is the rule for an inner function on $\log b$ bits" (added in run
  2): **not found**; no source read states such a rule.

Web queries for item 3, word for word:
- Q3a-1. `iterated composition Boolean function formula size lower bound super-quadratic per level "iterated" KRW "f^{\circ k}" OR "f^k" De Morgan formula`
- Q3a-2. `"Andreev" function composed with itself OR iterated OR recursive formula lower bound "n^{3k}" OR "per level" shrinkage composition depth "3 log"`
- Q3a-3 (run 2). `"self-composition" Boolean function formula depth KRW lower bound iterated composition per level`
  Displays: Chukhin, Kulikov, Mihajlin (STACS 2025 and arXiv 2410.10189); GMWW 2017;
  Edmonds and others (a York copy); Barak and others, "On the works of Avi Wigderson",
  arXiv 2307.09524 (the display says it defines $f^{(d)}$ as $f$ composed with itself $d$
  times); Koroth, Meir; Chukhin and others 2026 (arXiv 2611.36230); Meir arXiv
  2306.00615; a paper on read-once branching programs for iterated composition (a York
  copy, branching programs, not formulas). All but the last two named are already in the
  sheets; none, by its display, states a per-level bound above $2\log m$. Not opened in
  run 2.
- Q3b-1 (run 2). `Khrapchenko bound composition of Boolean functions multiplicative "Khrapchenko" "composition" formula size lower bound f∘g`
- Q3b-2 (run 2). `Khrapchenko measure under block composition or tensor product multiplicativity "Khrapchenko's method" composed functions lower bound product`
- The ECCC report TR12-163 (Tal, "Properties and applications of Boolean function
  composition", held in `sources/pdf/`) was opened (abstract and sect. 1, text layer):
  its iterated compositions concern query measures (sensitivity, degree, decision
  trees), not formula size. Not used.

## 4. Item (iii), rung U1

### 4(a) The depth bound for an arbitrary function

**Wegener, Ch. 4, sect. 4.4 "The depth over complete bases"** (pp. 96 to 98; pp. 97, 98
on page images). Basis: $B_2$, all gates of fan-in 2 (the section's subject; Wegener's
general definition of $D$ in Ch. 1 not reread).

- Lemma 4.1 (p. 96, text layer): $D(f)\ge\log(L(f)+1)$ for all $f$.
- **Thm 4.1** (p. 97): "The depth of almost all $f\in B_n$ is at least
  $n-\log\log n-o(1)$."
- **Thm 4.2** (p. 97): "The depth of each $f\in B_n$ is not larger than
  $n+\lceil\log n\rceil-1$." Proof by the DNF or the CNF with at most $2^{n-1}$ terms.
  Scout's remark: that proof uses only $\wedge,\vee$ and literals, so it holds in our
  model too.
- The history list (p. 97, page image), as cited, without proofs: "Spira (71 b):
  $n+\log^*n$. Muller and Preparata (71): $n+i$ for $n\le a(i)$. McColl and Paterson
  (77): $n+1$. Gaskov (78): $n-\log\log n+2+o(1)$." Then: "The bound of Gaskov is
  optimal at least up to small additive terms (see Theorem 4.1)." Same page: McColl and
  Paterson "even use a circuit scheme"; "the depth of a circuit scheme cannot be
  smaller than $n-1$". P. 98 (page image) sketches their construction, eq. (4.1). Gaskov 1978 ("The depth of Boolean functions", Probl. Kibernet. 34, 265 to
  268, per Wegener's references) was not opened. Basis of the four cited bounds (corrected
  in run 2): stated on p. 97 in the sentence that introduces the list, "By Theorem 4.1
  and Theorem 4.2 the Shannon effect is valid for $B_n$ and the depth of $B_2$-circuits.
  The trivial upper bound of Theorem 4.2 has been improved several times." So $B_2$ is
  printed (audit, defect 4). Lozhkin 1983 states Gaskov's bound for another basis,
  $\Sigma_0$ (sect. 10).

**Seed check.** N58 claim 4, "$D(h)\le m-\log\log m+O(1)$ for arbitrary functions
(memory)": **confirmed as cited** (Wegener p. 97, Gaskov 1978, $B_2$, $+2+o(1)$); the
primary source not read; whether it holds with negations at the leaves only (our model)
is not stated there. Run 2: see sect. 10, where Lozhkin 1983, Theorem 1, states the bound
for the De Morgan basis with negations counted. N59 claim 2, last inequality "$D(h)\le m+\lceil\log m\rceil$":
confirmed with one to spare, Thm 4.2: $m+\lceil\log m\rceil-1$.

### 4(b) An upper bound on $D(h^{\diamond k})$ below $k\,m$ minus a growing term, for every $h$

**No source found** that states such a bound for compositions. Searched under:
"composition" with "upper bound" and "KRW"; "$D(f\circ g)$ less than $D(f)+D(g)$";
"saving" with "every function"; "Gashkov" with "composition" (web query Q4b-1); and in
the repository: K-02 (KRW 1995: the upper bounds for the universal relation, p. 9,
"stated without proof" per K-18), K-18 sect. 2, K-05-PA row B6 (EIRS p. 3: the upper
bound $kd+O(d)$ for the composition relation of $d$ functions on $k$ bits, a relation,
above $k$ per level). This row is a search record and stays open.

Scout's reading, not printed as one statement: N4 ($D(f\diamond g)\le D(f)+D(g)$; printed
in Meir rev. 5, p. 4, for the "obvious protocol": "The communication complexity of this
protocol is CC(KW$_f$)+CC(KW$_g$)", with $D=CC(KW)$ by Karchmer, Wigderson; audit,
defect 18) with Gaskov's bound as cited gives, for every $h$ on $m$ bits and every
$k$, $D(h^{\diamond k})\le k\,(m-\log\log m+2+o(1))$. That is below $k\,m$ by a term
that grows with $m$, but it is $m-o(m)$ per level, not $(1-\varepsilon)m$ (rung U1). It
rests on a bound read only as cited, which Wegener gives for $B_2$ (sect. 4(a)); its
validity in our model is not stated in the passage read. Run 2 (sect. 10): Lozhkin 1983,
Theorem 1, read in the full text, gives $D_{\Sigma_0}(n)=\,]n-\log_2\log_2n+o(1)[$ for the
De Morgan basis with negations counted; with the scout's conversion $D\le D_{\Sigma_0}$,
the same combination gives $D(h^{\diamond k})\le k\,]m-\log_2\log_2m+o(1)[$ in our model
(scout's reading).

Web query for item 4: Q4b-1. `formula depth composition upper bound "D(f\circ g)" less than "D(f)+D(g)" saving every function KRW tight upper bound "log log" Gashkov depth almost all functions composition`
(displays: Chukhin and others, STACS 2025 and arXiv 2410.10189; GMWW 2017; Meir arXiv
2306.00615; de Rezende and others arXiv 2007.02740: all lower-bound papers already in
the sheets).

## 5. Item (iv): protocols with restricted messages for a composition (GA-1, GA-2)

The arenas, in the words of `notes/k/game/RULES.md` sect. 8 (a design, not a source):
in GA-1 every message is a function of the transcript and of either the speaker's
vector of inner values $g(X)$ alone or one row of the speaker's matrix alone; in GA-2 of
the transcript, the vector of inner values and one row. Both restrict **what a message
may depend on**.

**No source found** that defines or bounds protocols for the game of $f\diamond g$ with
either restriction. Searched under: "structured protocols", "restricted protocols",
"local protocols" with "KRW" and "composition" (Q5-1); a description of GA-1 in words,
"each message depends either on the inner values or on a single row" (Q5-2); and term
searches ("structured protocol", "semi-structured", "restricted protocol", "depends only
on", "only on the row", "oblivious", "local protocol", "natural protocol", "row-wise",
"separated protocol") in the text layers of the held copies of de Rezende and others
(journal, NSF PAR), Dinur, Meir rev. 2, GMWW rev. 11, Edmonds and others, Koroth, Meir,
Håstad, Wigderson 1997, Mihajlin, Smal (CCC 2021), Chukhin, Kulikov, Mihajlin (arXiv
v3): no hit that defines such a model (one hit in Håstad, Wigderson on a weight that
"depends only on input pairs with the same matrix component", inside a proof). This row
is a search record and stays open.

What is in print on restricted versions of the composition game. Each restricts
something other than the dependence of messages; the relation is the scout's reading.

| Source and place | The restriction, as the source defines it | Bound proved | Relation to GA-1, GA-2 (scout's reading) |
| --- | --- | --- | --- |
| Meir, arXiv 2306.00615 v5 / ECCC TR23-078 rev. 5, Def. 1.5, p. 5 (text layer, read in this run); Thm 3.1 (row Me-1 of K-03b, audited) | **Strong composition** $KW_f\circledast KW_g$: inputs $X\in(f\diamond g)^{-1}(1)$, $Y\in(f\diamond g)^{-1}(0)$, $a=g(X)$, $b=g(Y)$; the players must output $(i,j)$ with $a_i\ne b_i$ and $X_{i,j}\ne Y_{i,j}$. A restriction on the **output**; messages are free | for every non-constant $f$ on $m$ bits and every $n$ there is $g$ on $n$ bits with $CC(KW_f\circledast KW_g)\ge\log L(KW_f)-(1-\gamma)m+n-O(\log(mn))$, $\gamma>0.04$ (K-03b, Me-1). The source: it "is not a KW relation, and hence our result does not imply depth lower bounds" (p. 5) | a different restriction (output, not messages); no inclusion either way stated in the source |
| Meir v5, p. 5 (this run); de Rezende and others, sect. 3.1.1 (as Meir cites it; not read here) | in the **monotone** setting strong composition "is equivalent to standard composition" | as above, for monotone circuits, by "a straightforward" adaptation (Meir p. 5; no theorem number) | not a message restriction |
| de Rezende, Meir, Nordström, Pitassi, Robere, journal; row dR-3 of K-03b (audited) | **semi-monotone composition** $U_m\diamond mKW_g$: the outer relation is the universal relation with the promise $a\ne b$; the inner game is monotone | as K-03b row dR-3 gives it: let $\mathrm{eq}$ be equality on strings of length $t$; if some CNF contradiction $\phi$ over $\ell$ variables has $S_\phi\diamond\mathrm{eq}$ reducing to $mKW_g$ by an injective reduction and $t\ge2\log\ell$, then $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)$; constant in $\Omega$ not stated. K-03b: page image p. 54; "Sects. 4.1 to 4.3 not read" | a restriction of the relations (monotone inner, universal outer), not of messages |
| Mihajlin, Smal, CCC 2021, Def. 20 and Lemma 46 (rows MS-2, MS-13 of K-03b); Meir v5, Def. 2.31, p. 24 (this run, text layer) | **XOR-composition** $U_n\boxplus KW_g$; **half-duplex** and **partially half-duplex** protocols: Def. 2.31 (Meir, credited to [MS21, Lemma 32]): inputs of the form $(g_A,x)$, $(g_B,y)$; a half-duplex protocol is partially half-duplex if on every input with $g_A=g_B$ "all the rounds in the execution ... are classical" | some $g$ with $CC(U_n\boxplus KW_g)\ge1.5n-O(\log n)$ (MS-2; K-03b carries "Scout's doubt, unaudited: the printed step does not give the theorem": Lemma 42 bounds $CC$ by $CC^{hd}$, Lemma 46 bounds partially half-duplex depth, and Lemma 45 is needed instead); every partially half-duplex protocol for $U_n\boxplus MUX_n$ has depth at least $\frac32n-O(\log n)$ (MS-13) | a change of the communication model (half-duplex rounds), used as a device to get hard $g$; not a restriction of what a message depends on |
| Meir v5, Thm 3.9 (row Me-3 of K-03b) | partially half-duplex protocols for $KW_f\circledast MUX_n$ | for every $\gamma$-live transcript $\pi_1$: cost at least $|\pi_1|+n-O(\log(mn))$ | as above |
| Wu, ECCC TR23-151 rev. 1 (held in `sources/pdf/`), Lemma 3.2 (boosting lemma), p. 15; row Wu-5 of K-03b (audited; added in run 2) | partially half-duplex protocols "with adversary", as Wu defines them (Def. 2.24, p. 11, and p. 14), for $U_m\diamond MUX_{\mathcal F}$, the multiplexor restricted to a set $\mathcal F$ of functions $\{0,1\}^n\to\{0,1\}$ | as K-03b gives it: $\Pi$ partially half-duplex solving $U_m\diamond MUX_{\mathcal F}$, $\tau$ a partial transcript after $s\le m$ rounds, $\mathcal S\subseteq\mathcal F\times\mathcal X$ with every input $((f,X),(f,X))$, $(f,X)\in\mathcal S$, consistent with $\tau$, $\mathcal H\subseteq\mathcal U_{\mathcal S}$ such that every two distinct $f,g\in\mathcal H$ have some $X$ with $(f,X),(g,X)\in\mathcal S$ and $f(X)\ne g(X)$; if $d$ is the depth of $\Pi$ and $d-s\le n$, then $d\ge s+\log\log\mathcal H-\log m-\log n-6$. K-03b: page image p. 15; "As printed '$\log\log\mathcal H$'; scout's reading: $\log\log\lvert\mathcal H\rvert$"; proof "not read beyond p. 15"; the original report differs ($-2\log n-4$) | a change of the communication model, as MS-13; not a restriction of what a message depends on |
| Wu, rev. 1, Thm 3.5 (boosting theorem), p. 21; row Wu-1 of K-03b (added in run 2) | as Wu-5 | as K-03b gives it: for $m\ge1$, $n>2\log m+2$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m}n)$, integers $c\ge\frac{2m+\log m}{\epsilon n-\log m-2}$, $t\ge c+4$, $s\le m-t-1$, $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$: if $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s$ then $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge s+(1-\epsilon)n-\log m-\log n-6$. K-03b: page image p. 21 (200 dpi); proof given p. 21; the original report has $-\log m-2\log n-4$ | as above |
| Wu, rev. 1, Thm 3.6, pp. 21 to 22 (= Thm 1.6, p. 5); row Wu-2 of K-03b (added in run 2) | as Wu-5 | as K-03b gives it: for $m\ge1$, $n>2\log m+\log n+9$, $\epsilon\in(\frac{\log m+2}n,1-\frac{\log m+\log n+7}n)$, $\lvert\mathcal F\rvert\ge2^{-2^{(1-\epsilon)n}}\cdot2^{2^n}$: $CC^{phd}(U_m\diamond MUX_{\mathcal F})\ge m+n-\lceil\frac{2m+\log m}{\epsilon n-\log m-2}\rceil-\epsilon n-\log m-\log n-11$; for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$, $\epsilon=\sqrt m/n$ this is $m+n-O(\sqrt m)$. K-03b: page images pp. 21, 22; proof given p. 22, by repeated use of Wu-1 | as above |
| Mihajlin, Sofronova, CCC 2022, LIPIcs.CCC.2022.13, abstract (held copy, page image p. 13:1); ECCC TR22-033 revision 2 (the latest version; run 2, text layer), Thm 1 p. 7, Thm 3 p. 5 | De Morgan formulas with "$(2\alpha-\varepsilon)\log n$ layers of AND gates at the top"; for the composition $f(g(x)\oplus y)$: "(2α−ε)n layers of AND gates at the top" | a modification of Andreev's function is not computable by depth $(3+\alpha-\varepsilon)\log n$ De Morgan formulas with that restriction, "for any $0<\alpha<\frac15$ and any constant $\varepsilon>0$" (abstract, p. 13:1, page image); the main tool is "a weak variant of Karchmer-Raz-Wigderson conjecture": "the existence of two functions $f\colon\{0,1\}^n\to\{0,1\}$ and $g\colon\{0,1\}^n\to\{0,1\}^n$ such that $f(g(x)\oplus y)$ is not computable by depth $(1+\alpha-\varepsilon)n$ formulas with $(2\alpha-\varepsilon)n$ layers of AND gates at the top" (same place): an existence statement, not every pair. Revision 2, Thm 1 ("Main lemma", p. 7, text layer): with probability $1-o(1)$ for a random $f\colon\{0,1\}^n\to\{0,1\}$ there is $g\colon\{0,1\}^n\to\{0,1\}^n$ such that $f\boxplus g$ is not computable by an AND (or OR) of $2^{(2\alpha-\varepsilon)n}$ formulas of size at most $2^{(1-\alpha-\varepsilon)n}$, for constants $0<\alpha<\frac15$, $0<\varepsilon<\alpha$; Thm 3 (p. 5): depth $(3+\alpha-2\varepsilon)\log n$ with $(2\alpha-\varepsilon)\log n$ AND layers on top. Proofs not read | a restriction on **who speaks** in the first rounds (in KW terms, scout's reading: AND gates are one player's moves), not on what a message depends on; it is the nearest to GA-3 (a first phase of one player) |
| Ignatiev, Mihajlin, Smal, ECCC TR22-016 rev. 1 (held copy, text layer, abstract and sect. 1 to 2 headings) | **generalized KW games** (Def. 7) and partially half-duplex protocols for an XOR-composition with a multiplexor | a protocol-size lower bound $\tilde\Omega(n^{3.156})$ for an explicit $f$ (abstract) | a different game; not a message restriction |
| Chukhin, Kulikov, Mihajlin, arXiv 2410.10189 v3 (held copy; text layer read in this run for Thm 3, Cor. 2, Lemma 9) | strong composition $KW_{\mathrm{XOR}_m}\circledast KW_f$ | Cor. 2: for a random $f$ on $\log m$ bits, with probability $1-o(1)$, every protocol has at least $n^{3-o(1)}$ leaves, $n=m\log m$; Thm 3: for every $0.49$-balanced $f$, at least $n^{2-o(1)}L_{3/4}(f)$ leaves | output restriction, as Meir |

Scout's remark, marked: the GA-1 restriction resembles the "obvious protocol" that Meir
describes (p. 4, text layer: the players solve $KW_f$ on $a,b$ and then "solve $KW_g$ on
the rows $X_i$ and $Y_i$"; p. 7: "on $a,b$, thus obtaining a row $i\in[m]$, and then
solve $KW_g$ on the rows"), whose messages in its first phase depend on $a$ only and in
its second phase on one row only. No source read proves that every protocol of such a form
costs at least $D(f)+D(g)-O(\cdot)$; Meir calls the claim that "the players have to
look for a solution in a row where $a_i\ne b_i$" "difficult to prove" (p. 4).

Web queries for item 5, word for word:
- Q5-1. `KRW conjecture composition Karchmer-Wigderson "structured protocols" OR "restricted protocols" OR "local protocols" lower bound protocol message depends only on inner function values row`
- Q5-2. `Karchmer-Wigderson game composition f◇g lower bound for protocols where each message depends either on the inner values g(X) or on a single row X_i "KRW" restricted model proved`
  (displays: Wu, ECCC TR23-151 rev. 1, "An improved composition theorem of a universal
  relation and most functions via effective restriction", held in `sources/pdf/` and
  recorded in K-03b, rows Wu-1 to Wu-7; three rows are in the table above (run 2). The
  display also named an ECCC 2023 report on a universal relation and a multiplexor "in
  the partially half-duplex model"; scout's reading, run 2: this is the same report,
  whose Thms 3.5, 3.6 bound $CC^{phd}(U_m\diamond MUX_{\mathcal F})$, as K-03b records).

## 6. Item (v), N58 claim 2: one side restricted to a large subset

N58 claim 2 (a seed): for all but a vanishing fraction of $h$ on $m$ bits and every
$G\subseteq h^{-1}(1)$ with $\#G\ge4m$, every protocol for the game of $h$ on
$G\times h^{-1}(0)$ costs more than $\log\#G-\log\log m-3$; the same with the sides
exchanged.

**No source found** that states this, or a bound of this form for a generic function on
every large one-sided subset. Searched under: "one-sided" approximation with "random
function" and "subrectangle" (Q6-1); "implicant" with "random function", "fortified" or
"fortification" with "Karchmer-Wigderson" (Q6-2); and term searches ("random function",
"one-sided", "implicant", "approximat", "fortif") in Meir rev. 5, Dinur, Meir rev. 2 and
Chukhin, Kulikov, Mihajlin v3. This row is a search record and stays open.

Nearest printed passages:

- **Fortification.** Dinur, Meir, ECCC TR16-035 rev. 2 (identifiers in K-03a sect. 0.3;
  journal doi:10.1007/s00037-017-0159-x), Def. 6.5 and Lemma 6.6, p. 30 (text layer; p. 31
  on the page image, Prop. 6.10): a rectangle $A\times B$ is $\rho$-fortified on Alice's
  side if $L(\tilde A\times B)/L(A\times B)\ge\rho\,|\tilde A|/|A|$ for every
  $\tilde A\subseteq A$. Lemma 6.6: for disjoint $A,B\subseteq\{0,1\}^m$ there is
  $A_0\subseteq A$ with $A_0\times B$ $\frac1{4m}$-fortified on Alice's side and
  $L(A_0\times B)\ge\frac14L(A\times B)$; the same for Bob's side. Remark 6.7: it works
  "equally well for any communication problem". Restated by Meir v5 as Thm 2.22, p. 20
  (this run, text layer), with $n$ the length of the strings. Relation (scout's reading): it holds for every function, in
  formula size, but only for subsets of a fortified $A_0$, not for every $G$; on $A_0$ it
  gives $\log L(\tilde A\times B)\ge\log|\tilde A|-\log|A_0|+\log L(A_0\times B)-\log(4m)$,
  a statement of the same shape as N58 claim 2 with a loss $\log(4m)$ in place of
  $\log\log m+3$ and with $L$ in place of depth. Not the same statement.
- Meir v5, p. 40 (this run, text layer): "it is easy to construct examples of sets $A_1$
  and $B_1$ that are dense in $A$ and $B$ but for which $L(A_1\times B_1)$ is small" (for
  general rectangles). Scout's reading: this is in line with N58 claim 3 (both sides
  restricted), as a remark about general rectangles; the source says nothing of N58 or of
  generic functions, and it is not a source for the generic case.
- **Two-sided approximation of a random function.** Chukhin, Kulikov, Mihajlin, Lemma 9
  (text layer, this run): for large $n$ and every constant $\frac38<\alpha<\frac12$ (as
  the text layer gives it), a random $f\in B_n$ is $\alpha$-balanced and
  $L_{3/4}(f)=\Omega(2^n/\log n)$ with probability $1-o(1)$, where $L_{3/4}$ is the least
  size of a formula that agrees with $f$ on a $\frac34$ fraction of inputs. Proof by
  counting formulas (their Lemma 8: at most $(17n)^l$ formulas with at most $l$ leaves)
  against the functions each one approximates. Relation: a different notion (two-sided
  agreement on a fraction, not a one-sided restriction of the game); the counting is of
  the same kind as N58 claim 1 (scout's reading).
- Search displays only, not opened: Hirahara, ECCC TR17-092 ("A duality between
  depth-three formulas and approximation by depth-two"): one-sided-error approximation
  of random functions by depth-2 formulas, as the display reports, with a bound credited
  to Blais and Tan; Komargodski, Raz, ECCC TR12-062 (average-case formula lower bounds);
  Tal, ECCC TR16-179 ("Computing requires larger formulas than approximating"). Not
  read; not sources here.

Web queries for item 6, word for word:
- Q6-1. `random Boolean function every small formula that implies f accepts few inputs "one-sided" approximation formula size lower bound random function subrectangle Karchmer-Wigderson game hard on every large subset`
- Q6-2. `"random function" implicant computed by small formula or circuit accepts few inputs counting "formula depth" lower bound restricted to subset of ones "fortified" OR "fortification" Karchmer-Wigderson random function`

## 7. Seed check: summary

| Seed sentence | Verdict | Place |
| --- | --- | --- |
| N59.5 "A convex formal complexity measure is at most of order $N^2$ on $N$ variables (Hrubeš and others 2010)" | corrected: convex **rectangle** measures; $\mu(S)\le\frac98(N^2+N)$ (Thm 3.5, author copy 2010, p. 7; sourced, version read: the preprint); $1.25(N^2+N)$ in ECCC TR09-040, p. 6; $4N^2$ via KKN (Thm 3.2) | sect. 1 |
| N59.5 "So no such measure gives a rate above $2\log m$" | not found in the source (an application) | sect. 1 |
| N59.3 "$\delta(h)\le c\lambda(h)$ ... by balancing" | confirmed for some constant (Wegener Ch. 7 Thm 1.1; Bonet, Buss Thm 2: $2\log_{3/2}2\approx3.42$) | sect. 2 |
| N59.3 "a constant $c<2$" | found as cited only: $c=1.73$, Khrapchenko 1978 as cited by Raviv, arXiv 1306.3766 v1, sect. 3.1.3, p. 23; primary not opened | sect. 2 |
| N59.6 "L1 and U1 are both open (memory)" | not found (no source read states it; none read proves either) | sects. 3, 4 |
| N59.7 "Parity has size rate $2\log m$" | confirmed through K-18 row 2 | sect. 3 |
| N59.8 "One level has size about $b^3$ (Andreev; Håstad 1998; Tal 2014)" | confirmed (K-03a rows Hå-1, Ta-2, DM-4) | sect. 3(d) |
| N59.8 "random restrictions give the factor $b^2$ at every level" | not found for iterates; Ta-1 gives one level for every outer function | sect. 3(d) |
| N58.4 "$D(h)\le m-\log\log m+O(1)$ for arbitrary functions (memory)" | run 1: confirmed as cited only (Wegener p. 97, Gaskov 1978, $+2+o(1)$, basis $B_2$). Run 2: confirmed as a statement read in the full text for the De Morgan basis with negations counted, Lozhkin 1983, Theorem 1, p. 118 (upper bound proved p. 123; one step rests on Gaskov 1978, not opened); in our model through the scout's conversion $D\le D_{\Sigma_0}$ | sects. 4(a), 10 |
| N59.2 "$D(h)\le m+\lceil\log m\rceil$" | confirmed with one to spare (Wegener Thm 4.2: $m+\lceil\log m\rceil-1$) | sect. 4(a) |
| N58.2 (the one-sided bound) | not found; nearest: the fortification lemma of Dinur, Meir | sect. 6 |

## 8. Abstract against full text

- HJKP: the abstract says "convex measures are bounded by $O(n^2)$". The full text gives
  the constant ($\frac98(n^2+n)$ in the 2010 copy, $1.25(n^2+n)$ in the 2009 report) and
  says that convexity is a property of rectangle functions; the bound is on $\mu(S)$ for
  every $n$-dimensional rectangle $S$, and so on what a convex measure can certify for
  $L$.
- Bonet, Buss: the abstract speaks of size $O(n^\alpha)$ for every $\alpha>1$ at log
  depth; the depth constant of Thm 4 is $(3k\ln2)$, which grows as $\alpha\to1$.
- Mihajlin, Sofronova: only the abstract was read; the body was not compared.

## 9. Not verified

- Pages whose formulas I took from the text layer only: HJKP 2010 copy pp. 2, 4 to 6, 8
  to 17 (all but pp. 3 and 7); Bonet, Buss (all); Wegener p. 218 (the value
  $k(B_2)\approx5.13$) and p. 96 (Lemma 4.1); Dinur, Meir rev. 2 p. 30 (Def. 6.5,
  Lemma 6.6); Meir v5 pp. 4, 5, 7, 20, 24, 40; Chukhin, Kulikov, Mihajlin pp. 2 to 7
  (Thm 3, Cor. 2, Thm 7, Lemmas 8, 9); Ignatiev, Mihajlin, Smal p. 1. Mihajlin,
  Sofronova p. 13:1 was read on the page image.
- All statements quoted from the sheets K-02, K-03a, K-03b, K-05, K-05-PA, K-11, K-18:
  their sources were not reread by me.
- The journal versions of HJKP (TCS 2010) and of Bonet, Buss (IPL 1994): not opened.
- Primary sources cited only through others: Razborov 1992 (submodular measures); KKN
  1995 (Thm 3.2 of HJKP); Gaskov 1978; Spira 1971; Khrapchenko 1978/1981; Lee 2007
  (Prop. 6.2 of HJKP).
- Run 2 (sect. 10): Lozhkin 1983 is a scan; read on page images, pp. 113 to 123 and
  125, p. 124 not read; in the proof of Theorem 1 the steps (10), (14), (21) to (23) and
  (25) were not checked, and step (27) rests on Gaskov 1978. Lozhkin 1996: p. 80 only.
  McColl, Paterson 1975 and McColl 1976: OCR text layers of scans only. Lozhkin's lecture
  notes: text layer only; the (7.5) remark is a sketch. Mihajlin, Sofronova revision 2:
  text layer only. The conversions between $D$, $D_{\Sigma_0}$ and the unate basis are
  mine (sect. 10).

## 10. The depth of an arbitrary function in the De Morgan basis (asked in round 1 of the game)

Added in scout run 2 (run 363), on the requests of `notes/k/game/G1-excluder.md`,
part 6, and `notes/k/game/G1-refuter.md`, part 6. The question: an upper bound in print
on $D(h)$ for every $h$ on $m$ bits, over gates $\wedge,\vee$ of fan-in 2, negations at
the inputs only, depth counted in gates (our $D$, Notation). Below, $n$ is the number
of variables, as in the sources.

**Two conventions, and how they relate** (scout's reading, used in every item below).
Several sources count a negation gate as one unit of depth: the basis
$\Sigma_0=\{(x\cdot y,1),(x\vee y,1),(\bar x,1)\}$ of Lozhkin (each element with its
delay). Write $D_{\Sigma_0}$ for that depth. A formula over $\Sigma_0$ becomes a formula
with negations at the inputs, by De Morgan's laws, without a longer path of
$\wedge,\vee$ gates; and a formula in our sense becomes one over $\Sigma_0$ by one level
of $\neg$ above the inputs. So $D_{\Sigma_0}(f)-1\le D(f)\le D_{\Sigma_0}(f)$ for every
$f$. The unate basis $U=B_2\setminus\{\oplus,\equiv\}$ of McColl, Paterson and Wegener
(all fan-in-2 gates $x^{a}\wedge y^{b}$, $x^a\vee y^b$ with literals) gives the same
depth as ours, for the same reason. These conversions are mine; no source read states
them.

### 10(a) Wegener, p. 97: the basis of the cited bounds

Wegener 1987 (ECCC edition), Ch. 4, Sect. 4.4, p. 97 (page image, run 1; the sentence
also checked on the page image by the audit, `ledger/2026-12-14-K-32-auditor-1.md`,
defect 4). The list is introduced by: "By Theorem 4.1 and Theorem 4.2 the Shannon effect
is valid for $B_n$ and the depth of $B_2$-circuits. The trivial upper bound of Theorem
4.2 has been improved several times. We describe the history of these improvements."
Then "the improved bounds on $D(B_n)$": "Spira (71 b): $n+\log^*n$. Muller and Preparata
(71): $n+i$ for $n\le a(i)$. McColl and Paterson (77): $n+1$. Gaskov (78):
$n-\log\log n+2+o(1)$." So, in the book's words, all four are bounds on the depth of
$B_2$-circuits: fan-in 2, all 16 binary gates, depth in gates. The book states no bound
of this list for the De Morgan basis. Of the works on the list, McColl, Paterson was read
in this run in its report version (10(b)); Gaskov 1978 was not found. Lozhkin 1983 (10(b))
states Gaskov's bound for the basis $\Sigma_0$, not for $B_2$: the two citations of the
same paper name different bases.

### 10(b) Primary sources and later papers

| Source | Identifier; copy | Basis; depth; fan-in | Statement, place | Read depth |
| --- | --- | --- | --- | --- |
| Lozhkin, "О глубине функций алгебры логики в некоторых базисах" ("On the depth of functions of the algebra of logic in certain bases"), Annales Univ. Sci. Budapest., Sect. Comput. 4 (1983), 113 to 125; received 20 Dec 1982 (p. 113) | no DOI found (the journal's DOI prefix 10.71352 has no record for this paper; `doi.org/10.71352/ac.04.113` answered 404); open copy on the journal's archive, `https://ac.inf.elte.hu/Vol_004_1983/113_04.pdf` (index page `V_4_index.html`: "Depth of functions of the algebra of logic in certain bases (in Russian), S. A. Lozhkin, Pages: 113–125"); a scan, no text layer; saved | $\Sigma_0=\{E^\&_1,E^\vee_1,E^\neg_1\}$, $E^\&_\lambda=(x\cdot y,\lambda)$, $E^\vee_\lambda=(x\vee y,\lambda)$, $E^\neg_\lambda=(\bar x,\lambda)$ (p. 118); circuits of functional elements; the depth of a chain is the sum of the delays $D_i$ of its elements, the depth of a circuit the largest over its chains (p. 116); a formula of the same depth exists for every circuit (p. 116). So in $\Sigma_0$ a negation costs 1 | **Theorem 1** (p. 118): "Для базиса $\Sigma_0=\{E^\&_1,E^\vee_1,E^\neg_1\}$ $C''_{\Sigma_0}=0$", i.e. relation (2) of p. 114 holds with $C''=0$: $D_{\Sigma_0}(n)=\,]n-\log_2\log_2n+o(1)[$ (the symbol printed "0(1)" in (2); see the typography row), where $]a[$ is the least integer $\ge a$ (p. 114). The upper bound as proved (p. 123): for every $f$ on $n$ variables and $n$ large, a formula $F$ over $\Sigma_0$ with $D_{\Sigma_0}(F)\le\,]n-\log_2\log_2n+\delta''_n[$, $\delta''_n\le\frac{2\log_2\log_2n}{\log_2n}+O\!\left(\frac1{\log_2n}\right)$. The lower bound "follows directly from (9)" (p. 118). Theorem 2 (p. 123): for $\Sigma_1=\{E^\vee_1,E^\neg_1\}$, $C''_{\Sigma_1}=2$. Theorem 3 (p. 125): $C''_{\Sigma_2}=0$, $C''_{\Sigma_3}=2$ for two bases with $\oplus$ | Pages 113 to 123 and 125 on page images (110 to 220 dpi): the introduction, the definitions, Lemmas 1 to 3 (statements), the corollary (9), Theorem 1 with its proof. P. 124 (proof of Theorem 2) not read. Not checked step by step: the bounds (21) to (23) and (25), which the source calls easy ("легко показать", p. 122); the count (14) and (10). **The proof of Theorem 1 uses Gaskov's bound (1) at (27), p. 122**: "в силу (1) можно построить ф. $F^0$ ... $D_{\Sigma_0}(F^0)\le n-b'-\log_2\log_2n+3\le n-2\log_2\log_2n+4$" for the function $f^0$ on fewer variables. So the proof is not self-contained; it rests on Gaskov 1978, which was not opened |
| The same paper, p. 114: what it reports of Gaskov 1978 | reference [1] (p. 125): "Гашков С. Б.: О глубине булевых функций. Проблемы кибернетики, вып. 34, М.: Наука, 1978, с. 265–268" | $\Sigma_0$, as above | "Наиболее точные из этих оценок были получены в [1], где было доказано, что (1) $]n-\log_2\log_2n+o(1)[\;\le D_{\Sigma_0}(n)\le\;]n-\log_2\log_2n+o(1)[+2$" (page image at 220 dpi). So Lozhkin states Gaskov's bound **for $\Sigma_0$**, the De Morgan basis with negation counted, not for $B_2$ (compare 10(a)) | as cited. Gaskov 1978: not opened; no open copy found (queries Q10-2; no identifier) |
| Typography of "$o(1)$" in Lozhkin 1983 | | | Formulas (1) and (2), p. 114, print the symbol as "0(1)" (220 dpi), which does not tell $O$ from $o$. A lower-case italic "$o(1)$" is printed on p. 125 ("$D_{\Sigma_1}(n)\ge\,]n-\log_2\log_2n+o(1)[+2$") and in item 1 of the Corollary on p. 118; item 2 of that Corollary, (9), prints a capital "$O(1)$" (220 dpi). Lozhkin 1996, p. 80, citing this paper, prints "$\pm o(1)$". The upper bound proved on p. 123 has the explicit term $\delta''_n\to0$. Scout's reading: $o(1)$ in (1) and (2). With either reading the upper bound is $n-\log\log n+O(1)$ | page images |
| Lozhkin, "О глубине функции алгебры логики в произвольном полном базисе" ("On the depth of Boolean functions in an arbitrary complete basis"), Vestnik Moskov. Univ. Ser. 1 Mat. Mekh. 1996, no. 2, 80 to 83 | no DOI found; Math-Net.Ru record `mathnet.ru/eng/vmumm1997` (title, author, year, pages match the geodesic.mathdoc.fr record VMUMM_1996_2_a15); full text from `https://www.mathnet.ru/php/getFT.phtml?jrnid=vmumm&paperid=1997&what=fullt&option_lang=eng` (4 pp.); saved | arbitrary finite complete basis $Б$ with delays $T_i>0$; $Б_0=\{\langle xy,1\rangle,\langle x\vee y,1\rangle,\langle\bar x,1\rangle\}$ (p. 80) | p. 80 (page image): $T_Б(n)\le\tau_Бn+O(\log n)$ (1), from Lupanov 1970; $T_Б(n)\ge\tau_Б(n-\log\log n)-o(1)$ (2); "Для базиса $Б_0$ ... оценки (1), (2) сближались рядом авторов (см., например, [2–4]), причем в [4] было доказано, что $T_{Б_0}(n)=\,]n-\log\log n\pm o(1)[$ (3)" (brackets as I read them on the page image at 100 dpi), [4] = Lozhkin 1983 above, [2] = McColl, Paterson 1977, [3] = Gaskov 1978. The paper proves, for every complete basis, $T_Б(n)\le\tau_Б(n-\log\log n)+O(1)$ (4), with $\tau_Б=\min_{k_i\ge2}T_i/\log k_i$ ($\tau_{Б_0}=1$) | p. 80 on the page image; pp. 81 to 83 (the proof of (4)) not read |
| McColl, Paterson, "The depth of all Boolean functions", Univ. of Warwick, Theory of Computation Report CS-RR-007, Aug 1975 | report: WRAP `wrap.warwick.ac.uk/46304` (open; the record gives the journal version as SIAM J. Comput. 6(2), 373 to 380, 1977); journal doi:10.1137/0206026 (Crossref: "The Depth of All Boolean Functions", McColl, Patterson [sic], SIAM J. Comput. 6, 373 to 380, June 1977; match) not opened (no open copy found by Q10-1) | main result: $B_2$, depth in gates; Sect. 5 "Restricted Bases": the unate basis (all of $B_2$ but the two $\oplus$-type functions) | Abstract and Main Theorem (p. 9 of the report): "For all $n$, $n\ge1$, there is a formula scheme with depth $n+1$ which covers $B_n$ over $B_2$." Sect. 5 (pp. 11 to 12): for a basis with one function of each of the $\wedge$-, $\vee$- and $\oplus$-types the construction "can be followed more or less as before ... to achieve depth $n+2$"; for the unate basis, with $p\oplus q$ replaced by $p\wedge\bar q\vee\bar p\wedge q$, "The result is a scheme of depth $n+3$"; for one $\wedge$-type and one $\vee$-type function "we can obtain $n+4$". Conclusion (p. 13): "For a basis of unate functions only, our upper bound is $n+3$." Also Theorem 1 (p. 4): every circuit scheme covering $B_n$ has depth at least $n-1$; open problem (p. 13): whether "$n-$constant" holds without schemes | text layer only (an OCR of a typescript scan, poor); the main theorem's proof skimmed; the unate case is a sketch in the source, no proof printed |
| McColl, *Some results on circuit depth*, PhD thesis, Univ. of Warwick, submitted Oct 1976 | WRAP `wrap.warwick.ac.uk/59627` (open; saved) | $B_2$ and the unate basis $U$ ("the set of mixed-monotone or unate binary Boolean functions", Sect. 1.2, text layer) | Sect. 3.2 (pp. 45 to 47, text layer): "$n-\log\log n-O(1)\le D_{B_2}(B_n)\le n+\log^*n$" (before the improvement), credited to Spira 1971 "over the basis $U$"; then "We now describe a construction which improves the upper bound to $n+1$ and gives an upper bound of $n+3$ for the restricted basis $U$"; p. 53: "The result is a scheme of depth $n+3$ which covers $B_n$ over $U$" (the same sketch as the report; the full proof of the $B_2$ case is referred to McColl, Paterson 1975) | text layer only (OCR of a scan); Sect. 3.2 read; the rest of the thesis not read |
| Lozhkin, *Лекции по основам кибернетики* (lecture notes, Moscow State Univ.), ch. 3 (2017 version) and ch. 2 (2015 version) | lecture notes, no identifier; `mk.cs.msu.ru` (URLs under "Produced" of the hand-in); saved | basis $Б_0=\{\&,\vee,\neg\}$, formulas; depth by (2.2) of ch. 2, p. 16: $q=\max\{q_1,\dots,q_{k_i}\}+1$ for every basis symbol, so $\neg$ counts; "formulas with raised negations" have $\neg$ only above variables (ch. 2, p. 21) | ch. 3, §7, Remark after Theorem 7.1, pp. 56 to 57: with the formula $M_n$ of Lemma 9.2 and depth optimization (ch. 2, Theorem 2.1: $D(\check F)\le\lceil\log(L(F)+1)\rceil+\mathrm{Alt}(F)$ for a formula with raised negations, $L$ counting all gates), the formula $\check F_f$ satisfies "$D(\check F_f)\le n-\log\log n+O(1)$ (7.5)", whence "$D(n)=n-\log\log n\pm O(1)$". Theorem 5.1, (5.15), p. 44: for almost all $f\in P_2(n)$, $D(f)>n-\log\log n-\varepsilon_5(n)$, $\varepsilon_5\to0$; Corollary: $D(n)>n-\log\log n-o(1)$ | text layer; ch. 2 Theorem 2.1 with its proof read; the (7.5) Remark is a sketch in the source (the depth count is not written out) |

Search record for task 1. Web queries, word for word:
- Q10-1. `McColl Paterson "The depth of all Boolean functions" SIAM Journal on Computing 1977 basis depth n+1`
- Q10-2. `Gashkov 1978 "depth of Boolean functions" n - log log n upper bound basis; Lozhkin depth of Boolean functions asymptotics "n - log log n" complete basis De Morgan`
- Q10-3. `mathnet.ru Ложкин 2007 "Синтез формул, сложность и глубина которых не превосходят асимптотически наилучших оценок высокой степени точности"`
- Q10-4. `Ложкин "Лекции по основам кибернетики" глава 2 mk.cs.msu.ru pdf оптимизация формул по глубине "поднятыми отрицаниями" альтернирование`
- Q10-5. `Annales Universitatis Scientiarum Budapestinensis Sectio Computatorica volume 4 1983 Lozhkin depth Boolean functions pdf ac.inf.elte.hu`

Copies tried and how each answered: Gaskov 1978 (Problemy Kibernetiki 34): no copy found by Q10-2 (only reference lists); no identifier. McColl, Paterson, SIAM 1977: the publisher's copy was not requested (a SIAM subscription page; Q10-1 found no open copy of the journal text); the open WRAP report was read instead. Lozhkin 2007, doi:10.3103/S0027132207030047 (Crossref: "Synthesis of formulas whose complexity and depth do not exceed the asymptotically best estimates of high degree of accuracy", Lozhkin, Moscow Univ. Math. Bull. 62, 101 to 107, June 2007), and Gashkov 2007, doi:10.3103/S0027132207030011 ("Remark on minimization of depth of Boolean circuits", Moscow Univ. Math. Bull. 62, 87 to 89): Springer, not opened; the Russian originals were not found on Math-Net.Ru by Q10-3. Lozhkin's survey (Moscow Univ. Math. Bull. 77 (2022), 144 to 153, copy on Jukna's page, opened in scratch): about circuit size, no depth bound. Also opened in scratch from Q10-4 displays: an MSU dissertation file `p.p.63-81.pdf` (recursive circuits; nothing on this question).

### 10(c) The best upper bound for our basis whose proof I read in full

Wegener, Ch. 4, Thm 4.2, p. 97 (page image, run 1): "The depth of each $f\in B_n$ is
not larger than $n+\lceil\log n\rceil-1$", proof by the DNF or CNF with at most
$2^{n-1}$ minterms: minterms in depth $\lceil\log n\rceil$, their disjunction in depth
$n-1$. The proof uses only $\wedge$, $\vee$ of fan-in 2 over literals, so it gives
$D(f)\le n+\lceil\log n\rceil-1$ in our model (scout's reading of the proof's gates).
The bound $D_{\Sigma_0}(f)\le\,]n-\log_2\log_2n+o(1)[$ of Lozhkin 1983 was read with its
proof on page images, but the proof uses Gaskov's bound at one step (10(b)), so it is
not a proof read in full in the sense of the question. The unate bound $n+3$ of
McColl, Paterson is a sketch in the source.

### 10(d) Lower bounds for almost all functions, and their basis

- Wegener, Ch. 4, Thm 4.1, p. 97: "The depth of almost all $f\in B_n$ is at least
  $n-\log\log n-o(1)$"; basis $B_2$ (the sentence quoted in 10(a)).
- Lozhkin 1983, Lemma 3, p. 117 (page image): for almost all $f\in P_2^n$,
  $D_\Sigma(f)\ge D_n=\tau_\Sigma(n-\log_2\log_2(n\cdot2C_{1,\Sigma}))$, for every basis
  $\Sigma$ with $\tau_\Sigma=\min_{k_i\ge2}D_i/\log_2k_i$ ($C_{1,\Sigma}$ the constant of
  Lemma 2); Corollary, p. 118 (220 dpi): item 1, $D_\Sigma(n)\ge\tau_\Sigma(n-\log_2\log_2n+o(1))$;
  item 2, (9), $D_\Sigma(n)\ge\,]\tau_\Sigma(n-\log_2\log_2n+O(1))[$ "if all elements of
  the basis have an integer as depth" (capital $O$ as printed). For $\Sigma_0$,
  $\tau=1$. Basis: any, in particular $\Sigma_0$.
- Lozhkin 1996, (2), p. 80: $T_Б(n)\ge\tau_Б(n-\log\log n)-o(1)$, as a known bound.
- Lozhkin, lecture notes ch. 3, Thm 5.1 (5.15), p. 44: almost all $f$ have
  $D(f)>n-\log\log n-\varepsilon_5(n)$; basis $Б_0$, $\neg$ counted.
- McColl thesis, p. 45 (text layer): "$n-\log\log n-O(1)\le D_{B_2}(B_n)$".
- In our model (scout's conversion above): almost all $h$ on $m$ bits have
  $D(h)\ge m-\log\log m-1-o(1)$.

**Seed check, N58 claim 4.** The seed took from memory "$D(h)\le m-\log\log m+O(1)$ for
arbitrary functions". In print, for the basis $\Sigma_0$ ($\wedge,\vee,\neg$ of delay 1,
negations counted): $D_{\Sigma_0}(n)=\,]n-\log_2\log_2n+o(1)[$, Lozhkin 1983, Theorem 1,
p. 118, with the upper bound of p. 123 (statement and proof read on page images; the
proof rests at one step on Gaskov 1978, not opened); Gaskov 1978 as cited by Lozhkin
1983, p. 114 ($+2$ in the upper bound; basis $\Sigma_0$); Wegener p. 97 cites Gaskov as
$n-\log\log n+2+o(1)$ for $B_2$. Since $D\le D_{\Sigma_0}$ (scout's conversion), the
seed's bound holds in our model, with additive term $o(1)$ inside a ceiling: **confirmed
as a statement read in the full text** (Lozhkin 1983, Thm 1). The two readings of
`G1-excluder.md`, part 3 (ii): the ingredient that it names as missing for "the saving
is $O(1)$", $D(h)\le m-\log\log m+O(1)$ in De Morgan depth, is in print (above). Whether
claim 4 then saves $O(1)$ is the builder's inference (Corollary A.8 of the annex), not a
statement of a source; and the proof of Theorem 1 was not checked at every step. So the
question is **not settled by a source read in full**: what is settled is the bound, as
a printed theorem.
