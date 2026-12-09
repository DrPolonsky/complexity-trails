# M-07. Search: an amplification theorem with a superlinear size threshold for $\mathsf{NC}^1$ against $\mathsf P$

Scout run 1 of 9 Dec 2026 (run 235); revised in scout run 2 of 9 Dec 2026, after the
audit `ledger/2026-12-09-M-07-auditor-1.md` (verdict fail). Status claimed: **sourced**
for the statements transcribed from the sources, at the read depth given per source in
Sections 0 and 9; the tables A and B, the steps of Section 2.1a, and every remark
marked "scout's" are **derived** (the scout's comparison and steps, unaudited). No
proofs. The written reason of the board's issue text (N16) is the builder's part and is
not argued here.

The question, as the dispatch makes it exact: for a named problem in $\mathsf P$ and a
named model, a lower bound slightly above the proved ones, in size ($n^{1+\varepsilon}$,
or $n^c$ for a fixed $c$; gates, wires or leaves), implies that $\mathsf P$ is not
contained in $\mathsf{NC}^1$, uniform or non-uniform.

Conventions. "J" is the journal text of Allender, Koucký 2010; "J-a" its author copy;
both as in `notes/m/M-01-allender-koucky-2010.md` (audited). "n.s." means: not stated
in the source at the place cited. "via M-0x" means: taken from that audited sheet, not
re-read by me.

## 0. Identification and versions

### 0.1 Murray, Williams 2017 (located in this run; Appendix D had no identifier)

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| CCC 2017, LIPIcs 79, article 8, pp. 8:1 to 8:21 | doi 10.4230/LIPIcs.CCC.2017.8. Resolved at DataCite (Crossref answers 404 for this prefix): "Easiness Amplification and Uniform Circuit Lower Bounds", Murray, Cody D.; Williams, R. Ryan; LIPIcs Volume 79, CCC 2017, number 8, 8:1 to 8:21; available 1 Aug 2017. Title, first author, year match the citation of Appendix D. PDF metadata: created 13 Jul 2017 | yes, `drops.dagstuhl.de` | **yes, full text, pp. 8:1 to 8:21, Appendices A and B included** |
| MIT DSpace, handle 1721.1/137358 | listed in search results | probably | no; whether it differs from the LIPIcs file: not determined |
| CORE, download 84869269 | listed in search results | probably | no |
| ECCC, arXiv, journal | none found: query Q2 below; the authors' list `people.csail.mit.edu/rrw/projects.html` links only the LIPIcs page | | |

Version read: the LIPIcs text. Page numbers below are LIPIcs page numbers.

### 0.2 Cook, McKenzie, Wehr, Braverman, Santhanam, tree evaluation

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| Earlier parts | "[BCMSW09] and [BCMSW.A09]" (footnote, arXiv p. 1); not resolved | not sought | no |
| arXiv | arXiv 1005.2642, v1 only, submitted 15 May 2010. The abs page comment: "Journal version of mostly-previously-published work. 47 pages". The file's title page reads "November 1, 2018"; PDF metadata 10 Nov 2018 (scout's reading: a regenerated file) | yes | yes: pp. 1 to 14 and Section 6 (Conclusion), text layer |
| Journal | doi 10.1145/2077336.2077337. Crossref: "Pebbles and Branching Programs for Tree Evaluation", Cook, McKenzie, Wehr, Braverman, Santhanam, ACM Transactions on Computation Theory 3(2), pp. 1 to 43, January 2012. Crossref licence: the ACM copyright policy, no open licence. OpenAlex (9 Dec 2026, run 2): the publisher location is "publishedVersion", not open access; the work's only open location is arXiv 1005.2642. `dl.acm.org/doi/pdf/10.1145/2077336.2077337` answered HTTP 403 to a scripted request (run 2) | none found | no |
| Journal layout, author copy | `https://www.cs.toronto.edu/~wehr/resume/TCT.pdf`. ACM template with placeholders "ACM Journal Name, Vol. V, No. N, Article A, Publication date: YYYY"; 43 pages; PDF metadata 18 Jul 2011 | yes | **yes: pp. A:1 to A:4, A:12 (page image, 100 dpi), Conclusion (p. A:41)**, text layer except A:12; **p. A:6 (text layer), run 2** |
| Reprint | doi 10.1145/3588287.3588303 (the seed of Appendix D). Crossref: same title and authors, in "Logic, Automata, and Computational Complexity", pp. 261 to 318, 23 May 2023; no licence listed. OpenAlex (run 2): "closed", no open location | none found | no |

Version read for every statement: the journal-layout author copy. Run 2 checked for an
open copy of the two later ACM texts (above) and found none, so this copy is the latest
open version found; the two ACM texts are listed for the owner. Whether it equals the
TOCT text: not determined. Seen in both files:
the numbering differs (arXiv Theorem 7, Theorem 8, Corollary 9 are Theorem 3.1,
Theorem 3.2, Corollary 3.3 of the journal layout); the statement of the corollary is
the same in both (text layers; journal layout also on a page image).

### 0.3 Cook, Mertz 2024

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| ECCC | TR23-174, 15 Nov 2023 (held in `sources/pdf/`) | yes | no |
| STOC 2024 | doi 10.1145/3618260.3649664. Crossref: "Tree Evaluation Is in Space $O(\log n\cdot\log\log n)$", Cook, Mertz, STOC 2024, pp. 1268 to 1278, 10 Jun 2024 | not sought | no |
| SIAM J. Comput. | doi 10.1137/24M1690126 (Crossref title search: title, Cook, Mertz, SICOMP, 10 Oct 2025) | publisher file not sought | no |
| Author copy of the journal version, "cm25" | `Cook-Mertz-2025-tree-evaluation-SICOMP-authorcopy-cm25-iuuk.pdf` (held). Footnote p. 1: "A previous version of this work appeared in STOC'24 as [CM24]"; the acknowledgments thank "the reviewers of ECCC, STOC, and SICOMP" | yes | **yes: abstract, Section 1 (pp. 1 to 4), Section 6 (pp. 16 to 20)**, text layer |

Version read: cm25. Whether it equals the SICOMP text: not determined. The audited
note `notes/k/K-04-prior-art.md` (Sections 1 and 2.12) records the same versions.

### 0.4 Allender, Koucký 2010 (re-read at Theorems 4.5 to 4.7)

Versions as in M-01, Section 0 (audited). In addition: the shared folder holds
`Allender-Koucky-2010-amplifying-lower-bounds-self-reducibility-JACM-57-3-published-owner-copy.pdf`
(MD5 `5224112b83fefac7a3648f2151a270ca`). Its pages carry "Journal of the ACM, Vol. 57,
No. 3, Article 14, Publication date: March 2010". M-01 did not open it.
`sources/README.md` at the repository root records it, in the section "Received from
the owner, 8 Dec 2026 (after checkpoint 9)": received as `1706591.1706594.pdf`, placed
in the folder by the owner and renamed by the chair, identified from the first page,
described as the published text, doi
10.1145/1706591.1706594, 36 pages. (Run 1 wrote that the file was not recorded there;
that was wrong.) doi 10.1145/1706591.1706594 resolves again (Crossref, runs 1 and 2):
"Amplifying lower bounds by means of self-reducibility", Allender, Koucký, Journal of
the ACM 57(3), pp. 1 to 36, March 2010. Title, first author and year match.

Pages of J opened. Run 1: pp. 14:22 to 14:24 on page images (150 dpi), pp. 14:33 to
14:34 in the text layer. Run 2: pp. 14:2 to 14:7, 14:19, 14:21 to 14:24 on page images
(150 dpi); a search of the whole text layer for "NL", "#L", "GapNC" and "P".

Version read: J (this copy). J-a, Theorem 4.5 and the paragraph after it: the same
wording (text layer). Earlier versions, read in run 2 on page images (150 dpi): E0
Theorem 14 (p. 8) and E1 Theorem 15 (p. 9) state that if
$\mathsf{NL}\subseteq\mathsf{NC}^1$, then $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is
computable by $\mathsf{NC}^1$ circuits with $o(n^2)$ wires (an upper bound; M-01,
Section 0, records the same). The contrapositive printed after it, in E0 and E1 alike,
asks for a lower bound: if $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ "requires
$\mathsf{NC}^1$ circuits of size $\Omega(n^2)$", then $\mathsf{NC}^1\ne\mathsf{NL}$. J
states size $O(n^{1+\varepsilon})$ for every $\varepsilon>0$, and the threshold
$\Omega(n^{1+\varepsilon})$ for some $\varepsilon>0$ (p. 14:23).

### 0.5 Atserias, Müller 2025 (met in the search)

| Version | Identifier, date | Open copy | Opened |
| --- | --- | --- | --- |
| arXiv | arXiv 2503.24061: v1 31 Mar 2025, v2 21 Jun 2025 (abs page). Title "Simple general magnification of circuit lower bounds"; authors Atserias, Albert; Müller, Moritz. Title page of v2: "June 24, 2025" | yes | **v2: pp. 1 to 6, Section 5 (pp. 15 to 17) and the Discussion on p. 18**; p. 17 on a page image (100 dpi), the rest text layer |
| Author's page | `https://www.cs.upc.edu/~atserias/papers/magnification/magnification.pdf` (returned by query Q3). Title page "June 21, 2025"; 24 pages; PDF metadata CreationDate 21 Jun 2025 | yes | yes, in run 2: its full text layer compared with that of v2, character by character with white space removed. Two differences only: the date on the title page ("June 21, 2025" against "June 24, 2025") and the arXiv stamp that v2 carries. No difference in content |
| Published version | none found (Crossref title search, 9 Dec 2026) | | |

Version read: arXiv v2. The copy on the author's page has the same text (comparison
above).

## 1. The search record

Every query word for word, in the order run. All web searches in the tool's standard
mode, 9 Dec 2026. The result lists are data; summaries written by the search tool were
not used as evidence. Only files I opened are used.

The names under which the statement was searched: **hardness magnification**;
**amplifying lower bounds / amplification**; **bootstrapping**; **downward
self-reducibility / self-reduction**; **easiness amplification**; **sharp threshold**;
**superlinear lower bound for logarithmic-depth circuits (depth reduction)**; **tree
evaluation / composition**.

| # | Query | What it returned that I followed |
| --- | --- | --- |
| Q1 | `Murray Williams "Easiness amplification and uniform circuit lower bounds"` | DROPS (LIPIcs) page; MIT DSpace 1721.1/137358; CORE copy |
| Q2 | `"Easiness amplification" Murray Williams ECCC TR17` | no ECCC report of this title; ECCC TR17-188 is another paper of the same authors |
| Q3 | `hardness magnification "P" "NC^1" superlinear size lower bound implies P not in NC1` | ECCC TR19-168, TR18-139, TR19-118; FOCS 2019 CJW; OPS (ToC 2021, CORE); Atserias's page "magnification.pdf"; arXiv 1911.08297. All but "magnification.pdf" are held in audited sheets M-04, M-05, M-06; among them, arXiv 1911.08297 is the arXiv version of Chen and others 2022, the source of M-06 (M-06, Section 0, first table). Run 1 had counted it as not held. "magnification.pdf" is a copy of Atserias, Müller (Section 0.5; compared in run 2) |
| Q4 | `amplifying circuit lower bounds logarithmic depth n^{1+epsilon} size implies P not contained in NC1` | Lipton, Williams journal copy; ECCC TR08-038 (Allender, Koucký); Williams "WeakUniformity-journal-rev.pdf" (not opened) |
| Q5 | `bootstrapping lower bounds formulas "P-complete" problem n^{1+epsilon} formula size separation P NC1` | ECCC TR24-145, TR18-132, TR16-071, TR18-199, TR12-062; arXiv 1807.06323; none opened (titles in the list do not concern $\mathsf P$ against $\mathsf{NC}^1$) |
| Q6 | `"downward self-reducible" P-complete problem "NC^1" circuit size lower bound amplification Allender` | ECCC TR08-038 and its revisions; IM AS CR preprint 127; ECCC TR17-073 ("New Insights on the (Non)-Hardness of Circuit Minimization and Related Problems", title checked, not opened) |
| Q7 | `"easiness amplification" OR "lower bound amplification" log-depth circuits "P vs NC1"` | Murray, Williams copies; ECCC TR23-176 ("A Technique for Hardness Amplification Against $\mathrm{AC}^0$", title checked, not opened); LIPIcs CCC 2024.1 (not opened) |
| Q8 | `tree evaluation formula size lower bound weak lower bound implies P not in NC1 magnification composition` | ECCC TR23-174; Mertz's pages cm24, cm25, m22; York pages (Edmonds and others on tree evaluation, not opened); **`www.cs.toronto.edu/~wehr/resume/TCT.pdf`**, opened (0.2); Cook's MFCS copy (not opened); arXiv 1301.1425 (not opened) |
| Q9 | `"sharp threshold" OR "hardness magnification" "polynomial-time" problem "does not have" formulas "n^{1+" "P \not\subseteq NC^1"` | CJW20 copies (held, M-05); **arXiv 2503.24061 (Atserias, Müller)**, opened (0.5) |
| Q10 | `superlinear size lower bound logarithmic depth circuits explicit function in P consequence "NC^1" Valiant depth reduction amplification` | arXiv 2609.22732, ECCC TR18-192, arXiv 1811.04828, arXiv 1005.1009, Paturi, Saks, Zane 1997, arXiv 1511.07860, 1607.04842, ECCC TR14-020, arXiv 2111.09671; none opened (titles concern depth-3 circuits, rigidity and min-rank) |
| Q11 | `"circuit value problem" OR "circuit evaluation" formula size lower bound n^{1+epsilon} implies "P not in NC^1" OR "P ⊄ NC1" self-reduction` | Lipton, Williams; ECCC TR08-038; Ramachandran's SICOMP 1992 copy, ECCC TR24-145, LIPIcs ITCS 2025.30, arXiv 1208.2721, arXiv 2012.02210 (none opened) |
| Q12 | `"NL" "NC^1" "n^{1+\epsilon}" lower bound "Boolean iterated matrix" separation P vs NC1 amplification follow-up` | ECCC TR17-156; LIPIcs STACS 2018.21; arXiv 1710.05481; arXiv 2406.16015 (Rossman 2024, iterated sub-permutation matrix multiplication); arXiv 2603.03612; ECCC TR21-094, TR15-073. None opened |

Registry lookups: DataCite for 10.4230/LIPIcs.CCC.2017.8; Crossref for
10.1145/2077336.2077337, 10.1145/3588287.3588303, 10.1145/3618260.3649664,
10.1145/1706591.1706594; Crossref title searches for the journal version of Cook,
Mertz (found 10.1137/24M1690126) and of Atserias, Müller (none). The arXiv API answered
HTTP 429; I used the arXiv abs pages instead.

Not done: a forward-citation search on Allender, Koucký 2010, Theorem 4.5 (who cites
or extends it). Proposed as a follow-up.

## 2. Sheets of the sources opened

Rule 4 entries for every bound: problem, model, basis, size measure, depth,
uniformity.

### 2.1 Allender, Koucký 2010, Theorems 4.5 to 4.7 (J, pp. 14:19, 14:23, 14:24; conventions pp. 14:2 to 14:7)

Conventions of the paper, re-read in J in run 2 on page images:
- Size and depth (p. 14:5). The size of a circuit is the number of its wires (edges).
  The depth is the length of the longest path from an input node to an output node.
  A circuit computes a function $\{0,1\}^n\to\{0,1\}^m$; oracle gates may have several
  output bits.
- Families (p. 14:6). "$f$ is computable by circuits with property $\gamma(n)$" means a
  family $\{C_n\}_{n\ge1}$ in which each $C_n$ has property $\gamma(n)$ and computes
  $f_n$. Asymptotic statements are taken with respect to the input size.
- Languages (p. 14:6). A language is identified with its characteristic function.
- $\mathsf{NC}^1$ (p. 14:7): "the class of functions computable by circuits of fan-in
  two AND and OR gates, and unary NOT gates, having depth $O(\log n)$". The definition
  has no size clause. (Run 1 added "polynomial size" here; the source does not have
  it.) The class names also name the circuit families: "$\mathsf{NC}^1$ circuits"
  (p. 14:7).
- The classes are function classes (p. 14:7), and "As presented, these classes are
  *nonuniform*" (p. 14:7). Logspace-uniform and Dlogtime-uniform versions are defined
  on the same page.
- Elsewhere: $\mathsf{NC}^1$ "is the class of Boolean functions that can be represented
  by Boolean formulae of polynomial size" (p. 14:2).
- $\mathsf{NL}$, $\mathsf P$: not defined in the paper (scout's search of the text
  layer). The proof of Theorem 4.5 calls the function $\mathrm{BIMM}_{n,n}$, which has
  $n^2$ output bits, "in NL" (p. 14:23). The paper does not say what membership in
  $\mathsf{NL}$ means for a function with several output bits.

**The problem** (p. 14:19; text layer in run 1, page image in run 2).
$\mathrm{BIMM}_{n,d}\colon\{0,1\}^{nd^2}\to\{0,1\}^{d^2}$: the product of $n$ Boolean
$d\times d$ matrices over the ring $(\{0,1\},\mathrm{OR},\mathrm{AND})$. A function
with $d^2$ output bits. $\mathrm{BIMM}_{n,n}$ is complete for $\mathsf{NL}$ (p. 14:23);
under which reductions: not stated in the source at that place.

**Proposition 3.10, second part** (p. 14:19, page image in run 2). For $0<\varepsilon<1$:
$\mathrm{BIMM}_{n,d}$ is reducible to $\mathrm{BIMM}_{n^\varepsilon,d}$ by a reduction of
depth $O(1/\varepsilon)$ and size $O(nd^2)$ using $O(n)$ oracle gates. (The clause has
neither "pure" nor "Dlogtime-uniform"; M-01, Section 3, records the same.)

**Theorem 4.5** (p. 14:23, page image). If $\mathsf{NL}\subseteq\mathsf{NC}^1$, then for
every $\varepsilon>0$, $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is computable by
$\mathsf{NC}^1$ circuits of size $O(n^{1+\varepsilon})$. The same holds with
$\mathsf{CC}^0$, $\mathsf{ACC}^0$ and $\mathsf{TC}^0$ in place of $\mathsf{NC}^1$.

**The paragraph after it** (p. 14:23, page image), in my words, with the source's
quantifiers:
- The dimension bound $2^{\sqrt{\log n}}$ may be replaced by any function in $n^{o(1)}$.
- The contrapositive, printed: if for some $\varepsilon>0$,
  $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ requires $\mathsf{NC}^1$ circuits of size
  $\Omega(n^{1+\varepsilon})$, then $\mathsf{NC}^1\ne\mathsf{NL}$.
- Only an implication, not an equivalence, because
  $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ "is not known (or believed) to be complete for
  NL".
- "Note that this result is for $\mathsf{NC}^1$ *circuit* size; it does not seem to
  translate into a useful statement about *formula* size" (Allender, Koucký, J
  p. 14:23; italics of the source).

**The proof's parameters** (p. 14:23, page image). From $\mathsf{NL}\subseteq\mathsf{NC}^1$:
$\mathrm{BIMM}_{n,n}$ has $\mathsf{NC}^1$ circuits of size $O(n^k)$ for some $k>0$. With
$\varepsilon'=\varepsilon/k$, $\mathrm{BIMM}_{\ell,2^{\sqrt{\log n}}}$ has $\mathsf{NC}^1$
circuits of size $O(n^\varepsilon)$ for $\ell\le n^{\varepsilon'}$. Proposition 3.10
gives a pure reduction of size $O(n2^{2\sqrt{\log n}})$ with $O(n)$ oracle gates for
instances with $\ell\le n^{\varepsilon'}$. Total: $O(n2^{2\sqrt{\log n}}+n\cdot
n^\varepsilon)=O(n^{1+\varepsilon})$. The depth of the circuits obtained is not stated in
the source beyond the class name $\mathsf{NC}^1$.

Rule 4, Theorem 4.5 as a threshold. Problem: $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$.
Model: $\mathsf{NC}^1$ circuits. Basis: fan-in-2 AND, OR, unary NOT (J p. 14:7). Size
measure: wires (J p. 14:5). Depth: $O(\log n)$, by the class (J p. 14:7); the constant
is not stated in the source. Scout's reading of the hypothesis "requires
$\mathsf{NC}^1$ circuits of size $\Omega(n^{1+\varepsilon})$", by the convention of
p. 14:6: every family of fan-in-2 circuits of depth at most $c\log n$, for any constant
$c$, that computes the function has size $\Omega(n^{1+\varepsilon})$. So it bounds size
at depth $O(\log n)$, not size alone. Uniformity: non-uniform (J p. 14:7). Threshold:
$\Omega(n^{1+\varepsilon})$, for some $\varepsilon>0$, with $n$ the number of matrices.
Scout's arithmetic: the input length is $nd^2=n\cdot2^{2\sqrt{\log n}}=n^{1+o(1)}$ bits.
Conclusion as printed: $\mathsf{NC}^1\ne\mathsf{NL}$; for what it gives about
$\mathsf P$, see Section 2.1a. Best bound for the same problem and model: n.s.

**Theorem 4.6** (pp. 14:23 to 14:24, page images). Let $c_{CRR}$ be the constant of
Lemma 3.11. If $\#\mathsf L\subseteq\mathsf{TC}^0$, then
$\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$ is computable by $\mathsf{TC}^0$ circuits of size
$O(n^{2c_{CRR}+4})$; the same with $\mathsf{NC}^1$ in place of $\mathsf{TC}^0$. Printed
after it (p. 14:24): to separate $\#\mathsf L$ from $\mathsf{TC}^0$ it suffices to show a
lower bound of $\omega(n^{2c_{CRR}+4})$ on the size of $\mathsf{TC}^0$ circuits computing
$\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$; "Similarly for $\mathsf{NC}^1$". For the
$\mathsf{NC}^1$ case the proof replaces each $\mathrm{MAJ}_\ell$ gate by $\mathsf{NC}^1$
circuitry of size $O(\ell)$ (Vollmer 1999, Lemma 2.11.1); depth grows by a factor of at
most $O(\log n)$, size by at most a constant factor (p. 14:24). $\mathrm{IMM}_{n,d,\ell}$:
the product of $n$ $d\times d$ matrices of non-negative $\ell$-bit integers (p. 14:19);
$\mathrm{IMM}_{n,n,n}$ is complete for $\#\mathsf L$ (p. 14:23, citing Allender,
Ogihara 1996; the reductions are not stated at that place). $\#\mathsf L$ is "the class
of functions that count the number of accepting paths of NL machines" (p. 14:23).
$c_{CRR}$ is "estimated $<10$" (via M-01, Section 3). The proof (p. 14:24) uses the
hypothesis only to get $\mathsf{TC}^0$ circuits of size $O(n^k)$, for some $k>0$, for
$\mathrm{IMM}_{n,n,n}$ (scout's reading of the proof).

**Theorem 4.7** (p. 14:24, page image). $\mathsf{GapNC}^1\subseteq\mathsf{TC}^0$ if and
only if $\mathrm{IMM}_{n,3,n}$ has $\mathsf{TC}^0$ circuits of size
$O(n^{2c_{CRR}+3})$; the same with $\mathsf{NC}^1$ in place of $\mathsf{TC}^0$. The text
before it (p. 14:24): the two preceding theorems give "only *implications* regarding NL
and #L" because they do not use complete problems; $\mathrm{IMM}_{n,3,n}$ is complete
for $\mathsf{GapNC}^1$ [Caussinus and others 1998]; $\mathsf{GapNC}^1$ is "the class of
functions over the integers, computable by polynomial-size arithmetic formulae"; "All
functions in $\mathsf{NC}^1$ are in $\mathsf{GapNC}^1$, and it has been conjectured that
$\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$ [Allender 2004]". The proof
(p. 14:24): the direction "only if" uses the hypothesis only to get $\mathsf{TC}^0$
circuits of size $O(n^k)$ for $\mathrm{IMM}_{n,3,n}$ (scout's reading of the proof); the
direction "if" "follows from the fact that $\mathrm{IMM}_{n,3,n}$ is complete for
$\mathsf{GapNC}^1$ under $\le_m^{\mathsf{AC}^0}$ reductions"; "The equivalence for
$\mathsf{NC}^1$ follows from the first one by an argument similar to the proof of the
previous theorem." Whether $\mathsf{GapNC}^1$ is meant uniform or non-uniform: not stated
in the source (the remark "As presented, these classes are nonuniform", p. 14:7, follows
a list that does not contain $\mathsf{GapNC}^1$; scout's reading).

Rule 4 for 4.6 and 4.7: model, basis, size measure, uniformity as for 4.5; depth
$O(\log n)$ by the class, the constant not stated; thresholds $\omega(n^{2c_{CRR}+4})$
and $O(n^{2c_{CRR}+3})$, a fixed polynomial each. Scout's reading, as for 4.5: each
hypothesis bounds size at depth $O(\log n)$.

**Text that frames these results** (page images).
- P. 14:2: "superpolynomial bounds would follow as a consequence of some very
  modest-sounding lower bound results (such as a lower bound of size $n^{1.0001}$)";
  the next sentence adds that "a confirmed pessimist would say that this is merely
  evidence that even these modest-sounding lower bounds are likely to remain beyond our
  reach".
- P. 14:3: Håstad 1998 "presents a nearly-cubic lower bound on the formula size for a
  certain function".
- P. 14:4: Fortnow 2000 "showed that SAT does not have logspace-uniform $\mathsf{NC}^1$
  circuits of size $n^{1+o(1)}$" (improvements: van Melkebeek 2004, Theorem 1.5). It is
  the only lower bound against $\mathsf{NC}^1$ circuits that the paper reports
  (scout's reading of pp. 14:2 to 14:4, agreeing with M-01, Section 5).
- P. 14:21, opening of Section 4: the consequence of the general claim "is that
  establishing a lower bound of $\Omega(n^{1+\epsilon})$ for some $\epsilon>0$ on the
  number of wires or gates necessary to compute $f$ would separate some of the circuit
  classes".
- P. 14:24, opening of Section 5: "in order to separate circuit classes such as
  $\mathsf{ACC}^0$ and $\mathsf{NC}^1$, quadratic lower bounds for the circuit complexity
  of certain $\mathsf{NC}^1$-complete problems would suffice."

### 2.1a What is printed, and the steps to a statement about $\mathsf P$

**Scout's steps (derived, unaudited).** Each line is marked "printed" (with its page in
J) or "mine". "Mine" means: not printed in the source at any place I read; my own
reading or inference.

**Theorem 4.5.**
1. Printed (p. 14:23). Hypothesis $\mathsf{NL}\subseteq\mathsf{NC}^1$. Conclusion: for
   every $\varepsilon>0$, $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is computable by
   $\mathsf{NC}^1$ circuits of size $O(n^{1+\varepsilon})$. Problem
   $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$, $n$ the number of matrices; model fan-in-2
   AND, OR, unary NOT; size in wires; depth $O(\log n)$; non-uniform (pp. 14:5, 14:7).
2. Printed (p. 14:23, the paragraph after the theorem). If for some $\varepsilon>0$
   $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ requires $\mathsf{NC}^1$ circuits of size
   $\Omega(n^{1+\varepsilon})$, then $\mathsf{NC}^1\ne\mathsf{NL}$.
3. Mine. The printed conclusion of step 2 does not carry the result. $\mathsf{NC}^1$ is
   non-uniform (p. 14:7), so it contains the characteristic function of every unary
   language, also of an undecidable one, which is not in $\mathsf{NL}$. So
   $\mathsf{NC}^1\ne\mathsf{NL}$ holds outright. (The audit makes the same point.)
4. Mine. Contraposition of step 1 itself: if for some $\varepsilon>0$
   $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is not computable by $\mathsf{NC}^1$ circuits of
   size $O(n^{1+\varepsilon})$, then $\mathsf{NL}\not\subseteq\mathsf{NC}^1$. The
   hypothesis of step 2 (a bound $\Omega(n^{1+\varepsilon})$ for some $\varepsilon$)
   gives this hypothesis with $\varepsilon/2$ in place of $\varepsilon$.
5. Mine. From $\mathsf{NL}\not\subseteq\mathsf{NC}^1$ to a language. The paper
   identifies languages with their characteristic functions (p. 14:6) but does not say
   what $\mathsf{NL}$ means for a function with several output bits (Section 2.1). If
   the non-inclusion is witnessed by a language, take it. If it is witnessed by a
   function $f$ "in NL" with polynomially many output bits, take the language
   $\{(x,i): \text{bit } i \text{ of } f(x) \text{ is } 1\}$: if it were in
   $\mathsf{NC}^1$, copies of its circuits, one per output bit, would compute $f$ in
   depth $O(\log n)$.
6. Mine. $\mathsf{NL}\subseteq\mathsf P$, a standard inclusion that the paper does not
   print. For a function: each output bit decided in $\mathsf{NL}$, hence in
   $\mathsf P$ (this is my reading of "in NL" for functions). Steps 4 to 6 give a
   language in $\mathsf P$ outside $\mathsf{NC}^1$, with $\mathsf{NC}^1$ non-uniform as
   on p. 14:7.
7. Mine. Every logspace-uniform or Dlogtime-uniform family (p. 14:7) is in particular a
   family, so the same language is outside uniform $\mathsf{NC}^1$ too.

Result of steps 1 to 7 (mine, derived): if for some $\varepsilon>0$
$\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ requires $\mathsf{NC}^1$ circuits of size
$\Omega(n^{1+\varepsilon})$ (wires; any depth $c\log n$), then
$\mathsf P\not\subseteq\mathsf{NC}^1$, non-uniform, and so also uniform.

A shorter route, also mine, through the proof rather than the statement. The proof
(p. 14:23) uses the hypothesis $\mathsf{NL}\subseteq\mathsf{NC}^1$ only to get
$\mathsf{NC}^1$ circuits of size $O(n^k)$, for some $k>0$, for $\mathrm{BIMM}_{n,n}$.
Read so, the size bound gives $\mathrm{BIMM}_{n,n}\notin\mathsf{NC}^1$ directly. The
matrix product is computable in polynomial time (mine), and step 5 passes to a
language. This route does not need the meaning of $\mathsf{NL}$ for functions.

**Theorem 4.6, $\mathsf{NC}^1$ part.**
1. Printed (p. 14:23). If $\#\mathsf L\subseteq\mathsf{NC}^1$, then
   $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$ is computable by $\mathsf{NC}^1$ circuits of
   size $O(n^{2c_{CRR}+4})$ ("The same is true with $\mathsf{NC}^1$ in place of
   $\mathsf{TC}^0$"). Problem: the product of $n$ matrices of dimension
   $2^{\sqrt{\log n}}$ with non-negative $n$-bit integer entries (p. 14:19). Model, size
   measure (wires), depth ($O(\log n)$) and uniformity (none) as for Theorem 4.5.
2. Printed (p. 14:24). "to separate $\#\mathsf L$ from $\mathsf{TC}^0$ it suffices to
   show a lower bound of $\omega(n^{2c_{CRR}+4})$ on the size of $\mathsf{TC}^0$
   circuits computing $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$. Similarly for
   $\mathsf{NC}^1$."
3. Mine. "Separate" read as $\#\mathsf L\not\subseteq\mathsf{NC}^1$, the contraposition
   of step 1. (Read as $\#\mathsf L\ne\mathsf{NC}^1$ it would hold outright, as in
   step 3 for Theorem 4.5.)
4. Mine. $\#\mathsf L$ is a class of functions (p. 14:23). Each of them is computable in
   polynomial time (not printed in the paper). A function of $\#\mathsf L$ outside
   $\mathsf{NC}^1$ gives, by step 5 for Theorem 4.5, a language in $\mathsf P$ outside
   $\mathsf{NC}^1$, non-uniform, and so also uniform.

Result (mine, derived): a lower bound $\omega(n^{2c_{CRR}+4})$ on the size of
$\mathsf{NC}^1$ circuits for $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$ gives
$\mathsf P\not\subseteq\mathsf{NC}^1$. The threshold is a fixed polynomial, not
$n^{1+\varepsilon}$.

**Theorem 4.7, $\mathsf{NC}^1$ part.**
1. Printed (p. 14:24). $\mathsf{GapNC}^1\subseteq\mathsf{NC}^1$ if and only if
   $\mathrm{IMM}_{n,3,n}$ has $\mathsf{NC}^1$ circuits of size $O(n^{2c_{CRR}+3})$.
   Problem: the product of $n$ matrices of dimension 3 with non-negative $n$-bit integer
   entries (p. 14:19). Model, size measure, depth and uniformity as for Theorem 4.5. The
   source prints no contrapositive and no separation for this theorem.
2. Mine. Contraposition of "only if": if $\mathrm{IMM}_{n,3,n}$ has no $\mathsf{NC}^1$
   circuits of size $O(n^{2c_{CRR}+3})$, then $\mathsf{GapNC}^1\not\subseteq
   \mathsf{NC}^1$.
3. Printed (p. 14:24, proof): $\mathrm{IMM}_{n,3,n}$ is complete for $\mathsf{GapNC}^1$
   under $\le_m^{\mathsf{AC}^0}$ reductions. Mine: $\mathsf{NC}^1$ is closed under
   these reductions, so from step 2, $\mathrm{IMM}_{n,3,n}\notin\mathsf{NC}^1$. This
   step does not need $\mathsf{GapNC}^1$ to be uniform or inside $\mathsf P$; that is
   not stated in the source (Section 2.1).
4. Mine. $\mathrm{IMM}_{n,3,n}$ is computable in polynomial time. By step 5 for
   Theorem 4.5, a language in $\mathsf P$ lies outside $\mathsf{NC}^1$, non-uniform,
   and so also uniform.

Result (mine, derived): a size bound beyond $O(n^{2c_{CRR}+3})$ for
$\mathrm{IMM}_{n,3,n}$ against $\mathsf{NC}^1$ circuits gives
$\mathsf P\not\subseteq\mathsf{NC}^1$. Mine: by step 1, if the conjecture that the
source reports ($\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$) holds, then
$\mathrm{IMM}_{n,3,n}$ has $\mathsf{NC}^1$ circuits of size $O(n^{2c_{CRR}+3})$, and
this size bound is false.

### 2.2 Murray, Williams 2017 (LIPIcs, read in full)

Definitions (pp. 8:9 to 8:10). $\mathsf{TISP}[t,s]$: multitape Turing machines in time
$O(t)$ and space $O(s)$ (Definition 9). $\mathcal C$-uniform family: a machine in
$\mathcal C$ prints the description of $C_n$ on $1^n$ (Definition 11). $\mathsf{SIZE}[s]$:
at most $s(n)$ **gates**; $\mathsf{DEPTH}[d]$: longest source-to-sink path at most $d(n)$;
$\mathsf{SIZE\text{-}DEPTH}[s,d]$ both; the paper writes $\mathsf{NC}^1$ as
$\mathsf{SIZE\text{-}DEPTH}[n^{O(1)},O(\log n)]$ (p. 8:10). The basis of these classes:
n.s.; the input circuits of the composition problems are over AND, OR, NOT
(Definitions 1, 13).

The problems. **$k(n)$-IO Circuit $t$-Composition** (Definition 1, p. 8:3): given a
circuit $C$ over AND/OR/NOT of size $n$ with $k(n)$ inputs and outputs, $x\in
\{0,1\}^{k(n)}$, and $t\ge1$, output $C^t(x)$; decision version with an index $i$; for
$k(n)=n^{o(1)}$ the name is Circuit $t$-Composition. Solvable in $\tilde O(nt)$ time and
$\tilde O(n)$ space (p. 8:3). **General Circuit $t$-Composition** (Definition 13,
p. 8:10): a $k$-bit input, a circuit $C_{in}$ of size $n$ from $3k$ bits to $k$ bits, a
circuit $C_{out}$ of size $t$ over the basis $\{C_{in},Z\}$, an index $j$. Theorem 14
(p. 8:10): every $L\in\mathsf{TIME}[n^{1+\varepsilon}]$ reduces to General Circuit
$n^\varepsilon$-Composition in $\tilde O(n)$ time; the proof follows the Size Reduction
Lemma of Lipton, Williams. **$d(n)$-Depth Circuit $t$-Composition** (p. 8:4): inputs
restricted to circuits of depth $d(n)$ with $d(n)$ input/output bits.

**Lemma 4 (Easiness Amplification)** (p. 8:5; restated p. 8:11; proof pp. 8:12 to 8:13).
Let $\varepsilon>0$ and $s(n)\le\tilde O(n)$.
1. If $s(n)$-IO Circuit $n^\varepsilon$-Composition has $\tilde O(n)$-size circuits,
   then every problem in $\mathsf{TISP}[n^{k(n)},s(n)]$ has $n\cdot(\log n)^{O(k(n)/
   \varepsilon)}$-size circuits, for every constructible $k(n)\le O(\log n/\log\log n)$.
2. If $s(n)$-IO Circuit $n^\varepsilon$-Composition has $n^{1+o(1)}$-size circuits, then
   for every constant $k\ge1$ every problem in $\mathsf{TISP}[n^k,s(n)]$ has
   $n^{1+o(1)}$-size circuits.

Circuits non-uniform (p. 8:6: "there are no uniformity assumptions on the circuits").
Remarks of the source: uniformity carries through for constant $k$ (p. 8:13); "if the
original circuits for Circuit $n^\varepsilon$-Composition are assumed to be uniform (or
of low depth, respectively) then the composition circuits in the above iterated
construction are also uniform (or of low depth, respectively)" (p. 8:7).

**Lemma 8** (p. 8:6, special case of Lemma 4). For every $\varepsilon>0$: if Circuit
$n^\varepsilon$-Composition has $n^{1+o(1)}$-size circuits, then every problem in
$\mathsf L$ (LOGSPACE) has $n^{1+o(1)}$-size circuits.

**Corollary 5** (p. 8:5; proof p. 8:14). If $n$-IO Circuit $n^\varepsilon$-Composition
has $\tilde O(n)$-size circuits, then $\mathsf{TISP}[n^{(\log n)/\log\log n},\tilde O(n)]
\subseteq\mathsf{SIZE}[O(n^2)]$; by padding,
$\mathsf{TISP}[2^n,2^{\sqrt{n\log n}}]\subseteq\mathsf{SIZE}[2^{O(\sqrt{n\log n})}]$
(page image of p. 8:14).

**Theorem 2** (p. 8:3; proof pp. 8:13 to 8:14). For every $\varepsilon\in(0,1)$, General
Circuit $n^\varepsilon$-Composition has no $n^{1+o(1)}$-size circuits constructible in
logarithmic space. Non-relativizing: Theorem 19 (Appendix A, p. 8:19) gives, for every
$k$, an oracle $B$ relative to which every language in $\mathsf{TIME}[n^k]^B$ has
$O(n)$-size $B$-oracle circuits constructible in $\mathsf{LOGSPACE}^B$.

**Lemma 16** (p. 8:14, page image). Let $\varepsilon>0$, $c,d\ge1$, $e\in[1,d)$, and
$k(n)=o(\log n/\log\log n)$ constructible. If $(\log n)^d$-Depth Circuit
$n^\varepsilon$-Composition has $\mathsf{SPACE}[(\log n)^e]$-uniform circuits of size
$n(\log n)^c$ and depth $O((\log n)^e)$, then every problem in
$\mathsf{TISP}[n^{k(n)},(\log n)^d]$ has $\mathsf{SPACE}[(\log n)^e]$-uniform circuits of
size $n(\log n)^{(c+1)k(n)/\varepsilon}$ and depth $O((\log n)^e)$.

**Theorem 3** (p. 8:4, page image; restated with $e$ for $d'$ and proved p. 8:15). For
every $\varepsilon\in(0,1)$, $c\ge1$, $d\in(1,2)$ and $d'<d$: the problem $(\log
n)^d$-Depth Circuit $n^\varepsilon$-Composition has no $\mathsf{SPACE}[(\log
n)^{d'}]$-uniform circuits of size $n(\log n)^c$ and depth $O((\log n)^{d'})$. The source
restates it (p. 8:4) as: a problem in $\mathsf{TIME}[n^{1+\varepsilon}]\cap
\mathsf{SPACE}[\log^{2-\varepsilon/2}n]$ without $\tilde O(n)$-size $O(\log^{2-\varepsilon}
n)$-depth circuits constructible in $n^{O(\log^{1-\varepsilon}n)}$ time and
$O(\log^{2-\varepsilon}n)$ space. Rule 4: problem as named; circuits, basis n.s., size in
gates (p. 8:10), depth $O((\log n)^{d'})$, uniformity $\mathsf{SPACE}[(\log n)^{d'}]$.
Scout's reading: $d'=1$ is allowed ($d'<d$, and Lemma 16 needs $e\ge1$), which gives
logspace-uniform circuits of size $n(\log n)^c$ and depth $O(\log n)$.

**Theorem 6** (p. 8:6; proof pp. 8:16 to 8:17). For all $d<2$ and $c\ge1$:
$\mathrm{SAT}\notin\mathsf{SPACE}[\log^dn]$-uniform $\mathsf{SIZE\text{-}DEPTH}[n(\log
n)^c,(\log n)^d]$. **Lemma 18** (p. 8:15): if SAT is in that uniform class, then
$\Sigma_k\mathsf{TIME}[n]$ is in $\mathsf{SPACE}[(\log n)^d]$-uniform
$\mathsf{SIZE\text{-}DEPTH}[n(\log n)^{(c+1)k},(\log n)^d]$; the source notes it holds
also for non-uniform circuits (p. 8:16).

**Theorem 7** (p. 8:6; proof Appendix B, pp. 8:20 to 8:21). If SAT has $\tilde
O(n)$-size circuits, then QBF has $2^{\tilde O(\sqrt n)}$-size circuits. Corollary 23
(p. 8:21): if $\mathrm{SAT}\in\mathsf{SIZE}[\tilde O(n)]$ then
$\mathsf L\subseteq\bigcup_k\mathsf{SIZE}[n(\log n)^k]$.

**Bounds the paper reports** (with rule 4 as far as the source gives it).
- p. 8:4: "Fortnow [10] proved (along with follow-up work by [3, 28]) that SAT does not
  have LOGSPACE-uniform $n^{1+o(1)}$-size $O(\log n)$-depth circuits." Basis and size
  measure: n.s. at this place.
- p. 8:4: "it is open whether every language in $\mathsf{NTIME}[2^n]$ has non-uniform
  $O(n)$-size $O(\log n)$-depth circuits."
- p. 8:2: no function in $\mathsf{TIME}[2^{O(n)}]^{\mathrm{SAT}}$ is known to require even
  $4n$-size non-uniform circuits over the basis of all two-input Boolean functions;
  "some progress" cited as [9] (Find, Golovnev, Hirsch, Kulikov).
- p. 8:3: time hierarchy gives problems solvable in time $t$ without LOGTIME-uniform
  $O(t/\log^3t)$-size circuits; every time-$t$ problem has LOGTIME-uniform $O(t\log t)$-
  size circuits [22].
- Santhanam, Williams [25] (pp. 8:2, 8:4): $\mathsf P\not\subset$ P-uniform
  $\mathsf{SIZE}[O(n)]$; a language in $\mathsf L$ without LOGSPACE-uniform branching
  programs of size $O(n^k)$ for every $k$; non-constructive and relativizing (pp. 8:2,
  8:20).

**Open problems the paper states** (p. 8:17). Strengthen Theorem 2 to P-uniform linear
circuits; prove $\mathsf{TIME}[n^k]\not\subseteq$ LOGSPACE-uniform
$\mathsf{SIZE}[n^{k-\varepsilon}]$. The authors "conjecture that the circuit composition
problems defined in this paper, especially General Circuit $n^\varepsilon$-Composition,
require non-uniform super-linear-size circuits". Can one prove
$\mathsf P\not\subset\mathsf P^{\mathsf{NP}}$-uniform $\mathsf{SIZE}(O(n))$?

Not found after reading the full text: any statement whose conclusion separates
$\mathsf P$ (or a problem in $\mathsf P$) from $\mathsf{NC}^1$ or from polynomial-size
formulas; any statement about formulas.

### 2.3 Cook, McKenzie, Wehr, Braverman, Santhanam (journal-layout author copy)

- **Chain (1)** (p. A:2, text layer): $\mathsf{AC}^0(6)\subseteq\mathsf{NC}^1\subseteq
  \mathsf L\subseteq\mathsf{NL}\subseteq\mathsf{LogCFL}\subseteq\mathsf{AC}^1\subseteq
  \mathsf{NC}^2\subseteq\mathsf P\subseteq\mathsf{NP}\subseteq\mathsf{PH}$. The text
  calls these "standard complexity classes"; $\mathsf{AC}^0(6)$ is "given by a uniform
  family" (p. A:2). Uniformity of $\mathsf{NC}^1$ in (1): n.s.
- p. A:2: the authors conjecture that $BT_d(h,k)$ is not in $\mathsf{NL}$; a proof would
  separate $\mathsf{NL}$ and $\mathsf{LogCFL}$, "and hence (by (1)) separate
  $\mathsf{NC}^1$ and $\mathsf{NC}^2$". p. A:3: for each constant $k=k_0\ge2$,
  $BT_d(h,k_0)$ is in $\mathsf{NC}^1$ and $\mathsf L$ (generalized balanced formula value
  problem); "it is important that $k$ be an unbounded input parameter".
- **The problems** (p. A:12, page image). $FT_d(h,k)$: a balanced $d$-ary tree of height
  $h$; each internal node a function $[k]^d\to[k]$ given as $k^d$ numbers; each leaf a
  number in $[k]$; output the root value. Input length $|X|=\Theta(d^hk^d\log k)$.
  $BT_d(h,k)$: is the root value 1.
- **Theorem 3.1** (p. A:12, page image). $BT_d(h,k)\in\mathsf{LogDCFL}$, even with $d$
  as an input parameter.
- **Theorem 3.2** (p. A:12, page image). For each $d\ge2$: if $BT_d(h,k)\in\mathsf L$
  (resp. $\mathsf{NL}$), then there are a constant $c_d$ and a function $f_d(h)$ with
  $\#\mathrm{detFstates}^h_d(k)\le f_d(h)k^{c_d}$ (resp. $\#\mathrm{ndetFstates}^h_d(k)
  \le f_d(h)k^{c_d}$) for all $h,k\ge2$. Here $\#\mathrm{detFstates}^h_d(k)$ is the least
  number of states of a deterministic $k$-way branching program for $FT^h_d(k)$.
- **Corollary 3.3** (p. A:12, page image; arXiv v1 Corollary 9, p. 14). Fix $d\ge2$ and
  any unbounded function $r(h)$. If $\#\mathrm{detFstates}^h_d(k)\in\Omega(k^{r(h)})$, then
  $BT_d(h,k)\notin\mathsf L$. If $\#\mathrm{ndetFstates}^h_d(k)\in\Omega(k^{r(h)})$, then
  $BT_d(h,k)\notin\mathsf{NL}$. In words, p. A:12: any lower bound "with a nontrivial
  dependency on $h$ in the exponent of $k$" for deterministic (nondeterministic) BP size
  would separate $\mathsf L$ ($\mathsf{NL}$) from $\mathsf{LogDCFL}$.
- **Fact 1** (p. A:4): a lower bound $\Omega(k^{r(h)})$ for any unbounded $r(h)$ on the
  number of states for $FT^h_d(k)$ implies $\mathsf L\ne\mathsf{LogCFL}$ (Theorem 3.1
  and Corollary 3.3).
- **Proved bounds the paper states** (p. A:5, Section 1.1, citing its Corollary 5.2;
  text layer; arXiv p. 6 cites the same as Corollary 25): for $h=3$, $\Theta(k^{(3/2)d-1/2})$ states for
  nondeterministic BPs for $BT^3_d(k)$, $\Theta(k^{2d-1}/\log k)$ for deterministic BPs for
  $BT^3_d(k)$, $\Theta(k^{2d-1})$ for deterministic BPs for $FT^3_d(k)$. Upper bounds of
  $O(k^p)$ states from black pebbling with $p$ pebbles; $p=\Theta(h)$ for fixed $d$.
- **Conclusion** (p. A:41, text layer): proving the Thrifty Hypothesis for the
  deterministic case "would separate L from P (Corollary 3.3)". Breaking the Nečiporuk
  $\Omega(n^2)$ barrier for branching programs is named as the next step for $h=4$.

Rule 4 for Corollary 3.3. Problem: $FT_d(h,k)$, $BT_d(h,k)$. Model: deterministic
(nondeterministic) $k$-way branching programs. Basis: not applicable (each non-final
state queries one element of the input tuple and branches $k$ ways, p. A:3, text layer).
Size measure: states. Depth (length): n.s. Uniformity: non-uniform for BPs ("all of our
lower bounds are nonuniform", p. A:3, text layer); the conclusion is about the uniform
class $\mathsf L$.

Not found in the pages read: any statement on formulas, circuit size, or a size threshold
of the form $n^{1+\varepsilon}$ or $n^c$.

### 2.4 Cook, Mertz (cm25)

- **Theorem 1.4** (p. 3; again p. 16). If the KRW conjecture holds, then
  $\mathsf L\not\subseteq\mathsf{NC}^1$.
- **Conjecture 6.1** (p. 16). For a function $f$, $\mathrm{depth}(f)$ is the least depth
  of a fan-in-2 formula (AND, OR, NOT; p. 16) computing $f$. For large enough $n_1,n_2$,
  every $g_1$ on $n_1$ bits and at least a $2/3$ fraction of $g_2$ on $n_2$ bits:
  $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)-O(1)$. "this
  conjecture can be weakened by increasing the $O(1)$ subtractive term" (p. 16).
- **Lemma 6.3** (p. 17). Conjecture 6.1 implies $\mathrm{depth}(\mathrm{TreeEval}_{2,d,h})
  =\Omega(dh)$. Input size $n=d^hk^d\log k$ (p. 17).
- **Theorem 6.4** (p. 19). If $d\ge(\log k)^{\Omega(1)}$, then $\mathrm{TreeEval}_{k,d,h}$
  is in $\mathsf L$.
- **Theorem 6.5** (p. 20). Under Conjecture 6.1 there is a function in $\mathsf L$ that
  requires formulas of depth $\Omega(\log^2n/\log\log n)$; parameters $d=\Theta(\log n)$,
  $h=\Theta(\log n/\log\log n)$, $d^h2^d=n$.
- p. 20: "any weakening which implies that $\mathrm{TreeEval}_{2,d,h}$ requires
  superlogarithmic formula depth is sufficient".
- p. 2: the KRW conjecture states that a similar logic holds for formula depth, "with the
  upshot being that TreeEval separates P from the class of logarithmic depth formulas,
  known as $\mathsf{NC}^1$". p. 4: the KRW conjecture "now implies a much sharper
  separation than $\mathsf P\not\subseteq\mathsf{NC}^1$"; it would give "a superpolynomial
  size separation between non-uniform formulas and uniform branching programs".

Rule 4 for Lemma 6.3 and Theorem 6.5. Problem $\mathrm{TreeEval}_{2,d,h}$. Model fan-in-2
formulas. Basis AND, OR, NOT. Size measure: n.s. (the measure is depth). Depth
$\Omega(dh)$, resp. $\Omega(\log^2n/\log\log n)$. Uniformity: non-uniform formulas, by
p. 4 (text layer). The same rows are in K-04-prior-art, Section 3 (audited).

Not found in the pages read: any size threshold.

### 2.5 Atserias, Müller 2025 (arXiv v2)

Conventions (p. 1). Circuits and formulas over $\neg,\wedge,\vee$ of fan-in at most 2;
size = number of gates; $\mathsf{FML}[s]$, $\mathsf{SIZE}[s]$ for promise problems;
P-uniform-$\mathsf{SIZE}[s]$ adds that $n\mapsto C_n$ is polynomial-time computable.
"Note $\mathsf P/\mathrm{poly}=\mathsf{SIZE}[n^{O(1)}]$ and $\mathsf{NC}^1=
\mathsf{FML}[n^{O(1)}]$" (p. 1). $\mathsf{PFML}[s]$: probabilistic formulas of size $\le s$
with one-sided error, accept YES with probability 1 and NO with probability $\le1/4$
(p. 3). $\epsilon$-$Q$ (p. 5): YES $=Q$; NO = strings at Hamming distance $\ge\epsilon(n)n$
from every element of $Q$.

- **Theorem 1** (p. 3), credited to [27] = Oliveira, Santhanam: $\mathsf{NP}\not\subseteq
  \mathsf{NC}^1$ if there is a real $\delta>0$ with
  $n^{-o(1)}$-$\mathrm{MCSP}[2^{\sqrt\ell}]\notin\mathsf{FML}[n^{1+\delta}]$.
  **Theorem 2** (p. 3), credited to [15]: $\mathrm{MCSP}[2^{\sqrt\ell}]\notin
  \mathsf{FML}[n^{2-\delta}]$ for all $\delta>0$.
- **Theorem 9** (p. 5; proved in Section 4). $\mathsf{NP}\not\subseteq\mathsf{FML}[n^c]$
  for all $c\in\mathbb N$ if there are a real $\epsilon>0$ and a $2^{n^{o(1)}}$-sparse
  $Q\in\mathsf{NP}$ with (a) $n^{-\epsilon}$-$Q\notin\mathsf{FML}[n^{1+2\epsilon+o(1)}]$,
  or (b) $n^{-\epsilon}$-$Q\notin\mathsf{PFML}[n^{2\epsilon+o(1)}]$.
- **Theorem 25** (p. 16). For all reals $\delta,\epsilon>0$ there is $\gamma>0$ such that
  for all $\sigma$ with $\sigma(\ell)\le2^{\gamma\ell}$: if
  $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]\notin\mathsf{PFML}[n^{2\epsilon+\delta}]$, then
  $\oplus\mathsf P\not\subseteq\mathsf{NC}^1$. **Corollary 26** (p. 17, page image):
  $\oplus\mathsf P\not\subseteq\mathsf{NC}^1$ if there are $\epsilon>0$ and
  $\sigma(\ell)\le2^{o(\ell)}$ with $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]\notin
  \mathsf{PFML}[n^{2\epsilon+o(1)}]$.
- **Theorem 27** (p. 17, page image). For all reals $\delta,\epsilon>0$ there is
  $\gamma>0$ such that for all $\sigma$ with $\sigma(\ell)\le2^{\gamma\ell}$: if
  $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]\notin$ P-uniform-$\mathsf{SIZE}[n^{1+\epsilon+
  \delta}]$, then $\mathsf P\ne\mathsf{NP}^{\oplus\mathsf P}$. Theorem 11 (p. 6) is the
  form with $\sigma(\ell)\le2^{o(\ell)}$ and $n^{1+\epsilon+o(1)}$.
- p. 6: the threshold of Theorem 11 "can be judged 'almost known'" because Santhanam,
  Williams [30] showed $\mathsf P\not\subseteq$ P-uniform-$\mathsf{SIZE}[n^c]$ for all
  $c$; the authors ask for "a more constructive proof of the lower bound in [30], one that
  actually exhibits an explicit hard problem in P".
- p. 18, Discussion (text layer): the P-uniform version of their Theorem 24 is void, since its
  conclusion $\mathsf{NP}\not\subseteq$ P-uniform-$\mathsf{FML}[n^c]$ is known [30].
- p. 4: "No explicit problem is known outside $\mathsf{SIZE}[5n]$ or $\mathsf{FML}[n^3]$,
  and no explicit $2^{n^{o(1)}}$-sparse problem is known outside $\mathsf{FML}[n^2]$."

Not found in the pages read: a theorem whose conclusion separates $\mathsf P$ from
$\mathsf{NC}^1$ or from polynomial-size formulas. Sections 2 to 4 and 6 were not read.

## 3. Table A: statements whose conclusion separates $\mathsf P$ (or a problem in $\mathsf P$) from $\mathsf{NC}^1$, from polynomial-size formulas, or from logarithmic depth

**The scout's comparison (derived, unaudited).** Each row: what is assumed and in which
measure. The column "What the hypothesis bounds" classes each hypothesis (revised in
run 2) as one of: (a) size at unbounded depth; (b) size at a stated depth, with the
depth; (c) depth alone; (d) another measure, named. The classing is mine at every row.
A hypothesis stated against a class of depth $O(\log n)$, such as $\mathsf{NC}^1$
circuits, is classed (b): it bounds size against circuits of depth $c\log n$ for every
constant $c$ (J p. 14:6 for the convention, p. 14:7 for the class). Where the printed
conclusion is not literally a separation of $\mathsf P$, the last column names the
inclusion the step needs; that step is the scout's, not printed at the place cited
unless the column says so. Rows from audited sheets cite the sheet.

| # | Source, number, page | Problem; model; basis; measure; depth; uniformity | Hypothesis (threshold) | What the hypothesis bounds (scout's classing) | Conclusion as printed | Step to a separation of $\mathsf P$ (scout's) |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Allender, Koucký 2010, Thm 4.5 and the paragraph after it, J p. 14:23 (page image); this note 2.1, 2.1a | $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$, input $nd^2$ bits; $\mathsf{NC}^1$ circuits; fan-in-2 AND, OR, NOT; wires; depth $O(\log n)$ by the class; non-uniform (J pp. 14:5, 14:7) | for some $\varepsilon>0$: requires $\mathsf{NC}^1$ circuits of size $\Omega(n^{1+\varepsilon})$ | (b) size (wires) at depth $O(\log n)$, every constant $c$ in $c\log n$ | $\mathsf{NC}^1\ne\mathsf{NL}$ (printed contrapositive); with $\mathsf{NC}^1$ non-uniform this holds outright (mine, 2.1a step 3) | 2.1a, steps 4 to 7 (mine): contraposition of the theorem itself gives $\mathsf{NL}\not\subseteq\mathsf{NC}^1$; then a bit language and $\mathsf{NL}\subseteq\mathsf P$ give $\mathsf P\not\subseteq\mathsf{NC}^1$, non-uniform and uniform. Earlier versions E0 Thm 14 (p. 8), E1 Thm 15 (p. 9): upper bound $o(n^2)$ wires under $\mathsf{NL}\subseteq\mathsf{NC}^1$; printed threshold of the contrapositive $\Omega(n^2)$ (Section 0.4) |
| A2 | Allender, Koucký 2010, Thm 4.6 and the sentence after it, J pp. 14:23 to 14:24 (page images); this note 2.1a | $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$; $\mathsf{NC}^1$ circuits; as A1 | a lower bound of $\omega(n^{2c_{CRR}+4})$ on the size of $\mathsf{NC}^1$ circuits ("Similarly for $\mathsf{NC}^1$"); $c_{CRR}$ a universal constant, estimated $<10$ (via M-01) | (b) size (wires) at depth $O(\log n)$, as A1 | "to separate $\#\mathsf L$ from" the class "it suffices"; read as $\#\mathsf L\not\subseteq\mathsf{NC}^1$ (mine, 2.1a) | 2.1a (mine): $\#\mathsf L$ functions are polynomial-time computable; a bit language of such a function is a language in $\mathsf P$ outside $\mathsf{NC}^1$. Threshold a fixed polynomial, not $n^{1+\varepsilon}$ |
| A3 | Allender, Koucký 2010, Thm 4.7, J p. 14:24 (page image); this note 2.1a | $\mathrm{IMM}_{n,3,n}$; $\mathsf{NC}^1$ circuits; as A1 | an equivalence: $\mathsf{GapNC}^1\subseteq\mathsf{NC}^1$ iff $\mathrm{IMM}_{n,3,n}$ has $\mathsf{NC}^1$ circuits of size $O(n^{2c_{CRR}+3})$ | (b) size (wires) at depth $O(\log n)$, as A1 | the equivalence; by contraposition (mine), a size bound beyond $O(n^{2c_{CRR}+3})$ gives $\mathsf{GapNC}^1\not\subseteq\mathsf{NC}^1$ | 2.1a (mine): completeness of $\mathrm{IMM}_{n,3,n}$ under $\le_m^{\mathsf{AC}^0}$ (printed, proof p. 14:24) gives $\mathrm{IMM}_{n,3,n}\notin\mathsf{NC}^1$; it is polynomial-time computable. The source reports the conjecture that $\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$ (p. 14:24) |
| A4 | Lipton, Williams 2013, Cor 3.2, V2 p. 9 (via M-03, §3) | CircEval; Boolean circuits; basis n.s.; size measure n.s.; non-uniform | for every $\delta>0$: no circuits of size $n^{1.1}$ and depth $n^{1-\delta}$ | (b) size $n^{1.1}$ at depth $n^{1-\delta}$, every $\delta>0$ | $\mathsf{NC}\ne\mathsf P$ (uniformity n.s.) | $\mathsf{NC}^1\subseteq\mathsf{NC}$. M-03 §7 (b): $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$, derived. Chen and others 2022 restate the amplification with "(in particular $\mathsf P\not\subseteq\mathsf{NC}$)" (A.1, via M-06, Table 2B) |
| A5 | Lipton, Williams 2013, Thm 1.1 and p. 2 (via M-03, §3) | CircEval; as A4; the circuits of the p. 2 sentence have $n^{.001}$-bit descriptions | p. 2: CircEval $\notin\mathrm{SIZEDEPTH}[n^{1.001},n^{1-o(1)}]$ for such circuits. Thm 1.1 is the equivalence behind it | (b) size $n^{1.001}$ at depth $n^{1-o(1)}$, for circuits with $n^{.001}$-bit descriptions | "to separate P from polynomial-size, $n^{o(1)}$-depth circuits" (p. 2) | depth $O(\log n)$ is $n^{o(1)}$ |
| A6 | Murray, Williams 2017, Thm 3, p. 8:4 (page image); proof p. 8:15; this note 2.2 | $(\log n)^d$-Depth Circuit $n^\varepsilon$-Composition, in $\mathsf{TIME}[n^{1+\varepsilon}]$; circuits; basis n.s.; gates; depth $O((\log n)^{d'})$; $\mathsf{SPACE}[(\log n)^{d'}]$-uniform | none: proved, for every $\varepsilon\in(0,1)$, $c\ge1$, $d\in(1,2)$, $d'<d$ | none: a proved statement | no such circuits of size $n(\log n)^c$ | with $d'=1$: a problem in $\mathsf P$ outside logspace-uniform circuits of size $n(\log n)^c$ and depth $O(\log n)$. A uniform, quasi-linear-size subclass, not $\mathsf{NC}^1$ |
| A7 | Cook, McKenzie, Wehr, Braverman, Santhanam, Cor 3.3, p. A:12 (page image); Fact 1, p. A:4; this note 2.3 | $FT_d(h,k)$, $BT_d(h,k)\in\mathsf{LogDCFL}$ (Thm 3.1); $k$-way BPs; states; non-uniform | fix $d\ge2$, any unbounded $r(h)$: $\#\mathrm{detFstates}^h_d(k)\in\Omega(k^{r(h)})$ | (d) branching-program states, exponent of $k$ growing with $h$; not of the form $n^{1+\varepsilon}$ or $n^c$ | $BT_d(h,k)\notin\mathsf L$; $\mathsf L\ne\mathsf{LogCFL}$ (Fact 1); "would separate L from P" (p. A:41, of the Thrifty Hypothesis) | $\mathsf{NC}^1\subseteq\mathsf L$ is chain (1), printed p. A:2; gives a problem in $\mathsf P$ outside $\mathsf{NC}^1$ in the uniformity of (1), which is n.s. |
| A8 | Cook, Mertz, cm25, Thm 1.4 (p. 3), Lemma 6.3 (p. 17), Thm 6.5 (p. 20); this note 2.4 | $\mathrm{TreeEval}_{2,d,h}$, in $\mathsf L$ (Thm 6.4); fan-in-2 formulas, AND, OR, NOT; depth; non-uniform formulas (p. 4) | the KRW conjecture (Conj. 6.1), or any weakening giving superlogarithmic formula depth for $\mathrm{TreeEval}_{2,d,h}$ (p. 20) | (c) formula depth, under composition | $\mathsf L\not\subseteq\mathsf{NC}^1$; a function in $\mathsf L$ needing depth $\Omega(\log^2n/\log\log n)$ | $\mathsf L\subseteq\mathsf P$. The source itself relates KRW to $\mathsf P\not\subseteq\mathsf{NC}^1$ (pp. 2, 4) |
| A9 | Karchmer, Raz, Wigderson 1995, journal p. 197 (via K-02 and K-04-prior-art 2.0) | the composition functions of K-02; depth through KW games | hypotheses C and D of KRW (communication, depth) | (c) depth, through the communication of KW games | "a separation between non-uniform $\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$" (as K-04-prior-art records) | $\mathsf{NC}^2\subseteq\mathsf P$ |
| A10 | Meir 2020, Prop. 2.9 and Thm 2.6, ECCC rev. 2, pp. 5 to 6, App. A pp. 12 to 13 (via K-04-prior-art 2.1) | $\mathit{IMUX}_{n,d}$ ("tree-evaluation function"), "a function in $\mathbf P$"; depth via $C(KW)$ | Conj. 2.8: $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\omega(\log n)$; or Conj. 2.5 (alternating protocols) | (c) depth, through $C(KW)$ | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed |
| A11 | Gavinsky, Meir, Weinstein, Wigderson, ECCC rev. 11, p. 2 fn. 3, p. 3 (via K-04-prior-art 2.3) | iterated composition of a random $f$ on $\log n$ bits; circuits of fan-in 2; non-uniform $\mathsf{NC}^1$ (fn. 2) | $D(g\diamond f)\ge\varepsilon D(g)+D(f)$ or $D(g\diamond f)\ge D(g)+\varepsilon D(f)$ | (c) depth | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed |
| A12 | Mihajlin, Smal 2021, Thm 12, p. 38:5 (via K-04-prior-art, Section 3) | $h_{\log n}$, in $\mathbf P$; De Morgan formulas | Conj. 11 (XOR-KRW form) | (c) formula depth | depth $\Omega(\log^2N)$ for a function in $\mathbf P$ | depth $\omega(\log N)$ excludes $\mathsf{NC}^1$ |
| A13 | K-04, Theorem 4 (this repository; status derived, not sourced) | $T$, in $\mathsf P$ (Section 2 of K-04); depth $D$ | $H'(t)$ with $t(m)/\log m\to\infty$: a threshold in depth per level of composition | (c) depth per level of composition | $T\notin\mathsf{NC}^1/\mathrm{poly}$; $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ | printed in K-04 |
| A14 | Chen, Jin, Williams 2020, Prop. 1.13, STOC p. 1338 (via M-05, row C20-13) | any class $\mathcal C$, e.g. $\mathsf{NC}^1$ or polynomial-size formulas | an explicit obstruction against $\mathcal C$ exists | (d) an explicit obstruction, an algorithmic object, not a lower bound | "there is a function in $\mathsf P$ that is not in $\mathcal C$" | printed, with $\mathcal C$ free |
| A15 | Lipton, Williams 2013, Cor 1.3, V2 p. 3; p. 13 (via M-03, §5) | QBF; time on multitape Turing machines (M-03, §5); basis, size measure, depth: not applicable | QBF is solvable in time $n^{1+\varepsilon}$ for every $\varepsilon>0$ (the statement as M-03 records it: either QBF is not solvable in time $n^{1+\varepsilon}$ for some $\varepsilon>0$, or $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$; the reading as an implication is mine) | (d) time, an upper bound on running time | $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ | $\mathsf{NC}^1/\mathrm{poly}\subseteq\mathsf{NC}/\mathrm{poly}$ (mine). Added in run 2 |
| A16 | Edmonds, Impagliazzo, Rudich, Sgall, author copy of 8 Aug 2000, abstract and p. 2 (via K-04-prior-art 2.2); also reported in Cook and others, Wehr copy, p. A:6 (text layer, run 2) | Iterated Multiplexor, $k=\log n$, $d=\log n/\log\log n$, input $O(n^2)$, "can easily be seen to be in $\mathsf{AC}^1$" (p. 2, no construction); circuits of bounded fan-in, $\wedge,\vee,\neg$; uniformity n.s. | depth roughly additive under composition (the KRW conjecture) | (c) depth | would separate $\mathsf{AC}^1$ from $\mathsf{NC}^1$ (abstract, as K-04-prior-art records it); Cook and others p. A:6: EIRS "noted that the approach would in fact separate NC1 from AC1" | $\mathsf{AC}^1\subseteq\mathsf P$, chain (1) of Cook and others (printed p. A:2; its use here is mine). Added in run 2 |
| A17 | Koroth, Meir 2018, LIPIcs p. 48:5 (via K-04-prior-art 2.5) | KRW variants; depth: least depth of a fan-in-2 circuit of AND, OR, NOT (p. 48:2) | a relaxed KRW variant with the inner function random and the outer arbitrary; the other relaxation, outer random and inner arbitrary | (c) depth | the former suffices for $\mathsf P\not\subseteq\mathsf{NC}^1$; the latter also implies $\mathsf P\ne\mathsf{NC}^1$ (both as K-04-prior-art records them, in its words) | printed. Added in run 2 |
| A18 | Meir 2025, arXiv v5, Conj. 1.2 and Prop. 1.3, p. 3 (via K-04-prior-art 2.6) | weak KRW; depth of fan-in-2 circuits (p. 3) | for every non-constant $f$ on $m$ bits and every $n$ there is $g$ on $n$ bits with $D(f\diamond g)\ge D(f)+n-O(\log(m\cdot n))$ | (c) depth | $\mathsf P\not\subseteq\mathsf{NC}^1$ ("folklore"; no proof in the passage) | printed. Added in run 2 |
| A19 | de Rezende, Meir, Nordström, Pitassi, Robere, arXiv v3, p. 5 (via K-04-prior-art 2.7) | $KW_f\diamond\mathrm{MUX}$; depth of fan-in-2 circuits (p. 4) | a variant of the KRW conjecture for $KW_f\diamond\mathrm{MUX}$, every non-constant $f$ (credited to Meir 2020) | (c) depth, through communication | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed. Added in run 2 |
| A20 | Mihajlin, Smal 2021, LIPIcs p. 38:2 (via K-04-prior-art 2.4) | $h(f,x)=(f\diamond\dots\diamond f)(x)$, $\log n/\log\log n$ copies, one table; $h\in\mathsf P$ ("not hard to see"); De Morgan formulas, depth | Conj. 2 (KRW), or a weaker form $D(f\diamond g)\ge D(f)+\epsilon D(g)$ or $D(f\diamond g)\ge\epsilon D(f)+D(g)$ for some $\epsilon>0$ | (c) formula depth | $h\notin\mathsf{NC}^1$ | printed. Added in run 2 |

Rows that the audited sheets record and that are not added (mine): Barak and others,
Section 4.6, and Dinur, Meir, p. 3 (K-04-prior-art 2.9, 2.8): the sheet does not record
that the function concerned is in $\mathsf P$. The monotone separation of KRW (K-03b,
row "dR p. 8"): monotone classes, not $\mathsf{NC}^1$. Meir 2020, p. 2, the function $F$
(K-04-prior-art 2.1): the sheet records no upper bound for $F$; Meir 2020 enters as A10.

Scout's remarks on the classing (derived, unaudited; revised in run 2):
- No row bounds size at unbounded depth, class (a).
- Class (b), size at a stated depth: A1 to A5. A1 to A3 bound size at depth $O(\log n)$
  (the class $\mathsf{NC}^1$), A4 at depth $n^{1-\delta}$ for every $\delta>0$, A5 at
  depth $n^{1-o(1)}$. Run 1 had classed A1 to A3 as "size alone"; that was wrong.
- Thresholds: A1 has $\Omega(n^{1+\varepsilon})$ for some $\varepsilon>0$; A4 has
  $n^{1.1}$; A5 has $n^{1.001}$; A2 and A3 have fixed polynomials,
  $\omega(n^{2c_{CRR}+4})$ and beyond $O(n^{2c_{CRR}+3})$.
- So A1 is the one row whose threshold has the form $n^{1+\varepsilon}$ and whose depth
  is $O(\log n)$; A4 and A5 have thresholds of that form at depth close to linear. In
  each of A1, A4, A5 the step to $\mathsf P\not\subseteq\mathsf{NC}^1$ is mine (last
  column).
- Class (c), depth alone: A8 to A13, A16 to A20. Class (d): A7 (states), A14 (an
  obstruction), A15 (time). A6 is proved, uniform, and its class has quasi-linear
  size.

## 4. Table B: nearest misses (superlinear size threshold, another separation)

**The scout's comparison (derived, unaudited).** "Differs" says exactly how the row
differs from the question (a size threshold for a problem in $\mathsf P$ giving
$\mathsf P\not\subseteq\mathsf{NC}^1$). Rule 4 fields not repeated in a row (basis,
uniformity where omitted) are in the sheet the row cites; where that sheet says "not
stated in the source", so does this table.

| # | Source, number, page | Problem; model; measure; depth; uniformity | Threshold | Conclusion | Differs from the question in |
| --- | --- | --- | --- | --- | --- |
| B1 | Allender, Koucký 2010, Thm 4.5 with $\mathsf{TC}^0$, $\mathsf{ACC}^0$, $\mathsf{CC}^0$ in place of $\mathsf{NC}^1$, J p. 14:23 | $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$; constant-depth classes; wires; non-uniform | $\Omega(n^{1+\varepsilon})$ by the same contraposition (scout's) | $\mathsf{NL}\not\subseteq\mathcal C$ | the model is a constant-depth class, not $\mathsf{NC}^1$ |
| B2 | Allender, Koucký 2010, Cor 4.3 (via M-01, §2) | W5-STCONN, BFE, $W_{S_5}$; $\mathsf{CC}^0$, $\mathsf{ACC}^0$, $\mathsf{TC}^0$; wires; constant depth; non-uniform | $\Omega(n^{1+\varepsilon})$, one $\varepsilon$ for all depths | $\mathcal C\ne\mathsf{NC}^1$ | the problem is in $\mathsf{NC}^1$; the separation is of $\mathsf{NC}^1$ from a smaller class |
| B3 | Allender, Koucký 2010, Cor 4.4 (via M-01, §2) | $f$ with $\mathsf{NC}^1$ circuits of depth $d(n)$; $\mathsf{TC}^0$ etc. | no $\mathsf{TC}^0$ circuits of size $O(3^{d(n)})$ | $\mathsf{TC}^0\ne\mathsf{NC}^1$ | as B2 |
| B4 | Chen, Tell 2019, Thm 2 (via M-02, §1A) | BFE, $W_{S_5}$, W5-STCONN; $\mathsf{TC}^0$ with threshold gates; wires; depth $d$; non-uniform | $n^{1+c^{-d}}$ for infinitely many $d$, some $c>1$ | no depth-$d_0$ circuits with $n^k$ wires | as B2 |
| B5 | Lipton, Williams 2013, Thm 1.1 (via M-03, §3) | CircEval (complete for $\mathsf{DQL}$ under polylog-time reductions, Thm 3.1); circuits; depth $n^{1-\delta'}$ | $n^{1+\varepsilon}$ with depth $n^{1-\delta'}$ | equivalence with polynomial size at depth $n^{1-\delta}$ | the hypothesis is a size-depth pair with nearly linear depth (Table A, A4 and A5, for its corollaries) |
| B6 | Murray, Williams 2017, Lemma 4 bullet 2 and Lemma 8, pp. 8:5, 8:6 | Circuit $n^\varepsilon$-Composition (in $\tilde O(n^{1+\varepsilon})$ time); circuits; gates; no depth; non-uniform | upper bound $n^{1+o(1)}$ assumed | $\mathsf{TISP}[n^k,s(n)]$, resp. $\mathsf L$, in $\mathsf{SIZE}[n^{1+o(1)}]$ | an easiness amplification: an upper bound gives an upper bound. Read as a contrapositive it moves an $n^{1+o(1)}$ lower bound from $\mathsf L$ to the composition problem; no conclusion against polynomial size, none against $\mathsf{NC}^1$ |
| B7 | Murray, Williams 2017, Lemma 16, p. 8:14 (page image) | $(\log n)^d$-Depth Circuit $n^\varepsilon$-Composition; circuits; depth $O((\log n)^e)$, $e\in[1,d)$; $\mathsf{SPACE}[(\log n)^e]$-uniform | upper bound $n(\log n)^c$ assumed | $\mathsf{TISP}[n^{k(n)},(\log n)^d]$ in uniform size $n(\log n)^{(c+1)k(n)/\varepsilon}$, depth $O((\log n)^e)$ | as B6, and uniform; it yields Theorem 3 (A6) only with the space hierarchy |
| B8 | Murray, Williams 2017, Cor 5 and Thm 7, pp. 8:5, 8:6 | composition problem; SAT; circuits; gates | upper bound $\tilde O(n)$ assumed | $\mathsf{TISP}[2^n,2^{\sqrt{n\log n}}]\subseteq\mathsf{SIZE}[2^{O(\sqrt{n\log n})}]$; QBF in $\mathsf{SIZE}[2^{\tilde O(\sqrt n)}]$ | the threshold is at quasi-linear size; the separations reached are about exponential-time classes or SAT, not $\mathsf{NC}^1$ |
| B9 | Murray, Williams 2017, Thm 6, p. 8:6 | SAT; circuits; size $n(\log n)^c$; depth $(\log n)^d$, $d<2$; $\mathsf{SPACE}[\log^dn]$-uniform | none: proved | SAT outside that class | proved, uniform, quasi-linear size; problem in $\mathsf{NP}$ |
| B10 | Atserias, Müller 2025, Thm 27 and Thm 11, pp. 17, 6 | $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]$; P-uniform circuits; gates | not in P-uniform-$\mathsf{SIZE}[n^{1+\epsilon+\delta}]$ | $\mathsf P\ne\mathsf{NP}^{\oplus\mathsf P}$ | the conclusion separates $\mathsf P$ from a class above it, not from $\mathsf{NC}^1$; uniform circuits; problem in $\mathsf{NP}$ (scout's reading: MCSP) |
| B11 | Atserias, Müller 2025, Thm 25, Cor 26, pp. 16, 17 | $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]$; probabilistic formulas (one-sided); gates | not in $\mathsf{PFML}[n^{2\epsilon+\delta}]$ | $\oplus\mathsf P\not\subseteq\mathsf{NC}^1$ | conclusion about $\oplus\mathsf P$; the problem is not stated to be in $\mathsf P$ |
| B12 | Atserias, Müller 2025, Thm 9, p. 5; Thm 1 (credited to Oliveira, Santhanam), p. 3 | sparse $Q\in\mathsf{NP}$, resp. $n^{-o(1)}$-$\mathrm{MCSP}[2^{\sqrt\ell}]$; formulas; gates | $\mathsf{FML}[n^{1+2\epsilon+o(1)}]$ or $\mathsf{PFML}[n^{2\epsilon+o(1)}]$; resp. $\mathsf{FML}[n^{1+\delta}]$ | $\mathsf{NP}\not\subseteq\mathsf{FML}[n^c]$ for all $c$; resp. $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | conclusions about $\mathsf{NP}$ |
| B13 | Oliveira, Santhanam 2018, Thm 7 = Thm 33 (via M-04, row OS-16); Chen and others 2022, Prop. 31 (via M-06, Table 2A, E) | $k$-Vertex-Cover, $(n-k)$-Clique, $k=(\log n)^C$; $\mathsf{AC}^0_d$; gates; non-uniform | $\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$, with the quantifiers of each source: OS (M-04, OS-16) for every $d\ge1$ some $\varepsilon>0$; Chen and others (M-06, row E) some $\varepsilon>0$ for every $d\ge1$ (quantifiers added in run 2) | $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | conclusion about $\mathsf{NP}$; model constant depth |
| B14 | Oliveira, Pich, Santhanam 2021, Thm 1.1 items 5, 6 (via M-04, rows OPS-5, OPS-6) | Gap-MKtP; $B_2$-formulas, De Morgan formulas; leaves | $N^{2+\varepsilon}$, resp. $N^{3+\varepsilon}$ | $\mathsf{EXP}\not\subseteq\mathsf{Formula}[\mathrm{poly}]$ | conclusion about $\mathsf{EXP}$ |
| B15 | Chen, Jin, Williams 2020, Thms 1.3, 1.4 (via M-05, rows C20-1, C20-2, C20-4, C20-5) | MCSP, MKtP; probabilistic De Morgan formulas; leaves | $n^{2+\varepsilon}$; $n^2(\log n)^{f(n)}$ | $\oplus\mathsf P\not\subset\mathsf{NC}^1$; $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | conclusions about $\oplus\mathsf P$, $\mathsf{EXP}$ |
| B16 | Chen, Jin, Williams 2020, Thms 1.15, 1.16, 1.18 (via M-05, rows C20-10 to C20-12) | explicit obstructions; De Morgan formulas (leaves), $B_2$-formulas, BPs | obstruction against size $n^{2+\alpha}$ (De Morgan), $n^{1+\alpha}$ ($B_2$, BPs); $n^2(\log n)^{f(n)}$ | equivalences with obstructions for every $n^k$ and with $\mathsf E$ lacking $2^{\varepsilon n}$-size formulas; $\mathsf E\not\subset\mathsf{NC}^1$ | the hypothesis is an obstruction, not a lower bound; the conclusions concern $\mathsf E$. Scout's composition with A14: an obstruction at $n^{2+\alpha}$ gives, for each $k$, a function in $\mathsf P$ outside De Morgan formulas of size $n^k$; that is a fixed-polynomial separation, not $\mathsf P\not\subseteq\mathsf{NC}^1$ |
| B17 | McKay, Murray, Williams 2019, Thm 1.6 (via M-05, row M-6) | search-MCSP$^A[s(n)]$, $A\in\mathcal C$; circuits of depth $O(n)$; non-uniform | no circuits of size $2^n s(n)^c$, all $c$ | $\mathcal C\not\subset\mathsf{NC}^1$, $\mathcal C\in\{\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE},\mathsf{EXP}\}$ | conclusions about classes above $\mathsf P$ |
| B18 | McKay, Murray, Williams 2019, Thm 1.7 bullet 7 (via M-05, row M-13) | MKtP; $\mathsf{TC}^0$, depth $O(1/\varepsilon)$ | $N^{1+\varepsilon}$ | $\mathsf{EXP}\not\subset\mathsf{TC}^0$ | conclusion about $\mathsf{EXP}$ and $\mathsf{TC}^0$ |

## 5. The answer

Revised in run 2. Three parts: what is printed (sourced), the steps to the asked form
(derived, each marked), and what the source says about the distance to proved bounds
and about formulas (sourced).

**1. The theorem, as printed.** Sheet: Section 2.1. Allender, Koucký 2010, J. ACM
57(3), Article 14, doi 10.1145/1706591.1706594; version read: the published text J
(owner's copy), p. 14:23, on a page image.
- Theorem 4.5: if $\mathsf{NL}\subseteq\mathsf{NC}^1$, then for any $\varepsilon>0$,
  $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is computable by $\mathsf{NC}^1$ circuits of
  size $O(n^{1+\varepsilon})$. The same with $\mathsf{CC}^0$, $\mathsf{ACC}^0$,
  $\mathsf{TC}^0$ in place of $\mathsf{NC}^1$.
- The paragraph after it: if for some $\varepsilon>0$
  $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ requires $\mathsf{NC}^1$ circuits of size
  $\Omega(n^{1+\varepsilon})$, then $\mathsf{NC}^1\ne\mathsf{NL}$.
- Problem: the product of $n$ Boolean $d\times d$ matrices, $d=2^{\sqrt{\log n}}$,
  $d^2$ output bits; $n$ counts matrices (p. 14:19). Model: fan-in-2 AND, OR, unary NOT,
  depth $O(\log n)$ (p. 14:7). Size: wires (p. 14:5). Uniformity: none, the classes are
  non-uniform (p. 14:7). Earlier versions E0 (p. 8) and E1 (p. 9): upper bound $o(n^2)$
  wires, printed threshold $\Omega(n^2)$.

**2. The steps to the asked form** (Section 2.1a; all marked "mine" are derived,
unaudited).
- Mine: the printed conclusion $\mathsf{NC}^1\ne\mathsf{NL}$ holds outright for
  non-uniform $\mathsf{NC}^1$, so it does not carry the result.
- Mine: contraposition of Theorem 4.5 itself gives
  $\mathsf{NL}\not\subseteq\mathsf{NC}^1$ from the size bound.
- Mine: a language in $\mathsf{NL}$ (or a bit language of a function "in NL") lies
  outside $\mathsf{NC}^1$; $\mathsf{NL}\subseteq\mathsf P$, not printed in the paper;
  so $\mathsf P\not\subseteq\mathsf{NC}^1$, non-uniform, and so also uniform.
- Mine, a shorter route through the proof: the proof uses its hypothesis only for
  $\mathrm{BIMM}_{n,n}$, so the size bound gives $\mathrm{BIMM}_{n,n}\notin\mathsf{NC}^1$
  directly, and $\mathrm{BIMM}_{n,n}$ is computable in polynomial time.
- Mine: the hypothesis bounds size at depth $O(\log n)$ (every constant $c$ in
  $c\log n$), not size alone. With input length $N=n\cdot2^{2\sqrt{\log n}}=n^{1+o(1)}$,
  the threshold in $N$ is $N^{1+\varepsilon-o(1)}$.

So, as the question asks: a problem in $\mathsf P$
($\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$; its membership in $\mathsf P$ is mine), a model
(non-uniform $\mathsf{NC}^1$ circuits, size in wires, depth $O(\log n)$), a threshold
$\Omega(n^{1+\varepsilon})$ for some $\varepsilon>0$, and a conclusion
$\mathsf P\not\subseteq\mathsf{NC}^1$. The theorem and its threshold are printed; the
step from them to $\mathsf P\not\subseteq\mathsf{NC}^1$ is mine.

The two further theorems of the same paper (Section 2.1a; rows A2, A3): Theorem 4.6 with
threshold $\omega(n^{2c_{CRR}+4})$ for $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$, through
$\#\mathsf L$; Theorem 4.7 with a threshold beyond $O(n^{2c_{CRR}+3})$ for
$\mathrm{IMM}_{n,3,n}$, through $\mathsf{GapNC}^1$. Both thresholds are fixed
polynomials. In both the step to $\mathsf P$ is mine. For 4.7 the source reports the
conjecture that $\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$ (p. 14:24).

**3. What the source says about the distance to proved bounds, and about formulas.**
- No lower bound for $\mathrm{BIMM}$, or for $\mathrm{IMM}$, against $\mathsf{NC}^1$
  circuits is stated in the paper (scout's reading of the pages read; the audit found
  none either). So whether the threshold is "slightly above the proved ones" for this
  problem and model is not stated in the source.
- The only lower bound against $\mathsf{NC}^1$ circuits the paper reports is Fortnow's
  (scout's reading; M-01, Section 5, and the audit agree): SAT has no logspace-uniform
  $\mathsf{NC}^1$ circuits of size $n^{1+o(1)}$ (p. 14:4).
  It concerns SAT, not $\mathrm{BIMM}$, and logspace-uniform circuits.
- The paper calls a lower bound of size $n^{1.0001}$ "very modest-sounding", and adds
  that "a confirmed pessimist would say that this is merely evidence that even these
  modest-sounding lower bounds are likely to remain beyond our reach" (p. 14:2).
- Formulas. Theorem 4.5 "is for $\mathsf{NC}^1$ *circuit* size; it does not seem to
  translate into a useful statement about *formula* size" (p. 14:23; the same sentence
  in E0 p. 8 and E1 p. 9). The paper describes $\mathsf{NC}^1$ as the functions with
  polynomial-size formulas (p. 14:2) and cites Håstad's nearly cubic formula-size lower
  bound "for a certain function" (p. 14:3).

Other sources on the same gap, for size at logarithmic depth (sourced where cited):
Murray, Williams 2017, p. 8:4 (Section 2.2; Section 6, item 7): it is open whether
every language in $\mathsf{NTIME}[2^n]$ has non-uniform $O(n)$-size $O(\log n)$-depth
circuits. McKay, Murray, Williams 2019, p. 3 (via M-05, rows M-3 and M-14): lower bounds
for $O(N)$-size $O(\log N)$-depth circuits remain "an open challenge".

## 6. What the sources say on why size amplification is hard at this level

As the sources state it; no argument of mine.

1. Allender, Koucký, J p. 14:23: Theorem 4.5 is only an implication, not an
   equivalence, since $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$ is not known or believed to
   be complete for $\mathsf{NL}$; the result "is for $\mathsf{NC}^1$ *circuit* size; it
   does not seem to translate into a useful statement about *formula* size".
2. Allender, Koucký, J pp. 14:33 to 14:34 (text layer): they ask whether there are sets
   complete for every level of the $\mathsf{NC}$ hierarchy that are downward
   self-reducible to instances of size $n^\varepsilon$, "Or is there some fundamental
   reason why we were unable to find a downward self-reduction of this sort for any
   problem that is complete for NL or L?" A pure strong downward self-reduction for an
   $\mathsf L$-complete set would give subexponential-size $\mathsf{CC}^0[q]$ circuits for
   $\mathsf L$ (by Thm 5.1), an upper bound the source describes as not yet known; they know of no
   such obstacle for $\mathsf{AC}^0$ self-reductions of $\mathsf L$- or
   $\mathsf{NL}$-complete sets.
3. Allender, Koucký, Thm 5.1 (via M-01, §3, J-a p. 24): a strongly downward
   self-reducible $f$ is in $\mathsf{NC}$; with polynomial-time reductions, in
   $\mathsf P$. The paper reads it as: to show a problem strongly downward
   self-reducible one must already have an efficient algorithm for it (J-a p. 24).
4. Allender, Koucký, J-a p. 9 (via M-01, §3): for general (unbalanced) formula
   evaluation the known reductions to BFE do not appear to be computable by linear-size
   $\mathsf{AC}^0$ circuits; one reason they know no linear-size strong downward
   self-reduction for it.
5. Lipton, Williams, V2 p. 2 (via M-03, §4): Allender, Koucký show that any problem with
   their "oracle self-reduction" property is already in $\mathsf{NC}$. V2 p. 7: the
   block construction gives a "'somewhat low depth' circuit that has small size".
6. Murray, Williams, p. 8:9: "As far as we can tell, we need to be simulating
   small-space computations to pull off this kind of easiness amplification"; removing
   the small-space restriction "would be highly desirable". p. 8:7: the construction
   uses that the output of the circuit (a configuration) is only $n^{o(1)}$ bits at
   every stage. p. 8:8: earlier self-reducibility arguments decompose a computation
   into disjoint parts and improve the simulation itself ("hardness amplifications"),
   in a "top-down" form.
7. Murray, Williams, p. 8:4: "$O(n)$-size $O(\log n)$-depth lower bounds are in general
   far more difficult to reason about than one might think: it is open whether every
   language in $\mathsf{NTIME}[2^n]$ has non-uniform $O(n)$-size $O(\log n)$-depth
   circuits."
8. McKay, Murray, Williams 2019, p. 3 (via M-05, row M-14): "proving even lower bounds
   for $O(N)$-size $O(\log N)$-depth circuits remains an open challenge".
9. Chen and others 2022 (via M-06, Sections 1.2 and 2, Table 2B): the amplifications of
   Allender, Koucký and of Lipton, Williams are among the magnification theorems the
   paper states to be local, "by inspection of each proof" (Proposition 64, pp. 25:46 to
   25:47). For every $\delta>0$: $\mathsf{CircEval}_n\in[n\cdot\mathrm{poly}(\log n),
   n^\delta,n^{1-\delta}]\text{–}\mathsf{Circuit}[n\cdot\mathrm{poly}(\log n)]$, that is
   at most $n\cdot\mathrm{poly}(\log n)$ oracle gates of fan-in at most $n^\delta$, at
   most $n^{1-\delta}$ of them on any path (Definition 11, p. 25:13). For BFE,
   $W_{S_5}$, W5-STCONN and every $\beta>0$: $[O(n^{1-\beta}),n^\beta,O(1/\beta)]
   \text{–}\mathsf{TC}^0[O(n)]$. The paper's thesis (abstract, p. 25:2) is that
   lower-bound techniques against weak models quite often extend to circuits with such
   small fan-in oracle gates.

## 7. Seed check

Not applicable: the dispatch replaces it by Tables A and B. No verdict on N12, N15 or
N16 is given here.

## 8. Abstract against full text

- Murray, Williams, abstract: "if $n^{1.1}$ time computations (or $O(n)$
  nondeterministic time computations) have $\tilde O(n)$-size circuits, then all problems
  in exponential time and subexponential space ... have significantly subexponential-size
  circuits". Body: Corollary 5 states this for $n$-IO Circuit $n^\varepsilon$-Composition
  (p. 8:5), Theorem 7 for SAT (p. 8:6). The $n^{1.1}$-time form is not a numbered
  statement of the body.
- Murray, Williams, abstract: depth lower bounds for "$\mathsf{SPACE}[(\log n)^e]$-uniform
  circuits of $\tilde O(n)$ size and $O((\log n)^e)$ depth", for $1<d<2$ and $e<d$.
  Body, Theorem 3 (p. 8:4): size $n(\log n)^c$ for every $c\ge1$, $d\in(1,2)$, $d'<d$.
  They agree.
- Cook, Mertz, abstract: the KRW conjecture implies $\mathsf L\not\subseteq\mathsf{NC}^1$.
  Body: Theorem 1.4 (p. 3), and the quantitative form Theorem 6.5 (p. 20), depth
  $\Omega(\log^2n/\log\log n)$ for a function in $\mathsf L$.
- Cook and others, abstract: tree evaluation is in $\mathsf{LogDCFL}$ "(and hence in
  P)". Body: Theorem 3.1 (p. A:12). The abstract does not state Corollary 3.3.
- Atserias, Müller, abstract: fixed-polynomial formula-size lower bounds for
  $\mathsf{NP}$ follow from "slightly superlinear formula-size lower bounds for
  approximating any sufficiently sparse problem in NP". Body, Theorem 9 (p. 5): the
  threshold is $n^{1+2\epsilon+o(1)}$ for $n^{-\epsilon}$-$Q$ (or $n^{2\epsilon+o(1)}$
  for probabilistic formulas).

## 9. Not verified, and read depth

Read depth per source:

| Source | Version read | Read depth |
| --- | --- | --- |
| Murray, Williams 2017 | LIPIcs CCC 2017 | full text, pp. 8:1 to 8:21, Appendices A and B; references in the text layer |
| Allender, Koucký 2010 | J (owner's copy of the published text) | sections: pp. 14:2 to 14:7 (introduction, preliminaries) and 14:19, 14:21 to 14:24 (Prop. 3.10, Section 4 to the opening of Section 5) on page images (run 2; pp. 14:22 to 14:24 also run 1); pp. 14:33 to 14:34 (text layer, run 1). The rest via M-01 (audited). Earlier versions: E0 p. 8 and E1 p. 9 on page images (run 2) |
| Cook, McKenzie, Wehr, Braverman, Santhanam | journal-layout author copy; arXiv v1 | sections: pp. A:1 to A:5, A:12, A:41; p. A:6 (text layer, run 2); arXiv pp. 1 to 14 and Section 6. Sections 4 and 5 (pebbling, BP bounds) not read |
| Cook, Mertz | cm25 | sections: pp. 1 to 4, 16 to 20. Sections 2 to 5, 7 and the appendices not read here |
| Atserias, Müller 2025 | arXiv v2 | sections: pp. 1 to 6, 15 to 18. Sections 2 to 4 and 6 not read. Copy on the author's page: full text layer compared with v2 (run 2) |

Not verified:
- Pages whose formulas I took from the text layer only: Murray, Williams all pages
  except 8:4 and 8:14 (page images at 110 dpi); Allender, Koucký pp. 14:33 to 14:34;
  Cook and others pp. A:1 to A:6, A:41 and the arXiv file; Cook, Mertz all pages
  cited; Atserias, Müller all pages cited except p. 17.
- Rows citing M-01 to M-06, K-02, K-03b or K-04-prior-art are taken from those audited
  sheets without re-reading the sources. This includes the rows added in run 2
  (A15 to A20) and the quantifiers of B13.
- Every step marked "mine" in Section 2.1a and in Table A is derived, not audited:
  the reading of the printed contrapositive, the contrapositions, the bit-language
  step, $\mathsf{NL}\subseteq\mathsf P$, $\#\mathsf L$ and $\mathrm{IMM}_{n,3,n}$ in
  polynomial time, the closure of $\mathsf{NC}^1$ under $\le_m^{\mathsf{AC}^0}$, and the
  reading of the proofs of Theorems 4.5 to 4.7. Chain (1) of Cook and others is printed
  (p. A:2) with uniformity not stated.
- The meaning of "in NL" for a function with several output bits, and whether
  $\mathsf{GapNC}^1$ is uniform: not stated in Allender, Koucký (Section 2.1).
- The depth of the circuits built in the proof of Theorem 4.5, beyond the class
  name $\mathsf{NC}^1$: not stated in the source. The note does not use it.
- Whether the journal-layout copy of Cook and others equals the TOCT text, and whether
  cm25 equals the SICOMP text: not determined. The TOCT text and the 2023 reprint have
  no open copy that I found (Section 0.2); listed for the owner.
- No forward-citation search on Allender, Koucký Theorem 4.5 was run by a scout. The
  audit reports one (89 records, Semantic Scholar) that found no theorem of the asked
  form beyond Theorems 4.5 to 4.7; I did not repeat it.
