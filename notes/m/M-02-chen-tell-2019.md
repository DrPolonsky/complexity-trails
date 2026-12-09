# M-02. Statement sheet: Chen, Tell 2019, with Impagliazzo, Paturi, Saks 1997

Scout runs of 8 Dec 2026 (run 1, and run 2 after the audit
`ledger/2026-12-08-M-02-auditor-1.md`). Status claimed: sourced, with the read depth
given per item in Section 8. Everything marked "scout's remark", "scout's inference" or
"scout's doubt" is my own reading. It is unaudited. No proofs are reproduced here.

Page numbers for Chen, Tell are the printed page numbers of the ECCC report (the
introduction starts on page 1; PDF page = printed page + 2). Page numbers for
Impagliazzo, Paturi, Saks (IPS) are the journal page numbers 693 to 707, or the STOC
page numbers 541 to 550 where marked "STOC".

## 0. Identification and versions

### Chen, Tell

| Version | Identifier | Date | Status here |
| --- | --- | --- | --- |
| ECCC report | TR18-199, eccc.weizmann.ac.il/report/2018/199 | posted 24 Nov 2018 (page header 12:35; "Publication" 25 Nov 2018 08:58); PDF dated "November 24, 2018"; 43 PDF pages | **read in full** (run 2). The ECCC page lists no revision (checked 8 Dec 2026) |
| STOC 2019 | doi 10.1145/3313276.3316333 | Proc. 51st STOC, pp. 34 to 41, 23 June 2019 (Crossref) | **not opened**. dl.acm.org answered HTTP 403 to an automated fetch; Unpaywall lists no open copy. Listed for the owner |
| Journal version | none found | | Crossref bibliographic query and one web search, 8 Dec 2026 |
| Talk slides | chen-lijie.github.io/STOC_2019_TC0_slides.pdf | | the URL returned a GitHub 404 page; not saved |

DOI check: Crossref gives title "Bootstrapping results for threshold circuits 'just
beyond' known lower bounds", authors Lijie Chen, Roei Tell, issued 2019-06-23. Title,
first author and year match the citation in `EXPEDITION-2.md`, Appendix D. The ECCC
report has the same title and authors.

The latest version is the STOC paper. It has no open copy that I could reach. Every
Chen, Tell statement below is read in the latest open version, ECCC TR18-199. How the
STOC version differs in the statements: **not determined**, since I could not open it.

### Impagliazzo, Paturi, Saks

| Version | Identifier | Date | Status here |
| --- | --- | --- | --- |
| STOC 1993 | doi 10.1145/167088.167233 | Proc. 25th STOC 1993 (Crossref); pp. 541 to 550 as printed on the scan | open copy on Paturi's page (a scan, 10 pages). Read: see Section 8 |
| SIAM J. Comput. | doi 10.1137/S0097539792282965 | vol. 26, no. 3, pp. 693 to 707, June 1997; received 1 Aug 1992, revised version accepted 11 July 1995 | open copy on Paturi's page, 15 pages, with the SIAM header and journal page numbers. **Read** (sections, Section 8) |

DOI check: Crossref gives "Size--Depth Tradeoffs for Threshold Circuits", Russell
Impagliazzo, Ramamohan Paturi, Michael E. Saks, SIAM Journal on Computing, 1997-06,
26(3), 693 to 707. Match. No correction or erratum found (search: Crossref
bibliographic query only).

The journal version is the latest and was read. The author-page file carries the SIAM
header, PII and journal page numbers. I did not compare it with the publisher's PDF,
which is not open.

**What the two versions contain, as seen in the files (run 2).**

- Numbering, checked on the STOC page images pp. 543 to 545 and 548 to 549. STOC
  Corollary 1 (p. 543) = journal Corollary 2. STOC Lemma 1, "Main Lemma" (p. 543) =
  journal Lemma 3.1. STOC Lemma 2 and Corollary 2 (p. 544) = journal Lemma 3.2 and
  Corollary 3. STOC Lemma 3 (p. 544) = journal Lemma 2.1. STOC Corollary 3 (p. 545) =
  journal Corollary 1. STOC Lemma 4 (p. 545) = journal Lemma 4.1. STOC Lemma 7 (p. 548)
  = journal Lemma 6.1. Theorems 1, 2, 3 and Corollaries 4, 5 keep their numbers.
- Statements compared: Theorem 1, Corollary 1 and Lemma 1 (STOC p. 543, page image)
  read the same as journal Theorem 1 and Corollary 2 (pp. 696 to 697, page images) and
  journal Lemma 3.1 (p. 697, text layer). Theorem 3 and Corollary 4 (STOC p. 548;
  journal p. 703; both on page images) read the same.
- Proofs present in STOC. Section 4, "Proof of Lemma 2" (pp. 544 to 546). Section 5,
  "Proof of the Main Lemma" (pp. 546 to 548). p. 544 says that the proof of Lemma 1
  "will be presented in section 5". Section 5 ends on p. 548 with the words "completes
  the proofs of 5 and the main lemma". The proof of Theorem 3 from Corollary 5 is on
  p. 549.
- Proofs absent from STOC. Lemma 7 (p. 548) and Corollary 5 (p. 549) are stated without
  proof. The text goes from the statement of Corollary 5 directly to "We can now finish
  the proof of Theorem 3" (p. 549).
- The "full version" sentence. On p. 548 the STOC text reads: "To make this idea
  precise we need a modified version of Lemma 1. The proof of Lemma 1 will appear in the
  full version of the paper." Lemma 7 follows. The sentence names Lemma 1, which
  Section 5 of the same paper proves. Scout's reading, unaudited: in context the
  sentence may mean Lemma 7.
- The journal proves Lemma 6.1 (p. 704, "Proof of Lemma 6.1", read in the text layer,
  not checked) and Corollary 5 (p. 705).

My run-1 statement that the journal version proves a main lemma which the STOC version
defers was wrong (audit defect A1). It is withdrawn.

## 1. The two bootstrapping theorems of Chen, Tell

### 1A. Lower bounds: Theorem 2 (p. 3) and Corollary 3 (p. 3)

**Problem.** One fixed $\Pi\in\{\mathrm{BFE},W_{S_5},\text{W5-STCONN}\}$, defined in
Section 2 below. Each is complete for $\mathsf{NC}^1$ under (non-uniform)
$\mathsf{AC}^0$ reductions (p. 13, footnote 17). Each is in uniform $\mathsf{NC}^1$
(footnote 6, p. 3).

**Model and basis.** $\mathsf{TC}^0$ circuits in the sense of Definition 12 (p. 12):
gates are linear threshold functions $\mathrm{sgn}(\langle x,w\rangle-\theta)$ with
$w\in\mathbb R^n$, $\theta\in\mathbb R$ (real weights, no bound on them), unbounded
fan-in. Non-uniform. Footnote 7 (p. 3) stresses that the class is defined with
threshold gates, not majority gates.

**Size measure.** Number of wires (Section 3.1, p. 11; footnote 4, p. 2).

**Depth.** $d$, a constant.

**Theorem 2 (p. 3), in our notation.** For every $\Pi$ in the set, for all
$d_0,k\in\mathbb N$, there is $c>1$ such that: if for infinitely many $d\in\mathbb N$ the
problem $\Pi$ has no depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+c^{-d}}$ wires, then
$\Pi$ has no depth-$d_0$ $\mathsf{TC}^0$ circuits with $n^k$ wires.

Quantifier order: $\forall\Pi\ \forall d_0,k\ \exists c>1\ [(\exists^\infty d\ \text{lower
bound } n^{1+c^{-d}}) \Rightarrow \text{lower bound at } (d_0,n^k)]$.

**The constants the paper gives.** Theorem 2 itself asserts only that some $c>1$
exists. The quantitative forms are:

- Corollary 21 (p. 18), for $W_{S_5}$ and W5-STCONN: if $\Pi$ has depth-$d_0$
  $\mathsf{TC}^0$ circuits with $n^k$ wires, then for every sufficiently large $d$ it has
  depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+2e^3\cdot c^{-d}}$ wires, where
  $c=e^{1/(k\cdot d_0)}$ and $e$ is Euler's number.
- Corollary 27 (p. 22), for BFE: the same statement and the same constants.
- The remark after Corollary 21 (p. 18): hence for every $c'<e^{1/(k\cdot d_0)}$ and all
  large $d$, $W_{S_5}$ has depth-$d$ circuits with $n^{1+(c')^{-d}}$ wires. The remark
  after Corollary 28 (p. 22) says the same for BFE.

Scout's inference, unaudited: by contraposition of these, Theorem 2 holds with any
$c\in(1,e^{1/(kd_0)})$. The paper shows that such $c$ suffice. It does not say that
larger $c$ fail. At the endpoint $c=e^{1/(kd_0)}$ Corollary 21 gives only
$n^{1+2e^3c^{-d}}$.

The underlying self-reductions: Theorem 19 (p. 16; promise version of the monoid
problem, any typical class, requires $d_0,k\ge 2$, gives infinitely many $d$ and size
$n^{1+2e^2c^{-d}}$), Corollary 20 (p. 17; all large $d$, size $n^{1+2e^3c^{-d}}$),
Theorem 26 (p. 21; promise version of BFE, all large $d$). The tree behind them is
described on pp. 7 to 8: depth about $k\ln(1/\varepsilon)$ for cost $O(n^{1+\varepsilon})$.
The paper calls this the minimum-depth tree (p. 8). Appendix B (Proposition 52, p. 40)
proves the greedy choice optimal under two simplifying assumptions stated on p. 40: all
nodes in a layer have the same fan-in, and every fan-in is $n^{\alpha}$ for a constant
$\alpha\in(0,1)$.

Worked example in the paper (p. 3): cubic lower bounds for depth-two threshold
circuits ($\mathrm{LTF}\circ\mathrm{LTF}$) would follow from bounds $n^{1+c^{-d}}$
with $c\approx 1.18$. Scout's arithmetic check: $e^{1/(3\cdot 2)}\approx 1.181$, the
constant of Corollary 21 for $k=3$, $d_0=2$.

**Corollary 3 (p. 3), in our notation.** Fix $\Pi$ in the set. If for every $c>1$ there
are infinitely many $d$ such that depth-$d$ $\mathsf{TC}^0$ circuits for $\Pi$ need more
than $n^{1+c^{-d}}$ wires, then $\mathsf{TC}^0\ne\mathsf{NC}^1$.

Quantifier order: $\forall c>1\ \exists^\infty d$. The paper notes (p. 4) that $c$ is
fixed first, and the depth may then be taken as large as wanted. Footnote 8 (p. 4): a
bound $n^{1+2^{-f(d)}}$ with $f$ sub-linear also meets the hypothesis.

**Conclusion and uniformity.** A lower bound for $\Pi$ against polynomial size gives
uniform-$\mathsf{NC}^1\not\subseteq\mathsf{TC}^0$ (footnote 6). Proposition 15 (p. 12)
turns this into $\mathsf{TC}^0\ne\mathsf{NC}^1$. There uniform means P-uniform, and the
paper says the proposition holds for any uniformity under which formula value (BFV) is
in uniform $\mathsf{NC}^1$ (p. 13). $\mathsf{TC}^0$ and $\mathsf{NC}^1$ are
non-uniform classes.

**Other problems and classes (same section, not one of "the two theorems").** The
version for $\mathrm{BIMM}_{n,n^{o(1)}}$ (Boolean iterated matrix multiplication; in
$\mathsf{NL}$) comes from Theorem 24 (p. 19), proved in Appendix A as Theorems 50
(p. 39; infinitely many $d$, size $n^{1+2e^2c^{-d}}$) and 51 (p. 39; Theorem 24
restated, all large $d$, size $n^{1+2e^3c^{-d}}$), with $c=e^{1/(kd_0)}$.
$\mathsf{ACC}^0$: Corollaries 22 and 28. $\mathsf{CC}^0$ and AND: Corollary 23,
Theorem 7 (p. 6). MAJ in $\mathsf{ACC}^0$: Theorems 6 (p. 6) and 25 (p. 20).

### 1B. Derandomization: Theorem 4 (p. 4), restated as Theorem 44 (p. 31)

**Scout's doubt on this theorem, unaudited** (stated in full at the end of 1B, and
repeated wherever Theorem 4 is used): the exceptional-input bound of Theorem 4 may not
be covered by Theorem 44.

**Task.** Quantified derandomization (Definition 1, p. 2): for $B:\mathbb N\to\mathbb N$
and a circuit class $\mathcal C$, given a circuit $C\in\mathcal C$ on $n$ inputs, decide
deterministically whether $C$ accepts all but $B(n)$ inputs or rejects all but $B(n)$
inputs. Standard derandomization (p. 2; conclusion of Theorem 44): decide whether $C$
accepts at least $2/3$ of its inputs or rejects at least $2/3$.

**Model.** $\mathsf{TC}^0$ as in 1A (LTF gates, real weights, unbounded fan-in), wires,
depth $d$. The input circuits are arbitrary (non-uniform) circuits.

**The constant $\phi$.** On p. 4 $\phi$ is any number $\ge(1+\sqrt5)/2$ such that for
every $d\ge 2$ parity has depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+O(\phi^{-d})}$
wires (Paturi, Saks [PS94], following Beame, Brisson, Ladner [BBL92]; not read).
Theorem 44 fixes $\phi=(1+\sqrt5)/2\approx 1.618$. Where it enters: Proposition 35
(p. 27) replaces each parity gate of fan-in $n_g$ by a depth-$d$ circuit from [PS94,
Thm. 1] with $n_g^{1+c_0\phi^{-d}}$ wires, for some $c_0>1$ (pp. 27 to 28). The
constructions of [BBL92; PS94] are called uniform there (p. 27).

**Theorem 4 (p. 4), in our notation.** Let $1<c<\phi$ be fixed (the paper's example:
$c=1.61$). Assume that for every sufficiently large $d$ there is an algorithm for
quantified derandomization of $\mathsf{TC}^0$ circuits with $n^{1+c^{-d}}$ wires, with
$B(n)=2^{n^{1-c^{-d}}}$, running in time $2^{n^{o(1)}}$. Then there is an algorithm
for standard derandomization of $\mathsf{TC}^0$ running in time $2^{n^{o(1)}}$.
(The depth $d$ of the input circuits is implicit in the statement of Theorem 4 and
explicit in Theorem 44.)

**Corollary 5 (p. 4).** Under the hypothesis of Theorem 4,
$\mathsf{NEXP}\not\subseteq\mathsf{TC}^0$. The step uses the algorithmic method
[Wil13; SW13; BV14], not read. Scout's doubt on Theorem 4 applies.

**Theorem 44 (p. 31), the precise form.** Let $\phi=(1+\sqrt5)/2$. There is a universal
constant $c_0>1$ such that for every sufficiently large constant $r>1$:
let $d\in\mathbb N$; assume that for some $d'\ge d+7$ there is an algorithm that takes a
$\mathsf{TC}^0$ circuit $C':\{0,1\}^n\to\{0,1\}$ of depth $d'$ with
$n^{1+c_1\phi^{-d'}}$ wires, where $c_1=c_0\phi^{d+5}+1/r$, runs in time $T(n)$, and,
with $\beta=1-\phi^{-d'}$, rejects $C'$ when $C'$ rejects all but at most $2^{n^\beta}$
inputs and accepts $C'$ when $C'$ accepts all but at most $2^{n^\beta}$ inputs. Then
there is an algorithm that, for every $k$, given a $\mathsf{TC}^0$ circuit
$C:\{0,1\}^m\to\{0,1\}$ of depth $d$ with $m^k$ wires, runs in time
$T(m^{24r\cdot k\cdot\phi^{d'}})$, accepts if $C$ accepts at least $2/3$ of its inputs
and rejects if $C$ rejects at least $2/3$.

Quantifier order: $\exists c_0\ \forall^{\text{large}} r\ \forall d\ [(\exists d'\ge d+7\
\text{algorithm at } (d', n^{1+c_1\phi^{-d'}}, 2^{n^{\beta}})) \Rightarrow \forall k\
\text{algorithm at } (d, m^k)]$.

**Uniformity.** The algorithms are deterministic. The reduction builds $C'$ from a
sampler that a polynomial-time algorithm outputs (Theorem 43, p. 30; depth $d+5$ for
$d\ge2$). Theorem 8 (p. 9) is the extractor form: a polynomial-time algorithm on input
$1^n$ and a constant $d\ge7$ outputs a depth-$d$ $\mathsf{TC}^0$ circuit of size
$n^{1+\exp(-d)}$ computing all outputs of a $(k,\varepsilon)$-extractor with
$k=n^{1-\exp(-d)}$, $m=n^{\exp(-d)}$, seed length $(1+\exp(-d))\log n$,
$\varepsilon=1/m$. The building blocks are each output by a deterministic
polynomial-time algorithm: range detectors (Propositions 29, 30, pp. 23 to 24), codes
(Proposition 31, p. 25; Theorem 33, p. 26; Proposition 35, p. 27; Theorem 37 and
Corollary 38, p. 28), weak designs (Lemma 41, p. 29), samplers (Theorems 42, 43,
pp. 29 to 30).

**Corollary 45 (p. 32), the relaxed hypothesis.** There is $\varepsilon>0$ such that:
let $1<c<(1+\sqrt5)/2$; assume that if $\mathsf{NEXP}\subseteq\mathsf{TC}^0$ then for
every $d$ there is a non-deterministic machine with $n^\varepsilon$ bits of advice,
running in time $2^{n^{o(1)}}$, that on a depth-$d$ $\mathsf{TC}^0$ circuit with
$n^{1+c^{-d}}$ wires accepts on some branch if the circuit accepts all inputs, and
rejects on all branches if it rejects all but $B(n)=2^{n^{1-c^{-d}}}$ inputs. Then
$\mathsf{NEXP}\not\subseteq\mathsf{TC}^0$. Scout's doubt on Theorem 4 applies here too.

**Section 6 (pp. 34 to 35).** Open Problem 49: for $c<(1+\sqrt5)/2$ and a "sufficiently
simple" class $\Gamma$ (Definition 48), find in time $2^{n^{o(1)}}$, for a depth-$d$
circuit with $n^{1+c^{-d}}$ wires that accepts all inputs or rejects all but
$2^{n^{1-c^{-d}}}$, a pair $(\Phi_n,U_{S_n})\in\Gamma$ with
$\lvert S_n\rvert\ge6\cdot2^{n^{1-c^{-d}}}$ and $\Phi_n$ a $(1/6)$-approximation of $C$
on $S_n$. Definition 47 (sampling circuits) and Definition 48 are on p. 34. The paper
says that a solution would give $\mathsf{NEXP}\not\subseteq\mathsf{TC}^0$ via
Corollary 5 (p. 35), and that a relaxed version suffices, as in Corollary 45. Scout's
doubt on Theorem 4 applies.

**Scout's doubt (unaudited).** On p. 31 the paper says that the hypothesis of Theorem 4
is stronger than that of Theorem 44, because $c^{-d'}>c_1\phi^{-d'}$ for large $d'$.
That sentence speaks of the wire count only. So does the remark on p. 9 that the
circuit of Theorem 8 has $n^{1+c^{-d}}$ wires for any $c<\phi$ (it cites "Proposition
43", which is Theorem 43). For the number of exceptional inputs the two statements
differ the other way at equal depth: $c<\phi$ gives
$2^{n^{1-c^{-d'}}}<2^{n^{1-\phi^{-d'}}}$, so the algorithm of Theorem 4 is promised
fewer exceptions than Theorem 44 assumes. I found no passage in Sections 5.2 and 5.3
(read in full in run 2) that relates the two bounds. Not determined. Proposed as a
follow-up issue.

**The $\mathsf{ACC}^0$ version (Section 5.4, Theorem 46, p. 33).** Not one of the two
theorems; listed because it shares the method. $\mathcal C$ any typical class whose
gates compute AND and $\oplus$; $\gamma_d<1/(4r)$ for a universal $r>1$. Hypothesis: an
algorithm in time $T(n)$ for $\mathcal C$-circuits of depth $d+3$ with
$O(n^{1+(8r+2)\gamma_d}\cdot\exp(\mathrm{polyloglog}(n)))$ wires that rejects when the
circuit rejects all but $2^{n^\beta}$ inputs, $\beta=1-r\gamma_d$, and accepts when it
accepts all inputs. Conclusion: an algorithm in time $T(m^{k/\gamma_d})$ that, on a
depth-$d$ circuit with $m^k$ wires, accepts if it accepts all inputs and rejects if it
rejects at least half. Footnote 30 (p. 33): one-sided because the known approximate
majority circuits have polynomial size. Remark after the proof (p. 34): $\gamma_d$ may
be sub-constant.

## 2. Definitions the theorems depend on (Chen, Tell)

| Item | Page | Content, in our words |
| --- | --- | --- |
| Definition 1 | 2 | Quantified derandomization, as in 1B |
| Section 3.1 | 11 | A circuit family $\{C_n:\{0,1\}^n\to\{0,1\}^{m(n)}\}$; size is the number of wires; gates have unbounded fan-in unless said |
| Definition 11 | 12 | $\mathrm{MOD}_q$ is 1 iff the number of ones is not divisible by $q$; $\mathsf{CC}^0[q]$, $\mathsf{AC}^0[q]$, $\mathsf{CC}^0$, $\mathsf{ACC}^0$ |
| Definition 12 | 12 | LTF $\mathrm{sgn}(\langle x,w\rangle-\theta)$, $w\in\mathbb R^n$, $\theta\in\mathbb R$; $\mathsf{TC}^0$: constant depth, polynomially many LTF gates, unbounded fan-in. Footnote 15: one may assume $\langle w,x\rangle\ne\theta$ on all inputs. Majority gates give the same class [GHR92; GK98] |
| Definition 13 | 12 | $\mathsf{NC}^1$: depth $O(\log n)$, fan-in-two AND, OR, unary NOT |
| Definition 14 | 12 | Typical constant-depth classes: $\mathsf{CC}^0,\mathsf{AC}^0,\mathsf{ACC}^0,\mathsf{TC}^0,\mathsf{CC}^0[q],\mathsf{AC}^0[q]$ |
| Proposition 15 | 12 | For a typical class $\mathcal C$ with arbitrary polynomial size: $\mathcal C=\mathsf{NC}^1$ iff uniform-$\mathsf{NC}^1\subseteq\mathcal C$ (P-uniform formulas) |
| Section 3.2 | 13 | Completeness under $\mathcal F$-reductions; default $\mathsf{AC}^0$ reductions, not required uniform (footnote 17) |
| Monoid problem | 13 | Monoid $\Sigma$, $\ell=\lceil\log\lvert\Sigma\rvert\rceil$, injective encoding $\mathrm{Bin}:\Sigma\to\{0,1\}^\ell$. Input $(\mathrm{Bin}(\sigma_1),\dots,\mathrm{Bin}(\sigma_n))$, output $\mathrm{Bin}(\prod_i\sigma_i)$; output $0^\ell$ on inputs that do not parse. The functional version is used; the decision version (pairs) is said to have the same complexity |
| $W_{S_5}$ | 14 | Monoid $S_5$ under composition; output $\sigma_1\circ\dots\circ\sigma_n$ |
| W5-STCONN | 14 | Monoid $\{0,1\}^{5\times5}$ under Boolean matrix product over $(\{0,1\},\vee,\wedge)$ (footnote 18 explains the width-5 graph reading) |
| $\mathrm{BIMM}_{m,\Delta}$ | 14 | $m$ Boolean $\Delta\times\Delta$ matrices, output their product; $\mathrm{BIMM}_{n,n}$ is $\mathsf{NL}$-complete under $\mathsf{NC}^1$ reductions [Coo85] |
| BFE | 14 to 15 | See below |
| Extremely sparse | 8 | A depth-$d$ family with at most $n^{1+c^{-d}}$ wires for some $c>1$ and all large $n$ |
| Definition 9 | 10 | An $(n,m,w,\ell,h)$-range detector: every output bit is a parity of input bits, and inputs of Hamming weight in $[w/2,w]$ map to outputs of weight in $[\ell,h]$ |
| Definitions 16, 17, Proposition 18 | 15 | $(k,\varepsilon)$-extractor; averaging sampler with accuracy $\varepsilon$ and error $\delta$; a $(k,\varepsilon)$-extractor is a sampler with error $2^{k-n}$ |
| Definition 39 | 29 | $(m,\ell,t,\rho)$ weak design: sets $S_1,\dots,S_m\subseteq[t]$, $\lvert S_i\rvert=\ell$, $\sum_{j<i}2^{\lvert S_i\cap S_j\rvert}<(m-1)\rho$ |
| Definitions 47, 48 | 34 | Sampling circuit for a set $S$ with error $\varepsilon$; a "sufficiently simple" class of pairs $(\Phi_n,U_{S_n})$ |

**BFE (Section 3.2.3, pp. 14 to 15).** Alphabet $\Sigma=\{0,1,\wedge,\vee,\oplus\}$. For
$n=2^{\ell+1}-1$ an input $x\in\Sigma^n$ is read as $x=(\Phi,z)$ with
$\Phi\in\Sigma^{2^\ell-1}$ and $z\in\Sigma^{2^\ell}$. $\Phi$ labels the internal nodes of
the complete binary tree of depth $\ell$ over $\{\wedge,\vee,\oplus\}$, through any
fixed bijection between the nodes and $[2^\ell-1]$; heap order (root 1, children of $i$
at $2i$ and $2i+1$) is given as an example (p. 15). $z$ is the assignment to the
leaves. The output is $\Phi(z)$ when $x$ parses, else 0. The fixed positions matter: an
encoding as an arbitrary list of gates would make the problem $\mathsf{L}$-complete
(footnote 20). $\mathsf{NC}^1$-completeness is cited to [Bus87] and [BIS90, proof of
Lemma 7.2] (not read). Footnote 19: $\oplus$ is in the basis so that the parity lower
bound transfers by reduction from [IPS97; CSS16].

**Scout's doubt: the encoding of BFE is not stated consistently.**

- p. 14 says the second part "$z\in\{0,1\}^\ell$" is an assignment, after saying
  $z\in\Sigma^{2^\ell}$. The first looks like a typo.
- Section 4.3 (p. 21), promise version: binary input of length $4\cdot 2^\ell-3$, each
  label in 3 bits, $z\in\{0,1\}^{2^\ell}$.
- Proof of Corollary 27 (p. 22): $\Sigma=\{0,1,\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$,
  $n=3\cdot(2^{\ell+1}-1)$, $z\in\{0,1\}^{3\cdot 2^\ell}$. Here the basis has NOT in place
  of $\oplus$.

A reader who uses Corollary 27 must fix one encoding. The basis matters for footnote 19.

## 3. Bounds the paper reports as proved, and the gap

All rows are as Chen, Tell report them, with their page. None of the cited sources was
read here except [IPS97] (Section 4). "n.s." means "not stated in the source" at that
place. Chen, Tell say on p. 1 that they study non-uniform circuit families; a row says
"non-uniform" only where the passage itself says so or concerns lower bounds in that
setting.

| Bound as reported | Problem | Model, basis | Size measure | Depth | Uniformity | Page, citation |
| --- | --- | --- | --- | --- | --- | --- |
| $n^{1+c^{-d}}$, $c=1+\sqrt2\approx 2.41$, needed | parity "and other functions in" $\mathsf P$ | $\mathsf{TC}^0$, LTF gates | wires | any constant $d$ | non-uniform (p. 1) | p. 1, [IPS97]; average-case extension [CSS16] |
| $n^{1+\Omega(c^{-d})}$, $c=1+\sqrt2$, needed | BFE, $W_{S_5}$, W5-STCONN | $\mathsf{TC}^0$, LTF gates | wires | constant $d$ | n.s. | p. 3; footnote 5: parity reduces to each with linear overhead [AK10, Sec. 1.2] |
| $n^{1+\exp(-d)}$, needed | parity | $\mathsf{TC}^0$ | wires | $d$ | n.s. | footnote 12, p. 8, [IPS97] |
| $n^{1+\exp(-d)}$, needed for one parity of $\Omega(n)$ bits | parity | $\mathsf{TC}^0$ | wires | n.s. | n.s. | p. 11, no citation there |
| better than the above, still sub-cubic | n.s. | threshold circuits; depth 2, and depth 3 with a top majority gate | n.s. (the title of [KW16] in the reference list, p. 36, names gate and wire bounds) | 2; 3 with top majority | n.s. | footnote 3, p. 1, [KW16] |
| exponential | n.s. | $\mathrm{MAJ}\circ\mathrm{MAJ}$, majority gates | n.s. | 2 | n.s. | footnote 7, p. 3, [Haj+93; For+01] |
| upper bound $n^{1+O(\phi^{-d})}$, $\phi\ge(1+\sqrt5)/2$ | parity | $\mathsf{TC}^0$ | wires | every $d\ge2$ | uniform (p. 27) | p. 4, [PS94] after [BBL92]; p. 27, [PS94, Thm. 1] |
| quantified derandomization for $n^{1+c^{-d}}$ wires, $c>30$, $B(n)=2^{n^{1-\delta}}$, $\delta=(d/30)(30/c)^d$, time $n^{\mathrm{polyloglog}(n)}$ | algorithmic task | $\mathsf{TC}^0$ | wires | $d$ | deterministic algorithm | pp. 4 to 5, [Tel18, Thm. 5.1]; footnote 9: 30 can be lowered to some $\alpha>3$ |
| earlier bootstrapping: lower bound at depth $d\gg d_0$ and size $n^{1+c/d}$ suffices, $c>1$ depending on $d_0$ and $k$ | various specific $\mathsf{NC}^1$-complete functions | $\mathsf{TC}^0$ | n.s. on p. 1 | $d\gg d_0$ | n.s. | p. 1, [AK10] (symbol $\gg$ read on the page image) |
| earlier bootstrapping at $n^{1+30/d}$ wires, $B(n)=2^{n^{1-\exp(-d)}}$, time $2^{n^{o(1)}}$ | quantified derandomization | $\mathsf{TC}^0$ | wires | $d$ | n.s. | p. 2, [Tel18] |
| candidate pseudo-random function, $n^{1+O(1/d)}$ wires | | $\mathsf{TC}^0$ | wires | $d$ | n.s. | p. 1, [MV15] |
| no superlinear lower bound known | MAJ | $\mathsf{ACC}^0$ | n.s. | n.s. | n.s. | p. 6 |
| $n\cdot f_d(n)$ with $\omega(1)\le f_d(n)\le\log^* n$ for any $d\ge2$ | AND | $\mathsf{CC}^0$ | n.s. | $d\ge2$ | n.s. | p. 6, [Cha+06] |

**The gap in the paper's words.** The gap between what is known and what would give
super-polynomial $\mathsf{TC}^0$ lower bounds "boils down to the precise constant $c>1$
in the bound $n^{1+c^{-d}}$ on the number of wires" (abstract; pp. 2 to 3). For lower
bounds: the known constant is $c=1+\sqrt2$ (with the $\Omega$ of p. 3). The paper shows
that $c<e^{1/(k d_0)}$ suffices for a fixed target $(d_0,n^k)$ (Corollaries 21, 27;
Theorem 2 itself asserts only some $c>1$). Corollary 3 assumes every $c>1$. For
derandomization: Theorem 4 assumes some $c<\phi\approx1.618$ with
$B(n)=2^{n^{1-c^{-d}}}$ and time $2^{n^{o(1)}}$ (scout's doubt on Theorem 4, Section 1B,
applies); the known algorithm needs $c>30$.

## 4. Impagliazzo, Paturi, Saks 1997, read in its text

**Definitions (Section 2, p. 695).** A threshold gate is $g=(\vec w;b)$ with $\vec
w\in\mathbb R^n$, $b\in\mathbb R$; it computes $\mathrm{sgn}(\langle\vec w,\vec
x\rangle-b)$ with $\mathrm{sgn}(\alpha)=1$ iff $\alpha>0$. Weights are unrestricted
reals. A threshold circuit is a directed acyclic graph with $n$ sources (the inputs) and
a designated output; each other node is a threshold gate whose fan-in is its in-degree.
Gate complexity: number of non-source nodes. Edge complexity: number of edges. Level:
sources 0, otherwise one more than the largest level of a predecessor. Depth: level of
the output. Layered: every gate takes inputs only from the level below.

**Main lower bound: Corollary 4 (p. 703).** Problem: parity of $n$ variables. Model and
basis: threshold circuits with unrestricted real weights and unbounded fan-in; the
statement says "any threshold circuit". Non-uniform. Measure: edges (= wires). Depth
$d\ge 2$. Bound: at least
$$(n/11)^{\,1+\frac{1}{\nu_d-1}}\ \text{edges},$$
where $\nu_1=1$, $\nu_2=3$, $\nu_{i+2}=2\nu_{i+1}+\nu_i$ (p. 703). The paper states
$\nu_i=A(1+\sqrt2)^i+B(1-\sqrt2)^i$ with $A\ne0$, so $\nu_i\in\Theta((1+\sqrt2)^i)$.
(The text extraction reads the exponent as $\nu_{d-1}$; the page images of both
versions show $\nu_d-1$. This agrees with the proof of Theorem 3 on p. 705 and with the
$\Omega(n^{3/2})$ at depth 2 in Section 7, pp. 705 to 706.)

Scout's doubt, unaudited, at this place: see "layered and unlayered" below.

**It comes from Theorem 3 (p. 703).** Let $C$ be a layered depth-$d$ threshold circuit
with $n$ inputs and $nk$ edges, $k\ge1$, computing $f$. Then some partial assignment
leaves at least $\lfloor n/(4(11k)^{\nu_d-1})\rfloor$ variables free and makes $f$
constant. The proof (p. 705) goes through Corollary 5 (pp. 704 to 705): with
$\rho_i=(11k)^{\nu_{i+1}-1}$, for each $i\le d-1$ with $n\ge4\rho_i$ a partial assignment
leaves at least $n/\rho_i$ variables free and the restricted function is computed by a
layered circuit of depth $d-i$. Section 6 opens (p. 703) with the remark that any
threshold circuit can be made layered with at most a factor $d$ more edges.

**Layered and unlayered: scout's doubt, unaudited.** Theorem 3 is for layered circuits.
Corollary 4 is stated for any circuit, and the paper says Theorem 3 "immediately
implies" it (p. 703). The step for unlayered circuits, with the factor $d$ in edges, is
not written out. I doubt that the constant 11 survives that step. The value
$1+\sqrt2$ is not affected by this doubt. Proposed as a follow-up issue.

**The first bound: Theorem 1 and Corollary 2 (pp. 696 to 697).** Same model, any
circuit, $nk$ edges, $k\ge1$: some partial assignment leaves at least
$\lfloor n/(2(3k)^{3^{d-1}-1})\rfloor$ variables free and makes $f$ constant. Hence
parity at depth $d$ needs at least $n^{1+1/(3^{d-1}-1)}/(3\sqrt2)$ edges. The paper
calls this the case $\theta=3$ (p. 694).

**Gates: Theorem 2 and Corollary 3 (p. 698).** For circuits of generalized monotone
(unate) gates, depth $d$, at most $N$ gates: some partial assignment leaves
$\lfloor n/2N^{2(d-1)}\rfloor$ variables free and fixes the output. Parity at depth $d$
needs at least $(n/2)^{1/(2(d-1))}$ gates.

**The lemmas behind them.** Lemma 3.1 (main lemma, p. 697): for a family $F$ of
generalized monotone functions on $n$ variables with total support $n\delta$, some
partial assignment leaves at least $n/(4\delta^2+2)$ variables free and leaves each
function depending on at most one variable. Lemma 6.1 (p. 704) is the weighted version
used in Section 6. The distribution on restrictions depends on the circuit (p. 694).
Proofs not read.

**The constant that Chen, Tell quote.** IPS write that Section 6 reduces the parameter
$\theta$ from 3 to $1+\sqrt2$ (pp. 694, 703), and that $\nu_i\in\Theta((1+\sqrt2)^i)$
(p. 703). Chen, Tell cite [IPS97] for $c=1+\sqrt2$ (pp. 1, 3). Scout's reading,
unaudited: the exponent $1/(\nu_d-1)$ of Corollary 4 is then $\Theta((1+\sqrt2)^{-d})$,
which is the form $n^{1+\Omega(c^{-d})}$ that Chen, Tell write on p. 3. Whether the form
without $\Omega$ (Chen, Tell p. 1 and abstract) follows for each fixed $d$ is not stated
in either source; proposed as a follow-up issue.

The upper bound side (p. 694): the Paturi, Saks construction gives $\theta=(1+\sqrt5)/2$.
Section 7 (p. 706): a positive answer to Problem 1 with $r=1$ would give $\Omega(n^2)$
edges at depth 2 and $\theta=(1+\sqrt5)/2$, matching the upper bound.

## 5. Seed check

Each seed sentence gets one verdict: confirmed, corrected, or not found.

### N11 (`e2/STATE.md`)

1. "If for every $c>1$ and all large $d$, threshold circuits of depth $d$ need
   $n^{1+c^{-d}}$ wires for certain $\mathsf{NC}^1$-complete functions, then
   $\mathsf{TC}^0\ne\mathsf{NC}^1$". **Confirmed.** Source: abstract, item 1, which has
   this form ("sufficiently large $d$"). Corollary 3, p. 3, states it with a weaker
   hypothesis: for every $c>1$, infinitely many $d$. The functions are BFE, $W_{S_5}$,
   W5-STCONN, each taken alone. Model: linear threshold gates with real weights,
   unbounded fan-in, non-uniform; size in wires.
2. "a fixed small $c>1$ already gives bounds for polynomial size". **Corrected.**
   Theorem 2, p. 3: for each target depth $d_0$ and size $n^k$ there is some
   $c=c(k,d_0)>1$ such that bounds $n^{1+c^{-d}}$ for infinitely many $d$ give a lower
   bound against depth $d_0$ and $n^k$ wires. One $c$ serves one target $(d_0,k)$, not
   all polynomial sizes. The value: Corollaries 21 and 27 and the remark on p. 18 show
   that $c<e^{1/(kd_0)}$ suffices (scout's inference that every such $c$ works for
   Theorem 2, Section 1A).
3. "Bounds of this form are proved for a fixed $c\approx2.41$." **Corrected.** The full
   text writes $n^{1+\Omega(c^{-d})}$ with $c=1+\sqrt2$ for the three functions (p. 3),
   obtained from parity through a reduction with linear overhead (footnote 5, citing
   [AK10]; not read). For parity the source is IPS 1997, Corollary 4, p. 703:
   $(n/11)^{1+1/(\nu_d-1)}$ edges for any threshold circuit of depth $d\ge2$ (scout's
   doubt on the unlayered case, Section 4, applies to the constant 11).
4. "The gap is the constant $c$." **Confirmed** as the paper's own reading (abstract;
   pp. 2 to 3). For lower bounds the paper shows that $c<e^{1/(kd_0)}$ suffices for a
   target $(d_0,k)$; for derandomization Theorem 4 assumes $c<\phi\approx1.618$ (scout's
   doubt on Theorem 4, Section 1B, applies).

Omission in N11 (not a sentence of the seed): the second bootstrapping theorem
(Theorem 4, derandomization, with Corollary 5) is absent. Scout's doubt on Theorem 4
applies to it.

### N20, row "Threshold circuits, depth $d$"

The row has three cells. One verdict each.

- Column "Best proved bound for an explicit function", cell "$n^{1+c^{-d}}$ wires".
  **Corrected.** Problem: parity (explicit). Model and basis: threshold circuits,
  linear threshold gates, unrestricted real weights, unbounded fan-in; Corollary 4 says
  "any threshold circuit" (scout's doubt on the unlayered case, Section 4, applies to
  the constant). Measure: edges. Depth: $d\ge2$. Uniformity: non-uniform. Bound:
  $(n/11)^{1+1/(\nu_d-1)}$ with $\nu_d\in\Theta((1+\sqrt2)^d)$ (Corollary 4, p. 703).
  The seed leaves $c$ unnamed; Chen, Tell write $1+\sqrt2$ with an $\Omega$ (p. 3).
- The word "best" in the column header. **Corrected** for depths 2 and 3: Chen, Tell,
  footnote 3, p. 1, report better bounds for depth-two circuits and for depth-three
  circuits with a top majority gate [KW16, not read]. For arbitrary constant depth Chen,
  Tell, p. 1, call the [IPS97] bound the best known, as of November 2018. I did not
  check later work.
- Column "Lemma", cell "Impagliazzo, Paturi, Saks 1997". **Confirmed.** The bound is
  obtained by a restriction lemma whose distribution depends on the circuit (Lemma 3.1,
  p. 697; Lemma 6.1, p. 704; p. 694). Gate bound in the same paper: $(n/2)^{1/(2(d-1))}$
  (Corollary 3, p. 698).

## 6. Abstract against full text

- Chen, Tell abstract: known bounds are "$n^{1+c^{-d}}$" with $c\approx2.41$. Full text,
  p. 3: $n^{1+\Omega(c^{-d})}$; footnote 12: $n^{1+\exp(-d)}$. (p. 1 has the form
  without $\Omega$.)
- Chen, Tell abstract, item 1: "for every $c>1$ and sufficiently large $d\in\mathbb N$".
  Corollary 3 needs only infinitely many $d$ for each $c$.
- Chen, Tell abstract, item 2: a fixed $1.61$. Theorem 4 allows any $1<c<\phi$; the
  precise form (Theorem 44) has $d'\ge d+7$ and wires $n^{1+c_1\phi^{-d'}}$, and its
  exceptional-input bound is $2^{n^{1-\phi^{-d'}}}$ (scout's doubt on Theorem 4,
  Section 1B, applies).
- Chen, Tell abstract: known algorithm with "$B(n)\approx2^{n^{1-(30/c)^d}}$". Full
  text, p. 5: $\delta=(d/30)(30/c)^d$.
- IPS abstract: $n^{1+c\theta^{-d}}$ edges with $c>0$ and $\theta\le3$. Full text,
  Section 6: $\theta=1+\sqrt2$, constant $11$, layered circuits in Theorem 3.

## 7. Not verified

- The STOC 2019 version of Chen, Tell: not opened. Its statements may differ.
- All proofs in Chen, Tell: read, not checked.
- The reduction from parity to BFE, $W_{S_5}$, W5-STCONN "with linear overhead"
  (footnote 5, [AK10, Sec. 1.2]): not read here; its depth cost is not stated in Chen,
  Tell.
- The completeness of BFE under the paper's encoding ([Bus87], [BIS90]): not read.
- [PS94], [BBL92] (parity upper bound), [Tel18], [CSS16], [KW16], [Wil13], [SW13],
  [BV14], [Gal+13], [Cap+02], [RRV02]: cited by Chen, Tell; not read.
- IPS: proofs of Lemmas 3.1, 3.2, 6.1 (Sections 4, 5, and p. 704) not read. The step
  from Theorem 3 (layered) to Corollary 4 (any circuit): scout's doubt, Section 4.
- IPS STOC 1993: pages 545 (after Lemma 4), 547 and the references were not read; the
  introduction (pp. 541 to 542) only in the text layer.
- That the author-page copy of IPS 1997 equals the publisher's PDF.
- Scout's arithmetic $e^{1/6}\approx1.18$; scout's inference on the range of $c$ in
  Theorem 2; scout's reading of the IPS exponent as $\Theta((1+\sqrt2)^{-d})$.
- Scout's doubts on Theorem 4 against Theorem 44, on the BFE encoding, and on the
  passage to unlayered circuits in IPS: readings of the text, unaudited.

## 8. Read depth

| Item | Version read | Depth |
| --- | --- | --- |
| Chen, Tell, whole report | ECCC TR18-199 | **full text** (run 2): every section and both appendices in the text layer; reference list skimmed. Proofs read, not checked |
| Chen, Tell, Theorems 2, 4, Corollaries 3, 5, 21, 27, Theorems 19, 44, 46, 50, 51, Propositions 35, 52, Corollary 45, Theorem 8 | ECCC TR18-199 | statements also checked on page images |
| Chen, Tell, Theorem 24 | ECCC TR18-199 | statement p. 19; proof in Appendix A (Theorem 50) read in run 2, not checked |
| IPS, Section 2, Theorems 1 to 3, Corollaries 1 to 5, Lemmas 3.1, 3.2, 6.1 | SICOMP 1997 | statements; proof of Theorem 1 from Lemma 3.1, of Theorem 2 from Lemma 3.2, of Corollary 5 and of Theorem 3 read, not checked |
| IPS, Sections 4, 5 and the proof of Lemma 6.1 | SICOMP 1997 | not read |
| IPS, STOC version | STOC 1993 | page images of pp. 543, 544, 545, 546, 548, 549; text layer of all pages for section headings |
| Overall | | Chen, Tell: full text. IPS: sections |
