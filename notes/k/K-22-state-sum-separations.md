# K-22. Statement sheet: the state-sum separations (repository `openai/math`)

Scout run 299 of 13 Dec 2026. Work in progress; saved after each section. Everything
marked "scout's remark" is my own reading and is unaudited.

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
  (`has_issues: false`, `has_discussions: false`). The README of the repository says
  pull request conversations are locked on opening (commit `2710f995ca`, "Lock pull
  request conversations when opened", 2026-10-12).
- Commit `0a7d702` resolves to `0a7d702ba75db81ba09de7600adeefcd637588c1`, committed
  2026-12-12T17:28:30Z (09:28:30 -08:00), message "Merge pull request #8 from
  openai/codex/update-12-12 / Add December 12 mathematics manuscripts and Lean
  formalizations". Parents `231fff3d84` and `2c4c41bc28`.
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
`sources/pdf/openai-math-0a7d702ba7/MANIFEST-K22-scout.sha256` (written by me; 9868
rows; `history.md` and `CONTENTS.md` were fetched after the manifest and are listed
in the hand-in). Nothing was built or run.

| Path in the repository | Role | sha256 (first 16) | Read |
| --- | --- | --- | --- |
| `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf` | first preprint, 21 pages; PDF metadata: CreationDate 2026-11-24 21:28:46Z, pdfTeX-1.40.25 | see manifest | full text, every page; statement pages also as page images |
| same folder, `build/*.tex` (14 files: `main`, `style`, `locators`, `intro`, `models`, `cuts`, `move`, `grid`, `tree`, `path`, `clusters`, `coda`, `witness-cuts`) and `references.bib` | its TeX | see manifest | all read in full |
| same folder, `README.md` | folder README | see manifest | full |
| `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf` | companion, 86 pages; CreationDate 2026-11-24 21:31:06Z | see manifest | pp. 1 to 9 only (abstract, Section 1, Section 2 to Lemma 2.2) |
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

(to be completed)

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
| S3a | (unnumbered) eq. (3.2) | 6 | For every finite nonempty $S$ in the unit ball, $\delta(S)=O(\sqrt{\log(2|S|)})$. | Two-line proof (union bound, tail integration) |
| S3b | (unnumbered) terminals; eqs. (3.3), (3.4) | 7 | Each edge has its own axis in $\mathbb R^e$; its two endpoint indices sit at the opposite unit vectors (signs arbitrary): $2e$ terminals. "The target price at the terminals is $H(A(Z_{G,q}))=2ew$". $a_v$ = sum of the terminal vectors of slot $v$, $a_C=\sum_{v\in C}a_v$: $\|a_C\|^2=|\partial C|$ (3.3). Moving the slots of $C$ from $0$ to $z$ changes the total distance to their terminals by at most $-\langle z,a_C\rangle+\tfrac12\|z\|^2\sum_{v\in C}\deg(v)$ (3.4). | Short argument |
| S4 | Lemma 3.2 (One cut per summand); `lem:single`, `cuts.tex` | 7 | Let $G$ have $d$ vertices and $e$ edges, $2\le d\le w^{1/3}$, $1\le e\le2d$, $w=\log q$. Fix $1\le b\le e$. Suppose $A(Z_{G,q})$ lies in the Zariski closure of sums of at most $2^d$ tensors such that for each summand there is a bipartition of slots $C\mid V(G)\setminus C$ with $|\partial C|\ge b$ across which that summand has matrix rank at most $R$. Then for all sufficiently large $w$: $\log R\ge\tfrac12w\sqrt b$. The statement does not say whether the threshold for $w$ depends on $G,b$; the proof (p. 8) says "for all sufficiently large $w$, uniformly in the given ranges". | Proof (pp. 7 to 8), via S3, S3a, S3b |
| S5 | Theorem 4.1 (Grid circuit lower bound); `thm:grid`, `grid.tex` | 8 | Let $G$ be the $r\times r$ square grid, $r\ge2$ and $r^2\le(\log q)^{1/3}$. Over every field, $Z_{G,q}$ has degree-component border circuit size at least $q^{\Omega(\sqrt r)}$ for all sufficiently large $q$. The proof ends "This proves the bound uniformly in $r$" (p. 9). Model: circuits of Section 2; border over $\overline F$. | Proof (p. 9), via S4, S6 |
| S5a | (unnumbered) transfer and membership | 9 to 10 | $q=n$, subgrid $r=\lfloor(\log n)^{1/6}\rfloor$, projection (S2) with degree $n^2$: border circuit size of $Z_{G_n,n}$ is $n^{\Omega((\log n)^{1/12})}$. $(Z_{G_n,n})_n\in\mathsf{VNP}_F$ over any field, by Boolean blocks of $\lceil\log n\rceil$ variables per edge and indicator products. | Sketch-length arguments |
| S6 | Lemma 4.2 (Balanced slot sets); `lem:balanced`, `grid.tex` | 8 | Suppose the variables are grouped into a set $V$ of $d\ge2$ slots, and a commutative arithmetic circuit of size $s$ computes $f$. Then $A(f)=\sum_{U\subseteq V,\ d/3<\lvert U\rvert\le2d/3}T_U$ with $\operatorname{rank}_{U\mid V\setminus U}(T_U)\le C(s+1)(d+1)^2$, $C$ absolute; at most $2^d$ terms. For a homogeneous target of degree $d$ and degree-component border circuit size at most $s$, the slot tensor lies in the Zariski closure of the set of such sums. | Proof (pp. 8 to 9): homogenize; peel $[f]_d=\sum_vQ_vP_v$ with $d/3<\deg P_v\le2d/3$ |
| S7 | Theorem 5.1 (Branching-program lower bound for binary trees); `thm:b`, `tree.tex` | 10 | $B_{q,h}=Z_{T_h,q}$, $T_h$ the complete binary tree with $h$ levels, $d=2^h-1$. Over every field, for all sufficiently large $q$ and $h$ such that $2^h-1\le(\log q)^{1/3}$, the degree-component border ABP size of $B_{q,h}$ is at least $q^{\Omega(\sqrt h)}$. | Proof (p. 11), via S4, S8 and the edge-isoperimetric bound of Bharadwaj and Chandran [1, Thm 1 and Cor 1], with a counting argument printed |
| S7a | (unnumbered) upper bound, transfer, determinant | 10, 11 | A circuit of size $O(dq^3)$ computes $B_{q,h}$; $(B_{n,\lfloor\log(2n)\rfloor})_n\in\mathsf{VP}_F$ (p. 10). With $q=n$, $h_0=\lfloor(\log\log n)/3\rfloor$ and S2: $s\ge n^{\Omega(\sqrt{\log\log n})}$ for the taller tree (p. 11). The same bound for the order of a matrix of affine forms representing this family by its determinant, in the border sense (p. 11). | Short arguments |
| S8 | Lemma 5.2 (Prefixes of prescribed size); `lem:prefix`, `tree.tex` | 10 | Fix $1\le k<d$. If an ABP of size at most $s$ computes $f$ on $d$ variable slots $V$, then $A(f)=\sum_{U\subset V,\ \lvert U\rvert=k}T_U$ with $\operatorname{rank}_{U\mid V\setminus U}T_U\le s$ (rank of the matrix grouping the slots of the two sides). | Proof (pp. 10 to 11) |
| S9 | Theorem 6.1 (Short trees); `thm:full-flat-graph`, `path.tex` | 12 | Let $G$ be any tree on $d$ vertices, $w=\log q$. For $2\le d\le w^{1/3}$ and all sufficiently large $q$, the degree-component border formula size of $Z_{G,q}$ is at least $q^{c\log d}$ over every field. Moreover, if $Z_{G,q}$ lies in the Zariski closure of the degree-$d$ components of outputs of depth-$h$ binary arithmetic circuits over the algebraic closure, then $h\ge c'w\log d$. $c,c'>0$ absolute. | Proof (pp. 14 to 15), via S3, S6 of section 6 (= S10, S11), and balancing of formulas [Brent] with a division-free variant printed |
| S9a | (unnumbered) range, path, determinant | 15 to 16 | "The estimate extends to $2\le d\le(\log q)^B$ for any fixed $B>1/3$, with lower bound $q^{\Omega_B(\log d)}$ on every tree in this range." With $q=n$ and projection to the first $\lfloor(\log n)^{1/3}\rfloor$ vertices: path, border formula size $n^{\Omega(\log\log n)}$. Determinant of order $n$: $q=\lfloor\sqrt n\rfloor$, $d=\lfloor(\log q)^{1/3}\rfloor$; the path polynomial is a signed minor of $I-A$ of order $(d-1)q+1\le n$; same lower bound. Upper bound: bisection gives formulas of size $q^{O(\log d)}$ (p. 12). | Sketch-length arguments |
| S10 | Lemma 6.2 (Coefficient extraction at the product gates); `lem:formula-splits`, `path.tex` | 12 | For a binary formula of depth $h$ with output $f$, $A(f)$ is an ordinary sum of at most $4^dd!(h+1)^{d-1}$ tensors. Each summand is a local linear image, one map at each slot, of $\bigotimes_{s\text{ internal}}\Delta_{B_s}(2^{\ell_s})$ for some ordered full binary tree on the slots and nonnegative integers $\ell_s$ with $\sum_{s:\,v\in B_s}\ell_s\le h$ at every leaf $v$. Here $\Delta_B(2^\ell)$ supplies one $\ell$-bit label to every slot of $B$ ($\ell=0$: all local units), and $B_s$ is the set of leaves below $s$. | Proof (pp. 12 to 13) |
| S11 | Lemma 6.3 (Placement of the leaves); `lem:formula-placement`, `path.tex` | 13 | For any ordered full binary tree $\tau$ on the $d$ slots of a connected graph $G$ with $d\ge2$, there are vectors $z_v$ in the terminal space with $\|z_v\|\le1$ such that $\sum_v\langle a_v,z_v\rangle\ge c_0\log d$ and $\delta(\{z_v:v\in B_s\})\le C_0\lvert B_s\rvert/d$ for every node $s$; $\delta$ as in S3; $c_0,C_0>0$ absolute. | Proof (pp. 13 to 14) |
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

(sections 5 to 9 to be completed)
