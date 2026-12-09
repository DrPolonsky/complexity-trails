# M-08. Prior art for seeds S-D and S-pad (`e2/STATE.md`, N15)

Scout run of 9 Dec 2026 (run 1). A search for what is in print, before the builder run
of M-08 (rule 2 of the rules added for expedition 2). Status claimed: sourced for the
statements of Sections 2 to 4, with the version read and the read depth per source in
Section 0; derived for the comparison table of Section 5. Nothing here is audited.

Conventions. "Scout's remark" or "scout's reading" marks a reading of this scout; it is
unaudited, and it is marked at each place where it is used. Quotation marks stand only
around a source's own words. A statement that a source makes about another paper is
marked "as the paper reports" and is not sourced here. "Image" means the formula was
read on a page image; "text" means it was read in extracted text only (see Section 7).

Abbreviations, used only in this sheet:

- **Hå86**: Håstad, "Almost optimal lower bounds for small depth circuits".
- **HåT**: Håstad, "Computational limitations for small-depth circuits" (thesis / book).
- **OS18**: Oliveira, Santhanam 2018, "Hardness magnification for natural problems".
- **AHM08**: Allender, Hellerstein, McCabe, Pitassi, Saks 2008, "Minimizing disjunctive
  normal form formulas and $AC^0$ circuits given a truth table".
- **IMP11**: Impagliazzo, Matthews, Paturi, "A satisfiability algorithm for $AC^0$".
- **Te20**: Tell 2020, "On implications of better sub-exponential lower bounds for AC0"
  (an exposition).
- **LSTU26**: Loff, Sherif, Talebanfard, Ugazio 2026, "The Switching Lemma shows what the
  Switching Lemma cannot prove: an unconditional natural-proofs barrier".
- **CLMZ26**: Chukhin, Li, Mihajlin, Zhong 2026, "Breaking the parity barrier for
  constant-depth circuits".
- **LZ26**: Li, Zhong 2026, "Short point lists for CNFs and stronger constant-depth
  circuit hardness".
- **GKW**: Golovnev, Kulikov, Williams, "Circuit depth reductions".
- **Vi09**: Viola 2009, "On the power of small-depth computation" (a survey).
- **We87**: Wegener 1987, "The complexity of Boolean functions" (book).
- **CJW19**: Chen, Jin, Williams 2019, "Hardness magnification for all sparse NP
  languages".
- As in the audited sheets: **AK10** Allender, Koucký 2010; **LW13** Lipton, Williams
  2013; **MMW19** McKay, Murray, Williams 2019; **CJW20** Chen, Jin, Williams 2020;
  **OPS21** Oliveira, Pich, Santhanam 2021; **CHOPRS22** Chen, Hirahara, Oliveira, Pich,
  Rajgopal, Santhanam 2022.

## 0. Identification and versions

Every identifier below was resolved on 9 Dec 2026 at its registry (Crossref API, arXiv
abstract page, ECCC landing page). Title, first author and year were compared and match
unless the row says otherwise.

| Source | Identifier and what it resolves to | Versions found | Version read | Read depth |
| --- | --- | --- | --- | --- |
| Hå86 | doi 10.1145/12130.12132: Crossref "Almost optimal lower bounds for small depth circuits", J Hastad, Proc. 18th STOC (STOC '86), pp. 6-20, 1986. The seed identifier of Appendix D resolves and matches | (1) STOC 1986, pp. 6-20: ACM Digital Library; not opened. (2) A later text: Adv. Comput. Res. 5:143-170, 1989, as CLMZ26's reference [Hås89] reports; no identifier found; not opened. (3) Author copy on the KTH page, `people.kth.se/~johanh/largesmalldepth.pdf`, 19 pp.; file metadata CreationDate 2011-01-05 (date of the PDF, not of the text). It says on p. 1: "Essentially this paper has been published in Advances for Computing", and on p. 3 that "An earlier version of this paper appeared in [H1]", [H1] being STOC 1986, pp. 6-20 | (3), the KTH author copy. Scout's reading: it is the text of version (2), by its own p. 1 and p. 3; not compared with (2), which was not opened | sections: §1 (pp. 1-3), §2.1, §4 (pp. 10-11: Theorems 1-3, Remark 6, Corollary), §6 and the references; §3 and §5 not read |
| HåT | MIT DSpace handle 1721.1/150504: "Computational limitations for small depth circuits", Ph.D. thesis, MIT, Department of Mathematics, 1986 (as a search display showed the record; the record page and its 17 MB scan were not opened). Book: MIT Press, 1987, as Te20 [Hås87] reports; Hå86 [H2] gives "MIT Press, 1986" | (1) MIT thesis 1986 (DSpace scan): not opened. (2) MIT Press book 1987: no open copy found; not opened. (3) Author copy `www.csc.kth.se/~johanh/thesis.pdf`, 83 pp., no title page, metadata CreationDate 2011-01-05 | (3). Which of (1) and (2) it reproduces: not determined | sections: Ch. 1 opening, Ch. 2 §2.1-2.4 (pp. 11-15), Ch. 5 §5.1-5.3 (pp. 35-38) |
| OS18 | As in sheet `notes/m/M-04-magnification-sheet-1.md`, Section 0.1 (doi 10.1109/FOCS.2018.00016; ECCC TR18-139) | as M-04 records | ECCC TR18-139, held at `sources/pdf/` | Lemma 14 (p. 13, image); Theorem 18 with its proof sketch (pp. 16-17, text) |
| AHM08 | doi 10.1137/060664537: Crossref "Minimizing Disjunctive Normal Form Formulas and $AC^0$ Circuits Given a Truth Table", Allender, Hellerstein, McCabe, Pitassi, Saks, SIAM J. Comput. 38, pp. 63-84, Jan 2008 | (1) ECCC TR05-126, 5 Nov 2005 (ECCC lists four authors, without Pitassi, as a search display showed); opened; its extracted text is garbled, and whether it contains Lemma 8.1 was not determined. (2) CCC 2006, doi 10.1109/CCC.2006.27 (Crossref, pp. 237-251); not opened. (3) SICOMP 2008; publisher text not opened. (4) Author copy `www.cs.toronto.edu/~toni/Papers/mindnf.pdf`, 21 pp., five authors, SICOMP-style running heads and AMS classification | (4). Scout's reading: a preprint of (3); not compared with (3) | Section 8 opening and Lemma 8.1 with its proof (p. 16, image) |
| IMP11 | arXiv 1107.3127: "A Satisfiability Algorithm for AC$^0$", Impagliazzo, Matthews, Paturi; v1 15 Jul 2011, the only version listed. Conference: doi 10.1137/1.9781611973099.77, Crossref, Proc. 23rd SODA, pp. 961-972, 17 Jan 2012 | arXiv v1 (title page dated "January 2011"); SODA 2012 not opened | arXiv v1 | p. 15, the last paragraphs of Section 4 (image) |
| Te20 | No DOI and no arXiv identifier. Listed on the author's expositions page `sites.google.com/site/roeitell/Expositions` as "ac0.pdf", dated 2020.04.10, served from Google Drive; also listed as Oded Goldreich's choice Nr. 286 (`wisdom.weizmann.ac.il/~oded/MC/286.html`) | one version found; file metadata CreationDate 2020-04-10 | the Google Drive file, 6 pp., dated "April 10, 2020" on p. 1 | sections: §1 and §2 up to the proof of Theorem 6 (pp. 1-6); §3 and the end of the references not read. Pp. 3-4 on images |
| LSTU26 | arXiv 2606.12631: title as above; Loff, Sherif, Talebanfard, Ugazio; v1 10 Jun 2026, the only version listed | arXiv v1; no other version found | arXiv v1 | abstract; §1, p. 3 (image). Unrefereed preprint |
| CLMZ26 | ECCC TR26-248, Revision 1, 2 Dec 2026: "Breaking the Parity Barrier for Constant-Depth Circuits", Chukhin, Li, Mihajlin, Zhong | (1) TR26-248 as posted before Revision 1, cited in Revision 1 as [Chu26] with N. Chukhin as sole author; per Revision 1 §1.5 it proved Theorem 1.1 with the exponent $(n\log n/\log\log n)^{1/(d-1)}$; not opened. (2) Revision 1; opened | Revision 1 | abstract; §1.1-1.2 (pp. 1-4; p. 4 = printed p. 2, image); §1.5 opening (text). Unrefereed |
| LZ26 | arXiv 2610.27127: "Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness", Li, Zhong; v1 19 Oct 2026, the only version listed | arXiv v1 | arXiv v1 | abstract; Theorems 1.1 and 1.3 (text only). Unrefereed |
| Korten 2026 | arXiv 2609.38677: "Top-Down Lower Bounds for All Depths", Oliver Korten; v1 30 Sep 2026 | v1 only | none | abstract only |
| Kardeş, Rossman 2026 | arXiv 2609.01759: "On Top-Down and Local Lower Bounds for AC$^0$ Circuits"; v1 1 Sep 2026 | v1 only | none | abstract only |
| Wesonga 2026 | arXiv 2609.24188: "Formalizing PARITY Circuit Lower Bounds in Lean"; v1 21 Sep 2026 | v1 only | none | abstract only |
| GKW | arXiv 1811.04828: "Circuit Depth Reductions", Golovnev, Kulikov, Williams; v1 12 Nov 2018, v2 13 Dec 2018, v3 10 Apr 2019, v4 7 Dec 2020. Conference version (ITCS 2021, as CLMZ26 [GKW21] reports): identifier not resolved | v1 to v4; only v4 opened | v4 | Section 2.6, Theorem 2.1 (printed p. 8, image) |
| Valiant 1977 | doi 10.1007/3-540-08353-7_135: Crossref "Graph-theoretic arguments in low-level complexity", Valiant, MFCS 1977, LNCS 53, pp. 162-176, 1977. This resolves the "to locate" item of Appendix D | one version | not opened (Springer; no open copy found) | none; reported only through GKW, CLMZ26, LSTU26, Te20 |
| Vi09 (Viola, "On the power of small-depth computation") | doi 10.1561/0400000033, FnTTCS 5(1):1-72, 2009, as CLMZ26 [Vio09] reports and a search display showed (now publishers page, publication date 24 Nov 2009); the doi was not resolved at Crossref in this run | (1) FnTTCS 2009, publisher text not opened. (2) Author copy `www.ccs.neu.edu/~viola/papers/shallow.pdf`, 59 pp., dated "November 12, 2009" with "Very slight updates to Chapter 1 made on: May 24, 2016" | (2). Whether the Chapter 1 passage below is in (1): not determined | Chapter 1, p. 6 (image); Chapter 3 opening and Theorem 25 (pp. 32-33, text) |
| We87 | held at `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (Wegener's book as served by ECCC) | one | the held file | Ch. 11 §11.2-11.3 (pp. 321-326; p. 325 image) |
| CJW19 | As in sheet `notes/m/M-05-magnification-sheet-2.md`, Section 0 (doi 10.1109/FOCS.2019.00077; ECCC TR19-118) | as M-05 records | FOCS 2019 published text (IEEE CS open copy), held | p. 1248, "Reminder of Theorem I.1" and its proof, the Circuit case (image); the same passage in ECCC TR19-118 (text) |

## 1. Passages in the audited sheets that bear on the rows

Searched: `notes/m/M-01` to `M-06` and `notes/k/K-03a`, for the words Håstad, Valiant,
pad, padding, depth reduction, switching, $1/(d-1)$, unbounded fan-in, sub-exponential.

| Sheet, place | Passage as the sheet records it | Row it bears on |
| --- | --- | --- |
| M-01, Section 5, row "PARITY, $\mathsf{AC}^0$" | Allender, Koucký report (p. 3) for PARITY in $\mathsf{AC}^0$, depth $d$: $2^{\omega(n^{1/(d-1)})}$, "nearly optimal", citing Håstad 1988 (MIT Press); basis, size measure and uniformity not stated | S-D (c). Scout's remark: the sheet prints $\omega$ in the exponent; the primary texts read here print a lower bound with a constant factor (Section 4.1). Whether Allender, Koucký print $\omega$ or $\Omega$ was not checked in this run |
| M-04, row OS-5 | OS18 Thm 2 = Thm 18: there is $k\ge1$ such that if for every $d\ge1$ some $\varepsilon_d>0$ gives $(1,1-\delta)$-MCSP$[n^k]\notin\mathsf{AC}^0_d[N^{1+\varepsilon_d}]$, $\delta=n^{-k}$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | S-D (b): a consequence for $\mathsf{NC}^1$ drawn from constant-depth lower bounds. Its proof sketch uses OS18 Lemma 14 (Section 2.1 below), which M-04 does not record |
| M-04, row OS-16 | OS18 Thm 7 = Thm 33: $k$-Vertex-Cover, $\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$ for every $d$ implies $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | S-D (b), as for OS-5 |
| M-05, Section 13, seed row "$\mathsf{NC}^1$ against $\mathsf P$; any function in $\mathsf P$; unbounded fan-in depth $d$, size" | "not found in the three papers" (MMW19, CJW19, CJW20) | S-D (b): a search of three papers, not of the literature |
| M-05, rows J-1 to J-7 | CJW19 Thm I.1, items 1-7, with its restatement on p. 1248 | S-pad. M-05 does not record the sentence "Moreover, the converse of each item above also holds, except for the last two" nor its proof by padding (Section 4.2 below) |
| M-03, "What the paper says on small depth" | Lipton, Williams p. 1 report Allender, Koucký: an $n^{1+\varepsilon}$ lower bound against a constant-depth class implies every polynomial lower bound against that class (as the paper reports) | S-pad, the reading only: an amplification of the same shape, obtained by self-reduction, not by padding (scout's remark) |

No passage on a depth reduction from logarithmic to constant depth, and none on padding
for formula size, was found in these sheets.

## 2. S-D (a): depth reduction from depth $c\log n$ to constant depth

### 2.1 OS18, Lemma 14 (ECCC p. 13, image)

Credited by the paper as "Folklore; cf. [AHM+08, Lemma 8.1]". No proof is given.

- Hypotheses: $\{C_n\}_{n\in\mathbb N}$ a sequence of Boolean circuits of fan-in two over
  $n$ input variables, of depth $D=O(\log n)$; $d\ge2$ a constant.
- Conclusion: there is a sequence $\{D_n\}$ of depth-$d$ $\mathsf{AC}^0$ circuits of size
  $2^{n^{O(1/(d-1))}}$ such that $D_n$ computes the same function as $C_n$ for each $n$.
- Model (p. 13): size is the number of gates. Basis of the fan-in-two circuits, and
  whether negations count in depth: not stated in the source.
- Where the constant in $O(1/(d-1))$ depends on the constant in $D=O(\log n)$: not stated
  in the source.
- Use: Theorem 18 (p. 16, text): "Take $d'\in\mathbb N$ large enough so that each
  $F'_m$ can be computed by a depth-$d'$ circuit of size, say, $2^{O(\sqrt n)}$ (Lemma 14)";
  p. 22 (text): "by Lemma 14, if $\mathsf{NP}\subseteq\mathsf{NC}^1$ then for every
  language $L\in\mathsf{NP}$ and $\varepsilon>0$ ..."; p. 25 (text): "by Lemma 14,
  $E_\ell$ can be computed by depth-$d$ circuits of size at most
  $\exp(\ell^{O(1/(d-1))})$".

### 2.2 AHM08, Lemma 8.1 (author copy p. 16, image)

- Statement: for every language $\mathcal L$ in $\mathsf{NL}$ and every $\varepsilon$
  there is a $d$ such that there are $\mathsf{AC}^0_d$ circuits of size $2^{n^\varepsilon}$
  that recognize $\mathcal L$. Quantifiers: $\forall\mathcal L\in\mathsf{NL}\ \forall
  \varepsilon\ \exists d$. The range of $\varepsilon$ ($\varepsilon>0$) is not stated in
  the source.
- Proof idea as printed: guess checkpoints of an $\mathsf{NL}$ computation; a depth-3
  circuit of size $2^{O(\sqrt m\log m)}$, a depth-5 circuit of size
  $2^{O(m^{1/3}\log m)}$, and iteration. The relation between $d$ and $\varepsilon$ is
  not computed: "We have not computed the relationship between $d$ and $\delta$" (p. 16,
  of the related Theorem 8.3).
- Credit: "This is basically a strengthening of Nepomnjaščiĭ's Theorem [5, 33]". The
  paper adds that the same claim holds for nondeterministic polynomial time with space
  $n^{o(1)}$, in particular $\mathsf{LogCFL}$.
- Difference from S-D (a), scout's remark: the hypothesis is a language of
  $\mathsf{NL}$, not a circuit of fan-in 2 and depth $c\log n$; the size is $2^{n^\varepsilon}$
  with $d$ depending on $\varepsilon$, and no depth formula like $r+1$ is printed.

### 2.3 IMP11, end of Section 4 (arXiv v1, p. 15, image)

Unnumbered paragraph. Credit: "the following construction which seems to be considered
folklore".

- Statement: any $\mathsf{NC}^1$ circuit $C$ with $n$ inputs can be converted to an
  equivalent depth-$d$ $\mathsf{AC}^0$ circuit of size $2^{n^{O(1/(d-1))}}$.
- Construction as printed: let $D=O(\lg n)$ be the depth of $C$; divide its layers into
  $d-1$ groups of $D/(d-1)$ consecutive layers; replace each group by depth-two circuits
  of size $\mathrm{poly}(n)\,2^{2^{D/(d-1)}}$, alternating between ANDs of ORs and ORs of
  ANDs; then combine layers of the same type of gates.
- Model: fan-in of $C$ is not restated on p. 15 (the term $\mathsf{NC}^1$ is used);
  whether negations count in depth: not stated in the source.
- Use, as printed: a satisfiability algorithm for size-$m$ depth-$d$ $\mathsf{AC}^0$ in
  time $2^{n(1-1/O(\lg m)^{o(d)})}$ would give $\mathsf{NEXP}\not\subseteq\mathsf{NC}^1$
  through Williams' results.

### 2.4 Te20, Proposition 3 and Theorem 4 (pp. 4-5, image for p. 4)

- Proposition 3 (p. 4): for a semigroup $\Sigma$ with $\ell=\log|\Sigma|$ and $f(x)=
  h(\prod_{i\in[n]}x_i)$, $x_i\in\Sigma$: for every constant integer $d\ge3$, $f$ has a
  circuit of depth $d$ and size $2^{O(n^{1/(d-1)}\cdot\ell)}$, with a bottom layer of OR
  gates, and one with a bottom layer of AND gates.
- Theorem 4 (p. 4), "parametrized version of Theorem 2": for any $d_0:\mathbb N\to
  \mathbb N$ and any constant $d\ge3$: if $f:\{0,1\}^n\to\{0,1\}$ cannot be computed by
  $n$-bit $\mathsf{AC}^0$ circuits of depth $d$ and size $2^{O(2^{2d_0(n)/(d-1)})}$, then
  $f$ cannot be computed by circuits with fan-in two of depth $d_0(n)$.
- Proof as printed (p. 5, text): Barrington's theorem gives a local map of $x$ to $m=
  4^{d_0}$ permutations of $S_5$; Proposition 3 then gives depth $d$ and size
  $2^{O(m^{1/(d-1)})}=2^{O(2^{2d_0/(d-1)})}$. Footnote 3 (p. 5) proves the locality of
  Barrington's reduction, saying no explicit proof of it was found.
- Credit: "the (known) fact"; "related results of similar spirit were discussed in
  [Vio17; Vio19]" (p. 1). Barrington 1989 for the reduction.
- Scout's remark on parameters, arithmetic only: with $d_0=c\log n$ the size reads
  $2^{O(n^{2c/(d-1)})}$ at depth $d$. The seed's form reads $2^{O(n^{c/r})}\cdot
  \mathrm{poly}$ at depth $r+1$, that is $2^{O(n^{c/(d-1)})}$ at depth $d$. The exponents
  differ by the factor 2 that Barrington's length $4^{d_0}$ brings. Which bound holds for
  which model is for the builder.

### 2.4a Vi09, Chapter 1 (author copy p. 6, image; 2016 update of Chapter 1)

- "via a guess-and-verify construction usually credited to [Nep70], one can show that
  any function $f\in\mathsf{NL}$ has $\mathsf{AC}^0$ circuits of depth $d$ and size
  $\exp(n^{c/d})$ where $c$ depends only on $f$." No proof and no number.
- Difference from S-D (a), scout's remark: the hypothesis is $f\in\mathsf{NL}$, as in
  AHM08; the exponent is printed as $c/d$, not $c/(d-1)$; no polynomial factor.

### 2.5 LSTU26, Section 1 (p. 3, image)

- "a standard simulation of $\mathsf{NC}_1$ by depth-$d$ circuits, which implies that
  $\mathsf{NC}_1$-PRFs of depth $c\log n$ can also be computed by depth-$d$ circuits of
  size $2^{n^{c/(d-1)}}$". No proof, number or citation is given for the simulation.
- Model (p. 3): "$\mathsf{AC}_0$" circuits, unbounded fan-in AND and OR gates with NOT
  gates. Fan-in of the $\mathsf{NC}_1$ circuits and the size measure: not stated on p. 3.
- Difference from S-D (a), scout's remark: the printed size has no $O(\cdot)$ in the
  exponent and no polynomial factor; the depth is $d$ with $d-1$ in the exponent, which
  matches the seed with $r=d-1$.

### 2.6 Valiant's depth reduction, as GKW state it (Theorem 2.1, printed p. 8, image)

Credited to [Val77, Cal08, Vio09]. For every $c\ge1$ and $\varepsilon>0$ there is
$\delta>0$ such that every circuit $C$ of size $cn$ and depth $c\log n$ can be computed
as (1) an $\mathrm{OR}_{2^{\delta n/\log\log n}}\circ\mathrm{AND}\circ\mathrm{OR}_{n^\varepsilon}$
circuit and (2) an $\mathrm{OR}_{2^{\varepsilon n}}\circ\mathrm{AND}\circ
\mathrm{OR}_{2^{(\log n)^{1-\delta}}}$ circuit. For series-parallel circuits of size $cn$
and any depth: an $\mathrm{OR}_{2^{\varepsilon n}}\circ\mathrm{AND}\circ\mathrm{OR}_k$
circuit. Basis and fan-in of $C$: section 2 of GKW, not read. Scout's remark: this is a
reduction of linear-size circuits to depth 3; it is not the seed's reduction of
polynomial-size depth-$c\log n$ circuits to depth $r+1$. Valiant 1977 itself was not
opened.

## 3. S-D (b): constant-depth lower bounds that would separate a class from $\mathsf{NC}^1$

### 3.1 Te20, Theorem 2 (p. 3, image) and Theorem 4 (p. 4, image)

- Theorem 2: "Lower bounds for $\mathcal{AC}^0$ circuits of constant depth $d\ge6$ and
  size $2^{\Omega(n^{4/(d-1)})}$ would imply lower bounds against circuits with fan-in
  two and depth $2\cdot\log(n)$." Parametrized form: Theorem 4 (Section 2.4 above).
- Explicitness: footnote 1 (p. 1) calls a function explicit, for circuits of arbitrary
  polynomial size, if it is computable in $\mathsf{EXP}^{\mathsf{NP}}$. Theorem 2 and
  Theorem 4 are stated for any function $f$; no class such as $\mathsf P$ is assumed.
- Model: $\mathcal{NC}^1$ is "circuits with fan-in two and depth $O(\log(n))$"
  (p. 3); footnote 2 gives formulas of depth $O(\log n)$ as an alternative definition.
  Size of $\mathsf{AC}^0$ circuits: unit not stated in the source.
- Te20 states, p. 3: "As far as I am aware, we currently do not know of lower bounds for
  this class even when the depth is only $2\cdot\log(n)$."
- Difference from S-D (b), scout's remark: Te20 fixes the depth $d_0(n)$ of the
  fan-in-two circuit and one constant depth $d$. The seed quantifies over all $d$ with
  $d\,\varepsilon_d\to\infty$ and concludes $f\notin\mathsf{NC}^1/\mathrm{poly}$. The
  seed's form is not printed in Te20 in those words.

### 3.1a Vi09, Chapter 1 (p. 6, image)

- Open problem as printed: "to exhibit an explicit function that requires
  $\mathsf{AC}^0$ circuits of depth $d$ and size $s\ge\exp(n^\epsilon)$ for some
  $\epsilon\gg1/d$ (current lower bounds give $\epsilon=O(1/d)$, see [Hås87])". After
  the $\mathsf{NL}$ simulation of Section 2.4a: "This means that a strong enough progress
  on this problem would separate NP from NL."
- Chapter 3 (p. 32, text): Valiant's result read as "a $2^{\Omega(n)}$ bound for these
  depth-3 circuits implies a superlinear lower bound for log-depth circuits (with fan-in
  2)". Theorem 25 (p. 33, text), credited [Val77, Val83]: a circuit of size $c\cdot n$,
  depth $c\cdot\log n$ and fan-in 2 has an unbounded fan-in circuit of size
  $2^{c'\cdot n/\log\log n}$ and depth 3 with inputs $x_i,\bar x_i$, $c'$ depending only
  on $c$. Vi09 adds that it is "unaware of a source where the proof of the result appears
  in full". Model (p. 32): inputs are variables and their negations; every other gate is
  $\wedge$ or $\vee$; size is the number of edges (p. 32, for Claim 24).
- Difference from S-D (b), scout's remark: Vi09 concludes a separation of $\mathsf{NP}$
  from $\mathsf{NL}$ from an explicit function, the condition is written informally as
  $\epsilon\gg1/d$ ("strong enough progress"), and the class is $\mathsf{NL}$, not
  $\mathsf{NC}^1/\mathrm{poly}$; the seed's condition $d\varepsilon_d\to\infty$ with
  $f\in\mathsf P$ is not printed.

### 3.2 IMP11, p. 15 (image)

A satisfiability consequence, not a lower-bound consequence: an algorithm deciding
satisfiability of size-$m$ depth-$d$ $\mathsf{AC}^0$ circuits in time
$2^{n(1-1/O(\lg m)^{o(d)})}$ would give $\mathsf{NEXP}\not\subseteq\mathsf{NC}^1$, by
running it on the circuits of Section 2.3 and using Williams' results (as the paper
reports).

### 3.3 LSTU26, p. 3 (image)

Conditional on $\mathsf{NC}_1$-computable pseudo-random functions, "there is a constant
$c$ such that no natural proof can prove depth-$d$ lower bounds above $2^{n^{c/(d-1)}}$".
A barrier statement, not a separation.

### 3.4 OS18, Theorem 18 (p. 16, text; M-04 row OS-5)

From MCSP lower bounds $N^{1+\varepsilon_d}$ for every depth $d$ to $\mathsf{NP}\not
\subseteq\mathsf{NC}^1$; the step from $\mathsf{NC}^1$ to constant depth is Lemma 14.
Scout's remark: the lower bound assumed is of size $N^{1+\varepsilon_d}$ on inputs of
length $N=2^n$ for a magnification problem, not of size $\exp(n^{\varepsilon_d})$.

## 4. S-D (c) and S-pad

### 4.1 S-D (c): the exponent at depth $d$

**Hå86, Theorem 1 (KTH copy p. 10, image).** There are no depth-$k$ parity circuits of
size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$, for some absolute constant $n_0$.
Quantifiers as printed: $\exists n_0\ \forall k\ \forall n>n_0^k$. Range of $k$: not
stated in the theorem; the proof of Theorem 2 starts the induction at $k=2$.
Model (§2.1, p. 3): unbounded fan-in AND, OR; negations moved to the inputs (at most
doubling size); depth is the length of the longest path from an input to the output;
size is the number of AND and OR gates. Remark 6: parity has depth-$k$ circuits of size
$n2^{n^{1/(k-1)}}$; the best earlier bounds were $\Omega(2^{n^{1/(4k)}})$ by Yao.
Corollary (p. 11, text): polynomial-size parity circuits need depth at least
$\log n/(c+\log\log n)$ for some constant $c$. Theorem 3 (p. 11, text): the same form
for majority; constants as printed not checked on an image.

**HåT, Theorem 5.1 (p. 35, image).** The same statement as Hå86 Theorem 1, with the same
constant $(1/10)^{k/(k-1)}$ and $n>n_0^k$. Remark 5 says that by Theorem 2.2 parity
has depth-$k$ circuits of size $n2^{n^{1/(k-1)}}$; Theorem 2.2 itself (p. 13, image)
prints size $O(n^{\frac{k-2}{k-1}}2^{n^{1/(k-1)}})$ and depth $k$, with either an AND
or an OR output gate, and calls the construction folklore. Theorem 5.5 (p. 38,
text): with constants $.1437$ and $.1136$; "we can get theorem 5.1 with the $c$ tending
towards $.1437$". Section 2.4 (p. 15): $\mathsf{NC}^i$ and $\mathsf{AC}^i$ defined as
uniform classes; HåT states no simulation of $\mathsf{NC}^1$ in constant depth in the
pages read.

**We87, Theorem 11.3.1 (p. 325, image).** For some $n_0$ and all $n\ge n_0^k$,
$\Sigma_k$- and $\Pi_k$-circuits for $x_1\oplus\dots\oplus x_n$ have more than
$2^{c(k)n^{1/(k-1)}}$ gates, $c(k)=(1/10)^{k/(k-1)}\approx1/10$; credited to Håstad (86).
Theorem 11.2.3 (text): parity has $\Sigma_k$- and $\Pi_k$-circuits of size
$O(n2^{n^{1/(k-1)}})$.

**Later statements of the best bound for explicit functions, as each source states it.**

| Source, place | As printed | Model as printed |
| --- | --- | --- |
| Vi09 p. 6 (image) | "current lower bounds give $\epsilon=O(1/d)$, see [Hås87]", for depth $d$ and size $\exp(n^\epsilon)$ | $\mathsf{AC}^0$ |
| Te20 p. 1 (text) | best known lower bounds for $\mathsf{AC}^0$ against explicit functions: depth $d\ge2$ requires size $2^{\Omega(n^{1/(d-1)})}$ for parity [Hås87] | $\mathsf{AC}^0$; unit not stated |
| LSTU26 p. 3 (image) | the Switching Lemma gives $2^{\Omega(n^{1/(d-1)})}$ for parity, "tight for Parity"; "The challenge is to prove a stronger lower bound for some other explicit function" | unbounded fan-in AND, OR, with NOT |
| LSTU26 abstract | "The state of the art ... is $2^{n^{1/(d-1)}}$ for depth-$d$ circuits" | as above |
| CLMZ26 Rev. 1, Theorem 1.1 (printed p. 2, image) | for every fixed $d\ge3$, every depth-$d$ circuit computing $f_n(x,y,a)=\sum_{i,j}a_{i+j}x_iy_j\bmod2$, $x,y\in\{0,1\}^n$, $a\in\{0,1\}^{2n-1}$, has $2^{\Omega((n\log n)^{1/(d-1)})}$ gates | AND, OR of unbounded fan-in reading input literals; size = gates. The constant in $\Omega$ may depend on $d$ (not stated on p. 2) |
| CLMZ26 Rev. 1, Theorem 1.2 (text) | the same bound for inverse trace $I_n(x)=\mathrm{Tr}(x^{-1})$, $x\in\mathbb F_{2^n}$ | as above |
| CLMZ26 Rev. 1, p. 2 (image) | the paper says that, to its authors' knowledge, before Theorem 1.1 no explicit function was known to need depth-$d$ circuits of size $2^{\omega(n^{1/(d-1)})}$ for a fixed $d\ge4$; for $d=3$ it reports [Ope26] (a September 2026 preprint by OpenAI, as cited) with OR-AND-OR size $2^{\omega(\sqrt n)}$, implicitly $2^{\Omega(\sqrt{n\log\log n/\log\log\log n})}$ (as the paper reports) | as above |
| CLMZ26 Rev. 1, p. 1 (text) | before these, the strongest depth-3 bound for an explicit function was $2^{(\pi/\sqrt6)\sqrt n-o(\sqrt n)}$ (Paturi, Pudlák, Saks, Zane 2005, as the paper reports) | depth 3 |
| LZ26 v1, Theorem 1.1 (text) | for every fixed $d\ge3$, three polynomial-time families (inverse trace, the Goldreich-Tal trilinear function, the polynomial evaluator of [Ope26]) require depth-at-most-$d$ circuits of size $2^{\Omega_d((n\log n)^{1/(d-1)})}$; "All parameter bits count as inputs" (abstract) | AND/OR gates counted, free input negations, arbitrary sharing |
| LZ26 v1, Theorem 1.3 and abstract | upper bound: inverse trace has depth-$(4h+1)$ circuits of size $2^{O_h(n^{1/h}\log n)}$ for every fixed $h\ge2$ | as above |
| Korten 2026, abstract only | parity: top-down lower bounds $\exp(n^{3^{-d}})$, $\exp(\varepsilon_dn^{1/(2d-2)})$ and $\exp(\varepsilon_dn^{1/(d-1)})$ | De Morgan circuits of constant depth |
| Wesonga 2026, abstract only | Lean formalization: for every fixed $d\ge2$, formulas and circuits of depth at most $d$ computing parity need size $\exp(\Omega_d(n^{1/(d-1)}))$ | as stated in the abstract |

Scout's remark, arithmetic only: $(n\log n)^{1/(d-1)}=n^{1/(d-1)+o(1)}$, so for these
bounds the exponent of $n$ in the sense of the seed's $\varepsilon_d$ is still
$1/(d-1)+o(1)$. Whether the seed's sentence "the best proved exponent is
$\varepsilon_d=1/(d-1)$" should be corrected is for the builder. The CLMZ26 and LZ26
results are unrefereed preprints of Oct to Dec 2026.

### 4.2 S-pad

**CJW19, p. 1248 (image), proof of Theorem I.1, Circuit case, direction "$\Leftarrow$".**
The theorem (restated p. 1248): for a class $\mathcal C$ with $\exists\cdot\mathcal C=
\mathcal C$, if some $\varepsilon>0$ and a family $\{L_\beta\}$ of $2^{n^\beta}$-sparse
languages in $\mathcal C$ satisfy, for all $\beta$, $L_\beta\notin\mathsf{Circuit}
[n^{1+\varepsilon}]$, then $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$; items
2 to 7 for other models, among them $U_2$-$\mathsf{Formula}[n^{3+\varepsilon}]$ and
$B_2$-$\mathsf{Formula}[n^{2+\varepsilon}]$; "Moreover, the converse of each item above
also holds, except for the last two." The converse is proved by "a simple padding
argument": with $\varepsilon=1$ and $\beta\in(0,1)$, take $L_\beta\in\mathsf{NP}$
without $n^{2/\beta}$-size circuits and set $L'_\beta=\{x10^{(|x|^{1/\beta}-|x|-1)}:x\in
L_\beta\}$; then $L'_\beta$ has no $n^{1+\varepsilon}=n^2$ size circuits and is
$2^{n^\beta}$-sparse. "This padding argument also works for other computational models
(except the last two items in the theorem statement)." The same passage is in ECCC
TR19-118 (text).

Differences from S-pad, scout's remarks:
- CJW19 transfers a lower bound from $L_\beta$ to $L'_\beta$; the seed states an upper
  bound $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$ on the padded language.
- CJW19's languages are in $\mathsf{NP}$ (or $\mathcal C$), not $\mathsf P$; the models
  are circuits and the formula classes of items 2-4, not $L(\cdot)$ of De Morgan
  formulas with leaves; the padding is $x10^{\dots}$ to length $|x|^{1/\beta}$, that is
  $C=1/\beta$ in the seed's notation.
- CJW19 does not print the seed's inequality.

**Other padding passages seen (text only, not bearing on formula size):** McKay, Murray,
Williams 2019 footnote 4 ("it follows easily from padding", of a result of another
paper); Murray, Williams 2017 ("a standard padding argument" for
$\mathsf{TISP}\subseteq\mathsf{SIZE}$ inclusions); Lipton, Williams 2013 ("a standard
padding/translation argument", for time classes). None states a padding bound for
formula size.

## 5. The scout's comparison (status: derived)

One row per part. "Nearest" means nearest among the passages read in this run and in
the audited sheets. Every cell is the scout's comparison and is unaudited.

| Part | Nearest statement in print (source, number, page) | How it differs from the seed |
| --- | --- | --- |
| S-D (a): fan-in 2, depth $c\log n$ to depth $r+1$, size $2^{O(n^{c/r})}\cdot\mathrm{poly}$ | IMP11 arXiv v1 p. 15, unnumbered, "folklore": $\mathsf{NC}^1$ circuit of depth $D=O(\lg n)$ to depth $d$, size $2^{n^{O(1/(d-1))}}$, via $d-1$ groups of $D/(d-1)$ layers each replaced by depth-two circuits of size $\mathrm{poly}(n)2^{2^{D/(d-1)}}$. Also: OS18 Lemma 14 p. 13 ("Folklore"), same parameters for fan-in-two depth-$O(\log n)$ circuits, $d\ge2$; LSTU26 p. 3, depth $c\log n$ to depth $d$, size $2^{n^{c/(d-1)}}$, no proof; Te20 Thm 4 p. 4, via Barrington, size $2^{O(2^{2d_0/(d-1)})}$, $d\ge3$; AHM08 Lemma 8.1 p. 16, $\mathsf{NL}$ to $\mathsf{AC}^0_d$ size $2^{n^\varepsilon}$; Vi09 p. 6, $f\in\mathsf{NL}$ to depth $d$, size $\exp(n^{c/d})$, credited to [Nep70] | With $r=d-1$ the seed's depth $r+1$ is IMP11's and OS18's depth $d$. IMP11 and OS18 print the exponent as $O(1/(d-1))$, without $c$; IMP11's construction prints the block bound $\mathrm{poly}(n)2^{2^{D/(d-1)}}$, which with $D=c\log n$ reads $\mathrm{poly}(n)2^{n^{c/(d-1)}}$ (scout's arithmetic). LSTU26 prints $2^{n^{c/(d-1)}}$ with no $O$ and no polynomial factor. Te20's route gives the exponent $2c/(d-1)$ (with $d_0=c\log n$, scout's arithmetic). AHM08 does not compute the depth. Vi09 prints $c/d$ with $c$ depending on $f$, for $\mathsf{NL}$. None states "for every $r$" with depth $r+1$ in these words. Whether depth counts negations, and the basis of the fan-in-2 circuit: not stated in any of them |
| S-D (b): $f\in\mathsf P$ needing depth-$d$ size $\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ is outside $\mathsf{NC}^1/\mathrm{poly}$ | Te20 Theorem 2 (p. 3) and Theorem 4 (p. 4): depth-$d$ $\mathsf{AC}^0$ lower bounds of size $2^{\Omega(n^{4/(d-1)})}$, $d\ge6$, would imply lower bounds for fan-in-two depth $2\log n$; parametrized, size $2^{O(2^{2d_0(n)/(d-1)})}$ against depth $d_0(n)$. Vi09 p. 6: an explicit function needing depth-$d$ size $\exp(n^\epsilon)$ with $\epsilon\gg1/d$ ("strong enough progress") would separate $\mathsf{NP}$ from $\mathsf{NL}$, through the $\exp(n^{c/d})$ simulation of $\mathsf{NL}$. Also OS18 Thm 18 (M-04 row OS-5), from MCSP $N^{1+\varepsilon_d}$ bounds at every depth to $\mathsf{NP}\not\subseteq\mathsf{NC}^1$; IMP11 p. 15 (satisfiability algorithms to $\mathsf{NEXP}\not\subseteq\mathsf{NC}^1$); LSTU26 p. 3 (conditional barrier at $2^{n^{c/(d-1)}}$) | Te20 is stated for a fixed fan-in-two depth $d_0(n)$ and one fixed $d$, for any function; the seed takes $f\in\mathsf P$, all depths $d$, the condition $d\varepsilon_d\to\infty$, and the conclusion $f\notin\mathsf{NC}^1/\mathrm{poly}$. Vi09 is the nearest in shape (an exponent "$\gg1/d$" at depth $d$), but it concludes $\mathsf{NP}\ne\mathsf{NL}$ for an explicit function, informally. The condition "$d\varepsilon_d\to\infty$" is not printed in any source read. OS18 assumes $N^{1+\varepsilon_d}$ bounds for a specific problem, not $\exp(n^{\varepsilon_d})$. M-05 found no such threshold in MMW19, CJW19, CJW20 |
| S-D (c): best proved $\varepsilon_d=1/(d-1)$, Håstad 1986 | Hå86 Theorem 1 (KTH copy p. 10) and HåT Theorem 5.1 (p. 35): no depth-$k$ parity circuits of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$; upper bound $n2^{n^{1/(k-1)}}$. We87 Thm 11.3.1 p. 325 restates it. Later: CLMZ26 Rev. 1 Thms 1.1-1.2 and LZ26 v1 Thm 1.1 (unrefereed): $2^{\Omega((n\log n)^{1/(d-1)})}$ for explicit functions in $\mathsf P$, $d\ge3$ | The printed theorem is for parity, with the constant $(1/10)^{k/(k-1)}$ and the range $n>n_0^k$; the seed gives only the exponent. Hå86 as read is the KTH copy of the later text (Adv. Comput. Res. 1989, as CLMZ26 reports), not the STOC 1986 text, which was not opened. The 2026 preprints print bounds above $2^{O(n^{1/(d-1)})}$ for explicit functions; the exponent of $n$ is $1/(d-1)+o(1)$ (scout's arithmetic). Whether the seed's "best proved exponent" stands in the sense the seed intends: for the builder |
| S-pad, the inequality $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$ | CJW19 p. 1248, proof of the converse of Theorem I.1 by padding: $L'_\beta=\{x10^{(|x|^{1/\beta}-|x|-1)}:x\in L_\beta\}$ | CJW19 transfers a lower bound (no $n^{2/\beta}$-size circuits for $L_\beta$ gives no $n^2$-size circuits for $L'_\beta$); it prints no upper bound of the seed's form, no additive $N$, and no formula-leaf measure; its classes are $\mathsf{NP}$ (or $\mathcal C$), not $\mathsf P$. Among the sources read, none prints the seed's inequality in these words; the searches are listed in Section 5a |
| S-pad, the reading "a bound $N^{1+\varepsilon}$ for every $C$ is a superpolynomial bound in disguise" | CJW19 Theorem I.1 with "Moreover, the converse of each item above also holds" (p. 1248): for $2^{n^\beta}$-sparse languages, $n^{1+\varepsilon}$-type lower bounds for all $\beta$ and $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ for all $k$ are equivalent, one direction by magnification, the other by padding. Related in shape: AK10 as M-03 reports (an $n^{1+\varepsilon}$ bound against a constant-depth class implies every polynomial bound), by self-reduction | CJW19 states an equivalence for families of sparse languages in $\mathcal C$ with $\exists\cdot\mathcal C=\mathcal C$, in circuit and formula models with the exponents of items 1-5; its padding direction goes from superpolynomial (or high polynomial) to $n^{1+\varepsilon}$, the opposite of the seed's reading. The words "in disguise", and the observation for padded languages of $\mathsf P$ with $L(\cdot)$, are not printed in any source read. The searches are listed in Section 5a |

## 5a. Search log, word for word

Web searches (a general search engine), 9 Dec 2026, in order:

1. `NC^1 circuits depth d AC^0 size 2^{n^{O(1/d)}} depth reduction log depth constant depth subexponential` (S-D (a), (c))
2. `Håstad thesis "Computational limitations of small-depth circuits" pdf` (S-D (c))
3. `Allender Hellerstein McCabe Pitassi Saks "Minimizing DNF formulas and AC0 circuits given a truth table" ECCC` (S-D (a), to locate OS18's citation)
4. `lower bound "2^{n^{\omega(1/d)}}" depth-d AC0 circuits would imply NC1 lower bound explicit function` (S-D (b), (c))
5. `arXiv 2610.27127 Short Point Lists for CNFs and Stronger Constant-Depth Circuit Hardness` (S-D (c), to identify a hit of search 1)
6. `padding argument formula size lower bound n^{1+epsilon} padded language superpolynomial "padding" hardness magnification trivial` (S-pad)
7. `Roei Tell "On implications of better sub-exponential lower bounds for AC0" pdf exposition` (S-D (b), to locate a hit of search 4)
8. `"padded" language lower bound "n^{1+\epsilon}" equivalent superpolynomial lower bound original language formula size translation argument` (S-pad)
9. `hardness magnification versus padding "padding argument" sparse language n^{1+eps} lower bound equivalent NP not in P/poly` (S-pad)
10. `Viola "On the power of small-depth computation" pdf ccs.neu.edu` (S-D (a), (b), to locate a source cited by GKW and CLMZ26)

Registry searches (Crossref, bibliographic query): `Minimizing disjunctive normal
form formulas and AC0 circuits given a truth table`; `Graph-theoretic arguments in
low-level complexity Valiant`; `A satisfiability algorithm for AC0 Impagliazzo Matthews
Paturi`; `Circuit depth reductions Golovnev Kulikov Williams` (the last returned no
match for the ITCS version).

Word searches in held texts: the audited sheets for `håstad`, `hastad`, `valiant`,
`pad`, `padd`, `depth reduction`, `constant depth`, `switching`, `1/(d-1)`,
`subexponential`, `unbounded fan-in`; the held texts of OS18, OPS21, CHOPRS22, CJW19
(ECCC and FOCS), CJW20, MMW19, AK10, LW13, Atserias-Müller 2025, Murray-Williams 2017,
Chen-Tell 2018 for the pattern `[Pp]ad(d|s|\b)`; We87 for `bounded-depth`, `constant
depth`, `Valiant`, `Håstad`, `padding`.

Names under which each part was searched (scout's grouping): S-D (a): "depth reduction
log depth to constant depth subexponential" (1), "NC1 simulated by AC0 of size
$2^{n^{O(1/d)}}$" (1, 4), "folklore simulation of $\mathsf{NC}^1$" (the hits of 1 and 3),
"Valiant's depth reduction" (Crossref, 10). S-D (b): "lower bounds of size
$2^{n^{\omega(1/d)}}$ would imply $\mathsf{NC}^1$ lower bounds" (4), "implications of
better sub-exponential lower bounds for AC0" (7), "satisfiability of AC0 implies NEXP
not in NC1" (hit of 1). S-D (c): "Håstad thesis" (2), "parity $2^{\Omega(n^{1/(d-1)})}$
tight" (1, 4), "stronger constant-depth circuit hardness" (5). S-pad: "padding argument
formula size" (6), "padded language $n^{1+\epsilon}$ equivalent superpolynomial" (8),
"hardness magnification versus padding" (9).

## 6. For the owner: sources not opened

- Håstad, STOC 1986, pp. 6-20 (doi 10.1145/12130.12132): ACM Digital Library; the text
  read is the KTH copy of the later version.
- Håstad, Adv. Comput. Res. 5:143-170, 1989 (as CLMZ26 reports): no identifier, no open
  copy found.
- Håstad, MIT thesis 1986 (DSpace 1721.1/150504, a 17 MB scan, open but not opened in
  this run for time) and the MIT Press book 1987 (no open copy).
- Valiant 1977, doi 10.1007/3-540-08353-7_135 (Springer): no open copy found.
- AHM08, SICOMP text (doi 10.1137/060664537) and CCC 2006 text (doi
  10.1109/CCC.2006.27).
- IMP11, SODA 2012 text (doi 10.1137/1.9781611973099.77).
- Viola 2009, FnTTCS publisher text (doi 10.1561/0400000033); the author copy with the
  2016 update of Chapter 1 was read. Viola 2017 and 2019 (cited by Te20): not searched
  for open copies in this run.
- Nepomnjaščiĭ 1970 ([Nep70] in Vi09; [33] in AHM08), credited for the guess-and-verify
  simulation of $\mathsf{NL}$: not located.
- TR26-248 as posted before Revision 1 [Chu26]; [Ope26] (as CLMZ26 cites it).
- Jukna 2012, "Boolean Function Complexity": only the table of contents is held; not
  searched.

## 7. Not verified

- Pages read from extracted text only, formulas not checked on an image: OS18 pp. 16-17
  (Theorem 18 and its proof sketch), pp. 22 and 25 (later uses of Lemma 14); Hå86
  pp. 1-3 and 11 (Corollary, Theorem 3); HåT pp. 15, 36-38 (Section 2.4, Theorem 5.5);
  Te20 pp. 1, 2, 5, 6; Vi09 pp. 32-33 (Theorem 25); CLMZ26 pp. 1, 3 and §1.5 (Theorem 1.2, the PPSZ bound, the
  exponent of [Chu26]); LZ26 all statements; We87 Theorem 11.2.3; CJW19 ECCC
  TR19-118 passage; MMW19, Murray-Williams 2017 and Lipton-Williams 2013 padding
  sentences.
- Abstract only: Korten 2026, Kardeş-Rossman 2026, Wesonga 2026, and the LSTU26 abstract
  sentence. Their statements are not sourced.
- The identification of the KTH file `largesmalldepth.pdf` with the 1989 text, and of
  `thesis.pdf` with the thesis or the book: from the files' own words; not compared.
- AHM08: the author copy was not compared with the SICOMP text; whether ECCC TR05-126
  contains Lemma 8.1 was not determined.
- The bibliographic data of Håstad 1989, Viola 2009, [Chu26], [Ope26] are as CLMZ26
  reports them; not resolved.
- M-01's record of $2^{\omega(n^{1/(d-1)})}$ in Allender, Koucký p. 3 was not checked
  against that paper in this run.
- CLMZ26 and LZ26 are unrefereed preprints of Oct to Dec 2026; CLMZ26 has a section
  titled "AI Methodology and Story of This Paper" (not read).
