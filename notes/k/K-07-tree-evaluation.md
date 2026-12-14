# K-07. Statement sheet: tree evaluation

Scout run 1 of 14 Dec 2026 (run 327); revised in scout run 2 (run 338) after the audit
`ledger/2026-12-14-K-07-auditor-1.md` (verdict fail). Status claimed: **sourced** for the
statements transcribed below, at the read depth given per source in Sections 0 and 10.
For the paper of Williams the version read is the published STOC text, by the chair's
ruling (`ledger/2026-12-14-K-07-chair-1.md`, item 3); "sourced" is claimed for that
version. Passages that stand only in the two preprints (arXiv v1, ECCC TR25-017) are
marked as such where used. The J. ACM text, the latest version, was not obtained (Section
0.4) and is listed for the owner. Revised in scout run 3 (run 344) after the second audit
`ledger/2026-12-14-K-07-auditor-2.md`, for its defects N1 to N4 only. Every
remark, reading or step marked "scout's" is my own and is unaudited. No proofs, no
rankings. The judgement on hypothesis X3 of `e2/CHARTER.md` and on the kill criterion of
trail C1 is not the sheet's; Section 5.6 only lists what the sources state that bears on
them.

Conventions. "n.s." means: not stated in the source at the place cited. "cm25" is the
author copy of the journal version of Cook and Mertz (Section 0.2). "p." is the page
printed in the file, unless "PDF p." is written. For Goldreich's exposition the printed
page is the PDF page minus one; for Williams, "PDF p." is used throughout (printed page =
PDF page minus one). "(image)" means the formula was read on a
page image at 150 dpi; otherwise it was read on the text layer (Ghostscript
`txtwrite`). In run 338 every page that carries a formula of this sheet was reread on a
page image at 100 to 110 dpi, except the pages listed in Section 9. "via M-07" or "via
K-04" means: taken from that audited sheet.

## 0. Identification and versions

### 0.1 Cook, McKenzie, Wehr, Braverman, Santhanam ("CMW12")

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| Earlier parts | "[BCMSW09] and [BCMSW.A09]" (via M-07) | not sought | no |
| arXiv | arXiv 1005.2642, v1 only (abs page, this run: "[v1] Sat, 15 May 2010"; comment "Journal version of mostly-previously-published work. 47 pages"). Title and first author match | yes (held) | statements compared only where M-07 did |
| Journal | doi 10.1145/2077336.2077337. Crossref (this run): "Pebbles and Branching Programs for Tree Evaluation", Cook, McKenzie, Wehr, Braverman, Santhanam, ACM Transactions on Computation Theory 3(2), pp. 1 to 43, January 2012. OpenAlex (this run): the publisher location is not open; the only open full text is arXiv 1005.2642 | none found | no |
| Journal layout, author copy (Wehr's page) | held: `Cook-McKenzie-Wehr-Braverman-Santhanam-2012-...-TOCT-layout-authorcopy-Wehr-page.pdf`; ACM template with placeholders; 43 pp. (via M-07) | yes | **yes: abstract, Sections 1, 2, 3 (pp. A:1 to A:14), Section 5 opening, Theorem 5.1, Corollary 5.2 (p. A:28, image), Section 5.3 opening and Theorem 5.11 (p. A:36, image), Corollary 5.14, Theorem 5.15 (p. A:39), Section 6 (pp. A:41 to A:42)** |
| Reprint | doi 10.1145/3588287.3588303. Crossref (this run): same title and authors, "Logic, Automata, and Computational Complexity", pp. 261 to 318, 23 May 2023. OpenAlex: closed | none found | no |

Version read: the journal-layout author copy, the latest open version found (as in
M-07). Whether it equals the TOCT text: not determined. Sections 4 and 5.1, 5.2 and the
proofs of Section 5.3 were not read in this run.

### 0.2 Cook, Mertz, "Tree evaluation is in space $O(\log n\cdot\log\log n)$"

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| ECCC report | ECCC TR23-174, 15 Nov 2023. ECCC page (this run): no revision listed. PDF CreationDate 15 Nov 2023 | yes (held) | **list of numbered statements, Sections 1.1, 6, 8 (text layer)** |
| STOC 2024 | doi 10.1145/3618260.3649664. Crossref (this run): "Tree Evaluation Is in Space O(log n · log log n)", Cook, Mertz, Proc. 56th STOC, pp. 1268 to 1278, 10 Jun 2024. First page: "licensed under a Creative Commons Attribution 4.0 International License" | yes: Warwick repository WRAP, eprint 185307 (fetched this run; published layout, 11 pp.) | **pp. 1275 and 1276 on page images (Section 6: Conjecture 1, Lemma 11, Theorems 7, 8, 9); list of numbered statements on the text layer** |
| SIAM J. Comput. | doi 10.1137/24m1690126. Crossref (this run): same title, Cook, Mertz, SIAM Journal on Computing, pp. STOC24-120 to STOC24-150, 10 Oct 2025. OpenAlex: closed | none found | no |
| Author copy of the journal version (cm25) | held: `Cook-Mertz-2025-tree-evaluation-SICOMP-authorcopy-cm25-iuuk.pdf`, from the second author's page (via K-04). 31 pp. Footnote p. 1: "A previous version of this work appeared in STOC'24 as [CM24]". Acknowledgements thank "the reviewers of ECCC, STOC, and SICOMP". PDF metadata date: unreadable (compressed); file title field "CM'24 - Tree Evaluation is in Space O(log n · log log n)" | yes | **Sections 1 to 6, 8, Appendices A, B, C (text layer); Section 7 to the start of 7.2 only; pp. 3, 13, 19, 26 on page images** |

Version read: cm25, the latest open version found. Whether it equals the SICOMP text:
not determined. The SICOMP text is listed for the owner.

Differences seen in two files:

- cm25 Section 1.5 (p. 5) says what changed from STOC: "our previous proof of Theorem 1.3
  gets the wrong asymptotics when the alphabet size $k$ is negligible compared to the
  fan-in $d$"; the journal version uses "a case analysis, using a different 'packed'
  representation". And: the KRW conjecture "was stated incorrectly and in too weak a form".
- STOC Theorem 7 (p. 1275, image) has the same bound as cm25 Theorem 1.3:
  $O(h\log(d\log k)+d\log k)$. Its proof uses $(d+1)\lceil(\log k)/r\rceil$ registers of
  $rs$ bits with $r=\lceil\log(d\log k)\rceil$, $s=2$ (image). Scout's reading: for $k=2$,
  $\lceil(\log k)/r\rceil=1$, so this register space is $(d+1)rs=\Theta(d\log d)$, not
  $O(d\log k)$. This agrees with the source's own remark of Section 1.5, and with cm25
  p. 17 (image): with the plain encoding, "for $a\ge d$ this results in at least
  $a\log\lvert\mathcal K\rvert=\Omega(d\log d)$ space being used to store registers, which
  could violate our target upper bound when $d\gg k$".
- STOC Theorem 8 (p. 1275, image) reads like cm25 Theorem 6.4.
- STOC Conjecture 1 (p. 1275, image): "for almost all functions $g_1,g_2$". cm25
  Conjecture 6.1 (p. 16): "every function $g_1$, and at least a 2/3 fraction of functions
  $g_2$". (The report against cm25 on this point is recorded in K-04, Section 1, row of
  Cook and Mertz; audited.)
- ECCC report: Theorem 18 (p. 14, text layer) gives $O((h+d\log k)\log(d\log k))$ for
  $\mathrm{TreeEval}_{k,d,h}$. The report has no counterpart of Theorem 6.4 among its
  numbered statements (Theorems 1, 2, 3, 10, 15, 16, 18, 19, 21; text layer). Its proof
  of Theorem 2 pads the input (via K-04). Its Conclusion (Section 8) has no paragraph on
  the KRW conjecture; cm25 Section 8 (p. 24) has one. Appendices A and B of cm25 are
  absent from the report.

Numbering map (text layers): report Theorem 10, 15, 16, 18 = cm25 Theorem 4.1, 5.2,
1.2, 1.3 (bound differs for 18, above). STOC Theorem 4, 5, 6, 7, 8, 9, Lemma 11 = cm25
Theorem 4.1, 5.2, 1.2, 1.3, 6.4, 6.5, Lemma 6.3 (scout's matching by content; STOC 4 to
6 read on the garbled text layer only).

Earlier work of the same authors, cited, not opened: Cook, Mertz, "Catalytic approaches
to the tree evaluation problem", doi 10.1145/3357713.3384316 (Crossref this run: STOC
2020, pp. 752 to 760, 22 Jun 2020; OpenAlex: closed; abstract read through OpenAlex only);
Cook, Mertz, "Encodings and the tree evaluation problem", ECCC TR21-054 (not opened).

### 0.3 The exposition: Goldreich, "On the Cook-Mertz Tree Evaluation procedure"

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| ECCC report | ECCC TR24-109, 29 Jun 2024 | yes | no |
| Revision 1 | 30 Jun 2024 | yes | no |
| Revision 2 | 27 Dec 2024. PDF CreationDate 27 Dec 2024. Title page: "Revision 2 of Report No. 109 (2024)", dated December 27, 2024. Saved as `Goldreich-2024-on-the-Cook-Mertz-tree-evaluation-procedure-ECCC-TR24-109-rev2.pdf` | yes | **yes, in full (10 pp., text layer)** |

No DOI found; an arXiv query (author Goldreich, title word "tree") returned no entry.
The source is cited by its ECCC number, as cm25 cites it ([Gol24a]). Version read:
revision 2. Differences from the earlier versions: not determined. The follow-up
Goldreich, "Solving Tree Evaluation in $o(\log n\cdot\log\log n)$ space", ECCC TR24-124
(revision 1, 28 Dec 2024), was not opened; cm25 Appendix B gives its result.

### 0.4 Williams, "Simulating time with square-root space"

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| ECCC report | ECCC TR25-017, 24 Feb 2025; no revision listed. PDF CreationDate 24 Feb 2025. The published text cites it as "the full version of this paper" ([56], published p. 13) | yes (saved) | statements of Theorems 1.1, 2.2, Corollary 3.6, Hypothesis 3.7 compared with arXiv v1 (text layers) |
| arXiv | arXiv 2502.17779, v1 only ("[v1] Tue, 25 Feb 2025"; comment "To appear in ACM STOC 2025"). Title and author match. PDF CreationDate 25 Feb 2025 | yes (saved) | **yes: Sections 1, 2 (PDF pp. 1 to 5), end of 3.1 (PDF p. 8), end of 3.2 and 3.3 (PDF pp. 13, 14), Section 5 (PDF p. 18), end of Appendix A (PDF pp. 26 to 28); a term search of the whole text** |
| STOC 2025, published | doi 10.1145/3717823.3718225. Crossref (run 327): "Simulating Time with Square-Root Space", Williams, Proc. 57th STOC, pp. 13 to 23, 15 Jun 2025. Page 13: "licensed under a Creative Commons Attribution-NonCommercial 4.0 International License". Owner copy, held: `Williams-2025-simulating-time-square-root-space-STOC-published-owner-copy-3717823.3718225.pdf` (11 pp.) | yes (owner copy) | **yes, run 338: pp. 13 to 17, 20, 21 on page images (abstract; Sections 1, 2; Section 3 to the start of 3.2; the end of 3.2; 3.3; the end of 4 with 4.1; 5 to the end of p. 21)**; references [8] and [56] on the text layer |
| J. ACM | doi 10.1145/3798104. Crossref (run 327): same title, Williams, Journal of the ACM 73(3), pp. 1 to 25, 16 Jun 2026; licence CC BY 4.0. Archived landing page of 16 May 2026 (Internet Archive, HTTP 200): "Just Accepted"; "Received: 15 August 2025", "Revised: 15 August 2025", "Accepted: 17 February 2026", "Online AM: 09 April 2026"; CC BY | open by licence; no copy obtained (below) | abstract only, on the archived landing page |

What was tried for the J. ACM text (14 Dec 2026, run 338; one ordinary request each,
generic client name):
- the publisher: `https://doi.org/10.1145/3798104`, redirected to the landing page on
  dl.acm.org: HTTP 403 (run 327: the PDF URL also HTTP 403);
- the author's pages: `people.csail.mit.edu/rrw/` and `projects.html` (HTTP 200): the
  entry for this paper links ECCC and a video only;
- institutional repository: OpenAlex lists MIT DSpace handle 1721.1/164608 with a file
  named for the STOC DOI; its file refused a scripted request in run 327 (HTTP 405); no
  deposit of the J. ACM text is listed;
- archived copies: the Internet Archive index holds, for the PDF URL, only redirects
  (HTTP 302, 17 and 18 May 2026); no capture of the PDF, the full-text HTML or the e-reader
  view. Only the landing page was captured (above).

Versions read: the published STOC text, the version read by the chair's ruling, and
arXiv v1 beside it. Statements of this paper in the sheet (Sections 1, 3, 4.1, 5.4, 6, 7
and 8) are **sourced for these versions only**: for the published text, and for arXiv
v1 where a passage stands only in the preprints. The J. ACM text, the latest version, was
not read; it is listed for the owner.

Differences seen in two files:
- Published STOC text against arXiv v1: Theorem 1.1 and the definitions of
  $\mathsf{TIME}$, $\mathsf{SPACE}$ (p. 13), Corollary 1.4 (p. 14), the problem and footnote
  4 (p. 14), the relaxed problem and Theorem 2.2 (p. 15), Theorem 3.1 and its parameters
  (pp. 16, 17), the parameters of the main proof, Corollary 3.6 and Hypothesis 3.7 (p. 20),
  and the "Theorem" of Section 5 (p. 21) read alike (images against the arXiv text layer).
- The abstract differs in one phrase: published "require at least $n^{2-\varepsilon}$
  time on every multitape Turing machine" (p. 13); arXiv "require $n^{2-\varepsilon}$ time
  on a multitape Turing machine".
- The published text has no appendix. It sends the overview of the Cook-Mertz algorithm
  to "the Appendix of the full version [56]" (p. 15), and the generalization to
  $d$-dimensional machines (Theorem 1.5) to the full version (p. 14). So the quotations
  of Section 3 from Williams' Appendix A stand in the two preprints only: arXiv v1
  (Appendix A; the passages on PDF p. 27) and ECCC TR25-017, the full version [56] ("A Appendix: An
  Overview of The Cook-Mertz Procedure", PDF p. 24; "worst-case to arbitrary-case", PDF
  p. 26; "bits for each level of recursion", PDF p. 27; text layer); they are absent from
  the published text.
- J. ACM against the others: the abstract on the archived landing page reads like the
  arXiv and STOC abstracts (scout's comparison of the texts). Everything else: not
  determined.

### 0.5 Mertz, PhD thesis (held, used in Sections 4, 5 and 7)

"The Complexity of Composition: New Approaches to Depth and Space", University of
Toronto, 2022. Identification as in K-27 (scout note, not audited): author page
`iuuk.mff.cuni.cz/~iwmertz/notes/m22.complexity_of_composition.pdf`. No DOI and no
arXiv identifier found (OpenAlex title search, this run). Read: thesis pp. 9 to 11, 60,
100 to 101, 104 to 105, text layer (pp. 9 and 10 also on images, run 338).

## 1. The problem in each source

| Source | Tree | Values | Node functions | Input length | Output |
| --- | --- | --- | --- | --- | --- |
| CMW12, Def. 2.1 (p. A:7) | balanced $d$-ary tree $T^h_d$, $d,h,k\ge2$; "the height of a tree is the number of levels", so $T^2_2$ has 3 nodes (p. A:7) | leaves in $[k]$ | each non-leaf node $i$ "independently labeled" with $f_i:[k]^d\to[k]$, given as $k^d$ numbers (p. A:2) | $k$-way BP: $m=\frac{d^{h-1}-1}{d-1}k^d+d^{h-1}$ arguments in $[k]$ (p. A:8). Binary string: $\lvert X\rvert=\Theta(d^hk^d\log k)$, eq. (5), p. A:12 | $FT^h_d(k)$: the root value. $BT^h_d(k)$: is it 1 |
| CMW12, Section 2.2 (p. A:9) | as above | as above | $\widehat{FT}$, $\widehat{BT}$: "all functions assigned to internal nodes" are the same; one copy of the table is given | n.s. as a formula; Theorem 2.5's proof: the bits of $\hat I$ are dominated by $O((Nk)^d\log(Nk))$ | as above |
| cm25, p. 1 | "rooted full binary tree of height $h$" (convention for height: n.s.) | leaves in $[k]$ | each internal node a function $[k]\times[k]\to[k]$ "represented explicitly as a table of $k^2$ values" | "size $2^h\cdot\mathrm{poly}(k)$" (p. 1) | the root value |
| cm25, Def. 6.2 (p. 17) | $\mathrm{TreeEval}_{k,d,h}$: "each internal node has $d$ children" | as above | a table per node (implied by the length) | $d^h\cdot k^d\log k$ (pp. 17, 19); for $k=2$, $\log n=O(h\log d+d)$ (p. 17) | the root value |
| Goldreich rev. 2, p. 1 | binary tree of height $h$; internal nodes $U=\bigcup_{i=0}^{h-1}\{0,1\}^i$, leaves $\{0,1\}^h$ | $\ell$-bit strings | a gate $f_u:\{0,1\}^{\ell+\ell}\to\{0,1\}^\ell$ for every $u\in U$ | $(2^h-1)\cdot(2^{2\ell}\cdot\ell)+2^h\cdot\ell=\exp(\Theta(h+\ell))$ | the root value $v_\lambda$ |
| Williams, published pp. 14, 15 (images); arXiv v1 PDF pp. 3, 5 | complete $d$-ary tree of height $h$; relaxed (pub. p. 15; arXiv PDF p. 5): height at most $h$, inner node $v$ has $k_v\le d$ children | $b$-bit strings; footnote 4: the "usual setup" has $k=2^b$ | a function from $d\cdot b$ bits to $b$ bits per inner node, "presented as a table of $2^{d\cdot b}$ values" | n.s. | "whether the first bit of the root's value equals 1" |

Where the sources differ:

- Height: CMW12 counts levels (p. A:7). Goldreich counts edges (leaves at depth $h$).
  cm25 and Williams: n.s.
- Function or decision problem: CMW12 has both. cm25 and Goldreich compute the root value.
  Williams decides its first bit.
- One table per node in all four definitions of the main problem. Only CMW12 defines the
  version with one common table ($\widehat{FT}$, $\widehat{BT}$, Section 2.2).
- Williams relaxes completeness of the tree (PDF p. 5).
- Size of values: $[k]$ (CMW12, cm25) against $\ell$ or $b$ bits (Goldreich, Williams).
  Scout's reading: $\ell=b=\log k$.

## 2. The result of Cook and Mertz (cm25)

Model and uniformity for every bound of this section. Problem: as in Section 1. Model:
deterministic space; the source writes $\mathsf L=\mathsf{SPACE}(O(\log n))$ (p. 1); the
machine model is n.s. Basis: not applicable. Size measure: space in bits. Depth: not
applicable. Uniformity: uniform algorithms, via space-uniform register programs
(Definition 2.2, p. 6; Proposition 2.5, p. 6: if a space-$c$ uniform register program with
$s$ registers over a ring $R$ and $t$ instructions cleanly computes a Boolean function $f$
on $n$ variables, then $f$ can be computed in space $O(c+s\log\lvert R\rvert+\log t)$).

| Number, page | Statement (every parameter) |
| --- | --- |
| Theorem 1.1, p. 3 (image) | TreeEval can be computed in space $O(\log n\cdot\log\log n)$. "TreeEval" without parameters means $\mathrm{TreeEval}_{k,h}$ (p. 26) |
| Theorem 4.1, p. 8 | $\mathrm{TreeEval}_{k,h}$ in space $O((h+\log k)\cdot\log\log k)$ |
| Theorem 5.2, p. 14 | $\mathrm{TreeEval}_{k,h}$ in space $O(h\log\log k+\log k)$. "subsumed by Theorem 1.3" (p. 14) |
| Theorem 1.2, p. 3 (image); p. 14 | Let $h:=h(k)$ with $h=O(\frac{\log k}{\log\log k})$. Then $\mathrm{TreeEval}_{k,h}\in\mathsf L$ |
| Theorem 1.3, p. 3 (image); proof pp. 17 to 19 (p. 19 image) | $\mathrm{TreeEval}_{k,d,h}$ in space $O(h\log(d\log k)+d\log k)$. No restriction on $k,d,h$ in the statement. Section 6.3 (p. 19): an algorithm in space $O(\log n\cdot\log\log n)$ "for every setting of $k$, $d$, and $h$". The proof splits $d<\frac12\sqrt k$ ("As long as $k>1$", $r=\log(2d\log k)$, $s=2$) from $d\ge\frac12\sqrt k$ (packed values, $c=(\log d+1)/(\log k+1)$, $s=2$, space $O(h\log d+d\log k)$) |
| Theorem 6.4, p. 19 (image) | Let $d:=d(k)$ with $d\ge(\log k)^{\Omega(1)}$. Then $\mathrm{TreeEval}_{k,d,h}\in\mathsf L$. $h$ is unrestricted. Proof: Theorem 1.3, which "for $\log k\le d^{O(1)}$ is at most $O(h\log d+d\log k)$, which is $O(\log n)$ as $n=O(d^h\cdot k^d\log k)$". After it: "should mostly be interpreted as a statement about large fan-in TreeEval"; the source says it gives nothing beyond earlier results for $d=O(1)$, for any alphabet size (p. 19); "applying Theorem 6.4 to $\mathrm{TreeEval}_{2,d,h}$ for large enough $d$ immediately yields Theorem 1.4" |
| Theorem B.1, p. 25 ([Sto23, Gol24b]) | TreeEval in space $O(\log n\cdot\log\log n/\log\log\log n)$ |
| Lemma B.2, p. 26 (image) ([Sto23, Gol24b]) | $\mathrm{TreeEval}_{k,d,h}$ in space $O(h\log d+\frac ht\log\log k+d^t\log k)$ for any integer $t=t(k,d,h)\in\{1,\dots,h\}$. Proof: merge $t$ levels into one node of fan-in $d^t$ |
| Theorem B.3, p. 26 (image) | With $n=\Theta(d^hk^d\log k)$: $\mathrm{TreeEval}_{k,d,h}$ in space $O(\log n\cdot\log\log n/\log\log\log n)$ |
| Theorem B.4, p. 27 ([Sto23, Gol24b]) | Let $k:=k(d,h)$ with $\log k\le(h\log d)^{1-\Omega(1)}$. Then $\mathrm{TreeEval}_{k,d,h}\in\mathsf L$ |
| Theorem 1.4, p. 3 (image); Theorem 6.5, p. 20; Lemma 6.3, p. 17; Conjecture 6.1, p. 16 | See Section 5 |
| Theorem 1.5, p. 4; Theorem 7.3, p. 22 | Catalytic branching programs. Not read beyond the statements listed in Appendix C (pp. 27 to 28) |

[Sto23] is "Private correspondence, 2023" (reference list, p. 31).

### 2.1 Values of one bit, fan-in that grows, one table for all nodes

A statement about the source only. Not a verdict on N50.

- **Values of one bit** ($k=2$). Printed: the proof of Theorem 6.5 (p. 20) applies
  Theorem 6.4 to $\mathrm{TreeEval}_{2,d,h}$ with $d=\Theta(\log n)$,
  $h=\Theta(\log n/\log\log n)$, $d^h\cdot2^d=n$, and concludes
  $\mathrm{TreeEval}_{2,d,h}\in\mathsf L$. p. 19 says the same for "large enough $d$".
  Theorem 1.3 holds "for every setting of $k$, $d$, and $h$" (p. 19).
  Scout's step (one line, marked): with $k=2$, $\log(d\log k)=\log d$, so Theorem 1.3
  gives space $O(h\log d+d)$. Scout's remark: the hypothesis of Theorem 6.4 is written
  asymptotically in $k$; for $k=2$ fixed, the condition the proof uses is
  $\log k\le d^{O(1)}$ (p. 19), which every $d\ge1$ meets.
- **Fan-in that grows.** Printed: Theorems 1.3 and 6.4, with $d=d(k)$ in 6.4; Theorem 6.5
  with $d=\Theta(\log n)$.
- **Version caveat for $k=2$ and large $d$.** This is the case of the error that cm25
  Section 1.5 (p. 5) names in the STOC proof (Section 0.2). The ECCC report's Theorem 18
  gives, for $k=2$, $O((h+d)\log d)$ (scout's substitution), not logarithmic space.
- **One table shared by all nodes.** n.s. in cm25. Every node has its own table (p. 1;
  the length $d^h\cdot k^d\log k$, p. 17). Lemma 6.3's proof (p. 17) fixes "each internal
  $\mathrm{TreeEval}_{2,d,h}$ node at height $\ell$ to $f_\ell$", one function per level,
  and calls the result "the iterated composition of all $f_1,\dots,f_\ell$".
  CMW12 Theorem 2.5 (p. A:9, text layer) treats the shared version in the other direction:
  any $Nk$-way BP for $\widehat{FT}^h_d(Nk)$ (resp. $\widehat{BT}$) gives a $k$-way BP for
  $FT^h_d(k)$ (resp. $BT$) with no more states, $N=(d^h-1)/(d-1)$, deterministic iff the
  first is; and $BT_d(h,k)$ is log space reducible to $\widehat{BT}_d(h,k)$. The shared
  instance uses values $\langle i,x\rangle\in[Nk]$: the alphabet grows from $k$ to $Nk$.
  p. A:10: "in practice this assumption is not helpful in proving a lower bound".
  Scout's step (marked, not used for a verdict): an instance with one shared table maps
  to an instance with a table at each node by copying the table; for $k=2$ the copy has
  length $d^h2^d$ in the source's count, and the copy can be written in logarithmic
  space.
- **Places in print that the conclusion of N50, claim 3, would use** (listed only;
  whether it follows is not for the sheet): CMW12 p. A:7: a machine in space $s(n)$,
  $s(n)\in\Omega(\log n)$, gives branching programs with $2^{O(s(n))}$ states; cm25
  Lemma 6.3's proof: fixed node functions give the iterated composition.

## 3. The cost per level

What the sources say the method pays per level:

- cm25, footnote 6, p. 13 (image): "tracking where we are within the recursive calls
  requires up to $h$ stack frames, each storing a number $j\in[\lvert\mathcal K\rvert-1]$,
  plus $O(\log k)$ bits", in total $O(h\log\lvert\mathcal K\rvert+\log k)$. With
  $\lvert\mathcal K\rvert=O(\log k)$ (p. 12) this is $O(\log\log k)$ bits per level.
  The registers ($3\lceil\log k\rceil$ over $\mathcal K$, p. 12) are shared by all levels.
- cm25, proof of Theorem 5.2, pp. 14 to 15: registers cost $O(rs+s\log k)$ in total; the
  position in the program costs $O(hrs+\log\log k)$ (p. 14); the choice
  $r=\lceil\log\log k\rceil$, $s=2$ is on p. 15.
- Goldreich, p. 2: "rather than holding $\ell$ bits in the local memory of each recursive
  level, we shall store only $O(\log\ell)$ bits per level". p. 5: a global memory of
  length $O(h+\ell\cdot\log\ell)$ and "a local memory of length $\log_2m=O(\log\ell)$,
  which is used only for recording $j\in[m]$". Lemma 5 (p. 7, recursive composition in the
  global-tape model, from Goldreich's 2008 book, Lem. 5.10): space
  $L+\sum_{i=1}^{t-1}(l_i+\log_2l_i)$, with global tape $L$ and local tapes $l_i$.
- Williams, in the two preprints only (arXiv v1, Appendix A, PDF p. 27; ECCC TR25-017,
  Appendix A, PDF p. 27, text layer; the published STOC text has no appendix, Section
  0.4): the local storage holds $i\in[m]$, $r\in[d]$ and $O(1)$ bits;
  "This takes $O(\log(d\cdot b))$ bits for each level of recursion, and
  $O(h\cdot\log(d\cdot b))$ space overall."
- Williams, published p. 20 (image; also arXiv PDF p. 14), for his instances: the
  procedure "uses $O((t(n)/b(n))\cdot\log b(n))$ space to specify the current node $v$ of
  $G'$ being examined (given by a path from that node $v$ to the node $(1,B)$) as well as
  an element from a field of size $\mathrm{poly}(b(n))$ for each node along that path",
  and "also reuses $O(b(n))$ space at each node".

Where the saving comes from, in the sources' words:

- The cost the method avoids, cm25 pp. 1 to 2: after computing one child, "remembering
  the value we have computed on one side, using $\log k$ bits of memory", which "would
  inductively give a space $\Omega(h\log k)$ algorithm".
- cm25 pp. 8 to 9: values are added into registers ("clean computation", Definition 2.3);
  "we have no control over how any registers are initialized. This restriction will cause
  us some trouble, but is the key to using less space."
- cm25 Lemma 4.4 (p. 10): for a degree-$d$ polynomial $q$ over a field $\mathcal K$ with
  $m=\lvert\mathcal K\rvert-1>d$ and a primitive root of unity $\omega$ of order $m$,
  $\sum_{j=1}^m-1\cdot q(\omega^j\tau_1+x_1,\dots,\omega^j\tau_n+x_n)=q(x)$ for all
  $\tau,x$. Lemma 4.5 (p. 10): the program for a node has $m$ copies of each child
  program and its inverse, plus $5m\lceil\log k\rceil$ instructions.
- cm25 p. 3: the algorithm avoids the read-once restriction "by repeatedly recomputing
  values", and the thrifty restriction "by relying on every value in the table of any
  internal node, not only the one corresponding to the true inputs".
- Goldreich p. 1: the roots of unity are "merely a special case of univariate polynomial
  interpolation". p. 6: "we can use univariate polynomial interpolation based on any
  $2\ell'+1$ points".
- Williams, in the two preprints only (arXiv v1, Appendix A, PDF p. 27; ECCC TR25-017,
  Appendix A, PDF p. 26, text layer): a "type of 'worst-case to arbitrary-case' reduction".

The limit the sources name:

- cm25 Appendix A (p. 25): $d+1$ evaluations are necessary for a general degree-$d$
  polynomial; "it would seem that we cannot decrease the amount of recursion at each node
  below $\Omega(\log k)$ calls without changing our approach". Appendix B (p. 27): Lemma B.2
  "circumvents this issue" by merging levels.
- Goldreich p. 6: "The stumbling block for our approach is that we use $O(\log\ell)$ bits
  of local storage for indexing $\mathrm{poly}(\ell)$ different evaluations"; whether
  $\mathrm{TrEv}_{h,\ell}$ is in space $O(\ell+h)$ "remains open".

## 4. The conjectured bound that failed, and the restricted models

### 4.1 What CMW12 conjectures

- p. A:2: "We conjecture that $BT_d(h,k)$ does not lie in $\mathsf{NL}$." A proof "would
  separate $\mathsf{NL}$ and $\mathsf{LogCFL}$, and hence (by (1)) separate $\mathsf{NC}^1$
  and $\mathsf{NC}^2$".
- p. A:3: black pebbling gives $O(k^p)$ states; "we suspect that it may be tight for trees
  of any height".
- p. A:4: **Thrifty Hypothesis**: "Thrifty BPs are optimal among $k$-way BPs solving
  $FT^h_d(k)$." Proving it for deterministic BPs "would show $\mathsf L\ne\mathsf{LogDCFL}$",
  and for nondeterministic BPs "would show $\mathsf{NL}\ne\mathsf{LogCFL}$" (p. A:4, image).
  Open Problem 1 (p. A:41): prove or disprove it.
- Open Problem 6 (p. A:42): for all $h\ge2$ and all sufficiently large $k$, every
  deterministic BP solving $FT^h_2(k)$ requires at least $(k+1)^h$ states.
- Fact 1 (p. A:4, image): a lower bound $\Omega(k^{r(h)})$, for any unbounded function
  $r(h)$, on the number of states required to solve $FT^h_d(k)$ implies
  $\mathsf L\ne\mathsf{LogCFL}$ ("Theorem 3.1 and Corollary 3.3"). The model of
  branching program is n.s. in Fact 1.
- Corollary 3.3 (p. A:12, image): fix $d\ge2$ and any unbounded function $r(h)$. If
  $\#\mathrm{detFstates}^h_d(k)\in\Omega(k^{r(h)})$, then $BT_d(h,k)\notin\mathsf L$. If
  $\#\mathrm{ndetFstates}^h_d(k)\in\Omega(k^{r(h)})$, then $BT_d(h,k)\notin\mathsf{NL}$.
  The bound is on the function problem $FT^h_d(k)$: deterministic $k$-way BPs for
  $\mathsf L$, nondeterministic for $\mathsf{NL}$; the conclusion is about the Boolean
  problem.
- A space bound $\Omega(h\log k)$ or $\Omega(\log^2n)$ is n.s. in CMW12 in that form
  (scout's search of the text layer for "log2", "h log k", "Savitch").

How later sources state the conjecture:

- cm25 p. 2: CMW12 "hypothesize that $\Omega(h\log k)$ space is optimal, leading them to
  conjecture that TreeEval separates $\mathsf L$ —in fact, even $\mathsf{NL}$— from
  $\mathsf P$".
- Goldreich p. 1: "The problem was conjectured to require space $\Omega(\log^2n)$, but this
  conjecture was already refuted in [3, 4]" (Cook, Mertz 2020 and 2021), "who showed an
  algorithm that uses $O((\log^2n)/\log\log n)$ space".
- Mertz thesis p. 9: CMW12 "conjectured that it requires space
  $\Omega(h\log k)=\omega(h\log d+2\log k)$"; "Cook et al. conjectured that this pebbling
  algorithm is indeed optimal".
- Williams, published p. 14 (image; arXiv PDF p. 3): the authors of CMW12 "conjectured that TREE EVALUATION is not in $\mathsf{NL}$";
  "Recent algorithmic work has led to significant skepticism that this conjecture is
  true."

What became of it:

- cm25 p. 2: Cook and Mertz 2020, 2021 "showed that the $\Omega(h\log k)$ argument does not
  hold", with space $O(h\log k/\log h)$, that is $O(\log^2n/\log\log n)$. Theorem 1.1 then
  gives $O(\log n\cdot\log\log n)$; Theorem B.1 gives
  $O(\log n\cdot\log\log n/\log\log\log n)$.
- cm25 p. 24: whether $\mathrm{TreeEval}\in\mathsf L$ is open: "Both answers are entirely
  possible". The conjecture $BT\notin\mathsf{NL}$ is not settled in any source read.
- Cook, Mertz 2020, abstract only (OpenAlex): the straightforward branching program uses
  $\Theta((k+1)^h)$ states, and "Until now no better deterministic algorithm was known";
  their branching programs beat it for some ranges of $h$ against $k$. Formulas of that
  abstract were garbled in the index and are not used. Full text not opened. Scout's
  remark: this bears on Open Problem 6 of CMW12; the exact ranges are not determined.
- The Thrifty Hypothesis: no source read states whether it is refuted. Scout's remark
  (not for a verdict): whether cm25 Theorem 5.2, read through the state count $2^{O(s)}$
  of CMW12 p. A:7, contradicts the hypothesis for fixed large $h$ is not stated in the
  sources read; proposed as a follow-up.

### 4.2 Lower bounds proved in CMW12, each with its model

Rule 4 for all rows: problem as named; basis not applicable (each state queries one
element of the input tuple and branches $k$ ways, p. A:3); size measure: states; depth
(length): n.s.; uniformity: non-uniform ("all of our lower bounds are nonuniform", p. A:3).
Cycles are allowed (p. A:7).

| Number, page | Model | Problem, parameters | Bound |
| --- | --- | --- | --- |
| Corollary 5.2, p. A:28 (image) | deterministic $k$-way BP, unrestricted | $FT^3_d(k)$, all $d\ge2$ | $\Theta(k^{2d-1})$ |
| Corollary 5.2, p. A:28 (image) | deterministic $k$-way BP | $BT^3_d(k)$ | $\Theta(k^{2d-1}/\log k)$ |
| Corollary 5.2, p. A:28 (image) | nondeterministic $k$-way BP | $BT^3_d(k)$ | $\Theta(k^{(3/2)d-1/2})$ |
| Theorem 5.11, p. A:36 (image) | deterministic thrifty BP | $BT^h_2(k)$, any $h,k$ | at least $k^h$ states |
| Corollary 5.14, p. A:39 | deterministic thrifty BP | $BT^h_2(k)$ | at least $\sum_{2\le l\le h}k^l$ states |
| Theorem 5.15, p. A:39 (text layer; its sentence on p. A:36 on the image) | nondeterministic thrifty BP | $BT^4_2(k)$ | $\Omega(k^3)$ states |
| Theorems 5.5 to 5.10, pp. A:31 to A:36 | deterministic and nondeterministic $k$-way BP, height 3 and special function problems | not read in this run beyond Theorem 5.10 (p. A:36, image: $k^3$ states for $\mathit{SumMod}^3_2(k)$) | |

Upper bounds of the same paper, for comparison (Theorem 5.1, p. A:28, image): for all
$h,d\ge2$, $\#\mathrm{detFstates}^h_d(k)=O(k^{(d-1)h-d+2})$;
$\#\mathrm{detBstates}^h_d(k)=O(k^{(d-1)h-d+2}/\log k)$ for $h\ge3$;
$\#\mathrm{ndetBstates}^h_d(k)=O(k^{(d-1)(h/2)+1})$; the first and third by thrifty
programs. Section 6 (p. A:41): Theorem 5.11 is "taken from [Wehr 2010]", which proves the
same bound for "less-thrifty" BPs.

### 4.3 Restricted models in later sources

- cm25 abstract (p. 1): "space lower bounds of $\Omega(\log^2n)$ are known for multiple
  restricted models".
- cm25 p. 2 names them: thrifty algorithms [CMW+12]; read-once programs [EMP18]; the
  nondeterministic extensions [Liu13, IN19]. Not opened in this run. Identifiers resolved:
  - [EMP18]: Edmonds, Medabalimi, Pitassi, "Hardness of Function Composition for Semantic
    Read once Branching Programs", doi 10.4230/LIPIcs.CCC.2018.15 (DataCite, 2018).
    Scout's remark: the reference list of cm25 (p. 29) prints doi
    10.4230/LIPICS.ICALP.2016.36, which resolves to another paper: Cook, Edmonds,
    Medabalimi, Pitassi, "Lower Bounds for Nondeterministic Semantic Read-Once Branching
    Programs", ICALP 2016.
  - [Liu13]: arXiv 1311.0293, "Pebbling Arguments for Tree Evaluation", David Liu, v1 of
    1 Nov 2013.
  - [IN19]: doi 10.1145/3282433, "Read-Once Branching Programs for Tree Evaluation
    Problems", Iwama, Nagao, ACM TOCT (Crossref date 27 Nov 2018).
- The exact models and bounds of these three: not determined (not opened).

## 5. Depth

### 5.1 CMW12

- p. A:2 to A:3: for each constant $k=k_0\ge2$, $BT_d(h,k_0)$ "is an easy generalization of
  the Boolean formula value problem for balanced formulas, and hence it is in
  $\mathsf{NC}^1$ and $\mathsf L$. Thus it is important that $k$ be an unbounded input
  parameter."
- p. A:6, on Karchmer, Raz, Wigderson: they "suggested proving that the circuit depth
  required to compose a Boolean function with itself $h$ times grows appreciably with
  $h$"; the universal composition relation conjecture was proved by Edmonds and others
  and by Håstad and Wigderson, "yet no sufficiently strong unrestricted circuit lower
  bounds could be proved using it so far". Edmonds, Impagliazzo, Rudich, Sgall "noted
  that the approach would in fact separate $\mathsf{NC}^1$ from $\mathsf{AC}^1$", and
  named the Iterated Multiplexor: "composing in a tree-like fashion a set of explicitly
  presented Boolean functions, one per tree node". "Our problem $FT^h_d(k)$ can be
  considered as a generalization of the Iterated Multiplexor problem in which the
  functions map $[k]^d$ to $[k]$ instead of $\{0,1\}^d$ to $\{0,1\}$."
- Theorem 3.1 (p. A:12): $BT_d(h,k)\in\mathsf{LogDCFL}$, even with $d$ an input parameter.
  Chain (1) (p. A:2) places $\mathsf{LogCFL}\subseteq\mathsf{AC}^1\subseteq\mathsf{NC}^2$,
  and $\mathsf{LogDCFL}$ lies between $\mathsf L$ and $\mathsf{LogCFL}$ (p. A:2). Scout's
  step (marked): together these give circuits of depth $O(\log^2n)$; the source does not
  print this conclusion.
- For each constant $k=k_0\ge2$ the first bullet places $BT_d(h,k_0)$ in $\mathsf{NC}^1$
  (p. A:3, image). For unbounded $k$, a lower or upper bound on the formula depth of tree
  evaluation: n.s. (the scout's step above gives depth $O(\log^2n)$ for circuits, not a
  printed statement). An analogue of any method for depth: n.s.

### 5.2 Cook and Mertz (cm25)

- Conjecture 6.1 (p. 16; image of p. 16 via K-04): $\mathrm{depth}(f)$ is the least depth
  of a fan-in two formula (AND, OR, NOT, p. 16). For large enough $n_1,n_2$, every
  $g_1:\{0,1\}^{n_1}\to\{0,1\}$ and at least a $2/3$ fraction of
  $g_2:\{0,1\}^{n_2}\to\{0,1\}$:
  $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)-O(1)$. "this
  conjecture can be weakened by increasing the $O(1)$ subtractive term".
- Lemma 6.3 (p. 17): Conjecture 6.1 implies
  $\mathrm{depth}(\mathrm{TreeEval}_{2,d,h})=\Omega(dh)$. Proof: random $f_\ell$ per level,
  each of formula depth $d/2$ with probability $99/100$; the node functions at height
  $\ell$ are fixed to $f_\ell$; the result is the iterated composition; depth
  $h\cdot(d/2-O(1))$.
- Theorem 6.5 (p. 20): under Conjecture 6.1 some function in $\mathsf L$ requires formulas
  of depth $\Omega(\log^2n/\log\log n)$; $d=\Theta(\log n)$, $h=\Theta(\log n/\log\log n)$,
  $d^h\cdot2^d=n$. p. 20: "any weakening which implies that $\mathrm{TreeEval}_{2,d,h}$
  requires superlogarithmic formula depth is sufficient".
- Theorem 1.4 (p. 3, image): KRW implies $\mathsf L\not\subseteq\mathsf{NC}^1$. p. 3:
  Cook, Mertz 2020, 2021 gave space $O(\log^2n/\log\log n)$, "asymptotically the same as
  the lower bound on formula depth implied by the KRW conjecture; thus it was possible for
  the KRW conjecture and $\mathsf L\subseteq\mathsf{NC}^1$ to both be true. This is no
  longer possible".
- p. 4: "any statement that implies TreeEval with alphabet size $k=2$ requires formula
  depth $\omega(\log n)$ is sufficient"; the strongest version gives depth
  $\Omega(\log^2n/\log\log n)$ for $\mathsf L$, "which nearly meets the upper bound of
  $O(\log^2n)$ given by $\mathsf L\subseteq\mathsf{NC}^2$". Takeaways (p. 4): a
  superpolynomial size separation of non-uniform formulas from uniform branching
  programs; "proving formula lower bounds for TreeEval via KRW is formally no easier than
  proving the same lower bounds for e.g. st-connectivity"; "any continued belief in the
  KRW conjecture now represents a bet that the ability to handle composition is the
  factor that separates space and formulas".
- p. 2: KRW "states that a similar logic holds for formula depth, with the upshot being
  that TreeEval separates $\mathsf P$ from" $\mathsf{NC}^1$. p. 2: the catalytic model of
  Buhrman and others builds on Barrington and on Ben-Or, Cleve; full memory helps "unless
  $\mathsf L$ can compute log-depth threshold circuits".
- Section 8 (p. 24): "since our main theorem can and should be read as a failure of
  composition theorems in the space-bounded case, it is natural, possibly more so than
  before, to also believe that they could fail for formulas as well". The contrapositive
  of Theorem 1.4: if deterministic uniform logspace has formulas of depth
  $o(\log^2n/\log\log n)$, "then the KRW conjecture falls in tandem".
- A formula, or a depth bound, for tree evaluation below $\Omega(dh)$: n.s. An analogue of
  the method for depth or for formulas: n.s.

Rule 4 for Lemma 6.3 and Theorem 6.5: problem $\mathrm{TreeEval}_{2,d,h}$; model fan-in
two formulas; basis AND, OR, NOT; size measure: n.s. (the measure is depth); depth
$\Omega(dh)$, resp. $\Omega(\log^2n/\log\log n)$; uniformity: non-uniform formulas (p. 4).
Conditional on Conjecture 6.1. (Same rows in M-07 Section 2.4 and K-04 Section 3,
audited.)

### 5.3 Goldreich (rev. 2)

Formulas, circuit depth, KRW, composition of Boolean functions: n.s. (read in full;
term search for "formula", "depth", "KRW", "Karchmer", "circuit" finds only the
interpolation formula and the recursive composition of space, Lemma 5). The word
"composition" there means composition of oracle machines in space (p. 7).

### 5.4 Williams (published STOC text, with arXiv v1)

- Formula depth of tree evaluation, KRW, an analogue of the method of Cook and Mertz for
  depth: n.s. (term search of the arXiv text; the published pages read on images, below).
- Published p. 16 (image; arXiv PDF p. 8): building the tree evaluation instance from the
  computation graph "is analogous to how depth-$d$ Boolean circuits of fan-in $F$ can be
  modeled by formulas of depth-$d$ and size at most $O(F^d)$, by tracing over all possible
  paths from the output gate of the circuit to an input gate". This is an analogy for the
  reduction from time to tree evaluation, not for the method of Cook and Mertz.
- Published p. 15 (image), Section 2.1: Paterson and Valiant [37] "showed that circuits of
  size $s$ can be simulated by depth $O(s/\log s)$ circuits"; Dymond and Tompa [11]
  "showed that time $t$ can be simulated in alternating time $O(t/\log t)$".
- Published p. 20 (image), after Hypothesis 3.7: results such as [11, 37] "which prove
  $\mathsf{TIME}[t]\subseteq\mathsf{ATIME}[t/\log t]$ and that circuits of size $t$ can be
  simulated in depth $O(t/\log t)$, prove that the hypothesis is actually true for
  $b=\Theta(1)$". (arXiv v1, PDF p. 14: "Results such as [PV76, DT85] which show that".)
- Section 5 (published p. 21, image; arXiv PDF p. 18) asks: "Is there an $\varepsilon>0$
  such that $\mathsf{TIME}[t]\subseteq\mathsf{ATIME}[t^{1-\varepsilon}]$?" The source does
  not link this question to the depth of tree evaluation.

### 5.5 Mertz thesis (2022, before Cook, Mertz 2024)

- p. 9: "it was conjectured by Karchmer, Raz, and Wigderson [KRW95] that
  $\mathrm{TreeEval}_{2,d,h}$ requires formulas of depth
  $\Omega(dh)=\omega(h\log d+d\log 2)$, which would imply that
  $\mathrm{TreeEval}\notin\mathsf{NC}^1$". Footnote 5: $k=2$ is natural for formulas;
  for larger $k$ the $\log k$ output bits are computed by formulas in parallel, so "we gain
  nothing in either the upper or lower bound on formula depth". (The attribution to KRW95
  is the thesis's; KRW95 not checked here.)
- p. 10, Table 1.1: $(k,d,h)=(2,\log n,\frac{\log n}{\log\log n})$ is the "iterated
  multiplexor", with "KRW $\to$ IM $\notin\mathsf{NC}^1$"; $(\ge2,2,3)$ is the "z-f
  conjecture: space $=\log k+\log k$"; $(\mathrm{poly}\,n,2,\log n)$ is the original
  usage.
- p. 10: the results "go in opposite directions": support for a composition lower bound
  for formulas, and a space-efficient algorithm "which flies in the face of both the
  composition framework at large" and earlier work.
- p. 104: tree evaluation "lies in $\mathsf{AC}^1$" ("It is not hard to see"); it "is
  known as the Iterated Multiplexor Problem"; $\mathsf{LogDCFL}$ "is equivalent to the
  class of multiplexor circuits". pp. 104 to 105: catalytic logspace computes composed
  functions but pays "for the compositional structure of circuits exponentially in the
  depth, which prevents us from moving past circuits of depth $O(\log n)$".
- An analogue of the space method for formulas or depth: n.s. in the pages read.

### 5.6 What bears on X3 and on the kill criterion of C1

Listed only; the judgement is not the sheet's.

- The saving per level in the sources is a saving of space: $O(\log\log k)$ bits per level
  against $\log k$ (Section 3).
- No source read gives formulas, or a depth bound, for tree evaluation or for iterated
  composition with depth per level below the KRW bound. Section 5.1 to 5.5.
- Cook and Mertz read their result as "a failure of composition theorems in the
  space-bounded case" and say it is natural to believe composition theorems "could fail
  for formulas as well" (p. 24). This is an opinion in the source, not a theorem.
- The node functions of TreeEval are part of the input (one table per node). The
  iterated composition of fixed functions is a restriction of it (Lemma 6.3's proof).

## 6. Williams 2025

Versions: the published STOC text ("pub.", printed pages, read on images) and arXiv v1
("arXiv", PDF pages). The J. ACM text was not read (Section 0.4). Every statement below was
compared in both versions read; they agree unless a difference is named.

- **Theorem 1.1** (pub. p. 13; arXiv PDF p. 2): for every function $t(n)\ge n$,
  $\mathsf{TIME}[t(n)]\subseteq\mathsf{SPACE}[\sqrt{t(n)\log t(n)}]$. $\mathsf{TIME}[t(n)]$:
  decision problems decided by $O(t(n))$-time multitape Turing machines;
  $\mathsf{SPACE}[s(n)]$: by $O(s(n))$-space multitape Turing machines (pub. p. 13).
  Uniform. Corollaries 1.2 to 1.4 (pub. pp. 13 to 14; arXiv PDF pp. 2 to 3). Theorem 1.5
  (pub. p. 14; arXiv PDF p. 3): $d$-dimensional multitape machines in time $t(n)$, space
  $O((t(n)\log t(n))^{1-1/(d+1)})$; the published text leaves its proof to the full
  version (p. 14).
- **What it uses.** Theorem 2.2 (pub. p. 15, cited as "([8], Theorem 7)", where [8] is
  Cook, Mertz, STOC 2024, doi 10.1145/3618260.3649664; arXiv PDF p. 5, "[CM24], Theorem
  7"): "TREE EVALUATION on trees of bit-length $b$, maximum height $h$, and fan-in at most
  $d$, can be computed in $O(d\cdot b+h\log(d\cdot b))$ space", for the relaxed problem of
  Section 1. STOC Theorem 7 is cm25 Theorem 1.3 (Section 0.2). Scout's reading: with
  $b=\log k$ the two bounds have the same form.
- **Warm-up, Theorem 3.1** (pub. p. 16, image; arXiv PDF p. 6): for every function
  $t(n)\ge n^2$, $\mathsf{TIME}[t(n)]\subseteq\mathsf{SPACE}[\sqrt{t(n)}\log t(n)]$. Its
  parameters (pub. p. 17, image; arXiv PDF p. 8): $d=5$, $b=b(n)$,
  $h=O(T(n)/b(n))\le O(t(n)\log t(n))/b(n)$; $b(n)$ is set so that
  $b(n)^2=\Theta(t(n)\log t(n)\cdot\log b(n))$, "so $b(n)=\sqrt{t(n)}\cdot\log t(n)$
  suffices".
- **Main proof, Theorem 1.1** (pub. p. 20, image; arXiv PDF pp. 13 to 14):
  $b'=\Theta(b(n))$, $d'=2p=\Theta(1)$, $h'=B=\Theta(t(n)/b(n))$; space
  $O(b(n)+\frac{t(n)}{b(n)}\cdot\log(b(n)))$; "Setting $b(n)=\sqrt{t(n)\log t(n)}$ obtains
  the bound $O(\sqrt{t(n)\log t(n)})$".
- Scout's remark: the fan-in is a constant in both proofs, so the STOC error for $k$ small
  against $d$ (Section 0.2) does not arise in this use. cm25 p. 5 says Williams used "a
  generalization of Theorem 1.3".
- **Corollary 3.6** (pub. p. 20, image; arXiv PDF p. 14): if TREE EVALUATION is in
  LOGSPACE, then $\mathsf{TIME}[t(n)]\subseteq\mathsf{SPACE}[\sqrt{t(n)}]$. **Hypothesis
  3.7** (same pages): for "reasonable" $b(n)$ and $t(n)$, time-$t(n)$ multitape computations
  can be space-efficiently reduced to instances with constant degree $d$, height
  $O(t(n)/b(n))/\log(t(n)/b(n))$, and functions from $O(b)$ bits to $b$ bits at each inner
  node.
- Section 5 (pub. p. 21, image; arXiv PDF p. 18): a "Theorem" in quotation marks: unless
  $\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t/\log t]$ can be improved, instances of
  constant arity, height $h$ and $b$-bit values "cannot be solved in
  $o(h\cdot b/\log(h\cdot b))$ space"; offered as what would have looked like a barrier.

## 7. Seed check

Each sentence, or part of a split sentence, has one verdict. A verdict says what a named
source states at a named place. "Not found in the sources read" refers to this list (list L: CMW12, journal-layout author copy, Sections 1 to 3, Theorem 5.1 to Corollary 5.2, Theorem 5.10, the opening of Section 5.3 with Theorem 5.11, Corollary 5.14, Theorem 5.15, Section 6; cm25, Sections 1 to 6, 8, Appendices A to C; ECCC report TR23-174, its numbered statements and Sections 1.1, 6, 8; STOC 2024, pp. 1275 to 1276; Goldreich, TR24-109 revision 2, in full; Williams, published STOC text pp. 13 to 17, 20, 21, and arXiv v1 Sections 1, 2, 3.3, 5 and the end of Appendix A; Mertz thesis pp. 9 to 11, 60, 100 to 101, 104 to 105).
"Not for the sheet" marks a conclusion of a seed, as the dispatch of run 327 asked.

### N17 (`e2/STATE.md`)

| Sentence | Verdict |
| --- | --- |
| "A complete binary tree of height $h$; each inner node carries a function $[k]^2\to[k]$ as a table; leaves carry values." | Confirmed: cm25 p. 1; CMW12 Def. 2.1, p. A:7 (with $d=2$; CMW12 counts levels as height) |
| "Output the value at the root." | Confirmed: cm25 p. 1; CMW12 Def. 2.1 ($FT$) |
| "Evaluating level by level keeps one value per level: space $O(h\log k)$," | Confirmed: Goldreich pp. 1 to 2 ($O(h\cdot\ell)$); Mertz thesis p. 9 ($(h-1)\cdot\log k$ bits) |
| "that is $O(\log^2 n)$." | Confirmed: cm25 p. 2 ("the straightforward $O(\log^2n)$ space algorithm") |
| "Bounds of that order are proved in restricted" | Confirmed for one restricted model: CMW12 Theorem 5.11 (p. A:36, image): for any $h,k$, every deterministic thrifty branching program solving $BT^h_2(k)$ has at least $k^h$ states. By p. A:3 (image), a lower bound $s(n)$ on the number of BP states gives a lower bound $\Theta(\log s(n))$ on Turing machine space; $\log k^h=h\log k$, the order of the seed, for every $h$. cm25 p. 2 and Mertz thesis p. 60 say the same of the thrifty restriction |
| "models (Cook and others 2012)." | Corrected: the word "models", plural, is not carried by CMW12. It proves the order $h\log k$ for all $h$ in one restricted model, deterministic thrifty BPs on binary trees (Theorem 5.11). Its nondeterministic thrifty bound is for $h=4$ only (Theorem 5.15, p. A:39), and its unrestricted bounds are for $h=3$ (Corollary 5.2, p. A:28). Read-once programs and the nondeterministic extensions are later works: cm25 p. 2 ([EMP18]; [Liu13, IN19]); Mertz thesis p. 60 ([EMP18] for read-once) |
| "Cook and Mertz 2024 solve it in space $O(h\log\log k+\log k)$," | Confirmed: cm25 Theorem 5.2, p. 14 (report Theorem 15) |
| "that is $O(\log n\log\log n)$." | Confirmed: cm25 Theorem 1.1, p. 3 |
| "Williams 2025 uses it to simulate time $t$ in space $O(\sqrt{t\log t})$." | Confirmed: Williams Theorem 1.1 (published STOC text p. 13, image; arXiv v1 PDF p. 2). He uses the $d$-ary form with $b$-bit values (Theorem 2.2, published p. 15, image), not the binary form of the previous sentence |
| "A bridge that holds for restricted code and fails for unrestricted code." | Not found in the sources read (list L), as a statement about a bridge. What cm25 states at the nearest places: the hypothesis that $\Omega(h\log k)$ space is optimal "holds in restricted, but also non-uniform, settings such as thrifty algorithms" and "read-once programs" (p. 2); "our techniques avoid the restrictions for which strong lower bounds are known" (p. 3) |
| "And a warning for N7:" | Not found in the sources read (list L): N7 is a seed of `e2/STATE.md`, and none of these sources refers to it |
| "for space, the cost per level of composition drops from $\log k$ to $O(\log\log k)$." | Confirmed: cm25 footnote 6, p. 13 (image): $h$ stack frames, each a number $j\in[\lvert\mathcal K\rvert-1]$, with $\lvert\mathcal K\rvert=O(\log k)$ (p. 12); Theorem 5.2, p. 14; Goldreich p. 2 ("only $O(\log\ell)$ bits per level"). The additive $O(\log k)$ of Theorem 5.2 is paid once, not per level. cm25 p. 24 reads the result as "a failure of composition theorems in the space-bounded case" |

### N50, claim 3 (`e2/STATE.md`), with item 2 of Section 4 of `WP-K1-ADD2.md`

| Sentence | Verdict |
| --- | --- |
| "Sheet M-07 records that tree evaluation is in logarithmic space (Cook and Mertz, journal version, Theorem 6.4)." | Corrected: the words "tree evaluation is in logarithmic space" are not carried without a condition. M-07 Section 2.4 records Theorem 6.4 with its hypothesis, and cm25 p. 19 (image) prints it so: $\mathrm{TreeEval}_{k,d,h}\in\mathsf L$ when $d=d(k)\ge(\log k)^{\Omega(1)}$. For all parameters the bounds are $O(\log n\cdot\log\log n)$ (Theorem 1.1) and $O(\log n\cdot\log\log n/\log\log\log n)$ (Theorem B.1); membership in $\mathsf L$ is open (p. 24) |
| "For values of one bit and fan-in $m$ the input of $T_{m,k}$ has length $2^m+m^k$," | Not found in the sources read (list L): the length $2^m+m^k$ is printed in none of them. The quantities, by their definitions: (a) the seeds. $T_{m,k}$ of N7 (`e2/STATE.md`) takes the $k$ tables of $h_1,\dots,h_k$, one per level, and $x\in\{0,1\}^{m^k}$; its input length is $N=k2^m+m^k$. One table for all nodes with length $2^m+m^k$ is $T'_{m,k}$ of N37. So the length in this sentence is that of $T'_{m,k}$. (b) The sources. CMW12 Section 2.2 (p. A:9, image) defines the problem with one table for all nodes, $\widehat{FT}^h_d(k)$ and $\widehat{BT}^h_d(k)$, for all $d,h,k\ge2$ (Definition 2.1, p. A:7), so values in $[2]$ and fan-in $m$ are included; an instance is "one copy of the table for the common node function $\hat f$, together with the values for the leaves"; no input length is printed for it, and its height counts levels (p. A:7), so $T'_{m,k}$ corresponds to height $k+1$ (scout's matching). A problem with one table per level, as $T_{m,k}$: not defined in CMW12 or cm25 in the sections read; cm25 Lemma 6.3's proof fixes one function per level inside $\mathrm{TreeEval}_{2,d,h}$ (p. 17). cm25's problem has a table at each node, of length $d^h\cdot k^d\log k$ (p. 17), that is $d^h\cdot2^d$ for $k=2$ (p. 20); a problem with one table for all nodes and length $2^m+m^k$ is not found in cm25, as the first version of this row said |
| "so logarithmic space is $O(m+k\log m)$." | Confirmed in order for the source's problem: $\log n=O(h\log d+d)$ for $k=2$ (cm25 p. 17); with $d=m$, $h=k$ this is $O(k\log m+m)$ (scout's substitution) |
| "Then $h^{\diamond k}$ has a branching program of size $2^{O(m+k\log m)}$ for every kernel $h$." | Not for the sheet: a conclusion of N50 (places in print that bear on it: Section 2.1) |
| "In that model every kernel is refuted." | Not for the sheet: a conclusion of N50 |
| "K-07 must confirm the theorem for these parameters (values of one bit," | Confirmed: the source applies Theorem 6.4 to $\mathrm{TreeEval}_{2,d,h}$ in the proof of Theorem 6.5 (p. 20) and on p. 19 (image). See Section 2.1 for the version caveat |
| "large fan-in," | Confirmed: Theorem 1.3 (p. 3, image) and Theorem 6.4 (p. 19, image), with $d=d(k)$ |
| "one table for all nodes)." | Not found in cm25 (Sections 1 to 6, 8, Appendices A to C read): every node has its own table (p. 1; the length, p. 17). The theorem named is cm25 Theorem 6.4. CMW12 defines the problem with one table for all nodes in Section 2.2 (p. A:9) and relates it to the general one in Theorem 2.5 (Section 2.1 of this sheet) |
| WP-K1-ADD2, Section 4, item 2: "The theorem on sheet M-07 has a condition on the fan-in and the size of the values." | Confirmed: cm25 Theorem 6.4, p. 19 (image) |
| "It was not checked for values of one bit and one table for all nodes." | Not for the sheet: it states what was checked, not what a source says; the rows above answer it |

## 8. Abstract against full text

- cm25, abstract: "space lower bounds of $\Omega(\log^2n)$ are known for multiple restricted
  models". The full text (p. 2) names thrifty, read-once and nondeterministic settings.
  The thrifty bound of CMW12 is a state bound $k^h$ for binary trees (Theorem 5.11).
- cm25, abstract: "the KRW conjecture ... implies $\mathsf L\not\subseteq\mathsf{NC}^1$".
  The full text states the conjecture for every $g_1$ and $2/3$ of the $g_2$ (Conjecture
  6.1), and says weaker forms suffice (pp. 4, 20).
- cm25, abstract: "improve the space complexity of TreeEval to $O(\log n\cdot\log\log n)$".
  The full text has finer bounds in $k,d,h$ and logarithmic space only for parameter
  regions (Theorems 1.2, 6.4, B.4).
- Goldreich, abstract: $O((h+\ell)\cdot\log\ell)$ and $O(\ell+h\cdot\log\ell)$. The full text
  (Theorems 2, 3, pp. 5, 6) agrees; the model is "global storage".
- Williams, abstract (pub. p. 13, image): circuits of size $s$ "can be evaluated on any
  input in only $\sqrt s\cdot poly(\log s)$ space". The full text: Section 4.1 (pub.
  p. 21, image) concludes that CIRCUIT EVALUATION "can be solved in
  $\sqrt n\cdot\mathrm{poly}(\log n)$ space", from Pippenger's
  $\mathsf{TIME}[n\cdot poly(\log n)]$ (Theorem 4.2, whose reference [41] "is difficult to
  find") and Theorem 1.1; Corollary 1.4 (pub. p. 14, image) states branching programs of
  size at most $2^{k\sqrt s\log^k s}$ for bounded fan-in circuits of size $s\ge n$.
- CMW12, abstract (p. A:1, image): black pebbling on the binary tree of height $h$ gives a
  deterministic $k$-way BP with $O(k^h)$ states "solving this problem", where the problem
  outputs the value of the root, and "this upper bound is tight for $h=2$ and $h=3$". The
  full text agrees: Corollary 5.2 (p. A:28, image) gives $\Theta(k^{2d-1})$, that is
  $\Theta(k^3)$ for $d=2$, for $FT^3_d(k)$; p. A:27 calls the bound for height 2 obviously
  $\Theta(k^d)$ (text layer). The abstract makes no claim about the deterministic Boolean
  problem. The abstract also says the state bound $\Theta(k^h)$ "is tight for all
  $h\ge2$ for deterministic thrifty programs"; the full text proves the lower bound for
  $BT^h_2(k)$ (Theorem 5.11).

## 9. Not verified

- cm25 equals the SICOMP text: not determined. The SICOMP text is closed.
- Williams: the J. ACM text, the latest version, was not obtained (what was tried:
  Section 0.4); the statements of this paper are sourced for the published STOC text and
  arXiv v1 only. Whether the J. ACM text differs: not determined beyond its abstract.
- CMW12: the TOCT text is closed; the author copy may differ.
- Goldreich TR24-109, original and revision 1; TR24-124: not opened.
- Cook, Mertz 2020 (closed; abstract only, through OpenAlex; the quoted sentence of that
  abstract was not confirmed on a page), 2021 (ECCC, not opened).
- [EMP18], [Liu13], [IN19]: not opened; their models and bounds are as cm25 states them.
- Pages whose formulas or wording were taken from the text layer only, after run 338:
  cm25 p. 5 (Section 1.5, no formula), p. 16 (Conjecture 6.1: the image was read in the
  audited sheet K-04, not again here), p. 29 (the DOI of [EMP18]), p. 31; CMW12 pp. A:10,
  A:27 (the height-2 remark), A:41; the ECCC report of Cook and Mertz except p. 14; Mertz
  thesis pp. 11, 60, 100 to 101, 104 to 105; the arXiv text of Williams except PDF p. 27
  (its other statements in this sheet were compared with the published text on images).
  The STOC text layer of Cook and Mertz is garbled; only its pp. 1275, 1276 were read, on
  images.
- Scout's steps used in this sheet (all marked where used): the substitution $k=2$ in
  Theorem 1.3 and in report Theorem 18; the register count of the STOC proof for $k=2$;
  the copying of a shared table; the depth $O(\log^2n)$ from Theorem 3.1 and chain (1) of
  CMW12; the matching of STOC theorem numbers to cm25.
- The audit of this sheet (`ledger/2026-12-14-K-07-auditor-1.md`, observation O1) records
  an observation on the parameters of one printed proof, the packed case of the proof of
  cm25 Theorem 1.3; it is held for an issue of its own (K-36).

## 10. Read depth per source

| Source | Version | Depth |
| --- | --- | --- |
| Cook, Mertz | cm25 | sections: 1 to 6, 8, Appendices A to C, Section 7 to 7.2; Section 7.2 and 7.3 not read. Run 338: pp. 1, 2, 4, 6, 8, 10, 12, 14, 15, 17, 20, 24, 25, 27 reread on images |
| Cook, Mertz | STOC 2024 (WRAP) | pp. 1275 to 1276 on images; numbered statements on the text layer |
| Cook, Mertz | ECCC TR23-174 | numbered statements; Sections 1.1, 6, 8 |
| CMW12 | journal-layout author copy | sections: 1, 2, 3, parts of 5 (Theorem 5.1, Corollary 5.2, 5.3 opening, Theorems 5.10, 5.11, Corollary 5.14, Theorem 5.15 statement), 6; Section 4 and the proofs of Section 5 not read. Run 338: pp. A:1 to A:4, A:6 to A:9, A:12, A:39, A:42 reread on images |
| Goldreich | TR24-109 rev. 2 | full text |
| Williams | published STOC text (owner copy) | sections, on images: pp. 13 to 17, 20, 21 (Section 0.4) |
| Williams | arXiv v1 | sections: 1, 2, the ends of 3.1 and 3.2, 3.3, 5, end of Appendix A; term search of all |
| Williams | J. ACM 2026 | abstract only (archived landing page); full text not obtained |
| Williams | ECCC TR25-017 | four statements compared |
| Mertz | thesis 2022 | pp. 9 to 11, 60, 100 to 101, 104 to 105 |
