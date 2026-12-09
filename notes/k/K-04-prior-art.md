# K-04. Prior art for seed S-K (N7) and its oracle-gate reading (N8)

Scout run of 8 Dec 2026, before the builder run (rule 2 of the rules added for
expedition 2). Status claimed: sourced for the statements of Section 2, with the read
depth per source in Section 1. The comparison table of Section 4 is the scout's
comparison; its status is derived. Everything marked "scout's remark" or "scout's
reading" is my own and is unaudited. No proofs. Nothing here says whether N7 is
correct; that is the builder's run.

The audited sheet `notes/k/K-02-karchmer-raz-wigderson-1995.md` (KRW below) is not
redone. Its Sections 2, 3 and 5 are taken as given. This note adds what later papers
and one exposition state.

## 0. The search

Names under which the statement was searched, with the terms used:

1. The weak forms of the conjecture: "KRW conjecture" with "weak version", "weak KRW
   conjecture", "suffices", "P not in NC1".
2. Truth tables as input: "multiplexor relation", "iterated multiplexor",
   "tree-evaluation function", "truth table" with "composition".
3. Iterated composition of random functions: "composition of random functions",
   "depth", "log n/log log n".
4. The per-level threshold: "omega(log n)" per level of composition; "c log n" per
   level; "3 log n" with composition; "(1+eps) log n".
5. The oracle-gate reading: "oracle gates" with "small fan-in", "depth", "locality",
   "Karchmer-Wigderson"; "Yao local computation 1989".
6. Expositions: "Mathematics and Computation" with "KRW"; "On the works of Avi
   Wigderson".

Where searched: a general web search engine (eight queries built from the terms
above); the listing pages of ECCC and arXiv; Crossref and doi.org for identifiers; the
reference lists and related-work paragraphs of every source opened.

## 1. Identification, versions, read depth

Every identifier below was resolved on 8 Dec 2026 (Crossref, or doi.org content
negotiation for the LIPIcs and arXiv DOIs). Title, first author and year match in
every case. "Read" names the version read and the pages read.

| Source | Identifier, resolved to | Versions found | Version read; read depth |
| --- | --- | --- | --- |
| Meir 2020, "Toward better depth lower bounds: two results on the multiplexor relation" | doi 10.1007/s00037-020-00194-8: computational complexity 29, issue 1, article 4, print June 2020 | ECCC TR19-120: report of 11 Sep 2019; revision 1, 25 Feb 2020; revision 2, posted 26 Mar 2023, file dated 5 May 2020 (ECCC listing page, read). Journal: not opened | ECCC revision 2, the latest open copy found. **Full text**, pp. 1 to 15, all sections and both appendices. Formulas of pp. 2, 5, 6, 13 read on page images; the rest in the text layer |
| Edmonds, Impagliazzo, Rudich, Sgall 2001, "Communication complexity towards lower bounds on circuit depth" (EIRS) | doi 10.1007/s00037-001-8195-x: computational complexity 10 (3), 210 to 246, Dec 2001 | Author copy (York), dated 8 Aug 2000, 27 pages, already in `sources/pdf/`. Journal print: not opened. Conference version (FOCS 1991, cited on p. 4 as [1]): identifier not resolved | Author copy. **Sections**: abstract and Section 1, pp. 1 to 4. Pp. 2 and 4 on page images |
| Gavinsky, Meir, Weinstein, Wigderson 2017 (GMWW) | doi 10.1137/15M1018319: SIAM J. Comput. 46 (1), 114 to 131, Jan 2017 | Journal text (IAS copy, with the SIAM running heads), in `sources/pdf/`. ECCC TR13-190, the report and revision 11, also there; not opened | Journal text. **Sections**: pp. 114 to 115 and the top of p. 116 (abstract to the heading of Section 1.1.1) and p. 118 to the top of p. 119 (Section 1.2, Remarks 1.7 to 1.9). Pp. 115 and 118 on page images |
| Mihajlin, Smal 2021, "Toward better depth lower bounds: the XOR-KRW conjecture" | doi 10.4230/LIPIcs.CCC.2021.38: LIPIcs 200, CCC 2021, 38:1 to 38:24 | Conference (LIPIcs, open). Full version ECCC TR20-116, named on p. 38:1: not opened | LIPIcs. **Sections**: 38:1 to 38:7 (Section 1.1, 1.2, start of 1.3) and the reference list (38:22, 38:23). Pp. 38:2 and 38:5 on page images |
| Koroth, Meir 2018, "Improved composition theorems for functions and relations" | doi 10.4230/LIPIcs.APPROX-RANDOM.2018.48: APPROX/RANDOM 2018, 48:1 to 48:18 | LIPIcs, in `sources/pdf/`. Other versions: not searched | LIPIcs. **Sections**: 48:1 to 48:3, 48:5 to 48:6. Text layer only |
| Meir 2025, "Toward better depth lower bounds: a KRW-like theorem for strong composition" | doi 10.1137/23M158615X: SIAM J. Comput. 54 (5), 1193 to 1240, 31 Oct 2025 | arXiv 2306.00615 v1 (1 Jun 2023) to v5 (12 Feb 2025); ECCC TR23-078 (revisions seen only in a search snippet; not opened); FOCS 2023 (footnote on p. 1; not resolved). Journal: not opened; it is later than v5 | arXiv v5, the latest open copy found. **Sections**: pp. 1 to 7 (abstract, Section 1 to the start of 1.2.2). Pp. 3 and 5 on page images |
| de Rezende, Meir, Nordström, Pitassi, Robere, "KRW composition theorems via lifting" | doi 10.1109/FOCS46700.2020.00013 (FOCS 2020, pp. 43 to 49); doi 10.1007/s00037-024-00250-7 (computational complexity 33 (1), June 2024) | arXiv 2007.02740 v1 (6 Jul 2020), v2 (27 Jan 2021), v3 (7 May 2025); ECCC TR20-099 (not opened) | arXiv v3, the latest version found. **Sections**: abstract and Section 1 up to "Motivation", pp. 1, 4 to 6. Text layer only |
| Dinur, Meir 2018, "Toward the KRW composition conjecture: cubic formula lower bounds via communication complexity" | doi 10.1007/s00037-017-0159-x: computational complexity 27 (3), 375 to 462, Sep 2018 | ECCC TR16-035, the report and revision 2 (26 Jan 2017), CCC 2016 LIPIcs, all in `sources/pdf/`. Journal: not opened | ECCC revision 2. **Sections**: pp. 1 to 4 (abstract, Section 1 to 1.1) and the opening of Section 9 (pp. 48 to 49). Text layer only |
| Barak, Kalai, Raz, Vadhan, Vishnoi 2023, "On the works of Avi Wigderson" (BKRVV) | arXiv 2307.09524 (doi 10.48550/arXiv.2307.09524) | v1 only (18 Jul 2023) | v1. **Sections**: Section 4.6, pp. 64 to 65. P. 64 on a page image |
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam 2022, "Beyond natural proofs: hardness magnification and locality" | doi 10.1145/3538391: J. ACM 69 (4), Aug 2022 | Accepted manuscript (WRAP 170343) and arXiv 1911.08297 v1, both in `sources/pdf/`. Journal print: not opened | Accepted manuscript. **Sections**: abstract (printed p. 1) and the passage on the locality barrier with Theorem 2 and the paragraph on Yao (printed pp. 8 to 10; PDF pp. 9 to 11, the PDF has a cover page). Text layer only |
| Chukhin, Kulikov, Mihajlin 2025, "Toward better depth lower bounds: strong composition of XOR and a random function" | doi 10.4230/LIPIcs.STACS.2025.26: STACS 2025, 26:1 to 26:15 | LIPIcs only; other versions not searched | LIPIcs. **Sections**: 26:1 to 26:3. Text layer only |

## 2. What the sources state

For each source: the form of the conjecture, the weaker forms said to suffice for
$\mathsf P\not\subseteq\mathsf{NC}^1$, any function with truth tables in the input,
any per-level threshold, and the credits. Letters are the source's own. Where a
source's outer and inner letters differ from N4, I say so.

### 2.1 Meir 2020, ECCC revision 2

- **Depth** (p. 1): $D(f)$ is the least depth of a circuit with fan-in 2. The gate set
  and the place of negations: not stated in the source.
- **Conjecture 1.1** (p. 1). For non-constant $f\colon\{0,1\}^m\to\{0,1\}$ and
  $g\colon\{0,1\}^n\to\{0,1\}$: $D(f\diamond g)\approx D(f)+D(g)$. Outer $f$ on $m$
  bits, inner $g$ on $n$ bits. "$\approx$" is not defined.
- **The function $F$** (p. 2, Equation (2)). $F\colon\{0,1\}^{2N}\to\{0,1\}$ takes the
  truth table of $f\colon\{0,1\}^{\log N}\to\{0,1\}$ and $\bar x\in\{0,1\}^N$, and
  returns $(f\diamond\dots\diamond f)(\bar x)$ with $\log N/\log\log N$ copies of $f$.
  One table, used at every level. The text notes $(\log N)^{\log N/\log\log N}=N$.
  Claim on p. 2: fix $f$ (non-explicit) of maximal depth, about $\log N$; then the
  conjecture gives $D(F)=D(f\diamond\dots\diamond f)\approx\frac{\log N}{\log\log N}D(f)
  \approx\frac{\log^2N}{\log\log N}$. Integrality of $\log N$ and of the number of
  levels: not stated in the source. Credit: "Karchmer et. al. [KRW95] observed" (p. 2).
- **$\mathrm{MUX}_n$** (p. 3). Alice gets $f\colon\{0,1\}^n\to\{0,1\}$ and
  $x\in f^{-1}(1)$; Bob gets the same $f$ and $y\in f^{-1}(0)$; they must find $i$
  with $x_i\ne y_i$. Credit: Edmonds and others [EIRS01], who view it as a "single
  level" version of $F$ (p. 3). Footnote 5 (p. 3): the approach of bounding $F$
  directly was suggested by [EIRS01] and independently by Karchmer (see [HW93]).
  Bounds stated on p. 3: $C(\mathrm{MUX}_n)\le n+2$ [TZ97];
  $C(\mathrm{MUX}_n)\ge n-\log\log n+\Theta(1)$, by fixing $f$ of maximal depth.
- **Definition 2.1** (p. 4): $f\diamond\mathrm{MUX}_n$. Both players get the same
  $g_1,\dots,g_m\colon\{0,1\}^n\to\{0,1\}$; Alice gets $x_1,\dots,x_m$, Bob
  $y_1,\dots,y_m$, with $a=(g_i(x_i))_i\in f^{-1}(1)$ and $b=(g_i(y_i))_i\in
  f^{-1}(0)$; they must find $(i,j)$ with $(x_i)_j\ne(y_i)_j$. Upper bound (p. 4):
  $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$.
- **Conjecture 2.2** (p. 5). For every non-constant $f$ on $m$ bits and every
  $n\in\mathbb N$: $C(f\diamond\mathrm{MUX}_n)\ge C(KW_f)+n-O(\log\log n)$.
- **Conjecture 2.3** (p. 5), "weak". For every $f\colon\{0,1\}^m\to\{0,1\}$ (the word
  "non-constant" is absent here) and $n\in\mathbb N$:
  $C(f\diamond\mathrm{MUX}_n)\ge C(KW_f)+\omega(\log n)$. The source says it suffices
  "for the purpose of separating $\mathsf{NC}^1$ and $\mathsf P$" in the sense of the
  discussion below it, and then (p. 5): it believes that Conjecture 2.3 implies
  $\mathsf P\not\subseteq\mathsf{NC}^1$ but does not know how to prove that implication.
- **Definition 2.4 and Equation (3)** (p. 5). Alternating protocols; for every $h$ on
  $k$ bits, $C(KW_h)\le C_{\mathrm{ALT}}(KW_h)\le2C(KW_h)$.
- **Conjecture 2.5** (p. 5). For every non-constant $f$ on $m$ bits and $n\in\mathbb N$:
  $C_{\mathrm{ALT}}(f\diamond\mathrm{MUX})\ge C_{\mathrm{ALT}}(KW_f)+\omega(\log n)$.
  Footnote 9 (p. 5): it does not follow from Conjecture 2.3 through Equation (3),
  since a factor 2 cannot be lost.
- **Theorem 2.6** (p. 5; proof p. 8). Conjecture 2.5 implies
  $\mathsf P\not\subseteq\mathsf{NC}^1$.
- **Notation 2.7** (p. 6): $f\circ(g_1,\dots,g_m)(x_1,\dots,x_m)=f(g_1(x_1),\dots,
  g_m(x_m))$.
- **Conjecture 2.8** (p. 6), "weak version of the KRW conjecture". For every
  non-constant $f\colon\{0,1\}^m\to\{0,1\}$ and every $n\in\mathbb N$ there exist
  $g_1,\dots,g_m\colon\{0,1\}^n\to\{0,1\}$ with
  $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\omega(\log n)$. Quantifiers in the
  source's order: $\forall f\ \forall n\ \exists g_1,\dots,g_m$. The meaning of
  $\omega(\log n)$ inside a statement for each $n$ is fixed only in Appendix A (below).
- **Proposition 2.9** (p. 6). Conjecture 2.8 implies $\mathsf P\not\subseteq
  \mathsf{NC}^1$. Credit (p. 6): "a simple variant of the argument of [KRW95] and other
  folklore arguments". P. 6 also says Conjecture 2.8 follows from Conjecture 1.1 by
  taking $g_1=\dots=g_m$ a hard function from a counting argument.
- **Section 2.1** (pp. 6 to 7): the argument from Conjecture 2.3 to 2.8 is flawed: in
  the protocol built for $f\diamond\mathrm{MUX}$ the speaking order depends on
  $g_1,\dots,g_m$, which an outside observer does not know. Credit: pointed out by
  Russell Impagliazzo and Ivan Mihajlin (p. 7); related to Hoover and others [HIMS18].
  The repair with alternating protocols is credited to Avishay Tal (footnote 7, p. 3;
  Section 2.2, pp. 7 to 8). **Conjecture 2.12 and Proposition 2.13** (p. 8): the same
  with $C_{\mathrm{ALT}}$.
- **Section 4** (p. 12), open problems: the analogue for the universal relation,
  $C(U\diamond\mathrm{MUX})\ge m+\omega(\log n)$, and a monotone analogue with
  $C(mKW_f)+\omega(\log n)$. The source notes that proving either would not imply
  circuit lower bounds beyond those already known.
- **Appendix A** (pp. 12 to 13), proof of Proposition 2.9. It fixes $\alpha\colon
  \mathbb N\to\mathbb N$ with $\alpha(n)=\omega(\log n)$ such that Equation (4),
  $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\alpha(n)$, holds (p. 13; Equation (4) is
  the restatement of Conjecture 2.8 on p. 12).
  - **Definition A.1** (p. 13). $T_{n,d}$ is the perfect $n$-ary tree of height $d$.
    $\mathit{IMUX}_{n,d}$ takes a bit at every leaf and a function
    $h_v\colon\{0,1\}^n\to\{0,1\}$ at every internal node $v$, and returns the value
    of the root. Credit: the "iterated multiplexor function" of [EIRS01], "(a.k.a. the
    'tree-evaluation function')". Input length
    $N=n^d+\frac{n^d-1}{n-1}\cdot2^n=\Theta(n^{d-1}\cdot2^n)$. One table per internal
    node.
  - Parameters (p. 13): $d-1=n/\log n$ gives $N=\Theta(2^{2n})$ and
    $C(KW_{\mathit{IMUX}_{n,d}})\ge\frac{n}{\log n}\alpha(n)=\omega(n)=\omega(\log N)$.
    The source: "$\mathit{IMUX}_{n,d}$ is a function in $\mathbf P$ with
    super-logarithmic depth complexity". No circuit construction or size bound is
    given. Uniformity of $\mathsf{NC}^1$: not stated in the source.
  - **Proposition A.2** (p. 13). Assuming Conjecture 2.8: for every $n,d\in\mathbb N$
    there is a labelling $L$ of the internal nodes of $T_{n,d}$ with
    $C(KW_{\mathit{IMUX}_{n,d}[L]})\ge(d-1)\alpha(n)$, where $[L]$ means the labels
    are hard-wired. Proof by induction on $d$: Conjecture 2.8 is applied with
    $f=\mathit{IMUX}_{n,d}[L_d]$ (outer, $m=n^d$ bits) and gives $g_1,\dots,g_m$ for the
    $n^d$ added nodes at depth $d$.
  - Scout's remarks on Appendix A: (a) each induction step adds a level at the bottom
    of the tree, as inner functions; (b) the proof does not check that
    $\mathit{IMUX}_{n,d}[L_d]$ is non-constant, which Conjecture 2.8 requires; (c) the
    symbol $C(KW_{F_d})$ on p. 13 is not defined in the text;
    $\mathit{IMUX}_{n,d}[L_d]$ fits.
- **Numbering across versions.** Meir 2025 (p. 3) cites "[Mei20, Prop. 2.10]" for the
  folklore implication. In revision 2 the matching statement is Proposition 2.9. Which
  version numbers it 2.10: not determined (the journal text was not opened).

### 2.2 Edmonds, Impagliazzo, Rudich, Sgall, author copy of 8 Aug 2000

- **Depth** (p. 1): circuit depth over the basis $\wedge,\vee,\neg$, through the
  Karchmer and Wigderson game. The abstract says "(bounded fan-in) circuit".
- **Abstract** (p. 1). KRW 1991 discuss $n$-bit functions built by composing up to
  $d=\log n/\log\log n$ levels of $k=\log n$-bit functions; any such function is in
  $\mathsf{AC}^1$; KRW conjecture that depth is additive under composition, which
  would give depth $\Omega(dk)=\Omega(\log^2n/\log\log n)$ "for this problem" and
  separate $\mathsf{AC}^1$ from $\mathsf{NC}^1$.
- **The Iterated Multiplexor** (p. 2). Parameters $k,d$, "for optimal results"
  $k=\log n$ and $d=\log n/\log\log n$. A complete ordered $k$-ary tree of depth
  $d+1$ (root at depth 1). The $k^d$ leaves carry input bits. Every interior node
  carries $2^k$ input bits, read as a function $\{0,1\}^k\to\{0,1\}$. Output: the
  induced bit of the root. Input length $k^d+2^k\sum_{i=0}^{d-1}k^i\in O(n^2)$. It
  "can easily be seen to be in $\mathsf{AC}^1$" (p. 2); no construction. One table per
  node. Credit: KRW [4], who "sketched a plan of attack" (p. 1).
- P. 2: if the functions are fixed and equal on each level, the Iterated Multiplexor
  becomes a composition $f_1(f_2(f_3(\cdot)))$, illustrated for $d=3$.
- P. 2: "To prove an $\Omega(\log^2n/\log\log n)$ depth lower bound for the Iterated
  Multiplexor function, it suffices to prove that" depth is roughly additive under
  composition; random $k$-bit functions need depth $k-o(k)$, so $d$ levels should need
  about $dk$.
- P. 2: parity example. $d$ nested parities on $n$ bits are parity on $n^d$ bits, of
  depth about $d(2\log n)$; the source concludes that to gain by composition one must
  start with a function not in $\mathsf{NC}$, and that the Iterated Multiplexor avoids
  this by composing arbitrary functions on $O(\log n)$ bits.
- **Definition 1.1** (pp. 3 to 4): the Universal Composition Relation
  $\mathrm{UCR}_{d,k}$. **Theorem 1.2** (p. 4):
  $CC(\mathrm{UCR}_{d,k})\ge dk-O(d^2(k\log k)^{1/2})$, "almost tight" for
  $d=o((k/\log k)^{1/2})$.
- P. 4: if the bound of Theorem 1.2 were proved for the Iterated Multiplexor, setting
  $d=\varepsilon(k/\log k)^{1/2}$ would give depth
  $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$.
- P. 4: Håstad and Wigderson [3] proved $dk-2^{O(d)}$ for $\mathrm{UCR}_{d,k}$;
  "even if extended to the actual composition of functions, this would give a depth
  bound of at most $\Omega(\log n\log\log n)$".
- Scout's remark: the two passages of p. 4 compute what a bound with a given loss per
  level gives for the Iterated Multiplexor. The source states no per-level threshold.

### 2.3 Gavinsky, Meir, Weinstein, Wigderson 2017

- **Definition 1.1** (p. 115): $(g\diamond f)(x_1,\dots,x_m)=g(f(x_1),\dots,f(x_m))$
  with $f$ on $n$ bits and $g$ on $m$ bits. Here $g$ is the outer function.
- **Definition 1.2** (p. 115): $D(f)$ is the least depth of a circuit of fan-in 2 with
  AND, OR and NOT gates. Footnote 1: all circuits have constant fan-in. Footnote 2:
  $\mathsf{NC}^1$ always means non-uniform $\mathsf{NC}^1$.
- **Conjecture 1.3** (p. 115). For non-constant $f,g$: $D(g\diamond f)\approx
  D(g)+D(f)$.
- P. 115: KRW showed the conjecture could prove $\mathsf P\not\subseteq\mathsf{NC}^1$:
  "apply $O(\log n)$ compositions" of a random $f\colon\{0,1\}^{\log n}\to\{0,1\}$,
  get a function on $n$ bits, computable in polynomial time, of depth
  $\tilde\Omega(\log^2n)$; a random function on $\log n$ bits has depth
  $\log n-o(\log n)$ and "can be described explicitly using $n$ bits". Footnote 4:
  the argument does not seem to fall into the natural-proofs framework, as it lacks
  largeness. Scout's remark: the number of compositions is printed as $O(\log n)$;
  the passage does not say how this fits $n$ input bits.
- **Footnote 3** (p. 115). "$\approx$" is left vague. Either of (i)
  $D(g\diamond f)\ge\varepsilon\cdot D(g)+D(f)$ or (ii) $D(g\diamond f)\ge
  D(g)+\varepsilon\cdot D(f)$ would imply $\mathsf P\not\subseteq\mathsf{NC}^1$; it is
  also sufficient to prove (i) for a random $g$ (the outer function) or (ii) for a
  random $f$ (the inner function). Quantifiers over $\varepsilon$, $f$, $g$: not stated
  in the source.
- **Remark 1.7** (p. 118). In the target application, $\mathsf P\not\subseteq
  \mathsf{NC}^1$, the parameters can be chosen with $m\ll n$ (outer arity much below
  inner arity), so the loss $O(1+\frac mn)\cdot\log m$ of Theorem 1.6 matters little.
  Theorem 1.6 (p. 118): for non-constant $g$ on $m$ bits,
  $C(R_{g\diamond U_n})\ge\log L(g)+n-O(1+\frac mn)\cdot\log m$. Recorded for K-03a.
- No per-level threshold of the kind of N7 claims 4 or 5 in the pages read.

### 2.4 Mihajlin, Smal 2021

- **Depth** (p. 38:2): $D(f)$ is the least depth of a De Morgan formula.
- **Conjecture 2** (p. 38:2): for non-constant $f$ on $m$ bits, $g$ on $n$ bits,
  $D(f\diamond g)\approx D(f)+D(g)$.
- **The function $h$** (p. 38:2). $h\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$ reads
  its left argument as the truth table of $f\colon\{0,1\}^{\log n}\to\{0,1\}$ and
  returns $(f\diamond\dots\diamond f)(x)$ with $\log n/\log\log n$ copies. $h\in\mathsf
  P$, "not hard to see". With $\tilde f$ of maximal depth, about $\log n$ by Shannon's
  counting, the conjecture gives depth about $\log n\cdot(\log n/\log\log n)=
  \omega(\log n)$; "Any formula for $h$ must compute $\tilde f\diamond\cdots\diamond
  \tilde f$ if we hard-wire $f=\tilde f$ in it", so $h\notin\mathsf{NC}^1$. The proof
  "would work even assuming some weaker version", such as $D(f\diamond g)\ge
  D(f)+\epsilon\cdot D(g)$ or $D(f\diamond g)\ge\epsilon\cdot D(f)+D(g)$ for some
  $\epsilon>0$. Credit: KRW [10]. One table for every level.
- **Definitions 6 and 7** (p. 38:4): the multiplexer function $M_n(f,x)=f(x)$ and the
  same-function game $\mathrm{MUX}_n$, credited to EIRS [4]. For how a bound on the
  composition of $KW_f$ with $\mathrm{MUX}$ would separate $\mathsf P$ and
  $\mathsf{NC}^1$: "see [15]" (Meir 2020), "independently proved by Russell
  Impagliazzo" (p. 38:4).
- **Theorem 9** (p. 38:4): for $n\ge6\log m$ and non-constant $f$ on $m$ bits,
  $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$.
- **Conjecture 11** (p. 38:5), XOR-KRW: there are $m\in\mathbb N$ and $\epsilon>0$
  such that for all $n,k$ with $k\mid n$ and every non-constant $f\colon\{0,1\}^n\to
  \{0,1\}$ there is $g\colon\{0,1\}^k\to\{0,1\}^k$ with $D(f\boxplus_mg)\ge
  D(f)+\epsilon k$ ($\boxplus_m$ is the XOR-composition of Definition 10, p. 38:4).
- **Theorem 12** (p. 38:5): Conjecture 11 implies $\mathsf P\ne\mathsf{NC}^1$. Proof:
  $f$ any non-constant function on $\log n$ bits;
  $h_t(x,g_1,\dots,g_t)=(f\boxplus_mg_1\boxplus_m\cdots\boxplus_mg_t)(x)$ with
  $x\in\{0,1\}^{m^t\log n}$ and $g_i\colon\{0,1\}^{\log n}\to\{0,1\}^{\log n}$ given in
  the input ($n\log n$ bits each). Then $D(h_t)\ge\epsilon t\log n-O(t)$; $t=\log n$
  gives $\epsilon\log^2n-O(\log n)$, input length $N=n^{O(1)}$, so
  $\Omega(\log^2N)$; $h_{\log n}$ is computable "in a natural way in $\mathbf P$".
  Credit: "Using the ideas from [10]" (KRW). Scout's remark: one table per level is in
  the input; the cost per level is linear in the arity $\log n$.

### 2.5 Koroth, Meir 2018

- **Depth** (p. 48:2): least depth of a circuit of AND, OR, NOT gates of fan-in 2.
  **Conjecture 2** (p. 48:2): KRW, $D(f\diamond g)\approx D(f)+D(g)$; footnote 3:
  "$\approx$" left vague, several weaker definitions would still imply the separation.
- **Motivation** (p. 48:5). To obtain $\mathsf P\not\subseteq\mathsf{NC}^1$ it
  suffices to prove a relaxed variant with $g$ (inner) random and $f$ (outer)
  arbitrary; deriving the separation from it needs bounds meaningful for $m=n^{\omega(1)}$
  ($m$ outer arity, $n$ inner arity); the bound of [GMWW] is not meaningful for
  $m\ge n^2$, theirs (Theorem 8) is meaningful for $m=o(2^n)$. The other relaxation,
  $f$ random and $g$ arbitrary, also implies $\mathsf P\ne\mathsf{NC}^1$ but "seems
  farther from our reach", since nothing is known on $KW_{U_m\diamond g}$ for arbitrary
  $g$.
- Scout's remark: GMWW Remark 1.7 asks $m\ll n$ and Koroth and Meir ask
  $m=n^{\omega(1)}$. Koroth and Meir's own text ties the regimes to which side is
  random; neither source states the comparison.

### 2.6 Meir 2025, arXiv v5

- **Depth** (p. 3): least depth of a circuit with fan-in 2. **Conjecture 1.1** (p. 3),
  as in Meir 2020. P. 3: "$\approx$" is "intentionally left vague", many variants imply
  the separation, in particular one that holds only for some hard $g$.
- **Conjecture 1.2** (p. 3), weak KRW: for every non-constant
  $f\colon\{0,1\}^m\to\{0,1\}$ and every $n\in\mathbb N$ there is
  $g\colon\{0,1\}^n\to\{0,1\}$ with $D(f\diamond g)\ge D(f)+n-O(\log(m\cdot n))$.
- **Proposition 1.3** (p. 3), "folklore, see, e.g., [Mei20, Prop. 2.10]": the weak
  KRW conjecture implies $\mathsf P\not\subseteq\mathsf{NC}^1$. No proof in the
  passage. Scout's remark: the loss $O(\log(m\cdot n))$ grows with the outer arity
  $m$; the version of Meir 2020 read here states its weak form with $\omega(\log n)$
  and no $m$ (Conjecture 2.8). How the loss is handled in an iteration is not shown in
  the pages read.
- **Theorem 1.6** (p. 5), informal; formal version Theorem 3.1, not read. There is
  $\gamma>0.04$ such that for every non-constant $f$ on $m$ bits and every $n$ there is
  $g$ on $n$ bits with $CC(KW_f\circledast KW_g)\ge CC(KW_f)+n-(1-\gamma)m-
  O(\log(m\cdot n))$; $\circledast$ is the strong composition of Definition 1.5 (p. 5).
- **Remarks after Theorem 1.6** (p. 5). Strong composition is not a KW relation, so
  the theorem gives no depth bound. If it held for standard composition, it would give
  a depth lower bound of $3.04\cdot\log n$, above the present record, but "not be
  strong enough to imply $\mathsf P\not\subseteq\mathsf{NC}^1$". How $3.04$ is
  computed is not stated in the passage.
- P. 6 (text layer): the composition theorem of Filmus, Meir, Tal [FMT21] does not
  give the weak KRW conjecture, since the only $g$ meeting its condition have
  $D(g)\le2\log n$.
- P. 7 (text layer): "Multiple works have observed that lower bounds for such
  multiplexor composition problems can be used to derive depth lower bounds (see,
  e.g., [EIRS91, HW93, Mei20])". Observation credited to Mihajlin and Smal [MS21]: for
  every $f$ on $m$ bits and every $n$ there is $g$ on $n$ bits with
  $CC(KW_f\diamond KW_g)\ge CC^{\mathrm{phd}}(KW_f\diamond\mathrm{MUX}_n)-
  O(\log(m\cdot n))$, phd meaning partially half-duplex protocols.

### 2.7 de Rezende, Meir, Nordström, Pitassi, Robere, arXiv v3

- **Depth** (p. 4): least depth of a circuit with fan-in 2. **Conjecture 1.1**
  (p. 4), as above; "$\approx$" "intentionally left vague, since there are many
  variants that would imply the separation". P. 4: KRW also used the approach for an
  alternative proof of the monotone separation.
- P. 5: Meir [Mei20] observed that it suffices to prove a version with $KW_g$ replaced
  by the multiplexor relation of [EIRS01]: a variant for $KW_f\diamond\mathrm{MUX}$
  for every non-constant $f$ gives $\mathsf P\not\subseteq\mathsf{NC}^1$.
- No truth-table function and no per-level threshold in the pages read.

### 2.8 Dinur, Meir, ECCC revision 2

- P. 3: the KRW conjecture "says roughly that $L(f\diamond g)\approx L(f)\cdot L(g)$";
  footnote 2: KRW stated it for depth; the size form is from [GMWW14]. It implies
  super-polynomial formula lower bounds for an explicit function [KRW95].
- Section 9 (p. 48): for the composition $U\diamond g$, a bound
  $C(U\diamond g)\ge m+C(KW_g)-\tilde O(\sqrt m)$ "would have been sufficiently good
  for our purposes".
- No truth-table function and no per-level threshold in the pages read.

### 2.9 Barak, Kalai, Raz, Vadhan, Vishnoi 2023, Section 4.6

- Pp. 64 to 65. $k=\log n$, with $\log\log n$ assumed integral. A random
  $f\colon\{0,1\}^k\to\{0,1\}$ has, by counting, say $D(f)\ge k/2$ with high
  probability; $D$ is "circuit depth", no basis stated.
- The form attributed to KRW (p. 64): for a random $f$ on $k$ bits and any $g$ on $m$
  bits, $D(f\circ g)\ge\varepsilon\cdot D(f)+D(g)$ with high probability over $f$, for
  some constant $\varepsilon>0$; "There are also various variants of this
  conjecture." Outer $f$ random, inner $g$ arbitrary.
- P. 64: the chain printed is $D(f^{(d)})\ge\varepsilon\cdot D(f)\ge\frac\varepsilon2
  \cdot d\cdot k$. Scout's remark: the middle term as printed has no factor $d$.
  $d=k/\log k$ gives super-logarithmic depth. P. 65: the truth table of $f$, of size
  $n$, "can be given as $n$ additional input variables". One table for every level.
- Credit: KRW [156]; steps toward it by EIRS, Håstad and Wigderson, GMWW, Dinur and
  Meir, Meir.

### 2.10 Chen and others 2022 (for N8), accepted manuscript

- Abstract (printed p. 1): the locality barrier. Magnification theorems show that the
  problems concerned have highly efficient circuits extended with small fan-in oracle
  gates, while lower-bound techniques against weak models often extend to circuits
  with such oracles.
- Theorem 2 (printed p. 9; text layer). Statements for one magnification frontier,
  with oracle gates of fan-in at most $N^{\varepsilon}$ (item B1$^O$) or $N^{\delta}$
  (item B3$^O$). Item B4$^O$ charges an oracle gate of fan-in $\beta$ as a formula of
  size $\beta^t$ ($\mathrm{Size}_t$) and bounds the number of oracles on a root-to-leaf
  path by $o(\log N/\log\log N)$ ("adaptivity"). All items concern size, for MCSP and
  Inner Product.
- Printed p. 10: credits Yao 1989 ("local computation") for the observation that many
  lower-bound techniques extend to devices with small fan-in oracles; Yao argues that
  Karchmer and Wigderson's monotone formula size bound for ST-CONN extends to devices
  with monotone oracles of bounded fan-in. Yao 1989 was not opened.
- No statement on depth with a fixed depth charge per oracle gate, and none on
  composition, in the pages read.

### 2.11 Chukhin, Kulikov, Mihajlin 2025

- P. 26:2: $D$ is the least depth of a de Morgan formula; "Karchmer, Raz, and
  Wigderson [11] proved that if the conjecture is true, then $\mathsf P\not\subseteq
  \mathsf{NC}^1$". Abstract (p. 26:1): for the strong composition of XOR with a random
  $f$, depth $(3-o(1))\log n$. No iterated composition and no per-level threshold in
  pp. 26:1 to 26:3.

## 3. Threshold record (rule 4) for the depth bounds of Section 2

All are conditional or hypothetical, as marked. "n.s." means not stated in the source.

| Item | Problem | Model | Basis | Size measure | Depth | Uniformity |
| --- | --- | --- | --- | --- | --- | --- |
| Meir 2020, p. 2 | $F$, one table, $\log N/\log\log N$ levels, $2N$ input bits | circuits of fan-in 2 | n.s. | n.s. | $\approx\log^2N/\log\log N$, under Conj. 1.1 | n.s. |
| Meir 2020, App. A, p. 13 | $\mathit{IMUX}_{n,d}$, $d-1=n/\log n$, $N=\Theta(2^{2n})$ | depth via $C(KW)$ | n.s. | n.s. | $\ge(d-1)\alpha(n)=\omega(\log N)$, under Conj. 2.8 | upper: "in $\mathbf P$"; $\mathsf{NC}^1$: n.s. |
| EIRS, p. 2 and abstract | Iterated Multiplexor, $k=\log n$, $d=\log n/\log\log n$, input $O(n^2)$ | circuits, bounded fan-in | $\wedge,\vee,\neg$ (p. 1) | n.s. | $\Omega(\log^2n/\log\log n)$, under additivity; upper: in $\mathsf{AC}^1$ | n.s. |
| EIRS, p. 4 | Iterated Multiplexor, $d=\varepsilon(k/\log k)^{1/2}$ | same | same | n.s. | $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$, if Thm 1.2's bound held for it | n.s. |
| EIRS, p. 4 | composition, bound of the form $dk-2^{O(d)}$ | same | same | n.s. | at most $\Omega(\log n\log\log n)$ | n.s. |
| GMWW, p. 115 | "$O(\log n)$ compositions" of a random $f$ on $\log n$ bits, $n$ input bits | circuits of fan-in 2 | AND, OR, NOT | n.s. | $\tilde\Omega(\log^2n)$, under Conj. 1.3 | $\mathsf{NC}^1$ non-uniform (fn. 2); upper: polynomial time |
| Mihajlin, Smal, p. 38:2 | $h(f,x)$, one table, $\log n/\log\log n$ levels | De Morgan formulas | De Morgan | n.s. | $\approx\log n\cdot\log n/\log\log n$, under Conj. 2 | upper: $h\in\mathbf P$ |
| Mihajlin, Smal, Thm 12, p. 38:5 | $h_{\log n}$, one table per level, $N=n^{O(1)}$ | De Morgan formulas | De Morgan | n.s. | $\ge\epsilon\log^2n-O(\log n)=\Omega(\log^2N)$, under Conj. 11 | upper: in $\mathbf P$ |
| BKRVV, p. 64 | $f^{(d)}$, $d=k/\log k$, $k=\log n$ | "circuit depth" | n.s. | n.s. | $\ge\frac\varepsilon2dk$ as printed, under the form of 2.9 | n.s. |
| Meir 2025, p. 5 | Thm 1.6 if it held for standard composition | depth | n.s. | n.s. | $3.04\cdot\log n$ | n.s. |

## 4. Comparison with N7 and N8

**Scout's comparison. Status: derived.** Every verdict below is mine. The sources make
none of these comparisons. N7's letters: $h$ on $m$ bits, $k$ levels, input length
$N=k2^m+m^k$. KRW rows are taken from the audited K-02 sheet, Section 5, and are not
repeated in full.

The search list used in the third column: weak KRW conjecture; multiplexor relation;
iterated multiplexor; tree-evaluation function; composition of random functions with
depth and $\log n/\log\log n$; $\omega(\log n)$ per level; $c\log n$ per level;
$3\log n$ with composition; oracle gates of small fan-in with depth and locality; the
two expositions of Section 0.

| Part of N7 or N8 | Nearest statement in print | How it differs |
| --- | --- | --- |
| Definitions: $h_1\diamond\dots\diamond h_k$; $T_{m,k}$ with $k$ tables and $N=k2^m+m^k$ | (a) Mihajlin, Smal, Thm 12 proof, p. 38:5: one table per level in the input ($g_i$ on $\log n$ bits). (b) Meir 2020, Def. A.1, p. 13, and EIRS, p. 2: one table per node. (c) Meir 2020, Eq. (2), p. 2; Mihajlin, Smal, p. 38:2; BKRVV, pp. 64 to 65: one table for all levels. (d) KRW Thm 5.2 with the remark of p. 8 (K-02, Section 5) | (a) uses XOR-composition with multi-output $g_i$, not $\diamond$. (b) has $\Theta(m^{k-1})$ tables, not $k$. (c) has one table. None states the input length $k2^m+m^k$. No source found with $k$ per-level tables, $\diamond$ and that input length after a search under the search list |
| $H(t)$: for large $m$ some $h$ on $m$ bits with $D(h^{\diamond k})\ge k\,t(m)$ for all $k$ | Meir 2020, App. A, p. 13: a function $\alpha(n)=\omega(\log n)$ with Eq. (4), and Prop. A.2: a labelling with $C\ge(d-1)\alpha(n)$ for every $n,d$. KRW form E (K-02): direct sum, $\omega(k\log n)$ | Meir's hypothesis is per composition step, for every outer $f$, with inner functions chosen per node; the conclusion is for a labelling, not for the iterate of one $h$. N7's $H(t)$ is about iterates of one $h$, with a general $t$. No source found stating a hypothesis on $D(h^{\diamond k})$ for all $k$ with a general $t$, after a search under the search list |
| 1. Uniform circuits, size $O(N^2)$, depth $O(km)$ | EIRS, p. 2 and abstract: "in $\mathsf{AC}^1$". Meir 2020, p. 13: "in $\mathbf P$". Mihajlin, Smal, pp. 38:2, 38:5: in $\mathbf P$. GMWW, p. 115: polynomial time. KRW: in $\mathsf{NC}^2$, uniform (K-02) | Membership only; no size, no depth in $k,m$, no selector construction, no uniformity statement for the circuits. Not found in the sources opened; no separate search was made for the construction |
| 2. Fixing the tables is a restriction, $D(T_{m,k})\ge D(h^{\diamond k})$ | Mihajlin, Smal, p. 38:2: any formula for $h$ computes $\tilde f\diamond\cdots\diamond\tilde f$ when $f=\tilde f$ is hard-wired. Meir 2020, p. 2 ("fix $f$") and p. 13 ($\mathit{IMUX}_{n,d}[L]$, hard-wired). BKRVV, p. 65; GMWW, p. 115 | Same step; stated for formulas (Mihajlin, Smal) or in passing. No source states it as a lemma with the depth convention |
| 3. $m=\lfloor\log N-\log\log N\rfloor$, $k=\lfloor\log N/\log\log N\rfloor-1$, padding, $D(T_N)\ge(1-o(1))\frac{\log N}{\log\log N}t(\cdot)$ | Meir 2020, App. A, p. 13: $d-1=n/\log n$, $N=\Theta(2^{2n})$, bound $(d-1)\alpha(n)$ with a general $\alpha$. Meir 2020, p. 2: $\log N$-bit $f$, $\log N/\log\log N$ levels. EIRS, p. 2: $k=\log n$, $d=\log n/\log\log n$. KRW Thm 5.2 | Meir's general-$\alpha$ bound is the nearest; his parameters differ (arity about $\frac12\log N$, one table per node) and he gives no $(1-o(1))$ constant and no padding. The others treat one fixed hypothesis. No source found with N7's choice of $m,k$, the padding and the constant $1-o(1)$, after a search under the search list |
| 4. $t(m)/\log m\to\infty$ gives $D(T_N)=\omega(\log N)$; $T\notin\mathsf{NC}^1/\mathrm{poly}$; $T$ in uniform $\mathsf{NC}^2$ | Meir 2020, Conj. 2.8 and Prop. 2.9 (p. 6), proof in App. A (pp. 12 to 13): per-step gain $\omega(\log n)$, $n$ the inner arity, gives $\omega(\log N)$ and $\mathsf P\not\subseteq\mathsf{NC}^1$. Meir 2020, Conj. 2.3 and 2.5 (p. 5): $\omega(\log n)$ for $f\diamond\mathrm{MUX}_n$. KRW form E: $\omega(k\log n)$ for the direct sum | Threshold of the same order, $\omega(\log(\text{arity}))$ per level. Differences: Meir's step adds inner functions at the bottom; N7 claim 7 adds $h$ at the top. Meir's hypothesis is $\forall f\,\forall n\,\exists g_1,\dots,g_m$; N7 fixes one $h$ per $m$. Meir concludes "a function in $\mathbf P$"; N7 claims uniform $\mathsf{NC}^2$. Meir 2020 credits the implication to KRW and folklore (p. 6) |
| 5. $t(m)\ge C\log m$ gives $(C-o(1))\log N$, a polynomial bound only; passes the record when $C>3$ | Meir 2025, p. 5: Thm 1.6 for standard composition would give $3.04\cdot\log n$, not enough for the separation. Meir 2025, p. 6: [FMT21] reaches only $g$ with $D(g)\le2\log n$, so it does not give the weak conjecture. EIRS, p. 4: a loss $2^{O(d)}$ per composition gives at most $\Omega(\log n\log\log n)$ | These are the source's computations for particular losses. None states that a per-level gain of $C\log m$ yields exactly $(C-o(1))\log N$, nor the threshold $C>3$ for passing the record. No source found after a search under the search list |
| 6. The full conjecture corresponds to $t(m)=m-o(m)$ | Meir 2025, Conj. 1.2, p. 3: gain $n-O(\log(m\cdot n))$. Meir 2020, Conj. 2.2, p. 5: $n-O(\log\log n)$ for $\mathrm{MUX}_n$; p. 6: Conj. 2.8 follows from Conj. 1.1. EIRS, p. 2: random $k$-bit functions need $k-o(k)$, additivity gives about $dk$. GMWW, p. 115: $\log n-o(\log n)$ | The per-level gain near the arity is in print as a hypothesis, with explicit error terms. No source states the correspondence in N7's terms, with $H(t)$ and $t(m)=m-o(m)$. Scout's remark: the loss in Meir 2025 depends on the outer arity, which grows in an iteration (Section 2.6) |
| 7. $H(t)$ from $D(h)\ge t(m)$ and $D(h\diamond g)\ge D(g)+t(m)$ for $g=h^{\diamond j}$ | KRW Thm 5.2 proof (K-02): outer random $f_1$, inner $g=f_2\diamond\dots\diamond f_k$. GMWW fn. 3, p. 115: form (i) for a random outer $g$. BKRVV, p. 64: random outer $f$, every inner $g$. Mihajlin, Smal, p. 38:2: $D(f\diamond g)\ge\epsilon D(f)+D(g)$. Koroth, Meir, p. 48:5: this relaxation (outer random, inner arbitrary) "seems farther from our reach" | Same induction, adding the hard function at the top. The sources ask a gain $\varepsilon D(f)$ for every inner $g$; N7 asks a gain $t(m)$ only for $g$ of the form $h^{\diamond j}$, with one $h$ at every level. No source found with the restriction to iterates of one $h$, after a search under the search list |
| "In one line": each composition with a hard $m$-bit function must cost $\omega(\log m)$; trivial upper bound $m$; $C\log m$ gives only a polynomial | Meir 2020, Conj. 2.3, 2.5, 2.8 (pp. 5, 6) with App. A: $\omega(\log n)$ per step suffices. Meir 2025, p. 5: a gain short of the arity by $(1-\gamma)m$ would give $3.04\log n$ only. EIRS, p. 4 | The sufficiency half ($\omega(\log(\text{arity}))$ suffices) is in print in Meir 2020, for inner additions and per-node choices. The dichotomy with $C\log m$ is not stated. No source found for the dichotomy after a search under the search list |
| N8: gates computing $h$, fan-in $m$, depth charge $w=\lceil\log m\rceil$; a depth method that survives such gates of fan-in $\log N$ at cost $O(\log\log N)$ cannot prove $H(t)$ | Chen and others 2022, abstract and Thm 2 (printed pp. 1, 9): lower-bound techniques extend to circuits with oracle gates of small fan-in; item B4$^O$ charges an oracle of fan-in $\beta$ as size $\beta^t$ and bounds oracles per path by $o(\log N/\log\log N)$. Printed p. 10: Yao 1989, monotone KW bound extended to monotone oracles of bounded fan-in (Yao not opened) | The sources concern size (formulas, Formula-XOR), MCSP and Inner Product, and oracle fan-in $N^{\varepsilon}$; Yao's case is monotone. None charges an oracle gate a fixed depth or speaks of composition. No source found for the oracle-gate reading of $H(t)$ after a search under the search list. The formal definition belongs to M-06 and K-05 |

Scout's remarks for the builder (no ranking, no proof):

- Depth conventions differ. GMWW, Koroth and Meir: fan-in 2 with NOT gates. Meir 2020,
  Meir 2025, de Rezende and others: fan-in 2, gates not named. Mihajlin and Smal;
  Chukhin and others: De Morgan formulas. EIRS: basis $\wedge,\vee,\neg$. N7 uses the
  convention of `e2/STATE.md` (negations at the inputs). Whether the difference matters
  for N7 is for the builder.
- Meir 2020, Section 2.1, records a flaw in passing from $f\diamond\mathrm{MUX}$ (tables
  given to both players) to fixed inner functions. Scout's reading: N7 does not pass
  through $\mathrm{MUX}$; it fixes the tables by restriction (claim 2), as Meir's
  Appendix A does. Whether the issue bears on N8 is for K-05.
- Meir 2020 names $\mathit{IMUX}$ the tree-evaluation function (p. 13). N17 and K-07
  may want this.

## 5. Abstract against full text

- Meir 2020: the abstract says a variant of the conjecture for $f\diamond\mathrm{MUX}$
  for every $f$ implies the separation. The full text: the variant shown to suffice is
  the alternating Conjecture 2.5; for the weak Conjecture 2.3 the implication is
  believed but not proved (p. 5).
- Meir 2025: the abstract announces a variant of the conjecture for strong composition.
  The full text: the gain is short of the arity by $(1-\gamma)m$ with $\gamma>0.04$,
  and strong composition gives no depth bound (p. 5).
- EIRS and de Rezende and others: the abstracts agree with the pages read.

## 6. Not verified, and not opened

- Formulas taken from the text layer only: Meir 2020 pp. 1, 3, 4, 7, 8, 12; EIRS p. 1
  (abstract) and p. 3; GMWW pp. 114, 116 and 119; Mihajlin, Smal pp. 38:1, 38:3, 38:4,
  38:6, 38:7; Koroth, Meir all pages read; Meir 2025 pp. 1, 2, 4, 6, 7; de Rezende and
  others all pages read; Dinur, Meir all pages read; BKRVV p. 65; Chen and others all
  pages read; Chukhin and others all pages read.
- Journal texts not opened: Meir 2020 (computational complexity 29); Meir 2025 (SIAM
  J. Comput. 54); de Rezende and others (computational complexity 33); Dinur, Meir
  (computational complexity 27); EIRS (computational complexity 10, printed); Chen and
  others (J. ACM 69, printed). Differences between those and the versions read: not
  determined. The numbering "Prop. 2.10" of [Mei20] cited by Meir 2025: not matched.
- Conference versions not opened or not resolved: EIRS (FOCS 1991); Meir 2025 (FOCS
  2023); de Rezende and others (FOCS 2020, resolved, not opened). Full version of
  Mihajlin, Smal (ECCC TR20-116): not opened.
- Sources named by the opened ones and not opened: Håstad, Wigderson 1993
  (composition of the universal relation); Hoover, Impagliazzo, Mihajlin, Smal 2018
  (half-duplex); Filmus, Meir, Tal 2021; Wu (composition with a universal relation);
  Tardos, Zwick 1997; Yao 1989 (local computation).
- Expositions not located or closed: Wigderson's book "Mathematics and Computation"
  (not located in this run); Jukna's book "Boolean Function Complexity" (no open copy
  sought).
- The circuit upper bounds: every source asserts membership ($\mathsf{AC}^1$,
  $\mathsf{NC}^2$, $\mathbf P$) without a construction.
- All scout's remarks, and the whole of Section 4.
