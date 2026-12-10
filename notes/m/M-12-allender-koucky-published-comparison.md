# M-12. The sheet M-01 against the published J. ACM text of Allender, Koucký 2010

Scout run of 9 Dec 2026. Issue M-12 of `e2/BOARD.md`, owed by the ruling
`ledger/2026-12-08-M-03-chair-1.md`. The sheet `notes/m/M-01-allender-koucky-2010.md` was
not edited. Everything marked "scout's reading" is mine and unaudited.

## 0. The two files

- **Pub.** `sources/pdf/Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-57-3-published-owner-copy.pdf`,
  36 pages. First page, read on a page image: running foot "Journal of the ACM, Vol. 57,
  No. 3, Article 14, Publication date: March 2010"; "© 2010 ACM 0004-5411/2010/03-ART14
  \$10.00"; "DOI 10.1145/1706591.1706594 http://doi.acm.org/10.1145/1706591.1706594";
  pages numbered 14:1 to 14:36. Title "Amplifying Lower Bounds by Means of
  Self-Reducibility", authors Eric Allender and Michal Koucký. Title, first author and
  year agree with the sheet's version J (doi 10.1145/1706591.1706594, J. ACM 57(3), March
  2010). The DOI was not resolved again in this run; the sheet records its resolution.
  So Pub is the published journal text, the sheet's J.
- **J-a.** `sources/pdf/Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-authorcopy-Rutgers.pdf`,
  35 pages, placeholders "Vol. V, No. N, Month 20YY". The copy the sheet read.

## 1. Whole-text comparison

**Method.** Text layers of both files by `gs -sDEVICE=txtwrite`. Script
`cmp3.py` in the scratch folder (outside the repository). It removes the running heads and
running feet of both copies, maps the glyph codes of each copy to one symbol (Pub: byte
0x02 is $\epsilon$ and, before "=", the slash of $\ne$; 0x03 $\Omega$; 0x07 $\Sigma$; 0x0E
$\Lambda$; 0x0B $\ell$ or a ceiling bracket; tab is a prime. J-a: 0x0F $\epsilon$; "6=" is
$\ne$; backtick is $\ell$), removes line-end hyphens before a lower-case letter, folds case
(the copies set headings in different cases), and drops all spaces and line breaks. It then
diffs the two character streams (96 845 and 96 422 characters), merges edits closer than
120 characters into regions, and compares the multiset of characters in each region.

**Result.** 173 regions; 42 are pure reorderings (sub- and superscripts and accents that the
extraction places on their own lines, which fall at different points because the lines
break differently). I read the edit list of the other 131. Every edit in them is of one of
the kinds A to E below, or a displaced script of the same kind as the 42. Nothing in a
definition, theorem, lemma, corollary or proposition differs in content (statements: see
Section 2, read on page images).

- **A. Front matter (14:1, 14:2).**
  - Affiliations expanded: "Rutgers University, Rutgers, New Jersey"; "Academy of Sciences
    of the Czech Republic, Prague, Czech Republic".
  - Funding note reworded and extended. Pub adds grant "P202/10/0854" and the sentence
    "Some of this work was done while E. Allender was a visiting scholar at the University
    of Cape Town." Pub prints the NSF grant as "CCF-05147093" (seen on the page image);
    J-a prints "CCF-0514703".
  - Authors' addresses. Pub adds "Žitná 25, CZ-115 67 Prague 1". Pub prints Allender's
    address as "allender@cs.rutgers." (cut short, seen on the page image); J-a has
    "allender@cs.rutgers.edu".
  - Permission notice, copyright line and DOI line: ACM's published text in Pub, the
    template text in J-a.
  - Categories and Subject Descriptors, General Terms, Additional Key Words: on 14:2 in
    Pub, on p. 1 in J-a; the category text is worded differently ("F.1.3 [Computation by
    Abstract Devices]: Complexity Measures and Classes" in Pub). Compared in the text
    layer only.
  - The abstract is the same word for word (only line breaks and the hyphenation of
    "self-reducibility" differ).
- **B. Copy-editing in the body.** "paper" becomes "article" in many places (for example
  14:2, 14:3, 14:5, footnote 3 on 14:10, 14:11, 14:31), not in all (14:7 keeps
  "throughout the paper"). "i.e." becomes "that is" in several places (for example 14:7,
  14:12, 14:28); "e.g." becomes "for example" in some (14:6, 14:7), and once the reverse
  (14:10, "See, e.g., the proof of Lemma 7.2"). Footnote 1 (14:3): "by Koucký [2009]"
  for J-a "by the second author [Koucký 2009]".
  Punctuation: commas added or removed; "Stage 1:" and "Step 1:" become "Stage 1." and
  "Step 1." (14:16, 14:27); "Speculation:" becomes "Speculation." (14:26). Hyphenation of
  compounds at line ends.
- **C. Citation style.** J-a often names the authors twice ("Razborov and Rudich
  [Razborov and Rudich 1997]"); Pub writes "Razborov and Rudich [1997]". Bracket lists are
  reformatted ("e.g., Buss [1987, 1993] and Buss et al. [1992]" on 14:10). Two citations
  without a year in J-a get one in Pub: "[Hansen and Koucký 2010]" (14:2; J-a "Hansen and
  Koucký ]") and "[Agrawal et al. 1998; Agrawal 2001]" (14:8; J-a "Agrawal ]").
- **D. Reference list (14:34 to 14:36; J-a pp. 33 to 35).** Journal names abbreviated
  ("J. Comput. Syst. Sci."); publishers and places added ("ACM, New York", "IEEE Computer
  Society Press, Los Alamitos, CA", "Springer-Verlag, Berlin, Germany"); editors dropped
  in three entries (van Melkebeek 2004; Razborov 1995a; the volume edited by Clote and
  Krajíček). J-a has an entry "Agrawal, M. The isomorphism conjecture for constant depth
  reductions. Journal of Computer and System Sciences. To appear." that Pub does not have.
  Hansen, Koucký gets the year 2010. For the references that the sheet uses (Impagliazzo,
  Paturi, Saks 1997; Håstad 1988; Håstad 1998; Rossman 2008; Fortnow 2000; van Melkebeek
  2004 and 2007; Nečiporuk 1966; Razborov 1995b; Goldwasser et al. 2007; Hesse, Allender,
  Barrington 2002; Naor, Reingold 2004; Srinivasan 2003; Koucký 2009; Barrington 1989;
  Buss 1987; Barrington, Immerman, Straubing 1990b) the year, volume and pages agree
  (text layer only).
- **E. Other wording in the body.** Lemma 3.11 note (14:20): "can be determined from the
  paper of Hesse et al. [2002]"; J-a "from a paper of Hesse et al.". Proof of Thm 4.7
  (14:24): "As" for J-a "Since". Placement only: footnote 3 (14:10), Figure 1 (14:17)
  and the page break at 14:7 to 14:8 fall at other points of the text than in J-a; their
  text is the same.

## 2. The statements of the sheet in Pub

Every Pub page named in this table was read on a page image at 110 dpi: 14:1, 14:3 to
14:16, 14:18 to 14:27, 14:29 to 14:33. "Same" means: same hypotheses, quantifiers,
parameters, constants and formulas as the sheet records from J-a.

| Sheet item (J-a page) | Pub | Verdict |
| --- | --- | --- |
| Abstract; preliminary version at the 23rd IEEE CCC (p. 1) | 14:1 | same |
| Intro corollaries, BFE with $\mathsf{TC}^0$; "$\epsilon$ does not depend on $d$" (p. 3) | corollaries 14:3; the quoted sentence 14:4 | same |
| Footnote 1, Koucký 2009 (p. 3) | 14:3 | same in content; Pub "a survey article by Koucký [2009]", J-a "a survey article by the second author [Koucký 2009]" |
| Size = wires; depth = longest path input to output (p. 5) | 14:5 | same |
| Encoding Bin, input size $n$ symbols (pp. 5 to 6) | 14:6 | same |
| Class definitions $\mathsf{NC}^0$, $\mathsf{AC}^0$, $\mathsf{CC}^0[q]$, $\mathsf{AC}^0[q]$, $\mathsf{CC}^0$, $\mathsf{ACC}^0$ (p. 6) | 14:6 | same |
| $\mathsf{TC}^0$, $\mathsf{NC}^1$, NC; "As presented, these classes are nonuniform" (p. 6) | 14:7 | same |
| W5-STCONN as product of $5\times5$ Boolean matrices; edges from one layer to the next (p. 8) | 14:8 to 14:9 | same |
| BFE: alphabet, form $vx$, recursive order (pp. 8 to 9) | 14:9 | same |
| Encoding remark; Buss 1987; $\oplus$ for PARITY (p. 9) | 14:9 to 14:10 | same |
| Prop 2.1 (p. 9) | 14:10 | same: $W_{S_5}$, BFE, W5-STCONN complete for $\mathsf{NC}^1$ under $\le_m^{\mathsf{NC}^0}$ |
| $\le_T^{\mathcal C}$ by polynomial-size circuits (p. 10); footnote 3, oracle gate depth 1 (p. 10) | 14:10 | same |
| $\mathcal C$ self-reduction; Def 3.1; pure self-reduction (p. 11) | 14:12 | same |
| Def 3.2; strongly downward self-reducible; Goldwasser et al. 2007 (p. 12) | 14:12 | same |
| Prop 3.3, AND, OR, size $O(n)$ (p. 12) | 14:13 | same |
| Prop 3.4, $W_M$; Cor 3.5, MOD-$q$; size $O(n)$ (p. 13) | 14:14 | same |
| Prop 3.6, W5-STCONN, size $O(n)$ (p. 14) | 14:15 | same |
| Thm 3.8, MAJ, size $O(n^{1+\epsilon})$, linear number of gates (p. 15) | 14:16; wire count 14:18 | same |
| Prop 3.9, BFE, size $O(n)$; Szegedy (p. 17); $O(m)$ wires per oracle gate for $\mathrm{BFE}_m$ (p. 17); $n=2^{d+1}-1$ (p. 17) | 14:18 | same |
| Prop 3.10, mIMM and BIMM; BIMM clause without "pure" and without "Dlogtime-uniform" (p. 19) | 14:19 | same |
| Lemma 3.11, IMM, size $O(d(n)^2 n^{3+2c_{\mathrm{CRR}}})$, $O(n^3)$ oracle gates; $c_{\mathrm{CRR}}<10$ (p. 19) | 14:19 to 14:20 | same; "the paper of Hesse et al." for "a paper of" |
| Classes "considered above": $\mathsf{AC}^0$, $\mathsf{ACC}^0$, $\mathsf{CC}^0$, $\mathsf{TC}^0$, $\mathsf{NC}^1$ (p. 20) | 14:21 | same |
| Thm 4.2: "for some $\epsilon_0$ and $s(n)$", every $0<\epsilon\le\epsilon_0$, depth $O(1/\epsilon)$, size $O(s(n))$, polynomial-size circuits of type $\mathcal C$, conclusion $O(s(n)n^{\epsilon'})$ for every $\epsilon'>0$ (p. 21) | 14:21 | same; still no sign condition on $\epsilon_0$ |
| Proof: $n^k+k$ wires, $\epsilon=\min(\epsilon'/k,\epsilon_0)$; simulation of bounded fan-in gates (p. 21) | 14:21 to 14:22 | same |
| Remark: depth $O(1/\epsilon')$; $s(n)=n$ or $n^{1+\epsilon_0}$ for $\epsilon_0<1$ (p. 21) | 14:22 | same |
| Cor 4.3 (1) to (3), $\Omega(n^{1+\epsilon})$ wires (p. 21) | 14:22 | same |
| Equivalences by completeness (p. 21) | 14:22 | same |
| Uniform remark, time $K\log n$, "$K=4$" (p. 21) | 14:22 | same |
| Cor 4.4, $O(3^{d(n)})$ (p. 22) | 14:22; proof 14:23 | same |
| Remark $\mathsf{TC}^0=\mathsf{ACC}^0$, $O(n^{k(1+\epsilon)})$ wires (p. 22) | 14:23 | same |
| Thm 4.5, $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$, $O(n^{1+\epsilon})$; circuit size, not formula size (p. 22) | 14:23 | same |
| Thm 4.6, $O(n^{2c_{\mathrm{CRR}}+4})$ (p. 23) | 14:23 | same |
| Thm 4.7, $\mathrm{IMM}_{n,3,n}$, $O(n^{2c_{\mathrm{CRR}}+3})$ (p. 23) | 14:24 | same |
| Section 5 reading "one must already have an efficient algorithm" (p. 24) | 14:25 | same |
| Thm 5.1 (1) to (3), $2^{n^\delta}$, $q\ge2$ with two distinct prime factors (p. 24); proof "depth $d$ and size $n^k$" (p. 24) | 14:25 | same |
| Cor 5.2 (p. 25) | 14:26 | same |
| Prop 5.3 (p. 25) | 14:26 | same |
| Section 6 adapts Srinivasan (p. 25) | 14:26 | same |
| Thm 6.1, $\epsilon(n)=\omega(\log\log n/\log n)$, size $O(n^{1+(k-1)\epsilon(n)})$; "holds only for nonuniform circuits" (p. 26) | 14:27 | same |
| SAT and P = NP (p. 4) | 14:4 | same |
| "Strongly uniform" (p. 28) | 14:30 (sentence begins on 14:29) | same |
| Thm 7.1, Thm 7.2, Thm 7.3, $O(n^{1+\epsilon_d})$, also $\mathsf{AC}^0[q]$, $\mathsf{CC}^0[q]$; proof in wires (p. 29) | 14:30 | same |
| Section 8: barrier serious for $\mathsf{TC}^0$, unclear for $\mathsf{ACC}^0$; "premature"; only lower bound in Section 7, uniform (p. 30) | 14:31 | same; "this article offers" (J-a "paper") |
| The quotation "it is at least plausible that a natural proof could form the basis for a proof that $\mathsf{NC}^1\ne\mathsf{TC}^0$" (p. 30) | 14:31 | same words |
| Two-part outline, $n^{1.5}$, Cor 4.3 (pp. 30 to 31) | 14:31 | same |
| Vanishingly small fraction; Kolmogorov complexity (pp. 30 to 31) | 14:32 | same |
| Natural proofs of $n^k$ bounds: Impagliazzo, Paturi, Saks; Håstad (p. 31) | 14:32 | same |
| A single natural property useful against size $n^k$ for every $k$ (p. 31) | 14:32 | same |
| Property $T$, depth $\log^* n$, size $n^2$, MAJ and NOT gates, useful against $O(n^{1.5})$ (p. 31) | 14:32 | same |
| "a trivial exercise"; BFE property $T$ not established (p. 31) | 14:33 | same |
| Section 9: $S^2_2$, Razborov 1995b (p. 32) | 14:33 | same |

**Bounds reported as known (sheet Section 5).**

| Row of the sheet (J-a page) | Pub | Verdict |
| --- | --- | --- |
| PARITY in depth-$d$ $\mathsf{TC}^0$, $n^{1+\epsilon_d}$ wires, $\epsilon_d=\Omega(1/(2.5)^d)$ (p. 3; again 28, 31) | 14:3; again 14:29, 14:32 | same |
| PARITY in $\mathsf{AC}^0$, $2^{\omega(n^{1/(d-1)})}$, nearly optimal (p. 3) | 14:4 | same |
| $k$-clique, $\omega(n^{k/4})$ gates, independent of depth (p. 3) | 14:4 | same |
| Nearly cubic formula bound, Håstad 1998 (pp. 3, 31) | 14:3, 14:32 | same |
| SAT, logspace-uniform $\mathsf{NC}^1$, size $n^{1+o(1)}$; van Melkebeek 2004, Thm 1.5 (p. 4) | 14:4 | same |
| No known superlinear bounds for BFE on depth-$d$ $\mathsf{CC}^0[q]$ (p. 4) | 14:4 | same |
| Width-5 branching programs, $\Omega(n^2/\log n)$ (p. 32) | 14:33 | same |
| Open problem $\Omega(n^{1+1/\sqrt d})$, depth-$d$ $\mathsf{CC}^0[6]$ or $\mathsf{TC}^0$ (p. 32) | 14:33 | same |

## 3. Page map, sheet (J-a) to Pub

| J-a page | Pub page(s) |
| --- | --- |
| 1 | 14:1 (front matter continues on 14:2) |
| 3 | 14:3, 14:4 |
| 4 | 14:4 |
| 5 | 14:5 |
| 6 | 14:6, 14:7 |
| 8 | 14:8, 14:9 |
| 9 | 14:9, 14:10 |
| 10 | 14:10 |
| 11 | 14:12 |
| 12 | 14:12, 14:13 |
| 13 | 14:14 |
| 14 | 14:15 |
| 15 | 14:16 |
| 17 | 14:18 |
| 18 | 14:19 |
| 19 | 14:19, 14:20 |
| 20 | 14:21 |
| 21 | 14:21, 14:22 |
| 22 | 14:22, 14:23 |
| 23 | 14:23, 14:24 |
| 24 | 14:25 |
| 25 | 14:26 |
| 26 | 14:27 |
| 28 | 14:29, 14:30 |
| 29 | 14:30 |
| 30 | 14:31 |
| 31 | 14:32, 14:33 |
| 32 | 14:33 |
| 33 to 35 (references) | 14:34 to 14:36 |

Scout's reading: Pub runs about one page behind J-a from Section 3 on.

## 4. Verdict

For every statement of the sheet, the words "version read: an author copy" can be
replaced by "also read in the published text (J. ACM 57(3), Article 14), same in
content", with the page numbers of Section 3; no statement is an exception. The
differences found (front matter, copy-editing, citation style, reference formatting, one
dropped "to appear" reference) touch no statement.

## 5. Not verified

- Pub pages 14:2, 14:17 (Figure 1 is there), 14:28, 14:34 to 14:36 were compared in the
  text layer only, not on page images. The sheet takes no statement from them except the reference data
  (text layer) and the wire count of Thm 3.8, whose 14:18 part was read on an image.
- The whole-text comparison works on text layers. An edit inside a region whose character
  multiset balances (42 regions) was taken to be a displaced script without reading it.
  A change that only swaps symbols of one kind inside such a region (for example two
  exponents exchanged) would pass unseen there; for the statements of Section 2 the page
  images cover this.
- The mapping of glyph codes (Section 1) was inferred from the abstract and a few spot
  checks, not from the fonts. In Pub, byte 0x0B stands for $\ell$ and also for a ceiling
  bracket; both were read on images where they occur in statements.
- The DOI was not resolved again in this run.
