# M-03. Statement sheet: Lipton, Williams 2013

Scout run of 8 Dec 2026. Status claimed: sourced, at the depth "full text" of the
authors' copy of the journal version (V2 below). The publisher's journal text (V3) and
the conference text (V1) were not opened: no open copy was found. Everything marked
"scout's remark" is my own reading and is unaudited. No proofs are given here.

## 0. Identification and versions

| Identifier | Resolves to (Crossref, 8 Dec 2026) | Check |
| --- | --- | --- |
| doi 10.1007/s00037-013-0069-5 | "Amplifying circuit lower bounds against polynomial time, with applications", Richard J. Lipton, Ryan Williams. computational complexity 22(2), pp. 311–343. Online 4 May 2013; issue June 2013 | title, first author, year match |
| doi 10.1109/CCC.2012.44 | "Amplifying Circuit Lower Bounds against Polynomial Time with Applications", Richard J. Lipton, Ryan Williams. 2012 IEEE 27th Conference on Computational Complexity, June 2012, pages registered as "1-9". The DOI redirects to IEEE Xplore document 6243376 | title, first author, year match |

| Version | Where | Date | Open copy | Read |
| --- | --- | --- | --- | --- |
| V1, conference | doi 10.1109/CCC.2012.44 | June 2012 | none found. IEEE Xplore refused automated access. Not on the authors' page, not on ECCC, not on arXiv | no |
| V2, journal, authors' copy | `https://people.csail.mit.edu/rrw/qbf-nc-journal-rev.pdf`. The publication list `https://people.csail.mit.edu/rrw/projects.html` links it as "Journal version" | no date in the file. Server date of the file 15 Jan 2017 (upload date, not the date of the text). 22 pages | yes | **full text, all 22 pages** |
| V3, journal, publisher | doi 10.1007/s00037-013-0069-5 | 2013 | none. Unpaywall and Semantic Scholar: closed. Springer refused automated access | no |
| Corrections | Crossref lists no update or correction to either DOI | — | — | — |
| Others | No ECCC report, no arXiv record found | — | — | — |

Why V2 is the journal text: its p. 1 footnote says a preliminary version appeared at
CCC 2012 [LW12]. It thanks referees and cites NSF grant CCF-1212372. Its reference
[BW12] still reads "to appear in CCC 2012".

**Version read for every statement below: V2.** Page numbers are V2 page numbers, not
journal pages 311–343. How V2 differs from V3: not determined. How V1 differs from V2
or V3: not determined. For the owner: V3 and V1 have no open copy.

## 1. The problems

**CircEval** (p. 2). Given a circuit $C$ and an input $x$, decide whether $C(x)=1$.
Encoding (p. 6, proof of Theorem 3.1): $C$ is a list of tuples $(i,j_1,j_2,g)$. Gate $i$
has type $g$ and takes its inputs from gates $j_1,j_2$. So fan-in is at most 2. The
paper names no basis for CircEval instances. In Section 5 (p. 14) circuits in the same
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
  not stated. Scout's remark: p. 5 speaks of "the number of gates", so size is probably
  the number of gates.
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
there is $\bar b(n)\le b(n)\cdot\mathrm{poly}(\log b(n))$ such that CircEval has
circuits of

- size $O\big(t(n)\log t(n)\cdot s(\bar b(n))\big)$,
- depth $O\Big(\dfrac{t(n)\log t(n)}{b(n)}\cdot d(\bar b(n))\Big)$,
- $O\big(s(\bar b(n))\log s(\bar b(n))\big)$ bits of non-uniformity.

Moreover, given those bits as extra input, the circuits are constructed in time
$O\big(t(n)\cdot\mathrm{poly}(\log t)\cdot s(\bar b(n))\big)$. Quantifier order:
$\forall b\ \exists\bar b$.

**Parameters, as the proof (pp. 7–8) fixes them.**
- $M$ decides CircEval in time $O(t)$. It is made oblivious and two-tape, $M'$, in time
  $t'=O(t\log t)$ (Hennie, Stearns; Pippenger, Fischer). Head positions at step $i$ are
  computable in $\mathrm{poly}(\log t)$ time (Appendix A, pp. 21–22).
- $M'$ is made block-respecting (Hopcroft, Paul, Valiant 1977): $t'/b$ time blocks of
  $O(b)$ steps; tapes cut into $O(t'/b)$ blocks of $O(b)$ cells; in each time block
  each head stays in one tape block. Footnote 1 (pp. 7–8): this is not needed; without
  it a node has in-degree 5 instead of 4.
- Computation graph $G_{M'}$ on $N=t'(n)/b(n)$ nodes, one per time block. Edge
  $(v,v')$ if $v$ immediately precedes $v'$, or if $v$ writes a tape block that is next
  read in $v'$. $G_{M'}$ is the same for all inputs of length $n$. It has $O(N)$ edges.
- **Number and size of the smaller instances.** The outputs of one block reduce to
  $O(b(n))$ instances of CircEval, each of size $\bar b(n)=b(n)\cdot\mathrm{poly}(\log b(n))$.
  Each is computed by one and the same circuit $C$ of size $S=s(\bar b)$ and depth
  $D=d(\bar b)$. In all, $N\cdot O(b)=O(t\log t)$ copies of $C$.
- $C'$ replaces each node of $G_{M'}$ by copies of $C$ and wires outputs to inputs
  along the edges. Size $O(t\log t\cdot S)$. Depth $O\big(\frac{t\log t}{b}\cdot D\big)$.
  Advice: $O(S\log S)$ bits, to encode $C$.
- **Uniformity of the reduction.** The paper says $C'$ "can be uniformly constructed,
  given access to $C$" (p. 8). The non-uniform part is the one circuit $C$ for
  instances of size $\bar b$.

Scout's remark: the lemma names no basis. $C'$ consists of copies of $C$ and wires, so
it seems to use the basis of $C$. How the fixed part of each block instance (the
circuit part of the CircEval instance) reaches each copy of $C$ is not discussed. Not
verified.

**Corollary 3.1** (p. 8; proof p. 9). Let $T(n)\ge n$. Assume CircEval has non-uniform
circuits of size $s(n)$ and depth $d(n)$. Then for all $b(n)$ with
$\Omega(\log T(n))\le b(n)\le T(n)$, every $L\in\mathsf{TIME}[T(n)]$ has circuits of size
$T(n)\cdot s(b(T(n))^{1+o(1)})$ and depth
$\dfrac{T(n)^{1+o(1)}}{b(T(n)^{1+o(1)})}\,d(b(T(n))^{1+o(1)})$, with
$s(b(T(n))^{1+o(1)})$ bits of non-uniformity. (Exponent placement as printed.)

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

**Contrapositive forms the paper states.**
- p. 2, after Theorem 1.1: to separate $\mathsf P$ from polynomial-size circuits of
  depth $n^{o(1)}$, it suffices to show CircEval
  $\notin\mathrm{SIZEDEPTH}[n^{1.001},n^{1-o(1)}]$ for circuits with $n^{.001}$-bit
  descriptions. "Any nontrivial size lower bound for sufficiently large depth implies
  $\mathsf{NC}\ne\mathsf P$."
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

**Place in the statement.** Lemma 3.1, the depth term $\frac{t\log t}{b}\cdot d(\bar b)$
(p. 7). It is the number $N=t'/b$ of time blocks times the depth of one block circuit.
The edges "$v$ immediately precedes $v'$" (p. 8) chain the blocks in time order.

**Place in the argument.** Theorem 1.1 (p. 9) takes $b=n^{\varepsilon/k}$, because one
block circuit has size about $b^k$ and the size budget is $n^{1+\varepsilon}$. Then
$N=n^{1-\varepsilon/k+o(1)}$ blocks, and the depth is
$n^{1-\varepsilon/k}\cdot n^{(\varepsilon/k)(1-\delta)}=n^{1-\delta\varepsilon/k}$.
So $\delta'=\delta\varepsilon/k<\varepsilon/k$.

**The paper's own words.** p. 7: by replacing each block with a low-depth circuit "we
get a 'somewhat low depth' circuit that has small size".

Scout's remarks (not in the paper). (a) The lemma bounds depth from above. That the
built circuit really has depth at least about $N$ is my reading of the chain of
"precedes" edges; not verified. (b) Even with polylogarithmic depth in hypothesis (1),
the bound of (2) is no better than $n^{1-\varepsilon/k+o(1)}$.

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

"Uniform" below: printed by a multitape Turing machine in the stated time (p. 5).

- **Theorem 1.2** (p. 3; restated and proved pp. 10–12). Let $c,d\ge1$ and $e<1$ with
  $c<(1-e+d)/d$. Then $\mathrm{QBF}\notin\mathsf{TIME}[n^{c+o(1)}]$, or CircEval has no
  circuits of size $n^{d+o(1)}$ and depth $n^{e+o(1)}$ (non-uniform). The proof uses
  Corollary 3.1 with $s=n^{d+o(1)}$, $d(n)=n^{e+o(1)}$, $b(n)=n^{\varepsilon/d}$.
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
  polylogarithmic depth. With **Proposition 1** (p. 16) as its main step.

## 6. Bounds the paper reports as known

For CircEval against non-uniform $\mathrm{SIZEDEPTH}$: **the paper reports none.**
The bounds it cites are for other problems or uniform models. Citation keys and data
as printed in V2; I did not resolve them.

| Problem | Model | Size | Depth | Uniformity | Citation (V2 page) |
| --- | --- | --- | --- | --- | --- |
| SAT | $\mathsf{TC}^0$ | no $n^{1+\delta}$, some $\delta>0$ | constant | LOGTIME | [AK10] JACM 57(3) 2010 (p. 5) |
| SAT | branching programs | no $n^{1+o(1)}$ | — | LOGSPACE | [For00] JCSS 60(2) 2000 (p. 5) |
| SAT | $\mathsf{NC}^1$ circuits | no $n^{1+o(1)}$ | $O(\log n)$ | LOGSPACE | [For00], attributed to Buhrman (p. 5) |
| SAT | $\mathsf{SAC}^1$ circuits | no $n^{1+o(1)}$ | $O(\log n)$ | LOGSPACE | [AKRRV01] CCC 2001 (p. 5) |
| Permanent | $\mathsf{TC}^0$ | no quasi-polynomial | constant | LOGTIME | [All99] Chicago J. TCS 1999 (p. 5) |
| Permanent | threshold circuits | no polynomial | $o(\log\log n)$ | LOGTIME | [KP09] CCC 2009 (p. 5) |
| Permanent | $\mathsf{TC}^0$ | no polynomial | constant | LOGTIME, connection language in polynomial time with $n^{o(1)}$ advice bits | [CK12], [K12] COCOON 2012 (p. 5) |
| some $L_k\in\mathsf{NP}$, each $k$ | circuits | no $O(n^k)$ | — | P-uniform | [Kan82] (p. 2) |
| QBF | $\mathsf{NC}$ | polynomial | polylog | LOGSPACE: excluded (space hierarchy). P-uniform: open [All89]. $n^{1+o(1)}$-time: open (Allender, personal communication) | (p. 3) |
| QBF, non-standard encoding | time | barely superlinear lower bound | — | — | [Will08] ECCC TR08-076 (p. 9) |
| PALINDROMES | one-tape Turing machine | not in time "$O(n^2)$" (as printed) | — | — | [Cob66] (p. 10) |

Also cited: [LV03] if $\mathsf P\subseteq\mathsf{NC}/\mathrm{poly}$ then
$\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t^{1-\varepsilon}]$ for some $\varepsilon>0$
(p. 5). [HPV77] $\mathsf{TIME}[t]\subseteq\mathsf{SPACE}[t/\log t]$ (p. 3).

Scout's remarks. The PALINDROMES row probably means "$o(n^2)$"; not verified. The paper
cites no lower bound for general circuits over a full binary basis. The row
"Circuits, full binary basis" of `e2/STATE.md` N20 ($3.1n-o(n)$, Li, Yang 2022) is not
from this paper.

## 7. Seed check (`e2/STATE.md` N12, N16)

**N12, sentence 1.** "If circuit evaluation has circuits of size $n^k$ and depth
$n^{1-\delta}$ for some $k,\delta$, then for every $\varepsilon>0$ there is $\delta'>0$
such that it has circuits of size $n^{1+\varepsilon}$ and depth $n^{1-\delta'}$."
**Confirmed**: Theorem 1.1, p. 2 (and p. 9). The seed omits: $k\ge1$, $\delta>0$; that
the theorem is an equivalence; that the amplified circuits need only
$\tilde O(n^\varepsilon)$ bits of non-uniformity; $\delta'=\delta\varepsilon/k$ (p. 9).
Circuits are non-uniform; the paper names no basis.

**N12, sentence 2 (seed S-L).** "If for some $\varepsilon>0$ and every $\delta'>0$
circuit evaluation has no circuits of size $n^{1+\varepsilon}$ and depth
$n^{1-\delta'}$, then it has no polynomial-size circuits of depth $n^{1-\delta}$ for any
$\delta$." **Not printed in this general form.** It is the contrapositive of the
direction (1)$\Rightarrow$(2) of Theorem 1.1; quantifiers checked by me
($\neg\forall\varepsilon\exists\delta'=\exists\varepsilon\forall\delta'\neg$;
$\neg\exists k\exists\delta=\forall k\forall\delta\neg$). Scout's derivation. The paper
prints the instances $\varepsilon=0.1$ (Corollary 3.2, p. 9) and $\varepsilon=0.001$
(p. 2). **Sharper form available:** the hypothesis need only hold against circuits
with $\tilde O(n^\varepsilon)$ bits of non-uniformity (the "Moreover" clause; p. 2
for $n^{.001}$-bit descriptions; p. 19). Read "any $\delta$" as "any $\delta>0$".

**N12, sentence 3.** "So $\mathsf P\not\subseteq\mathsf{NC}$." **Confirmed** as
"$\mathsf{NC}\ne\mathsf P$": Corollary 3.2, p. 9; abstract, "full separation of P and
NC". The paper does not say whether $\mathsf{NC}$ is uniform there. Scout's remark: the
hypothesis concerns non-uniform circuits, so the argument gives
$\mathsf P\not\subseteq\mathrm{SIZEDEPTH}[n^{O(1)},n^{1-\delta}]$ for every
$\delta>0$, hence $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$; p. 2 says "separate
P from polynomial-size, $n^{o(1)}$-depth circuits". "Which is more than the target":
a remark of the project; the paper says nothing about it.

**N12, status line.** The journal identifier resolves and matches. Read in V2 only.

**N16, "the reason offered".** What the paper says:
- **Corrected detail.** The self-reduction does not cut the input circuit into blocks.
  It cuts the run of an oblivious two-tape Turing machine that decides CircEval into
  $t'/b$ time blocks (Lemma 3.1, pp. 7–8). Each block is computed by copies of one
  small circuit for CircEval on instances of size $\bar b$.
- **For the first half.** The blocks are chained in time order; the depth is
  $O\big(\frac{t\log t}{b}\,d(\bar b)\big)$ (p. 7), and $n^{1-\delta'}$ with
  $\delta'=\delta\varepsilon/k$ in Theorem 1.1 (p. 9). The paper calls the result
  "somewhat low depth" (p. 7).
- **Neither for nor against** the claim that no $O(\log n)$-depth form exists. The
  paper does not discuss it.
- **Second half** (formulas; substitution multiplies sizes): not found. The paper does
  not treat formulas.
- **"Amplification is composition (N7)"**: not found.
- Related context in the paper: AK10's oracle self-reduction forces membership in
  $\mathsf{NC}$ (p. 2). For uniform polylog depth (QBF, Section 5) a different,
  recursive argument is used.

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

## 9. Not verified, and read depth

- **Read depth.** V2: full text, pp. 1–22, Appendix A included. Proofs of Sections 4
  and 5 read but not checked. V1, V3: not read.
- V2 equals V3 in statements and numbering: not verified.
- Text extracted with Ghostscript; checked against page images of pp. 1–3, 7–10, 12.
- The exponent arithmetic of p. 9 rechecked by me; it holds as printed.
- Citations of §6: as printed in V2; not resolved; not read.
- Scout's remarks in §§2, 4, 6, 7 are my reading, unaudited.
- Search for other versions: authors' page, ECCC keyword search, arXiv API, Crossref,
  Unpaywall, Semantic Scholar. dblp, IEEE Xplore and Springer refused automated access.
