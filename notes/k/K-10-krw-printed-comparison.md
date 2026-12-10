# K-10. The K-02 sheet against the printed text of Karchmer, Raz, Wigderson 1995

Scout run 1, 9 Dec 2026. It answers the comparison owed by the chair's ruling
`ledger/2026-12-08-M-03-chair-1.md`, item 4. The sheet compared is
`notes/k/K-02-karchmer-raz-wigderson-1995.md` (the version audited, unchanged). Everything
marked "scout's remark" or "scout's reading" is my own and is unaudited. No proofs.

## 1. The two copies

**Printed text.** `sources/pdf/Karchmer-Raz-Wigderson-1995-direct-sum-depth-computational-complexity-5-published-owner-copy.pdf`,
the owner's copy. 14 pages, a scan with a text layer from character recognition. Its
first page (printed p. 191) carries: "comput complexity 5 (1995), 191–204",
"1016-3328/95/040191-14 \$1.50+0.20", "©1995 Birkhäuser Verlag, Basel", the title
"Super-logarithmic depth lower bounds via the direct sum in communication complexity",
the authors "Mauricio Karchmer, Ran Raz, and Avi Wigderson", the abstract, key words,
subject classifications. Running heads: "Karchmer, Raz & Wigderson" (even pages) and
"Depth bounds via direct sum" (odd pages), with "comput complexity 5 (1995)". The last
page (p. 204) ends with "Manuscript received 15 December 1994" and the addresses. All
pages 191 to 204 are present; no page is cut or missing on the images.

Identifier: doi 10.1007/BF01206317, resolved again at Crossref on 9 Dec 2026: title
"Super-logarithmic depth lower bounds via the direct sum in communication complexity",
authors Mauricio Karchmer, Ran Raz, Avi Wigderson, Computational Complexity, volume 5,
issue "3-4", pages 191 to 204, print date September 1995, 22 references. Title, first
author, year, volume and pages match the scan. Scout's remark: the code "040191-14" on
p. 191 reads as issue 04, first page 191, 14 pages; this is my reading of a publisher's
code and is not verified; Crossref gives issue "3-4".

**Author copy.** `sources/pdf/Karchmer-Raz-Wigderson-1995-direct-sum-depth-journal-author-copy-IAS-krw91-converted.pdf`,
15 pages, the copy that K-02 read.

**How I read.** The printed text: all 14 page images at 150 dpi, read in full; pp. 197,
200 and parts of 201 also at 300 dpi for formulas. The recognised text layer was used
only to find passages and for a word-level diff against the author copy; no formula was
taken from it. The author copy: its text layer (a TeX conversion, reliable for words,
not for formulas) for the diff; page images of pp. 1, 7, 8 (110 dpi) and of the
formulas of Theorems 5.1 and 5.2 (pp. 7 to 8, 300 dpi). Formulas of the sheet were
compared with the printed page images by eye; the sheet itself had read them on the
author copy's images (K-02, Section 8).

## 2. Page table

Computed by aligning the word streams of the two text layers (script in the scratch
folder of the run, not kept); checked by eye at each section start on the images.

| Sheet page (author copy) | Printed pages | The sheet page runs from ... to ... |
| --- | --- | --- |
| 1 | 191 | title to "communication complexity of relations and circuit" |
| 2 | 191 to 192 | "depth [15]. In particular" to the definition of $d(f)$ and the base-2 remark |
| 3 | 192 to 193 | "$[n]=\{1,\dots,n\}$. Define" to "full rank over the reals" |
| 4 | 193 to 194 | Theorem 2.6 to the paragraph before Proposition 3.4 |
| 5 | 194 to 195 | Proposition 3.4 to the definition of $f\diamond g$ |
| 6 | 195 to 196 | "(i.e., the input variables" to "obtained by Håstad [8]" |
| 7 | 196 to 197 | Theorem 4.3 to "we have the following theorem" (before Theorem 5.2) |
| 8 | 197 to 198 | Theorem 5.2 to the proof of Lemma 6.1 ("evaluating the subcircuit") |
| 9 | 198 to 199 | "rooted at this node" to the definition of $U^m_{k,n}$, condition (2) |
| 10 | 199 to 200 | "The goal of the players" (Section 7) to the end of the proof of Theorem 7.2 |
| 11 | 200 to 201 | Section 8 to Theorem 8.4 |
| 12 | 201 to 202 | "In fact, the function $f$" to item (1) of the plan |
| 13 | 202 to 203 | item (2) of the plan to reference [5] |
| 14 | 203 to 204 | references [6] to [22], "Manuscript received" |
| 15 | 204 | addresses |

The printed page holds more text than the author copy's page, so the sheet's page
numbers do not map one to one. Item by item, Section 3 gives the printed page.

## 3. Statement by statement

"Same" means: same content, read on the printed page image; wording differences that do
not change content are named. The sheet's numbers are the paper's numbers; they are
the same in print for every numbered item (Definitions, Lemmas, Theorems, Corollaries,
Open Questions, Propositions 2.1 and 3.4).

### 3.1 Section 0 of the sheet (identification)

| Sheet's statement | Sheet p. | Printed | Verdict |
| --- | --- | --- | --- |
| key words; subject class 68Q99 | 1 | p. 191: "Key words. Lower-bound; complexity; direct-sum; circuit." "Subject classifications. 68Q15, 68Q25." | differs: the classification is 68Q15, 68Q25 in print, 68Q99 in the author copy; the key words differ in case and punctuation ("Lower-bound, Complexity, Direct-sum, Circuit." in the author copy) |
| running head "Depth Bounds via Direct Sum" | odd pp. | "Depth bounds via direct sum"; even pages "Karchmer, Raz & Wigderson" (author copy: "M. Karchmer, R. Raz & A. Wigderson") | differs in form only |
| "Manuscript received 15 December 1994" | 14 | p. 204 | same |
| acknowledgements: preliminary version in the 6th Structure in Complexity Theory | 13 | p. 202 | same |
| reference [14], title of the conference paper | 14 | p. 203: "On Proving Super-Logarithmic Depth Lower Bounds via the Direct Sum in Communication Complexity. In Proc. 6th Ann. IEEE Conf. Structure in Complexity Theory, 1991." | title same; venue "IEEE Conf." against "Symp." in the author copy |
| reference list against the Crossref deposit (three wording differences, others in form) | 13 to 14 | pp. 203 to 204, read on the images | the print agrees with the Crossref wording in all three: [5] "Personal communication, 1990"; [13] "Proc. 7th Ann. IEEE Conf. Structure in Complexity Theory"; [14] the same with "6th". Print also has "Personal" capitalized in [17] and [20], and "and" before the last author in [2], [4], [6], [7], [9], [13] to [16], [18], as Crossref. The 22 references are the same works in the same order |
| the conference conjecture reported as proved (Edmonds and others, FOCS 1991; Håstad and Wigderson stronger) | 9 | p. 198 (Theorem 6.2), p. 199 (Theorem 6.3) | same |
| Håstad, FOCS 1993 (Theorem 4.3); Pudlák, personal communication 1992 | 7; 6 | p. 196; [8] p. 203, [17] p. 204, "1992" | same |
| "conjecture" occurs in the body only for the universal relation; also in the title of [3] | 9; 13 | p. 198 ("we conjectured", "This conjecture"); [3] p. 203 | same. I found no other occurrence on the 14 images; the recognised text gives the same |

### 3.2 Section 1 of the sheet (definitions)

| Item | Sheet p. | Printed | Verdict |
| --- | --- | --- | --- |
| 1.1 $C(R)$; no word "deterministic"; logarithms base 2 "(footnote 1, p. 2)" | 2 | p. 192 | same in content. Differs in placement: in print the base-2 remark is a sentence in parentheses in the text, "(The logarithm in this paper is always taken base 2.)", just before Proposition 2.1; there is no footnote |
| 1.1a Proposition 2.1 | 2 | p. 192: "Proposition 2.1 ([16]). $C(F)\ge\log\mathrm{rk}(M(F))$." | same. The sentence before it ends "we have the following result." (author copy: "we have") |
| use of 2.1 by number in Prop. 3.4 and Thm 7.2 | 5; 10 | p. 195 ("using Proposition 2.1"); p. 200 ("By Propositions 2.1 and 2.2") | same for the use of 2.1; see 3.5 below for the second number |
| 1.2 $d(f)$ "the minimal depth of a boolean circuit computing $f$"; no convention; $d_m(f)$ | 2 to 3 | p. 192 | same. Print states no convention either |
| "Page 7 says Theorems 4.2 and 4.3 have formula-size versions" | 7 | p. 196 | same |
| 1.3 $R_f$; Theorem 2.2 | 3 | p. 192 | same |
| 1.4 $R^m_f$; Theorem 2.3 | 3 | pp. 192 to 193; Theorem 2.3 p. 193 | same. The sentence before Theorem 2.3 ends "Now we have the following result." (author copy: "Now we have:") |
| 1.5 Definition 2.4, Lemma 2.5, $\le_\alpha$ | 3 | p. 193 | same. Word order: "which can be defined as follows, in informal terms" (author copy: "which in informal terms can be defined as follows") |
| 1.6 $I_n$, $I_{l,n}$; Theorem 2.6; Corollary 2.7 | 3 to 4 | p. 193 | same |
| 1.7 Definition 3.1; $R^{(k)}$ | 4 | p. 194 | same. Print adds "as follows:" before the display |
| 1.8 Definition 3.2, $\Phi(R)=\inf_k\frac1k C(R^{(k)})$ | 4 | p. 194 | same ("as follows:" for "by") |
| 1.9 $f\diamond g$; $f^{(k)}$ | 5 to 6 | p. 195 | same ("as follows:" for "by") |
| 1.10 $U_{k,n}$, conditions (1) and (2), goal | 8 | p. 198 | same. Condition (2) is not restricted to internal nodes in print either, so scout's remark (a) of the sheet stands. Print: "is legal if the following conditions hold:" (author copy: "is legal if:") |
| 1.11 $U^m_{k,n}$ | 9 to 10 | p. 199 | same |
| 1.12 $I^{(\wedge k)}_n$; $M(I^{(\wedge k)}_n)$ the $k$-th tensor power of $M(I_n)$ | 10 | p. 200 | same |

### 3.3 Section 2 of the sheet (forms A to I)

| Form | Sheet p. | Printed | Verdict |
| --- | --- | --- | --- |
| A. Open Question 4.1 | 6 | p. 196 | same |
| B. belief "may be related to" | 6 | p. 195, the last paragraph of the page: "We believe that $C(R_{f\diamond g})$ may be related to $C(R_f)+C(R_g)$." | same in content. Placement differs: in print it opens the last paragraph of p. 195, not "the second paragraph of the page" |
| B. "the next paragraph ends with 'A natural question here to ask is'" | 6 | p. 196: "A natural question to ask here is the following." | **wording differs**: the sheet's quotation is the author copy's; print has "to ask here is the following." Content same |
| B. repeated: "our belief that $C(R_{f\diamond g})$ is close to $C(R_f)+C(R_g)$" | 11 | p. 200 | same |
| B. context: "Clearly" upper bound; Sipser $x_1\oplus x_2\oplus x_3$; Pudlák $T^n_2$, gap $\log\log n$; "We know of no example that achieves a bigger gap"; the announcement | 6 | p. 196 | same |
| C. hypothesis of Theorem 5.1 | 7 | p. 197 | same |
| D. hypothesis of Theorem 5.2 | 8 | p. 197: "$C(R_{f\diamond g})\ge C(R_g)+\epsilon\cdot C(R_f)$" | same in content; the two summands are in the other order (author copy p. 8, read at 300 dpi: "$\epsilon\cdot C(R_f)+C(R_g)$"). The proof's use of it: same, p. 197 |
| E. plan of Section 9; intuitions (i), (ii); items (1), (2); note on item (2); Open Question 9.1 | 12 to 13 | p. 202 | same. Print writes "first, ... ; second, ..." for the author copy's "1) ... and 2)", and "Note that Item 2 asks for the existence, rather than for an explicit construction, of a hard function." |
| E. monotone analogue, "by the above considerations" | 11 | p. 201 | same |
| E. "will put us half way through our plan"; "will break most of our intuition" | 13 | p. 202 | same ("on the other hand" for the author copy's "in the other hand") |
| F. the conference conjecture, $C(U_{k,n})\le kn(1+o(1))$ tight | 9 | p. 198 | same |
| G. key observation | 2 | pp. 191 to 192 | same in content; "quite different from $P$-complete functions" (author copy: "different than") |
| H. Open Question 3.3; context (Feder and others) | 4 | p. 194 | same. Print: "so it may be that" (author copy: "so it can be that"); "it was proven in [6]" (author copy: "in [6] it was proven") |
| I. "We believe that $\Phi$ is not far from $C$"; Khrapchenko additive, $\Phi(R_{\oplus_n})\ge2\log n$; $\Phi(U_{1,n})\ge n-1$ | 13 | p. 202 | same |

"How the paper itself relates its forms" (sheet, Section 2): pp. 1 to 2 → p. 191; p. 6
→ pp. 195 to 196; p. 7 (the sentence on the examples; after the proof of Theorem 5.1)
→ p. 197; "And so on and so forth" (p. 8) → p. 197; pp. 8 to 9 (Section 6, Lemma 6.1,
"with the obvious motivation of testing our approach") → p. 198; p. 11 (Lemma 8.1) →
p. 200; p. 13 → p. 202. All same. One quotation differs in case: the sheet quotes "some
possible answers to question 4.1"; print has "Question 4.1" (p. 197). In print the
section text says "the $NC^1$ versus $P$ question" (author copy: "vs."); the section
title keeps "vs.".

### 3.4 Section 3 of the sheet (Theorems 5.1, 5.2, uniformity)

| Item | Sheet p. | Printed | Verdict |
| --- | --- | --- | --- |
| Theorem 5.1, statement | 7 | p. 197, read at 300 dpi: "If for some $1\ge\epsilon>0$, every $f$ satisfies $C(R_{f\diamond f})\ge(1+\epsilon)C(R_f)$, then $NC^1\ne NC^2$." | same |
| proof: $k=\log n/\log\log n$, $f\in B_{\log n}$ hardest, $d(f)=C(R_f)=\Omega(\log n)$, $f^{(k)}$ on $n$ variables, "readily seen to be in $NC^2$" | 7 | p. 197 | same |
| the chain to $\Omega(\log^{1+\epsilon'}n/\log\log n)$; $\epsilon'$ undefined | 7 | p. 197, 300 dpi: $C(R_{f^{(k)}})\ge(1+\epsilon)\cdot C(R_{f^{(k/2)}})\ge(1+\epsilon)^{\log k}\cdot C(R_f)=k^{\log(1+\epsilon)}\cdot\Omega(\log n)=\Omega(\log^{1+\epsilon'}n/\log\log n)$ | same; $\epsilon'$ is not defined in print either |
| remarks after the proof (explicit, random, weaken) | 7 | p. 197 | same ("we do not" for "we don't", twice) |
| Theorem 5.2, statement | 8 | p. 197, 300 dpi | same in content; summand order, see form D |
| proof: $f_1,\dots,f_k$ random on $\log n$ variables; $\forall i\ C(R_{f_i})=\Omega(\log n)$; $C(R_{f_1\diamond\dots\diamond f_k})\ge\sum_{i=1}^k\epsilon\cdot C(R_{f_i})$; $f=f_1$, $g=f_2\diamond\dots\diamond f_k$; $\Omega(\log^2n/\log\log n)$; "in $NC^2$" | 8 | p. 197, 300 dpi | same |
| uniformity remark | 8 | p. 197 | same. The author copy sets "non-uniform" and "uniform" in italics; print in roman |
| section title and "some possible answers ... imply $NC^1\ne P$" | 7 | p. 197 | same, with "Question" capitalized |

### 3.5 Section 4 of the sheet (proved, stated, cited)

| Item | Sheet p. | Printed | Verdict |
| --- | --- | --- | --- |
| Proposition 3.4 | 5 | p. 194 (proof pp. 194 to 195) | same |
| Corollary 3.5 | 5 | p. 195 | same |
| Lemma 6.1; $f_{i+1}$ at depth $i$; $n^k$ variables | 8 to 9 | p. 198 | same. Proof wording: "putting in every node of $T$ of depth $i$ ... and letting the leaves be the input wires" (author copy: "putting, in every node in $T$ ..., and the leaves are the input wires") |
| Lemma 7.1, proof omitted | 10 | p. 199 | same |
| Theorem 7.2, $C(U^m_{k,n})\ge nk-2$; "for all values of $k$ and $n$"; via $I^{(\wedge k)}_n$ and $\le_2$ | 9 to 10 | p. 199 (statement), pp. 199 to 200 (proof) | same. Wording: "a tight lower bound which relies on" (author copy: ". It relies on"); "we are not convinced that one exists" (author copy: "not sure at all that one exists"); "As for $I^{(k)}_n$" (author copy: "like in"); "there exists a leaf" (author copy: "there exist") |
| Lemma 8.1 | 11 | p. 200 (proof p. 201) | same. Proof wording: "A minterm (or maxterm) of $f\diamond g$ ... (or a maxterm $M^i_g$, respectively)" |
| Corollaries 8.2, 8.3 | 11 | p. 201 | same |
| Corollary 8.5 | 12 | p. 201 | same |
| Theorem 8.6, parameters, $\Omega(k(\log\log n)^2)$, $\Omega(\log n\cdot\log\log n)$ | 12 | p. 201 | same |
| truth table "as extra $n$ input bits" | 12 | p. 201: "could be given as an extra $n$ input bits"; "it does not matter if" (author copy: "we don't care if") | same in content |
| weaker than $\Omega((\log n)^2)$ of [15]; "slightly improved" | 11 | p. 200 | same |
| stated without proof: $C(R\otimes R')\le C(R)+C(R')$; $C(R_{f\diamond g})\le C(R_f)+C(R_g)$; $C(U_{k,n})\le kn(1+o(1))$; $\Phi(U_{1,n})\ge n-1$; Khrapchenko additive | 4; 6; 9; 13; 13 | p. 194; p. 196; p. 198; p. 202; p. 202 | same |
| Theorem 3.6, $C(R)\ge2(\log n)^2$, $\Phi(R)=\Omega(\sqrt{C(R)})$; obtained independently in [6] | 5 | p. 195 | same |
| cited: Proposition 2.1 | 2 | p. 192 | same |
| cited: Theorem 2.6, Corollary 2.7 | 4 | p. 193 | same |
| cited: Theorem 4.2, $\frac34$ | 6 | p. 196 | same. Lead-in: "Implicit in [1] is the following theorem." (author copy: "Implicit in [1] is:") |
| cited: Theorem 4.3 | 7 | p. 196 | same |
| cited: Theorem 6.2, $kn-O(k^2\sqrt{n\log n})$ | 9 | p. 198 | same |
| cited: Theorem 6.3, $kn-O(k^3\log k)$, "to appear"; remark $k\ge\sqrt n$ | 9 | p. 199 ([9] p. 203: "to appear") | same |
| cited: Theorem 8.4, $l=c\log n$, $I_{l,n}\le_1R^m_f$; set covering | 11 to 12 | p. 201: "There exists a monotone function"; "the Set-Covering problem" (small capitals) | same ("exists" for "exist") |
| cited: Feder and others | 4 | p. 194 | same |
| **"Two references in proofs are dangling: 'Propositions 2.1 and 2' (p. 10) and 'Proposition 2' (p. 12)."** | 10; 12 | p. 200: "By Propositions 2.1 and 2.2, we have $C(I^{(\wedge k)}_n)\ge kn$." (read at 300 dpi). p. 201: "the additivity of the rank lower bound (Proposition 3.4)" | **differs.** In print the second reference reads "Proposition 3.4", as the sheet's remark guessed. The first reads "Propositions 2.1 and 2.2". Scout's remark: 2.2 is Theorem 2.2 ($d(f)=C(R_f)$) in the paper's numbering, and no Proposition 2.2 exists; so the first reference is still not resolved in print. Which item is meant is not stated in the source |
| "Khrapchenko's lower bound [11]", but [11] is Kantor and [10] Khrapchenko | 13; 14 | p. 202 "[11]"; p. 203: [10] Khrapchenko, [11] Kantor | same: the off-by-one stands in print |

### 3.6 Sections 5 to 7 of the sheet (N7, seed check, abstract)

Every passage these sections use is listed above with its printed page; all are the same
in content. Pages in print, for the passages named there: Lemma 6.1 and the proof of
Theorem 5.2 → p. 198 and p. 197; the table sentence of Section 5 → p. 197; the
truth-table sentence of Theorem 8.6 → p. 201; "readily seen to be in $NC^2$", "in
$NC^2$", "uniform $NC^2$" → p. 197; the plan → p. 202; the monotone sentence → p. 201;
key observation G → pp. 191 to 192; "clearly" → p. 196; $R_f$ → p. 192; Theorem 2.3 →
p. 193; $f\diamond g$ → p. 195; Theorem 4.3 and [8] → p. 196 and p. 203; Edmonds and
others → p. 198 and [4] p. 203. Abstract: p. 191, "Is it easier", same words as the
author copy. Scout's remark: no verdict of the seed check (K-02, Section 6) depends on a
wording that differs in print.

## 4. The sentence on "the examples in the previous section"

Printed p. 197, Section 5 ("Compositions of functions and $NC^1$ vs. $P$"), the end of
its first paragraph. The two sentences before it, the sentence, and what follows:

> "The main idea is that if we start with a hard function on a few bits and compose it
> with itself many times, then we will hopefully get a function on $n$ variables with
> super-logarithmic depth complexity but which can be defined in $P$ (and even in
> $NC^2$). The following theorem shows that some possible answers to Question 4.1
> imply $NC^1\ne P$. Note that the condition we need is much weaker than the separation
> provided by the examples in the previous section."

The paragraph ends there. The next text is Theorem 5.1: "If for some $1\ge\epsilon>0$,
every $f$ satisfies $C(R_{f\diamond f})\ge(1+\epsilon)C(R_f)$, then $NC^1\ne NC^2$."

Against the author copy (p. 7): the same words, except "question 4.1" with a lower-case
q there. The previous section in print is Section 4, pp. 195 to 196. Print gives no
further hint which examples are meant. Scout's remark: both readings of the sheet stay
open; print does not decide between them.

## 5. Other differences met on the way

All read on the printed images; the author-copy side from its text layer (words only).
None changes a statement.

- p. 191: journal line, code, copyright; "Raz, and" (author copy "Raz and"); key words
  and classification (Section 3.1).
- p. 192: "quite different from"; base-2 remark in parentheses, not a footnote; "the
  following result" before Proposition 2.1.
- p. 193: "the following result" before Theorem 2.3; word order in the definition of
  $\le_\alpha$.
- pp. 194 to 195: "as follows:" in Definitions 3.1 and 3.2 and in the definition of
  $f\diamond g$; "so it may be"; "it was proven in [6]".
- p. 196: "A natural question to ask here is the following."; "Implicit in [1] is the
  following theorem."
- p. 197: "In this section, we"; "versus"; "Question 4.1"; "we do not" twice; "the
  following theorem." (author copy "theorem:"); comma before "then" in Theorems 5.1 and
  5.2; summand order in Theorem 5.2; "in the assumption" placed after the choice of
  $f,g$ in the proof of Theorem 5.2; roman "non-uniform", "uniform".
- p. 198: "the following conditions hold"; wording of the proof of Lemma 6.1.
- pp. 199 to 200: "the following conditions hold" for $U^m_{k,n}$; "which relies";
  "not convinced"; "As for"; "Propositions 2.1 and 2.2"; "there exists a leaf".
- pp. 200 to 201: "In this section, we show"; "we can prove the following result."
  (author copy "we can prove this:"); "(or maxterm)", "(or a maxterm ...,
  respectively)"; "There exists a monotone function"; "Set-Covering problem";
  "(Proposition 3.4)"; "it does not matter"; "an extra $n$ input bits".
- p. 202: section title "Conclusions and future work" (author copy "Future work"); "In
  this paper, we"; "first ... second"; "rather than for an explicit construction";
  "on the other hand".
- pp. 203 to 204: reference wording as in Section 3.1.

## 6. Verdict

The words "version read: an author copy" can be replaced by "also read in the printed
text (pp. 191 to 204), same in content" for every definition, form A to I, theorem,
bound and cited result of the sheet, with the sheet's page numbers mapped by Section 2;
the replacement fails only for the sheet's sentence that "two references in proofs are
dangling" (in print they read "Propositions 2.1 and 2.2" and "Proposition 3.4"), and
three passages the sheet quotes or places from the author copy differ in wording or
placement in print (form B's "A natural question here to ask is", the lower-case
"question 4.1", and the base-2 "footnote 1"), as do the author copy's descriptors
(classification 68Q99, key words) in Section 0.

## 7. Not verified

- Formulas outside the sheet's statements (displays inside proofs not quoted by the
  sheet, e.g. in the proofs of Proposition 3.4, Theorem 7.2, Lemma 8.1) were not compared
  symbol by symbol. A word-level diff of the two text layers cannot see differences
  inside formulas; the recognised layer of the scan is noisy there.
- Wording differences in Section 5 were found by that diff and confirmed on the printed
  images; on the author-copy side they rest on its text layer, not on its images, except
  pp. 1, 7, 8.
- The page table rests on that alignment plus a check at the section starts; a boundary
  may be off by a line.
- The provenance of the owner's scan beyond what its pages show.
- The reading of the publisher's code "040191-14" (Section 1).
- All scout's remarks.
