# M-11. The M-02 sheet against the STOC 2019 text of Chen, Tell

Scout run of 9 Dec 2026. Owed by the chair's ruling `ledger/2026-12-08-M-03-chair-1.md`,
items 4 and 5. The sheet `notes/m/M-02-chen-tell-2019.md` is not edited. Everything
marked "scout's remark" is my own reading and is unaudited.

Page numbers: "R p." is the printed page of the ECCC report TR18-199 (the version the
sheet read). "P p." is the printed page of the proceedings text (pp. 34 to 41).

## 0. What the later version is

- File: `sources/pdf/Chen-Tell-2019-bootstrapping-threshold-circuits-STOC-published-owner-copy.pdf`,
  8 pages, SHA-256 `e857570b...782d86`.
- First page (P p. 34, read on the page image): title "Bootstrapping Results for
  Threshold Circuits 'Just Beyond' Known Lower Bounds"; Lijie Chen (MIT), Roei Tell
  (Weizmann); ACM permission block; "STOC '19, June 23-26, 2019, Phoenix, AZ, USA";
  "© 2019 Association for Computing Machinery"; ISBN 978-1-4503-6705-9/19/06;
  doi 10.1145/3313276.3316333. Printed pages 34 to 41. The file's creator string is
  "LaTeX with acmart 2018/12/16 v1.57". It is the ACM proceedings text.
- DOI resolved at Crossref on 9 Dec 2026: title "Bootstrapping results for threshold
  circuits 'just beyond' known lower bounds", authors Lijie Chen, Roei Tell, issued
  2019-06-23, pages 34-41, Proceedings of the 51st Annual ACM SIGACT Symposium on
  Theory of Computing, ACM. Title, first author and year match the sheet.
- P p. 34, footnote to the abstract: "A full version of this paper is available online at
  ECCC. [11]". Reference [11] (P p. 40) is the ECCC report, vol. 25, 199, 2018.

**Shape of the proceedings text (seen in both files).** It is the report's abstract,
Section 1 and Section 2, with Section 1.3 ("Organization") removed, followed by
acknowledgments and references. It ends with Proposition 10 and the sentence after it
(P p. 40; R p. 11). The report's Sections 3 to 6 and Appendices A and B are not in it.
In their place the text points to the full version. The pointers are: [11, Sec. 3.1]
(twice), [11, Sec. 3.2] (twice), [11, 3.2.2], [11, Sec. 4], [11, Sec. 5.1], [11, Sec.
5.1.1], [11, Sec. 5.4], [11, Sec. 6] (twice), [11, Prop. 15], [11, Cor. 21], [11, Cor.
23], [11, Thm. 24], [11, Thms. 19 & 26], [11, Prop. 31], [11, Prop. 35], [11, Lem. 41],
[11, Prop. 43], [11, Cor. 45], [11, Apdx. B]. The numbers are those of the report.
Theorem, corollary, definition and footnote numbers of Sections 1 and 2 are the same in
both, except footnotes: the report's footnote $n$ is the proceedings' footnote $n-1$
for $n\ge6$, because report footnote 5 is absent (item C1 below).

## 1. Method and read depth

- Proceedings text: all 8 pages read on page images at 150 dpi. Statements read again at
  300 dpi: the abstract (P p. 34), Section 1.1.1 opening and Theorem 2 (P pp. 35, 36),
  Corollary 3 (P p. 36), the $\phi$ paragraph, Theorem 4, Corollary 5 and the paragraph on
  the known algorithm (P p. 36), footnotes 6 to 8 (P p. 36), the IPS sentence (P p. 35),
  "extremely sparse" and Theorem 8 (P p. 38).
- Report: the same passages read on the page images of R pp. 1, 3 and 6, and in the
  text layer of R pp. 1 to 11. Section 1.3 (item C5) was seen in the text layer and the
  table of contents only.
- As an aid only, the text layers of the report (abstract, Sections 1 and 2) and of the
  proceedings text (rebuilt column by column) were compared character by character,
  letters and digits only. Every difference reported below was then read in both files
  on the page image. The aid is not evidence; its script stayed in the scratch folder.
- Read depth of the proceedings text: **full text** (8 pages, including footnotes and
  the reference list).

## 2. Differences between the two texts, in the common part

All found by the comparison of Section 1. C1 to C4 were read in both files on the page
images; C5 to C7 in the proceedings page images and the report's text layer.

| # | Report | Proceedings text | Bears on the sheet? |
| --- | --- | --- | --- |
| C1 | Footnote 5, R p. 3: the three functions need $n^{1+c^{-d}}$ wires because parity reduces to each "with a linear overhead; see [AK10, Sec. 1.2]" | absent. P p. 35 states the bound $n^{1+\Omega(c^{-d})}$ for BFE, $W_{S_5}$, W5-STCONN with no footnote and no reason | yes: sheet Section 3, row 2; seed N11, sentence 3; "Not verified", third item |
| C2 | Section 1.2.2, R p. 6: "a common conjecture is that $\mathsf{CC}^0\ne\mathsf{ACC}^0$" | P p. 37: "it is not currently clear whether $\mathsf{CC}^0=\mathsf{ACC}^0$"; the conjecture is attributed to Barrington, Straubing, Thérien [6]; "recent results cast some doubt": Hansen, Koucký [19] (ACC^0 by probabilistic CC^0 circuits) and Allender, Gál, Mertz [4] ($\mathsf{ACC}^i=\mathsf{CC}^i$ for all $i\ge1$) | no: the sheet uses only Theorem 7 and Corollary 23 from this part. [19] and [4] are not in the report's reference list (text-layer search) |
| C3 | R p. 1: parity "is hard for $\mathsf{AC}^0$", majority "is hard for $\mathsf{AC}^0[q]$" | P p. 34: parity "requires $\mathsf{AC}^0$ circuits of sub-exponential size", majority "requires $\mathsf{AC}^0[q]$ circuits of sub-exponential size" | no |
| C4 | R p. 1: "polynomially-many threshold gates (i.e., the gates can compute any linear threshold function)" | P p. 34: "polynomially-many gates that can compute any linear threshold function" | no; same content |
| C5 | Section 1.3, Organization (R p. 7) | absent | no |
| C6 | Pointers "Section 3.1", "Corollary 21", "Proposition 43" and so on | "[11, Sec. 3.1]", "[11, Cor. 21]", "[11, Prop. 43]" and so on | no; references renumbered from labels to numbers |
| C7 | abstract | the same words; the proceedings text adds the footnote pointing to the full version | no |

No other difference in words was found in the abstract and Sections 1 and 2. Formulas
were compared on the page images only for the passages listed in Section 1. Scout's
remark: the character comparison drops superscripts' positions, so a changed exponent
outside those passages would show only as a character change; none was reported
outside moved footnotes and running heads.

## 3. The sheet, statement by statement

"Same" means: read in both files, same in content (problem, model, quantifiers,
constants, hypotheses). "Absent" means: the proceedings text does not print it; the
pointer it gives, if any, is named.

### 3.1 Sheet Section 1A (lower bounds)

| Sheet item (report) | Proceedings text | Verdict |
| --- | --- | --- |
| The problem set $\{\mathrm{BFE},W_{S_5},\text{W5-STCONN}\}$ | P p. 35 (Section 1.1.1), in Theorem 2 and Corollary 3 | same |
| Complete for $\mathsf{NC}^1$ under $\mathsf{AC}^0$ reductions (R p. 3; R p. 13, footnote 17) | P p. 35: "under $\mathsf{AC}^0$-Karp-reductions", as R p. 3. Footnote 17 (reductions need not be uniform) | R p. 3 sentence: same. Footnote 17: absent |
| In uniform $\mathsf{NC}^1$ (R footnote 6, p. 3) | P footnote 5, p. 36 | same |
| Model: Definition 12 (R p. 12), real weights $w$, threshold $\theta$, unbounded fan-in | P p. 34: "constant-depth circuit families with polynomially-many gates that can compute any linear threshold function"; footnote 1 (P p. 34) and footnote 6 (P p. 36): threshold gates, not majority gates. Real weights, $\theta$, fan-in: not printed | the gate type and the remark of R footnote 7: same. Definition 12 and footnote 15: absent ([11, Sec. 3.1]) |
| Non-uniform circuit families (R p. 1) | P p. 34 | same |
| Size measure: wires (R footnote 4, p. 2; Section 3.1, p. 11) | P footnote 4, p. 35 | footnote: same. Section 3.1: absent |
| **Theorem 2** (R p. 3) | **Theorem 2**, P pp. 35 to 36 (300 dpi) | same: $\forall\Pi\ \forall d_0,k\ \exists c>1$; "for infinitely many constants $d$"; $n^{1+c^{-d}}$ wires; conclusion at depth $d_0$ and $n^k$ wires |
| Corollary 21 (R p. 18), Corollary 27 (R p. 22), the remarks after Corollaries 21 and 28 | P p. 36 refers to "[11, Cor. 21]" for "the precise parameters underlying Theorem 2"; Corollary 27 is not named | absent |
| Scout's inference: Theorem 2 holds for every $c\in(1,e^{1/(kd_0)})$ | rests on Corollaries 21 and 27 | cannot be read in the proceedings text |
| Theorem 19 (R p. 16), Corollary 20 (R p. 17), Theorem 26 (R p. 21) | P p. 36: "[11, Thms. 19 & 26]" for other circuit classes | absent |
| Tree, depth about $k\ln(1/\varepsilon)$ for cost $O(n^{1+\varepsilon})$; "minimum-depth tree" (R pp. 7 to 8) | Section 2.1, P p. 38 | same |
| Appendix B, Proposition 52 (R p. 40), its two simplifying assumptions | P footnote 11, p. 38: "in [11, Apdx. B] we prove that the foregoing greedy solution is optimal" | absent; the assumptions are not printed |
| Worked example: cubic bounds for $\mathrm{LTF}\circ\mathrm{LTF}$ from $c\approx1.18$ (R p. 3) | P p. 36 | same. Scout's arithmetic $e^{1/6}\approx1.181$ of the sheet uses Corollary 21, which is absent |
| **Corollary 3** (R p. 3) | **Corollary 3**, P p. 36 (300 dpi) | same: $\forall c>1$, infinitely many $d$, more than $n^{1+c^{-d}}$ wires, conclusion $\mathsf{TC}^0\ne\mathsf{NC}^1$ |
| Remark that $c$ is fixed first (R p. 4) | P p. 36 | same |
| Footnote 8 (R p. 4): $n^{1+2^{-f(d)}}$, $f$ sub-linear | P footnote 7, p. 36 (300 dpi), example $n^{1+2^{-d/\log^*(d)}}$ | same |
| Proposition 15 (R p. 12), P-uniform formulas, the BFV remark (R p. 13) | P footnote 5, p. 36: "the latter statement is equivalent to $\mathsf{TC}^0\ne\mathsf{NC}^1$ (see [11, Prop. 15])" | the equivalence is cited; Proposition 15 and the uniformity details: absent |
| $\mathrm{BIMM}_{n,n^{o(1)}}$; Theorems 24, 50, 51 | P p. 36, one sentence: results similar to Theorem 2 and Corollary 3 for BIMM with matrices of size $n^{o(1)}$, in $\mathsf{NL}$ ("see [11, 3.2.2], and the discussion after [11, Thm. 24]") | absent |
| $\mathsf{ACC}^0$: Corollaries 22, 28 | not named | absent |
| $\mathsf{CC}^0$ and AND: Theorem 7 (R p. 6), Corollary 23 | Theorem 7, P p. 37; P p. 37 points to "[11, Cor. 23]" | Theorem 7: same. Corollary 23: absent |
| MAJ in $\mathsf{ACC}^0$: Theorem 6 (R p. 6), Theorem 25 | Theorem 6, P p. 37 | Theorem 6: same. Theorem 25: absent |

### 3.2 Sheet Section 1B (derandomization)

| Sheet item (report) | Proceedings text | Verdict |
| --- | --- | --- |
| Definition 1 (R p. 2), quantified derandomization | Definition 1, P p. 35 | same |
| Standard derandomization: accepts all but a third or rejects all but a third (R p. 2) | P p. 35 | same |
| $\phi\ge(1+\sqrt5)/2$, parity in depth $d\ge2$ with $n^{1+O(\phi^{-d})}$ wires, [PS94] after [BBL92] (R p. 4) | P p. 36 (300 dpi), [28] after [7] | same |
| Theorem 44 fixes $\phi=(1+\sqrt5)/2$; Proposition 35 with $n_g^{1+c_0\phi^{-d}}$ (R pp. 27 to 28) | P p. 39: each parity gate of fan-in $n_g$ is replaced by a depth-$d$ circuit with $n_g^{1+\exp(-d)}$ wires, "using the constructions of [7, 28]" (as R p. 9). Proposition 10 (P p. 40) points to "[11, Prop. 35]" | Theorem 44, Proposition 35 and the constant $c_0$: absent |
| **Theorem 4** (R p. 4) | **Theorem 4**, P p. 36 (300 dpi) | same: $1<c<\phi$ fixed, "e.g., $c=1.61$"; for every sufficiently large $d$ an algorithm for $n^{1+c^{-d}}$ wires and $B(n)=2^{n^{1-c^{-d}}}$, time $2^{n^{o(1)}}$; conclusion: standard derandomization of $\mathsf{TC}^0$ in time $2^{n^{o(1)}}$. The depth is implicit, as in the report |
| **Corollary 5** (R p. 4) | **Corollary 5**, P p. 36 (300 dpi), via [8, 32, 38] = [BV14], [SW13], [Wil13] | same |
| **Theorem 44** (R p. 31), its quantifiers, $d'\ge d+7$, $c_1$, $\beta$, time $T(m^{24rk\phi^{d'}})$ | not named, not printed | absent |
| Uniformity: Theorem 43 (R p. 30) | P p. 39 cites "[11, Prop. 43]" (the report's own text also says "Proposition 43", R p. 9) | absent |
| **Theorem 8** (R p. 9) | **Theorem 8**, P p. 38 (300 dpi) | same: polynomial-time algorithm on $1^n$ and $d\ge7$; depth $d$, size $n^{1+\exp(-d)}$; $(k,\epsilon)$-extractor with $k=n^{1-\exp(-d)}$, $m=n^{\exp(-d)}$, $t=\log s=(1+\exp(-d))\log n$, $\epsilon=1/m$ |
| Building blocks: Propositions 29, 30, 31, Theorem 33, Proposition 35, Theorem 37, Corollary 38, Lemma 41, Theorems 42, 43 | pointers only: [11, Prop. 31], [11, Prop. 35], [11, Lem. 41], [11, Prop. 43] (P pp. 39, 40) | absent |
| Corollary 45 (R p. 32) | P p. 36: "see [11, Cor. 45] for details" | absent |
| Section 6: Definitions 47, 48, Open Problem 49 (R pp. 34 to 35) | P p. 37, the informal paragraph (as R p. 5), "[11, Sec. 6]" | absent |
| Theorem 46, $\mathsf{ACC}^0$ (R p. 33), footnote 30 | P p. 37, the informal paragraph: depth $d\ge5$, size $n^{1+\gamma_d}$, $B(n)\approx2^{n^{1-\gamma_d/8}}$, "[11, Sec. 5.4]" (as R p. 6) | the informal paragraph: same. Theorem 46 and footnote 30: absent |

### 3.3 Sheet Section 2 (definitions)

| Sheet item (report) | Proceedings text | Verdict |
| --- | --- | --- |
| Definition 1 (R p. 2) | P p. 35 | same |
| Section 3.1 (R p. 11); Definitions 11, 12, 13, 14 (R p. 12); Proposition 15 (R p. 12); Section 3.2 (R p. 13) | pointers [11, Sec. 3.1], [11, Sec. 3.2], [11, Prop. 15] | absent |
| Monoid problem (R p. 13): $\mathrm{Bin}$, output $0^\ell$ on inputs that do not parse, functional and decision versions | P p. 38: "Given $n$ elements from a monoid $\Sigma$ of constant size, the output is the multiplication of the $n$ elements over $\Sigma$ (for a precise definition see [11, Sec. 3.2])"; footnote 9 defines a monoid | the informal sentence: same as R p. 7. The definition of R p. 13: absent |
| $W_{S_5}$, W5-STCONN, $\mathrm{BIMM}_{m,\Delta}$, BFE (R pp. 14 to 15) | named only (P pp. 35, 36, 37) | absent |
| Extremely sparse (R p. 8) | P p. 38 (300 dpi) | same |
| Definition 9, range detector (R p. 10) | Definition 9, P p. 39 | same |
| Definitions 16, 17, Proposition 18 (R p. 15) | Theorem 8 uses "$(k,\epsilon)$-extractor" without a definition | absent |
| Definition 39 (R p. 29) | P p. 39 names weak designs [29] and "[11, Lem. 41]" | absent |
| Definitions 47, 48 (R p. 34) | | absent |

The BFE paragraph of the sheet (R pp. 14 to 15, 21, 22; footnotes 19, 20): absent.

### 3.4 Sheet Section 3 (table of bounds)

| Row of the sheet | Proceedings text | Verdict |
| --- | --- | --- |
| 1. $n^{1+c^{-d}}$, $c=1+\sqrt2$, parity "and other functions in" $\mathsf P$, [IPS97]; [CSS16] (R p. 1) | P p. 35 (300 dpi), [21]; [12] | same |
| 2. $n^{1+\Omega(c^{-d})}$, $c=1+\sqrt2$, BFE, $W_{S_5}$, W5-STCONN (R p. 3); footnote 5 | P p. 35 (300 dpi) | the bound: same. Footnote 5 (reduction from parity, [AK10, Sec. 1.2]): absent (C1) |
| 3. $n^{1+\exp(-d)}$ for parity, footnote 12 (R p. 8), [IPS97] | P footnote 11, p. 38, [21] | same |
| 4. one parity of $\Omega(n)$ bits needs $n^{1+\exp(-d)}$ (R p. 11), no citation | P p. 40, no citation | same |
| 5. depth 2, and depth 3 with top majority, sub-cubic, [KW16] (R footnote 3) | P footnote 3, p. 35, [22]; the title of [22] (P p. 40) names gate and wire bounds | same |
| 6. $\mathrm{MAJ}\circ\mathrm{MAJ}$, exponential (R footnote 7) | P footnote 6, p. 36 (300 dpi), [13, 18] | same |
| 7. parity upper bound $n^{1+O(\phi^{-d})}$ (R p. 4; R p. 27) | P p. 36 | R p. 4 part: same. R p. 27 part (uniform, [PS94, Thm. 1]): absent |
| 8. quantified derandomization, $c>30$, $\delta=(d/30)(30/c)^d$, time $n^{\mathrm{polyloglog}(n)}$ (R pp. 4 to 5); footnote 9, $\alpha>3$ | P p. 36 (300 dpi), [35, Thm. 5.1]; footnote 8 | same |
| 9. [AK10]: depth $d\gg d_0$, size $n^{1+c/d}$ (R p. 1) | P p. 35 ($\gg$ read on the page image) | same |
| 10. [Tel18]: $n^{1+30/d}$ wires, $B(n)=2^{n^{1-\exp(-d)}}$, time $2^{n^{o(1)}}$ (R p. 2) | P p. 35 | same |
| 11. [MV15]: $n^{1+O(1/d)}$ wires (R p. 1) | P p. 35, [23] | same |
| 12. MAJ in $\mathsf{ACC}^0$: no super-linear bound known (R p. 6) | P p. 37 | same |
| 13. AND in $\mathsf{CC}^0$: $n\cdot f_d(n)$, $\omega(1)\le f_d(n)\le\log^*n$, $d\ge2$ (R p. 6) | P p. 37, [10] | same |
| The gap "boils down to the precise constant $c>1$" (abstract; R pp. 2 to 3) | abstract (P p. 34); P p. 35 | same |
| Constant $e^{1/(kd_0)}$ in the gap paragraph (Corollaries 21, 27) | | absent |

### 3.5 Sheet Section 5 (seed check) and Section 6 (abstract against full text)

Only the Chen, Tell parts. The IPS parts of the seed verdicts are outside this issue.

- N11, sentence 1: abstract item 1 (P p. 34) and Corollary 3 (P p. 36): same.
- N11, sentence 2: Theorem 2 (P pp. 35 to 36): same. The value $c<e^{1/(kd_0)}$ from
  Corollaries 21, 27 and the remark on R p. 18: absent.
- N11, sentence 3: $n^{1+\Omega(c^{-d})}$, $c=1+\sqrt2$, for the three functions
  (P p. 35): same. The reduction from parity (R footnote 5): absent (C1).
- N11, sentence 4: abstract and P p. 35: same. Theorem 4 with $c<\phi$ (P p. 36): same.
  Corollaries 21, 27: absent.
- N11, the omission note: Theorem 4 and Corollary 5 are in the proceedings text, P p. 36.
- N20, the word "best": P footnote 3, p. 35, and "the best known unconditional lower
  bounds for $\mathsf{TC}^0$ of arbitrary constant depth" (P p. 35): same.
- Sheet Section 6, all Chen, Tell items: the abstract has the same words (C7). The form
  with $\Omega$ (P p. 35), footnote 11 (P p. 38, report footnote 12), the form without
  $\Omega$ (P p. 35, left column), Corollary 3 with infinitely many $d$ (P p. 36),
  Theorem 4 with any $1<c<\phi$ (P p. 36) and $\delta=(d/30)(30/c)^d$ (P p. 36): same.
  The item's reference to Theorem 44 ($d'\ge d+7$, $c_1$, $2^{n^{1-\phi^{-d'}}}$): absent.

## 4. The three doubts of the sheet

**Doubt on Theorem 4 against Theorem 44 (sheet Section 1B).** The proceedings text
prints Theorem 4 with the same bound $B(n)=2^{n^{1-c^{-d}}}$, $1<c<\phi$ (P p. 36). It
prints neither Theorem 44 nor the sentence of R p. 31 on which hypothesis is stronger.
What it prints near this place: the abstract, item 2, with $B(n)=2^{n^{1-(1.61)^{-d}}}$
(P p. 34); the overview of the reduction, with $B(n)=2^{n^{1-\exp(-d)}}$ for the circuit
$C'$ (P p. 38); and the remark that "the number of wires in the circuit from Theorem 8
is indeed $n^{1+c^{-d}}$, for any $c<\phi$ (see [11, Prop. 43])" (P p. 39). The remark
speaks of wires only, as on R p. 9. All three passages are in the report with the same
words. So the proceedings text holds no passage that relates the two exceptional-input
bounds. The doubt is neither removed nor confirmed by it. Scout's remark: the doubt
stands as the sheet records it, on the report alone.

**Doubt on the encoding of BFE (sheet Section 2).** The proceedings text defines no
encoding of BFE. It names the problem (P p. 35) and points to [11, Sec. 3.2]. None of the
three places the doubt cites (R p. 14, R p. 21, R p. 22) has a counterpart, and footnotes
19 and 20 of the report are absent. Nothing is printed there.

**Doubt on the passage to unlayered circuits in IPS (sheet Section 4).** The doubt is
about IPS, not Chen, Tell. Where the proceedings text uses IPS it prints: $n^{1+c^{-d}}$
wires with $c=1+\sqrt2$ for parity and "other functions in $\mathcal P$", [21] (P p. 35);
$n^{1+\Omega(c^{-d})}$ for the three functions (P p. 35); $n^{1+\exp(-d)}$ for parity,
[21] (footnote 11, P p. 38); $n^{1+\exp(-d)}$ for one parity of $\Omega(n)$ bits, no
citation (P p. 40). It mentions neither layered circuits nor the constant 11. These are
the report's sentences. The doubt is untouched. The same holds for the sheet's open
question whether the form without $\Omega$ follows for each fixed $d$: the proceedings
text prints both forms at the same places as the report.

## 5. Verdict

The words "version read: the report" can be replaced by "also read in the proceedings
text, same in content" for Definitions 1 and 9, Theorems 2, 4, 6, 7, 8, Corollaries 3
and 5, the definition of "extremely sparse", the $\phi$ paragraph, the
tree overview, the example $c\approx1.18$, report footnotes 3, 4, 6, 7, 8, 9, 12, the
abstract, and table rows 1, 3 to 6 and 8 to 13 with row 2's bound and row 7's R p. 4
part; they cannot for Definitions 11 to 14, 16, 17, 39, 47, 48, Propositions 15, 18, 29
to 31, 35, 52, Theorems 19, 24 to 26, 33, 37, 42 to 44, 46, 50, 51, Corollaries 20 to
23, 27, 28, 38, 45, Lemma 41, Open Problem 49, the definitions of the monoid problem,
$W_{S_5}$, W5-STCONN, BIMM and BFE (with the BFE doubt), report footnotes 5, 15, 17,
19, 20, 30, the constants $e^{1/(kd_0)}$ and the inference on the range of $c$ built on
them, and Theorem 44 with the doubt on Theorem 4, because the proceedings text does not
hold them.

## 6. Not verified

- Formulas outside the passages listed in Section 1 were compared in the text layer and
  on 150 dpi page images only.
- That the owner's copy equals the copy in the ACM Digital Library. It carries the ACM
  front matter and the DOI; I did not compare it with any other copy.
- The character comparison of Section 1 is an aid. A difference it missed would be one
  that keeps the same letters and digits, for example a moved superscript.
- Statements of the report not in the proceedings text keep the read depth and the audit
  of the M-02 sheet; nothing about them was checked here.
