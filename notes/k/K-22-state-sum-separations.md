# K-22. Statement sheet: the state-sum separations (repository `openai/math`)

Scout run 299 of 13 Dec 2026. Status claimed: sourced, at the read depth given per
item (first preprint: full text, TeX and PDF; companion: pp. 1 to 9; Lean: text of
the named files and a name search of `lean/OAI/Hierarchy/`). Not audited. Everything
marked "scout's remark" is my own reading and is unaudited. Hand-in:
`ledger/2026-12-13-K-22-scout-1.md`.

**Kind of source.** Both papers of this sheet are preprints in a public repository of
the organization OpenAI. They are not refereed. The repository's own README calls its
manuscripts "a form of raw research data, rather than polished academic papers", and
says they were "produced by an unnamed internal OpenAI model" (root `README.md` at
commit `0a7d702ba7`). Every statement below is "the source states" or "the source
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

Saved under `sources/pdf/openai-math-0a7d702ba7/`, keeping the paths of the repository.
Fetched anonymously over https at the full hash: raw files from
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
| same folder, `build/*.tex` (14 files: `main`, `style`, `locators`, `intro`, `models`, `cuts`, `move`, `grid`, `tree`, `path`, `clusters`, `coda`, `witness-cuts`) and `references.bib` | its TeX | see manifest | all read in full |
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
- The repository names no human author of either paper.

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

So the papers are cited here as: OpenAI, "Paths, trees and grids separate Valiant's
hierarchy", November 24, 2026 edition, `github.com/openai/math`, commit
`0a7d702ba75db81ba09de7600adeefcd637588c1` (files unchanged since
`92b516ef8e2abf66c3db7aa31438d3010bc7956f`, 2026-11-25), path
`preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf`;
and OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", same commit,
path `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf`.

### 2.1 Rerun of the arXiv queries

Rerun with 6 s between calls: `ti:"Paths, trees and grids"` (0); `ti:"separate
Valiant"` (0); `ti:"Euclidean geometry in the asymptotic spectrum of tensors"` (0);
`ti:"Euclidean geometry" AND ti:"asymptotic spectrum"` (0); `abs:"Euclidean price"`
(0); `abs:"openai/math"` (3 hits, all of October 2026, none about either paper; titles
not relevant here); `abs:"Valiant's hierarchy" AND abs:"state sum"` (0);
`all:"Paths, trees and grids separate"` (error page, "Rate exceeded"; not rerun).

## 3. The statements of the first preprint

Version read: `paper.pdf` and TeX at `0a7d702ba7` (= the files of 25 Nov 2026), in
full. Unrefereed preprint, by its repository "raw research data". "Proof" below means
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
formula and branching-program classes". The paper gives no further definition of the
four classes: reductions, uniformity and whether the classes are taken up to
projections are not stated in the source.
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
| S9 | Theorem 6.1 (Short trees); `thm:full-flat-graph`, `path.tex` | 12 | Let $G$ be any tree on $d$ vertices, $w=\log q$. For $2\le d\le w^{1/3}$ and all sufficiently large $q$, the degree-component border formula size of $Z_{G,q}$ is at least $q^{c\log d}$ over every field. Moreover, if $Z_{G,q}$ lies in the Zariski closure of the degree-$d$ components of outputs of depth-$h$ binary arithmetic circuits over the algebraic closure, then $h\ge c'w\log d$. $c,c'>0$ absolute. | Proof (pp. 14 to 15), via S3, S6 of section 6 (= S10, S11), and balancing of formulas [Brent] with a division-free variant printed |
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
November 24, 2026 edition, same repository and commit; unrefereed; 86 pages. Read:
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
   increase): in the companion this is part of the definition of a spectral point
   (Section 2, p. 7) carried to $H$ by Theorem 1.1 (2), which is stated for sets $S$ of
   positive diameter; Theorem 1.1 itself does not list it.
4. Item (2): quotation, $\delta(S)\log q$ with $\delta$ the normalized Gaussian mean
   width, $S$ finite nonempty; companion Theorem 1.1 (1), $W(S)\log_2q$, $q\ge1$, same
   formula for $W$, $g$ Gaussian in the span of $S$. The companion's Section 2 uses
   $\delta(S)$ for $H(\Delta_S(2))$, which equals $W(S)$ by Theorem 1.1 (1).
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
7. Preamble: "Adjoining an unused site leaves the price unchanged" corresponds to
   Theorem 1.1 (2), last sentence, and to "Inserting trivial slots leaves prices
   unchanged" (p. 8). "The price is real for $T\ne0$, and $H(0)=-\infty$" corresponds
   to p. 8.
8. Not quoted by the first preprint: Theorem 1.1 (3) (dependence on distances only;
   positive homogeneity in the placement).
9. Citation form: the first preprint cites "[23, Theorem 1.1, Section 2 and
   Lemma 2.1]"; its [23] is the companion by title and repository link, without a
   commit or version.

## 5. The Lean side

Everything here is read as text. Nothing was built, run or checked. "Exists as text"
is the strongest claim made. Toolchain file: `leanprover/lean4:v4.34.1`.

### 5.1 The four classes in `lean/ComparatorChallenges/ArithmeticHierarchy.lean`

The file has 216 lines and imports `Mathlib` only. It ends with (lines 209 to 212)

```
theorem strict_inclusions (F : Type*) [Field F] :
    VF F ⊂ VBP F ∧ VBP F ⊂ VP F ∧ VP F ⊂ VNP F := by
  sorry
```

in namespace `OAI.Hierarchy.Valiant`. The solution module `lean/OAI/Hierarchy/Strict.lean`
states the same theorem (its lines 9 to 12) and proves it, as text, by
`separations_of_prime_flats prime_flats F` for the first two inclusions and
`vp_ssubset_vnp F` for the third.

**Standard definitions used for the comparison.** Meena Mahajan, "Algebraic
Complexity Classes", arXiv:1307.3863v2 (resolved at the arXiv API: title, author,
2013 match; v1 of 15 Jul 2013, v2 of 9 Dec 2013, comment "Corrected some typos, added
some references"). Read: Section 2, pp. 2 to 5 (VF, VP, VNP) and p. 11 (ABPs, VBP),
as page images. Saved as `sources/pdf/Mahajan-2013-algebraic-complexity-classes-arXiv1307.3863v2.pdf`.
It is a survey chapter; I take its definitions as "standard" for this sheet only.

| Term | Lean challenge file (line) | Mahajan (page) | First preprint (page) |
| --- | --- | --- | --- |
| Field | any `F` with `[Field F]` (210) | "Let $\mathbb F$ be any field" (2) | "Over every field $F$" (2) |
| Family | `PolynomialFamily F`: a type of variables `varsAt n` (finite) and a polynomial `polynomials n : MvPolynomial (varsAt n) F` for every `n : ℕ`, from $n=0$ (181 to 184) | $(f_n)_{n\ge1}$, $f_n\in\mathbb F[x_1,\dots,x_{s(n)}]$ (2) | "families"; index $n$; no formal definition |
| Polynomially bounded | `PolynomiallyBounded f := ∃ A d N, ∀ n ≥ N, f n ≤ A * n ^ d`, a bound from some $N$ on (22, 49 to 50) | "$\exists c,\forall n,\ s(n)\le c+n^c$" (2) | not stated in the source |
| Number of variables | bounded in all four classes (`PFamily`, 30 to 32, 61 to 63) | bounded (2) | bounded in all four classes (1) |
| Degree | total degree bounded in all four classes (`PFamily`) | bounded for VP (3); for VF not imposed, "a formula of size $t$ cannot compute a polynomial of degree more than $t+1$" (3) | output degree bounded in all four classes (1) |
| Equality | `(f n).polynomial = p n` in `MvPolynomial`, for every $n$ (166, 171; `Computes` 13 to 19) | "computes $f_n$" (2, 4) | "All polynomials are formal and commutative" (4) |
| Formula: leaves | `Expression.constant` or `Expression.input` (a scalar or a variable) (69 to 74) | "labeled from the set $\mathbb F\cup X$" (2) | "an arbitrary affine form in the input variables at each leaf, free of charge" (4) |
| Formula: gates | `add`, `sub`, `mul`, binary (72 to 74) | $+$ or $\times$, binary (2) | binary addition, subtraction, multiplication (4) |
| Formula: size | `cost`: number of `add`, `sub`, `mul` nodes; leaves cost 0 (80 to 85); VF asks `cost` polynomially bounded (166) | "the number of non-leaf nodes" (2) | counts operation gates (4) |
| ABP: graph | rows in topological order; row 0 is the source with value 1; each later row lists edges from earlier rows; a designated sink; "A row with no incoming edges has value zero" (131 to 159) | DAG, designated source $s$ and sink $t$; value at $v$ = sum over $s$ to $v$ paths of products of labels (11) | DAG, sum over source to sink paths of products of edge labels (4) |
| ABP: labels | `Affine`: a constant plus $\sum_i c_iX_i$ (119 to 127) | "labeled from $\mathbb F\cup X$"; "In some parts of the literature, edge labels are allowed to be linear forms in $X$" (11) | affine edge labels (4) |
| ABP: size | `vertices + edgeCount` (156) | not stated on p. 11 ("polynomial-size ABPs") | vertices and edges (4) |
| Circuit | `Computes s p`: `s` gates, each `a + b`, `a - b` or `a * b` of values available before it; variables and scalars free; the output is any available value (11 to 19) | DAG, sources labeled from $\mathbb F\cup X$, gates of indegree 2 labeled $+$ or $\times$; size = number of non-source nodes (3) | binary $+,-,\times$; size counts operation gates; affine inputs free (4) |
| VP | `PFamily p ∧ ∃ s` polynomially bounded with `Computes (s n) (p n)` for all $n$ (35 to 36) | degree polynomially bounded and circuits of size at most $t(n)$, $t$ polynomially bounded (3 to 4) | polynomial-size circuits (1, 4) |
| VNP | `PFamily p`, finite witness types `W n` of polynomially bounded size, `g` in `IsVP` on variables `σ n ⊕ W n`, and `p n = ∑ y : W n → Bool` of `g n` with each witness variable replaced by the constant $1$ or $0$ (39 to 43) | $f_n(\bar x)=\sum_{y\in\{0,1\}^{m(n)}}g_n(\bar x,\bar y)$, $m$ polynomially bounded, $(g_n)\in$ VP; Valiant's first form used VF, his later form VP (5) | $f_n=\sum_{b\in\{0,1\}^{p(n)}}g_n(b,X)$, $p$ polynomially bounded, $(g_n)\in\mathsf{VP}_F$ (5) |
| Reductions | none in the class definitions | p-projections defined apart from the classes (6) | projections used in proofs, not in the class definitions |
| Exact or border | exact | exact | classes exact; lower bounds in degree-component border |
| Strict inclusion | `⊂` on `Set (PolynomialFamily F)` | (not defined there) | $\subsetneq$ |
| Duplicates in the file | `PolynomiallyBounded`, `Family`, `PFamily` are defined twice, in `Computability.VPVNP.Valiant.Project` (used by `IsVP`, `IsVNP`) and in `Computability.VPVNP` (used by `IsVF`, `IsVBP`), with the same text | | |

Differences, as facts (no judgement): formula leaves are scalars or variables in Lean and
in Mahajan, affine forms in the preprint; the Lean bound "polynomially bounded" holds
from some index on, Mahajan's for all $n$; Lean imposes the degree bound in all four
classes, Mahajan explicitly for VP (VNP via VP); Mahajan's ABP labels are scalars or
variables (with the remark on linear forms), Lean's and the preprint's are affine;
Mahajan gives no ABP size measure on p. 11; Lean families start at $n=0$, Mahajan's at
$n=1$; subtraction gates are in Lean and the preprint, not in Mahajan's formula or
circuit definition. Scout's remark: `⊂` in Mathlib means "subset and not equal"; I did
not open Mathlib.

### 5.2 What the `.json` and `lean/docs/379.md` say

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
- Not said there: anything about the binary-tree bound $n^{\Omega(\sqrt{\log\log n})}$,
  the path bound $n^{\Omega(\log\log n)}$, the determinant, the depth bound, or the
  classification (Theorem 7.1).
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

Text search in `lean/OAI/Hierarchy/` (9819 files, 1,021,691 lines) by file name and by
the names and docstrings of declarations. No `sorry` in the directory; no `axiom`
declaration (one match of the word, inside a docstring of `FlatPrices.lean`). The
type `SpectralPlacementPrices` is not defined in the directory (defined elsewhere; not
opened). "Qualitative" below means: the Lean statement excludes size $n^k$ for each
fixed $k$, or polynomial size, without the paper's exponent.

| N41 item | Counterpart found as text (declaration, file) | Remark (scout's) |
| --- | --- | --- |
| 1 Models | `HasFormula` ("At most `s` binary operation gates, with arbitrary scalar or variable leaves"), `HasABP`, `ABP.size` (`Models.lean`); `circuitModel` (`GridCircuitTransfer.lean`, from `HasCircuit`), `formulaModel` (`PathFormulaTransfer.lean`), `abpModel` (`FixedGraphABP.lean`) | formula leaves are scalars or variables, not affine forms |
| 2 Degree-component border size | `degreeModelClosure`, `DegreeBorderAtMost` (`DegreeBorder.lean`; closure over `AlgebraicClosure F`); `GraphBorderAtMost` (`FixedWitnessTransfer.lean`) | |
| 3 Projection lemma | `degreeModelClosure_projection`, `DegreeBorderAtMost.projection` (`DegreeBorderProjection.lean`): "Any bounded exact simulation of the extracted component under projection transfers the same cost bound"; `HasFormula.homogeneousComponent` (`FormulaHomogeneous.lean`); `HasFormula.project` (`FormulaProjection.lean`) | the bounds $O((s+1)(D+1)^2)$, $O((s+1)^2)$ not found by name |
| 4 Price theorem | `HomogeneousFlat`, `AllHomogeneousFlats` (`FlatPrices.lean`), used as a hypothesis; `prime_flats : UnboundedPrimeFieldFlats` (`PrimeFlats.lean`, "Prime fields admit spectral flats of unbounded dimension"); `diagonal_eq_meanWidth` (`BallWidth.lean`); `meanWidth_image_le_sqrt_card` (`BallWidth.lean`): mean width of at most $\lvert J\rvert$ points of the unit ball $\le\sqrt{2\pi}\sqrt{\lvert J\rvert}$ | the ball bound found is $\sqrt{\lvert J\rvert}$, not $\sqrt{\log(2\lvert S\rvert)}$; (iii) and (iv) not found by name in this directory |
| 5 Terminals | `equalityWireRaw_price`, `equalityWireRaw_price_antipodal` (`GraphWirePrice.lean`: "For antipodal unit endpoints the wire product attains the sum of its leg widths") | $\lVert a_C\rVert^2=\lvert\partial C\rvert$ not found by name |
| 6 One cut per summand | `cut_price_le`, `force_cut_rank` (`ForceCutRank.lean`); `hard_load_le_of_rankSumsOn` (`ForcedRankSums.lean`: "First-hit decompositions may use a different low-rank cut in every term"); `fixed_cut_family_hard` (`FixedCutFamilyForcing.lean`) | qualitative; $\log R\ge\tfrac12w\sqrt b$ not found |
| 7 Balanced slot sets | `circuit_balanced_factors` (`CircuitBalancedFactors.lean`); `balancedFamily`, `cutFactorization_of_products` (`CircuitSlotFactors.lean`); `border_circuit_slot_sums`, `border_circuit_wire_cut_sums` (`CircuitSlotBorder.lean`, docstring: rank at most $(3s+1)(d+1)$ on each balanced cut) | the Lean rank bound in the docstring is $(3s+1)(d+1)$; the paper's is $C(s+1)(d+1)^2$ |
| 8 Grid theorem | `balanced_cut` (`GridBalancedCuts.lean`); `fixed_grid_hard`, `grid_witness_of_flats` (`FixedGridCircuit.lean`); `FixedGridCircuitHardness` (`GridCircuitTransfer.lean`: for every $k$ some fixed grid size $h$ and $N$ with no border circuit of size $n^k$ for $n\ge N$); `grid_witness_separation` (`GridSeparation.lean`, under the hypothesis `GraphBorderNecessity F`) | qualitative; $q^{\Omega(\sqrt r)}$ and $n^{\Omega((\log n)^{1/12})}$ not found; `379.md` says the latter is unformalized |
| 9 Prefixes | `abp_first_cut`, `hasABP_first_cut` (`ABPFirstCut.lean`: "one summand per allowed cut and a matrix-rank bound given by the size budget", over a family of cuts that hits every order); `border_abp_wire_cut_sums` (`GraphWireFirstCut.lean`) | stated for a family of cuts, not for one cardinality $k$ |
| 10 Binary-tree theorem | `trees_eventually_not_borderABP_of_flats`, `trees_not_borderABP_of_flats`, `trees_not_isVBP_of_flats` (`TreeABPSeparation.lean`); `log_cutwidth_unbounded` (`BinaryTreeCutwidth.lean`); `BinaryTree.isVP` | qualitative; $q^{\Omega(\sqrt h)}$ not found |
| 11 Coefficient extraction at product gates | not found in the paper's form after a text search under: `Delta`, `diagonal`, `split`, `address`, `4 ^ d`, `factorial`, `(h + 1) ^`. Different decomposition found: `hasFormula_factorization` (`FormulaPartitions.lean`: "One tensor of grouped rank at most `(s+2)^24` for each surjective slot coloring"), `hasFormula_sparse_factorization`, `partition_factors` (`FormulaPartitionRank.lean`) | |
| 12 Placement of the leaves | not found after a text search under: `placement`, `Placement`, `cluster`, `scale`, `dyadic` (the hits are in other parts of the development). Related: `blockCount` ($\log_2\lvert V\rvert+1$), `connected_force_of_partition_closure` (`ConnectedFormulaForcing.lean`) | |
| 13 Short trees | `connected_formula_force`, `fixed_path_hard`, `paths_eventually_not_borderFormula_of_flats`, `paths_not_borderFormula_of_flats` (`FixedPathFormula.lean`); `exists_balanced`, `exists_balanced_cost` (`FormulaBalance.lean`); `depth` (`FormulaDepth.lean`) | qualitative; $q^{c\log d}$, $h\ge c'w\log d$ and the determinant bound not found (`det`, `determinant`: no hit in a relevant file) |
| 14 Classification | `GraphUpperBounds`, `GraphBorderNecessity` (structures), `LowDegreeGraphTheorem` (a definition: flats imply both) in `GraphClassification.lean`. No theorem in the directory concludes `GraphUpperBounds F` or `GraphBorderNecessity F` (text search of both names): they occur only as hypotheses (`GraphWitnessSeparation.lean`, `GridSeparation.lean`, `Conditional.lean`, `ConditionalGrid.lean`, `PaperBounds.lean`). Degree obstruction: not found after a search under `obstruction`, `flattening` (hits only in files `Probe*`, not read). Lemma 7.2 (minors): not found under `minor`, `Minor`; `GraphProjection.lean` has subgraph `Embedding` and `extendLabel` (the subgraph projection of Section 2) | |
| 15 Earlier work | not applicable | |

## 6. Public review since 24 Nov 2026

Searches of 13 Dec 2026: web search under "Paths, trees and grids separate Valiant's
hierarchy" (exact); "Euclidean geometry in the asymptotic spectrum of tensors"
(exact); OpenAI math repository VP VNP separation November 2026 state sum grid;
OpenAI "Paths, trees and grids" Valiant hierarchy VF VBP VP VNP preprint; OpenAI
"asymptotic spectrum" Euclidean prices "mean width" tensors preprint November 24 2026
review; blog complexity OpenAI VP VNP proof November 24 2026 hierarchy VF VBP. Also
DataCite and arXiv (section 2). The repository has issues and discussions switched off
and locks pull request conversations, so no comment thread exists there.

No published review, erratum or refereed comment of either paper found. Hits, each a
web page or a deposit, not a paper; nothing in them is "sourced" as a theorem here:

| Who, where, date | Address | What it says | Read depth |
| --- | --- | --- | --- |
| Lluis Eriksson, Zenodo deposit (from the site AIRR.SCIENCE), v1 registered 29 Nov 2026 | doi:10.5281/zenodo.24648121 (concept doi:10.5281/zenodo.24648120); supplement `github.com/lluiseriksson/openai-valiant-hierarchy-grids-certificates` (not opened) | Title: "Constructive Graph State-Sum, Isoperimetric, and Dyadic-Placement Certificates for Separating Valiant's Algebraic Hierarchy". Names the first preprint ("OpenAI's November 24, 2026 unrefereed preprint") and its Theorems 1.1, 4.1, 5.1, 6.1, 7.1; reports finite checks and Lean theorems of "core finite-dimensional ... mechanisms", "Without claiming to formalize Zariski-closed Euclidean spectral price sublevels, Gaussian mean-width tail bounds, or the excluded-grid minor theorem end-to-end" | DataCite record (title, abstract, relations) only |
| Lluis Eriksson, Zenodo deposit (AIRR.SCIENCE), v1 registered 1 Dec 2026 | doi:10.5281/zenodo.24731850 (concept doi:10.5281/zenodo.24731849) | Title begins "Sharpness, Quantitative Quadratic Stability, ... Audit of Euclidean Geometry in the Asymptotic Spectrum of Tensors". Takes the companion's "motif definitions, spectral-price monotonicity, and averaged coupling inequalities as stated inputs"; reports sharp constants for its Lemma 12.2 and an extension of its Corollary 6.2 | DataCite record only |
| Blog post "Understanding the VP ≠ VNP Proof", no byline on the page, 29 Nov 2026 | `https://daniellowengrub.com/blog/2026/11/29/vnp` | By the fetch tool's summary: cites the companion and "The matrix multiplication exponent is nine fourths", not the first preprint; reduces VP ≠ VNP to a balanced-cut bound on grid state sums; states no error or gap; does not mention VF or VBP | summary of the page by a fetch tool; not read in full by me |
| News pages, late Nov 2026 (e.g. fourweekmba.com, letsdatascience.com, zeli.app, pasqualepillitteri.it, explainx.ai) | as listed by the search engine | about the earlier manuscript "VP and VNP are different" (23 Nov) and, in one title, the companion ("OpenAI's 86-Page Tensor Paper ..."); "Reports say no human mathematician has yet reviewed" (search summary) | search-result summaries only; not opened |
| Mihai Prunescu, arXiv:2612.15716v1, 9 Dec 2026, "The permanent in the squarefree Nullsack and Knapsack polynomials" (math.CO) | arXiv | its abstract uses "The degree-component border bound for the permanent"; whether it cites either paper of this sheet: not determined | abstract only |

## 7. Seed check

### 7.1 N41, sentence by sentence

Pages are those of `paper.pdf`. "Confirmed" means the source states it (unrefereed).

| Sentence of N41 | Verdict |
| --- | --- |
| Status: "Sourced; full text of the TeX files named above." | Corrected: the seven files named are 7 of the 13 TeX files; three more are figures (`move`, `witness-cuts`, `clusters`, whose captions the draft read), three are set-up (`main`, `style`, `locators`). This sheet read all 13, `references.bib` and `paper.pdf`. N41 stays a seed until the audit |
| "Restated in my words. Nothing checked." | Confirmed as a description; nothing is checked here either |
| "The source is not refereed." | Confirmed: root README ("raw research data"); no record of refereeing found (section 6) |
| 1 "Formal commutative polynomials over a field $F$." | Confirmed, Section 2, p. 4 |
| 1 "Circuits use binary $+,-,\times$; size counts operation gates;" | Confirmed, p. 4 |
| 1 "a formula is a tree;" | Confirmed, p. 4 ("a circuit with a tree of gate occurrences") |
| 1 "every leaf may carry an arbitrary affine form at no cost." | Confirmed, p. 4. The source applies affine inputs also to circuits and ABPs (pp. 2, 9, 17) |
| 1 "Branching programs: size counts vertices and edges." | Confirmed, p. 4 |
| 1 "Intermediate degrees are unbounded." | Confirmed, p. 4 |
| 2 Degree-component border size | Confirmed, p. 5 (with "in the specified model") |
| 3 "If an affine substitution takes ... for formulas and branching programs." | Confirmed, Lemma 2.1, p. 5 (with: $f$ of degree-component border size at most $s$; "in the same model") |
| 3 "The proof extracts homogeneous components (convolution ...; interpolation ...)." | Confirmed, p. 5 (convolution for circuits; interpolation for formulas and ABPs) |
| 4 "The price theorem as quoted (`cuts.tex`, from the companion paper). Indices of a tensor are assigned to sites in a Euclidean space. There is a price $H(T)$ with:" | Confirmed, Theorem 3.1, p. 6 (finite-dimensional space; tensors over $\overline F$) |
| 4 (i) | Confirmed, p. 6 |
| 4 (ii) | Confirmed, p. 6 |
| 4 (iii) | Confirmed, p. 6, eq. (3.1) |
| 4 (iv) | Confirmed, p. 6 ("In each fixed format and placement") |
| 4 "For $S$ in the unit ball $\delta(S)=O(\sqrt{\log(2\lvert S\rvert)})$." | Confirmed, eq. (3.2), p. 6; stated after the theorem, with its own short proof |
| 5 "Each edge gets its own axis ...; its two end indices sit at the opposite unit vectors." | Confirmed, p. 7 |
| 5 "The graph tensor has price $2ew$ there." | Confirmed, p. 7 |
| 5 "$\lVert a_C\rVert^2=\lvert\partial C\rvert$." | Confirmed, eq. (3.3), p. 7 |
| 6 Lemma "One cut per summand" | Confirmed, Lemma 3.2, p. 7 |
| 7 "For a circuit of size $s$ on $d\ge2$ slots, ... at most $C(s+1)(d+1)^2$." | Confirmed, Lemma 4.2, p. 8 |
| 7 "The proof peels ... $d/3<\deg P_v\le2d/3$." | Confirmed, p. 9 |
| 8 "For the $r\times r$ grid with $r^2\le w^{1/3}$: border circuit size at least $q^{\Omega(\sqrt r)}$." | Corrected: Theorem 4.1, p. 8, also assumes $r\ge2$, and the bound holds "for all sufficiently large $q$", over every field |
| 8 "For the $n\times n$ grid with $q=n$: $n^{\Omega((\log n)^{1/12})}$." | Confirmed, Theorem 1.1, p. 2; pp. 9 to 10 |
| 9 Lemma "Prefixes of prescribed size" | Confirmed, Lemma 5.2, p. 10 (ABP of size at most $s$) |
| 10 "Complete binary tree with $h$ levels, $2^h-1\le w^{1/3}$: ... $q^{\Omega(\sqrt h)}$." | Corrected: Theorem 5.1, p. 10, holds "for all sufficiently large $q$ and $h$", over every field |
| 10 "For the family in $\mathsf{VP}$: $n^{\Omega(\sqrt{\log\log n})}$." | Confirmed, Theorem 1.1, p. 2; p. 11 |
| 11 "For a binary formula of depth $h$, $A(f)$ is a sum of at most $4^dd!(h+1)^{d-1}$ tensors." | Confirmed, Lemma 6.2, p. 12 |
| 11 "Each is the image, under one linear map per slot, of ... for every slot $v$." | Confirmed, p. 12 (an ordered full binary tree; $\ell_s$ nonnegative integers) |
| 12 Lemma "Placement of the leaves" | Confirmed, Lemma 6.3, p. 13 ($d\ge2$; $z_v$ in the terminal space; $c_0,C_0$ absolute) |
| 13 "For every tree $G$ with $2\le d\le w^{1/3}$: border formula size at least $q^{c\log d}$;" | Corrected: Theorem 6.1, p. 12, holds "for all sufficiently large $q$", over every field |
| 13 "if the closure is taken over binary circuits of depth $h$, then $h\ge c'w\log d$." | Confirmed, p. 12 |
| 13 "For the path with $q=n$: $n^{\Omega(\log\log n)}$;" | Confirmed, p. 2; p. 16 |
| 13 "the same for the determinant of order $n$." | Confirmed, p. 2; p. 16 |
| 14 Classification | Confirmed, Theorem 7.1, p. 16 (class of nonempty finite loopless multigraphs; one polynomial for every $G$ and every $q\ge2$; upper bounds exact, necessity in border sense; also a sequence form) |
| 14 "Degree obstruction: the flattening ... has rank at most the number of affine inputs, because ... from one factor." | Corrected: Section 7.1, pp. 16 to 17, bounds the rank by $\dim U$, $U$ the span of the linear parts in the variables at $v$ of the affine inputs, and says there are $O(s+1)$ inputs in each model |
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
| The source | Confirmed: exists at the named folder and commit; commit `0a7d702` is `0a7d702ba7...` of 2026-12-12; folder files unchanged since 25 Nov. Corrected: the draft did not inspect history; there is one commit of the folder (`92b516ef8e`). Its README quotations confirmed ("OpenAI", "November 24, 2026 edition"; the root README's "raw research data") |
| The companion | Confirmed: exists, same commit; same single history. This sheet read pp. 1 to 9 |
| Lean files | Confirmed: toolchain `v4.34.1`; challenge file 216 lines, imports `Mathlib` only; statement of `strict_inclusions` as quoted; `.json` names the solution module and the three axioms; formula leaves are variables or constants; 9819 files; about 1.02 million lines (1,021,691); no `sorry`, no `axiom` declaration; the scope quotations of `379.md`. Corrected: the Lean counterparts are now determined as text (section 5.3) |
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

N42, the places "Used in items ...", checked against the source's own proofs:

- Property 1 (grading by degree; truncation; scaling), "Used in items 2, 3, 7":
  confirmed for item 3 (Lemma 2.1, p. 5: components through degree $D$ by
  convolution; scaling $f_{\rm out}(tX)$) and item 7 (Lemma 4.2, p. 9: homogeneous
  components through degree $d$). Item 2 is a definition that takes "the degree-$D$
  components" (p. 5): confirmed as a use. The mathematics: not for the sheet.
- Property 2 (grading by slots; $A(f)$): the definition of $A(f)$ is on p. 5; no
  "Used in" is given in N42. Not for the sheet.
- Property 3 (product rule), "Used in item 7 ... item 9 ... item 11": confirmed as places:
  p. 9 ("the variables contributed by $P_v$ occupy some set $U$ of size $\deg P_v$",
  quoted correctly); p. 10 to 11 ("Reading the selected variables in path order gives a
  permutation of $V$"); p. 13 ("At each intervening product all variables come from
  just one child, so the unused child contributes its constant term"). Whether these
  are the product rule: not for the sheet.
- Property 4 (freeness; substitutions), "Used for all projections (items 3, 8, 10, 13,
  14)": confirmed as places: Lemma 2.1 (p. 5), pp. 9 to 10, 11, 16, and Lemma 7.2
  (p. 18) all substitute variables, constants or affine forms.
- Property 5 (infinite field and closure), "Used for interpolation and for the border
  statements": confirmed as places: p. 5 ("Over the infinite field $K$,
  interpolation"); Theorem 3.1 (4) and Lemmas 3.2, 4.2 (closure).

N46, item 1, "Item 13 says that every level costs depth $\Omega(\log q)$, for
$k\le\tfrac13\log\log q$": not found. Theorem 6.1 (p. 12) states $h\ge c'w\log d$ for a
tree on $d$ vertices with $2\le d\le w^{1/3}$; the source does not speak of levels of
matrix products or of a cost per level. With $d=2^k$ the printed bound reads
$h\ge c'wk$ and its range $k\le\tfrac13\log w=\tfrac13\log\log q$ (scout's
arithmetic; $w=\log q$). The rest of N46, item 1: not for the sheet.

## 8. Abstract against full text

- The abstract (p. 1) says "We prove that $\mathsf{VP}\ne\mathsf{VNP}$ over every
  field". The full text: the lower bounds hold for degree-component border size over
  $\overline F$ "for all sufficiently large $n$" with constants not given; the
  quantitative work is done on small graphs, $d\le(\log q)^{1/3}$, then transferred by
  projection (Theorems 4.1, 5.1, 6.1; pp. 9 to 16).
- The abstract says the grid sum "requires arithmetic circuits of size
  $n^{\Omega((\log n)^{1/12})}$". The full text's circuits allow affine inputs at no
  cost and count operation gates (p. 4).
- The abstract says "We also characterize the graph families whose state sums have
  polynomial size in each model". The full text (Theorem 7.1) requires one polynomial
  in $d+q$ for every $q\ge2$, or the sequence form at $q=n$; the necessity proof uses
  the excluded-forest and excluded-grid theorems by reference.
- The folder README says "The Lean development proves all three strict inclusions for
  the exact arithmetic classes over every field". `379.md` says the grid exponent is
  unformalized; the Lean statements found are qualitative (section 5.3), and the
  classification appears there only as a hypothesis.

## 9. Not verified

- No proof of either paper was checked. Every row of section 3 is "the source states".
- Companion: only pp. 1 to 9 read. Its proof of Theorem 1.1 (Parts I to III) and the
  rest of its 86 pages: not opened.
- Formulas: read on page images for every statement of section 3 (pp. 2, 5 to 13,
  15, 16, 18) and for the companion pp. 2, 8, 9. Taken from the TeX only, not seen on
  an image: pp. 3, 4, 14, 17, 19 to 21 of the first preprint (proof of Lemma 6.3, end
  of the necessity proof, upper bounds of Section 7.2, references).
- The Lean files were read as text only. Nothing built. Whether a Lean declaration
  states what its docstring says was not checked; section 5.3 relies on names,
  docstrings and the statements printed in sections 5.1, 5.2.
- `OAI.Computability.VPVNP.ClassSeparation`, the type `SpectralPlacementPrices`, and
  `lean/formalization.yaml`, `lean/ComparatorChallenges/README.md`: not opened.
- The two Zenodo deposits and the news pages: only registry records or search
  summaries; the blog post only through a fetch tool's summary.
- The ICALP 2022 identifier of Komarath, Pandey, Rahul, and arXiv:2411.15789 (the
  companion's reference for closure): not resolved.
- Mahajan is a survey chosen by me as the standard; other texts may differ.
