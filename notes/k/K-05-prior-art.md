# K-05. Prior art for seed S-K' (N8) and seed N9

Scout run 1 of 8 Dec 2026, before the builder run of K-05 (rule 2 of the rules added
for expedition 2). Status claimed: **sourced** for the statements of Section 2, with the
version read and the read depth per source in Section 1. The tables of Sections 3 and 4
are **the scout's comparison; status derived**. Section 5 lists sourced statements only.
Everything marked "scout's remark" or "scout's reading" is my own and is unaudited. No
proofs. Nothing here says whether N8 or N9 is correct; that is the builder's run.

Audited sheets used as given: `notes/k/K-03a-composition-table-part-1.md` (K-03a),
`notes/m/M-06-chen-et-al-2022-locality.md` (M-06, at the repository root), K-02.
Unaudited notes used, and marked so at each use: `notes/k/K-03b-composition-table-part-2.md`
(K-03b, being written by another scout; read as it stood at 23:34), `notes/k/K-04-prior-art.md`
(in revision), `notes/k/K-04-composition-form.md` (passed its first audit; status derived).

Letters. N8 and N9 as in `e2/STATE.md`: $h$ on $m$ bits, $k$ levels, $N$ the input length
of $T_{m,k}$ (K-04 builder note, Sections 1.3 to 1.5: $n(m,k)=k2^m+m^k$, $H(t)$, $H'(t)$).
$f\diamond g$ outer first. $L$ formula size in leaves, $D$ depth, as in `e2/STATE.md`.

## 0. The search

Names under which each statement was searched.

- N8 (oracle gates with a depth charge): (a) circuits whose gates compute arbitrary
  functions of bounded or medium fan-in; (b) local computation, local oracles, the
  locality barrier, localizability; (c) oracle gates charged by their fan-in in depth:
  relativized $\mathsf{NC}^1$, $\mathsf{NC}^1$ reducibility; (d) Karchmer, Wigderson games
  and top-down lower bounds with oracle gates.
- N9 (what the proved bounds charge for): (a) the proof of the cubic bound for Andreev's
  function (restriction, shrinkage, counting); (b) adversary bounds for formula size and
  their behaviour under composition; (c) composition with a random inner function, two
  random levels; (d) compositions with majority, iterated compositions; (e) limits of
  formal complexity measures.

Queries to a general web search engine, word for word, 8 Dec 2026:

- S1. `"circuits with medium fan-in" Hrubeš Rao arbitrary gates fan-in k lower bound`
- S2. `"Circuits and local computation" Yao 1989 STOC pdf`
- S3. `depth lower bound circuits with oracle gates of small fan-in "depth" charge locality barrier Karchmer-Wigderson formula depth`
- S4. `Karchmer-Wigderson game "oracle gates" OR "local oracles" depth lower bound formula depth arbitrary functions of fan-in log n each counted depth`
- S5. `NC1 reducibility oracle gate fan-in m "depth" counted "log m" Cook 1985 "A taxonomy of problems with fast parallel algorithms" Wilson relativized circuit`
- S6. `adversary bound composition formula size lower bound Laplante Lee Szegedy "composition" ADV(f∘g) = ADV(f) ADV(g) quadratic barrier formula size`
- S7. `KRW conjecture composition "random inner function" OR "inner function is random" depth formula lower bound proved two levels random functions`
- S8. `Gál Tal Trejo Nuñez "Cubic formula size lower bounds based on compositions with majority" ECCC`
- S9. `Andreev function cubic lower bound proof random restriction shrinkage what the proof uses "hard function" counting "one level" composition limits of shrinkage n^3 barrier formula size`
- S10. `"On convex complexity measures" Hrubeš Jukna Kulikov Pudlák formula size quadratic limit submodular measures`

Also: Crossref (`query.bibliographic` with the titles of Section 1; `works/<doi>` for each
DOI); doi.org content negotiation for the LIPIcs DOIs; the arXiv API and arXiv abstract
pages for every arXiv identifier below; the reference lists and related-work paragraphs
of every source opened. Earlier searches recorded in K-04-prior-art (Q13, Q14, Q15) and
in the second K-04 audit (its queries 1 and 3) are not repeated.

What the queries turned up, and what was done:

- Opened in full text (Section 1): Pich 2024; Chen and others 2022 (version of record,
  passages beyond M-06); Aehlig, Cook, Nguyen (S5); Hrubeš, Rao (S1, and Pich p. 8);
  Kardeş, Rossman (S3); Laplante, Lee, Szegedy (S6); Høyer, Lee, Špalek 2005/06 (S6);
  Gál, Tal, Trejo Nuñez (S8, S9); Chukhin, Kulikov, Mihajlin (S4, S7).
- Not opened, for the owner (Section 7): Yao 1989 (S2; the ACM file is behind a bot
  check); Cook 1985 (S5; ScienceDirect answered 403); Wilson 1985 (S5).
- Seen only as an abstract or a search display, not opened: Grewal, Kumar, arXiv
  2408.16406 v3 (S3; abstract from the arXiv API: $\mathsf{GC}^0$, $\mathsf{AC}^0$ with
  unbounded fan-in gates computing arbitrary functions inside a small Hamming ball;
  switching-lemma and polynomial-method bounds extend to it); Kumar, CCC 2023 (named in
  that abstract); Krajíček, Oliveira, arXiv 1704.06241 and Atserias, Müller, arXiv
  2503.24061 (S3; the second K-04 audit read their abstracts and found them not nearer);
  Lecomte, Ramakrishnan, Tan, arXiv 2205.02374 (S1, a search display only); Hrubeš,
  Jukna, Kulikov, Pudlák, TCS 411 (2010) 1842 to 1854 (S10, a search display only: convex
  measures are $O(n^2)$). None of these is used below as a source.

## 1. Identification, versions, read depth

Every identifier below was resolved on 8 Dec 2026 at Crossref, at doi.org (LIPIcs) or at
the arXiv API. Title, first author and year match unless said. A difference between
versions is reported only where I saw the passage in both files; otherwise "not
determined".

| Source | Versions found (identifier; date; open copy; opened) | Version read; latest open? | Differences seen | Read depth |
| --- | --- | --- | --- | --- |
| **Pich**, "Localizability of the approximation method" | arXiv 2212.09285 v1, 19 Dec 2022, the only arXiv version; open; opened (`sources/pdf/`, saved by another run at 23:30). Journal: comput. complex. 33 (2024), article 12; Crossref: doi **10.1007/s00037-024-00257-0**, online 5 Sep 2024, print Dec 2024; open (CC BY; Oxford repository copy in `sources/pdf/`); opened. **The journal file prints on p. 1 the doi 10.1007/s00037-024-00255-2** (page image), and Crossref resolves that doi to another article (Kluge, "Combinatorial refinement on circulant graphs", comput. complex. 33, article 9). The registered doi is the one found by a Crossref title search. "Manuscript received 11 December 2023" (p. 41). An author copy at `users.ox.ac.uk/~coml0742/papers/approxj.pdf` (S3 display) was not opened | Journal, the latest open version | v1 against journal (text layers): v1 Thm 1 and Thm 5 = journal Thm 1.1 and Thm 3.13, same content; "noncommutative" oracles in v1, "asymmetric" in the journal. The related-work sentence on Hrubeš and Rao (journal p. 8) is not in v1 Sect. 1.2. Other differences: not determined | Sections: pp. 1 to 12 (abstract, Sect. 1, Sect. 2 to Def. 2.1), Thm 3.7 (p. 20), Def. 3.9 to Thm 3.13 with its remark and footnote 9 (pp. 24 to 28), acknowledgements (p. 39). Pp. 1 and 28 on page images; the rest text layer |
| **Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam**, "Beyond natural proofs: hardness magnification and locality" | As M-06, Section 0.1 (audited): J. ACM 69 (4), article 25, doi 10.1145/3538391; version of record open on DSpace@MIT | Version of record (DSpace@MIT), the latest open version | As M-06 | Pages: 25:9 to 25:10 (Yao paragraph), 25:28 to 25:29 (Prop. 40, Lemmas 41, 42), 25:32 to 25:34 (Thm 48 and proof of item 2, Thm 50 and proof), 25:35 to 25:36 (Sect. 5.2.1, Thm 53). Pp. 25:32 and 25:34 on page images; the rest text layer |
| **Aehlig, Cook, Nguyen**, "Relativizing small complexity classes and their theories" | Conference: CSL 2007, LNCS, doi 10.1007/978-3-540-74915-8_29, pp. 374 to 388 (Crossref); not opened. arXiv 1204.5508 v1, 24 Apr 2012, the only arXiv version; open; opened. Journal: comput. complex. 25 (2016) 177 to 215, doi 10.1007/s00037-015-0113-8, online 29 Oct 2015 (Crossref); whether an open copy exists: not determined (not searched); not opened | arXiv v1. **The journal version is later; it was not opened** | Not determined | Sections: pp. 1 to 4 (abstract, Sect. 1, Sect. 2.1 to Def. 2), pp. 9 to 10 (Defs. 11 to 13, Lemma 12, Thm 14 with proof and the remark after it). Text layer only |
| **Hrubeš, Rao**, "Circuits with medium fan-in" | ECCC TR14-020, report and revision 1 (S1 display); the ECCC server reset the connection; not opened. Author page copy (`homes.cs.washington.edu/~anuprao/pubs/Fanin.pdf`), title page "February 17, 2014", PDF metadata 17 Feb 2014; opened. CCC 2015, LIPIcs 33, pp. 381 to 391, doi 10.4230/LIPIcs.CCC.2015.381 (doi.org: title, Hrubeš, 2015); PDF metadata 19 May 2015; opened | LIPIcs, the latest open version found | Author copy against LIPIcs (text layers): the abstract differs on depth 2: "we prove the bound of $n^{\Omega(1)}$ on the fan-in of the top gate" (2014), "layered and depth 2 ... on the number of non-input gates" (LIPIcs). Theorems 1, 3 and Prop. 7 carry the same numbers in both. Other differences: not determined | LIPIcs: abstract, Sect. 1 (pp. 381 to 383), Sect. 4.1 (p. 388). Text layer only |
| **Kardeş, Rossman**, "On top-down and local lower bounds for $\mathsf{AC}^0$ circuits" | arXiv 2609.01759 v1, 1 Sep 2026, the only version; open; opened | arXiv v1 | n/a | Abstract and pp. 1 to 2; Def. 4.1 located by a search for "local". Text layer only. Not nearer (Section 2.5) |
| **Laplante, Lee, Szegedy**, "The quantum adversary method and classical formula size lower bounds" | arXiv quant-ph/0501057 v1, 12 Jan 2005; v2, 7 Jul 2005; open; v2 opened. Conference CCC 2005: not resolved, not opened. Journal: comput. complex. 15 (2006) 163 to 196, doi 10.1007/s00037-006-0212-7 (Crossref); no open copy sought; not opened | arXiv v2, the latest open version found; the journal text is later and was not opened | Not determined | Pages: 5 (Lemma 14), 6 (Lemma 16, Cor. 17), 8 (Thm 24), 10 (Sect. 6.1 opening), 11 (Lemma 33, Cor. 34, Fig. 1), 12 (Sect. 7.1: Lemma 35 to Prop. 38). Pp. 6, 11, 12 on page images; pp. 5, 8, 10 text layer (two columns) |
| **Høyer, Lee, Špalek**, "Tight adversary bounds for composite functions" | arXiv quant-ph/0509067 v1, 9 Sep 2005; v2; v3, 11 Sep 2006; open; v3 opened. No conference or journal version found by a Crossref title search (it returned other papers of the authors) | arXiv v3 | Not determined | Pp. 1 to 3 (abstract, Sect. 1, Thm 2, Thm 3, Cor. 4). Text layer only |
| **Gál, Tal, Trejo Nuñez**, "Cubic formula size lower bounds based on compositions with majority" | ECCC TR18-160, 12 Sep 2018 (S8 display); not opened. ITCS 2019, LIPIcs 124, article 35, pp. 35:1 to 35:13, doi 10.4230/LIPIcs.ITCS.2019.35 (doi.org: title, Gál, 2019); open; opened. Journal version: not searched | LIPIcs | Not determined | Pp. 35:1 to 35:3 (abstract, introduction), 35:6 (Thm 3.1), 35:9 to 35:10 (Thm 3.2, Sect. 4, Thm 4.2 with proof), 35:12 (Sect. 5). Pp. 35:6, 35:9 on page images; the rest text layer |
| **Chukhin, Kulikov, Mihajlin**, "Toward better depth lower bounds: strong composition of XOR and a random function" | As K-04-prior-art, Section 1 (unaudited): arXiv 2410.10189 v1 to v3; STACS 2025, LIPIcs 327, doi 10.4230/LIPIcs.STACS.2025.26 (doi.org: title, Chukhin, 2025) | LIPIcs (`sources/pdf/`), as K-04-prior-art | Not compared by me | Pp. 26:3 (page image), 26:6 to 26:7 and 26:9 (text layer) |

## 2. What the sources state

Statements in my words unless quoted. Numbers and pages of the version read.

### 2.1 Pich 2024 (journal)

- Model, Sect. 2 (pp. 10 to 11): a circuit is a directed acyclic graph whose vertices are
  constants, inputs, or symmetric connectives $\circ(y_1,\dots,y_m)$ of arity $m$. **Depth
  is "the number of edges on the longest path from the output to an input or to a
  constant"**; size is the number of gates. A formula is a tree over $\neg$, binary
  $\wedge$, $\vee$; its size is the number of leaves. Footnote 7 (p. 20): asymmetric
  oracles need circuits that fix the order of inputs. Scout's reading: an oracle gate is
  a vertex like any other, so it adds 1 to the depth, as an $\wedge_a$ or $\vee_a$ gate does.
- P. 4: magnification theorems are obtained by constructing oracle upper bounds; "We refer
  to oracles with small fan-in as local oracles and to magnification theorems obtained by
  constructing oracle upper bounds as localizable magnifications."
- Theorem 3.7, item 1 (p. 20). Hypotheses: $\mathcal M$ a legitimate model of Boolean
  circuits over $\{\neg,\wedge_2,\vee_2\}$ with $\neg$ approximated by $\neg$; $f\in\mathcal
  F_n$; $\rho(f,\mathcal M)\ge s$. Conclusion: $f$ has no circuit of size $s-O(knm)$ over
  $\neg,\wedge_2,\vee_2$ with $k$ arbitrarily powerful, possibly different and asymmetric,
  oracles of arity $m$. Size only; no depth.
- Definition 3.9 (p. 24): $\rho_d(f,\mathcal M)$, the distance with approximators of
  depth-$(d-1)$ circuits and $g$ of a depth-$d$ circuit.
- Problem 3.12 (p. 27), open: is $\rho_d(f,\mathcal M)\le2^{n^{O(1/d)}}$ for each large
  $d$?
- **Theorem 3.13 (p. 28, page image; informal Theorem 1.1, p. 6).** Hypotheses:
  $\mathcal M$ a legitimate model of Boolean circuits over
  $\bigcup_{a\ge2}\{\neg,\wedge_a,\vee_a\}$ with $\neg$ approximated by $\neg$;
  $f\in\mathcal F_n$; $d\ge1$; $\rho_{d(2d+6)}(f,\mathcal M)\ge s$. Conclusion: $f$ has no
  **depth-$d$** circuit of size $s-\mathrm{poly}(kdn(2^{m/d}+1))$ over $\neg,\wedge_a,\vee_a$
  ($a\ge2$) with $k$ arbitrarily powerful, possibly different and asymmetric, oracles of
  arity $m$. The constants in $\mathrm{poly}$ are universal, independent of $d$.
  Footnote 9: the same for Razborov's asymmetric $\rho$, for monotone oracles and
  negations at the bottom.
- Remark after Theorem 3.13 (p. 28, page image): a bound against $\mathrm{poly}(n2^m)$-size
  depth-$d$ circuits gives one against polynomial-size depth-$d/3$ circuits with oracles of
  arity $m$, "because we can replace such oracles by DNFs of size $2^{O(m)}$". Theorem
  3.13 shows that even $\mathrm{poly}(n2^{m/d})$-size bounds localize. Open: size
  $\mathrm{poly}(n2^{m^{O(1/d)}})$.
- Abstract (p. 1): one cannot use the approximation method to derive an extremely strong
  constant-depth circuit lower bound "and then magnify it to an $\mathsf{NC}^1$ lower
  bound for an explicit function".
- Sect. 1.2 (p. 8): Yao 1989 "observed that some concrete monotone circuit lower bounds
  such as the lower bound of Razborov (1985a) localize". Hrubeš and Rao 2015 "considered
  the model of circuits with oracle gates of restricted fan-in and showed that some known
  lower bounds such as Nechiporuk's lower bound for formulas localize." (The second
  sentence is in the journal only.)

### 2.2 Chen and others 2022 (version of record): passages beyond M-06

M-06 (audited) records Definition 11, the barrier in prose, Prop. 40, Lemma 42, Thm 53,
Thm 48 and Thm 50 as table rows. I reread the passages below myself; those marked
"beyond M-06" are not in M-06.

- Pp. 25:9 to 25:10 (text layer): "According to Yao, a local function is one that can be
  efficiently computed using only localized processing elements. In our terminology, this
  corresponds to circuits with oracles of small fan-in." [61] argues that Razborov's
  monotone circuit-size bound for $k$-Clique and Karchmer and Wigderson's monotone formula
  size bound for ST-CONN extend to Boolean devices with monotone oracles of bounded
  fan-in. Yao is "particularly interested in lower bounds that can be extended in this
  sense (see, e.g., Sections 2 and 6 in Reference [61])".
- Prop. 40, item A3$^{\mathcal O}$ (p. 25:28), Lemma 42 (p. 25:29): as M-06, Section 3.
  Confirmed in the text layer. In the proof sketch the oracle gate at level $i$ is replaced
  by its multilinear extension, of degree at most $O_i$; each level multiplies the degree
  by $\max\{O(\log N),O_i\}$.
- Sect. 5.2.1 (p. 25:35), Thm 53 (p. 25:36): $\mathsf{AC}^0_d[O_1,\dots,O_d]$, oracle gates
  on the $i$th level ("the gates whose distance from the inputs is $i$") of fan-in at
  most $O_i$. As M-06.
- **Theorem 48 (p. 25:32, page image).** (2) (D3$^{\mathcal O}$): for $0<\beta<\varepsilon<1$,
  $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^\beta}\text{-}
  \mathsf{Formula}[N^{3-\varepsilon}]$. The sentence before the proof: "the classical
  $N^{3-o(1)}$-formula size lower bound for the Andreev's function [23, 56] localizes, even
  in the presence of a GapAND gate of bounded fan-in at the top of the formula."
- **Proof of item 2 (p. 25:33, text layer; beyond M-06).** $m=N/2$; $x$ is cut into $\log
  m$ blocks of length $m/\log m$; the index is the vector of block parities; the output is
  $y_i$. Fix $y=w$; apply a random restriction "keeping exactly one variable from each
  block alive"; with probability 0.9 a $\mathsf{GapAND}_{O(N)}\text{-}\mathcal
  O_{N^\beta}\text{-}\mathsf{Formula}[N^{1-\varepsilon}\cdot\mathrm{polylog}(N)]$ formula
  computes $f_w$ on $\log m$ bits [56]. Then a count: at most
  $2^{N^{1-\varepsilon+\beta}\cdot\mathrm{polylog}(N)}$ such oracle formulas, $2^N$ choices of
  $w$, each formula 0.8-approximates only $2^{\alpha N}$ functions on $\log m$ bits
  ($\alpha<1$); contradiction. The oracle $\mathcal O$ is fixed and does not depend on $w$.
- **Theorem 50 (p. 25:34, page image).** There is $L\in\mathsf E$ with
  $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all
  constants $\varepsilon>0$, but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$.
  "Therefore, this lower bound does not localize in the sense of Theorem 48."
- **Proof of Theorem 50 (p. 25:34, page image; beyond M-06).** $m=\log N$. $f_{\mathrm
  {hard}}\colon\{0,1\}^m\to\{0,1\}$ cannot be 0.8-computed by formulas of size
  $N^{1-\varepsilon/2}$; it is found in time $2^{O(N)}$ by enumerating all functions on $m$
  bits ("such a function exists by a simple counting argument"). $L$ cuts $x$ into $m$
  blocks of length $N/m$, forms $i=\mathrm{PARITY}(x_1)\circ\dots\circ\mathrm{PARITY}(x_m)$
  and outputs $f_{\mathrm{hard}}(i)$. Lower bound: the restriction keeping one variable
  per block alive [56] leaves a formula of size $N^{1-\varepsilon}\cdot\mathrm{polylog}(N)$
  for $f_{\mathrm{hard}}$. Upper bound: "it is easy to verify that $L\in\mathsf E$ and
  $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$"; no construction is printed.
  Scout's reading, not stated in the source: $L=f_{\mathrm{hard}}\diamond
  \mathrm{PARITY}_{N/m}$, and the oracle formula is one oracle gate of fan-in $m=\log N$
  over $m$ parity formulas.

### 2.3 Aehlig, Cook, Nguyen (arXiv v1)

- P. 2: "Following Cook [Coo85], the circuits accepting languages in relativized
  $\mathsf{NC}^1$ are those with logarithmic depth where the Boolean gates have bounded
  fanin and **an oracle gate of $m$ inputs contributes $\log(m)$ to the depths of its
  parents**."
- P. 4: "In [Coo85] the depth of an oracle gate with $m$ inputs is defined to be
  $\log(m)$." An $\mathsf{NC}^k(\alpha)$-circuit in that sense has polynomial size and
  total depth $O((\log n)^k)$ along every path; "if there is a mix of large and small
  oracle gates, the nested depth of oracle gates may not be $O((\log n)^{k-1})$".
  Definition 2 (p. 4) adds: nested depth of $\alpha$ gates $O((\log n)^{k-1})$, $\wedge,\vee$
  of fan-in 2, uniform.
- P. 3: a uniform family with nesting depth of oracle gates at most $k$ cannot compute
  correctly the $(k+1)$-fold iterate $f(f(\dots f(0)\dots))$ for all oracle functions $f$;
  "(Clearly (2) can be computed correctly by a circuit with oracle gates having nesting
  depth $(k+1)$.)" The idea is credited to Takeuti [Tak95].
- **Theorem 14 (p. 10).** Let $C$ be a circuit of depth $d$ and size less than $2^n$. If,
  for **every** oracle $\alpha$, $C(\alpha)$ computes the last bit of $f^\ell(0)$ for the
  $f\colon\{0,1\}^n\to\{0,1\}^n$ with $\alpha^{[n]}=\alpha_f$, then $\ell\le d$. The oracle
  is read through the bit graph of $f$, with $n+\log n$ inputs (Def. 13, p. 9; "$\log n$"
  is $\lceil\log_2(n+1)\rceil$, footnote 1). Remark after the proof (p. 10): the proof does
  not use what the non-oracle gates compute, as long as their value depends only on the
  input; it holds when subcircuits without oracle gates are taken as single gates.

### 2.4 Hrubeš, Rao (LIPIcs)

- Model (pp. 381 to 382): every gate has fan-in $k$ and computes an arbitrary function of
  its inputs; $C_k(f)$ is the least number of non-input gates. Depth is "the length of the
  longest path" (p. 381). No depth charge per gate is used in the results.
- Theorem 1 (p. 382): some $f\in\mathsf P$ has $C_{(1-\gamma)n}(f)\ge\Omega(\gamma\log^2n)$
  for every $\gamma>0$ and large $n$. Theorem 3 (p. 383): some $f\in\mathsf P$ has
  $L_k(f)=\Omega(n^2/(k\log n))$, $L_k$ the least number of leaves of a formula of fan-in at
  most $k$ (Nechiporuk's argument, extended).
- Proposition 7 (p. 388): if $f$ has a fan-in-2 circuit of linear size and logarithmic
  depth, then for every $\varepsilon>0$, $C_{n^\varepsilon}(f)<O(n\log(1/\varepsilon)/\log\log
  n)$; by Valiant's depth reduction.

### 2.5 Kardeş, Rossman (arXiv v1), not nearer

Abstract (p. 1): every depth-$d$, fan-in-$m$ circuit induces a $d$-round winning strategy
for Spoiler in their Chopping Game. P. 2: "Depth-$d$, fan-in-$m$ circuits for $f$ are
precisely characterized by $d$-round protocols in which each message takes at most $m$
possible values" (the Karchmer, Wigderson form for unbounded fan-in). Their "$k$-local"
games (Def. 4.1) concern Hamming balls, not oracle gates. Recorded only to close lead S3.

### 2.6 Laplante, Lee, Szegedy (arXiv v2)

- Lemma 14 (p. 5): if $\mathrm{sumPI}(g_j)\le a$ for all $j$ and $\mathrm{sumPI}(h)\le b$,
  then $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$.
- Lemma 16 (Ambainis) and **Corollary 17 (p. 6, page image)**:
  $\mathrm{sumPI}(f^d)=(\mathrm{sumPI}(f))^d$ for the $d$th iteration $f^d$ of any Boolean
  $f$.
- **Theorem 24 (Main Theorem, p. 8):** $\mathrm{sumPI}^2(f)\le\mathrm{maxPI}^2(f)\le
  CD(R_f)\le L(f)$ (the source's notation; Fig. 1, p. 11, names the middle measure
  "Rectangle partition").
- Sect. 6.1 (p. 10): the bounds of Khrapchenko's method, Koutsoupias' method and Håstad's
  lemma are at most $s_0(f)s_1(f)$. P. 11: Schürfeld showed that Khrapchenko's method
  cannot prove bounds greater than $C_0(f)C_1(f)$.
- **Lemma 33 (p. 11, page image):** for total $f$, $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$;
  for partial $f$, $\le\min\{\sqrt{nC_0(f)},\sqrt{nC_1(f)}\}$. Corollary 34:
  $\mathrm{maxPI}(f)\le\mathrm{sumPI}^4(f)$ for total $f$.
- **Theorem 36 (p. 12, page image):** for the recursive majority of three of height $h$,
  $Q_\epsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\sqrt{\epsilon(1-\epsilon)})2^h$ and
  $L^\epsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\epsilon)4^h$. Lemma 35:
  $\mathrm{sumPI}=\mathrm{maxPI}=2^h$. Proposition 37: $L(f)\le s$ implies $L(f^d)\le s^d$.
  Proposition 38: $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$.

### 2.7 Høyer, Lee, Špalek (arXiv v3)

- Theorem 2 (p. 2), credited to [Amb03, LLS06]: $\mathrm{ADV}(f^d)=\mathrm{ADV}(f)^d$.
- Theorem 3 (p. 3): for $h=f\circ(g_1,\dots,g_k)$ and any cost vector $\alpha$,
  $\mathrm{ADV}_\alpha(h)=\mathrm{ADV}_\beta(f)$ with $\beta_i=\mathrm{ADV}_{\alpha^i}(g_i)$.
  Corollary 4 (p. 3): if $a\le\mathrm{ADV}(g_i)\le b$ for all $i$, then
  $a\cdot\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le b\cdot\mathrm{ADV}(f)$. P. 3: the $g_i$ must act
  on disjoint sets of inputs.

### 2.8 Gál, Tal, Trejo Nuñez (LIPIcs)

- P. 35:2: "it is also known that Khrapchenko's method cannot give larger than quadratic
  lower bounds."
- **Theorem 3.1 (p. 35:6, page image):** for $b,m\in\mathbb N$ and non-constant
  $h\in\mathcal B_b$: $L(h\circ\mathrm{Maj}_m)\ge L(h)\cdot m^2/\mathrm{polylog}(b\cdot m)$.
  P. 35:6: the hardest functions on $b=\log n$ bits have formula complexity at least
  $\frac n{2\log\log n}$ [15]; the strategy "is standard when proving lower bounds for
  Andreev-type functions".
- Theorem 3.2 (p. 35:9, page image): the same cubic bound with $\mathrm{Maj}_m$ replaced by
  any $g_m$ that agrees with majority on the two middle slices.
- **Sect. 4.2 and Theorem 4.2 (p. 35:9, page image; proof p. 35:10, text layer).** "Since the
  composed function 'Parity of Parities' is just Parity, considering iterated compositions
  in place of Parity ... did not give new functions." For $m=n/\log n=uv$, $u,v\ge2$, and
  $f_u\in\mathcal G_u$, $g_v\in\mathcal G_v$: $L(A_n^{f_u\circ g_v})\ge n^3/\mathrm{polylog}(n)$.
  The proof applies Theorem 3.1 twice: $L(h\circ f_u)\ge L(h)u^2/\mathrm{polylog}(bu)$, then
  $L(h\circ f_u\circ g_v)\ge L(h\circ f_u)v^2/\mathrm{polylog}(b'v)$ with $b'=bu$.
- Sect. 5 (p. 35:12): the KRW conjecture "essentially states" $L(h\circ g)\ge
  \Omega(L(h)\cdot L(g))$; it is verified for parity; their bound would verify it for
  majority if $L(\mathrm{Maj}_n)=O(n^2)$; the best known upper bound is $O(n^{3.91})$.

### 2.9 Chukhin, Kulikov, Mihajlin (LIPIcs)

- **Corollary 2 (p. 26:3, page image):** with probability $1-o(1)$ over a random
  $f\colon\{0,1\}^{\log m}\to\{0,1\}$, every protocol for
  $KW_{\mathrm{XOR}_m}\circledast KW_f$ has at least $n^{3-o(1)}$ leaves, $n=m\log m$.
  Theorem 3 (p. 26:3): for every 0.49-balanced $f$ on $\log m$ bits, at least
  $n^{2-o(1)}\cdot L_{3/4}(f)$ leaves. Upper bound $3\log n$ (p. 26:3).
- P. 26:3: "it is still an open question to prove the KRW conjecture for
  $KW_{\mathrm{XOR}}\diamond KW_f$". "Many of the previous techniques work well in the regime
  where the outer function is hard and give no strong lower bounds when the outer function
  is easy". Random restrictions "do not seem to give meaningful lower bounds" for
  $KW_{\mathrm{XOR}_m}\circledast KW_f$, "as under a random restriction this composition turns
  into a XOR of a small number of variables which is easy to compute".
- P. 26:6 (text layer): by counting, a random $f\in\mathcal B_n$ has $L(f)=\Omega(2^n/\log n)$
  with probability $1-o(1)$. Lemma 9 (p. 26:7): a random $f$ is $\alpha$-balanced and hard to
  approximate with probability $1-o(1)$.

### 2.10 Taken from the audited sheets (not reread)

K-03a: Hå-1 (Håstad Thm 8.1, p. 16), Ta-1 (Tal Lemma 7.1, p. 12: $L(h\circ\oplus_m)=
\Theta(L(h)\cdot m^2)$ for every $h$), Ta-2, DM-1 (Dinur, Meir Thm 1.2: $L(f\diamond\oplus_n)
\ge L(f)L(\oplus_n)/2^{\tilde O(\sqrt{m+\log n})}$), GM-1, EI-1 (Edmonds and others Thm 1.2:
$CC(UCR_{d,k})\ge dk-O(d^2(k\log k)^{1/2})$), KM-1, KM-2; Section 3 (what each paper says is
open); Section 4 (two random levels); Section 5.3 (seed check of N9, first paragraph).
M-06: Sections 1.1, 1.2, 1.4 and the tables of Sections 3 and 4.

## 3. Table A: N8 against what is in print

**Scout's comparison. Status: derived.** Every verdict is mine. "Search" names the queries
of Section 0; "K-04 search" names Q13 to Q15 of `notes/k/K-04-prior-art.md`, Section 0.

| Part of N8 | Nearest statements in print (source, number, page) | How they differ |
| --- | --- | --- |
| A1. The model: besides fan-in-2 gates, gates computing $h$, fan-in $m$, each counted as depth $w$ | (a) Aehlig, Cook, Nguyen, pp. 2 and 4: in relativized $\mathsf{NC}^1$, following Cook 1985, "an oracle gate of $m$ inputs contributes $\log(m)$ to the depths of its parents"; Boolean gates of bounded fan-in. (b) Pich, Sect. 2, pp. 10 to 11, with Thm 3.13, p. 28: depth counts edges; oracles of arity $m$ sit in depth-$d$ circuits over $\neg,\wedge_a,\vee_a$. (c) Chen and others, Def. 11 (M-06, 1.1): oracle gates with number $q$, fan-in $\ell$, adaptivity $a$, and no depth or size charge; $\mathsf{AC}^0_d[O_1,\dots,O_d]$, p. 25:35, and Prop. 40, p. 25:28: oracle gates placed on levels (M-06, 1.4: that an oracle gate occupies one level is a scout's reading there). (d) Hrubeš, Rao, pp. 381 to 382: every gate an arbitrary function of fan-in $k$; size only | (a) is the nearest: the same depth charge $\log m$ for an oracle gate of fan-in $m$, with Boolean gates of bounded fan-in. It differs: the oracle is a language queried at every length, not one function $h$ of fan-in $m$; Cook's text itself was not opened (Section 7), so whether Cook writes $\lceil\log m\rceil$ is not determined; Aehlig, Cook, Nguyen add a bound on the nesting depth of oracle gates (Def. 2). (b), (c): unbounded fan-in gates, constant depth; an oracle gate costs the depth of one $\wedge_a$ gate (Pich, by his definition of depth; Chen, a reading). Scout's remark: that is N8's "price of an AND of $m$ bits" in a basis where an AND of $m$ bits has depth 1. (d) charges no depth. No source found that fixes one function $h$ as the oracle with charge $w=\lceil\log m\rceil$, after a search under: S1 to S5; K-04 search Q13 to Q15 |
| A2. $h^{\diamond k}$ has depth $kw$ in that model; with $w=\lceil\log m\rceil$ this is $\log(m^k)\le\log N$ | Aehlig, Cook, Nguyen, p. 3: the $(k+1)$-fold iterate $f(f(\dots f(0)\dots))$ is computed "by a circuit with oracle gates having nesting depth $(k+1)$". Chen and others, Thm 50, p. 25:34: $f_{\mathrm{hard}}\diamond\mathrm{PARITY}$ on $m=\log N$ blocks is in $\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$ (no construction printed; one oracle gate is my reading). The inequality $m^k\le N$: K-04 builder note, Sect. 1.3 ($n(m,k)=k2^m+m^k$; derived, not a source) | Aehlig, Cook, Nguyen iterate a function $\{0,1\}^n\to\{0,1\}^n$ in sequence, not the tree composition $h^{\diamond k}$; they count nesting depth, and with the charge of their p. 2 each level would add $\log$ of the fan-in (scout's remark). Chen and others treat one level and size, not depth. No source states the depth $kw$ of $h^{\diamond k}$ with $h$-gates, after a search under: S3 to S5. Scout's remark: the statement is a one-line substitution; its interest is in A3 |
| A3. Under $H(t)$ with $t(m)/\log m\to\infty$: inside an iterated composition a hardest function of $m$ bits "cannot be had at the price of an AND of $m$ bits, not even up to a constant factor" | Chen and others, Thm 50 with proof, p. 25:34: for $f_{\mathrm{hard}}\diamond\mathrm{PARITY}$ the bound above $N^{3-\varepsilon}$ comes from the formula for $f_{\mathrm{hard}}$ on $\log N$ bits, while with that function as one oracle gate of fan-in $N^{o(1)}$ the size is $N^2$. Pich, remark after Thm 3.13, p. 28: an oracle of arity $m$ costs a DNF of size $2^{O(m)}$ and a factor 3 in depth. EIRS p. 2 (as recorded in K-04-prior-art, row 5; unaudited): "to gain via composition, we need to start with a function not in $NC$". K-02: KRW hypotheses C and D. K-04-prior-art row 4 (unaudited): Meir 2020 asks $\omega(\log n)$ per composition step | Chen's Theorem 50 is the nearest in spirit: it shows, for one level and formula size, that the excess of the cubic bound over $N^2$ is exactly what an oracle gate removes. It says nothing on depth, on iterated composition, or on a comparison with an AND gate. Pich prices an oracle against constant-depth AND/OR gates, not against an AND of $m$ bits in fan-in 2. No source states $H(t)$, or any hypothesis on $D(h^{\diamond k})$, as a comparison with the price of an AND of $m$ bits, after a search under: S3 to S5, S7; K-04 search Q13, Q14 |
| A4. Consequence: a depth lower-bound method that stays valid when arbitrary gates of fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for $t(m)/\log m\to\infty$ | (a) Chen and others, Sect. 1.3, pp. 25:7 to 25:8 (M-06, 1.2): methods that "easily handle ... the presence of oracles of small fan-in, regardless of the function computed by these oracles" cannot prove the bounds A1 to D1, since oracle circuits for those problems exist unconditionally; footnote 13: whether a method avoids the barrier "is relative to a particular magnification theorem". (b) Pich, abstract, Thm 3.13, p. 28: the approximation method for depth-$d$ circuits survives $k$ oracles of arity $m$, so it cannot be combined with localizable magnification to reach $\mathsf{NC}^1$. (c) Chen and others, Prop. 40 A3$^{\mathcal O}$ with Lemma 42, pp. 25:28 to 25:29: the polynomial method survives oracle gates of fan-in $O_i$ on level $i$ of a depth-$d$ circuit, each level multiplying the degree by $\max\{O(\log N),O_i\}$; Thm 53, p. 25:36, for pseudorandom restrictions. (d) Chen and others, Thm 48 (2), pp. 25:32 to 25:33: the cubic shrinkage bound for Andreev's function survives oracle gates of fan-in $N^\beta$, $\beta<\varepsilon$; Thm 50, p. 25:34: a variant that does not survive. (e) Yao 1989 as reported by Chen and others, p. 25:9, and Pich, p. 8: monotone bounds (Razborov; Karchmer, Wigderson for ST-CONN) extend to monotone oracles of bounded fan-in. Yao not opened. (f) Hrubeš, Rao, Thm 3, p. 383: Nechiporuk's formula bound extends to fan-in-$k$ formulas (Pich p. 8 calls this a localization). (g) Aehlig, Cook, Nguyen, Thm 14, p. 10: a lower bound that holds because the oracle is arbitrary: nesting depth $\ge\ell$ for $f^\ell(0)$ | The logical form of (a) and (b) is the form of N8's consequence: a method valid in the oracle-extended model cannot separate where the extended model is cheap. They differ: (a) and (d) concern size (formulas, Formula-XOR, MCSP, Andreev), oracle fan-in $N^\varepsilon$ or $N^\beta$, and magnification frontiers, not $H(t)$; (b) and (c) concern constant depth with unbounded fan-in, and charge an oracle one level; none charges $O(\log\log N)$ for fan-in $\log N$ in fan-in-2 depth, and none speaks of iterated composition. (e) is monotone; whether Yao charges depth, and how, is not determined (not opened). (f) is size. (g) bounds oracle levels, not Boolean depth, and is for sequential iteration. No source states the consequence for depth methods and $H(t)$, after a search under: S1 to S5; K-04 search Q13 to Q15. Scout's remark: (c) and (d) are depth- and composition-adjacent instances the builder may want to cite |
| A5. Audit line of N8: "against the formal definition of the locality barrier (M-06)" | M-06, Section 1: "There is no formal definition of 'the locality barrier'". Definition 11 (p. 25:13) defines $[q,\ell,a]\text{–}\mathcal C$ with no parameter for a depth or size charge per oracle gate; how an oracle gate counts in the size or depth of $E_n$ is "not stated in the source" (M-06, 1.1) | Scout's remark, unaudited: N8's model is not an instance of Definition 11 as printed, because Definition 11 leaves the depth of an oracle gate unspecified; N8 fixes it to $w$. The charge $\log m$ is in print elsewhere (row A1 (a)). Whether N8's model can be stated as $[q,\ell,a]\text{–}\mathcal C$ with a chosen $\mathcal C$ is for the builder |

## 4. Table B: N9 against what is in print

**Scout's comparison. Status: derived.** Every verdict is mine. One row per sentence of N9,
then the audit line. K-03a (audited) already gives verdicts on sentences 1 to 4 against
Håstad 1998; they are cited, not redone.

| Sentence of N9 | Nearest statements in print (source, number, page) | How they differ |
| --- | --- | --- |
| B1. "The cubic bound for Andreev's function, which is $h\diamond\oplus$, charges for one random level." | K-03a, 5.3: Part 1.1 confirmed as a reading (Hå Sect. 8, p. 16; DM p. 18 "is exactly" $f\diamond\oplus_{n/2m}$; Ta p. 13 $A_h=h\circ\oplus_m$); "charges for one random level" not found in Håstad. Beyond K-03a: Chen and others, proof of Thm 48 (2), p. 25:33, and proof of Thm 50, p. 25:34: the bound comes from a formula of size $N^{1-\varepsilon}\cdot\mathrm{polylog}(N)$ for the hard function on $\log N$ bits, and a count; with that function as one oracle gate the size is $N^2$. Ta-1 (K-03a): $L(h\circ\oplus_m)=\Theta(L(h)\cdot m^2)$ for every $h$. Gál, Tal, Trejo Nuñez, Thm 3.1, p. 35:6: $L(h\circ\mathrm{Maj}_m)\ge L(h)m^2/\mathrm{polylog}(bm)$, with the hardest $h$ supplying $L(h)\ge n/(2\log\log n)$ | The sources charge two factors: $L(h)$ for the outer function (by counting, for a hardest $h$) and $m^2$ for the inner parity or majority (Ta-1, Thm 3.1). None uses the words "one random level". Scout's reading: the "random level" of N9 is the outer $h$, whose cost the proof obtains by counting; Chen's Theorem 50 shows that this is the factor an oracle gate removes. No source found that names the outer level as the one random level charged, after a search under: S8, S9 |
| B2. "Random restrictions turn each parity block into a literal or a constant." | K-03a, 5.3 sentence 2: **corrected** there (Håstad keeps at least one live variable per group; Tal's distribution leaves one live variable per row). Chen and others, p. 25:33 and p. 25:34: a restriction "keeping exactly one variable from each block alive" [56]. Chukhin and others, p. 26:3: under a random restriction $KW_{\mathrm{XOR}_m}\circledast KW_f$ "turns into a XOR of a small number of variables" | Scout's reading: Chen and others use Tal's distribution, under which each block becomes a literal and none a constant. The K-03a correction stands for Håstad's own restriction |
| B3. "Shrinkage bounds what is left of the formula." | K-03a, 5.3 sentence 3: **confirmed** (Håstad Thm 8.1, p. 16). Chen and others, p. 25:33: the remaining oracle formula has size $N^{1-\varepsilon}\cdot\mathrm{polylog}(N)$ with probability 0.9. Gál, Tal, Trejo Nuñez, p. 35:6: a restriction "that leaves each $\mathrm{Maj}_m$ undetermined and the resulting formula shrinks by a factor of $\Omega(m^2/\mathrm{polylog}(bm))$" | Agrees. Chen and others state it for formulas with oracle gates of fan-in $N^\beta$ |
| B4. "What is left must still compute a random function of about $\log N$ bits, and that costs by counting." | K-03a, 5.3 sentence 4: **corrected** (Håstad: "there is a function" of $\log n$ variables needing size $\Omega(n/\log\log n)$, cited from Wegener; not "random"). Chen and others, p. 25:33: a counting argument over oracle formulas and the $2^N$ tables $w$; p. 25:34: $f_{\mathrm{hard}}$ found by enumeration, it exists "by a simple counting argument". Chukhin and others, p. 26:6: a random $f$ on $n$ bits has $L(f)=\Omega(2^n/\log n)$ with probability $1-o(1)$, by counting. Gál, Tal, Trejo Nuñez, p. 35:6 | Chen and others count directly against the table in the input (Andreev) or against all functions (Theorem 50). The function is a hard one; random functions are hard with high probability by the same count (Chukhin and others). The K-03a correction stands for Håstad's text |
| B5. "The analysis session knows no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ in which $g$ is a random function or a composition." | K-03a, Section 4 (five papers): no such bound; multi-level bounds only for universal relations (EI-1: $UCR_{d,k}$; KM-2: $U_m\diamond U_n$). K-03b, Section 4 (unaudited): Wu-4, outer $U_m$, inner random $f$: $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$; FMT-1, every non-constant $f,g$: $L(f\diamond g)^{1+o(1)}\ge L(f)\,\mathrm{Adv}_s^2(g)/O(m^4)$; Me-1, some $g$, strong composition only. Beyond them: Chukhin and others, Cor. 2, p. 26:3: outer $\mathrm{XOR}_m$, **inner random** $f$ on $\log m$ bits, strong composition, $n^{3-o(1)}$ leaves. Gál, Tal, Trejo Nuñez, Thm 4.2, pp. 35:9 to 35:10: outer hardest $h$, **inner a composition** $f_u\circ g_v$ of majority-like functions, $L\ge n^3/\mathrm{polylog}(n)$; in the proof also outer $h\circ f_u$ (a composition) over inner $g_v$. Laplante and others, Cor. 17, p. 6 ($\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$) and Thm 24, p. 8 ($\mathrm{sumPI}^2\le L$); combined by me, not printed in general: $L(f^d)\ge\mathrm{sumPI}(f)^{2d}$; printed for recursive majority, Thm 36, p. 12. Høyer and others, Thm 2, Thm 3, pp. 2 to 3: exact adversary composition | All found bounds with an inner random or composed function differ from the form $D(h\diamond g)\ge D(g)+\omega(\log m)$: Wu-4 has outer $U_m$, not a function $h$; FMT-1 measures the inner function by $\mathrm{Adv}_s^2(g)$, not by $L(g)$ or $D(g)$; Chukhin and others have the outer XOR, strong composition and protocol leaves, and gain $2\log m$ over the inner $\log m$ bits (scout's remark, from their upper bound $3\log n$, p. 26:3); Gál, Tal, Trejo Nuñez gain $2\log v$ per majority-like level in $\log L$, minus a polylogarithmic factor, with a hardest $h$ on top, and measure size, not depth; scout's remark, unaudited: the adversary bounds gain at most $2\log$ of the arity per level (row B7). No source found with an outer function $h$, an inner random or composed $g$, and a depth gain $\omega(\log m)$ over $D(g)$, after a search under: S6 to S9; K-03a and K-03b sources |
| B6. "If that is right, the first open case, the atom, is two random levels." | K-03a, Section 3: Koroth, Meir, p. 48:5, name the relaxation with $g$ random, $f$ arbitrary, as sufficient and not proved, and the one with $f$ random, $g$ arbitrary as "farther from our reach"; GMWW footnote 3 (K-03a, Section 4): $D(g\diamond f)\ge\varepsilon D(g)+D(f)$ for a random outer $g$ would suffice; Dinur, Meir, p. 50: Conj. 9.3 "might be possible to prove ... for the case where $g$ is a random function"; Edmonds and others, p. 2: additivity "seems extremely difficult, even for random functions". K-03b, Section 4 (unaudited): Meir 2025, p. 5, believes Thm 1.6 holds for a random $g$, "we did not verify it". K-04-prior-art, Section 1 and row 7 (unaudited): Cook, Mertz Conj. 6.1, every $g_1$ and a 2/3 fraction of $g_2$. K-02: KRW hypothesis D (random $f$, every $g$). Chukhin and others, p. 26:3: KRW for $KW_{\mathrm{XOR}}\diamond KW_f$ is "still an open question" | The sources name random-inner and random-outer relaxations, one random level each, as open or sufficient. None names "two random levels" (random outer and random inner at once) as the least open case. No source found for that statement, after a search under: S7, S9; K-03a and K-03b sources |
| B7. Audit line of N9: "Say what adversary bounds for formula size give for $h\diamond g$." | Laplante and others: Thm 24, p. 8 ($\mathrm{sumPI}^2\le\mathrm{maxPI}^2\le L$); Lemma 14, p. 5 ($\le ab$ under composition); Cor. 17, p. 6 (exact for iterates); Lemma 33, p. 11 ($\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$ for total $f$); Thm 36, p. 12 ($4^h$ for recursive majority, against $5^h$ from above, Prop. 38). Høyer and others, Thm 3, Cor. 4, p. 3. FMT-1 (K-03b, unaudited): soft adversary of the inner function times $L$ of the outer | The sources state the pieces separately: multiplicativity (Lemma 14, Cor. 17; Thm 3, Cor. 4), the formula-size bound (Thm 24), the limit for one function (Lemma 33), and one worked case (Thm 36). No source found that states the resulting bound for $h\diamond g$ with a general outer $h$, after a search under: S6. Scout's remark, unaudited, combining Lemma 14, Thm 24 and Lemma 33: the bound $\mathrm{sumPI}^2$ for $h\diamond g$ is at most $\mathrm{sumPI}(h)^2\,\mathrm{sumPI}(g)^2\le C_0(h)C_1(h)\,\mathrm{sumPI}(g)^2$; for $h$ on $m$ bits the outer level adds at most $m^2$, a gain of at most $2\log m$ in $\log L$, so the adversary route stays at $C=2$ in the sense of N7 claim 5 |

## 5. Lower-bound methods stated to compose, or not, under $\diamond$

Sourced statements only, as the sources state them. The bound per level is the source's.
Rows from K-03b and K-04-prior-art are unaudited.

1. **Adversary bound (sumPI, maxPI, ADV).** Composes multiplicatively. Laplante and
   others, Lemma 14 (p. 5): $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$; Cor. 17 (p. 6):
   $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$. Høyer and others, Thm 2 (p. 2):
   $\mathrm{ADV}(f^d)=\mathrm{ADV}(f)^d$; Thm 3 and Cor. 4 (p. 3): exact for
   $f\circ(g_1,\dots,g_k)$ on disjoint inputs. Formula size: Laplante and others, Thm 24
   (p. 8): $\mathrm{sumPI}^2\le L$. Per level for recursive majority: factor 4 in
   $L^\epsilon$ (Thm 36, p. 12), against an upper bound factor 5 (Prop. 38). Limit:
   $\mathrm{maxPI}(f)\le\sqrt{C_0(f)C_1(f)}$ for total $f$ (Lemma 33, p. 11).
2. **Khrapchenko's method.** Limited to quadratic bounds: Gál, Tal, Trejo Nuñez, p. 35:2;
   Laplante and others, p. 11 (Schürfeld: at most $C_0(f)C_1(f)$) and Sect. 6.1, p. 10 (with
   Koutsoupias' method and Håstad's lemma: at most $s_0(f)s_1(f)$). Under composition as an
   inner measure: FMT-3 (K-03b, unaudited): $L(f\diamond g)^{1+o(1)}\ge L(f)\,\mathrm{Khr}(g)/
   O(m^4)$.
3. **Soft adversary, inner level.** FMT-1 (K-03b, unaudited): for every non-constant $f,g$,
   $L(f\diamond g)^{1+O(1/\sqrt{\log L(f\diamond g)})}\ge L(f)\,\mathrm{Adv}_s^2(g)/O(m^4)$.
4. **Shrinkage under random restrictions, with parity inside.** Composes for one inner
   level: Tal, Lemma 7.1 (Ta-1, K-03a): $L(h\circ\oplus_m)=\Theta(L(h)m^2)$; Håstad, Thm 8.1
   (Hå-1, K-03a); Dinur, Meir, Thm 1.2 (DM-1, K-03a; communication, not shrinkage). Does
   not give more by iterating parity: Gál, Tal, Trejo Nuñez, p. 35:9 ("Parity of
   Parities" is Parity). Localizes: Chen and others, Thm 48 (2), p. 25:32 (oracle fan-in
   $N^\beta$, $\beta<\varepsilon$); a variant that does not localize, Thm 50, p. 25:34.
5. **Shrinkage with majority inside.** Gál, Tal, Trejo Nuñez, Thm 3.1, p. 35:6:
   $L(h\circ\mathrm{Maj}_m)\ge L(h)m^2/\mathrm{polylog}(bm)$, every non-constant $h$; applied
   twice for two majority-like levels, Thm 4.2, pp. 35:9 to 35:10, factor
   $v^2/\mathrm{polylog}(b'v)$ for the added level.
6. **Random restrictions with an easy outer function.** Do not seem to give meaningful
   bounds for $KW_{\mathrm{XOR}_m}\circledast KW_f$: Chukhin and others, p. 26:3. Their
   method (formal complexity measures, Khrapchenko's in the opening stage, p. 26:3) gives
   $n^{2-o(1)}\cdot L_{3/4}(f)$ leaves (Thm 3).
7. **Communication, universal relation.** Edmonds and others, Thm 1.2 (EI-1, K-03a):
   $d$ levels of universal relations, $dk-O(d^2(k\log k)^{1/2})$. GMWW Thm 1.6 (GM-1),
   Koroth, Meir (KM-1, KM-2), K-03a. Wu-4 (K-03b, unaudited): $m+n-O(\sqrt m)$ for
   $U_m\diamond KW_f$, random $f$.
8. **Polynomial method with oracle gates (depth).** Chen and others, Lemma 42, p. 25:29:
   each level of a depth-$d$ oracle $\mathsf{AC}^0[\oplus]$ circuit, oracle gates included,
   multiplies the degree by $\max\{O(\log N),O_i\}$.
9. **Lifting and strong composition.** de Rezende and others; Meir 2025: see K-03b, rows
   dR and Me (unaudited). Not restated here.
10. **Oracle iteration.** Aehlig, Cook, Nguyen, Thm 14, p. 10: for all oracles, $\ell$
    sequential iterations need depth (oracle levels) at least $\ell$.

## 6. Abstract against full text

- Pich: the abstract says the approximation method's bounds are "in many cases"
  localizable. The full text qualifies it: Thm 3.7 item 1 needs few oracles (loss
  $O(knm)$); item 2 needs 0-projectivity and oracles at the bottom; Thm 3.13 needs
  $\rho_{d(2d+6)}$ and loses $\mathrm{poly}(kdn(2^{m/d}+1))$ in size.
- Hrubeš, Rao: the abstract links the model to fan-in-2 circuits of linear size and
  logarithmic depth. Prop. 7 states it for $C_{n^\varepsilon}$ with bound
  $O(n\log(1/\varepsilon)/\log\log n)$. The abstracts of the two versions differ on depth 2
  (Section 1).
- Aehlig, Cook, Nguyen: the abstract speaks of uniform circuits with nested oracle depth
  $k$ and $(k+1)$ compositions. Thm 14 is stated for any circuit of size below $2^n$ and for
  all oracles; the uniform form (Thm 18, p. 11) was not read.
- Gál, Tal, Trejo Nuñez: the abstract speaks of "iterated compositions of such functions".
  The theorem printed (Thm 4.2) treats two levels $f_u\circ g_v$; more levels are not stated
  as a theorem in the pages read.
- Chukhin and others: the abstract's depth bound $(3-o(1))\log n$ is stated in the full
  text as protocol leaves for strong composition (Cor. 2), as K-04-prior-art records.
- Chen and others: Theorem 50's upper bound is stated without construction ("easy to
  verify").
- Laplante and others; Høyer and others: abstracts not compared beyond the pages read.

## 7. Not verified, and not opened

- **For the owner (no open copy reached):** Yao, "Circuits and local computation", STOC
  1989, pp. 186 to 196, doi 10.1145/73007.73025 (Crossref: title, Yao, 1989). The ACM file
  is behind a bot check; not opened. It may be the nearest source for row A4 (e). Cook, "A
  taxonomy of problems with fast parallel algorithms", Information and Control 64 (1985)
  2 to 22, doi 10.1016/S0019-9958(85)80041-3 (Crossref): ScienceDirect answered 403; the
  depth charge of row A1 (a) is cited only through Aehlig, Cook, Nguyen. Wilson,
  "Relativized circuit complexity", JCSS 31 (1985) 169 to 181, doi
  10.1016/0022-0000(85)90040-6 (Crossref; FOCS 1983 version doi 10.1109/SFCS.1983.66): not
  opened. Aehlig, Cook, Nguyen, journal version (comput. complex. 25): not opened. Hrubeš,
  Rao, ECCC TR14-020 report and revision 1: the server reset the connection.
- The printed doi of the Pich journal file (10.1007/s00037-024-00255-2) resolves to another
  article; the registered doi is 10.1007/s00037-024-00257-0 (Section 1). Recorded, not
  explained.
- Formulas from the text layer only: Pich pp. 4, 8, 10 to 11, 20, 24, 27; Chen and others
  pp. 25:9 to 25:10, 25:28 to 25:29, 25:33, 25:35 to 25:36; Aehlig, Cook, Nguyen all pages;
  Hrubeš, Rao all pages; Laplante and others pp. 5, 8, 10; Høyer and others all pages; Gál,
  Tal, Trejo Nuñez pp. 35:2, 35:10, 35:12; Chukhin and others pp. 26:6, 26:7.
- Statements taken from K-03b and K-04-prior-art are unaudited; K-03b was still being
  written when read.
- Every scout's remark and reading, and the whole of Sections 3 and 4.
- Not judged: whether N8 or N9 is correct.
