# K-02. Statement sheet: Karchmer, Raz, Wigderson 1995

Scout runs 1 and 2 of 8 Dec 2026 (run 2 answers `ledger/2026-12-08-K-02-auditor-1.md`).
Status claimed: sourced. Section 8 gives one read depth for the whole sheet. Everything
marked "scout's remark" or "scout's reading" is my own and is unaudited. No proofs are
given here.

## 0. Identification and versions

| Version | Identifier | Resolves to | Check | Opened |
| --- | --- | --- | --- | --- |
| Conference | doi 10.1109/SCT.1991.160273 | Crossref: "Super-logarithmic depth lower bounds via direct sum in communication complexity", M. Karchmer, R. Raz, A. Wigderson, Proc. Sixth Annual Structure in Complexity Theory Conference, 1991, pp. 299 to 304 (no issue date in Crossref) | title, first author, year match | no |
| Journal | doi 10.1007/BF01206317 | Crossref: "Super-logarithmic depth lower bounds via the direct sum in communication complexity", Mauricio Karchmer, Ran Raz, Avi Wigderson, computational complexity 5 (3-4), pp. 191 to 204, published in print September 1995 | title, first author, year match | publisher copy: no |
| Author copy of the journal text | `https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KRW91/krw91.ps` | PostScript, 15 pages. DSC header: title `dirsumrev.dvi`, TeX output 20 Feb 1996, dvips run 7 Aug 2000. It has key words, subject class 68Q99, running head "Depth Bounds via Direct Sum", "Manuscript received 15 December 1994"; scout's reading: this is the journal's house style. Its acknowledgements say a preliminary version appeared in the 6th Structure in Complexity Theory. Pages numbered 1 to 15, not 191 to 204 | title and authors match the journal | **yes: this is the copy read** |
| Abstract only | `https://www.math.ias.edu/~avi/PUBLICATIONS/ABSTRACT/krw95.pdf` | one page: title, authors, abstract | match | yes |
| Corrections | none found | Crossref metadata of the journal DOI has empty `relation` and `update-to` fields. No further search for errata | not determined | n/a |

**Titles.** The journal's own reference [14] (author copy, p. 14) cites the conference
paper as "On Proving Super-Logarithmic Depth Lower Bounds via the Direct Sum in
Communication Complexity", without page numbers. Crossref gives the shorter title above.
Which title is printed in the proceedings is not verified.

**Version read.** Every statement below was read in the author copy. It is the latest
open version that I found. The printed journal text (Springer) was not opened. Whether
the author copy equals the printed text word for word is not verified. Its date (TeX
output 20 Feb 1996) is after the print date (September 1995) that Crossref gives. Scout's
remark: the file name `dirsumrev` suggests a revised file; nothing in the file says so.
Page numbers below are pages of the author copy ("p. 7" means page 7 of 15). The
journal's page numbers could not be checked.

**Partial comparison with the printed version.**
- Publisher's landing page, `https://link.springer.com/article/10.1007/BF01206317`: not
  opened in either run. A plain request returned a script check page ("Client
  Challenge"). The fetch tool got a redirect to an authorization endpoint of the
  publisher; following that redirect was refused by the permission system of this
  session, and I did not try other ways round it. The audit
  (`ledger/2026-12-08-K-02-auditor-1.md`) reports the landing page open, with: the
  abstract identical to the author copy's; received 15 Dec 1994; issue date September
  1995; issue "3"; 22 references in the author copy's order; [13] and [14] worded "Ann.
  IEEE Conf." against "Ann. Symp."; the PDF closed. Not verified by me.
- Crossref record of doi 10.1007/BF01206317 (metadata deposited by the publisher, read
  in full on 8 Dec 2026): volume 5, issue "3-4", pages 191 to 204, print date September
  1995, 22 references. The 22 references are in the same order as those of the author
  copy (pp. 13 to 14, read on the page images) and name the same works. Wording differs
  in three: [5] "Personal communication, 1990" in Crossref against "Private
  communication, (1990)" in the author copy; [13] "Proc. 7th Ann. IEEE Conf. Structure
  in Complexity Theory" in Crossref against "Proc. 7th Ann. Symp. Structure in
  Complexity Theory" in the author copy; [14] the same pair with "6th". The rest
  differ only in form: punctuation, the encoding of $\pi$, an "and" before the last
  author in Crossref ([2], [4], [6], [7], [9], [13] to [16], [18]), and "Personal"
  capitalized in Crossref in [17] and [20] where the author copy has "personal". Not
  verified: that the Crossref deposit reproduces the printed reference list.
- The text of the theorems in print could not be compared.

**How the conference version differs.** Not read, so not compared statement by
statement. The journal text reports one difference (p. 9): in the conference version
([14]) the authors conjectured that the upper bound $C(U_{k,n})\le kn(1+o(1))$ for the
universal relation for composition (Section 1 below) is tight; the journal reports that
conjecture as proved by Edmonds, Impagliazzo, Rudich, Sgall (FOCS 1991) and cites a
stronger bound of Håstad and Wigderson. Scout's inference from that sentence, not
checked in the conference version: $U_{k,n}$ was defined there; the report of Theorems
6.2 and 6.3 and the remark after them were written later. The journal also cites Håstad,
FOCS 1993 (Theorem 4.3, p. 7) and a 1992 personal communication of Pudlák (p. 6),
both dated after 1991, the year of the conference. Scout's inference, not checked in the
conference version: those two passages are not in the conference version in their
present form.

**Numbering.** All theorem-like items share one counter per section (Definition 2.4,
Lemma 2.5, Theorem 2.6, ...). There is no environment named "Conjecture" in the
journal text. The word occurs in the body only on p. 9 (form F below), and in the title
of reference [3] (Bshouty, "On the Extended Direct Sum Conjecture", p. 13).

## 1. Definitions

Convention of this sheet: $D(f)$ and $KW_f$ are as in `e2/STATE.md` (fan-in 2,
$\{\wedge,\vee\}$, negations at the inputs). The paper writes $C(R)$ and $d(f)$.

**1.1 Communication complexity of a relation** (Section 2, p. 2; no number). For finite
$X,Y,Z$ and $R\subseteq X\times Y\times Z$, player I gets $x\in X$, player II gets
$y\in Y$, and they must agree on some $z$ with $(x,y,z)\in R$. $C(R)$ is the
communication complexity of this game. The paper does not say "deterministic" in the
definition. Scout's remark: every bound in the paper is used as deterministic
complexity; the word is absent. Logarithms are base 2 (footnote 1, p. 2).

**1.1a Rank bound** (Proposition 2.1, p. 2, cited from Mehlhorn and Schmidt [16]). For
a function $F\colon X\times Y\to Z$, take any field $K$ with $Z\subseteq K$ and the
matrix $M(F)$ with rows indexed by $X$, columns by $Y$, entry $F(x,y)$. Then
$C(F)\ge\log\operatorname{rk}M(F)$, rank over $K$. The proofs of Proposition 3.4
(p. 5) and Theorem 7.2 (p. 10) use it by number.

**1.2 Depth** (p. 2; no number). For $f\colon\{0,1\}^n\to\{0,1\}$, $d(f)$ is "the
minimal depth of a boolean circuit computing $f$". The paper states **no** convention on
fan-in, basis or negations. For monotone $f$, $d_m(f)$ is the least depth of a monotone
circuit (p. 3). Our notation: $d(f)=D(f)$ when the convention of Karchmer and Wigderson
is read in (fan-in 2, $\wedge,\vee$, negated inputs); this reading is the scout's and
is not stated in the paper. Size measure: the paper's statements bound depth and
communication only. Page 7 says that Theorems 4.2 and 4.3 have formula-size versions,
and does not state them.

**1.3 The communication task of a function** (p. 3; no number). $[n]=\{1,\dots,n\}$.
$R_f\subseteq f^{-1}(1)\times f^{-1}(0)\times[n]$ with $(x,y,i)\in R_f$ iff
$x_i\ne y_i$. Our notation: $R_f=KW_f$.
**Theorem 2.2** (p. 3, cited from Karchmer, Wigderson): for every $f$,
$d(f)=C(R_f)$.

**1.4 Monotone task** (p. 3; no number). For monotone $f$, $\min(f)$ and $\max(f)$ are
the sets of minterms and maxterms, as subsets of $[n]$. $R^m_f\subseteq
\min(f)\times\max(f)\times[n]$ with $(p,q,i)\in R^m_f$ iff $i\in p\cap q$.
**Theorem 2.3** (p. 3, cited): for every monotone $f$, $d_m(f)=C(R^m_f)$.

**1.5 Reductions** (Definition 2.4 and Lemma 2.5, p. 3). $R\le R'$ if there are maps
$\phi_I\colon X\to X'$, $\phi_{II}\colon Y\to Y'$, $\psi\colon Z'\to Z$ with: for every
$(x,y)$, if $(\phi_I(x),\phi_{II}(y),z')\in R'$ then $(x,y,\psi(z'))\in R$. Lemma 2.5:
$R\le R'$ implies $C(R)\le C(R')$. Informal variant (p. 3): $R\le_\alpha R'$ if a
protocol solves $R'$ on the mapped inputs and then $\alpha$ more bits solve $R$; then
$C(R)\le C(R')+\alpha$.

**1.6 Disjointness** (p. 3; Theorem 2.6 and Corollary 2.7, p. 4). $I_n(S,T)=0$ iff
$S\cap T=\emptyset$, for $S,T\subseteq[n]$. For $l\le n/2$, $I_{l,n}$ is the same on
$l$-subsets. Theorem 2.6 (cited from Kantor): over the reals
$\operatorname{rk}M(I_n)=2^n$ and $\operatorname{rk}M(I_{l,n})=\binom nl$.
Corollary 2.7: $C(I_n)\ge n$ and $C(I_{l,n})\ge\log\binom nl$.

**1.7 Direct sum of relations** (Definition 3.1, p. 4). For $R\subseteq X\times Y\times
Z$ and $R'\subseteq X'\times Y'\times Z'$, $R\otimes R'\subseteq(X\times X')\times
(Y\times Y')\times(Z\times Z')$ holds at $((x_1,x_2),(y_1,y_2),(z_1,z_2))$ iff
$(x_1,y_1,z_1)\in R$ and $(x_2,y_2,z_2)\in R'$. The authors also call it the tensor
product. $R^{(1)}=R$, $R^{(k)}=R\otimes R^{(k-1)}$.

**1.8 Amortized complexity** (Definition 3.2, p. 4).
$\Phi(R)=\inf_k \frac1k\,C(R^{(k)})$.

**1.9 Composition of functions** (Section 4, pp. 5 to 6; no number). $B_n$ is the set
of all Boolean functions of $n$ variables. For $f\in B_n$ and $g\in B_m$,
$f\diamond g\colon\{0,1\}^{nm}\to\{0,1\}$,
$(f\diamond g)(\vec X_1,\dots,\vec X_n)=f(g(\vec X_1),\dots,g(\vec X_n))$ with
$\vec X_i\in\{0,1\}^m$. $f^{(1)}=f$ and $f^{(k)}=f\diamond f^{(k-1)}$ (p. 6). Our
notation: the same operation as N4, outer function first; the paper's letters $n,m$
are the arities of outer and inner function, the reverse of N4's letters. $f^{(k)}$ is
N7's $f^{\diamond k}$.

**1.10 Universal relation for composition $U_{k,n}$** (Section 6, p. 8; no number). $T$
is the balanced tree of degree $n$ and depth $k$. Each player holds a labelling of all
nodes of $T$ by $\{0,1\}$: $\varphi_I$, $\varphi_{II}$. The pair is legal if (1)
$\varphi_I(r)\ne\varphi_{II}(r)$ at the root $r$, and (2) if
$\varphi_I(v)\ne\varphi_{II}(v)$ then some son $u$ of $v$ has
$\varphi_I(u)\ne\varphi_{II}(u)$. On a legal pair the players must agree on a leaf $l$
with $\varphi_I(l)\ne\varphi_{II}(l)$; on an illegal pair any answer is accepted.
Scout's remarks: (a) condition (2) must be read for internal nodes $v$ only, otherwise
no pair is legal; the paper does not say so. (b) This is **not** the "universal
relation" of the glossary (`EXPEDITION-2.md`, Appendix C), the task of finding a
difference between two distinct strings. That task is, up to the root labels, the case
$k=1$, $U_{1,n}$. (c) $U_{k,n}$ abstracts every level of the tree, so it is a
composition of $k$ universal relations, not a function composed with one universal
relation.

**1.11 Monotone universal relation $U^m_{k,n}$** (Section 7, pp. 9 to 10). Same tree.
Legal if (1) $\varphi_I(r)=\varphi_{II}(r)=1$ and (2) if
$\varphi_I(v)=\varphi_{II}(v)=1$ then some son $u$ has $\varphi_I(u)=\varphi_{II}(u)=1$.
Goal: a leaf with both labels 1, on a legal pair.

**1.12 The function $I^{(\wedge k)}_n$** (proof of Theorem 7.2, p. 10). The players get
$k$ pairs of subsets of $[n]$, one set of each pair each. Output 1 iff all $k$ pairs
intersect. $M(I^{(\wedge k)}_n)$ is the $k$-th tensor power of $M(I_n)$.

## 2. The conjecture in the authors' form

The journal text labels none of the following a conjecture. In the body, the words
"conjectured" and "conjecture" occur only on p. 9, for the universal relation (form F
below). The other forms are an observation that motivates the paper, open questions,
stated beliefs and intuitions, the hypotheses of Theorems 5.1 and 5.2, and a plan.
Forms A to F keep the labels of run 1; G, H, I were added in run 2.

- **A. Open Question 4.1** (p. 6). What is the relation between $C(R_{f\diamond g})$
  and $C(R_f)+C(R_g)$? Quantifier over $f,g$: not stated in the source. Error term:
  not stated in the source.
- **B. Belief** (p. 6, the sentence that opens the second paragraph of the page; the
  next paragraph ends with "A natural question here to ask is", and Open Question 4.1
  follows): $C(R_{f\diamond g})$ "may be related to" $C(R_f)+C(R_g)$. Repeated on p. 11 as "our belief that
  $C(R_{f\diamond g})$ is close to $C(R_f)+C(R_g)$". Quantifier and error term: not
  stated in the source.
  Context given on p. 6: $C(R_{f\diamond g})\le C(R_f)+C(R_g)$ always; Sipser: strict
  inequality for $f=g=x_1\oplus x_2\oplus x_3$; Pudlák: for $f=g=T^n_2$ (threshold 2 on
  $n$ bits), $C(R_{f\diamond g})\le C(R_f)+C(R_g)-\log\log n$. "We know of no example
  that achieves a bigger gap" (p. 6). The paragraph ends by announcing that the next
  section argues: if $C(R_{f\diamond g})$ is not too far from $C(R_f)+C(R_g)$, then
  $\mathsf{NC}^1\ne\mathsf P$.
- **C. Hypothesis of Theorem 5.1** (p. 7). For some $\varepsilon$ with
  $1\ge\varepsilon>0$, every $f$ satisfies
  $C(R_{f\diamond f})\ge(1+\varepsilon)\,C(R_f)$. Self-composition only;
  multiplicative; quantifiers: $\exists\varepsilon\,\forall f$. The statement says
  "every $f$" and fixes no arity.
- **D. Hypothesis of Theorem 5.2** (p. 8). "for a random function $f$ and for every
  $g$", $C(R_{f\diamond g})\ge\varepsilon\cdot C(R_f)+C(R_g)$. Additive in $C(R_g)$, a
  fraction $\varepsilon$ of $C(R_f)$. The statement does not quantify $\varepsilon$ and
  does not define "random function". In the proof the hypothesis is applied with $f$
  one of $k$ random functions on $\log n$ variables and $g$ a composition of the others.
- **E. Plan of Section 9** (pp. 12 to 13). Stated target: a "plan to show
  $\mathsf{NC}^1\ne\mathsf{NC}^2$" (p. 12). It follows two intuitions named just before
  it (p. 12): (i) to solve $R_{f\diamond g}$ one has to solve an instance of $R_f$ and
  one of $R_g$; (ii) one cannot save much by solving two problems together. The plan:
  (1) show that $C(R_{f^{(k)}})$ is close to $C(R_f^{(k)})$ (composition against
  direct sum); (2) show there is a hard $f\in B_n$ with $C(R_f^{(k)})=\omega(k\log n)$.
  Quantifiers as the source gives them. In (1): $f$ and $k$ are not quantified, and
  "close" is not measured: not stated in the source. In (2): there exists $f\in B_n$;
  $k$ is not quantified; which variable tends to infinity in $\omega(k\log n)$, $n$ or
  $k$ or both, is not stated in the source. The paper notes that item (2) asks for
  existence, not an explicit construction (p. 13). Open Question 9.1 (p. 13): is there
  $f\in B_n$ with $\Phi(R_f)=\omega(\log n)$? The variable of the limit is not stated
  in the source. The monotone analogue (p. 11): if a monotone $f$ had
  $C((R^m_f)^{(k)})=\omega(k\log n)$, then $m\mathsf{NC}^1\ne m\mathsf P$ would follow
  "by the above considerations". There the quantifiers over $f$ and $k$, the limit, and
  the meaning of $n$ are not stated in the source.
- **F. The conjecture of the conference version**, as reported on p. 9:
  $C(U_{k,n})\le kn(1+o(1))$ is tight. Reported as proved (Theorem 6.2). The
  quantifiers over $k$ and $n$ and the form of "tight" are not stated in the source.
- **G. Key observation** (p. 2, Introduction). In terms of depth: if the depth of the
  composition of two functions is close to the sum of their depths, then
  $\mathsf{NC}^1\ne\mathsf P$. The paper adds that this gives an explicit family of
  functions, quite different from $\mathsf P$-complete ones, on which the approach can
  lead to super-logarithmic lower bounds. Quantifier over the two functions and the
  meaning of "close": not stated in the source.
- **H. Open Question 3.3** (p. 4). What is the relation between $C(R\otimes R')$ and
  $C(R)+C(R')$? Quantifier over $R,R'$: not stated in the source. Context on p. 4:
  $C(R\otimes R')\le C(R)+C(R')$, "clearly"; Feder, Kushilevitz and Naor give an
  example with $C(R\otimes R)=C(R)+O(1)$, where $C(R)=O(\log n)$; for
  non-deterministic complexity, they proved that the saving is never more than an
  additive $O(\log n)$.
- **I. Belief about amortized complexity** (p. 13). "We believe that $\Phi$ is not far
  from $C$." Quantifier over $R$ and the measure of "not far": not stated in the
  source. Context on p. 13: Khrapchenko's bound is additive under $\otimes$, so
  $\Phi(R_{\oplus_n})\ge2\log n$; $\Phi(U_{1,n})\ge n-1$ is "not hard to show".

**How the paper itself relates its forms.** Only what the text says, with pages. No
ranking of mine.

- pp. 1 to 2: the authors' main interest is in relations, because communication
  complexity of relations is equivalent to circuit depth; in particular they
  "informally relate" the direct-sum question to the complexity of composition.
- p. 6: the reason given for B. If the inputs are such that $x_i=y_i$ forces
  $\vec X_i=\vec Y_i$, an answer $(i,j)$ to $R_{f\diamond g}$ gives an answer $i$ to
  $R_f$ and an answer $j$ to an instance of $R_g$. The paragraph after Open Question
  4.1 ends with the announcement that the next section argues: if
  $C(R_{f\diamond g})$ is not too far from $C(R_f)+C(R_g)$, then
  $\mathsf{NC}^1\ne\mathsf P$.
- p. 7, before Theorem 5.1: the theorem shows that "some possible answers to question
  4.1" imply $\mathsf{NC}^1\ne\mathsf P$. The next sentence reads: "Note that the
  condition we need is much weaker than the separation provided by the examples in the
  previous section." The source does not say which examples are meant. Two readings
  follow; neither is stated by the source, and this sheet does not choose between them.
  - Reading 1 (scout's reading, after audit 2): the examples are the gap constructions
    of Section 4, Sipser's and Pudlák's (p. 6). Section 4 uses the word "example" for
    Pudlák's construction and in "We know of no example that achieves a bigger gap".
    On this reading the hypothesis of Theorem 5.1 tolerates a far larger gap than these
    examples show.
  - Reading 2 (scout's reading, after audit 2): the examples are the parity results,
    Theorems 4.2 and 4.3 (pp. 6 to 7). Section 4 calls them a "case" (p. 6) and
    "results" (p. 7), not examples. On this reading the hypothesis asks far less than
    the near-additivity proved there.
- p. 7, after the proof of Theorem 5.1: $f$ need not be explicit and could be random;
  the full strength of the assumption is not needed; the assumptions can be weakened
  "in many ways without weakening the conclusion"; Theorem 5.2 is given as an example.
  After its proof (p. 8): "And so on and so forth."
- pp. 8 to 9: Section 6 opens with "One way to test our approach" and introduces
  $U_{k,n}$ (p. 8); Lemma 6.1, stated on p. 8 with its proof ending on p. 9, reduces
  $R_{f_1\diamond\dots\diamond f_k}$ to $U_{k,n}$. On p. 9 the conjecture F is said to
  have been made "with the obvious motivation of testing our approach".
- p. 11: in the monotone case, intuition (i) is proved: Lemma 8.1,
  $R^m_f\otimes R^m_g\le R^m_{f\diamond g}$. A non-monotone analogue is not stated in
  the source.
- p. 13: an affirmative answer to Open Question 9.1 "will put us half way through our
  plan"; a negative answer "will break most of our intuition".

Beyond these passages the paper states no implication between forms C, D and E, and
none between them and forms A, B, G, H, I. Whether one form implies another is not
settled in this sheet. A comparison is proposed as a follow-up issue in the hand-in.

## 3. The theorems that the conjecture implies the separation

**Theorem 5.1** (p. 7). Statement: if for some $1\ge\varepsilon>0$ every $f$ satisfies
$C(R_{f\diamond f})\ge(1+\varepsilon)C(R_f)$, then $\mathsf{NC}^1\ne\mathsf{NC}^2$.

- Form used: C (Section 2).
- Function shown hard (proof, p. 7): $k=\log n/\log\log n$; $f\in B_{\log n}$ "the
  hardest function on $\log n$ variables", so $d(f)=C(R_f)=\Omega(\log n)$; the hard
  function is $f^{(k)}$, on $(\log n)^k=n$ variables.
- Depth bound (proof): $C(R_{f^{(k)}})\ge(1+\varepsilon)^{\log k}C(R_f)
  =k^{\log(1+\varepsilon)}\,\Omega(\log n)=\Omega(\log^{1+\varepsilon'}n/\log\log n)$.
  $\varepsilon'$ is not defined in the text. Scout's remark: $\varepsilon'=\log(1+\varepsilon)$
  fits. Scout's remark: the chain applies the hypothesis to
  $f^{(k/2)}\diamond f^{(k/2)}$, so it uses the hypothesis for functions of many
  variables, and tacitly $k$ a power of 2 and integral $\log n$, $k$; the paper says
  none of this.
- Upper bound: "$f^{(k)}$ ... is readily seen to be in $\mathsf{NC}^2$" (p. 7). No
  construction and no size bound are given.

**Theorem 5.2** (p. 8). Statement: if for a random function $f$ and for every $g$,
$C(R_{f\diamond g})\ge\varepsilon\cdot C(R_f)+C(R_g)$, then
$\mathsf{NC}^1\ne\mathsf{NC}^2$.

- Form used: D.
- Function shown hard (proof, p. 8): $f_1,\dots,f_k$ random on $\log n$ variables each;
  "obviously" $C(R_{f_i})=\Omega(\log n)$ for all $i$. The hard function is
  $f_1\diamond\dots\diamond f_k$ with $k=\log n/\log\log n$, on $n$ variables.
- Step: induction with $f=f_1$, $g=f_2\diamond\dots\diamond f_k$, giving
  $C(R_{f_1\diamond\dots\diamond f_k})\ge\sum_{i=1}^k\varepsilon\,C(R_{f_i})$.
- Depth bound: $\Omega(\log^2n/\log\log n)$.
- Upper bound: the function is "in $\mathsf{NC}^2$" (p. 8). No construction.

**Uniformity** (remark after Theorem 5.2, p. 8). Any function on $\log n$ variables is
described by $n$ bits, so "the above theorems yield a separation between non-uniform
$\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$". The remark does not give the input length
of the uniform function. Scout's remark: for Theorem 5.2 the $k$ tables take $kn$ bits;
the paper does not say this.

**What the separation is.** The theorems conclude $\mathsf{NC}^1\ne\mathsf{NC}^2$. The
section title and the text before Theorem 5.1 say $\mathsf{NC}^1$ against
$\mathsf P$ ("some possible answers to question 4.1 imply $\mathsf{NC}^1\ne\mathsf P$",
p. 7). Scout's remark: with the uniformity remark, the conclusion is a function in
uniform $\mathsf{NC}^2\subseteq\mathsf P$ outside non-uniform $\mathsf{NC}^1$; the
paper does not write $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$.

Threshold record (rule 4):

| Item | Problem | Model | Basis | Size measure | Depth | Uniformity |
| --- | --- | --- | --- | --- | --- | --- |
| Thm 5.1, lower | $f^{(k)}$, $f\in B_{\log n}$ hardest, $k=\log n/\log\log n$, $n$ variables | Boolean circuits ("boolean circuit", p. 2), through $d(f)=C(R_f)$ | not stated in the source (fan-in and negations too) | not stated in the source; the statement bounds depth only | $\Omega(\log^{1+\varepsilon'}n/\log\log n)$, under hypothesis C | non-uniform (remark, p. 8) |
| Thm 5.2, lower | $f_1\diamond\dots\diamond f_k$, $f_i\in B_{\log n}$ random, $k=\log n/\log\log n$ | same | not stated in the source | not stated in the source | $\Omega(\log^2n/\log\log n)$, under hypothesis D | non-uniform (remark, p. 8) |
| Upper (both) | same functions; tables as extra input bits | Boolean circuits | not stated in the source | not stated in the source beyond membership in $\mathsf{NC}^2$ | not stated in the source beyond membership in $\mathsf{NC}^2$ | uniform, by the remark on p. 8 only |

Scout's remark: by the usual definition, membership in $\mathsf{NC}^2$ means polynomial
size and depth $O(\log^2 n)$; the paper does not restate the definition.

## 4. What the paper proves or reports without the conjecture

Proved in the paper:

- **Proposition 3.4** (p. 5). For relations $R,R'$ that are functions,
  $C(R\otimes R')\ge\log\operatorname{rk}M(R)+\log\operatorname{rk}M(R')$, rank over
  one field containing the answer sets.
- **Corollary 3.5** (p. 5). For a function $R$, $\Phi(R)\ge\log\operatorname{rk}M(R)$
  over any field.
- **Lemma 6.1** (p. 8). For any $f_1,\dots,f_k\in B_n$,
  $R_{f_1\diamond\dots\diamond f_k}\le U_{k,n}$. The gate at depth $i$ ($0\le i\le
  k-1$) computes $f_{i+1}$, so $f_1$ is at the root. The composed function has $n^k$
  variables (p. 9).
- **Lemma 7.1** (p. 10). For monotone $f_1,\dots,f_k\in B_n$,
  $R^m_{f_1\diamond\dots\diamond f_k}\le U^m_{k,n}$. Proof omitted as "essentially the
  same".
- **Theorem 7.2** (p. 10). $C(U^m_{k,n})\ge nk-2$, for all $k$ and $n$ (p. 9 says
  "for all values of $k$ and $n$"). Via $C(I^{(\wedge k)}_n)\ge kn$ and
  $I^{(\wedge k)}_n\le_2U^m_{k,n}$.
- **Lemma 8.1** (p. 11). For monotone $f,g$, $R^m_f\otimes R^m_g\le R^m_{f\diamond g}$.
- **Corollary 8.2** (p. 11). $C(R^m_f\otimes R^m_g)\le C(R^m_{f\diamond g})$.
- **Corollary 8.3** (p. 11). $(R^m_f)^{(k)}\le R^m_{f^{(k)}}$.
- **Corollary 8.5** (p. 12). For $f$, $l$ as in Theorem 8.4,
  $I^{(k)}_{l,n}\le_k(R^m_f)^{(k)}\le R^m_{f^{(k)}}$.
- **Theorem 8.6** (p. 12). $m\mathsf{NC}^1\ne m\mathsf P$. Parameters: $l=c\log\log n$;
  $f$ monotone on $\log n$ variables from Theorem 8.4; $k=\log n/\log\log n$;
  $f^{(k)}$ has $n$ variables; $C(R^m_{f^{(k)}})\ge C(I^{(k)}_{l,\log n})
  =\Omega(k(\log\log n)^2)$, hence $\Omega(\log n\cdot\log\log n)$. The truth table of
  $f$ "could be given as extra $n$ input bits" (p. 12). The paper says (p. 11) this
  bound is weaker than the $\Omega(\log^2 n)$ of Karchmer and Wigderson for
  st-connectivity, and can be "slightly improved". Rule 4: problem $f^{(k)}$; model
  monotone circuits, through $d_m(f)=C(R^m_f)$ (Theorem 2.3); basis not stated in the
  source; size measure not stated in the source; depth $\Omega(\log n\log\log n)$;
  uniformity of the lower bound not stated in the source. Membership of $f^{(k)}$ in
  $m\mathsf P$ is asserted by the statement; the proof does not argue it, apart from the
  remark on the truth table (p. 12).
  Scout's remark: how a truth table enters a monotone circuit is not addressed.

Stated without proof in the paper:

- $C(R\otimes R')\le C(R)+C(R')$ (p. 4); $C(R_{f\diamond g})\le C(R_f)+C(R_g)$ (p. 6).
- $C(U_{k,n})\le kn(1+o(1))$ (p. 9).
- $\Phi(U_{1,n})\ge n-1$, "not hard to show" (p. 13).
- Khrapchenko's bound is additive under $\otimes$, so $\Phi(R_{\oplus_n})\ge2\log n$
  (p. 13).
- Theorem 3.6 (p. 5): for a function $R$ with $C(R)\ge2(\log n)^2$ ($n$ the input
  size), $\Phi(R)=\Omega(\sqrt{C(R)})$. Obtained independently by Feder, Kushilevitz,
  Naor; the reader is sent to their proof.

Cited from other papers (statements as KRW give them; not checked against the
originals):

- **Proposition 2.1** (p. 2, Mehlhorn and Schmidt [16]): $C(F)\ge\log
  \operatorname{rk}M(F)$; see 1.1a.
- **Theorem 2.6** (p. 4, Kantor [11]) and its Corollary 2.7: see 1.6.
- **Theorem 4.2** (p. 6, "implicit in" Andreev 1987):
  $C(R_{f\diamond\oplus_n})\ge C(R_f)+\frac34C(R_{\oplus_n})-O(\log\log n)$.
- **Theorem 4.3** (p. 7, Håstad, FOCS 1993):
  $C(R_{f\diamond\oplus_n})\ge C(R_f)+C(R_{\oplus_n})-O(\log\log n)$.
  Both: the quantifier over $f$ and the arity of $f$ are not stated. The text adds that
  both give "the corresponding stronger result for formula size" and use random
  restrictions (p. 7).
- **Theorem 6.2** (p. 9, Edmonds, Impagliazzo, Rudich, Sgall, FOCS 1991):
  $C(U_{k,n})\ge kn-O(k^2\sqrt{n\log n})$.
- **Theorem 6.3** (p. 9, Håstad, Wigderson, "to appear"):
  $C(U_{k,n})\ge kn-O(k^3\log k)$.
  Remark (p. 9): both leave open whether $C(U_{k,n})=\Omega(kn)$ when $k\ge\sqrt n$.
- **Theorem 8.4** (p. 11, implicit in Razborov 1990, explicit in Karchmer's book): for
  $l=c\log n$ with a suitable $c>0$ there is a monotone $f$ on $n$ variables with
  $I_{l,n}\le_1R^m_f$. The function is set covering (p. 12).
- Feder, Kushilevitz, Naor (p. 4): an example with $C(R\otimes R)=C(R)+O(1)$ where
  $C(R)=O(\log n)$; for non-deterministic complexity the saving is at most an additive
  $O(\log n)$.

Two references in proofs are dangling: "Propositions 2.1 and 2" (p. 10) and
"Proposition 2" (p. 12). Scout's remark: Proposition 3.4 is probably meant. One
citation is off by one: p. 13 has "Khrapchenko's lower bound [11]", but [11] is Kantor
and [10] is Khrapchenko (p. 14).

Rule 4 for the bounds of this section. "n/a" marks a field that does not apply to a
communication bound; the model of $C$ is two-party communication, deterministic by the
scout's reading (1.1), not by the source's words.

| Item | Problem | Model | Basis | Size measure | Depth; "(C)" marks a communication bound instead | Uniformity |
| --- | --- | --- | --- | --- | --- | --- |
| Prop 2.1 (p. 2) | any function $F\colon X\times Y\to Z$ | communication | n/a | n/a | (C) $C(F)\ge\log\operatorname{rk}M(F)$ | n/a |
| Cor 2.7 (p. 4) | $I_n$, $I_{l,n}$ ($l\le n/2$) | communication | n/a | n/a | (C) $C(I_n)\ge n$, $C(I_{l,n})\ge\log\binom nl$ | n/a |
| Prop 3.4, Cor 3.5 (p. 5) | $R\otimes R'$, $R$, $R'$ functions | communication | n/a | n/a | (C) rank bounds above | n/a |
| Thm 3.6 (p. 5) | a function $R$ with $C(R)\ge2(\log n)^2$, $n$ the input size | amortized communication $\Phi$ | n/a | n/a | (C) $\Phi(R)=\Omega(\sqrt{C(R)})$ | n/a |
| Thm 4.2 (p. 6) | $f\diamond\oplus_n$; arity of $f$ and quantifier over $f$ not stated in the source | stated for $C(R_{\cdot})$; Boolean circuit depth through Thm 2.2 (scout's reading) | not stated in the source | not stated in the source; p. 7 says a formula-size version exists, not stated | (C) $C(R_{f\diamond\oplus_n})\ge C(R_f)+\frac34C(R_{\oplus_n})-O(\log\log n)$ | not stated in the source |
| Thm 4.3 (p. 7) | same | same | not stated in the source | same | (C) $C(R_{f\diamond\oplus_n})\ge C(R_f)+C(R_{\oplus_n})-O(\log\log n)$ | not stated in the source |
| Thm 6.2 (p. 9) | $U_{k,n}$, no function attached | communication | n/a | n/a | (C) $C(U_{k,n})\ge kn-O(k^2\sqrt{n\log n})$ | n/a |
| Thm 6.3 (p. 9) | $U_{k,n}$ | communication | n/a | n/a | (C) $C(U_{k,n})\ge kn-O(k^3\log k)$ | n/a |
| Upper bound (p. 9) | $U_{k,n}$ | communication | n/a | n/a | (C) $C(U_{k,n})\le kn(1+o(1))$; the limit variable is not stated in the source | n/a |
| Thm 7.2 (p. 10) | $U^m_{k,n}$, all $k,n$ | communication | n/a | n/a | (C) $C(U^m_{k,n})\ge nk-2$ | n/a |
| $\Phi$ bounds (p. 13) | $R_{\oplus_n}$; $U_{1,n}$ | amortized communication | n/a | n/a | (C) $\Phi(R_{\oplus_n})\ge2\log n$; $\Phi(U_{1,n})\ge n-1$ | n/a |
| Thm 8.6 (p. 12) | see above | monotone circuits | not stated in the source | not stated in the source | $\Omega(\log n\log\log n)$ | not stated in the source |

## 5. Comparison with seed N7

The nearest object in the paper is the function of Theorem 5.2 with the uniformity
remark: $f_1\diamond\dots\diamond f_k$, $f_i\in B_{\log n}$, $k=\log n/\log\log n$,
tables given as extra bits. Scout's remark: with $m=\log n$ this has the shape of
$T_{m,k}$ ($k$ tables of $2^m=n$ bits and $m^k=n$ composition variables). The paper
does not define $T_{m,k}$ and does not fix its input length. Every verdict in the table
below ("close", "not stated") is the scout's comparison; the paper makes none of these
comparisons.

| N7 claim | In the paper? | Where, and the difference |
| --- | --- | --- |
| Definitions ($h_1\diamond\dots\diamond h_k$ on $m^k$ bits; $T_{m,k}$) | close | $f_1\diamond\dots\diamond f_k$ with $f_1$ at the root: Lemma 6.1 (p. 8), proof of Thm 5.2 (p. 8). Tables as input: one sentence on p. 8 (Section 5) and one on p. 12 (proof of Thm 8.6, monotone case); no named function, no input length |
| $H(t)$ | close, in direct-sum form | Plan of Section 9 (pp. 12 to 13): a hard $f\in B_n$ with $C(R_f^{(k)})=\omega(k\log n)$, $n$ the arity of $f$. Scout's reading: if the limit is taken in $n$, which the source does not state (form E), this is a per-copy cost $\omega(\log(\text{arity}))$, for the direct sum $R_f^{(k)}$, not for $f^{(k)}$; the passage from one to the other is item (1), "close", unquantified. The composition version is not stated |
| 1. Uniform circuits, size $O(N^2)$, depth $O(km)$ | close | "readily seen to be in $\mathsf{NC}^2$" (p. 7), "in $\mathsf{NC}^2$" (p. 8), "uniform $\mathsf{NC}^2$" (p. 8). No size, no depth in $k,m$, no selector construction |
| 2. Fixing tables is a restriction | not stated | implicit in the remark of p. 8 |
| 3. Choice of $m,k$, padding, bound $(1-o(1))\frac{\log N}{\log\log N}t(\cdot)$ | close | Same $k=\log n/\log\log n$ and arity $\log n$. No padding; integrality not addressed; $n$ counts composition variables only. The bound is given only for hypotheses C and D: $\Omega(\log^{1+\varepsilon'}n/\log\log n)$ and $\Omega(\log^2n/\log\log n)$ |
| 4. $t(m)/\log m\to\infty$ gives $\omega(\log N)$, $T\notin\mathsf{NC}^1/\mathrm{poly}$, $T$ in uniform $\mathsf{NC}^2$ | close | Scout's reading: the threshold $\omega(\log(\text{arity}))$ per copy appears in form E (Section 9), for the direct sum, if the limit there is in $n$; the source does not state the limit. The monotone sentence on p. 11 has the same shape, but there the meaning of $n$ is not fixed. The conclusion "non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$" is on p. 8. Theorems 5.1 and 5.2 use hypotheses C and D, not a general $t$. Not stated as a theorem with a general $t$ |
| 5. $t(m)\ge C\log m$ gives $(C-o(1))\log N$; passes the record when $C>3$ | not stated | — |
| 6. The full conjecture is $t(m)=m-o(m)$ | not stated | The paper names no "full conjecture". Scout's reading: in the proof of Thm 5.2, hypothesis D with $C(R_{f_i})=\Omega(\log n)$ charges $\varepsilon\,\Omega(m)$ per level, $m=\log n$ |
| 7. $H(t)$ from $D(h)\ge t(m)$ and $D(h\diamond g)\ge D(g)+t(m)$ for $g=h^{\diamond j}$ | close | Proof of Thm 5.2 (p. 8): the same induction, with $f=f_1$, $g=f_2\diamond\dots\diamond f_k$, distinct random $f_i$ per level, and per-level cost $\varepsilon\,C(R_{f_i})$ |
| "In one line": cost $C\log m$ per level gives a polynomial only | not stated | — |

Not done here: whether N7 is correct. That is K-04.

## 6. Seed check

**N5, sentence 1.** "Conjecture: $D(f\diamond g)\approx D(f)+D(g)$ for all $f,g$."
Corrected. The journal text states no conjecture in this form. In its body the word
"conjecture" is used only for the universal relation (form F, p. 9); reference [3] has
it in a title (p. 13). The sentence of the paper closest to the seed is the key
observation G (p. 2), in terms of depth, with no quantifier over the functions and no
measure of "close". What else it states: Open Question 4.1 (p. 6); the belief that $C(R_{f\diamond g})$ is related to, or close to,
$C(R_f)+C(R_g)$ (pp. 6, 11); and the hypotheses C and D of Theorems 5.1 and 5.2, which
fix the error term: a factor $1+\varepsilon$ for $f\diamond f$ over all $f$, or an
additive loss of $(1-\varepsilon)C(R_f)$ for random $f$ and all $g$. $D$ and $C(R)$
agree by Theorem 2.2 under the Karchmer and Wigderson convention, which this paper does
not restate. The name "KRW conjecture" does not occur in the paper. Where the name
comes from was not checked.

**N5, sentence 2.** "In print: the conjecture implies
$\mathsf{P}\not\subseteq\mathsf{NC}^1$ (Karchmer, Raz, Wigderson 1995)." Split in two.

- 2a, the conclusion "$\mathsf P\not\subseteq\mathsf{NC}^1$, in print in this paper":
  confirmed. The paper writes $\mathsf{NC}^1\ne\mathsf P$ as the consequence on p. 2
  (form G), p. 6 and p. 7. Theorems 5.1 and 5.2 (pp. 7 to 8) conclude
  $\mathsf{NC}^1\ne\mathsf{NC}^2$, and the remark on p. 8 gives non-uniform
  $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$. Scout's remark: since
  $\mathsf{NC}^1\subseteq\mathsf{NC}^2\subseteq\mathsf P$, each of these gives
  $\mathsf P\not\subseteq\mathsf{NC}^1$; the paper does not write this inclusion.
- 2b, the hypothesis "the conjecture", that is the form of sentence 1: corrected. The
  theorems in print use forms C (Theorem 5.1) or D (Theorem 5.2), not
  "$\approx$ for all $f,g$". The informal links on pp. 2 and 6 use "close" and "not too
  far", with no quantifier.

**N5, status line.** "the abstracts of de Rezende and others 2024 and of Meir 2025
restate it". Not checked here; those are other sources.

**N3, the parts restated.** One verdict per sentence of N3.

- The definition of $KW_f$: confirmed ($R_f$, p. 3).
- "$D(f)$ equals the deterministic communication complexity of $KW_f$": confirmed as
  Theorem 2.2 (p. 3), $d(f)=C(R_f)$, cited from Karchmer and Wigderson. The words
  "deterministic" and the circuit convention are not stated in the source.
- "A formula is a protocol with the same tree": not found in this paper.
- The monotone sentence ($x_i=1$, $y_i=0$ on inputs $x\in f^{-1}(1)$,
  $y\in f^{-1}(0)$): not found in this form. The paper states the monotone task with a
  minterm $p$ and a maxterm $q$ and an answer $i\in p\cap q$ (Theorem 2.3, p. 3).
  Whether the two forms have equal complexity is not stated in this paper.

**N4.** The definition is confirmed (p. 5), with the arity letters reversed.
$D(f\diamond g)\le D(f)+D(g)$: confirmed as $C(R_{f\diamond g})\le C(R_f)+C(R_g)$,
"clearly" (p. 6). $L(f\diamond g)\le L(f)L(g)$: not found.

**N6, the parts restated** (not asked; recorded for K-03).

- Parity as inner function, "(Håstad 1998; ...)": not found in this form. The paper
  cites the parity case as Theorem 4.3 from Håstad, FOCS 1993 ("The Shrinkage Constant
  is 2"); it does not cite Håstad 1998.
- "the universal relation (Edmonds and others 2001; ...)" as an inner function: not
  found in this form. The paper cites Edmonds and others from FOCS 1991, for
  $U_{k,n}$, where every level is universal; it states no composition of an arbitrary
  function with a universal relation.

## 7. Abstract against full text

The abstract says an approach to separating $\mathsf{NC}^1$ from $\mathsf P$ "is
outlined"; the full text gives conditional theorems whose conclusion is
$\mathsf{NC}^1\ne\mathsf{NC}^2$ under hypotheses C or D, and the monotone proof that
the abstract announces, for $m\mathsf{NC}^1\ne m\mathsf P$, gives only
$\Omega(\log n\log\log n)$ (p. 11). The one-page abstract file on the author page begins "It is easier", where the paper has
"Is it easier".

## 8. Read depth and what is not verified

Read depth: full text of the author copy, pages 1 to 15, including all statements and
the short proofs of Section 5, Lemma 6.1, Theorem 7.2, Section 8. The text layer was
extracted with Ghostscript; every formula quoted above was read on rendered page images
(pages 1 to 13, run 1). Pages 13 to 15 (references, addresses) were read in the text
layer in run 1. Run 2 checked the passages it adds against the page images of pp. 2,
4, 6, 7, 11, 12 and 13 rendered in run 1, and read p. 14 (references) on its image.

Not verified:

- That the author copy equals the printed journal text. The printed PDF was not
  opened; the audit reports it closed. Page numbers here are those of the author copy.
- The publisher's landing page: not opened in either run (Section 0). The audit's report
  of its content is not verified by me.
- That the Crossref reference deposit reproduces the printed reference list.
- The conference version: not opened; no open copy found. Its title in print is not
  verified.
- Errata: only the Crossref metadata was checked.
- Every cited statement (Proposition 2.1; Theorems 2.2, 2.3, 2.6, 3.6, 4.2, 4.3, 6.2,
  6.3, 8.4) as KRW state it; none was checked against its source.
- The circuit convention behind $d(f)$; the paper states none.
- The $\mathsf{NC}^2$ upper bounds; the paper asserts them without construction.
- All scout's remarks.
