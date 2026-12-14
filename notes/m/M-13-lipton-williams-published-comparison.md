# M-13. The sheet of M-03 against the published text of Lipton, Williams 2013

Scout run of 9 Dec 2026. Owed by `ledger/2026-12-08-M-03-chair-1.md`, item 4. The
sheet compared: `notes/m/M-03-lipton-williams-2013.md` (not edited). Nothing here is a
proof. Remarks of mine are marked "(scout)" at each place.

## 1. The two files

| | Published text (V3) | Authors' copy (V2), the version the sheet read |
| --- | --- | --- |
| File in `sources/pdf/` | `Lipton-Williams-2013-amplifying-circuit-lower-bounds-computational-complexity-22-published-owner-copy.pdf` | `Lipton-Williams-2013-amplifying-circuit-lower-bounds-journal-rev-authorcopy-Williams-page.pdf` |
| SHA-256 | `87d87f60…9215f16` | `9ded748f…0634e9` |
| Pages | 33 (journal pp. 311–343) | 22 |
| What it is | First page, read on the image: "comput. complex. 22 (2013), 311 – 343", "© Springer Basel 2013", "1016-3328/13/020311-33", "published online May 4, 2013", "DOI 10.1007/s00037-013–0069-5", journal logo "computational complexity", publisher mark Birkhäuser. Title "Amplifying circuit lower bounds against polynomial time, with applications", Richard J. Lipton and Ryan Williams. p. 343: "Manuscript received 7 May 2012" | as in the sheet, §0 |

The DOI 10.1007/s00037-013-0069-5 was resolved again at Crossref on 9 Dec 2026:
title as above, authors Lipton, Williams, computational complexity 22(2), pp. 311–343,
online 4 May 2013, print June 2013, no update or correction registered. Title, first
author and year match the file.

## 2. Method

- Text layers of both files, page by page, with Ghostscript `txtwrite`.
- A script of mine removes page furniture (running heads and printed page numbers of
  V3, the imprint block of V3 p. 311, the bare page numbers of V2). It keeps only
  letters (Latin and Greek) and digits, in lower case, and runs a character-level
  diff. Hunks whose two sides hold the same characters in another order (superscripts
  that the extraction puts on another line) are listed apart.
- Script, runner and log, outside the repository:
  `/private/tmp/claude-502/-Users-andrewpolonsky-ai-CT-complexity-trails/410eea6b-9761-43d7-b68b-aa5d0e8758f1/scratchpad/M-13/`
  (`compare.py`, `run.sh`, `diff.txt`). Result: 49,368 characters in V2, 49,253 in V3;
  484 hunks, 30 of them pure reorders. I read every hunk and sorted it into §3.
- **What the script cannot see.** Case, punctuation, and symbols other than letters and
  digits: relation signs ($\subset$, $\subseteq$, $\ne$, $\notin$), operators, primes,
  tildes, the placement of exponents. For the statements of the sheet I read these on
  the page images of V3 (130 dpi): pp. 311–326, 328–331, 333, 337, 338. V3 pp. 327,
  332, 334–336 and 339–343 were compared by the text layer only. Of V2 I read only
  p. 14 on the image; for the rest of V2 I rely on its text layer and on the audited
  sheet.

## 3. Every difference found, beyond line breaks, page furniture and typesetting

### 3.1 Front and end matter

- F1. V2 p. 1 has the footnote "A preliminary version of this paper appeared in the
  2012 IEEE Conference on Computational Complexity [LW12]". V3 p. 311 has no such
  footnote (image), and the reference list of V3 (pp. 341–343, text layer) has no
  entry for the conference version.
- F2. V3 p. 311 adds "Keywords" and "Subject classification. 68Q15, 68Q17."
- F3. V3 p. 343 adds "Manuscript received 7 May 2012". The affiliations move from the
  title page (V2 p. 1) to the end (V3 p. 343).
- F4. Citations: V2 uses bracket keys ("[AK10]"), V3 uses author and year ("Allender &
  Koucký (2010)"). This accounts for most hunks.
- F5. Reference list: in V2 it stands before Appendix A (V2 pp. 19–21); in V3 after
  it (pp. 341–343). Entry [BW12]: V2 "To appear in IEEE Conference on Computational
  Complexity, 2012"; V3 "In IEEE Conference on Computational Complexity, 181–191".
  Gurevich, Shelah 1989: V2 gives the venue "Logic at Botik, Springer LNCS 363"; V3
  "Proceedings of the Symposium on Logical Foundations of Computer Science, volume 363
  of LNCS". Fischer 1974: V3 adds a URL. Other entries: formatting only, as far as the
  letter stream shows. (Entries compared by the script only.)

### 3.2 Numbering

V3 numbers theorems, lemmas, corollaries, claims and displayed equations in one counter
per section. V2 numbers each kind apart. Every cross-reference that the script saw is
renumbered consistently.

| V2 | V3 | V3 page |
| --- | --- | --- |
| Theorem 1.1 | Theorem 1.1 | 312–313; reminder 323 |
| Theorem 1.2 | Theorem 1.2 | 314; reminder 325 |
| Corollary 1.1 | **Corollary 1.3** | 314; reminder 329 |
| Corollary 1.2 | **Corollary 1.4** | 314; reminder 329 |
| Corollary 1.3 | **Corollary 1.5** | 314; reminder 329 |
| Theorem 1.3 | **Theorem 1.6** | 315 |
| Theorem 2.1 | Theorem 2.1 | 317 |
| Theorem 3.1 | Theorem 3.1 | 318–319 |
| Lemma 3.1 (Size Reduction Lemma) | **Lemma 3.2** (Size Reduction Lemma) | 320–321 |
| Corollary 3.1 | **Corollary 3.3** | 323 |
| Corollary 3.2 | **Corollary 3.4** | 324 |
| equations (1), (2) | **(4.1), (4.2)** | 325, 326 |
| Corollary 4.1 | **Corollary 4.3** | 328 |
| Corollary 4.2 | **Corollary 4.4** | 329 |
| Theorem 5.1 | Theorem 5.1 | 330 |
| Proposition 1 | **Claim 5.2** | 333 |
| Proposition 2 | **Proposition 6.1** | 338 |

Footnotes 1–5: the same text in both (script). Footnote 1 lies wholly on V3 p. 321;
in V2 it runs over pp. 7–8.

### 3.3 Changes of wording

None of these touches a statement of the sheet. Whether any changes mathematical
content: in my reading (scout), no.

- W1. V3 p. 312: "determine whether $C(x)=1$"; V2 p. 2: "determine if".
- W2. V3 p. 314: "(proved in Section 4)" added after "corollaries for multitape Turing
  machines".
- W3. V3 p. 316, QBF: "determine whether $\psi$ is true"; V2 p. 5: "determine if".
- W4. V3 p. 318 (image): "That is, we relax the depth restriction on the circuits, use
  a more powerful uniformity notion (polynomial time, rather than logspace or logtime),
  but prove lower bounds for an apparently harder problem." V2 p. 6 (text layer): "That
  is, we consider a more powerful circuit class with a more powerful uniformity notion,
  but prove lower bounds for an apparently harder problem."
- W5. V3 p. 322: the final state and head positions "are needed"; V2 p. 8: "is needed".
- W6. V3 p. 324: "since the 1960s"; V2 p. 10: "since the 1960’s". V3 p. 324: "asks
  whether"; V2 p. 10: "asks if".
- W7. V3 p. 329: "a weakness in the previous lower bound argument. In the previous
  section, Theorem 1.2 established lower bounds of the form ... does not have ...". V2
  p. 13: "a weakness in the argument of Theorem 1.2, which established lower bounds of
  the form ... doesn't have ...". V3 p. 329 also hyphenates "$n^{1+o(1)}$-size,
  $n^{o(1)}$-depth circuits" where V2 p. 13 has "$n^{1+o(1)}$ size, $n^{o(1)}$ depth
  circuits".
- W8. V3 p. 333: "We now make the claim:"; V2 p. 16: "We now claim:".
- W9. V3 p. 334: "rather than generating"; V2 p. 16: "rather than generate". (Text
  layer only.)
- W10. V3 p. 335: "Next, the computation graph G is consulted"; V2 p. 17: "After P
  completes, the computation graph G is consulted". V3 p. 335: "verify both inputs is
  0"; V2 p. 17: "verify both inputs are 0". V3 p. 335: "the first block"; V2 p. 17:
  "the 1st block". (Text layer only.)

### 3.4 A change in a formula

- D1. Proof of Theorem 5.1, the running time of the algorithm Print-L-Ckt. V2 p. 14
  (image): "an $\tilde O(n^{k(1+\varepsilon/2)})$-time algorithm Print-L-Ckt". V3 p. 331
  (image): "an $\tilde O(n^{k(1+\varepsilon)})$-time algorithm Print-L-Ckt". The size
  bound in the specification that follows is $\tilde O(n^{k(1+\varepsilon/2)})$ in both.
  The sheet does not report this bound. Whether the change matters for the proof: not
  determined; proofs are outside the sheet.

### 3.5 Not detected by the method

Differences in symbols only (§2) outside the pages read on the image. Reorders (30
hunks) were read in the log only, not on images, except where a statement of §4 lies.

## 4. Each statement of the sheet in the published text

"Same" means: the same in content, read on the V3 page image, and the only differences
are those listed. Sheet sections in brackets.

| Sheet item | V2 place | V3 place | Verdict |
| --- | --- | --- | --- |
| §0 identification, DOI row | — | p. 311 imprint; Crossref | Same: volume, issue, pages, online date match. |
| §0 "Why V2 is the journal text": p. 1 footnote on CCC 2012 [LW12]; [BW12] "To appear"; thanks to referees, NSF grant CCF-1212372 | pp. 1, 19, 20 | p. 311; p. 339; p. 341 | **Differs.** V3 has no footnote on the conference version and no [LW12] entry (F1). [BW12] has pages, not "To appear" (F5). The thanks and the grant are the same (p. 339, text layer). |
| §1 CircEval, definition | p. 2 | p. 312 | Same ("determine whether", W1). |
| §1 encoding $(i,j_1,j_2,g)$ | p. 6 | p. 319 | Same. |
| §1 "the two possible gates" (Theorem 3.1) | p. 6 | p. 319 | Same words. |
| §1 Section 5 tuples, $g\in\{\mathrm{INPUT},\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$ | p. 14 | p. 331 | Same. |
| §1 "CircEval instances of $Z=T(n)^{1+o(1)}$ size" | p. 9 | p. 323 | Same words. |
| §1 Theorem 3.1 (folklore), with Fischer 1974, Pippenger 1977 | p. 6 | pp. 318–320 | Same, same number. |
| §1 DQL, polylog-time reduction | pp. 4–5 | p. 316 | Same: random access to $(x,i)$, $i$ from 1 to $n\cdot(\log n)^c$, output in $O((\log n)^c)$ time. |
| §1 AQL | p. 5 | p. 317 | Same: $\bigcup_{k\ge1}\mathsf{ATIME}[n\cdot(\log^k n)]$. |
| §1 SIZEDEPTH | pp. 2, 5 | pp. 312, 317 | Same. |
| §1 $\mathcal C$-uniform; at most $t(n)$ gates | p. 5 | p. 317 | Same. |
| §1 $b(n)$ bits of non-uniformity | p. 5 | p. 317 | Same: $\lvert s_n\rvert\le b(n)$, polynomial-time $A$, $A(1^n,s_n)$ outputs $C_n$. |
| §1 machine model, multitape TM | p. 4 | p. 315 | Same. |
| §1 QBF; Theorem 2.1 | pp. 4–5 | pp. 316–317 | Same, same number. |
| §2 Size Reduction Lemma, statement | Lemma 3.1, p. 7 | **Lemma 3.2**, pp. 320–321 | Same in content. Hypotheses, $\Omega(\log n)\le b(n)\le t(n)$, $\tilde b(n)\le b(n)\cdot\mathrm{poly}(\log b(n))$, size, depth, non-uniformity and the "Moreover" time bound $O(t(n)\cdot\mathrm{poly}(\log t)\cdot s(\tilde b(n)))$ read on pp. 320–321. Number differs. |
| §2 parameters of the proof ($t'$, block-respecting, $G_{M'}$, $N$, $O(b(n))$ instances of size $\tilde b$, $S$, $D$, $C'$, $O(S\log S)$ bits, "can be uniformly constructed, given access to $C$") | pp. 7–8 | pp. 321–322 | Same. One word: "are needed" (W5). |
| §2 footnote 1, indegree 5 instead of 4 | pp. 7–8 | p. 321 | Same words. |
| §2 Appendix A, head positions | pp. 21–22 | pp. 339–340 | Same by the script; not read on the image. |
| §2 Corollary 3.1 and its proof, exponent placement, the size $T(n)^{1+o(1)}\cdot s(\ldots)$ at the end of the proof | Corollary 3.1, pp. 8–9 | **Corollary 3.3**, p. 323 | Same in content, exponents placed as in the sheet (image). Number differs. |
| §3 Theorem 1.1, both items and "Moreover" | p. 2; p. 9 | pp. 312–313; reminder p. 323 | Same, same number. |
| §3 proof of Theorem 1.1: $b(n)=n^{\varepsilon/k}$, $t(n)=n^{1+o(1)}$, $\delta'=\delta\cdot\varepsilon/k$, size and depth displays, "by simply adjusting $\delta'$ and $b(n)$ to be a little smaller" | p. 9 | pp. 323–324 | Same (image). It cites "Lemma 3.2". |
| §3 consequence: $n^{1.001}$, $n^{1-o(1)}$, "$n^{.001}$-bit descriptions", "That is, any nontrivial size lower bound for sufficiently large depth implies NC ≠ P." | p. 2 | p. 313 | Same words. |
| §3 Corollary 3.2; no proof printed | Corollary 3.2, p. 9 | **Corollary 3.4**, p. 324 | Same in content; no proof printed in V3 either (image). Number differs. |
| §3 $o(n)$ bits of non-uniformity suffice | p. 19 | p. 338 | Same. |
| §3 Proposition 2 | Proposition 2, p. 19 | **Proposition 6.1**, p. 338 | Same: $\mathsf{TIME}[n\log^4 n]\not\subseteq\mathsf{TIME}[O(n\log^2 n)]/n$, sketch after Tourlakis 2001. Number differs. |
| §3 every P language might have linear-size circuits | p. 19 | p. 338 | Same. |
| §4 depth term of the lemma; "$N=\frac{t'(n)}{b(n)}$ blocks"; "immediately precedes" | pp. 7–8 | pp. 320–322 | Same. |
| §4 "somewhat low depth" | p. 7 | p. 320 | Same words. |
| §4 AK10 on BFE, $\mathsf{TC}^0\ne\mathsf{NC}^1$, NC$^1$ and NL | p. 1 | pp. 311–312 | Same (image p. 312). |
| §4 "oracle self-reduction", already in NC | p. 2 | p. 312 | Same words. |
| §4 "equivalent tasks for P problems in $n^{1-\delta}$ depth" | p. 2 | p. 313 | Same words. |
| §4 "even a modest size lower bound for $o(n)$-depth circuits is enough to separate P and NC" | p. 9 | p. 324 | Same words. |
| §4 Section 5, Connect-C, Connect-D | pp. 13–18 | pp. 329–337 | Same in content as far as the script shows; one formula in the proof differs (D1). |
| §4 recurrence $\mathrm{time}_D(n)\le\tilde O(n)+\mathrm{time}_D(n^{1-\varepsilon}\cdot\mathrm{poly}(\log n))$ | p. 18 | p. 337 | Same (image). |
| §4 "Not found": NC$^1$ for CircEval, formulas, depth $O(\log n)$ or polylog for a non-uniform amplification | whole text | whole text | Same: the script shows no passage added in V3 beyond §3, and none of §3 treats these topics. |
| §5 Theorem 1.2 | p. 3; pp. 10–12 | p. 314; reminder p. 325; proof pp. 325–328 | Same, same number: $c,d\ge1$, $e<1$, $c<(1-e+d)/d$, $n^{c+o(1)}$, $n^{d+o(1)}$, $n^{e+o(1)}$. |
| §5 proof parameters: Corollary 3.1 with $s=n^{d+o(1)}$, $d(n)=n^{e+o(1)}$, $b(n)=n^{\varepsilon/d}$, $\varepsilon\in(0,d)$, $\varepsilon=d/(d+1-e)$ | pp. 10–11 | p. 326 | Same (image). V3 cites "Corollary 3.3 of Lemma 3.2". |
| §5 $\mathsf{TIME}[t]\subseteq\mathsf{ATIME}[t^{1/c}]\subseteq\mathsf{SPACE}[t^{1/c}]$ | p. 3 | p. 315 | Same as printed. |
| §5 Corollary 1.1 | p. 3; p. 13 | **Corollary 1.3**, p. 314; p. 329 | Same; number differs. |
| §5 Corollary 1.2 | p. 3; p. 13 | **Corollary 1.4**, p. 314; p. 329 | Same; number differs. |
| §5 Corollary 1.3 | p. 3; p. 13 | **Corollary 1.5**, p. 314; p. 329 | Same; number differs. |
| §5 Corollary 4.1, with "For all $\varepsilon>0$" and no $\varepsilon$ in it | p. 12 | **Corollary 4.3**, p. 328 | Same, the stray "For all $\varepsilon>0$" included; number differs. |
| §5 Corollary 4.2 | p. 13 | **Corollary 4.4**, p. 329 | Same; number differs. |
| §5 Theorem 1.3 = Theorem 5.1 | p. 3; p. 14 | **Theorem 1.6** (p. 315) = Theorem 5.1 (p. 330) | Same; the introduction's number differs. |
| §5 Proposition 1 | p. 16 | **Claim 5.2**, p. 333 | Same in content as far as the image of p. 333 and the script show; label differs. |
| §6 rows on SAT and the Permanent, "Several uniform circuit lower bounds are known", "attributed to Buhrman", "Very recently" | p. 5 | pp. 317–318 | Same. |
| §6 Kannan; open for SAT and in PSPACE | pp. 2–3 | p. 313 | Same. |
| §6 QBF and LOGSPACE-uniform NC; "well known" | p. 3; p. 10 | p. 313; p. 324 | Same. |
| §6 PSPACE and P-uniform NC open; "still an open problem"; asked again | p. 3; p. 10; pp. 18–19 | p. 313; p. 324; pp. 337–338 | Same. |
| §6 "it was even open" ($n^{1+o(1)}$-time uniform NC) | p. 3 | p. 313 | Same. |
| §6 scout's reading in that row: abstract, Theorem 1.3, Corollary 1.2, p. 13 quote | p. 1; p. 3; p. 13 | p. 311; Theorem 1.6, p. 315; Corollary 1.4, p. 314; p. 329 | Same in content. The p. 13 quote is hyphenated in V3 and begins "Corollary 1.4 shows" (W7). |
| §6 QBF time $n^{1+\varepsilon}$ "a major open problem"; $n^{1.1}$ | p. 9; p. 19 | p. 324; p. 338 | Same. |
| §6 Will08, "barely-superlinear", "the only relevant result (to our knowledge)" | p. 9 | p. 324 | Same words. |
| §6 PALINDROMES, one-tape, "$O(n^2)$" | p. 10 | p. 324 | Same in content; "$O(n^2)$" as printed (image). The quoted words "since the 1960's" read "since the 1960s" in V3 (W6). |
| §6 LV03 | p. 5 | p. 317 | Same in content. (scout) V3 prints "$\mathsf P\subset\mathsf{NC}/\mathrm{poly}$" (image), and so does the text layer of V2; the sheet writes $\subseteq$. This is a point of transcription in the sheet, not a difference between versions. |
| §6 HPV77, $\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t/\log t]$ | p. 3 | p. 314 | Same. |
| §7 N12, N16: every page cited (pp. 2, 6, 7, 8, 9, 19) | — | pp. 312–313, 318–319, 320, 321–322, 323–324, 338 | Same in content. Labels: Corollary 3.2 → 3.4; Lemma 3.1 → 3.2. The verdicts "not found" stand for V3: no passage added in V3 bears on them (§3). |
| §8 abstract against full text | p. 1 and as cited | p. 311 and as above | Same. The V3 abstract prints "$c,d>1$", "TIME[$n^c$]", "$n^d$ size and $n^e$ depth", as V2 (image). Labels: Corollary 4.1 → 4.3; Corollaries 1.1, 1.2 → 1.3, 1.4; Theorem 1.3 → 1.6. |

## 5. Page map, V2 to V3

The pages are those where the sheet's items lie (§4), plus the rest by the script.

| V2 page | V3 pages | Content |
| --- | --- | --- |
| 1 | 311–312 | abstract; introduction, AK10 |
| 2 | 312–313 | CircEval, SIZEDEPTH, Theorem 1.1, its consequences, Kannan |
| 3 | 313–315 | open problems; Theorem 1.2; Corollaries 1.3–1.5 (V2 1.1–1.3); HPV77; Theorem 1.6 (V2 1.3) |
| 4 | 315–316 | Preliminaries: model, quasilinear, DQL, polylog-time reduction |
| 5 | 316–318 | QBF, AQL, Theorem 2.1, circuit definitions, prior work |
| 6 | 318–320 | Section 3, Theorem 3.1 and proof |
| 7 | 320–321 | Lemma 3.2 (V2 3.1); start of proof; footnote 1 |
| 8 | 321–323 | proof of Lemma 3.2; Corollary 3.3 (V2 3.1) |
| 9 | 323–324 | proof of Corollary 3.3; reminder and proof of Theorem 1.1; Corollary 3.4 (V2 3.2); Section 4 opens |
| 10 | 324–325 | PALINDROMES, PSPACE and NC; reminder of Theorem 1.2; (4.1) |
| 11 | 326–327 | (4.2), choice of $\varepsilon$, simulation |
| 12 | 327–329 | end of proof; Corollary 4.3 (V2 4.1); instances |
| 13 | 329–330 | reminders of Corollaries 1.3–1.5; Corollary 4.4 (V2 4.2); Section 5 opens |
| 14 | 330–331 | Theorem 5.1; start of proof (D1) |
| 15 | 331–333 | Connect-C |
| 16 | 333–334 | Claim 5.2 (V2 Proposition 1) |
| 17 | 334–336 | procedure P |
| 18 | 336–337 | proof of Claim 5.2, recurrence; Section 6 opens |
| 19 | 337–339 | Discussion; Proposition 6.1 (V2 Proposition 2); acknowledgements |
| 19–21 | 341–343 | references (placed after the appendix in V3) |
| 21–22 | 339–340 | Appendix A |

## 6. Verdict

For every statement of the sheet the published text is the same in content, so "version
read: the authors' copy" can become "also read in the published text, same in content",
but only together with the published numbers and pages (Lemma 3.1 → 3.2, Corollaries
3.1, 3.2 → 3.3, 3.4, Corollaries 1.1–1.3 → 1.3–1.5, Theorem 1.3 → 1.6, Corollaries 4.1,
4.2 → 4.3, 4.4, Proposition 1 → Claim 5.2, Proposition 2 → Proposition 6.1); it cannot
be said of the sheet's §0 argument from the p. 1 footnote and the [LW12] entry, which
the published text lacks, nor of two quotations whose wording differs slightly (W6,
W7).

## 7. Not verified

- V3 pp. 327, 332, 334–336, 339–343: text layer only. None holds a statement of the
  sheet, except Appendix A (pp. 339–340), whose content the sheet uses in one clause.
- V2: page images not read, except p. 14. The V2 side of W4–W10 rests on the text
  layer.
- Differences in symbols only, on pages not read on the image (§2, §3.5).
- The reference entries of V3 were not compared one by one beyond F5.
- Whether D1 corrects or introduces an error in the proof of Theorem 5.1: not
  determined.
