# M-03. Statement sheet: Lipton, Williams 2013

Scout runs of 8 Dec 2026 (run 2 fixes the defects of the first audit). Status claimed:
sourced, at the depth "full text" of the authors' copy of the journal version (V2
below), for the statements transcribed from the source. Items marked "scout's
derivation" have the status derived, not sourced. The publisher's journal text (V3),
the conference text (V1) and a preliminary version (V0) were not opened: no open copy
was found. No proofs are given here.

## 0. Identification and versions

| Identifier | Resolves to (Crossref, 8 Dec 2026) | Check |
| --- | --- | --- |
| doi 10.1007/s00037-013-0069-5 | "Amplifying circuit lower bounds against polynomial time, with applications", Richard J. Lipton, Ryan Williams. computational complexity 22(2), pp. 311–343. Online 4 May 2013; issue June 2013 | title, first author, year match |
| doi 10.1109/CCC.2012.44 | "Amplifying Circuit Lower Bounds against Polynomial Time with Applications", Richard J. Lipton, Ryan Williams. 2012 IEEE 27th Conference on Computational Complexity, June 2012, pages registered as "1-9". The DOI redirects to IEEE Xplore document 6243376 | title, first author, year match |

| Version | Where | Date | Open copy | Read |
| --- | --- | --- | --- | --- |
| V0, preliminary version, authors' former page | `qbf-nc4.pdf`, linked as "Preliminary version" from `http://www.stanford.edu/~rrwill/projects.html` in the Wayback Machine capture of 25 Oct 2012 (`http://web.archive.org/web/20121025035629/http://www.stanford.edu/~rrwill/projects.html`). That entry reads "To appear in" CCC 2012 | listed by 25 Oct 2012 | none. The Wayback index holds no capture of `qbf-nc4.pdf` (queried for `stanford.edu` and `www.stanford.edu`) | no |
| V1, conference | doi 10.1109/CCC.2012.44 | June 2012 | none found. IEEE Xplore refused automated access. Not on arXiv. Whether V0 is the text of V1: not determined | no |
| V2, journal, authors' copy | `https://people.csail.mit.edu/rrw/qbf-nc-journal-rev.pdf`. The publication list `https://people.csail.mit.edu/rrw/projects.html` links it as "Journal version" | PDF metadata: CreationDate and ModDate 15 Dec 2012 (producer pdfTeX-1.40.13). No date in the printed text. Server date of the current file 15 Jan 2017. 22 pages | yes | **full text, all 22 pages** |
| V3, journal, publisher | doi 10.1007/s00037-013-0069-5 | online 4 May 2013 | none. Unpaywall and Semantic Scholar: closed. Springer refused automated access | no |
| Corrections | Crossref lists no update or correction to either DOI | — | — | — |
| Others | No arXiv record found. The ECCC keyword search returned no match for the title; whether that search page worked was not checked | — | — | — |

Why V2 is the journal text: its p. 1 footnote says a preliminary version appeared at
CCC 2012 [LW12]. It thanks referees and cites NSF grant CCF-1212372 (p. 19). Its
reference [BW12] still reads "To appear in" CCC 2012. The authors' former page, in
Wayback captures of 3 Jan 2013 and 7 Jun 2013, links `qbf-nc-journal-rev.pdf` as
"Journal version (new!)". A Wayback capture of 19 Sep 2015 of
`http://stanford.edu/~rrwill/qbf-nc-journal-rev.pdf` has the same SHA-256 as V2. The
metadata date of V2 (15 Dec 2012) precedes the online date of V3 (4 May 2013).

**Version read for every statement below: V2.** Page numbers are V2 page numbers, not
journal pages 311–343. How V2 differs from V3: not determined. How V0 or V1 differs
from V2 or V3: not determined. For the owner: V3, V1 and V0 have no open copy.

## 1. The problems

**CircEval** (p. 2). Given a circuit $C$ and an input $x$, decide whether $C(x)=1$.
Encoding (p. 6, proof of Theorem 3.1): $C$ is a list of tuples $(i,j_1,j_2,g)$. Gate $i$
has type $g$ and takes its inputs from gates $j_1,j_2$. Theorem 3.1 speaks of "the two
possible gates" that are input to gate $i$ (p. 6). The paper names no basis for
CircEval instances. In Section 5 (p. 14) circuits in the same
tuple format have $g\in\{\mathrm{INPUT},\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$. The input
length $n$ is the size of the instance (p. 9, proof of Corollary 3.1: "CircEval
instances of $Z=T(n)^{1+o(1)}$ size"). The encoding length is not fixed further.

**Theorem 3.1** (folklore; p. 6). CircEval is DQL-complete under polylog-time
reductions. For every $L\in\mathsf{DQL}$ there is a circuit family $\{C_n\}$ of
quasi-linear size with $x\in L\iff C_{|x|}(x)=1$. The family is polylog-time uniform:
from $n$ and a gate index $i$ (each in $O(\log n)$ bits), the triple $(j_1,j_2,g)$ is
computed in $\mathrm{poly}(\log n)$ time. Also CircEval $\in\mathsf{DQL}$ (Fischer 1974;
Pippenger 1977).

**Definitions** (pp. 4–5).
- $\mathsf{DQL}$: languages decided by a multitape Turing machine in time
  $n\cdot\mathrm{poly}(\log n)$. Polylog-time reduction: a constant $c$ and an algorithm
  that, with random access to $(x,i)$ for $i\le n(\log n)^c$, outputs bit $i$ of $R(x)$
  in time $O((\log n)^c)$.
- $\mathsf{AQL}=\bigcup_{k\ge1}\mathsf{ATIME}[n\log^k n]$.
- $\mathrm{SIZEDEPTH}[s(n),d(n)]$: languages recognised by a family of circuits of size
  $s(n)$ and depth $d(n)$ (pp. 2, 5). Non-uniform. Basis, fan-in and size measure are
  not stated. p. 5 says only that a $\mathcal C$-uniform $C_n$ with
  $\mathcal C\subseteq\mathsf{TIME}[t(n)]$ has at most $t(n)$ gates.
- $\mathcal C$-uniform family: a multitape Turing machine within class $\mathcal C$
  prints $C_n$ on input $1^n$ (p. 5). "$n^c$-time uniform" is this with
  $\mathcal C=\mathsf{TIME}[n^c]$.
- $b(n)$ **bits of non-uniformity** (p. 5): there are strings $s_n$ with
  $|s_n|\le b(n)$ and a polynomial-time algorithm $A$ with $A(1^n,s_n)=C_n$.
- Machine model: multitape Turing machine (p. 4).

**QBF** (pp. 4–5). Sentences
$\psi=(\exists x_1)(\forall x_2)\cdots(\exists x_n)\,\varphi(x_1,\dots,x_n)$ with
$\varphi$ a 3-CNF. Decide whether $\psi$ is true. **Theorem 2.1** (p. 5): QBF is
$\mathsf{AQL}$-complete under polylog-time reductions (implicit in Gurevich, Shelah
1989; see Fortnow 2000).

## 2. The self-reduction: Lemma 3.1 (Size Reduction Lemma), p. 7; proof pp. 7–8

The abstract calls it "a self-reduction for the Circuit Evaluation problem". The body
calls it the Size Reduction Lemma.

**Statement.** Hypotheses: (H1) CircEval is decided in time $t(n)$ by a multitape
Turing machine. (H2) CircEval has non-uniform circuits of size $s(n)$ and depth
$d(n)$. Conclusion: for every function $b(n)$ with $\Omega(\log n)\le b(n)\le t(n)$
there is $\tilde b(n)\le b(n)\cdot\mathrm{poly}(\log b(n))$ such that CircEval has
circuits of

- size $O\big(t(n)\log t(n)\cdot s(\tilde b(n))\big)$,
- depth $O\Big(\dfrac{t(n)\log t(n)}{b(n)}\cdot d(\tilde b(n))\Big)$,
- $O\big(s(\tilde b(n))\log s(\tilde b(n))\big)$ bits of non-uniformity.

Moreover, given those bits as extra input, the circuits are constructed in time
$O\big(t(n)\cdot\mathrm{poly}(\log t)\cdot s(\tilde b(n))\big)$. Quantifier order:
$\forall b\ \exists\tilde b$.

**Parameters, as the proof (pp. 7–8) fixes them.**
- $M$ decides CircEval in time $O(t)$. It is made oblivious and two-tape, $M'$, in time
  $t'=O(t\log t)$ (Hennie, Stearns; Pippenger, Fischer). Head positions at step $i$ are
  computable in $\mathrm{poly}(\log t)$ time (Appendix A, pp. 21–22).
- $M'$ is made block-respecting (Hopcroft, Paul, Valiant 1977): $t'/b$ time blocks of
  $O(b)$ steps; tapes cut into $O(t'/b)$ blocks of $O(b)$ cells; in each time block
  each head stays in one tape block. Footnote 1 (pp. 7–8): this is not needed; without
  it "the indegree of a node could be 5 instead of 4".
- Computation graph $G_{M'}$ on $N=t'(n)/b(n)$ nodes, one per time block. Edge
  $(v,v')$ if $v$ immediately precedes $v'$, or if $v$ writes a tape block that is next
  read in $v'$. $G_{M'}$ is the same for all inputs of length $n$. It has $O(N)$ edges.
- **Number and size of the smaller instances.** The outputs of one block reduce to
  $O(b(n))$ instances of CircEval, each of size $\tilde b(n)=b(n)\cdot\mathrm{poly}(\log b(n))$.
  Each is computed by one and the same circuit $C$ of size $S=s(\tilde b)$ and depth
  $D=d(\tilde b)$. There are $N$ blocks and $O(b(n))$ copies of $C$ per block (p. 8).
- $C'$ replaces each node of $G_{M'}$ by copies of $C$ and wires outputs to inputs
  along the edges. Size $O(t\log t\cdot S)$. Depth $O\big(\frac{t\log t}{b}\cdot D\big)$.
  Advice: $O(S\log S)$ bits, to encode $C$.
- **Uniformity of the reduction.** The paper says $C'$ "can be uniformly constructed,
  given access to $C$" (p. 8). The non-uniformity needed is "just $O(S\log S)$ bits,
  to encode $C$" (p. 8).

The lemma names no basis. The proof builds $C'$ from copies of $C$, with outputs fed to
inputs along the edges of $G_{M'}$ (p. 8). Not found in the source: how the inputs of a
block are turned into the CircEval instances that the copies of $C$ receive.

**Corollary 3.1** (p. 8; proof p. 9). Let $T(n)\ge n$. Assume CircEval has non-uniform
circuits of size $s(n)$ and depth $d(n)$. Then for all $b(n)$ with
$\Omega(\log T(n))\le b(n)\le T(n)$, every $L\in\mathsf{TIME}[T(n)]$ has circuits of size
$T(n)\cdot s(b(T(n))^{1+o(1)})$ and depth
$\dfrac{T(n)^{1+o(1)}}{b(T(n)^{1+o(1)})}\,d(b(T(n))^{1+o(1)})$, with
$s(b(T(n))^{1+o(1)})$ bits of non-uniformity. (Exponent placement as printed.) The
proof (p. 9) ends with a different size: "$T(n)^{1+o(1)}\cdot s(b(T(n))^{1+o(1)})$". Its
depth is the depth of the statement.

## 3. The amplification theorem: Theorem 1.1, p. 2; restated with proof p. 9

**Statement.** The following are equivalent.

1. $\exists k\ge1\ \exists\delta>0$: CircEval $\in\mathrm{SIZEDEPTH}[n^k,n^{1-\delta}]$.
2. $\forall\varepsilon>0\ \exists\delta'>0$: CircEval
   $\in\mathrm{SIZEDEPTH}[n^{1+\varepsilon},n^{1-\delta'}]$. Moreover, these circuits
   need at most $\tilde O(n^{\varepsilon})$ bits of non-uniformity: a polynomial-time
   algorithm generates them from $n^{\varepsilon}\cdot\mathrm{poly}(\log n)$ bits of
   advice.

Rule 4 entries. Problem: CircEval. Model: Boolean circuits ("Boolean circuits" in the
abstract). Basis and fan-in: not stated. Size measure: not defined (see §1). Depth:
$n^{1-\delta}$ in (1), $n^{1-\delta'}$ in (2). Uniformity: none assumed in (1);
$\tilde O(n^\varepsilon)$ bits of non-uniformity in (2).

**Parameters in the proof** (p. 9). (2) gives (1) at once. For (1) to (2): Lemma 3.1
with $b(n)=n^{\varepsilon/k}$ and $t(n)=n^{1+o(1)}$ (Theorem 3.1), and
$\delta'=\delta\cdot\varepsilon/k$. Size
$n^{1+o(1)}\cdot(n^{\varepsilon/k})^k=n^{1+\varepsilon+o(1)}$. Depth
$\frac{n^{1+o(1)}}{n^{\varepsilon/k}}\cdot(n^{\varepsilon/k+o(1)})^{1-\delta}\le
n^{1-(\varepsilon/k)\delta+o(1)}=n^{1-\delta'+o(1)}$. Non-uniformity
$n^{\varepsilon+o(1)}$. The $o(1)$ terms are removed "by simply adjusting $\delta'$ and
$b(n)$ to be a little smaller".

**Consequences the paper states.**
- p. 2, after Theorem 1.1: to separate $\mathsf P$ from polynomial-size circuits of
  depth $n^{o(1)}$, it suffices to show CircEval
  $\notin\mathrm{SIZEDEPTH}[n^{1.001},n^{1-o(1)}]$ for circuits with $n^{.001}$-bit
  descriptions. "That is, any nontrivial size lower bound for sufficiently large depth
  implies $\mathsf{NC}\ne\mathsf P$."
- **Corollary 3.2** (p. 9). If, for every $\delta>0$, CircEval has no circuits of size
  $n^{1.1}$ and depth $n^{1-\delta}$, then $\mathsf{NC}\ne\mathsf P$. No proof is
  printed. The paper does not say whether $\mathsf{NC}$ is uniform here.
- p. 19 (Discussion): to prove a non-uniform size-depth lower bound for CircEval it
  suffices to prove one against circuits with $o(n)$ bits of non-uniformity.
  **Proposition 2** (p. 19, proof sketch after Tourlakis 2001):
  $\mathsf{TIME}[n\log^4 n]\not\subseteq\mathsf{TIME}[O(n\log^2 n)]/n$. The paper adds
  that without the $n$-bit restriction every polynomial-time language might have
  linear-size circuits.

The general contrapositive, with $\varepsilon$ free, is not printed (see §7).

## 4. Where the depth stays nearly linear

**Place in the statement.** Lemma 3.1, the depth term $\frac{t\log t}{b}\cdot d(\tilde b)$
(p. 7). The proof (p. 8) gets it from "$N=\frac{t'(n)}{b(n)}$ blocks" and the depth
$D=d(\tilde b(n))$ of $C$. In $G_{M'}$, there is an edge $(v,v')$ when "$v$ immediately
precedes $v'$ in the computation": the final state and head positions of block $v$ are
needed for block $v'$ (p. 8).

**Place in the argument.** The proof of Theorem 1.1 (p. 9) sets $b(n)=n^{\varepsilon/k}$
and $t(n)=n^{1+o(1)}$. It gives no reason for this choice of $b$. It prints the size as
$n^{1+o(1)}\cdot(n^{\varepsilon/k})^k=n^{1+\varepsilon+o(1)}$ and the depth as
$\frac{n^{1+o(1)}}{n^{\varepsilon/k}}\cdot(n^{\varepsilon/k+o(1)})^{1-\delta}\le
n^{1-(\varepsilon/k)\delta+o(1)}=n^{1-\delta'+o(1)}$, with $\delta'=\delta\cdot\varepsilon/k$
before the final adjustment (§3).

**The paper's own words.** p. 7: by replacing each block with a low-depth circuit "we
get a 'somewhat low depth' circuit that has small size".

**What the paper says on small depth, $\mathsf{NC}$, $\mathsf{NC}^1$.**
- p. 1: Allender, Koucký [AK10]: if Balanced Formula Evaluation (BFE,
  $\mathsf{NC}^1$-complete) is in $\mathsf{TC}^0$, then BFE has $\mathsf{TC}^0$ circuits of
  size $n^{1+\varepsilon}$ for every $\varepsilon>0$; so modest $\mathsf{TC}^0$ lower
  bounds on BFE give $\mathsf{TC}^0\ne\mathsf{NC}^1$. Similar results hold for other
  problems in $\mathsf{NC}^1$ and $\mathsf{NL}$. All have the form: an
  $n^{1+\varepsilon}$ lower bound against a constant-depth class implies every
  polynomial lower bound against that class.
- p. 2: AK10 show that any problem with their "oracle self-reduction" property is
  already in $\mathsf{NC}$.
- p. 2: Theorem 1.1 makes $n^{1.001}$ size lower bounds and arbitrary polynomial size
  lower bounds "equivalent tasks for P problems in $n^{1-\delta}$ depth".
- p. 9: "even a modest size lower bound for $o(n)$-depth circuits is enough to
  separate P and NC".
- Section 5 (pp. 13–18): for QBF and **uniform** circuits of polylogarithmic depth the
  paper uses another argument: a recursive alternating simulation (Connect-C,
  Connect-D) with the recurrence
  $\mathrm{time}_D(n)\le\tilde O(n)+\mathrm{time}_D(n^{1-\varepsilon}\cdot\mathrm{poly}(\log n))$
  (p. 18).
- Not found after reading the full text: any statement on $\mathsf{NC}^1$ for CircEval,
  on formulas, or on whether a non-uniform amplification can reach depth $O(\log n)$
  or polylogarithmic depth.

## 5. The applications

"Uniform" below: printed by a multitape Turing machine in the stated time (p. 5). Rule 4
for every item of this section: time is on multitape Turing machines (p. 4); circuit
basis and size measure are not stated in the source.

- **Theorem 1.2** (p. 3; restated and proved pp. 10–12). Let $c,d\ge1$ and $e<1$ with
  $c<(1-e+d)/d$. Then $\mathrm{QBF}\notin\mathsf{TIME}[n^{c+o(1)}]$, or CircEval has no
  circuits of size $n^{d+o(1)}$ and depth $n^{e+o(1)}$. The CircEval circuits are not
  assumed uniform (p. 3). The proof uses Corollary 3.1 with $s=n^{d+o(1)}$,
  $d(n)=n^{e+o(1)}$, $b(n)=n^{\varepsilon/d}$, where $\varepsilon\in(0,d)$ (pp. 10–11),
  set to $\varepsilon=d/(d+1-e)$ (p. 11).
- p. 3, after Theorem 1.2: if CircEval has circuits of size $n^d$ and depth $n^e$, then
  $\mathsf{TIME}[t]\subseteq\mathsf{ATIME}[t^{1/c}]\subseteq\mathsf{SPACE}[t^{1/c}]$ (as
  printed).
- **Corollary 1.1** (p. 3; p. 13). QBF has no $O(n^{1.618})$-time uniform circuits of
  depth $n^{o(1)}$. ($c=d$, $e=o(1)$, $c<\varphi$.)
- **Corollary 1.2** (p. 3; p. 13). For all $\varepsilon>0$, QBF has no
  $O(n^{2-\varepsilon})$-time uniform circuits of size $n^{1+o(1)}$ and depth $n^{o(1)}$.
- **Corollary 1.3** (p. 3; p. 13). Either QBF is not solvable in time $n^{1+\varepsilon}$
  for some $\varepsilon>0$, or $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$.
- **Corollary 4.1** (p. 12). QBF has no circuits of size $n^d$ and depth $n^e$
  constructible in time $n^c$, for $c,d\ge1$, $e<1$, $c<(1-e+d)/d$. (The printed
  statement begins "For all $\varepsilon>0$"; $\varepsilon$ does not occur in it.)
- **Corollary 4.2** (p. 13). $\forall\varepsilon>0\ \exists c>1$: QBF has no circuits of
  size $n^c$ and depth $n^{1-\varepsilon}$ constructible in time $n^c$.
- **Theorem 1.3 = Theorem 5.1** (p. 3; p. 14). For all $\varepsilon>0$, QBF has no
  $n^{2-\varepsilon}$-time uniform circuits of size $n^{2-\varepsilon}$ and
  polylogarithmic depth. Its proof uses **Proposition 1** (p. 16).

## 6. Bounds and open questions the paper reports

For CircEval against non-uniform $\mathrm{SIZEDEPTH}$: **the paper reports no lower
bound.** The bounds it cites are for other problems or uniform models. Citation keys and
data as printed in V2; I did not resolve them. "n.s." means: not stated in the source.
"n.a." means: the row is a time bound, not a circuit bound, so the field does not
apply. For time rows the column "Size" holds the time.
For every row the source gives no basis and no size measure; the columns are kept for
rule 4. Where only a class is named, the depth column says so.

| Problem | Model | Basis | Size measure | Size | Depth | Uniformity | Status in the paper (V2 page) | Citation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SAT | $\mathsf{TC}^0$ circuits | n.s. | n.s. | none of size $n^{1+\delta}$, for some $\delta>0$ | n.s. (class $\mathsf{TC}^0$ named) | LOGTIME-uniform | proved: "Several uniform circuit lower bounds are known" (p. 5) | [AK10] JACM 57(3), 2010 |
| SAT | branching programs | n.s. | n.s. | none of size $n^{1+o(1)}$ | n.s. | LOGSPACE-uniform | proved (p. 5) | [For00] JCSS 60(2):337–353, 2000 |
| SAT | $\mathsf{NC}^1$ circuits | n.s. | n.s. | none of size $n^{1+o(1)}$ | n.s. (class $\mathsf{NC}^1$ named) | LOGSPACE-uniform | proved; "attributed to Buhrman" (p. 5) | [For00] |
| SAT | $\mathsf{SAC}^1$ circuits | n.s. | n.s. | none of size $n^{1+o(1)}$ | n.s. (class $\mathsf{SAC}^1$ named) | LOGSPACE-uniform | proved (p. 5) | [AKRRV01] CCC 2001, 295–302 |
| Permanent | $\mathsf{TC}^0$ circuits | n.s. | n.s. | none of quasi-polynomial size | n.s. (class $\mathsf{TC}^0$ named) | LOGTIME-uniform | proved (p. 5) | [All99] Chicago J. Theor. Comput. Sci., 1999 |
| Permanent | threshold circuits | n.s. | n.s. | none of polynomial size | $o(\log\log n)$ | LOGTIME-uniform | proved (p. 5) | [KP09] CCC 2009, 35–40 |
| Permanent | $\mathsf{TC}^0$ circuits | n.s. | n.s. | n.s. | n.s. (class $\mathsf{TC}^0$ named) | LOGTIME-uniform; connection language polynomial-time computable with $n^{o(1)}$ bits of non-uniformity | proved, "Very recently" (p. 5) | [CK12] COCOON 2012, 408–419; [K12] COCOON 2012, 420–432 |
| some $L_k\in\mathsf{NP}$, for every $k$ | circuits | n.s. | n.s. | none of size $O(n^k)$ | n.s. | P-uniform | known "since Kannan" (p. 2). Open: the same for a natural problem such as SAT, and even for a natural problem in $\mathsf{PSPACE}$ (pp. 2–3) | [Kan82] Inf. Control 55(1-3), 1982 |
| QBF | $\mathsf{NC}$ circuits | n.s. | n.s. | n.s. | n.s. (class $\mathsf{NC}$ named) | LOGSPACE-uniform | settled: "we know that QBF does not have LOGSPACE-uniform NC circuits (by the space hierarchy theorem)" (p. 3); "well known" (p. 10) | none given |
| QBF ($\mathsf{PSPACE}$) | $\mathsf{NC}$ circuits | n.s. | n.s. | n.s. | n.s. (class $\mathsf{NC}$ named) | P-uniform | open at the time of writing: "it is open whether PSPACE has P-uniform NC circuits" (p. 3); "still an open problem" (p. 10); asked again (pp. 18–19) | [All89] JACM 36(4), 1989 |
| QBF | $\mathsf{NC}$ circuits | n.s. | n.s. | n.s. | n.s. (class $\mathsf{NC}$ named) | $n^{1+o(1)}$-time uniform | formerly open: "it was even open" (p. 3; Allender, personal communication). The paper does not say in one sentence that it closes this. Scout's reading: its own results answer it: abstract, QBF has no "$n^c$-time uniform NC circuits, for all $c<2$"; Theorem 1.3 (p. 3); Corollary 1.2 (p. 3), of which p. 13 says it "shows that $n^{2-o(1)}$ time is required to produce $n^{1+o(1)}$ size, $n^{o(1)}$ depth circuits solving QBF" | none given |
| QBF | time; machine model n.s. at this place | n.a. | n.a. | time $n^{1+\varepsilon}$, some $\varepsilon>0$ | n.a. | n.a. | open: "a major open problem" to show QBF not solvable in time $n^{1+\varepsilon}$ for some $\varepsilon>0$ (p. 9); asked again for $n^{1.1}$ (p. 19) | none given |
| QBF, non-standard encoding | time; machine model n.s. | n.a. | n.a. | "barely-superlinear" time | n.a. | n.a. | proved: "a barely-superlinear time lower bound", "the only relevant result (to our knowledge)" (p. 9) | [Will08] ECCC TR08-076, 2008 |
| PALINDROMES | one-tape Turing machine | n.a. | n.a. | time "$O(n^2)$" (as printed) | n.a. | n.a. | known "since the 1960's": not solvable in "$O(n^2)$" time (p. 10) | [Cob66] |

Also cited as proved: [LV03] if $\mathsf P\subseteq\mathsf{NC}/\mathrm{poly}$ then
$\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t^{1-\varepsilon}]$ for some $\varepsilon>0$
(p. 5). [HPV77] $\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t/\log t]$ (p. 3).

Not found in the source: any lower bound for general circuits over a full binary basis.
The row "Circuits, full binary basis" of `e2/STATE.md` N20 ($3.1n-o(n)$, Li, Yang 2022)
is not from this paper.

## 7. Seed check (`e2/STATE.md` N12, N16)

One verdict per sentence: confirmed, corrected, or not found. Seed text quoted from
`e2/STATE.md`. Each verdict says what the paper prints, with page. The scout's own
derivations are kept apart, at the end of this section, with the status derived.

### N12

**N12.1.** "If circuit evaluation has circuits of size $n^k$ and depth $n^{1-\delta}$
for some $k,\delta$, then for every $\varepsilon>0$ there is $\delta'>0$ such that it has
circuits of size $n^{1+\varepsilon}$ and depth $n^{1-\delta'}$."
**Confirmed.** Theorem 1.1, direction (1)$\Rightarrow$(2), p. 2 (restated p. 9). The
paper also prints what the seed omits: $k\ge1$ and $\delta>0$; the theorem is an
equivalence; the amplified circuits need at most $\tilde O(n^\varepsilon)$ bits of
non-uniformity. The proof sets "$\delta'=\delta\cdot\varepsilon/k$" and then absorbs
the $o(1)$ terms "by simply adjusting $\delta'$ and $b(n)$ to be a little smaller"
(p. 9). The circuits are non-uniform; the paper names no basis.

**N12.2 (seed S-L).** "Contrapositive (seed S-L): if for some $\varepsilon>0$ and every
$\delta'>0$ circuit evaluation has no circuits of size $n^{1+\varepsilon}$ and depth
$n^{1-\delta'}$, then it has no polynomial-size circuits of depth $n^{1-\delta}$ for any
$\delta$." **Not found.** The paper prints this statement for no $\varepsilon$. What it
prints nearby:
- p. 2. Hypothesis: CircEval $\notin\mathrm{SIZEDEPTH}[n^{1.001},n^{1-o(1)}]$ "for
  circuits with $n^{.001}$-bit descriptions". Conclusion: that suffices "to separate P
  from polynomial-size, $n^{o(1)}$-depth circuits". Then, in words: "any nontrivial
  size lower bound for sufficiently large depth implies $\mathsf{NC}\ne\mathsf P$".
- Corollary 3.2, p. 9. Hypothesis: for every $\delta>0$, CircEval has no circuits of
  size $n^{1.1}$ and depth $n^{1-\delta}$. Conclusion: $\mathsf{NC}\ne\mathsf P$. No
  proof is printed.
- p. 19. To prove a non-uniform size-depth lower bound for CircEval, it suffices to
  prove one for circuits with "$o(n)$ bits of non-uniformity".

Neither p. 2 nor Corollary 3.2 has the conclusion of S-L (no circuits of size $n^k$
and depth $n^{1-\delta}$, for all $k$ and $\delta$). That S-L follows from Theorem 1.1
is derivation (a) below.

**N12.3.** "So $\mathsf P\not\subseteq\mathsf{NC}$" **Corrected** to the printed form.
The paper prints "$\mathsf{NC}\ne\mathsf P$": Corollary 3.2 (p. 9), and in words on
p. 2. The abstract says "a full separation of P and NC". The paper does not say whether
$\mathsf{NC}$ is uniform at these places. Under the convention of `e2/STATE.md` N1
(non-uniform unless said), "$\mathsf P\not\subseteq\mathsf{NC}$" is not the printed
statement. See derivation (b).

**N12.4.** "which is more than the target." **Not found.** The paper says nothing
about the project's target.

**N12, status line.** "Source: Lipton, Williams 2013 (journal), 2012 (conference)."
**Confirmed.** Both identifiers resolve and match (§0). The journal text was read in
the authors' copy V2 only.

### N16

**N16.1.** "No amplification theorem with a threshold $n^{1+\varepsilon}$ in size is
known to the analysis session for $\mathsf{NC}^1$ against $\mathsf{P}$."
**Not found** in this paper: it prints no amplification theorem whose hypothesis is a
size bound against $\mathsf{NC}^1$ circuits or circuits of depth $O(\log n)$. What it
prints: Theorem 1.1 has the size threshold $n^{1+\varepsilon}$ against circuits of depth
$n^{1-\delta'}$ (p. 2). Corollary 3.2 assumes that for every $\delta>0$ CircEval has
no circuits of size $n^{1.1}$ and depth $n^{1-\delta}$, and concludes
$\mathsf{NC}\ne\mathsf P$ (p. 9). $\mathsf{NC}^1$ occurs only on p. 1 (AK10, against $\mathsf{TC}^0$) and on
p. 5 (a uniform bound for SAT, §6). Whether a theorem with a threshold against depth
$n^{1-\delta'}$ counts as one "for $\mathsf{NC}^1$ against $\mathsf P$" is a question for
the chair and for M-07. The paper does not address it.

**N16.2.** "The reason offered (derived): the self-reduction of circuit evaluation cuts a
circuit into blocks that are evaluated one after another,"
**Corrected.** The paper cuts the run of an oblivious two-tape Turing machine that
decides CircEval into $t'/b$ time blocks, not the input circuit (Lemma 3.1, pp. 7–8).
Each block is computed by $O(b(n))$ copies of one circuit $C$ for CircEval on
instances of size $\tilde b$ (p. 8). Each block has an edge from the block that
"immediately precedes" it (p. 8).

**N16.3.** "so the amplified circuit has depth $n^{1-\delta'}$,"
**Confirmed.** Theorem 1.1 (pp. 2, 9). The depth bound of Lemma 3.1 is
$O\big(\frac{t\log t}{b}\cdot d(\tilde b)\big)$ (p. 7). The paper calls the result
"somewhat low depth" (p. 7).

**N16.4.** "not $O(\log n)$;"
**Not found.** The paper states only upper bounds on the depth of its construction. It
does not discuss whether depth $O(\log n)$ or polylogarithmic depth can be reached for
CircEval.

**N16.5.** "and for formulas, substitution multiplies sizes."
**Not found.** The paper does not treat formulas.

**N16.6.** "At this level amplification is composition (N7), and its currency is depth
per level, not size."
**Not found.**

What the paper prints nearby, for M-07: AK10 show that any problem with their "oracle
self-reduction" property is already in $\mathsf{NC}$ (p. 2). Section 5 (pp. 13–18)
assumes that QBF has $n^k$-time uniform circuits of polylogarithmic depth and derives a
contradiction by a recursive alternating algorithm for the connection language
(Connect-C, Connect-D).

### Scout's derivations (status derived, not sourced)

(a) S-L is the contrapositive of the direction (1)$\Rightarrow$(2) of Theorem 1.1.
Quantifiers: $\neg\forall\varepsilon\exists\delta'=\exists\varepsilon\forall\delta'\neg$
and $\neg\exists k\exists\delta=\forall k\forall\delta\neg$, with $k\ge1$, $\delta>0$.
The first audit rechecked this by enumeration over finite models
(`ledger/2026-12-08-M-03-auditor-1.md`). Through the "Moreover" clause, the hypothesis
of S-L may be restricted to circuits with $\tilde O(n^\varepsilon)$ bits of
non-uniformity. The paper states such a restriction for $n^{.001}$-bit descriptions
(p. 2) and for $o(n)$ bits (p. 19), not for S-L.

(b) Under the hypothesis of S-L, (a) gives CircEval
$\notin\mathrm{SIZEDEPTH}[n^k,n^{1-\delta}]$ for all $k\ge1$, $\delta>0$. CircEval is in
$\mathsf{DQL}$ (Theorem 3.1, p. 6). With the standard inclusion of non-uniform
$\mathsf{NC}$ in $\mathrm{SIZEDEPTH}[n^{O(1)},n^{1-\delta}]$, this gives
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$. Not audited.

## 8. Abstract against full text

- Abstract, QBF item: "$c,d>1$", "$\mathsf{TIME}[n^c]$", "$n^d$ size and $n^e$ depth".
  Theorem 1.2: $c,d\ge1$, and $n^{c+o(1)}$, $n^{d+o(1)}$, $n^{e+o(1)}$.
- Abstract: "$\tilde O(n^\varepsilon)$ bits of non-uniformity to construct". Body: a
  polynomial-time algorithm builds the circuits from that advice (definition p. 5).
- Abstract: "strong enough depth lower bounds … imply a full separation of P and NC
  (even with a weak size lower bound)". Body (Corollary 3.2): the bound needed is a
  size bound $n^{1.1}$ against every depth $n^{1-\delta}$; whether NC is uniform is not
  said.
- Abstract: "self-reduction". Body: a circuit construction from one small circuit for
  CircEval, over a time-block decomposition of a Turing machine for CircEval. No
  oracle reduction is stated.
- Abstract: "This implies unconditional polynomial-time uniform circuit lower bounds
  for solving QBF." Body: the uniform lower bounds hold for circuits constructible in
  time $n^c$ with $c<(1-e+d)/d$ (Corollary 4.1, p. 12). The paper instantiates it
  (pp. 12–13): time $O(n^{1.618})$ for depth $n^{o(1)}$ (Corollary 1.1); time
  $O(n^{2-\varepsilon})$ for size $n^{1+o(1)}$ and depth $n^{o(1)}$ (Corollary 1.2).
  Section 5 adds time $n^{2-\varepsilon}$ for size $n^{2-\varepsilon}$ and
  polylogarithmic depth (Theorem 1.3). The body calls the
  separation of $\mathsf{PSPACE}$ from P-uniform $\mathsf{NC}$ open (p. 3; "still an
  open problem", p. 10; asked again, pp. 18–19).

## 9. Not verified, and read depth

- **Read depth.** V2: full text, pp. 1–22, Appendix A included. Proofs of Sections 4
  and 5 read but not checked. V0, V1, V3: not read.
- V2 equals V3 in statements and numbering: not verified.
- Text extracted with Ghostscript. Formulas checked on page images: run 1, pp. 1–3,
  7–10, 12 at 110 dpi; run 2, pp. 2, 3, 5, 8–11, 13, 14, 18, 19 at 150 dpi and p. 7 at
  300 dpi.
- The exponent arithmetic of p. 9 rechecked by me; it holds as printed.
- Citations of §6: as printed in V2; not resolved; not read.
- Scout's derivations (§7) and the scout's reading in the §6 row on
  $n^{1+o(1)}$-time uniform $\mathsf{NC}$: status derived, unaudited except where §7
  says so.
- Search for other versions: authors' current page; the authors' former Stanford page
  in Wayback captures of 25 Oct 2012, 3 Jan 2013 and 7 Jun 2013; the Wayback index for
  `qbf-nc4.pdf` and `qbf-nc-journal-rev.pdf`; ECCC keyword search (result not
  verified); arXiv API; Crossref; Unpaywall; Semantic Scholar. dblp, IEEE Xplore and
  Springer refused automated access.
