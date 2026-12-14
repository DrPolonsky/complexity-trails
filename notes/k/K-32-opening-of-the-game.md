# K-32. The opening of the game: prior art for N58 and N59

Scout run 1 of 14 Dec 2026 (run 334 on the board). Status claimed: see the hand-in
`ledger/2026-12-14-K-32-scout-1.md`. A prior-art note with one section per item of the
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
| Hrubeš, Jukna, Kulikov, Pudlák, "On convex complexity measures" | doi:10.1016/j.tcs.2010.02.004. Crossref: same title; authors Hrubeš, Jukna, Kulikov, Pudlák; Theoret. Comput. Sci. 411(16-18), 1842 to 1854, March 2010; Crossref records the Elsevier open-archive user licence on the version of record from 2014-03-28. Match | (a) ECCC TR09-040, received 20 Apr 2009, published 6 May 2009; no revision listed on the ECCC page; file metadata CreationDate 2009-05-06; 18 pp. Opened, saved. (b) Author copy on Pudlák's page `www.math.cas.cz/~pudlak/measures.pdf`, "Preprint submitted to Elsevier January 8, 2010" (its p. 1); file CreationDate 2010-01-08; 19 pp. The live page and the Czech web archive copy answered 403; opened through the Wayback snapshot of 1 Apr 2011; saved. (c) Journal version, 2010: not opened (no scripted open copy found; the Wayback API has no snapshot of the ScienceDirect PDF) | (b), the latest open version. **Read in full** in the text layer (all sections, the open problems and the reference list; the appendix, the proof of Lemma 5.3, skimmed). On page images: pp. 3 and 7 of (b); pp. 5 and 6 of (a). |
| Bonet, Buss, "Size-depth tradeoffs for Boolean formulae", Inform. Process. Lett. 1994 | doi:10.1016/0020-0190(94)90093-0. Crossref (bibliographic search): same title; Bonet, Buss; Inform. Process. Lett. 49, 151 to 155, Feb 1994. Match. (The author page prints the volume as "11"; Crossref gives 49.) | author copy on Buss's page (`mathweb.ucsd.edu/~sbuss/ResearchWeb/fmlarestructure/paper.pdf`), dated "July 3, 2002" on its p. 1, 9 pp.; journal version not opened | author copy; Sects. 1 and 2 (Theorems 2, 4, 5 with proofs) in the text layer; no page image |
| Wegener, *The Complexity of Boolean Functions*, Wiley-Teubner 1987 | a book; no DOI or arXiv identifier; the ECCC online edition held as `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (as in sheets K-11 and K-18). PDF page = book page + 11 | one edition | Ch. 4, Sect. 4.4, pp. 96 to 98 (pp. 97, 98 on page images); Ch. 7, Sect. 7.1, pp. 218 to 220 (pp. 219, 220 on page images; p. 218 in the text layer only) |

Held copies of `sources/pdf/` read in this run at the places named in sects. 5 and 6;
identifiers resolved again on 14 Dec 2026:

| Source | Identifier; registry record | Copy read |
| --- | --- | --- |
| Meir, "Toward better depth lower bounds: a KRW-like theorem for strong composition" | arXiv 2306.00615: same title, Or Meir, v1 1 Jun 2023, latest v5 updated 12 Feb 2025; journal doi:10.1137/23M158615X (Crossref: same title, Meir, SIAM J. Comput., online 5 Sep 2025). Match | ECCC TR23-078 rev. 5 (held; K-03b records it with arXiv v5); journal not opened (K-03b: no open copy) |
| Dinur, Meir, "Toward the KRW composition conjecture: cubic formula lower bounds via communication complexity" | doi:10.1007/s00037-017-0159-x (Crossref: same title, Dinur, Meir, computational complexity, online 27 Jul 2017). Match | ECCC TR16-035 rev. 2 (held; versions in K-03a sect. 0.3) |
| Chukhin, Kulikov, Mihajlin, "Toward better depth lower bounds: strong composition of XOR and a random function" | arXiv 2410.10189: same title and authors, v1 14 Oct 2024, latest v3 29 Jan 2025. Match | arXiv v3 (held) |
| Mihajlin, Sofronova, "A better-than-$3\log n$ depth lower bound for De Morgan formulas with restrictions on top gates" | doi:10.4230/LIPIcs.CCC.2022.13 (DataCite: same title, Mihajlin, Sofronova, 2022). Match | LIPIcs (held), p. 13:1 |
| Raviv, "Truth table minimization of computational models" | arXiv 1306.3766: same title, Netanel Raviv, v1 17 Jun 2013, only version. Match | arXiv v1 (downloaded in this run), sect. 3.1.3, p. 23 (page image), and the reference [Khr78] (text layer) |
| Ignatiev, Mihajlin, Smal, "Super-cubic lower bound for generalized Karchmer-Wigderson games" | ECCC TR22-016 (ECCC page: same title and authors; revision 1 of 6 Dec 2022) | rev. 1 (held), p. 1 and the term search of sect. 5 |

Not opened, for the owner: the journal version of Hrubeš and others (TCS 2010);
Razborov 1992, "On submodular complexity measures" (named by Hrubeš and others as [15];
not searched for an open copy in this run); Karchmer, Kushilevitz, Nisan 1995 (as in
K-11: not opened); Gaskov 1978, "The depth of Boolean functions", Probl. Kibernet. 34
(cited by Wegener; no identifier; not searched); Khrapchenko 1978, "On a relation
between the complexity and the depth", Metody Diskretnogo Analiza 32, 76 to 94 (as
cited by Raviv; the constant 1.73) and "Krapchenko (81)" (as cited by Wegener): no
identifier; the web queries of sect. 2 found no copy; Wu, ECCC TR23-151 rev. 1, and Hirahara, ECCC TR17-092 (named in
search displays only); a set of slides "On convex complexity measures" on an IAS page
(`www.ias.edu/.../phrubes_on_convex_complexity_measures.pdf`, display only, not opened).

## 1. Item (i), N59 claim 5: the ceiling of convex measures

**Source.** Hrubeš, Jukna, Kulikov, Pudlák (HJKP), author copy of 8 Jan 2010 (version
(b) above). Places are pages of that copy unless said.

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
  $r_i\in[0,1]$ and $\chi_R=\sum_ir_i\chi_{R_i}$ (p. 4).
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
  Laplante, Lee and Szegedy proved a little more: $SA(f)^2\le n^2$." ($SA=\mathrm{sumPI}$,
  p. 16.)
- **Polynomial measures** $\mu(R)=w(R)^k/|R|^{k-1}$ (Sect. 5). Thm 5.2 (p. 12): for
  $k\ge2$, $w$ subadditive, and either $w\ge0$ or $k$ an integer, and $\mu$ normalized:
  $\mu(S)\le n^2$ if $k=2$; $\mu(S)=O(n)$ if $k>2$. Sect. 5.1 (p. 11): for $1\le k<2$
  and $w$ subadditive and non-negative, polynomial measures "can give exponential lower
  bounds" (with $w=L(R)$).

**What the source says of subadditive, submodular and LP measures, with the place.**

- Subadditive measures in general are not bounded: "$L$ is a formal complexity measure,
  hence we are not losing anything by using formal complexity measures" (p. 2);
  "every rectangle measure is a polynomial measure of degree one. This shows that
  polynomial measures can in principle give exponential lower bounds" (Sect. 5, p. 10).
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
(b) "Any non-negative linear combination". Thm 5.2: (b) adds the hypotheses "either
$w(R)$ is nonnegative, or $k$ is an integer" and "normalized" (text layers). The
journal version: not determined.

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
K-11 (audited-pass, run 288); K-18 (audited-pass, run 280); K-03a (audited-pass, run
208); K-03b (audited-pass, run 236); the prior-art sheet `notes/k/K-05-prior-art.md`
(K-05-PA; pass on its third audit, `ledger/2026-12-09-K-05-auditor-3.md`, under the
ruling `2026-12-09-K-05-chair-1.md`: "sourced" for the statements read, LLS with the
wording "version read: the preprint"); the K-05 note (**proved** by the ruling
`2026-12-09-K-05-chair-2.md` for the statements listed there; "the lemma on adversary
bounds stays derived").

### 3(a) A rate above $2\log m$ for the iterated composition of one kernel

**No source found** after a search under: "iterated composition" with "formula size" and
"super-quadratic"; "Andreev function" with "iterated", "recursive" and "composed with
itself"; "self-composition" with "KRW" (web queries Q3a-1, Q3a-2 below); and in the
repository: K-18 sect. 3 (its own search for "iterat", "self-compos", "adversary",
"recursive maj", "$f^{(k)}$", "$U_{k,n}$" in K-02, K-03a, K-03b, K-05, M-07, M-08 and the
text layers of Wegener, LLS, HLS, GTT, Ueno). This row is a search record and stays open.

Nearest printed passages:

- K-18, sect. 2 (audited): "No kernel is known whose factors stay away from 2 as
  $m\to\infty$": **not found** there; "no sheet states it, and no source read states the
  contrary."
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
  "multipl", "iterat"; this run's HJKP (full text). What is printed nearby:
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
    "We have not yet been able to show the upper bound"); LMRSS 2011 Lemmas 5.1, 5.2,
    p. 11 (both directions for Boolean $g$); HLS 2007 Thm 7, p. 10:
    $L(f)\ge(\mathrm{ADV}^\pm(f))^2$.
  - maxPI: "no composition statement in the sources read" (K-05-PA row B7).

### 3(c) The ceiling of such measures for a rate

- HJKP (this run, sect. 1 above): convex rectangle measures are at most
  $\frac98(n^2+n)$. Their Prop. 6.2 (p. 16): the rectangle function $\sigma_A$ is convex
  for every matrix $A$; $SA(f)=\mathrm{sumPI}(f)$ is a maximum over $A$ of normalized
  values of $\sigma_A$ (p. 16); hence "$SA(f)^2\le9/8n^2$", and LLS proved
  "$SA(f)^2\le n^2$" (p. 17).
- LLS Lemma 33 (K-05-PA 2.6): $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$ for total $f$;
  LLS sect. 6.1, p. 10: the bounds of Khrapchenko's method, Koutsoupias' method and
  Håstad's lemma are at most $s_0(f)s_1(f)$; Schürfeld: Khrapchenko's method gives at
  most $C_0(f)C_1(f)$. HLS 2007 p. 2: $\mathrm{ADV}\le\sqrt{C_0C_1}$; sect. 7.2: $\mathrm{ADV}^\pm$
  breaks that barrier. GTT p. 35:2: "Khrapchenko's method cannot give larger than
  quadratic lower bounds." FMT Remark 7.8: $\mathrm{Adv}_s(f)\le n$.
- K-05 note, Lemma A (derived, by the ruling): for $\mu\in\{\mathrm{sumPI},\mathrm{ADV}\}$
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

**Seed check, N59 claims 6 to 8** (only the sentences that cite print).

- Claim 6, "To the knowledge of the analysis session L1 and U1 are both open (memory)":
  for L1, no source found that proves it (3(a)); for U1, see sect. 4. No source read
  calls either open in these words: **not found**.
- Claim 7, "Parity has size rate $2\log m$": confirmed through K-18 row 2 (Wegener
  Thm 8.2, Khrapchenko, $L(\oplus_N)\ge N^2$; $\oplus_m^{\diamond k}=\oplus_{m^k}$, GTT
  p. 35:9). "Every proved lower bound on a rate that the analysis session knows is at
  most $2\log m$": not a statement about print; the sources read here give none above
  (3(a)).
- Claim 8, "One level has size about $b^3$ up to lower-order factors (memory: Andreev's
  function; Håstad 1998; Tal 2014)": **confirmed** with $n=b\log b$ inputs: Ta-2,
  Hå-1, DM-4 above (K-03a). Scout's remark: the cubic is in the number of inputs $n$ of
  Andreev's function; for $h=g\diamond\oplus_b$ on $m=b\log b$ bits, Ta-1 gives
  $L(h)=\Theta(L(g)\,b^2)$, which is $b^{3-o(1)}$ when $L(g)\ge b^{1-o(1)}$; the
  bound $L(g)$ for a hardest $g$ on $\log b$ bits is not recorded in this note (GTT
  p. 35:6 cites "at least $\frac n{2\log\log n}$ [15]", K-05-PA 2.8). "The argument by
  random restrictions gives the factor $b^2$ at every level": **not found** in print
  for iterates; Ta-1 gives it at one level for every outer function.

Web queries for item 3, word for word:
- Q3a-1. `iterated composition Boolean function formula size lower bound super-quadratic per level "iterated" KRW "f^{\circ k}" OR "f^k" De Morgan formula`
- Q3a-2. `"Andreev" function composed with itself OR iterated OR recursive formula lower bound "n^{3k}" OR "per level" shrinkage composition depth "3 log"`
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
  268, per Wegener's references) was not opened. Basis of the four cited bounds: not
  stated on p. 97 beyond the section title; scout's reading: $B_2$.

**Seed check.** N58 claim 4, "$D(h)\le m-\log\log m+O(1)$ for arbitrary functions
(memory)": **confirmed as cited** (Wegener p. 97, Gaskov 1978, $B_2$, $+2+o(1)$); the
primary source not read; whether it holds with negations at the leaves only (our model)
is not stated there. N59 claim 2, last inequality "$D(h)\le m+\lceil\log m\rceil$":
confirmed with one to spare, Thm 4.2: $m+\lceil\log m\rceil-1$.

### 4(b) An upper bound on $D(h^{\diamond k})$ below $k\,m$ minus a growing term, for every $h$

**No source found** that states such a bound for compositions. Searched under:
"composition" with "upper bound" and "KRW"; "$D(f\circ g)$ less than $D(f)+D(g)$";
"saving" with "every function"; "Gashkov" with "composition" (web query Q4b-1); and in
the repository: K-02 (KRW 1995: the upper bounds for the universal relation, p. 9,
"stated without proof" per K-18), K-18 sect. 2, K-05-PA row B6 (EIRS p. 3: the upper
bound $kd+O(d)$ for the composition relation of $d$ functions on $k$ bits, a relation,
above $k$ per level). This row is a search record and stays open.

Scout's reading, not printed as one statement: N4 ($D(f\diamond g)\le D(f)+D(g)$, derived
in the seeds) with Gaskov's bound as cited gives, for every $h$ on $m$ bits and every
$k$, $D(h^{\diamond k})\le k\,(m-\log\log m+2+o(1))$. That is below $k\,m$ by a term
that grows with $m$, but it is $m-o(m)$ per level, not $(1-\varepsilon)m$ (rung U1). It
rests on a bound read only as cited.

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
| de Rezende, Meir, Nordström, Pitassi, Robere, journal; row dR-3 of K-03b (audited) | **semi-monotone composition** $U_m\diamond mKW_g$: the outer relation is the universal relation with the promise $a\ne b$; the inner game is monotone | $\log L(U_m\diamond mKW_g)\ge m+\Omega(NS_{\mathbb F_2}(\phi)\cdot t)$ under an injective reduction from a lifted CNF (K-03b, dR-3) | a restriction of the relations (monotone inner, universal outer), not of messages |
| Mihajlin, Smal, CCC 2021, Def. 20 and Lemma 46 (rows MS-2, MS-13 of K-03b); Meir v5, Def. 2.31, p. 24 (this run, text layer) | **XOR-composition** $U_n\boxplus KW_g$; **half-duplex** and **partially half-duplex** protocols: Def. 2.31 (Meir, credited to [MS21, Lemma 32]): inputs of the form $(g_A,x)$, $(g_B,y)$; a half-duplex protocol is partially half-duplex if on every input with $g_A=g_B$ "all the rounds in the execution ... are classical" | some $g$ with $CC(U_n\boxplus KW_g)\ge1.5n-O(\log n)$ (MS-2); every partially half-duplex protocol for $U_n\boxplus MUX_n$ has depth at least $\frac32n-O(\log n)$ (MS-13) | a change of the communication model (half-duplex rounds), used as a device to get hard $g$; not a restriction of what a message depends on |
| Meir v5, Thm 3.9 (row Me-3 of K-03b) | partially half-duplex protocols for $KW_f\circledast MUX_n$ | for every $\gamma$-live transcript $\pi_1$: cost at least $|\pi_1|+n-O(\log(mn))$ | as above |
| Mihajlin, Sofronova, CCC 2022, LIPIcs.CCC.2022.13, abstract (held copy, text layer) | De Morgan formulas with "$(2\alpha-\varepsilon)\log n$ layers of AND gates at the top"; for the composition $f(g(x)\oplus y)$: "(2α−ε)n layers of AND gates at the top" | a modification of Andreev's function is not computable by depth $(3+\alpha-\varepsilon)\log n$ De Morgan formulas with that restriction, "for any $0<\alpha<\frac15$ and any constant $\varepsilon>0$" (abstract, p. 13:1, page image); the main tool is "a weak variant of Karchmer-Raz-Wigderson conjecture" for $f(g(x)\oplus y)$ (same place). Theorems in the body not read | a restriction on **who speaks** in the first rounds (in KW terms, scout's reading: AND gates are one player's moves), not on what a message depends on; it is the nearest to GA-3 (a first phase of one player) |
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
  relation and most functions via effective restriction", not opened in this run; an
  ECCC 2023 report on a universal relation and a multiplexor "in the partially
  half-duplex model", named in a display only, not identified).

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
  general rectangles). This agrees with N58 claim 3 (both sides restricted) as a
  remark; it is not a source for the generic case.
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
| N59.5 "A convex formal complexity measure is at most of order $N^2$ on $N$ variables (Hrubeš and others 2010)" | corrected: convex **rectangle** measures; $\mu(S)\le\frac98(N^2+N)$ (Thm 3.5, author copy 2010, p. 7); $1.25(N^2+N)$ in ECCC TR09-040, p. 6; $4N^2$ via KKN (Thm 3.2) | sect. 1 |
| N59.5 "So no such measure gives a rate above $2\log m$" | not found in the source (an application) | sect. 1 |
| N59.3 "$\delta(h)\le c\lambda(h)$ ... by balancing" | confirmed for some constant (Wegener Ch. 7 Thm 1.1; Bonet, Buss Thm 2: $2\log_{3/2}2\approx3.42$) | sect. 2 |
| N59.3 "a constant $c<2$" | found as cited only: $c=1.73$, Khrapchenko 1978 as cited by Raviv, arXiv 1306.3766 v1, sect. 3.1.3, p. 23; primary not opened | sect. 2 |
| N59.6 "L1 and U1 are both open (memory)" | not found (no source read states it; none read proves either) | sects. 3, 4 |
| N59.7 "Parity has size rate $2\log m$" | confirmed through K-18 row 2 | sect. 3 |
| N59.8 "One level has size about $b^3$ (Andreev; Håstad 1998; Tal 2014)" | confirmed (K-03a rows Hå-1, Ta-2, DM-4) | sect. 3(d) |
| N59.8 "random restrictions give the factor $b^2$ at every level" | not found for iterates; Ta-1 gives one level for every outer function | sect. 3(d) |
| N58.4 "$D(h)\le m-\log\log m+O(1)$ for arbitrary functions (memory)" | confirmed as cited (Wegener p. 97, Gaskov 1978, $+2+o(1)$, basis $B_2$); primary not read | sect. 4(a) |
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
