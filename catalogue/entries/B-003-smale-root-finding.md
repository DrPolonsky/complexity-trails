# B-003: branching in computation trees against the topology of root finding (Smale 1987)

| Field | Content |
| --- | --- |
| Setting | Problem Poly($d$): given a monic complex polynomial $f$ of degree $d$ (coefficients in real and imaginary parts) and $\varepsilon>0$, output $(z_1,\dots,z_d)$ with $\lvert z_i-\zeta_i\rvert<\varepsilon$ for each $i$, where $\zeta_1,\dots,\zeta_d$ are the roots of $f$ in some order. Inputs are restricted to $B_K=\{f:\lvert a_i\rvert\le K\}$, with $K=K(d)$ large enough to contain every $f$ whose roots lie in the unit disk. Real-number computation, not a Boolean class question |
| Code class and cost | Computation trees (§2): finite rooted trees without loops over real variables. Computation nodes apply rational maps; branch nodes test the sign of a rational function; leaves apply a rational map; all rational functions have integer coefficients; no division by zero on usable inputs. The cost is the number of branch nodes (topological complexity); computation nodes are free. Non-uniform: one tree per $d$ and $\varepsilon$ |
| Extension | A selector for a multivalued function: the relation $X\subseteq B_K\times\mathbb{C}^d$ of acceptable outputs. The tree must output an ordered $d$-tuple of approximate roots |
| Naturality | Continuity on each piece. The leaf maps are rational, hence continuous on the set of inputs that reach the leaf; the pieces are semialgebraic. The symmetric group $S(d)$ acts on outputs by reordering, and the tree must break that symmetry |
| Cost-to-structure lemma | **Theorem A** (§3). For all $\varepsilon<\varepsilon(d)$, the covering number of the restriction $\pi\colon\mathbb{C}^d-\Delta\to\mathcal{P}_d-\Sigma$ is at most the topological complexity of Poly($d$). Here $\pi$ sends a root vector to the monic polynomial with those roots, $\Delta$ is the set of vectors with two equal coordinates, $\Sigma=\pi(\Delta)$ is the discriminant variety, and the covering number of a continuous $f\colon X\to Y$ is the least $k$ such that $Y$ has an open cover $U_1,\dots,U_k$ with continuous $g_i\colon U_i\to X$, $f\circ g_i=\mathrm{id}$ (§3). The threshold is $\varepsilon(d)=\eta(d)/2$, where $\eta(d)$ separates the roots of every $f\in\pi(S)-N$, with $S$ the unit sphere in $\mathbb{C}^d$ and $N$ the neighbourhood of Lemma 4. Step that uses the cost: a tree with $k$ leaves splits $B_K$ into $k$ semialgebraic pieces $V_i$, each closed in an open set; the Tietze extension theorem extends each leaf map to an open $U_i$; snapping each output to the nearest root gives a continuous section over $U_i\cap(\pi(S)-N)$; Lemmas 1–4 (a deformation retraction of $\mathcal{P}_d-\Sigma$ onto $\pi(S)-N$, triangulability by Łojasiewicz) and the covering homotopy property carry the sections to $\mathcal{P}_d-\Sigma$. **As printed the inequality is off by one**: $k$ leaves means $k-1$ branch nodes, and the proof gives covering number $\le$ number of leaves $=$ topological complexity $+1$. The main theorem survives, because Proposition 1 is strict (see Notes) |
| Structure class | $S_b$: continuous surjections $f\colon X\to Y$ whose covering number is at most $b+1$. (For a covering map this is the Schwarz genus; from memory, not in the source.) Free of codes |
| Obstruction | **Proposition 1**: the covering number of $f$ is greater than the cup length of $K(f)=\ker(f^*\colon H^*(Y)\to H^*(X))$, for any coefficients. **Proposition 2**: with $\mathbb{Z}_2$ coefficients, $\pi^*\colon H^i(\mathcal{P}_d-\Sigma)\to H^i(\mathbb{C}^d-\Delta)$ is zero for $i>0$. **Proposition 3**: the cup length of $H^{>0}(\mathcal{P}_d-\Sigma;\mathbb{Z}_2)$ exceeds $(\log_2 d)^{2/3}$. Propositions 2 and 3 rest on Fuchs 1970 (cohomology of the braid group mod 2), cited, not proved, in the source. The invariant: cohomology classes of $\mathcal{P}_d-\Sigma$ (a $K(\pi,1)$ for the braid group) that die in the cover |
| Status | In the literature: proved (Main Theorem: for all $\varepsilon<\varepsilon(d)$, the topological complexity of Poly($d$) exceeds $(\log_2 d)^{2/3}$). Project status: **sourced** for Theorem A and Propositions 1 to 3, read in the full text of a scan; the results of Fuchs and Łojasiewicz on which they rest were not read. Not machine-checked. Not audited |
| Oracle test | The project's reading: "an oracle on strings" has no meaning for real-number trees. In its spirit: the lemma survives any added computation node that is continuous on its domain, however powerful, since the proof uses only continuity of the leaf maps on locally closed pieces. It fails for a discontinuous primitive, which is a branch in disguise. The bound measures branching, not computational power |
| Natural-proofs test | not applicable as written: there are no truth tables. Not determined in any adapted form |
| Unique-witness test | Not applicable as written. Every input off $\Sigma$ has $d!$ acceptable orderings, permuted freely by $S(d)$, so no instance has one witness. The obstruction lives in the family: it is the monodromy of the $S(d)$-covering $\pi$, not a property of one fibre. On subfamilies where the covering is trivial (for instance, polynomials with real roots, ordered by size) it vanishes. This is the scout's reading; see `notes/z/Z-01-template-test.md` |
| Cost-sensitivity test | Graded in $d$: the bound $(\log_2 d)^{2/3}$ grows with $d$, while for each $d$ a finite tree exists (an upper bound is not in this paper). Holds only for $\varepsilon<\varepsilon(d)$; $\varepsilon(d)$ is not made explicit. A bound, not a no-go. The related no-go, that Poly($d$) has no continuous global solution for $d\ge 2$, is the case of zero branches |
| Reach | Real-number computation trees with rational operations and sign tests; the source says extension to several variables is blocked by open problems in algebraic topology. No reach to Boolean circuits |
| Codes for the synthesis | Structure: continuity (continuous sections over a cover). Obstruction: cohomological, cup length of a kernel, braid group mod 2. Cluster: continuity and topology |
| Lean statement | Blocked: needs singular cohomology with relative cup products, triangulability of semialgebraic pairs, and Fuchs's computation. Whether mathlib has the first was not checked in this run. Proposition 1 alone is the natural first target |
| Sources | Smale, *On the topology of algorithms, I*, J. Complexity 3 (1987) 81–89, doi 10.1016/0885-064X(87)90021-5 (resolved at Crossref: title, author, year match). **Publisher copy not opened**: the publisher refused automated download (HTTP 403); Crossref lists an open-archive licence from 17 Jul 2013. Read instead: a scan of the journal article, pages 81–89 with the journal's header, posted on a course page at the University of Notre Dame (nsalter.science.nd.edu, teaching/braidsspring2024/smalecomplexity.pdf), file `sources/pdf/Smale-1987-topology-of-algorithms-I-JComplexity-scan-course-page.pdf`. Read depth: full text (9 pp.), through text extracted from the scan; pp. 84–86 (Theorem A, Lemmas 1–4, Propositions 1 and 2 as stated) also checked against page images. Fuchs 1970, Łojasiewicz 1964, Spanier 1966: cited by the source, not read |
| Entered by, audited by | `ledger/2026-12-07-Z-01-scout-1.md`; not audited |

## Notes

- **The off-by-one.** Theorem A says covering number $\le$ topological complexity.
  The proof covers $B_K$ by the $k$ leaf sets, and §2 says the number of leaves is the
  number of branches plus one. So the proof gives covering number $\le$ topological
  complexity $+1$. The main theorem still follows: Proposition 1 gives covering number
  $\ge$ cup length $+1$, so topological complexity $\ge$ cup length
  $>(\log_2 d)^{2/3}$. The proof of Theorem A also says the covering number "is at
  least $d$", where "at most $k$" is meant. Both readings are this scout's; an auditor
  should check them against the page images.
- **The copy.** The course-page scan is not the publisher's page, an author page or
  arXiv. The article is free on the publisher's site under its open-archive licence,
  so no paywall is involved. The owner may wish to replace the file with the
  publisher's PDF fetched in a browser.
- **Bearing on T4.** The bound is on a selector (an ordering of approximate roots), in
  a model that reads its input by arithmetic, and it is unconditional. Whether this
  counts against T4 depends on what "a model that reads its input" means for real
  computation trees. For the chair.
- **Bearing on E6.** E6 records that a symmetric selector does not exist at any cost.
  Here the analogous no-go (no continuous root selector) becomes a bound once branches
  are counted: the cost is the number of pieces needed to break the symmetry. A remedy
  of the kind test 4 asks for, by a different route: keep the object, count the pieces.
