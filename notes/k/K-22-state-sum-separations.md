# K-22. Statement sheet: the state-sum separations (repository `openai/math`)

Scout run 299 of 13 Dec 2026; revised by scout run 317 of 14 Dec 2026 after the first
audit (`ledger/2026-12-13-K-22-auditor-1.md`, fail). Status claimed: sourced, at the
read depth given per item (first preprint: full text, TeX and PDF; companion: pp. 1 to
9; Lean: text of the named files and a text search of `lean/OAI/Hierarchy/` with the
terms and counts of section 5.3). Not audited after the revision. Everything marked
"scout's remark" or "scout's reading" is a reading of a scout and is unaudited.
Hand-ins: `ledger/2026-12-13-K-22-scout-1.md`, `ledger/2026-12-14-K-22-scout-2.md`,
`ledger/2026-12-14-K-22-scout-3.md` (run 328, after the second audit,
`ledger/2026-12-14-K-22-auditor-2.md`, and the chair's ruling
`ledger/2026-12-14-K-22-chair-1.md`: defects N1 to N7 only; the column of Lean
counterparts in section 5.3 under the ruling's rule).

**Kind of source.** Both papers of this sheet are preprints in a public repository of
the organization OpenAI. They are not refereed. The repository's own README calls its
manuscripts "a form of raw research data, rather than polished academic papers", and
says they were "produced by an unnamed internal OpenAI model" (root `README.md`,
`github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`). Citations of the two
papers and of the Lean files use that tag with the path of the file (section 2): no DOI
and no arXiv identifier was found. Every statement below is "the source states" or "the source
claims". Nothing of it is checked here. No proof was checked.

## 1. Identification and versions

### 1.1 The repository and its history

- `https://github.com/openai/math` exists and is public (GitHub REST API record of the
  repository, read anonymously on 13 Dec 2026). Owner: the organization account
  `openai`. Created 2026-10-06T21:47:02Z. Default branch `main`. Licence field:
  Apache-2.0. Size field: 1085442 (KB). Issues and discussions are switched off
  (`has_issues: false`, `has_discussions: false`). A commit of 2026-10-12,
  `2710f995ca`, is titled "Lock pull request conversations when opened" (commit
  message only; the workflow file was not opened).
- Commit `0a7d702` resolves to `0a7d702ba75db81ba09de7600adeefcd637588c1`, committed
  2026-12-12T17:28:30Z (09:28:30 -08:00), message "Merge pull request #8 from
  [a branch of `openai` whose name contains the name of an AI system, named in the
  source] / Add December 12 mathematics manuscripts and Lean formalizations".
  Parents `231fff3d84` and `2c4c41bc28`.
- Head of `main` when read (13 Dec 2026, about 20:25 EST): the same commit. No later
  commit exists.
- Commits that touch the folder of the first preprint, the folder of the companion,
  `lean/ComparatorChallenges/ArithmeticHierarchy.lean` and
  `lean/OAI/Hierarchy/Strict.lean` (GitHub API, history of each path on `main`):
  exactly one, `92b516ef8e2abf66c3db7aa31438d3010bc7956f`, 2026-11-25T00:04:41Z, "Add
  November 24 mathematics manuscripts and Lean formalizations", merged by `3344da5999`
  (PR #6, 2026-11-25T00:18:47Z). `lean/docs/379.md` is touched by that commit and by an
  earlier one, `e07100d36b22bcf8bb759f2f1abc7976ba472e47`, 2026-11-24T01:20:59Z, "Add
  VP != VNP manuscript and Lean." (merged by `f570285404`, PR #5). No commit after
  25 Nov touches any of these paths.
- Consequence (scout's reading of the path histories): the files read at `0a7d702`
  are the files of 25 Nov 2026. There is one version of each preprint in the
  repository. The draft's reading at `0a7d702` and mine are of the same files.
- `history.md` of the repository, entry "November 24, 2026": the family 379 adds seven
  manuscripts, among them both papers of this sheet, and says: "The hierarchy and
  circuit lower bound papers subsume the results of *VP and VNP are different*,
  released November 23. The original manuscript remains available unchanged." That
  earlier manuscript is another file (not opened in this run; listed for the owner). No
  correction, revision or withdrawal of either paper is recorded in `history.md`
  (entries of 4 Dec and 12 Dec read in full: none concerns them; the 12 Dec entry
  names the companion as the base of another family, 382).
- All commits of `main` (17): from `adc7f1241b`, "Initial commit" (2026-10-06), to
  `0a7d702ba7` (2026-12-12).

### 1.2 Files read and saved

Source tag of every path below: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`.
Saved under `sources/pdf/openai-math-0a7d702ba7/`, keeping the paths of the repository.
In all 9870 distinct files: 51 outside `lean/OAI/Hierarchy/` and 9819 inside it
(`Strict.lean`, inside it, was also fetched as a raw file, so the raw list below counts
52); the 9871st file of the folder is the manifest (counts of the manifest rechecked in
the second run). Fetched anonymously over https at the full hash: raw files from
`https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/<path>`
(52 files: the two preprint folders complete, `README.md`, `history.md`,
`CONTENTS.md`, `lean/README.md`, `lean/lean-toolchain`, `lean/docs/379.md`,
`lean/OAI/Hierarchy/Strict.lean`, `lean/ComparatorChallenges/ArithmeticHierarchy.lean`
and `.json`), and `lean/OAI/Hierarchy/` (9819 files, 57.5 MB) by a shallow, sparse,
blobless git checkout of that commit over https. Every saved file of the two preprint
folders and of `lean/` was compared with the git blob hash in the tree of the commit:
all match. sha256, blob hash and size of each file:
`sources/pdf/openai-math-0a7d702ba7/MANIFEST-K22-scout.sha256` (written by me; 9870
rows after 3 header lines; `history.md` and `CONTENTS.md` appended last, both checked
against their blobs). Nothing was built or run.

| Path in the repository | Role | sha256 | Read |
| --- | --- | --- | --- |
| `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf` | first preprint, 21 pages; PDF metadata: CreationDate 2026-11-24 21:28:46Z, pdfTeX-1.40.25 | `5fb87fe08aba63af8258ae71d8105b6a26c94dd8fec1fe57a45e68e6303edb99` | full text, every page; statement pages also as page images |
| same folder, `build/*.tex` (13 files: `main`, `style`, `locators`, `intro`, `models`, `cuts`, `move`, `grid`, `tree`, `path`, `clusters`, `coda`, `witness-cuts`) and `references.bib` | its TeX | see manifest | all read in full |
| same folder, `README.md` | folder README | see manifest | full |
| `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf` | companion, 86 pages; CreationDate 2026-11-24 21:31:06Z | `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5` | pp. 1 to 9 only (abstract, Section 1, Section 2 to Lemma 2.2) |
| same folder, `build/*.tex` (24 files) and `references.bib` | its TeX | see manifest | `main.tex`, `intro.tex` in full; `prices.tex` lines 1 to 175 |
| same folder, `README.md` | folder README | see manifest | full |

The sha256 values are in the manifest. The draft read the TeX only and did not open
`paper.pdf` (its section 0); I read both.

### 1.3 Does `paper.pdf` match the TeX?

Yes, as far as compared. The TeX has 13 numbered environments (7 lemmas, 6 theorems;
no definition, proposition or corollary). `paper.pdf` prints the same 13, with the
same names and in the same order, numbered by section: Theorem 1.1, Lemma 2.1,
Theorem 3.1, Lemma 3.2, Theorem 4.1, Lemma 4.2, Theorem 5.1, Lemma 5.2, Theorem 6.1,
Lemma 6.2, Lemma 6.3, Theorem 7.1, Lemma 7.2. I compared every statement of section 3
below on the page image with its TeX: same wording, same formulas. The companion's
labels cited by the first preprint resolve through `build/locators.tex`
(`G:thm:main` = 1.1, `G:sec:spectra` = 2, `G:lem:spectral-closure` = 2.1); the
companion's `paper.pdf` prints Theorem 1.1 on p. 2, Section 2 from p. 7 and Lemma 2.1
on p. 9, with those numbers. The PDF of the first preprint was produced on 24 Nov
2026, 21:28 UTC, by its metadata; the TeX files carry no date of their own. Scout's
remark: I did not rebuild the PDF (forbidden here), so "match" means the comparison
of text and images above, not a byte-level check.

### 1.4 Authorship and production, in the repository's words

- Folder README of the first preprint: "OpenAI · November 24, 2026 edition". Its
  BibTeX: `author = {{OpenAI}}`, `howpublished = {OpenAI Math Release preprint ...}`,
  `year = {2026}`. The same for the companion. The PDF title page: "OpenAI",
  "November 24, 2026".
- Root README: the repository "contains mathematical manuscripts and supporting proof
  artifacts produced by an unnamed internal OpenAI model"; "This collection includes
  results at different stages of verification. Not all have accompanying Lean
  formalizations"; "Some of the unformalized results could have issues"; "these
  manuscripts are best understood as a form of raw research data, rather than polished
  academic papers. We defer to the math community completely on matters of credit,
  precedence, and concurrent work." Under "How the results were produced": the
  results "were obtained with the same procedure using an unreleased internal OpenAI
  model"; the compute per result is stated in terms of a product of an AI system,
  named in the source. Under "Versions and citations": "Corrections and revisions will
  be recorded as new versions, with previously released versions remaining
  accessible."
- Commit authors of `92b516ef8e` and `e07100d36b`: the account name "Dan Roberts";
  merges by the accounts "James R Lee" and "dr-openai" (GitHub metadata; scout's
  remark: these are committers, not authors named by the papers).
- No human author of either paper is named in the files read (root README, both folder
  READMEs with their BibTeX, both title pages).

## 2. Registry search for identifiers

No DOI and no arXiv identifier found for either paper, after a search on 13 Dec 2026
under:

- arXiv API (`export.arxiv.org/api/query`): `ti:"Paths trees and grids separate
  Valiant's hierarchy"` (0); `ti:"Paths, trees and grids"`; `ti:"separate Valiant"`;
  `ti:"Euclidean geometry in the asymptotic spectrum of tensors"`;
  `ti:"Euclidean geometry" AND ti:"asymptotic spectrum"`; `abs:"state sum" AND
  abs:VNP` (0); `abs:"degree-component border"` (1 hit, another paper, see
  section 6); `ti:"VP and VNP are different"` (0). The first run of four of these
  returned an error page (rate limit); their rerun is reported in section 2.1.
- Crossref (`api.crossref.org/works`, `query.bibliographic`): both full titles; "OpenAI
  Paths trees grids Valiant hierarchy 2026". No record with either title among the top
  five; the top hits are unrelated works.
- DataCite (`api.datacite.org/dois`): `titles.title:"Paths, trees and grids separate
  Valiant's hierarchy"` (0); `titles.title:"Euclidean geometry in the asymptotic
  spectrum of tensors"` (2 hits: a third party's deposit about the companion, not the
  companion itself; section 6); `"separate Valiant's hierarchy"` (2 hits: a third
  party's deposit about the first preprint; section 6); `"asymptotic spectrum of
  tensors" AND creators.name:OpenAI` (0).
- The repository itself: `CONTENTS.md` (family 379), both folder READMEs and both
  `references.bib` give no DOI or arXiv number for either paper. The folder READMEs
  cite each paper as "OpenAI Math Release preprint" with a key
  `OAI:<folder name>` and a link to `blob/main/.../paper.pdf`.

Because no DOI and no arXiv identifier was found after the searches above, the papers
and files are cited by the `github` tag of rule 5 of `CLAUDE.md` (in force since
13 Dec 2026), with the path of the file:

- First preprint: OpenAI, "Paths, trees and grids separate Valiant's hierarchy",
  November 24, 2026 edition;
  `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path
  `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`
  (TeX: same folder, `build/`).
- Companion: OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors",
  November 24, 2026 edition;
  `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path
  `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf`.
- Lean files: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, paths
  `lean/ComparatorChallenges/ArithmeticHierarchy.lean` (and `.json`),
  `lean/OAI/Hierarchy/<file>`, `lean/docs/379.md`, `lean/lean-toolchain`.

The files at that commit are unchanged since
`92b516ef8e2abf66c3db7aa31438d3010bc7956f` of 2026-11-25 (section 1.1). Below, "the tag"
means `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, written out in full
at the head of each section that uses it.

### 2.1 Rerun of the arXiv queries

Rerun with 6 s between calls: `ti:"Paths, trees and grids"` (0); `ti:"separate
Valiant"` (0); `ti:"Euclidean geometry in the asymptotic spectrum of tensors"` (0);
`ti:"Euclidean geometry" AND ti:"asymptotic spectrum"` (0); `abs:"Euclidean price"`
(0); `abs:"openai/math"` (3 hits, all of October 2026, none about either paper; titles
not relevant here); `abs:"Valiant's hierarchy" AND abs:"state sum"` (0);
`all:"Paths, trees and grids separate"` (error page, "Rate exceeded"; not rerun).

## 3. The statements of the first preprint

Version read: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path
`preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`,
and its TeX in `build/` (= the files of 25 Nov 2026), in full. Unrefereed preprint, by its repository "raw research data". "Proof" below means
the paper prints an argument; I did not check any. Page numbers are those printed in
`paper.pdf`.

**Conventions of the source (Section 2, pp. 4 to 5, and Section 3, p. 5).** All
polynomials are "formal and commutative" over a field $F$. A circuit uses binary
addition, subtraction and multiplication gates; its size $s$ "counts the operation
gates". A formula is "a circuit with a tree of gate occurrences" (so its size also
counts operation gates; scout's reading). "We allow an arbitrary affine form in the
input variables at each leaf, free of charge." An ABP sums products of affine edge
labels along source to sink paths in a directed acyclic graph; its size counts
vertices and edges. No bound on the degree of intermediate computations. Logarithms
have base two. $\mathsf{VNP}_F$: $f_n(X)=\sum_{b\in\{0,1\}^{p(n)}}g_n(b,X)$ with $p$
polynomially bounded and $(g_n)\in\mathsf{VP}_F$ (p. 5). Section 1 (p. 1): "In all
four classes the number of variables and the output degree are polynomially bounded
in the family index"; $\mathsf{VF}_F$, $\mathsf{VBP}_F$ are "the polynomial-size
formula and branching-program classes". On its input conventions the source says (p. 4,
seen on the page image): "These input conventions preserve the polynomial-size classes
for families of polynomially bounded arity." For the non-strict inclusions it argues
(pp. 4 to 5): "Series and parallel composition turn a formula into a branching program
of linear size"; "A circuit can evaluate a branching program in topological order,
summing at each vertex the value at each predecessor times the connecting edge label";
with the form of $\mathsf{VNP}_F$ above, "Taking $p(n)=0$ gives the last inclusion in
Theorem 1.1". Beyond these sentences the paper gives no definition of the four classes:
reductions, uniformity and whether the classes are taken up to projections are not
stated in the source.
*Degree-component border size* (p. 5): for a homogeneous target of degree $D$ and
$K=\overline F$, size at most $s$ if its coefficient vector lies in the Zariski closure,
over $K$, of the degree-$D$ components of outputs of computations of size at most $s$
"in the specified model". *Slots* (p. 5): the variables of the table at a vertex $v$;
$A(f)$ is the array of coefficients of the monomials with exactly one variable from
each slot. $d=|V(G)|$, $e=|E(G)|$, $w=\log q$. $Z_{G,q}$ is Equation (1.1), p. 2: for
a finite loopless multigraph $G=(V,E)$, $Z_{G,q}(X)=\sum_{a\in[q]^E}\prod_{v\in V}X_{v,a|_{E(v)}}$.

| # | Number and name (PDF); label, file | Page | Statement, in my words, with the source's hypotheses in its order | Proof in the source |
| --- | --- | --- | --- | --- |
| S1 | Theorem 1.1 (Three separations); `thm:main`, `intro.tex` | 2 | Over every field $F$: $\mathsf{VF}_F\subsetneq\mathsf{VBP}_F\subsetneq\mathsf{VP}_F\subsetneq\mathsf{VNP}_F$. With $n$ states per edge, three graph families witness the strict inclusions; the lower bounds hold in degree-component border complexity, "with absolute constants for all sufficiently large $n$". Table: $n\times n$ square grid, upper class $\mathsf{VNP}_F$, circuit size $n^{\Omega((\log n)^{1/12})}$; complete binary tree with $\lfloor\log_2(2n)\rfloor$ levels, upper class $\mathsf{VP}_F$, ABP size $n^{\Omega(\sqrt{\log\log n})}$; path on $n$ vertices, upper class $\mathsf{VBP}_F$, formula size $n^{\Omega(\log\log n)}$. Also: the determinant of an $n\times n$ matrix of independent variables has degree-component border formula size at least $n^{\Omega(\log\log n)}$. Rule 4 data: families $Z_{G_n,n}$ for the three graphs, and $\det_n$; models: circuits, ABPs, formulas of Section 2 (affine leaves free; size = operation gates, for ABPs vertices plus edges); field: every field $F$, closure over $\overline F$; border (degree-component); depth unbounded; uniformity not stated in the source; the constants in $\Omega$ are not given. | Proof assembled in Sections 4 to 6 from S5, S7, S9 and projections (pp. 9 to 10, 11, 16); upper bounds pp. 10, 10, 12 |
| S2 | Lemma 2.1 (Projection); `lem:projection`, `models.tex` | 5 | Let $f$ be homogeneous of degree $D$; suppose substituting affine forms for its variables gives a homogeneous polynomial $g$. If $f$ has degree-component border size at most $s$, then in the same model $g$ has degree-component border size at most $O((s+1)(D+1)^2)$ for circuits and $O((s+1)^2)$ for formulas or ABPs. Field: $K=\overline F$ (the proof uses that $K$ is infinite). Constants in $O$ not stated. | Proof (p. 5): component extraction by convolution (circuits); interpolation in $t$ at $s+2$ values (formulas, ABPs) |
| S3 | Theorem 3.1 (Euclidean pricing); `thm:width`, `cuts.tex` | 6 | Quoted as "consequences of the Euclidean price theorem [23, Theorem 1.1, Section 2 and Lemma 2.1]", [23] the companion. Fix a Euclidean space of any finite dimension. Assign every index of a finite tensor over $K$ to a site, grouping all indices at one site into a single factor. There is one compatible system of prices $H(T)$ for all such placements. Adjoining an unused site leaves the price unchanged. The price is real for $T\ne0$, and $H(0)=-\infty$. (1) Tensor products add prices; one linear map applied to the entire factor at each site cannot increase the price. (2) Sharing a common $q$-valued label among a finite nonempty set $S$ of sites costs $\delta(S)\log q$, $\delta(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle$, $g$ a standard Gaussian vector ("the Gaussian mean width of the convex hull, normalized to give a segment its length"); $\delta(\{x,y\})$ is the distance of $x$ and $y$. (3) For tensors in the same format placed at the same sites $S$: $H(T_1+\dots+T_L)\le\max_iH(T_i)+\delta(S)\log L$ (eq. (3.1)). (4) In each fixed format and placement the sublevels $\{T:H(T)\le a\}$ are Zariski closed. $K=\overline F$ in this section. | Reference to the companion; no proof here. Comparison: section 4 below |
| S3a | (unnumbered) eq. (3.2) | 6 | For every finite nonempty $S$ in the unit ball, $\delta(S)=O(\sqrt{\log(2\lvert S\rvert )})$. | Two-line proof (union bound, tail integration) |
| S3b | (unnumbered) terminals; eqs. (3.3), (3.4) | 7 | Each edge has its own axis in $\mathbb R^e$; its two endpoint indices sit at the opposite unit vectors (signs arbitrary): $2e$ terminals. "The target price at the terminals is $H(A(Z_{G,q}))=2ew$". $a_v$ = sum of the terminal vectors of slot $v$, $a_C=\sum_{v\in C}a_v$: $\lVert a_C\rVert ^2=\lvert \partial C\rvert $ (3.3). Moving the slots of $C$ from $0$ to $z$ changes the total distance to their terminals by at most $-\langle z,a_C\rangle+\tfrac12\lVert z\rVert ^2\sum_{v\in C}\deg(v)$ (3.4). | Short argument |
| S4 | Lemma 3.2 (One cut per summand); `lem:single`, `cuts.tex` | 7 | Let $G$ have $d$ vertices and $e$ edges, $2\le d\le w^{1/3}$, $1\le e\le2d$, $w=\log q$. Fix $1\le b\le e$. Suppose $A(Z_{G,q})$ lies in the Zariski closure of sums of at most $2^d$ tensors such that for each summand there is a bipartition of slots $C\mid V(G)\setminus C$ with $\lvert \partial C\rvert \ge b$ across which that summand has matrix rank at most $R$. Then for all sufficiently large $w$: $\log R\ge\tfrac12w\sqrt b$. The statement does not say whether the threshold for $w$ depends on $G,b$; the proof (p. 8) says "for all sufficiently large $w$, uniformly in the given ranges". | Proof (pp. 7 to 8), via S3, S3a, S3b |
| S5 | Theorem 4.1 (Grid circuit lower bound); `thm:grid`, `grid.tex` | 8 | Let $G$ be the $r\times r$ square grid, $r\ge2$ and $r^2\le(\log q)^{1/3}$. Over every field, $Z_{G,q}$ has degree-component border circuit size at least $q^{\Omega(\sqrt r)}$ for all sufficiently large $q$. The proof ends "This proves the bound uniformly in $r$" (p. 9). Model: circuits of Section 2; border over $\overline F$. | Proof (p. 9), via S4, S6 |
| S5a | (unnumbered) transfer and membership | 9 to 10 | $q=n$, subgrid $r=\lfloor(\log n)^{1/6}\rfloor$, projection (S2) with degree $n^2$: border circuit size of $Z_{G_n,n}$ is $n^{\Omega((\log n)^{1/12})}$. $(Z_{G_n,n})_n\in\mathsf{VNP}_F$ over any field, by Boolean blocks of $\lceil\log n\rceil$ variables per edge and indicator products. | Sketch-length arguments |
| S6 | Lemma 4.2 (Balanced slot sets); `lem:balanced`, `grid.tex` | 8 | Suppose the variables are grouped into a set $V$ of $d\ge2$ slots, and a commutative arithmetic circuit of size $s$ computes $f$. Then $A(f)=\sum_{U\subseteq V,\ d/3<\lvert U\rvert\le2d/3}T_U$ with $\operatorname{rank}_{U\mid V\setminus U}(T_U)\le C(s+1)(d+1)^2$, $C$ absolute; at most $2^d$ terms. For a homogeneous target of degree $d$ and degree-component border circuit size at most $s$, the slot tensor lies in the Zariski closure of the set of such sums. | Proof (pp. 8 to 9): homogenize; peel $[f]_d=\sum_vQ_vP_v$ with $d/3<\deg P_v\le2d/3$ |
| S7 | Theorem 5.1 (Branching-program lower bound for binary trees); `thm:b`, `tree.tex` | 10 | $B_{q,h}=Z_{T_h,q}$, $T_h$ the complete binary tree with $h$ levels, $d=2^h-1$. Over every field, for all sufficiently large $q$ and $h$ such that $2^h-1\le(\log q)^{1/3}$, the degree-component border ABP size of $B_{q,h}$ is at least $q^{\Omega(\sqrt h)}$. | Proof (p. 11), via S4, S8 and the edge-isoperimetric bound of Bharadwaj and Chandran [1, Thm 1 and Cor 1], with a counting argument printed |
| S7a | (unnumbered) upper bound, transfer, determinant | 10, 11 | A circuit of size $O(dq^3)$ computes $B_{q,h}$; $(B_{n,\lfloor\log(2n)\rfloor})_n\in\mathsf{VP}_F$ (p. 10). With $q=n$, $h_0=\lfloor(\log\log n)/3\rfloor$ and S2: $s\ge n^{\Omega(\sqrt{\log\log n})}$ for the taller tree (p. 11). The same bound for the order of a matrix of affine forms representing this family by its determinant, in the border sense (p. 11). | Short arguments |
| S8 | Lemma 5.2 (Prefixes of prescribed size); `lem:prefix`, `tree.tex` | 10 | Fix $1\le k<d$. If an ABP of size at most $s$ computes $f$ on $d$ variable slots $V$, then $A(f)=\sum_{U\subset V,\ \lvert U\rvert=k}T_U$ with $\operatorname{rank}_{U\mid V\setminus U}T_U\le s$ (rank of the matrix grouping the slots of the two sides). | Proof (pp. 10 to 11) |
| S9 | Theorem 6.1 (Short trees); `thm:full-flat-graph`, `path.tex` | 12 | Let $G$ be any tree on $d$ vertices, $w=\log q$. For $2\le d\le w^{1/3}$ and all sufficiently large $q$, the degree-component border formula size of $Z_{G,q}$ is at least $q^{c\log d}$ over every field. Moreover, if $Z_{G,q}$ lies in the Zariski closure of the degree-$d$ components of outputs of depth-$h$ binary arithmetic circuits over the algebraic closure, then $h\ge c'w\log d$. $c,c'>0$ absolute. | Proof (pp. 14 to 15, `path.tex` lines 184 to 246), via S10, S11 (Lemmas 6.2, 6.3), eqs (3.1), (3.2), (3.4), and balancing of formulas [Brent] with a division-free variant printed |
| S9a | (unnumbered) range, path, determinant | 15 to 16 | "The estimate extends to $2\le d\le(\log q)^B$ for any fixed $B>1/3$, with lower bound $q^{\Omega_B(\log d)}$ on every tree in this range." With $q=n$ and projection to the first $\lfloor(\log n)^{1/3}\rfloor$ vertices: path, border formula size $n^{\Omega(\log\log n)}$. Determinant of order $n$: $q=\lfloor\sqrt n\rfloor$, $d=\lfloor(\log q)^{1/3}\rfloor$; the path polynomial is a signed minor of $I-A$ of order $(d-1)q+1\le n$; same lower bound. Upper bound: bisection gives formulas of size $q^{O(\log d)}$ (p. 12). | Sketch-length arguments |
| S10 | Lemma 6.2 (Coefficient extraction at the product gates); `lem:formula-splits`, `path.tex` | 12 | For a binary formula of depth $h$ with output $f$, $A(f)$ is an ordinary sum of at most $4^dd!(h+1)^{d-1}$ tensors. Each summand is a local linear image, one map at each slot, of $\bigotimes_{s\text{ internal}}\Delta_{B_s}(2^{\ell_s})$ for some ordered full binary tree on the slots and nonnegative integers $\ell_s$ with $\sum_{s:\,v\in B_s}\ell_s\le h$ at every leaf $v$. Here $\Delta_B(2^\ell)$ supplies one $\ell$-bit label to every slot of $B$ ($\ell=0$: all local units), and $B_s$ is the set of leaves below $s$. | Proof (pp. 12 to 13) |
| S11 | Lemma 6.3 (Placement of the leaves); `lem:formula-placement`, `path.tex` | 13 | For any ordered full binary tree $\tau$ on the $d$ slots of a connected graph $G$ with $d\ge2$, there are vectors $z_v$ in the terminal space with $\lVert z_v\rVert \le1$ such that $\sum_v\langle a_v,z_v\rangle\ge c_0\log d$ and $\delta(\{z_v:v\in B_s\})\le C_0\lvert B_s\rvert/d$ for every node $s$; $\delta$ as in S3; $c_0,C_0>0$ absolute. | Proof (pp. 13 to 14) |
| S12 | Theorem 7.1 (Polynomial-size graph state sums); `thm:graph-classification`, `coda.tex` | 16 | Fix a field and a class $\mathcal G$ of nonempty finite loopless multigraphs. In each model, a single polynomial in $d+q$ bounds the size of $Z_{G,q}$ for every $G\in\mathcal G$ and every integer $q\ge2$ iff the indicated parameters are bounded on $\mathcal G$: formula, $m(G)$ (largest order of a connected component) and $\Delta(G)$ (maximum degree); ABP, $\operatorname{cw}(G)$ (cutwidth); circuit, $\operatorname{tw}(G)$ and $\Delta(G)$. For a sequence $G_n$ with $\lvert V(G_n)\rvert\le n^{O(1)}$, the same criteria, uniformly in $n$, characterize polynomial size for $Z_{G_n,n}$. In both formulations the upper bounds hold for exact computation, and the necessary conditions already hold for degree-component border size. Parallel edges carry their own labels and count separately towards degrees and cuts (p. 16). | Proof (Sections 7.1 to 7.3, pp. 16 to 19); necessity uses excluded-forest [BRST], excluded-grid [RSgrid, ChekuriChuzhoy] theorems by reference |
| S12a | (unnumbered) Section 7.1, "The degree obstruction" | 16 to 17 | At a vertex $v$ of degree $t$, the flattening of the coefficient tensor across (slot $v$ $\mid$ the other slots) has rank $q^t$ over every field. For a size-$s$ computation, with $U$ the span of the linear parts in the variables at $v$ of its affine inputs ($O(s+1)$ inputs in each model), "each product of input forms takes its $v$-linear term from exactly one factor", so the flattening has rank at most $\dim U=O(s+1)$; this holds also on the degree-component closure. Upper bounds (Section 7.2): formulas $O((d+1)q^{\Delta(G)a/2})$; ABPs with at most $dq^{k+\Delta(G)}$ transitions; circuits $O((d+1)q^{\Delta(G)(k+1)})$. | Argument printed |
| S13 | Lemma 7.2 (Projection to a minor); `lem:graph-minor`, `coda.tex` | 18 | Let $H$ be a loopless minor of a finite loopless multigraph $G$, $b=\max\{1,\lfloor\Delta(H)/2\rfloor\}$. If $q^b\le n$, then $Z_{H,q}$ is a projection of $Z_{G,n}$ using only variables, zero and one. | Proof (p. 18) |

Also on p. 5 (unnumbered, "Subgraphs and smaller alphabets"): $Z_{G,q}$ is homogeneous
of degree $|V(G)|$ and set-multilinear in the vertex tables; for $H\subseteq G$ and
$2\le q'\le q$ a substitution of variables, zero and one sends $Z_{G,q}$ to $Z_{H,q'}$.

**Earlier work as the source names it (Section 1, pp. 3 to 4; and pp. 10, 12).**
Monotone formulas for iterated matrix multiplication [Snir 1980]; set-multilinear
formulas [Tavenas, Limaye, Srinivasan 2022]; constant-depth circuits [LstDepth,
Forbes, BDS]; multilinear formulas for determinant and permanent and the separation of
multilinear formulas from circuits, and formula size against tensor rank [Raz];
multilinear formulas against multilinear ABPs [Dvir, Malod, Perifel, Yehudayoff 2012];
Nisan's noncommutative ABP bounds [Nisan 1991]; Hrubeš and Yehudayoff used the edge
boundary of vertex sets of prescribed size in a binary tree "to separate monotone
branching programs from monotone circuits" ([HrubesYehudayoff, Proposition 13], p. 10;
bib entry: ICALP 2016, LIPIcs 55, 89:1 to 89:12); Komarath, Pandey and Rahul
"characterized monotone formula, branching-program and circuit complexity" of graph
homomorphism polynomials "by the treedepth, pathwidth and treewidth of the pattern
graph" (bib entry: ICALP 2022, LIPIcs 229, 83:1 to 83:20); Kalorkoti's
$\Omega(n^3)$ for the determinant (formulas with division); VSBR depth reduction;
Christandl et al. [CLSW, Theorem 26] for $\mathsf{VNP}$-hardness of square-lattice
contractions over $\mathbb C$ with two states per edge (p. 10). The source says of
its own models: "The formulas and circuits of Theorem 1.1 may use arbitrary field
constants and have unbounded depth and nonmultilinear intermediate gates" (p. 4).

## 4. The price theorem in the companion

Companion: OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors",
November 24, 2026 edition; `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`,
path `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf`
(TeX in `build/`); unrefereed; 86 pages. Read:
pp. 1 to 9 (abstract, Section 1, Section 2 to the start of Section 2.4), as text and
page images. Its proofs (Parts I to III) were not opened.

**Companion, Theorem 1.1 (Euclidean prices), `thm:main`, `intro.tex`, p. 2.** Let $k$
be any field and $K$ any real Hilbert space. There is a compatible assignment
$H(T;x)$ to every tensor over $k$ and every placement $x=(x_1,\dots,x_r)$ of its indices
in $K$ with: (1) a binary wire between $u$ and $v$ costs $\|u-v\|$; more generally
$H(\Delta_S(q))=W(S)\log_2q$ for every nonempty finite $S\subset K$ and every integer
$q\ge1$; (2) for each finite $S\subset K$ of positive diameter there is a spectral point
$F_S$ with $H(T;x)=W(S)\log_2F_S(T)$ for every tensor placed in $S$ (indices grouped at
each site; a one-dimensional factor adjoined at each unused site); compatibility means
that enlarging $S$ leaves $H(T;x)$ unchanged; (3) for each nonzero $T$ the price depends
on $x$ only through the labelled distances $\|x_i-x_j\|$, and $H(T;tx)=tH(T;x)$ for
$t\ge0$. Here $\Delta_S(q)=\sum_{j=1}^q\bigotimes_{s\in S}e_j$ and
$W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle$, $g$ a standard Gaussian
vector in the finite-dimensional span of $S$ (p. 1). Proof: Parts I to III of the
companion (not read).

**Companion, Section 2 (pp. 7 to 9).** A spectral point on a finite set $J$ of at least
two parties assigns a nonnegative real to each tensor, preserves $0$ and $1$, is
monotone under restriction (local linear maps, one per party), multiplicative under
$\otimes$ and additive under $\oplus$; $H=\log_2F$ is the price; "Tensor products then
add prices, and local maps can only decrease them" (p. 7). $\delta(S)=H(\Delta_S(2))$
(p. 7). In a spectral space "Inserting trivial slots leaves prices unchanged" and "We
set $H(0)=-\infty$" (p. 8). *Ordinary sums* (p. 9): if constructions produce tensors
$T_i$ "with the same output spaces on a finite set $S$ of positive diameter", their
auxiliary sites possibly different, then
$H(\sum_iT_i)\le\delta(S)\log_2\sum_i2^{H(T_i)/\delta(S)}\le\max_iH(T_i)+\delta(S)\log_2\#\{i\}$
(eq. (2.3)); "At a single output site every nonzero sum has price zero. These bounds
also apply when terms cancel."

**Companion, Lemma 2.1 (Closure at a fixed placement), `lem:spectral-closure`,
`prices.tex`, p. 9.** In a fixed finite tensor format, if $H(U;x)\le B$ for all nonzero
$U$ in a set $\mathcal A$, the same bound holds at every nonzero point of its Zariski
closure. "For geometric closure one takes the tensors and spectral point over an
algebraically closed field [11, Corollary 2.4]", [11] = Christandl, Hoeberechts,
Nieuwboer, Vrana, Zuiddam, "Asymptotic tensor rank is characterized by polynomials",
STOC 2025, arXiv:2411.15789 (bib entry of the companion; not resolved in this run).
Proof printed (p. 9).

**Differences between the quotation (first preprint, Theorem 3.1, p. 6) and the
companion (listed, not judged).**

1. Space: quotation, "a Euclidean space of any finite dimension"; companion, "any real
   Hilbert space" $K$.
2. Field: quotation, tensors over $K=\overline F$ (the first preprint uses the letter
   $K$ for the algebraic closure); companion, tensors over any field $k$, with the
   remark of Lemma 2.1 that geometric closure takes tensors and spectral point over an
   algebraically closed field.
3. Item (1) of the quotation (tensor products add; a local map per site does not
   increase): Theorem 1.1 of the companion does not list it. The companion states it on
   p. 7 for a spectral point: "Tensor products then add prices, and local maps can only
   decrease them". Scout's reading, not said by the companion in these words: it reaches
   the prices $H(T;x)$ of Theorem 1.1 through item (2) of that theorem, which is stated
   for sets $S$ of positive diameter.
4. Item (2): quotation, $\delta(S)\log q$ with $\delta$ the normalized Gaussian mean
   width, $S$ finite nonempty; companion Theorem 1.1 (1), $W(S)\log_2q$, $q\ge1$, same
   formula for $W$, $g$ Gaussian in the span of $S$. The companion's Section 2 writes
   $\delta(S)=H(\Delta_S(2))$ (p. 7). Scout's reading, not said by the companion in these
   words: with $q=2$, Theorem 1.1 (1) gives $\delta(S)=W(S)$.
5. Item (3): quotation, "tensors in the same format placed at the same sites $S$",
   bound $\max_iH(T_i)+\delta(S)\log L$; companion (2.3), "the same output spaces on a
   finite set $S$ of positive diameter", auxiliary sites may differ, with the sharper
   middle term $\delta(S)\log_2\sum_i2^{H(T_i)/\delta(S)}$. The first preprint adds
   after its theorem (p. 6): "We can choose the auxiliary sites for this construction
   separately for each summand. Only the common output sites enter the sum penalty".
   The companion's (2.3) is in the running text of Section 2, not in a numbered
   statement.
6. Item (4): quotation, the sublevels $\{T:H(T)\le a\}$ "are Zariski closed" in each
   fixed format and placement; companion Lemma 2.1, the bound holds "at every nonzero
   point" of the Zariski closure of a set of nonzero tensors with the bound. (With
   $H(0)=-\infty$ the zero tensor lies in every sublevel; scout's remark.)
7. Preamble: "Adjoining an unused site leaves the price unchanged". The companion has
   Theorem 1.1 (2), last sentence (a one-dimensional factor adjoined at each unused
   site), and "Inserting trivial slots leaves prices unchanged" (p. 8); that these say
   the same is the scout's reading. "The price is real for $T\ne0$, and $H(0)=-\infty$":
   the companion states "We set $H(0)=-\infty$" (p. 8) and calls $H(T)=\log_2F(T)$ "the
   price of a nonzero tensor" (p. 7). A sentence that the price of a nonzero tensor is
   real was not found on pp. 7 to 9 (text layer). Scout's reading: it follows from p. 7,
   where a spectral point takes nonnegative real values and "A nonzero tensor $T$ of rank
   $R(T)$ satisfies $1\le T\le R(T)$" (text layer; symbols not checked on an image).
8. Not quoted by the first preprint: Theorem 1.1 (3) (dependence on distances only;
   positive homogeneity in the placement).
9. Citation form: the first preprint cites "[23, Theorem 1.1, Section 2 and
   Lemma 2.1]"; its [23] is the companion by title and repository link, without a
   commit or version.

## 5. The Lean side

Everything here is read as text. Nothing was built, run or checked. "Exists as text"
is the strongest claim made. Files: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`,
paths under `lean/`. Toolchain file (path `lean/lean-toolchain`): `leanprover/lean4:v4.34.1`.

### 5.1 The four classes in `lean/ComparatorChallenges/ArithmeticHierarchy.lean`

File: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path
`lean/ComparatorChallenges/ArithmeticHierarchy.lean`. It has 216 lines and imports
`Mathlib` only. It ends with (lines 209 to 212)

```
theorem strict_inclusions (F : Type*) [Field F] :
    VF F ⊂ VBP F ∧ VBP F ⊂ VP F ∧ VP F ⊂ VNP F := by
  sorry
```

in namespace `OAI.Hierarchy.Valiant`. The solution module
(`github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path `lean/OAI/Hierarchy/Strict.lean`)
states the same theorem (its lines 9 to 12). Its text closes the statement with the terms
`separations_of_prime_flats prime_flats F` for the first two inclusions and
`vp_ssubset_vnp F` for the third. Nothing was built: whether this text compiles, and
what it proves, is not checked here.

**Standard definitions used for the comparison.** Meena Mahajan, "Algebraic
Complexity Classes", arXiv:1307.3863v2 (resolved at the arXiv API: title, author,
2013 match; v1 of 15 Jul 2013, v2 of 9 Dec 2013, comment "Corrected some typos, added
some references"). Read: Section 2, pp. 2 to 5 (VF, VP, VNP), p. 6 (projections) and
p. 11 (ABPs, VBP). Second run: pp. 2, 3, 5, 11 again on page images, with the standing
conditions that the survey states once (p. 2: number of variables; p. 3: degree) and
uses throughout; pp. 1 to 12 in the text layer. Saved as `sources/pdf/Mahajan-2013-algebraic-complexity-classes-arXiv1307.3863v2.pdf`.
It is a survey chapter; I take its definitions as "standard" for this sheet only.

| Term | Lean challenge file (line) | Mahajan (page) | First preprint, unrefereed (page) |
| --- | --- | --- | --- |
| Field | any `F` with `[Field F]` (210) | "Let $\mathbb F$ be any field" (2) | "Over every field $F$" (2) |
| Family | `PolynomialFamily F`: a type of variables `varsAt n` (finite) and a polynomial `polynomials n : MvPolynomial (varsAt n) F` for every `n : ℕ`, from $n=0$ (181 to 184) | $(f_n)_{n\ge1}$, $f_n\in\mathbb F[x_1,\dots,x_{s(n)}]$ (2) | "families"; index $n$; no formal definition |
| Polynomially bounded | `PolynomiallyBounded f := ∃ A d N, ∀ n ≥ N, f n ≤ A * n ^ d`, a bound from some $N$ on (22, 49 to 50) | "$\exists c,\forall n,\ s(n)\le c+n^c$" (2) | not stated in the source |
| Number of variables | bounded in all four classes (`PFamily`, 30 to 32, 61 to 63) | a standing condition, set before the first class is defined: "we will henceforth demand that $s$ is a polynomially bounded function" (2) | bounded in all four classes (1) |
| Degree | total degree bounded in all four classes (`PFamily`, 30 to 32, 61 to 63; used in `IsVP`, `IsVNP`, `IsVF`, `IsVBP`, 36, 40, 165, 170) | a standing condition: "Henceforth, to qualify for the label tractable, a family $(f_n)$ must have polynomially bounded degree" (3). Stated after the definition of VF (2) and before those of VP (3 to 4), VNP (5) and VBP (11). Repeated in the definition of VP (3: "the sequence degree$(f_n)$ is polynomially bounded"), in that of VNP (5: "$s(n)$ and $d(n)$ are polynomially-bounded, as always"), and for VQF, VQP (4 to 5: "the requirement that the degree and number of variables are polynomially bounded"). For VF: "a formula of size $t$ cannot compute a polynomial of degree more than $t+1$" (3). The definition of VBP (11) repeats no condition | output degree bounded in all four classes (1) |
| Equality | `(f n).polynomial = p n` in `MvPolynomial`, for every $n$ (166, 171; `Computes` 13 to 19) | "computes $f_n$" (2, 4) | "All polynomials are formal and commutative" (4) |
| Formula: leaves | `Expression.constant` or `Expression.input` (a scalar or a variable) (69 to 74) | "labeled from the set $\mathbb F\cup X$" (2) | "an arbitrary affine form in the input variables at each leaf, free of charge"; "These input conventions preserve the polynomial-size classes for families of polynomially bounded arity" (4) |
| Formula: gates | `add`, `sub`, `mul`, binary (72 to 74) | $+$ or $\times$, binary (2) | binary addition, subtraction, multiplication (4) |
| Formula: size | `cost`: number of `add`, `sub`, `mul` nodes; leaves cost 0 (80 to 85); VF asks `cost` polynomially bounded (166) | "the number of non-leaf nodes" (2) | counts operation gates (4) |
| ABP: graph | rows in topological order; row 0 is the source with value 1; each later row lists edges from earlier rows; a designated sink; "A row with no incoming edges has value zero" (131 to 159) | DAG, designated source $s$ and sink $t$; value at $v$ = sum over $s$ to $v$ paths of products of labels (11) | DAG, sum over source to sink paths of products of edge labels (4) |
| ABP: labels | `Affine`: a constant plus $\sum_i c_iX_i$ (119 to 127) | "labeled from $\mathbb F\cup X$"; "In some parts of the literature, edge labels are allowed to be linear forms in $X$" (11) | affine edge labels (4) |
| ABP: size | `vertices + edgeCount` (156) | not stated on p. 11 ("polynomial-size ABPs") | vertices and edges (4) |
| Circuit | `Computes s p`: `s` gates, each `a + b`, `a - b` or `a * b` of values available before it; variables and scalars free; the output is any available value (11 to 19) | DAG, sources labeled from $\mathbb F\cup X$, gates of indegree 2 labeled $+$ or $\times$; size = number of non-source nodes (3) | binary $+,-,\times$; size counts operation gates (4); affine inputs free ("The circuit lower bound allows arbitrary constants, affine inputs", 2; "the $O(s+1)$ affine inputs used by the original circuit", 9) |
| VP | `PFamily p ∧ ∃ s` polynomially bounded with `Computes (s n) (p n)` for all $n$ (35 to 36) | degree polynomially bounded and circuits of size at most $t(n)$, $t$ polynomially bounded (3 to 4) | polynomial-size circuits (1, 4) |
| VNP | `PFamily p`, finite witness types `W n` of polynomially bounded size, `g` in `IsVP` on variables `σ n ⊕ W n`, and `p n = ∑ y : W n → Bool` of `g n` with each witness variable replaced by the constant $1$ or $0$ (39 to 43) | $f_n(\bar x)=\sum_{y\in\{0,1\}^{m(n)}}g_n(\bar x,\bar y)$, $m$ polynomially bounded, $(g_n)\in$ VP; Valiant's first form used VF, his later form VP (5) | $f_n=\sum_{b\in\{0,1\}^{p(n)}}g_n(b,X)$, $p$ polynomially bounded, $(g_n)\in\mathsf{VP}_F$ (5) |
| Reductions | none in the class definitions | p-projections defined apart from the classes (6) | projections used in proofs, not in the class definitions |
| Exact or border | exact (`=` in `MvPolynomial`) | "computes $f_n$" (2 to 5, 11); no border notion in the definitions on the pages read (scout's reading) | classes exact; lower bounds in degree-component border (2, 5) |
| Strict inclusion | `⊂` on `Set (PolynomialFamily F)` | not defined on the pages read | $\subsetneq$ (2) |
| Duplicates in the file | `PolynomiallyBounded`, `Family`, `PFamily` are defined twice, in `Computability.VPVNP.Valiant.Project` (lines 21 to 32; used by `IsVP`, `IsVNP`) and in `Computability.VPVNP` (lines 49 to 63; used by `IsVF`, `IsVBP`). The bodies agree. The binders and docstrings differ: `Family` takes `[Field F]` in the first (25) and `[CommSemiring F]` in the second (56); the docstrings of the three names differ between the copies (21, 24, 29 against none, 54 to 55, 59 to 60) | | |

Differences in the wording of the definitions, each seen on both sides (lines of the Lean
file as text; pages of the survey on page images; pages of the first preprint,
unrefereed: pp. 1, 4 on page images in the second run; pp. 2, 5, 9 in the text layer
and the TeX). Listed, not judged; whether a difference changes a class is not
determined here.

1. Formula leaves: scalars or variables in Lean (69 to 74) and in Mahajan (2); affine
   forms in the preprint (4).
2. Circuit inputs: variables and scalars free in Lean (`Computes`, 11 to 19) and in
   Mahajan (sources "labeled from the set $\mathbb F\cup X$", 3); affine forms free in the
   preprint ("We allow an arbitrary affine form in the input variables at each leaf, free
   of charge", 4, for formulas; p. 2: "The circuit lower bound allows arbitrary constants,
   affine inputs"; p. 9: "each of the $O(s+1)$ affine inputs used by the original
   circuit").
3. ABP edge labels: scalars or variables in Mahajan (11, with the remark that "In some
   parts of the literature, edge labels are allowed to be linear forms in $X$"); affine
   in Lean (119 to 127) and in the preprint (4).
4. "Polynomially bounded": in Lean a bound $A\,n^d$ for all $n\ge N$ (22, 49 to 50); in
   Mahajan $s(n)\le c+n^c$ for all $n$ (2).
5. Index set: Lean families are indexed by all `n : ℕ`, from $0$ (181 to 184); Mahajan's by
   $n\ge1$ (2).
6. Subtraction gates: in Lean (72 to 74; 19) and in the preprint (4); not in Mahajan's
   formula (2) or circuit (3) definitions, which have $+$ and $\times$.
7. Degree bound in the definition of VF: Lean's `IsVF` requires `PFamily`, a
   polynomially bounded total degree (165; 61 to 63); the survey's definition of VF
   (p. 2, page image) precedes its standing condition on the degree (p. 3) and states
   none. On p. 3 the survey says why: "Why didn't we face this problem when considering
   VF? Simply because a formula of size $t$ cannot compute a polynomial of degree more
   than $t+1$."

Not listed as differences:
- The degree bound in VP, VNP and VBP. Lean writes it into each class definition; the
  survey states it once as a standing condition (p. 3) and repeats it for VP and VNP
  (pp. 3, 5). Scout's reading: the standing condition of p. 3 ("Henceforth") covers VBP
  (p. 11) as well; the survey does not repeat it there.
- The number of variables: a standing condition in the survey (p. 2), before VF; in Lean
  in each class.
- The ABP size measure: Lean counts vertices plus edges (156), the preprint vertices and
  edges (4); on p. 11 the survey says only "polynomial-size ABPs". No size measure of an
  ABP was found on the pages of the survey read (pp. 2 to 6, 11, 12), so the survey's side
  is not determined.

Scout's remark: `⊂` in Mathlib means "subset and not equal"; I did not open Mathlib.

### 5.2 What the `.json` and `lean/docs/379.md` say

Files: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, paths
`lean/ComparatorChallenges/ArithmeticHierarchy.json` and `lean/docs/379.md`. Both are
the repository's own descriptions (unrefereed), quoted, not checked.

- `ArithmeticHierarchy.json`: `"challenge_module": "ComparatorChallenges.ArithmeticHierarchy"`,
  `"solution_module": "OAI.Hierarchy.Strict"`, `"theorem_names":
  ["OAI.Hierarchy.Valiant.strict_inclusions"]`, `"definition_names": []`,
  `"permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]`,
  `"enable_nanoda": false`.
- `lean/docs/379.md`, section "Valiant's arithmetic hierarchy": "Lean proves the three
  separations using state sums on paths, complete binary trees, and square grids,
  respectively. For the square-grid family, Lean rules out polynomial-size
  degree-component border circuits. The paper's explicit
  $n^{\Omega((\log n)^{1/12})}$ lower bound for the $n\times n$ grid remains
  unformalized. The hierarchy Comparator states the three strict inclusions for the
  exact classes." The same section also describes an explicit VNP-complete family
  whose exact circuit size "exceeds $n^C$ for every fixed $C\ge1$".
- Same file, "Euclidean tensor geometry": "Over every field, Lean constructs prices for
  tensors whose indices lie at sites in Euclidean space of any finite dimension"; on a
  convex Euclidean chart "with jointly convex diagonal prices, Lean proves that a bit
  shared among a nonempty finite set of sites costs the normalized mean width of their
  convex hull"; "The paper's extension to infinite-dimensional real Hilbert spaces
  remains unformalized."
- Not found in the section "Valiant's arithmetic hierarchy" (lines 19 to 32 of the
  94-line file): the binary-tree bound $n^{\Omega(\sqrt{\log\log n})}$, the path bound
  $n^{\Omega(\log\log n)}$, the determinant, the depth bound, the classification
  (Theorem 7.1). Search of the whole file (second run): `\log\log` 2 lines (37, 75),
  `sqrt` 3 lines (43, 47, 53), all in other sections; `determinant`, `depth`,
  `classif`, `7.1` 0; `binary tree` 1 line and `path` 2 lines (29, the sentence quoted
  above, and 39, another section).
- Doc comments in the Lean files name other titles: `Conditional.lean` says the graph
  assumption is "the degree-component border classification in Theorem 6.1 of
  *Low-degree VNP lower bounds*" and the flat hypothesis "the main geometric theorem of
  *Arithmetic formulas, branching programs, and circuits separate over every field*";
  `GraphClassification.lean` speaks of "LD Theorem 6.1". These titles are not the
  titles of the two papers of this sheet; I did not locate them.
- `vp_ssubset_vnp` (`ValiantSeparation.lean`) imports
  `OAI.Computability.VPVNP.ClassSeparation`, outside the fetched directory (not opened).
  Its docstring: "The established VP–VNP separation also separates the bundled classes".

### 5.3 Lean counterparts of the items of N41

Files: `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`, path
`lean/OAI/Hierarchy/<file name>`; every file named in this section lies directly in that
folder. The items of N41 are statements of the first preprint (unrefereed).

**Search record (second run, 14 Dec 2026).** A script of mine, kept outside the
repository (`K-22-scout-2/scripts/leansearch.py` in the scratch folder of the run), reads
every `.lean` file under `lean/OAI/Hierarchy/` as text: 9819 files, 1,021,691 lines.
For each term it counts the lines and the files that contain it, once in the raw text
and once with `--` and `/- -/` comments removed. A term is a fixed, case-sensitive
substring unless marked "word" (a whole word). Peak memory 0.27 GB, 14 s. Counts below
are "lines in files", raw text; "code" gives the count without comments where it
differs. Positive finds of the first run (declaration names) were confirmed by the
audit's declaration search (`checks/audit_K-22_leannames.log`) and are not repeated.

- `sorry`: 0 (raw and code). `axiom` (word): 1 line in 1 file, `FlatPrices.lean`
  line 12, inside a docstring ("axiom of the system recovers the Euclidean distance");
  0 in code.
- `SpectralPlacementPrices`: 89 lines in 46 files; no line of the form
  `structure|class|def|abbrev|inductive SpectralPlacementPrices`; the files import it
  from `OAI.LinearAlgebra.SpectralBooks.SpectralPlacementPrices.*`, outside the fetched
  folder (not opened).
- The search record of the second run, for the terms of each row, is superseded by the
  record of the third run, given in the cells of the table below.

**The rule of this column (third run, 14 Dec 2026; the chair's ruling
`ledger/2026-12-14-K-22-chair-1.md`, item 2).** Each row has one of two verdicts.
*Exists as text*: the declaration, its file and line; the declaration was read as text
(docstring and statement, not its proof) and its statement is set beside the row of the
paper; where the two differ, the difference is listed as a fact, and a reading of mine is
marked as mine. *Not determined*: the terms searched, in every spelling tried, with
their counts, and what would have to be read. The verdicts "not found" and "no
counterpart" are not used: a text search cannot carry them. Where one item of N41 has a
part that a declaration read states and a part that no declaration read states, the item
is split into rows a, b, c. Reading the Lean side at full depth is the follow-up issue
K-22a; it is not done here.

**Third-run record.** Declarations printed with their line numbers by a helper of mine
(`K-22-scout-2/scripts/showdecl.py`, scratch folder), and the spelling variants counted by
`K-22-scout-2/scripts/leansearch3.py` (log `leansearch3.log`, same folder; 9819 files;
peak 0.26 GB, 15 s), both through the memory watch; nothing built or run from the
saved copy. Counts are "lines in files", raw text, case-sensitive substrings unless
marked "word". All files lie in `lean/OAI/Hierarchy/` at the tag above unless another
folder is named.

| N41 item (the paper, unrefereed) | Verdict | Declarations read as text (file, line) and what each states | Differences from the paper's row, as facts |
| --- | --- | --- | --- |
| 1 Models (Section 2, p. 4) | Exists as text | `HasFormula` (`Models.lean` 26): some formula (`Expression`: scalar or variable leaves; binary `add`, `sub`, `mul`) has polynomial `p` and `cost ≤ s`; docstring "At most `s` binary operation gates, with arbitrary scalar or variable leaves". `HasABP` (`Models.lean` 88): some ABP has polynomial `p` and `size ≤ s`; `ABP.size` (82) is vertices plus edges; edge labels `Affine` (30). `HasCircuit` (`CircuitBorderExtension.lean` 16): `circuitSize f ≤ s`, docstring "at most the given number of operation gates". The transfers use `circuitModel` (`GridCircuitTransfer.lean` 14), `formulaModel` (`PathFormulaTransfer.lean` 14), `abpModel` (`FixedGraphABP.lean` 18), each one of these predicates | Formula leaves: scalars or variables in Lean, affine forms in the paper ("an arbitrary affine form in the input variables at each leaf, free of charge", p. 4). ABP: affine labels and size vertices plus edges in both. Circuits: `circuitSize` is defined in `Computability.VPVNP`, outside the fetched folder (not opened), so its gates and free inputs are not seen here. No degree condition in the three predicates as printed; the paper: "We impose no bound on the degree of intermediate computations" |
| 2 Degree-component border size (p. 5) | Exists as text | `degreeModelClosure` (`DegreeBorder.lean` 20): `imageClosure` of the degree-`d` coefficient vectors of `{q \| model s q}`; docstring "Zariski closure of the attainable degree-component vectors at size at most `s`", "exact formal outputs over `K`". `DegreeBorderAtMost` (`DegreeBorder.lean` 26): the degree-`d` coefficient vector of `f`, mapped to `AlgebraicClosure F`, lies in that set. `GraphBorderAtMost` (`FixedWitnessTransfer.lean` 22): `DegreeBorderAtMost` of the contraction of `G` at `n` states, in degree $\lvert V(G)\rvert$ | The Lean definition does not ask the target to be homogeneous; the paper: "Fix a homogeneous target of degree $D$". `imageClosure` and `coeffVector` are defined in `Computability.BorderVNP`, outside the folder (not opened): that the closure is the Zariski closure is the docstring's word. Closure over the algebraic closure in both |
| 3 Projection lemma, Lemma 2.1 (p. 5): $O((s+1)(D+1)^2)$ for circuits, $O((s+1)^2)$ for formulas and ABPs, for degree-component border size | Exists as text | `ComponentSimulation` (`HereditaryWitnesses.lean` 15 to 21): a cost `cost D s`, polynomially bounded when `D` and `s` are, with `project`: if `model σ s g` then `model τ (cost D s) (φ.hom (homogeneousComponent D g))` for `φ : Projection K σ τ`; docstring "Polynomial overhead for specializing a homogeneous polynomial in a bounded model, with the simulation checked on all exact outputs in the closure field". Instances: `circuitComponentSimulation` (`GridCircuitTransfer.lean` 16), `cost d s := 2*(d+1)^2*s` (line 18); `formulaComponentSimulation` (`PathFormulaTransfer.lean` 16, `[Infinite K]`), `cost _ s := (s + 2) * (2*s+3)` (line 18); `abpComponentSimulation` (`TreeABPSeparation.lean` 15, `[Infinite K]`), `cost _ s := (s + 2)^2` (line 17). Used by them: `HasFormula.homogeneousComponent` (`FormulaHomogeneous.lean` 63: one homogeneous component of a size-`s` formula has `HasFormula ((s+2)*(2*s+3))`, `[Infinite F]`); `HasABP.homogeneousComponent` (`ABPHomogeneousComponent.lean` 15: `HasABP ((s + 2) ^ 2)`, `[Infinite F]`); `HasFormula.project` (`FormulaProjection.lean` 37: a projection keeps `HasFormula s`). Border form: `degreeModelClosure_projection` (`DegreeBorderProjection.lean` 49) and `DegreeBorderAtMost.projection` (67): if a homogeneous `p` of degree `D` has degree-`D` border size `s` in `model`, and the projected degree-`D` component of every size-`s` output has size `t` in `other`, then the projection of `p` has degree-`d` border size `t` in `other` | Lean's costs are explicit: $2(D+1)^2s$ for circuits, $(s+2)(2s+3)$ for formulas, $(s+2)^2$ for ABPs; the paper's are $O((s+1)(D+1)^2)$ and $O((s+1)^2)$ (scout's reading: each Lean cost is of the paper's form). Lean proves the costs for exact computations (`ComponentSimulation.project`) and passes to border size by a separate theorem that takes the exact simulation as a hypothesis (`DegreeBorderAtMost.projection`); the paper states one lemma for border size. Lean's substitution is `Projection` of `Computability.VPVNP`, outside the folder (not opened): whether it admits affine forms, as the paper's lemma does, is not determined. The circuit cost rests on `circuitSize_projection_le` and `circuitSize_homogeneousComponent_le` (outside the folder, not opened). The search of the second run (`(D + 1) ^ 2` 0, `(s + 1) ^ 2` 0) used one spelling only; third run: `(D+1)^2` 10 in 6 (`Descent*` files; the audit read them), `(d+1)^2` 1 in 1 (the line 18 above), `(s+2)^2` 15 in 5, `(s + 2)^2` 1 in 1 (line 17 above), `(s + 2) ^ 2` 1 in 1 (`ABPHomogeneousComponent.lean` 17); `(D + 1)^2`, `(D+1) ^ 2`, `(d + 1) ^ 2`, `(d + 1)^2`, `(d+1) ^ 2`, `(s+1)^2`, `(s + 1)^2`, `(s+1) ^ 2`, `(s+2) ^ 2` 0 |
| 4a Price theorem, Theorem 3.1 (p. 6): the prices and items (i), (iii), (iv) | Not determined | Read: `HasSpectralFlat` (`FlatPrices.lean` 13: a nonempty `SpectralPlacementPrices F (EuclideanSpace ℝ (Fin d))`); `HomogeneousFlat` (`FlatPrices.lean` 17: such prices with translation invariance, convexity in the placement, and `price T (r • x) = r * price T x` for $r>0$); `AllHomogeneousFlats` (29: a `HomogeneousFlat` in every dimension $d>0$); `prime_flats : UnboundedPrimeFieldFlats` (`PrimeFlats.lean` 15; docstring "Prime fields admit spectral flats of unbounded dimension"; the definition of `UnboundedPrimeFieldFlats` not read). Items (i), (iii), (iv) would be fields or theorems of `SpectralPlacementPrices`, which is defined in `OAI.LinearAlgebra.SpectralBooks.SpectralPlacementPrices.*`, outside the fetched folder. Terms: `SpectralPlacementPrices` 89 in 46; for (iv) `Zariski` 14 in 10, `zariski` 0, `affineZariskiClosure` 9 in 6. To read: that module, and the 14 `Zariski` lines | Fact: `HomogeneousFlat` and `AllHomogeneousFlats` enter the separation theorems read in rows 6, 8, 10, 13 as hypotheses; the paper's Theorem 3.1 is quoted from the companion |
| 4b Item (ii): a label shared among $S$ costs $\delta(S)\log q$, $\delta$ the normalized Gaussian mean width | Exists as text | `diagonal_eq_meanWidth` (`BallWidth.lean` 19): for `P : HomogeneousFlat F d` and a nonempty finite set `S` of sites, `P.prices.diagonal S = meanWidth S hS`. `equalityWireRaw_price` (`GraphWirePrice.lean` 16): the price of the raw equality-wire tensor at `q` states is `∑ e, dist (x (e,false)) (x (e,true)) * Real.logb 2 q` | Lean states the diagonal price equal to the mean width under the hypothesis `HomogeneousFlat`; the paper states (ii) for the prices of Theorem 3.1. The definitions of `diagonal` and `meanWidth` were not read beside the paper's $\Delta_S$ and $\sqrt{2\pi}\,\mathbb E\max\langle g,x\rangle$. The factor $\log q$ appears in the declarations read only for two-site wires (`equalityWireRaw_price`) |
| 4c Eq. (3.2): $\delta(S)=O(\sqrt{\log(2\lvert S\rvert)})$ for $S$ in the unit ball | Not determined | Read: `meanWidth_image_le_sqrt_card` (`BallWidth.lean` 52): for points `y j` with `‖y j‖ ≤ 1`, the mean width is at most `Real.sqrt (2 * Real.pi) * Real.sqrt (Fintype.card J)`, a bound $\sqrt{2\pi}\sqrt{\lvert J\rvert}$, which is not the paper's. Terms for the paper's bound: `sqrt (Real.log` 2 in 2 and `Real.sqrt (Real.logb` 2 in 2 (read: `Real.sqrt (Real.logb 2 q)` in rows 12, 13a, another quantity); `sqrt(Real.log` 0; `√(Real.log` 0; `Real.log (2 *` 0; `Real.log (2*` 6 in 1; `log (2 *` 0; `log (2*` 8 in 2; `logb 2 (2 *` 2 in 1; `logb 2 (2*` 21 in 10; `sqrt` (word) 162 in 58. The 9 lines under `log (2` were read in the second run (not this bound). To read: the 162 `sqrt` lines and the 21 `logb 2 (2*` lines | — |
| 5a Terminals (p. 7): antipodal unit terminals, target price $2ew$ | Exists as text | `equalityWireRaw_price_antipodal` (`GraphWirePrice.lean` 23): if every edge end sits at a unit vector and the two ends of each edge are antipodal, the price of the wire tensor is `∑ _ : E × Bool, Real.logb 2 q`; docstring "For antipodal unit endpoints the wire product attains the sum of its leg widths" | Lean: any normed real space `X` and any `SpectralPlacementPrices F X`, with unit antipodal ends; the paper: one axis of $\mathbb R^e$ per edge. That the sum over `E × Bool` is $2e\log_2q$ is my reading |
| 5b Eq. (3.3): $\lVert a_C\rVert^2=\lvert\partial C\rvert$ | Not determined | Terms: `edgeBoundary` 0; `boundaryEdges` 28 in 7; `norm_sq` 8 in 3; `‖ ^ 2` 6 in 4; `‖^2` 9 in 6; `boundary` (word) 764 in 262. Seen while reading row 6: `G.norm_orthogonal_cut` (used at `FixedCutFamilyForcing.lean` 56), not read. To read: `norm_orthogonal_cut` and the 28 `boundaryEdges` lines | — |
| 6 One cut per summand, Lemma 3.2 (p. 7) | Exists as text | `fixed_cut_family_hard` (`FixedCutFamilyForcing.lean` 25): for a fixed graph `G`, a `P : HomogeneousFlat F (Fintype.card G.E)`, a finite set `C` of vertex sets each with at least `b` boundary edges, and `k` with $k+1<\sqrt b$: there is `N` such that for all `n ≥ N` and all `t`, if the wire tensor at `n` states lies in `affineZariskiClosure (rankSumsOn (cuts of C) t)`, then $n^k<t$. `hard_load_le_of_rankSumsOn` (`ForcedRankSums.lean` 18): for a tensor in the closure of `rankSumsOn cuts s` with a different cut per term, `load ≤ logb 2 (s+2) + sqrt (2 * (∑ i, logb 2 (Fintype.card (A i))) * (ε + price of the 2-state diagonal * logb 2 (Fintype.card J)))`. `cut_price_le`, `force_cut_rank` (`ForceCutRank.lean` 77, 102): the price at a two-site placement is at most $\lVert z\rVert\log_2$ of the rank of the flattening; a force configuration bounds $\lVert\sum_{i\in U}g_i\rVert$ by $\log_2$ of that rank | Lean concludes $t>n^k$ for every $k$ with $k+1<\sqrt b$ and all large $n$, for a fixed graph, cut menu and flat; the paper concludes $\log R\ge\frac12w\sqrt b$ for all sufficiently large $w$, with $2\le d\le w^{1/3}$, $1\le e\le2d$ and at most $2^d$ summands. Lean takes the flat as a hypothesis. The definition of `rankSumsOn` (number of summands, form of the rank bound) was not read |
| 7 Balanced slot sets, Lemma 4.2 (p. 8) | Exists as text | `circuit_balanced_factors` (`CircuitBalancedFactors.lean` 11): if $d\ge2$ and `circuitSize p ≤ s`, then `homogeneousComponent d p = ∑ v, Q v * P v` over `balancedCircuitTerms d s` indices, each `P v` homogeneous of a degree $j$ with $d<3j\le2d$. `balancedCircuitTerms d s := (3*s+1)*(d+1)` (`CircuitGenerators.lean` 13). `border_circuit_slot_sums` (`CircuitSlotBorder.lean` 29): if $\lvert V\rvert\ge2$ and `p` has degree-$\lvert V\rvert$ border circuit size `s`, the slot coefficients lie in `imageClosure (rankSumsOn (balanced family) (balancedCircuitTerms (Fintype.card V) s))` | Rank bound: $(3s+1)(d+1)$ in Lean, $C(s+1)(d+1)^2$ in the paper. The balanced family (`balancedFamily`, `CircuitSlotFactors.lean`) was not read beside the paper's $d/3<\lvert U\rvert\le2d/3$; `circuitSize` is defined outside the folder |
| 8a Grid theorem, Theorem 4.1 (p. 8) and its transfer, as a superpolynomial bound | Exists as text | `FixedGridCircuitHardness` (`GridCircuitTransfer.lean` 24): for every `k` there are a grid size `h` and `N` such that for `n ≥ N` the `h`×`h` grid at `n` states has no degree-component border circuit of size $n^k$. `fixed_grid_hard` (`FixedGridCircuit.lean` 16): `AllHomogeneousFlats (AlgebraicClosure F)` implies it. `grids_eventually_not_borderCircuit_of_fixed` (`GridCircuitTransfer.lean` 28): with it, for every polynomially bounded `s`, eventually the `n`×`n` grid at `n` states has no border circuit of size `s n`. `grid_witness_separation` (`GridSeparation.lean` 15): under `GraphBorderNecessity F`, the grid family is in `IsVNP`, not in `IsVP`, and has no polynomial border circuits | No exponent in these statements. The hypotheses `AllHomogeneousFlats` or `GraphBorderNecessity F` are not in the paper's theorem, which quotes the companion's price theorem. The range $r^2\le(\log q)^{1/3}$ does not appear in the statements read |
| 8b Exponents $q^{\Omega(\sqrt r)}$ (Theorem 4.1) and $n^{\Omega((\log n)^{1/12})}$ (Theorem 1.1) | Not determined | Terms: `1/12`, `1 / 12`, `(1/12)`, `(1 / 12)` 0 each; `Real.sqrt r`, `sqrt r` 0; `Real.sqrt h` 3 in 3 (read: `Tagged*` files, another subject); `sqrt b` 9 in 4 (read: the threshold $k+1<\sqrt b$ of rows 6, 8a); `sqrt` (word) 162 in 58. `lean/docs/379.md` says the $n^{\Omega((\log n)^{1/12})}$ bound "remains unformalized" (section 5.2). To read: the 162 `sqrt` lines, and the proof of `fixed_grid_hard` | — |
| 9 Prefixes, Lemma 5.2 (p. 10) | Exists as text | `hasABP_first_cut` (`ABPFirstCut.lean` 132): for `HasABP s p` and a family of slot sets without `∅` that `HitsEveryOrder` (`ABPFirstCutAvoid.lean` 22: every ordering of all slots has a prefix whose set is in the family), the slot coefficients are `∑ U ∈ family, t U` with `(flatten U (t U)).rank ≤ s` | The paper: one $k$ with $1\le k<d$ and the sum over all $U$ with $\lvert U\rvert=k$; Lean: any family that hits every order. That the $k$-sets form such a family is my reading. Rank bound $s$ in both |
| 10a Binary-tree theorem, Theorem 5.1 (p. 10) and its transfer, as a superpolynomial bound | Exists as text | `trees_eventually_not_borderABP_of_flats` (`TreeABPSeparation.lean` 23): under `AllHomogeneousFlats` over the closure of the prime field, for every polynomially bounded `s`, eventually `completeBinaryTrees n` at `n` states has no border ABP of size `s n`. `trees_not_isVBP_of_flats` (43): under the same hypothesis the family is not in `IsVBP`. `log_cutwidth_unbounded` (`BinaryTreeCutwidth.lean` 133): the tree of height `Nat.log 2 n` has unbounded cutwidth, beyond any finite prefix | No exponent in these statements; hypothesis `AllHomogeneousFlats`, not in the paper's theorem |
| 10b Exponents $q^{\Omega(\sqrt h)}$ and $n^{\Omega(\sqrt{\log\log n})}$ | Not determined | Terms: `Real.log (Real.log`, `Real.log(Real.log`, `logb 2 (Real.logb`, `Nat.log 2 (Nat.log`, `log log`, `loglog` 0 each; `Real.sqrt h` 3 in 3 (read, another subject); `sqrt` (word) 162 in 58. To read: the `sqrt` lines and `fixed_binaryTree_hard` (named at `TreeABPSeparation.lean` 28, not read) | — |
| 11 Coefficient extraction at the product gates, Lemma 6.2 (p. 12) | Not determined | Read: `hasFormula_factorization` (`FormulaPartitions.lean` 24): for `HasFormula s p` on at least two slots, the slot coefficients are a sum over partitions `π` of the slots into $\lfloor\log_2\lvert V\rvert\rfloor+1$ blocks and over $r<(s+2)^{24}$ indices of products over the blocks; a decomposition of another form than the paper's (at most $4^dd!(h+1)^{d-1}$ local linear images of $\bigotimes_s\Delta_{B_s}(2^{\ell_s})$ over an ordered full binary tree). Terms for the paper's form: `4 ^ d` 0; `4^d` 4 in 1 (`TaggedSortLiftRecursive.lean`; the audit read them: sorting stages); `4 ^ (` 0; `4^(` 70 in 36; `(h + 1) ^` 0; `(h+1)^` 260 in 80; `(h+1) ^` 0; `(h + 1)^` 1 in 1; `factorial` 1 in 1 (read: a cardinality of tags); `d !` 1 in 1; `d!` 48 in 18; `Delta` 39 in 17 (read: option and local names); `diagonal` 160 in 59. To read: the `4^(`, `(h+1)^`, `d!` and `diagonal` lines, and `FormulaPartitionRank.lean` (`partition_factors`, `hasFormula_sparse_factorization`, named by the first run, not read) | — |
| 12 Placement of the leaves, Lemma 6.3 (p. 13) | Not determined | Read: `blockCount` (`ConnectedFormulaForcing.lean` 19: $\lfloor\log_2\lvert V\rvert\rfloor+1$); `selectorError` (23); `connected_force_of_partition_closure` (29 to 38): for a connected `G` with at least 2 vertices, a flat of dimension $\lvert E\rvert$ and $q\ge2$, if the wire tensor lies in the affine Zariski closure of partition-rank sums with $(s+2)^{24}$ terms, then `blockCount * logb 2 q ≤ 24 * sqrt (2π) * sqrt blockCount * logb 2 (s+2) + selectorError * sqrt (logb 2 q)`. No placement of the leaves appears in these statements; it may sit in a proof. Terms: `placement` 7812 in 1727; `Placement` 1968 in 973; `cluster` 84 in 39; `scale` 5215 in 1078; `dyadic` 900 in 370. To read: the proof of `connected_force_of_partition_closure` (`ConnectedFormulaForcing.lean` from line 39) | — |
| 13a Short trees, Theorem 6.1 (p. 12): border formula size $q^{c\log d}$; path transfer | Exists as text | `connected_formula_force` (`FixedPathFormula.lean` 18): for a connected `G` with at least 2 vertices, a flat over the algebraic closure of dimension $\lvert E\rvert$, $q\ge2$, and border formula size `s` at `q` states: `blockCount * logb 2 q ≤ 24 * sqrt (2π) * sqrt blockCount * logb 2 (s+2) + selectorError * sqrt (logb 2 q)`. `fixed_path_hard` (32): under `AllHomogeneousFlats`, for every `k` a path length `d` and `N` with no border formula of size $n^k$ for `n ≥ N`. `paths_not_borderFormula_of_flats` (58): under the same hypothesis, no polynomial border formulas for the path family | Lean's inequality is for connected graphs, the paper's theorem for trees; Lean has an error term `selectorError * sqrt (logb 2 q)` that depends on the graph. My reading: with `blockCount` about $\log_2d$, the inequality gives $\log_2(s+2)$ of order $\sqrt{\log d}\,\log_2q$ for large $q$, against the paper's $c\log d\cdot\log q$. Hypothesis: a flat |
| 13b Depth bound $h\ge c'w\log d$ (Theorem 6.1) | Not determined | Read: `depth` (`FormulaDepth.lean` 13: gates on the longest root-to-leaf path); `exists_balanced_cost` (`FormulaBalance.lean` 80: an equal formula of depth at most $6\log_2(\mathrm{cost}+2)+6$ and cost at most $(\mathrm{cost}+2)^{12}$; a balancing step, not a lower bound on depth). Terms: `depth_ge` 0; `le_depth` 3 in 3 (read: other statements); `≤ g.depth` 0; `.depth ≥` 0. To read: the declarations that use `depth` together with `logb` (not counted) | — |
| 13c Determinant of order $n$ (Theorem 1.1, p. 16) | Not determined | Terms: `det` (word) 11 in 2 (read: local variables named `det`); `Matrix.det` 0; `determinant` 0; `Det` 24 in 18 (12 read: `Detailed`, `Deterministic`, `Detecting`, an import; 12 not read). To read: the 12 remaining `Det` lines | — |
| 14a Classification, Theorem 7.1 (p. 16) | Exists as text | `GraphUpperBounds` (`GraphClassification.lean` 64): for graph families of polynomial order, bounded degree and bounded components give `IsVF`, bounded cutwidth `IsVBP`, bounded degree and treewidth `IsVP`. `GraphBorderNecessity` (74): polynomial border formulas imply bounded components and degree; polynomial border ABPs bounded cutwidth; polynomial border circuits bounded treewidth and degree. `LowDegreeGraphTheorem` (83): `AllHomogeneousFlats` over the closure of the prime field implies both. Every line that contains one of the three names was read (2, 5 and 5 lines): each is a definition or a hypothesis | In Lean the classification is a structure and a definition, used as hypotheses; the paper states it as Theorem 7.1. Lean's form is the sequence form (families of polynomial order); the paper's first form (one polynomial in $d+q$ for a class and every $q\ge2$) is not in these statements. The docstrings cite "LD Theorem 6.1", another title (section 5.2) |
| 14b Degree obstruction (Section 7.1, pp. 16 to 17) | Not determined | Terms: `obstruction` 3 in 2 (read: obstruction sets of colours); `flattening` 30 in 17 (read: none states it); `BoundedDegree` 5 in 1 (read: its definition, `GraphClassification.lean` 25, and four uses in `GraphUpperBounds`, `GraphBorderNecessity`). To read: a proof of the degree field of `GraphBorderNecessity`, if one exists outside the hypotheses, and the rank lemmas around `ABPFirstCut.flatten` | — |
| 14c Lemma 7.2, projection to a minor (p. 18) | Not determined | Read: `Embedding` (`GraphProjection.lean` 20: "An incidence-preserving injection on vertices and edges") and `extendLabel` (50): a subgraph projection (as on p. 5), not a minor. Terms: `minor` (word) 5 in 5 (read: comments on orders); `Minor` (word) 0; `IsMinor` 0; `contractEdge` 0; `edgeContract` 0. To read: the uses of `Treewidth` and `Cutwidth` in the necessity direction, where a minor argument would sit | — |
| 15 Earlier work named by the source | Not determined | No search made: the item lists works of others, not a statement of the source | — |

## 6. Public review since 24 Nov 2026

Searches of 13 Dec 2026: web search under "Paths, trees and grids separate Valiant's
hierarchy" (exact); "Euclidean geometry in the asymptotic spectrum of tensors"
(exact); OpenAI math repository VP VNP separation November 2026 state sum grid;
OpenAI "Paths, trees and grids" Valiant hierarchy VF VBP VP VNP preprint; OpenAI
"asymptotic spectrum" Euclidean prices "mean width" tensors preprint November 24 2026
review; blog complexity OpenAI VP VNP proof November 24 2026 hierarchy VF VBP. Also
DataCite and arXiv (section 2). The repository has issues and discussions switched off
and locks pull request conversations, so no comment thread exists there.

No published review, erratum or refereed comment of either paper found. Hits: two
deposits, a blog page, news pages, and one preprint on arXiv; none is a refereed paper,
and nothing in them is "sourced" as a theorem here:

| Who, where, date | Address | What it says | Read depth |
| --- | --- | --- | --- |
| Lluis Eriksson, Zenodo deposit (from the site AIRR.SCIENCE), v1 registered 29 Nov 2026 | doi:10.5281/zenodo.24648121 (concept doi:10.5281/zenodo.24648120); supplement `github.com/lluiseriksson/openai-valiant-hierarchy-grids-certificates` (not opened) | Title: "Constructive Graph State-Sum, Isoperimetric, and Dyadic-Placement Certificates for Separating Valiant's Algebraic Hierarchy". Names the first preprint ("OpenAI's November 24, 2026 unrefereed preprint") and its Theorems 1.1, 4.1, 5.1, 6.1, 7.1; reports finite checks and Lean theorems of "core finite-dimensional ... mechanisms", "Without claiming to formalize Zariski-closed Euclidean spectral price sublevels, Gaussian mean-width tail bounds, or the excluded-grid minor theorem end-to-end" | DataCite record (title, abstract, relations) only |
| Lluis Eriksson, Zenodo deposit (AIRR.SCIENCE), v1 registered 1 Dec 2026 | doi:10.5281/zenodo.24731850 (concept doi:10.5281/zenodo.24731849) | Title begins "Sharpness, Quantitative Quadratic Stability, ... Audit of Euclidean Geometry in the Asymptotic Spectrum of Tensors". Takes the companion's "motif definitions, spectral-price monotonicity, and averaged coupling inequalities as stated inputs"; reports sharp constants for its Lemma 12.2 and an extension of its Corollary 6.2 | DataCite record only |
| Blog post "Understanding the VP ≠ VNP Proof", no byline on the page, 29 Nov 2026 | `https://daniellowengrub.com/blog/2026/11/29/vnp` | By the fetch tool's summary: cites the companion and "The matrix multiplication exponent is nine fourths", not the first preprint; reduces VP ≠ VNP to a balanced-cut bound on grid state sums; states no error or gap; does not mention VF or VBP | summary of the page by a fetch tool; not read in full by me |
| News pages, late Nov 2026 (e.g. fourweekmba.com, letsdatascience.com, zeli.app, pasqualepillitteri.it, explainx.ai) | as listed by the search engine | about the earlier manuscript "VP and VNP are different" (23 Nov) and, in one title, the companion ("OpenAI's 86-Page Tensor Paper ..."); "Reports say no human mathematician has yet reviewed" (search summary) | search-result summaries only; not opened |
| Mihai Prunescu, arXiv:2612.15716v1, 9 Dec 2026, "The permanent in the squarefree Nullsack and Knapsack polynomials" (math.CO) | arXiv | its abstract uses "The degree-component border bound for the permanent"; whether it cites either paper of this sheet: not determined | abstract only |

## 7. Seed check

### 7.1 N41, sentence by sentence

Source: the first preprint, unrefereed, `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`,
path `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`.
Pages are those of `paper.pdf`. Each sentence of N41 has one verdict; where N41 joins
clauses with a semicolon or lists (i) to (iv), they are split further.

Rule of this table (the scout's, applied alike to every row; second run). *Confirmed*:
the source states the sentence, or a statement that contains it, under every hypothesis
that the source states; where the sentence's conclusion is weaker than the source's,
the source's form is noted. *Corrected*: the sentence omits a hypothesis or a
quantifier that the source states, or says what the source does not; the right
statement follows. *Not found*: the version read does not state it. N41 fixes "a field
$F$" in item 1; a later sentence that does not repeat the field is not marked for that
alone.

| Sentence of N41 | Verdict |
| --- | --- |
| Status: "Sourced; full text of the TeX files named above." | Corrected: the seven files named are 7 of the 13 TeX files; three more are figures (`move`, `witness-cuts`, `clusters`, whose captions the draft read), three are set-up (`main`, `style`, `locators`). This sheet read all 13, `references.bib` and `paper.pdf`. N41 stays a seed until the audit |
| "Restated in my words." | Confirmed: the items of N41 do not follow the source's wording (compare the rows of section 3) |
| "Nothing checked." | Confirmed: N41 reports no check of a proof; this sheet checks none either |
| "The source is not refereed." | Confirmed: root README ("raw research data"); no record of refereeing found (section 6) |
| 1 "Formal commutative polynomials over a field $F$." | Confirmed, Section 2, p. 4 |
| 1 "Circuits use binary $+,-,\times$; size counts operation gates;" | Confirmed, p. 4 |
| 1 "a formula is a tree;" | Confirmed, p. 4 ("a circuit with a tree of gate occurrences") |
| 1 "every leaf may carry an arbitrary affine form at no cost." | Confirmed, p. 4. The source applies affine inputs also to circuits and ABPs (pp. 2, 9, 17) |
| 1 "Branching programs: size counts vertices and edges." | Confirmed, p. 4 |
| 1 "Intermediate degrees are unbounded." | Confirmed, p. 4 |
| 2 "The target is homogeneous of degree $D$." | Confirmed, p. 5 ("Fix a homogeneous target of degree $D$") |
| 2 "It has border size at most $s$ if its coefficient vector lies in the Zariski closure, over $K=\overline F$, of the degree-$D$ components of the outputs of computations of size at most $s$." | Confirmed, p. 5; the source names it "degree-component border size" and takes the computations "in the specified model" |
| 3 "If an affine substitution takes a homogeneous $f$ of degree $D$ to a homogeneous $g$, the border size of $g$ is $O((s+1)(D+1)^2)$ for circuits and $O((s+1)^2)$ for formulas and branching programs." | Corrected: Lemma 2.1, p. 5, assumes that $f$ has degree-component border size at most $s$ (the seed leaves $s$ undefined); then "in the same model" $g$ has degree-component border size at most $O((s+1)(D+1)^2)$ for circuits and $O((s+1)^2)$ for formulas or ABPs |
| 3 "The proof extracts homogeneous components (convolution at product gates; interpolation in a scaling parameter)." | Confirmed, p. 5 (convolution for circuits; interpolation in $t$ for formulas and ABPs) |
| 4 "The price theorem as quoted (`cuts.tex`, from the companion paper)." | Confirmed: Theorem 3.1, p. 6, `cuts.tex`, quoted as "consequences of the Euclidean price theorem [23, Theorem 1.1, Section 2 and Lemma 2.1]" |
| 4 "Indices of a tensor are assigned to sites in a Euclidean space." | Corrected: Theorem 3.1, p. 6: a Euclidean space "of any finite dimension"; every index of a finite tensor over $K=\overline F$ is assigned to a site, all indices at one site grouped into a single factor |
| 4 "There is a price $H(T)$ with:" | Confirmed, p. 6 ("one compatible system of prices $H(T)$ for all such placements") |
| 4 (i) | Confirmed, p. 6 |
| 4 (ii) | Corrected: p. 6 states it for "a finite nonempty set $S$ of sites"; otherwise as the seed, with $\delta$ "the Gaussian mean width of the convex hull, normalized to give a segment its length" |
| 4 (iii) | Confirmed, p. 6, eq. (3.1) ("tensors in the same format placed at the same sites $S$") |
| 4 (iv) | Corrected: p. 6 states it "In each fixed format and placement" |
| 4 "For $S$ in the unit ball $\delta(S)=O(\sqrt{\log(2\lvert S\rvert)})$." | Corrected: eq. (3.2), p. 6, for "every finite nonempty $S$ in the unit ball"; stated after the theorem, with its own short proof |
| 5 "Each edge gets its own axis ...; its two end indices sit at the opposite unit vectors." | Confirmed, p. 7 |
| 5 "The graph tensor has price $2ew$ there." | Confirmed, p. 7 ("The target price at the terminals is $H(A(Z_{G,q}))=2ew$") |
| 5 "With $a_C$ the sum of the terminal vectors of the slots in $C$, $\lVert a_C\rVert^2=\lvert\partial C\rvert$." | Confirmed, eq. (3.3), p. 7 |
| 6 "Let $2\le d\le w^{1/3}$, $1\le e\le2d$, $1\le b\le e$." | Confirmed, Lemma 3.2, p. 7 ($G$ with $d$ vertices and $e$ edges, $w=\log q$) |
| 6 "If the graph tensor lies in the Zariski closure of sums of at most $2^d$ tensors, ... then $\log R\ge\tfrac12w\sqrt b$ for all large $w$." | Confirmed, Lemma 3.2, p. 7 ("for all sufficiently large $w$"; each summand has a bipartition with $\lvert\partial C\rvert\ge b$) |
| 7 "For a circuit of size $s$ on $d\ge2$ slots, ... at most $C(s+1)(d+1)^2$." | Confirmed, Lemma 4.2, p. 8 (a commutative arithmetic circuit; $C$ absolute; at most $2^d$ terms) |
| 7 "The proof peels ... $d/3<\deg P_v\le2d/3$." | Confirmed, p. 9 |
| 8 "For the $r\times r$ grid with $r^2\le w^{1/3}$: border circuit size at least $q^{\Omega(\sqrt r)}$." | Corrected: Theorem 4.1, p. 8, also assumes $r\ge2$, and the bound holds "for all sufficiently large $q$", over every field |
| 8 "For the $n\times n$ grid with $q=n$: $n^{\Omega((\log n)^{1/12})}$." | Confirmed, Theorem 1.1, p. 2 ("with absolute constants for all sufficiently large $n$"); pp. 9 to 10 |
| 9 "For a branching program of size $s$ and $1\le k<d$: ... rank at most $s$ across $(U\mid V\setminus U)$." | Confirmed, Lemma 5.2, p. 10 (an ABP of size at most $s$ computing $f$ on $d$ variable slots) |
| 10 "Complete binary tree with $h$ levels, $2^h-1\le w^{1/3}$: ... $q^{\Omega(\sqrt h)}$." | Corrected: Theorem 5.1, p. 10, holds "for all sufficiently large $q$ and $h$", over every field |
| 10 "For the family in $\mathsf{VP}$: $n^{\Omega(\sqrt{\log\log n})}$." | Confirmed, Theorem 1.1, p. 2; p. 11 |
| 11 "For a binary formula of depth $h$, $A(f)$ is a sum of at most $4^dd!(h+1)^{d-1}$ tensors." | Confirmed, Lemma 6.2, p. 12 |
| 11 "Each is the image, under one linear map per slot, of ... for every slot $v$." | Confirmed, p. 12. The source's form: an ordered full binary tree on the slots; $\ell_s$ nonnegative integers; the seed's "a binary tree" is weaker |
| 12 "For every such tree on the slots of a connected $G$ there are $z_v$ ... for every node $s$." | Corrected: Lemma 6.3, p. 13, assumes $d\ge2$; the tree is an ordered full binary tree on the $d$ slots; $z_v$ lie in the terminal space; $c_0,C_0>0$ absolute |
| 13 "For every tree $G$ with $2\le d\le w^{1/3}$: border formula size at least $q^{c\log d}$;" | Corrected: Theorem 6.1, p. 12, holds "for all sufficiently large $q$", over every field; $c>0$ absolute |
| 13 "if the closure is taken over binary circuits of depth $h$, then $h\ge c'w\log d$." | Corrected: Theorem 6.1, p. 12, states it as "Moreover, if $Z_{G,q}$ lies in the Zariski closure of the degree-$d$ components of outputs of depth-$h$ binary arithmetic circuits over the algebraic closure, then $h\ge c'w\log d$" ($c'>0$ absolute), for a tree on $d$ vertices with $2\le d\le w^{1/3}$; its proof (p. 15, page image; `path.tex` lines 224 to 233) concludes "for all sufficiently large $w$" and then "Unfolding a binary circuit into a formula preserves its depth and its output, giving the claimed circuit depth bound as well". The seed omits that quantifier |
| 13 "For the path with $q=n$: $n^{\Omega(\log\log n)}$;" | Confirmed, p. 2; p. 16 |
| 13 "the same for the determinant of order $n$." | Confirmed, p. 2; p. 16 |
| 14 "$Z_{G,q}$ has size polynomial in $d+q$ on a class of graphs if and only if: ..." | Corrected: Theorem 7.1, p. 16: fix a field and a class $\mathcal G$ of nonempty finite loopless multigraphs; in each model, a single polynomial in $d+q$ bounds the size of $Z_{G,q}$ for every $G\in\mathcal G$ and every integer $q\ge2$ iff the parameters of the seed are bounded on $\mathcal G$; upper bounds exact, necessary conditions for degree-component border size; also a sequence form at $q=n$ |
| 14 "*Degree obstruction:* the flattening ... has rank at most the number of affine inputs, because ... from one factor." | Confirmed, Section 7.1, pp. 16 to 17 (`coda.tex` lines 60 to 69). The source's form: rank at most $\dim U=O(s+1)$, $U$ the span of the linear parts, in the variables at $v$, of the affine inputs of a size-$s$ computation, with $O(s+1)$ such inputs in each model; also on the degree-component closure. The seed's bound is weaker: $\dim U$ is at most the number of those inputs, since they span $U$ (scout's reading, as in the audit, m5). The reason: "each product of input forms takes its $v$-linear term from exactly one factor" (p. 17) |
| 15 Snir | Confirmed, pp. 4, 12 |
| 15 Tavenas, Limaye, Srinivasan | Confirmed, pp. 4, 12 |
| 15 Raz | Confirmed, p. 4 |
| 15 Hrubeš, Yehudayoff | Confirmed, p. 4; p. 10 ("[13, Proposition 13]") |
| 15 Komarath, Pandey, Rahul | Confirmed, p. 4 |
| 15 "All polynomials are formal and commutative." | Confirmed, p. 4 |
| Remark on scale: "The graphs in items 6 to 13 are small against the alphabet: $d\le(\log q)^{1/3}$." | Corrected: the hypothesis is in items 6, 8, 10, 13 (Lemma 3.2; Theorems 4.1, 5.1, 6.1); items 7, 9, 11, 12 (Lemmas 4.2, 5.2, 6.2, 6.3) have no such hypothesis. The source adds that the estimate of Theorem 6.1 "extends to $2\le d\le(\log q)^B$ for any fixed $B>1/3$" (p. 15) |
| "The natural families are reached by projection." | Confirmed, pp. 5, 9 to 10, 11, 16 |
| "In the number $N$ of variables the formula bound of item 13 reads $N^{\Omega(\log\log N)}$." | Not found: the source states the bound in $n$ (path on $n$ vertices, $q=n$), pp. 2, 16, not in the number of variables |

### 7.2 The table of section 0 of the draft

| Row | Verdict |
| --- | --- |
| The source: title, "dated 24 Nov 2026" | Confirmed: title page of `paper.pdf` and folder README ("November 24, 2026 edition") |
| The source: identifier (repository, folder, commit `0a7d702` of 12 Dec 2026) | Confirmed: the folder exists at the commit; `0a7d702` is `0a7d702ba75db81ba09de7600adeefcd637588c1`, 2026-12-12; now cited as `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1` (section 2) |
| The source: registry record, "none known to me; no search for a DOI or an arXiv number was made" | Confirmed as a description of the draft; this sheet made the search: no DOI and no arXiv identifier found (section 2) |
| The source: versions, "one commit read; the history of the folder was not inspected" | Confirmed as a description of the draft; this sheet inspected the history: one commit touches the folder, `92b516ef8e` of 2026-11-25, so the files read are those of 25 Nov (section 1.1) |
| The source: "TeX sources `build/`: `intro`, ..., `coda` read in full, with the captions of the three figures" | Confirmed as a description of the draft; seven of the thirteen TeX files (section 7.1, status row) |
| The source: "`paper.pdf` not opened" | Confirmed as a description of the draft; this sheet read `paper.pdf` |
| The source: README author line "OpenAI", "November 24, 2026 edition"; root README "machine-produced research data" | Confirmed: folder README; root README ("raw research data", "produced by an unnamed internal OpenAI model"), section 1.4 |
| The companion: title, same date; folder; same commit | Confirmed: exists at the commit; one commit touches the folder (`92b516ef8e`); cited with the tag of section 2 |
| The companion: "README, `main.tex`, `intro.tex` read earlier ... The proof sections were not opened" | Confirmed as a description of the draft; this sheet read pp. 1 to 9 of `paper.pdf`, `main.tex`, `intro.tex`, `prices.tex` lines 1 to 175 (section 4) |
| Lean files: same commit; toolchain `v4.34.1` | Confirmed: `lean/lean-toolchain` reads `leanprover/lean4:v4.34.1` |
| Lean files: "The three files read in full (text)" | Confirmed as a description of the draft |
| Lean files: the scope note on the strict inclusions, the state sums, the grid border circuits, the unformalized grid bound | Confirmed: `lean/docs/379.md`, section "Valiant's arithmetic hierarchy", lines 19 to 31 (quoted in section 5.2) |
| Lean files: the challenge file (216 lines, imports Mathlib only) defines the four classes and states `strict_inclusions` | Confirmed: section 5.1 |
| Lean files: the `.json` names the solution module and the three axioms | Confirmed: section 5.2 |
| Lean files: "In its formula model the leaves are variables or constants" | Confirmed: challenge file lines 69 to 74 |
| Lean files: 9819 files, about 1.02 million lines | Confirmed: 9819 files, 1,021,691 lines (section 5.3) |
| Lean files: "a text search there found no `sorry` and no `axiom` declaration" | Confirmed: section 5.3, search record (`sorry` 0; `axiom` only in a docstring of `FlatPrices.lean`) |
| Lean files: "Nothing was built or checked" | Confirmed as a description; nothing built here either |
| Lean files: "Which lemmas of section 1 have a Lean counterpart was not determined" | Confirmed as a description of the draft; this sheet determines them as text, with the limits of section 5.3 |
| Raz 2013, doi:10.1145/2535928 | Confirmed at Crossref: "Tensor-Rank and Lower Bounds for Arithmetic Formulas", Raz, 2013, J. ACM |
| Tavenas, Limaye, Srinivasan, doi:10.1145/3519935.3520044 | Confirmed at Crossref: same title, first author Tavenas, 2022, STOC |
| Raz 2009, doi:10.1145/1502793.1502797 | Confirmed at Crossref |
| Snir 1980, doi:10.1007/3-540-10003-2_103 | Confirmed at Crossref |
| Komarath, Pandey, Rahul, doi:10.1007/s00453-023-01108-0 | Confirmed at Crossref (Algorithmica, 2023). The source cites the ICALP 2022 version (LIPIcs 229, 83:1 to 83:20; bib entry); its identifier was not resolved in this run |
| VSBR 1983, doi:10.1137/0212043 | Confirmed at Crossref |
| Grigoriev, Razborov, doi:10.1109/SFCS.1998.743456 | Confirmed at Crossref (year empty in the record). Not cited by the source |
| Forbes, Kumar, Saptharishi, arXiv:1605.04207 | Confirmed at arXiv: same title and three authors, v1 of 13 May 2016. Not cited by the source (its "Forbes" is another paper) |
| Karchmer, Wigderson 1990, doi:10.1137/0403021 | Confirmed at Crossref. Not cited by the source |
| Jukna 2025, doi:10.1016/j.dam.2024.09.023 | Confirmed at Crossref. Not cited by the source |
| Ponnuswami, Venkateswaran 2004, doi:10.1007/978-3-540-30538-5_38 | Confirmed at Crossref. Not cited by the source |
| Strassen 1988, doi:10.1515/crll.1988.384.102 | Confirmed at Crossref (author field empty) |
| Hrubeš, Yehudayoff, "to locate" | Located: doi:10.4230/LIPIcs.ICALP.2016.89, DataCite: "On Isoperimetric Profiles and Computational Complexity", Hrubeš, Yehudayoff, 2016, Schloss Dagstuhl. Matches the source's bib entry (ICALP 2016, LIPIcs 55, 89:1 to 89:12). Its Proposition 13 not read |
| Sengupta, Venkateswaran, "to locate" | Not located: Crossref under "Sengupta Venkateswaran multilinearity can be exponentially restrictive" returned other papers; a dblp query returned an empty response. Not cited by the source |

### 7.3 N42 and N46, item 1, as statements about the source

N42, the places "Used in items ...", checked against the source's own proofs (the
first preprint, unrefereed, `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`,
path `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`):

- Property 1 (grading by degree; truncation; scaling), "Used in items 2, 3, 7":
  confirmed for item 3 (Lemma 2.1, p. 5: components through degree $D$ by
  convolution; scaling $f_{\rm out}(tX)$) and item 7 (proof of Lemma 4.2, p. 8:
  homogeneous components through degree $d$). Item 2 is a definition that takes "the degree-$D$
  components" (p. 5): confirmed as a use. The mathematics: not for the sheet.
- Property 2 (grading by slots; $A(f)$): the definition of $A(f)$ is on p. 5; no
  "Used in" is given in N42. Not for the sheet.
- Property 3 (product rule), "Used in item 7 ... item 9 ... item 11": confirmed as places:
  p. 9 ("the variables contributed by $P_v$ occupy some set $U$ of size $\deg P_v$",
  quoted correctly); p. 10 to 11 ("Reading the selected variables in path order gives a
  permutation of $V$"); pp. 12 to 13 ("At each intervening product all variables come from
  just one child, so the unused child contributes its constant term"). Whether these
  are the product rule: not for the sheet.
- Property 4 (freeness; substitutions), "Used for all projections (items 3, 8, 10, 13,
  14)": confirmed as places: Lemma 2.1 (p. 5), pp. 9 to 10, 11, 16, and Lemma 7.2
  (p. 18) all substitute variables, constants or affine forms.
- Property 5 (infinite field and closure), "Used for interpolation and for the border
  statements": confirmed as places: p. 5 ("Over the infinite field $K$,
  interpolation"); Theorem 3.1 (4) and Lemmas 3.2, 4.2 (closure).

N46, item 1, "Item 13 says that every level costs depth $\Omega(\log q)$, for
$k\le\tfrac13\log\log q$": not found. Theorem 6.1 of the first preprint (unrefereed;
p. 12) states $h\ge c'w\log d$ for a
tree on $d$ vertices with $2\le d\le w^{1/3}$; the source does not speak of levels of
matrix products or of a cost per level. With $d=2^k$ the printed bound reads
$h\ge c'wk$ and its range $k\le\tfrac13\log w=\tfrac13\log\log q$ (scout's
arithmetic; $w=\log q$). The rest of N46, item 1: not for the sheet.

## 8. Abstract against full text

Source: the first preprint (unrefereed), `github:openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`,
path `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`,
abstract on p. 1, seen on the page image (text also in `build/main.tex` lines 14 to 24). Each
sentence of the abstract is set beside the place where the full text states it. Where
the full text adds a condition, the condition is given; whether it narrows the
abstract's sentence is not judged here.

- "We prove that $\mathsf{VP}\ne\mathsf{VNP}$ over every field." The full text states
  it in Theorem 1.1 (p. 2): "Over every field $F$,
  $\mathsf{VF}_F\subsetneq\mathsf{VBP}_F\subsetneq\mathsf{VP}_F\subsetneq\mathsf{VNP}_F$",
  for the exact classes of p. 1 and pp. 4 to 5. No condition added to this sentence
  was found.
- "Our witness is the state sum on an $n\times n$ square grid. It belongs to
  $\mathsf{VNP}$ and requires arithmetic circuits of size
  $n^{\Omega((\log n)^{1/12})}$." The full text: Theorem 1.1 (p. 2), with $n$ states
  per edge, "with absolute constants for all sufficiently large $n$", the constants not
  given; membership pp. 9 to 10; the circuits of Section 2 (affine inputs free, size
  counts operation gates, p. 4); the source states the bound for degree-component
  border size (Theorem 4.1, p. 8; transfer pp. 9 to 10).
- "On binary trees and paths, the same construction separates arithmetic circuits from
  algebraic branching programs and branching programs from formulas, respectively."
  The full text: Theorem 1.1 (p. 2) and Theorems 5.1 (p. 10), 6.1 (p. 12), with
  "for all sufficiently large $q$" and the range $d\le(\log q)^{1/3}$; transfer by
  projection (pp. 11, 16).
- "All three lower bounds hold in degree-component border complexity." The full text:
  definition p. 5, closure over $K=\overline F$; Theorems 1.1, 4.1, 5.1, 6.1.
- "We also characterize the graph families whose state sums have polynomial size in each
  model." The full text (Theorem 7.1, p. 16) requires one polynomial in $d+q$ for every
  $G$ of the class and every $q\ge2$, or the sequence form at $q=n$; the upper bounds
  are exact and the necessary conditions hold for degree-component border size; the
  necessity proof uses the excluded-forest and excluded-grid theorems by reference.
- Not the abstract, but the folder README of the source (unrefereed; same tag, path
  `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/README.md`) says "The Lean
  development proves all three strict inclusions for the exact arithmetic classes over
  every field". `379.md` (same repository) says the grid exponent is unformalized. The
  Lean statements read in section 5.3 for the grid and the binary tree carry no exponent
  (rows 8a, 10a); for paths, row 13a gives an explicit inequality of another form than
  the paper's; the classification appears there only as a hypothesis (row 14a). Read as
  text; nothing built.

Scout's remark, replacing a line of the first run: the abstract's first sentence is
not qualified by the full text in what was read; the first run's line set it against
the border statements, a comparison that the source does not make.

## 9. Not verified

- No proof of either paper was checked. Every row of section 3 is "the source states".
- Companion: only pp. 1 to 9 read. Its proof of Theorem 1.1 (Parts I to III) and the
  rest of its 86 pages: not opened.
- Formulas: read on page images for every statement of section 3 (pp. 2, 5 to 13,
  15, 16, 18) and for the companion pp. 2, 8, 9. Taken from the TeX only, not seen on
  an image: pp. 3, 14, 17, 19 to 21 of the first preprint (proof of Lemma 6.3, end of
  the necessity proof, upper bounds of Section 7.2, references). P. 4: from the TeX in
  the first run; seen on the page image in the second run (the sentences of section 3,
  "Conventions of the source", and of section 5.1). P. 15: seen on the page image again
  in the third run (the end of the proof of Theorem 6.1, section 7.1).
- The Lean files were read as text only. Nothing built. Whether a Lean declaration
  states what its docstring says was not checked; section 5.3 relies on names,
  docstrings and the statements printed in sections 5.1, 5.2.
- `OAI.Computability.VPVNP.ClassSeparation`, the type `SpectralPlacementPrices`, and
  `lean/formalization.yaml`, `lean/ComparatorChallenges/README.md`: not opened.
- The two Zenodo deposits and the news pages: only registry records or search
  summaries; the blog post only through a fetch tool's summary.
- The ICALP 2022 identifier of Komarath, Pandey, Rahul, and arXiv:2411.15789 (the
  companion's reference for closure): not resolved.
- Mahajan is a survey chosen by me as the standard; other texts may differ. Second run:
  pp. 4, 6, 12 of the survey only in the text layer.
- Second run, Lean search (section 5.3): the hits under `sqrt`, `boundary`, `diagonal`,
  `split`, `address`, `placement`, `Placement`, `cluster`, `scale`, `dyadic` were not
  read; the items that depend on them are "not determined". For `flattening`,
  `Zariski`, `log (2`, `det`, `minor`, `obstruction`, `Delta`, the matching lines were
  read, not the declarations around them.
- Second run, the first preprint: the sentences added on pp. 2, 5, 9 (sections 3 and
  5.1) were checked in the text layer and the TeX, p. 4 and the abstract (p. 1) on page
  images. Companion p. 7 ("$1\le T\le R(T)$"): text layer only; its symbols are not
  checked.
