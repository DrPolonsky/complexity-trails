# M-06. Statement sheet: Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam 2022, locality

Scout run of 8 Dec 2026 (run 1). Status claimed: sourced, with the read depth given per
item in Section 9. Everything marked "scout's remark", "scout's reading" or "scout's
doubt" is my own reading. It is unaudited. No proofs are reproduced here.

Page numbers are the printed page numbers of the accepted manuscript held by the
Warwick repository (WRAP 170343). Its PDF page 1 is a repository cover sheet, so
PDF page = printed page + 1. Item numbers are the same in all four files I opened
(Section 0).

## 0. Identification and versions

| Version | Identifier | Date | Open copy | Status here |
| --- | --- | --- | --- | --- |
| arXiv preprint | arXiv 1911.08297, only version **v1** | submitted 19 Nov 2019, 14:35:26 UTC; PDF metadata CreationDate 2019-11-19 21:00 (-05:00); title-page date "November 20, 2019"; 52 PDF pages | yes | opened; text compared with the manuscript (below) |
| ECCC report | TR19-168 | posted 20 Nov 2019 11:38; "Publication" 24 Nov 2019 07:59; PDF metadata 2019-11-24 07:59 (+02:00); title-page date "November 20, 2019"; 52 pages. The ECCC page lists no revision (checked 8 Dec 2026) | yes | opened; text compared with arXiv v1 (below) |
| ITCS 2020 | doi 10.4230/LIPIcs.ITCS.2020.70 | LIPIcs vol. 151, article 70, pp. 70:1 to 70:48; DataCite registered 2020-01-06; PDF metadata 2019-12-10 12:20 (+01:00) | yes (CC-BY) | opened; item numbers and the items of Sections 1 to 4 below spot-checked |
| Journal of the ACM | doi 10.1145/3538391 | vol. 69, no. 4, pp. 1 to 49 (Crossref); published online 23 Aug 2022, print 31 Aug 2022; WRAP: submitted 1 Jul 2021, accepted 1 May 2022 | **no** (dl.acm.org answered HTTP 403 to an automated fetch; Unpaywall and OpenAlex list no open publisher copy) | **not opened**. Listed for the owner |
| Accepted manuscript (WRAP 170343) | wrap.warwick.ac.uk/170343, labelled "Accepted Version" | title-page date "November 1, 2022"; PDF metadata 2022-11-01 14:31 (Z), modified 2022-11-02; 53 PDF pages | yes ("posted here by permission of ACM") | **read in full** (Section 9 gives the depth per item) |
| DSpace@MIT | hdl 1721.1/146303 | listed by OpenAlex as "submittedVersion", no PDF link | not determined | not opened |

DOI check. Crossref gives for 10.1145/3538391: "Beyond Natural Proofs: Hardness
Magnification and Locality", Lijie Chen, Shuichi Hirahara, Igor Carboni Oliveira, Ján
Pich, Ninad Rajgopal, Rahul Santhanam, Journal of the ACM, issued 2022. Title, first
author and year match the seed in `EXPEDITION-2.md`, Appendix D. DataCite gives the
same title and authors for 10.4230/LIPIcs.ITCS.2020.70 (2020) and 10.48550/arXiv.1911.08297
(2019).

**Comparisons made.**

- arXiv v1 against the WRAP manuscript. A comparison of the letters of the two text
  layers (all characters other than letters removed) found 103 499 letters in arXiv v1
  and 103 500 in the manuscript. The only differences are the arXiv side stamp, the
  title-page date, and short runs where the two PDFs place footnotes or formula
  fragments in a different order. Scout's reading: the WRAP "accepted manuscript" has
  the text of arXiv v1, recompiled on 1 Nov 2022. Formulas were not compared this way.
- arXiv v1 against ECCC TR19-168. Same title-page date and the same last sentence. A
  full letter comparison of the two text layers leaves, as unmatched runs of six or more
  letters, only the stamps ("arXiv ... Nov" on one side; "Electronic Colloquium on
  Computational Complexity, Report No.", "ISSN", "ECCC ISSN https eccc weizmann ac il" on
  the other) and runs where the same letters appear in another order (footnote and
  formula placement). Scout's reading: the ECCC report has the text of arXiv v1.
  Formulas were not compared this way.
- ITCS 2020. The same item numbers with the same headings (checked for Definitions 11, 37, Theorems 1, 2, 14, 24,
  25, 29, 30, 46, 47, 49, 59, Propositions 31 to 33, 36, 38, 39, 42, 43, 50, 58,
  Corollaries 51, 61). Appendix A.2 with the list of Proposition 63 is present (pp.
  70:46 to 70:48), with the same final sentence. The opening lines of Definition 11 have the same wording. A
  full comparison was not made.
- Journal version against the manuscript, from the open Crossref record only. (a) The
  journal abstract differs in wording from the manuscript abstract. Journal: "As the
  non-existence of natural proofs implies the non-existence of efficient learning
  algorithms, we show that ..."; manuscript p. 1: "As a corollary of our result, we show
  that ...". The journal abstract also writes "lower-bound techniques" with a hyphen.
  (b) The journal reference list in Crossref has 61 entries; the manuscript bibliography
  has 55. The journal list contains at least five works that the manuscript does not
  cite: Cheraghchi, Hirahara, Myrisiotis, Yoshida, STACS 2021 (10.4230/LIPIcs.STACS.2021.23);
  Hirahara, CCC 2020 (10.4230/LIPIcs.CCC.2020.20); Kabanets, Koroth, Lu, Myrisiotis,
  Oliveira, ACM TOCT 2021, "Algorithms and lower bounds for De Morgan formulas of
  low-communication leaf gates" (10.1145/3470861); Carmosino, Impagliazzo, Lovett,
  Mihajlin, CCC 2018 (10.4230/LIPIcs.CCC.2018.12); Rajgopal, D.Phil. thesis, Oxford 2021.
  So the journal version was revised after the text I read. Whether any statement below
  differs in the journal version: **not determined**.

Every statement below is read in the WRAP manuscript, which is the latest version with
an open copy. Its text is that of arXiv v1 (2019). Any statement used later from this
sheet carries this doubt: the journal version of record may differ.

## 1. The locality barrier as the paper defines it

**There is no formal definition of "the locality barrier".** The paper formally defines
local circuit classes (Definition 11). The barrier itself is described in prose.

### 1.1 Definition 11 (Local circuit classes), pp. 13 to 14; repeated verbatim as Definition 62, pp. 51 to 52

Let $\mathcal C$ be a circuit class (the source's examples: $\mathsf{AC}^0[s]$,
$\mathsf{TC}^0_d[s]$, $\mathsf{Circuit}[s]$). Let $q,\ell,a:\mathbb N\to\mathbb N$. A
language $L$ is in $[q,\ell,a]\text{–}\mathcal C$ if there is a sequence $\{E_n\}$ of
oracle circuits such that:

1. each $E_n$ is a circuit from $\mathcal C$;
2. $E_n$ has at most $q(n)$ oracle gates, each of fan-in at most $\ell(n)$, and every
   path from an input gate to an output gate meets at most $a(n)$ oracle gates;
3. there is a language $\mathcal O\subseteq\{0,1\}^*$ such that $\{E_n^{\mathcal O}\}$
   ($E_n$ with every oracle gate set to $\mathcal O$) computes $L$.

The source names the parameters: $q$ "quantity", $\ell$ "locality", $a$ "adaptivity".
The order of quantifiers is: there exist $\{E_n\}$ and one language $\mathcal O$, the
same for all $n$ and all oracle gates. Not stated in the source: how an oracle gate
counts towards the size or the depth of $E_n$ as a member of $\mathcal C$; whether
$\{E_n\}$ is uniform. Section 2.5 says the definition is "somewhat similar" to
definitions in Yao 1989 [Yao89].

The source says, in A.2 (p. 51), that for its discussion the uniform complexity of the
oracle gates "is not going to be relevant", while in a magnification theorem "it is
important to upper bound" it. On p. 9: "we only need the fact that there is some way of
setting these oracles gates so that the resulting circuit or formula solves the
original problem."

### 1.2 The barrier in prose

- Abstract (p. 1): magnification theorems "unconditionally show that the problems Q
  considered above admit highly efficient circuits extended with small fan-in oracle
  gates, while lower bound techniques against weak circuit models quite often easily
  extend to circuits containing such oracles."
- Section 1.3 (pp. 8 to 9): the lower-bound arguments of Items A3 to E3 "quite easily
  handle (in the respective models) the presence of oracles of small fan-in, regardless
  of the function computed by these oracles"; with a more involved argument the bounds
  of Items A4 to D4 localize too. "Consequently, these methods do not seem to be refined
  enough to prove the lower bounds required by A1-D1 without excluding oracle circuits
  that are unconditionally known to exist for the corresponding problems."
- Footnote 11 (p. 10): whether a technique avoids the barrier "is relative to a
  particular magnification theorem", since it depends on the number of oracles and
  their fan-ins.
- Footnote 10 (p. 10): the regime is "barely super-linear size", and the oracle is not
  required to be monotone.

### 1.3 Other forms of oracle models used in the paper

The paper uses these forms without a single definition. Each is listed with where it
appears. "Not stated" means the source gives no formal definition.

| Notation in the source | Meaning as stated | Where |
| --- | --- | --- |
| $\mathsf{AND}_{O(N)}\text{-}L_{O(\theta(N))}\text{-}\mathsf{XOR}$ | output AND of fan-in $O(N)$; middle layer of $L$-oracle gates of fan-in $O(\theta(N))$; bottom layer XOR gates. "Here the subscript denotes the fan-in of a gate" | p. 14 to 15 (proof of Theorem 14) |
| $\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | circuits "with $N^{1.01}$ gates" of that three-layer form; oracle fan-in $\mathrm{poly}(n)$ | p. 28 (Proposition 39) |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}$, depth $d$, fan-in $O_i$ at level $i$ | depth-$d$ polynomial-size oracle $\mathsf{AC}^0[\oplus]$ circuits whose oracle gates on level $i$ have fan-in at most $O_i$ | pp. 28 to 29 (Proposition 39, Lemma 41) |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}[\mathrm{poly}(n)]$, $(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ | measured by the total number of input wires feeding the $\mathcal O$-gates | p. 29 (Proposition 42), p. 35 (Proposition 50) |
| $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}[s]$ | De Morgan formula with XOR leaves; every oracle gate sits "in the layer right above the XOR leaves". In Lemma 45 the size $s$ is the number of leaves (p. 30, proof) | pp. 9, 29 to 30 |
| $\gamma$-almost formulas with oracles "at the bottom layer of principal formulas computing gates with fanout larger than 1" | a principal formula of a gate $G$ of fan-out $>1$ is a maximal formula computing $G$ from inputs and from gates of fan-out $>1$ | p. 32 (Theorem 46) |
| $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[s]$ | not stated. Scout's reading: a top $\mathsf{GapAND}$ of fan-in $O(N)$ over formulas of size $s$ that contain oracle gates of fan-in $N^{\beta}$ | p. 33 (Theorem 47) |
| $(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$ | depth-$d$ $\mathsf{AC}^0$ with oracle gates | p. 35 (Proposition 50) |
| $\mathsf{AC}^0_d[O_1,\dots,O_d]$ | $\mathsf{AC}^0_d$ circuits "extended with arbitrary oracles, such that oracle gates on the $i$-th level (the gates whose distance from the inputs is $i$) have fan-in at most $O_i$" | p. 36 |
| oracle formula $F$ with $\mathrm{SIZE}_t(F)$ and adaptivity | Section 6 below; adaptivity = most oracles on a root-to-leaf path (footnote 9, p. 9; Theorem 59, p. 41) | pp. 9, 40 to 41 |

### 1.4 For N8 and K-05 (recorded, not argued)

What a later issue needs from this source, as the source states it:

- Definition 11 has three parameters: number $q$, fan-in $\ell$, adaptivity $a$. It has
  no parameter for a depth or size charge per oracle gate. The only condition is that
  $E_n$ is "a circuit from $\mathcal C$".
- Where the paper counts levels, an oracle gate occupies one level. On p. 36 the level
  of a gate, oracle or not, is "the gates whose distance from the inputs is $i$"; in the
  proof of Theorem 52 (p. 38), $S_i$ is "the number of gates at level $i$".
- In Lemma 41 (p. 29) an oracle gate of fan-in $O_i$ is replaced by its multilinear
  extension, of degree at most $O_i$, so the degree bound of the circuit is
  $O(\log N)^d\cdot\prod_{i=1}^d O_i$.
- The paper states nothing about oracle gates of fan-in $\log N$ charged depth
  $O(\log\log N)$, nothing about depth lower bounds for $\mathsf{P}$, and nothing about
  iterated composition $h^{\diamond k}$.

## 2. Which magnification theorems are shown local

Two lists. Table 2A: the five frontiers A to E, each with a theorem that gives a
circuit with oracle gates ("oracle circuits from magnification"). Table 2B: Proposition
63 (A.2, p. 52), which restates results of earlier papers as members of
$[q,\ell,a]\text{–}\mathcal C$.

Conventions of the paper (p. 4, p. 12): $N=2^n$ is the input length for MCSP and MKtP;
$\mathsf{Circuit}[s]$ is fan-in-two circuits with at most $s$ gates; $\mathsf{Formula}[s]$
is De Morgan formulas ($U_2$: fan-in two AND, OR; literals at leaves) with at most $s$
leaves; $\mathsf{AC}^0\text{-}\mathsf{XOR}[s]$ counts gates; $\mathsf{Formula}\text{-}\mathsf{XOR}[s]$
counts leaves; a $\gamma$-$\mathsf{Almost}$-$\mathsf{Formula}[s]$ has at most $s$ AND,
OR, NOT gates of fan-in at most 2, at most $\gamma$ of them of fan-out $>1$;
$\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[s]$ is a top $\mathsf{GapAND}$ gate "with
formulas of size $s$ being inputs" (whether $s$ bounds each formula or their total: not
stated in the source). For clique, $m=\Theta(n^2)$ is the input length. Uniformity of the
oracle circuits: not stated in the source for any row; the circuit classes are
non-uniform (scout's reading of Section 2.1).

### Table 2A. Frontiers A to E

| Frontier | Problem | Magnification threshold (number, page) | Circuit with oracle gates (number, page) | Oracle fan-in | Number of oracle gates | Size | Depth or placement | How the source supports it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | $\mathsf{MKtP}[n^c,2n^c]$; Theorem 14 has $\mathsf{MKtP}[(\log N)^d,(\log N)^d+c\log N]$ | A1 (p. 4): for large $c>1$, $\notin\mathsf{AC}^0\text{-}\mathsf{XOR}[N^{1.01}]\Rightarrow\mathsf{EXP}\not\subseteq\mathsf{NC}^1$. Theorem 14 (p. 14): there is a constant $c$ such that for every large enough constant $d>1$, $\mathsf{MKtP}[(\log N)^d,(\log N)^d+c\log N]\notin\mathsf{AC}^0\text{-}\mathsf{XOR}[N^{1.01}]\Rightarrow\mathsf{EXP}\not\subseteq\mathsf{NC}^1$. Size: gates. Depth of the $\mathsf{AC}^0$ circuit: not stated in the statement | (A1$^{\mathcal O}$) Proposition 39, p. 28: $\mathsf{MKtP}[n^c,2n^c]\in\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | $\mathrm{poly}(n)$ | not stated in the source (scout's reading: at most the fan-in $O(N)$ of the top AND) | $N^{1.01}$ gates | three layers: AND of fan-in $O(N)$, oracle gates, XOR gates | "immediate from the proof of Theorem 14" (p. 28); the proof cites [OPS19] for $\mathsf{AND}_{O(N)}\text{-}L_{O(\theta(N))}\text{-}\mathsf{XOR}$ with $L\in\mathsf{EXP}$, $\theta(N)\ge\log N$ (p. 14) |
| B | $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]$ | B1 (p. 4): $\notin\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1.01}]\Rightarrow\mathsf{NQP}\not\subseteq\mathsf{NC}^1$. Theorem 24 (p. 20): if $\notin\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1+\varepsilon}]$ for some constant $\varepsilon>0$, then $\mathsf{QP}\not\subseteq\mathsf{P/poly}$ or $\mathsf{NP}\not\subseteq\mathsf{NC}^1$; in particular $\mathsf{NQP}\not\subseteq\mathsf{NC}^1$. Theorem 25 (p. 20): if $\mathsf{MCSP}[2^{n^{1/3}}]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}\text{-}\mathsf{XOR}[N^{\varepsilon}]$ for some constant $\varepsilon>0$, then $\mathsf{NQP}\not\subseteq\mathsf{NC}^1$ | (B1$^{\mathcal O}$) Theorem 2, p. 9 = Proposition 43, p. 29: for every $\varepsilon>0$, $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]\in\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | at most $N^{\varepsilon}$ | not stated in the source | $N^{1.01}$ (leaves; scout's reading of the Formula-XOR convention) | every oracle "in the layer right above the XOR leaves" | "an inspection of the proof of Theorem 25"; Theorem 24 gives the same construction with other oracles under $\mathsf{QP}\subseteq\mathsf{P/poly}$ (p. 31). Proof sketch only |
| C | $\mathsf{MCSP}[2^{n^{1/2}}/10n,2^{n^{1/2}}]$ in the frontier (p. 4); $\mathsf{MCSP}[2^{n^{1/2}}/2n,2^{n^{1/2}}]$ in Theorems 29 and 46 | C1 (p. 4): $\notin N^{0.01}\text{-}\mathsf{Almost}\text{-}\mathsf{Formula}[N^{1.01}]\Rightarrow\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Theorem 29 (p. 23): hardness for circuits of size $2^{n+O(n^{1/2})}$ of a stated form (anticheckers $y_1,\dots,y_{2^{O(n^{1/2})}}$ generated by subcircuits whose only gates of fan-out $>1$ are earlier $y_j,f(y_j)$, then a formula of size $2^{O(n^{1/2})}$ on top) implies $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | (C1$^{\mathcal O}$) Theorem 46, p. 32: computable by $2^{O(n^{1/2})}$-almost formulas of size $2^{n+O(n^{1/2})}$ with oracles | $2^{O(n^{1/2})}$ | not stated in the source | $2^{n+O(n^{1/2})}$ (gates of fan-in at most 2) | oracles "at the bottom layer of principal formulas computing gates with fanout larger than 1" | "by inspecting the proof of Theorem 29", with a modification described in the proof (pp. 32 to 33) |
| D | $\mathsf{MCSP}[2^{\sqrt n}]$ | D1 (p. 5): $\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{2.01}]\Rightarrow\mathsf{NQP}\not\subseteq\mathsf{NC}^1$ (via Theorem 25 and Remark 26, p. 21) | (D1$^{\mathcal O}$) Theorem 47, p. 33: $\mathsf{MCSP}[2^{\sqrt n}]\in\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$ | $N^{o(1)}$ (scout's reading of the subscript) | not stated in the source | $N^2$ | top $\mathsf{GapAND}$ of fan-in $O(N)$ | "follows directly from Theorem 25" (p. 33) |
| E | $(n-k)$-$\mathsf{Clique}$, $k=(\log n)^C$ | E1 (p. 5): $\notin\mathsf{AC}^0[m^{1.01}]$ for some $k=(\log n)^C$ $\Rightarrow\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Proposition 31 (p. 24): $k(n)=(\log n)^C$ for some constant $C$; if there is $\varepsilon>0$ such that for every depth $d\ge1$, $(n-k)$-$\mathsf{Clique}\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ ("a slightly weaker form") | (E1$^{\mathcal O}$) Proposition 50, p. 35: for each $k=(\log n)^C$ and every large enough depth $d$, $(n-k)$-$\mathsf{Clique}\in(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$, $\varepsilon_d\to0$ as $d\to\infty$ | at most $O((\log n)^{4C})$ | one | $m^{1+\varepsilon_d}$ (measure not stated in the source) | depth $d$ | "by inspection of the proof of Proposition 31", which uses [OS18]'s kernelization circuit; the oracle input is a kernel $(H,k_H)$ of length $O(k^4)$ (p. 35) |

Scout's remarks on Table 2A. (1) The frontier box for C writes $/10n$ and Theorems 29
and 46 write $/2n$; I record both as printed (pp. 4, 23, 32). (2) Proposition 31 is
stated with "there exists $\varepsilon$ for every $d$"; the [OS18] statement in A.1 (p.
50) has "for every $d$ there exists $\varepsilon$". (3) The A1$^{\mathcal O}$ gap
$[n^c,2n^c]$ differs from the gap $[\theta,\theta+c\log N]$ of Theorem 14; the paper
writes A1 and A1$^{\mathcal O}$ with $[n^c,2n^c]$.

### Table 2B. Proposition 63 (A.2, p. 52): earlier magnification theorems as local circuits

The source states these "by inspection of each proof" and gives no proofs (p. 52). The
threshold column is the source's own summary in A.1 (pp. 50 to 51); A.1 marks the
[Sri03] and the [OPS19, MMW19] items "(Informal)".

| Source cited | Threshold as stated in A.1 | Local circuit as stated in Proposition 63: $[q,\ell,a]\text{–}\mathcal C$ |
| --- | --- | --- |
| [AK10] (with [CT19] in A.1) | $\Pi\in\{\mathsf{BFE},\mathsf W_{S_5},\mathsf{W5\text{-}STCONN}\}$: if for each $c>1$ there are infinitely many $d$ with $\Pi$ requiring more than $n^{1+c^{-d}}$ wires in depth-$d$ $\mathsf{TC}^0$, then $\mathsf{NC}^1\not\subseteq\mathsf{TC}^0$. Also: MAJ and $\mathsf{ACC}^0$ with $n^{1+c^{-d}}$ wires | for every $\beta>0$: $\Pi_n\in[O(n^{1-\beta}),\,n^{\beta},\,O(1/\beta)]\text{–}\mathsf{TC}^0[O(n)]$. Size measure of $\mathsf{TC}^0[O(n)]$ in Proposition 63: not stated (p. 10 says "number of wires" for the parity form) |
| [LW13] | if there is $\varepsilon>0$ such that for every $\delta>0$, $\mathsf{CircEval}\notin\mathsf{Size\text{-}Depth}[n^{1+\varepsilon},n^{1-\delta}]$, then for every $k\ge1$, $\gamma>0$, $\mathsf{CircEval}\notin\mathsf{Size\text{-}Depth}[n^k,n^{1-\gamma}]$ (in particular $\mathsf P\not\subseteq\mathsf{NC}$) | for every $\delta>0$: $\mathsf{CircEval}_n\in[n\cdot\mathrm{poly}(\log n),\,n^{\delta},\,n^{1-\delta}]\text{–}\mathsf{Circuit}[n\cdot\mathrm{poly}(\log n)]$. Depth of the oracle circuit: not stated in the source |
| [OS18] | $s(n)=n^k$, $\delta(n)=n^{-k}$: if $\mathsf{MCSP}[(s,0),(s,\delta)]\notin\mathsf{Formula}[N^{1+\varepsilon}]$ for some $\varepsilon>0$, then some $L\in\mathsf{NP}$ on $m$-bit inputs and some $\delta>0$ have $L\notin\mathsf{Formula}[2^{m^{\delta}}]$. Also an $\mathsf{AC}^0_d[N^{1+\varepsilon_d}]$ form $\Rightarrow\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | for every constructive $n\le s(n)\le2^n/\mathrm{poly}(n)$ and $0<\delta(n)<1/2$: $\mathsf{MCSP}[(s,0),(s,\delta)]\in[N,\,\mathrm{poly}(s/\delta),\,1]\text{–}\mathsf{Formula}[N\cdot\mathrm{poly}(s/\delta)]$ |
| [OS18] | $k(n)=(\log n)^C$: if for every $d\ge1$ there is $\varepsilon>0$ with $k$-$\mathsf{Vertex\text{-}Cover}\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$, then $\mathsf{NP}\not\subseteq\mathsf{NC}^1$. Also a $\mathsf{DTISP}[m^{1+\varepsilon},m^{o(1)}]$ form for $k=n^{o(1)}$ $\Rightarrow\mathsf P\ne\mathsf{NP}$ | $k=(\log n)^C$, $C\in\mathbb N$: $k$-$\mathsf{Vertex\text{-}Cover}\in[1,\,(\log n)^{4C},\,1]\text{–}\mathsf{AC}^0_d[m^{1+\varepsilon}]$, "where $\varepsilon_d\to0$ as $d\to\infty$" (printed with $\varepsilon$ in the class and $\varepsilon_d$ in the text) |
| [OPS19] | (informal) for MKtP$[2^{\beta n}]$: $\mathsf{TC}^0[N^{1+\varepsilon}]$, $U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$, $B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$, $\mathsf{Formula}\text{-}\mathsf{XOR}[N^{1+\varepsilon}]$, $\mathsf{BP}[N^{2+\varepsilon}]$, $(\mathsf{AC}^0[6])[N^{1+\varepsilon}]$, each against the polynomial-size class | for every $\beta>0$ and constructive $s(n)\le2^{\beta n}$: $\mathsf{Gap\text{-}MKtP}\in[N,\,\mathrm{poly}(s),\,1]\text{–}\mathsf{Formula}\text{-}\mathsf{XOR}[N\cdot\mathrm{poly}(s)]$ |
| [OPS19] | (informal) $\mathsf{MCSP}[2^{\beta n}]\notin\mathsf{Circuit}[N^{1+\varepsilon}]\Rightarrow\mathsf{NP}\not\subseteq\mathsf{Circuit}[\mathrm{poly}]$ | constructive $s(n)\le2^n/\mathrm{poly}(n)$: $\mathsf{Gap\text{-}MCSP}\in[N\cdot\mathrm{poly}(s),\,\mathrm{poly}(s),\,\mathrm{poly}(s)]\text{–}\mathsf{Circuit}[N\cdot\mathrm{poly}(s)]$ |
| [MMW19] | as the [OPS19] circuit item (A.1 lists them together) | constructive $s(n)\le2^n/\mathrm{poly}(n)$: $\mathsf{MCSP}[s(n)]\in[O(N/\mathrm{poly}(s)),\,\mathrm{poly}(s),\,O(n/\log s)]\text{–}\mathsf{Circuit}[N/\mathrm{poly}(s)]$ |

A.1 also lists [Sri03] (MAX-CLIQUE, informal) and [CMMW19] (sparse languages), and
mentions [CJW19a]. Proposition 63 gives no local circuit for these.

Also stated, in prose, p. 10: by [AK10, CT19], $\mathsf{Parity}_n$ has a $\mathsf{TC}^0$
circuit of size $O(n)$ (number of wires) with at most $n^{1-\varepsilon}$ oracle gates of
fan-in at most $n^{\varepsilon}$, "provided that its depth $d=O(1/\varepsilon)$".

## 3. Which lower-bound techniques are shown to localize

| Technique | Bound with oracles (number, page) | Model | Oracle parameters under which it holds | Proof in the paper |
| --- | --- | --- | --- | --- |
| Razborov, Smolensky polynomial method | (A3$^{\mathcal O}$) Proposition 39, p. 28: for a constant $d$ and $O_1,\dots,O_d\in\mathbb N$ with $\prod_{i=1}^dO_i\le\sqrt N/\omega(\log N)^d$, $\mathsf{Majority}$ has no depth-$d$ polynomial-size oracle $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ circuit whose oracle gates on level $i$ have fan-in at most $O_i$. Via Lemma 41, p. 29 | $\mathsf{AC}^0[\oplus]$, depth $d$, polynomial size | fan-in per level, product bounded as stated; number of oracle gates not bounded beyond polynomial size; any oracle | Lemma 41 has a "Proof Sketch" |
| Interactive compression games [OS15] | Proposition 42, p. 29 ([OS15, Corollary 5.3]): $\mathsf{Majority}\notin(\mathsf{AC}^0[\oplus])^{\mathcal O}[\mathrm{poly}(n)]$ if the total number of input wires feeding the $\mathcal O$-gates is $N/(\log N)^{\omega(1)}$ | $\mathsf{AC}^0[\oplus]$, polynomial size | total oracle fan-in | cited, not proved here; called "incomparable" to A3$^{\mathcal O}$ |
| Tal's Formula-XOR bounds (sign rank; discrepancy; correlation with a parity) | (B3$^{\mathcal O}$) Theorem 2, p. 9 = Proposition 43, p. 30: for every $\delta>0$, $\mathsf{InnerProduct}$ on $N$ input bits has no $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ circuit of size $N^{2-3\delta}$ with at most $N^{2-3\delta}$ oracle gates of fan-in $N^{\delta}$ in the layer right above the XOR leaves, for any oracle. Via Lemma 45, p. 30: a $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ formula of size $s$ with oracle fan-in at most $n^{\delta}$ above the leaves is sign-represented by a multilinear polynomial with at most $s^{O(\sqrt s)}\cdot2^{n^{\delta}\cdot O(\sqrt s)}$ monomials, and some parity is at least $1/(s^{O(\sqrt s)}\cdot2^{n^{\delta}O(\sqrt s)})$-correlated with it | De Morgan formulas with XOR leaves | oracles only directly above the XOR leaves; fan-in $N^{\delta}$ | Proposition 43: "Proof Sketch" (pp. 31 to 32). It says all three techniques localize |
| Almost-formula bound for PARITY (polynomial approximation, [KR13]) | (C3$^{\mathcal O}$) Theorem 46, p. 32: for every $\varepsilon<1$, $\mathsf{PARITY}$ is not in $n^{\varepsilon}$-$\mathsf{almost}$-$\mathsf{Formula}[n^{2-9\varepsilon}]$, even with arbitrary oracles of fan-in $<n^{\varepsilon}$ at the bottom layer of principal formulas computing gates of fan-out $>1$ | almost formulas | oracle fan-in $<n^{\varepsilon}$, placement as stated | proved "analogously to Theorem 30" (pp. 32 to 33). Without oracles: Theorem 30, p. 23 |
| Shrinkage for Andreev's function [Hås98, Tal14] | (D3$^{\mathcal O}$) Theorem 47, p. 33: $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$ | formulas with a top $\mathsf{GapAND}_{O(N)}$ | oracle fan-in $N^{\beta}$ with $\beta<\varepsilon$ | proof given (pp. 33 to 34) |
| Pseudorandom generator for MCSP [CKLM19] | (D3$^{\mathcal O}$, second item) Theorem 47, p. 33: $\mathsf{MCSP}[2^n/n^4]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$ | as above | as above | relies on Claim 48 (p. 34), for which the source writes "We omit the details of this proof" |
| Random restrictions for $\mathsf{AC}^0$, via compression games [CS12] | (E3$^{\mathcal O}$) Proposition 50, p. 35: $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ if the total number of input wires feeding the $\mathcal O$-gates is $n/(\log n)^{\omega(1)}$ | $\mathsf{AC}^0$, polynomial size | total oracle fan-in | "easily follows" from [OS15, Section 5] and [CS12] (p. 35); no detailed proof |
| Pseudorandom restrictions for MCSP in $\mathsf{AC}^0$ [CKLM19], below the threshold | Theorem 52, p. 37: there is a constant $c$ such that for all $\varepsilon>0$, constants $d$, and $O_1,\dots,O_d$ with $\prod_{i=1}^dO_i\le N/(\log N)^{\omega(1)}$, $\mathsf{MCSP}[n^c,n^{2c}]\notin\mathsf{AC}^0_d[O_1,\dots,O_d][\mathrm{poly}(N)]$ ($\varepsilon$ does not occur in the conclusion as printed) | $\mathsf{AC}^0_d$, polynomial size | fan-in per level, product bounded | proof given (pp. 37 to 39); the proof shows size $\Omega(N\log N)$ is needed (p. 38) |
| Near-quadratic formula bound for MCSP [HS17], below the threshold | (B4$^{\mathcal O}$) Theorem 2, p. 9 = Theorem 59, p. 41: there is a universal constant $c$ such that for all constants $\varepsilon>0$ and $\alpha>2$, $\mathsf{MCSP}[n^c,2^{(\varepsilon/\alpha)\cdot n}]$ is not computed by oracle formulas $F$ with $\mathrm{SIZE}_3(F)\le N^{2-\varepsilon}$ and adaptivity $o(\log N/\log\log N)$ | De Morgan formulas with oracle gates anywhere | oracle of fan-in $\beta$ charged $\beta^3$ (Section 6); adaptivity $o(\log N/\log\log N)$ | proof given (pp. 41 to 46) |
| Lower bounds through reductions | Corollary 51, p. 36: $\mathsf{PARITY}$ is not computable by subquadratic-size $n^{\varepsilon}$-almost formulas with $n^{\varepsilon'}$ oracle gates computing $\mathsf{MCSP}[2^{n^{1/2}}/2n,2^{n^{1/2}}]$, assuming that after replacing all oracles by $n^{\varepsilon}$-almost formulas of size $N^{1.1}$ the total size stays below $N^{2-9(\varepsilon+\varepsilon')}$, for $\varepsilon+\varepsilon'<1$. On p. 10: by Theorem 2 B1$^{\mathcal O}$ and B3$^{\mathcal O}$, a reduction of the kind described from $\mathsf{InnerProduct}$ to $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]$ "does not exist" | almost formulas; Formula-XOR | as stated | Corollary 51 proved from Theorems 29 and 46. "Analogous arguments" for other frontiers are not given (p. 36) |
| Monotone bounds (Razborov for $k$-Clique; Karchmer, Wigderson for ST-CONN) | cited from [Yao89]: they "extend to boolean devices with monotone oracles of bounded fan-in" (p. 10) | monotone circuits, monotone formulas | monotone oracles of bounded fan-in | not proved here; [Yao89] not read |

Two general claims of the paper on this item. "While Theorem 2 does not specify that,
we actually localize all proofs of the lower bounds from B3 and B4 we are aware of" (p.
9). Section 5.2 (p. 36): the localizations below the threshold "show that one cannot
obtain strong circuit lower bounds by 'lowering the threshold' in certain hardness
magnification proofs."

Corollary 61 (p. 41) uses Theorem 59: "The Anti-Checker Hypothesis is false." The
hypothesis (p. 41, restated from [OPS19]): for every $\lambda\in(0,1)$ there are
$\varepsilon>0$ and sets $Y_1,\dots,Y_\ell\subseteq\{0,1\}^n$, $\ell=2^{(2-\varepsilon)n}$,
$|Y_i|=2^{n^{1-\varepsilon}}$, such that every $f\notin\mathsf{Circuit}[2^{n^{\lambda}}]$
has some $Y_i$ on which every circuit of size $2^{n^{\lambda}}/10n$ errs.

## 4. The stated exceptions

| What | What the source says | Number, page |
| --- | --- | --- |
| [IPS97] wire bound for Parity in $\mathsf{TC}^0_d$ | $\mathsf{Parity}_n\notin\mathsf{TC}^0_d[n^{1+c^{-d}}]$ for a constant $c>0$ (wires). Since by [AK10, CT19] Parity has $O(n)$-wire $\mathsf{TC}^0$ circuits with at most $n^{1-\varepsilon}$ oracle gates of fan-in at most $n^{\varepsilon}$ at depth $O(1/\varepsilon)$, "it cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$ that depends on $\varepsilon$." Also: the magnification theorems of [AK10, CT19] "do not achieve a magnification frontier" | prose, p. 10 |
| A non-localizable bound above the threshold, frontier D | Theorem 49 (p. 35): there is $L\in\mathsf E$ with $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all constants $\varepsilon>0$, but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$. On p. 34: "this lower bound does not localize in the sense of Theorem 47." On p. 10 it is called "both above the magnification threshold and provably non-localizable" | Theorem 49, p. 35 |
| The uniform lower bound of [Oli19] | footnote 12 (p. 11): the magnification theorem of [Oli19] has a form for uniform randomized algorithms whose proof gives an algorithm with oracle gates of small fan-in; "the unconditional lower bound established in the same paper does not extend to algorithms with such oracle gates." Section 1.4 cites this as a frontier where the Item 3 bound is "sensitive to the presence of small fan-in oracles" | footnote 12, p. 11 |
| $\mathsf{AC}^0$ with parity gates and per-level fan-in | Remark 53 (p. 37): a lower bound for an explicit problem with parameters like Theorem 52 "is not known for $\mathsf{AC}^0$ oracle circuits extended with parity gates" | Remark 53, p. 37 |
| Adaptivity in Theorem 59 | Theorem 59 needs adaptivity $o(\log N/\log\log N)$. Remark 60: adaptivity "can be at most $O(\log N)$" given $\mathrm{SIZE}_3(F)\le N^{2-\varepsilon}$. The paper calls this "a moderate constraint on the adaptivity" (p. 41). The case of adaptivity between these: not treated in the source | Theorem 59, Remark 60, p. 41 |
| Magnification without oracle circuits | A.2 (p. 52): "not every hardness magnification theorem needs to lead to an unconditional construction of efficient oracle circuits. (All the proofs that we know of produce such circuits though.)" Section 1.4 (p. 11): "it might be possible to establish magnification theorems using a technique that does not produce circuits with small fan-in oracles" | A.2, p. 52; Section 1.4, p. 11 |
| Parameters | footnote 11 (p. 10): whether a technique avoids the barrier "is relative to a particular magnification theorem" | footnote 11, p. 10 |

Scout's remark. Page 10 says "In Section 3.2 we identify one specific lower bound related
to HM frontier D which is both above the magnification threshold and provably
non-localizable, cf. Theorem 49". Theorem 49 is in Section 5.1.4 (p. 35), not 3.2. The
same sentence is in arXiv v1 and in ITCS 2020. I record it as printed.

## 5. The thesis

The paper states no thesis, conjecture or hypothesis about locality under that name.
What it states:

- A belief. Section 1.3 (p. 8): "we believe that this barrier applies more broadly."
- An assessment. Section 1.4 (p. 11): "locality provides a unified explanation for the
  difficulty of adapting combinatorial lower bound techniques to exploit most (if not
  all) known magnification frontiers".
- An observation. A.2 (p. 52): "All the proofs that we know of produce such circuits
  though." Paired with: "not every hardness magnification theorem needs to lead to an
  unconditional construction of efficient oracle circuits."
- Two ways out, as possibilities (Section 1.4, p. 11): new frontiers whose Item 3
  bound is sensitive to small fan-in oracles (achieved for uniform bounds in [Oli19]);
  magnification by a technique that produces no circuits with small fan-in oracles.
- Open problems (Section 1.4, p. 11): "Can we, for example, come up with non-localizable
  lower bounds similar to Theorem 49 which would be above the magnification threshold
  and work for a problem more closely related to the one from the correponding HM
  frontier?" (spelling as printed). Also: "it would be useful to investigate the
  locality of additional lower bound techniques." Two further open problems concern
  natural proofs: whether worst-case $\mathsf{MCSP}[n^c,2^{n^{\gamma}}]$ with $\gamma<1$
  is non-naturalizable, and whether magnification overcomes natural proofs for
  non-meta-computational problems (p. 11). The paper does not settle these later (I
  found no later item on them in the text read).

In our notation, the A.2 observation reads (scout's paraphrase, not the source's
statement): for each magnification theorem known to the authors, with problem $Q$,
model $\mathcal C$ and threshold $s$, the proof yields $Q\in[q,\ell,a]\text{–}\mathcal C$
with size about $s$ and $\ell$ small. The paper proves instances of this only for the
rows of Tables 2A and 2B, some "by inspection". It does not state it as a general claim
about every threshold.

## 6. Cost conventions: how an oracle gate is charged

| Model | Charge of an oracle gate | Where |
| --- | --- | --- |
| $[q,\ell,a]\text{–}\mathcal C$ (Definition 11) | not stated in the source. Oracle gates are bounded separately by $q$, $\ell$, $a$; $E_n$ must be "a circuit from $\mathcal C$" | pp. 13 to 14 |
| $\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$ | the circuit has "$N^{1.01}$ gates"; scout's reading: an oracle gate counts as one gate | p. 28 |
| $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}$ | size counts leaves; the number of oracle gates is bounded separately (B3$^{\mathcal O}$: at most $N^{2-3\delta}$; Lemma 45 proof: $t\le s/n^{\delta}$). Scout's reading: an oracle gate costs nothing in size | pp. 9, 30 |
| almost formulas with bottom oracles | "$L'(f)$ be the size (i.e. the number of leafs) of the smallest formula with local oracles at the bottom"; scout's reading: oracle gates cost nothing in size | p. 33 |
| $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[s]$ | not stated in the source | p. 33 |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ and $(\mathsf{AC}^0)^{\mathcal O}$ in Propositions 42, 50 | charged by the total number of input wires feeding the oracle gates, i.e. by total fan-in | pp. 29, 35 |
| $(\mathsf{AC}^0[\oplus])^{\mathcal O}$ in Proposition 39; $\mathsf{AC}^0_d[O_1,\dots,O_d]$ | an oracle gate is a gate at a level; the fan-in per level is bounded by $O_i$; size is polynomial. In depth, an oracle gate occupies one level (p. 36; $S_i$ in the proof of Theorem 52, p. 38) | pp. 28, 36 to 38 |
| oracle formulas, $\mathrm{SIZE}_t$ | by fan-in: an oracle gate of fan-in $\beta$ is replaced by a formula of size $\beta^t$ that reads each input $\beta^{t-1}$ times. Formally, $\mathrm{SIZE}_t(F_1\wedge F_2)=\mathrm{SIZE}_t(F_1\vee F_2)=\mathrm{SIZE}_t(F_1)+\mathrm{SIZE}_t(F_2)$ and $\mathrm{SIZE}_t(\mathcal O(F_1,\dots,F_\beta))=\beta^{t-1}\sum_{i=1}^{\beta}\mathrm{SIZE}_t(F_i)$. Theorem 59 uses $t=3$. Size of a leaf: not stated in the source (scout's reading: 1) | pp. 9, 40 |
| $\mathsf{TC}^0[O(n)]$ for [AK10] | "number of wires" on p. 10; not stated in Proposition 63 | pp. 10, 52 |

## 7. Seed check

### `e2/STATE.md`, N14

| # | Sentence of the seed | Verdict |
| --- | --- | --- |
| 1 | "The problems that magnify have, without any assumption, small circuits once oracle gates of small fan-in are allowed." | **Corrected.** The paper shows this for the problems of its five frontiers (Table 2A: Proposition 39, Theorem 2 = Proposition 43, Theorems 46, 47, Proposition 50; pp. 9, 28 to 35) and lists seven earlier results (Proposition 63, p. 52, "by inspection", no proofs). It does not claim it for every problem that magnifies: "not every hardness magnification theorem needs to lead to an unconditional construction of efficient oracle circuits. (All the proofs that we know of produce such circuits though.)" (p. 52) |
| 2 | "The usual lower-bound techniques for weak models extend to circuits with such gates." | **Corrected.** The source says they "quite often easily extend" (abstract, p. 1). It shows it for the techniques of Section 3 above, each under stated limits on oracle fan-in, number, placement or adaptivity (pp. 28 to 46) |
| 3 | "Not every technique does." | **Confirmed.** p. 10 (the [IPS97] wire bound against [AK10, CT19]); Theorem 49, p. 35; footnote 12, p. 11 |
| 4a | "For the self-reducible problems of N10 the reason is visible: the self-reduction to instances of size $n^{\varepsilon}$ is itself a nearly linear circuit with oracle gates of fan-in $n^{\varepsilon}$" | **Corrected.** It is in print, not only derived: Proposition 63, first item (p. 52), for $\mathsf{BFE}$, $\mathsf W_{S_5}$, $\mathsf{W5\text{-}STCONN}$: $[O(n^{1-\beta}),\,n^{\beta},\,O(1/\beta)]\text{–}\mathsf{TC}^0[O(n)]$, stated "by inspection" without proof; and p. 10 for $\mathsf{Parity}_n$ ([AK10, CT19]): size $O(n)$ wires, at most $n^{1-\varepsilon}$ oracle gates of fan-in at most $n^{\varepsilon}$, depth $O(1/\varepsilon)$. The size is linear, $O(n)$. Whether these are "the self-reducible problems of N10": not checked in this run (N10 was not in scope) |
| 4b | "(derived)" | **Corrected.** See 4a: stated in this source |

### `e2/STATE.md`, N8

| Item | Verdict |
| --- | --- |
| "Consequence: a lower-bound method for depth that stays valid when arbitrary gates of fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for such $t$." | **Not found** in this source. The paper has no depth charge per oracle gate as a parameter (Definition 11), no oracle gates of fan-in $\log N$ at cost $O(\log\log N)$, and no statement on depth methods or on $H(t)$. What the paper does have is recorded in Section 1.4 above, for K-05. I neither prove nor refute N8 |
| "Audit. K-05, against the formal definition of the locality barrier (M-06)" | **Corrected.** The paper has no formal definition of the barrier. It has a formal definition of local circuit classes $[q,\ell,a]\text{–}\mathcal C$: Definition 11, pp. 13 to 14, repeated as Definition 62, pp. 51 to 52 (Section 1.1 above). The barrier is prose (Section 1.2 above) |

### `e2/CHARTER.md`, X1

Sentence: "In print as a thesis for the problems that Chen and others 2022 treat".

**Corrected.** The paper does not state a thesis. For the problems it treats it proves,
or states by inspection, circuits with small fan-in oracle gates: the five frontier
problems (Table 2A) and the seven items of Proposition 63 (Table 2B). For the rest it
states an observation ("All the proofs that we know of produce such circuits", p. 52)
and a belief ("this barrier applies more broadly", p. 8). Scout's remark: in Table 2A
the oracle circuit's size, as printed, is at or below the threshold of the same row, in the same model
with the oracle placement restricted; this is my comparison of the printed parameters,
not a statement of the source. In Table 2B the depth of the LW13 circuit is not stated
in the source. Scout's remark: X1 as a hypothesis about "every amplification threshold
in the ledger" is not a statement of this source.

## 8. Abstract against full text

- The abstract says the magnification theorems "unconditionally show" efficient oracle
  circuits for "the problems Q considered above". The full text proves this for frontiers
  A to E with oracle placement restricted, mostly "by inspection" of a proof (pp. 28 to
  35), and lists earlier results without proof (p. 52).
- The abstract says lower-bound techniques "quite often easily extend". The full text
  needs parameter limits: per-level fan-in products (Proposition 39, Theorem 52), total
  oracle fan-in (Propositions 42, 50), adaptivity $o(\log N/\log\log N)$ (Theorem 59),
  $\beta<\varepsilon$ (Theorem 47). One proof step is omitted (Claim 48). It gives one
  non-localizable bound above a threshold (Theorem 49) and the [IPS97] exception (p. 10).
- The abstract says slightly superlinear bounds for "certain versions" of MCSP imply no
  natural proofs. Theorem 1 (p. 7) fixes these versions: approximate
  $\mathsf{MCSP}[(n^c,0),(2^{n^{\gamma}},n^{-c})]$ and worst-case $\mathsf{MCSP}[n^c,2^n/n^c]$
  against $\mathsf{Circuit}[N^{1+\varepsilon}]$. The case $\mathsf{MCSP}[n^c,2^{n^{\gamma}}]$
  with $\gamma<1$ is left open (pp. 8, 11).

## 9. Not verified, and read depth

Read depth, manuscript (WRAP 170343):

| Part | Depth |
| --- | --- |
| Sections 1, 2, 3.4, 4.2, 5.1, 5.2.2 statements, Appendix A (pp. 1 to 14, 24, 27 to 41, 50 to 52) | full text |
| Sections 3.1 to 3.3 (pp. 14 to 23): statements | full text; the proofs of Theorem 15, Corollary 19, Lemma 27 and Claim 28 (pp. 15 to 23) skimmed |
| Section 4.1 (pp. 25 to 27): Lemmas 34, 35 and the proof of Theorem 1 | full text of the statements; the proofs of Lemmas 34, 35 skimmed |
| Section 5.2.1 (pp. 36 to 39): Theorem 52, Lemmas 54 to 56, Remark 57 | statements full text; the proof read |
| Proof of Theorem 59 (pp. 41 to 46) | skimmed (statements of the potential function's properties read, Cases I to IV not checked) |
| References (pp. 47 to 50) | skimmed |

Item 1 to 6 statements: full text. Seeds N14, N8 (the named parts), X1: checked against
the full text.

Page images read (150 or 130 dpi): pp. 4, 5, 9, 10, 13, 14, 23, 24, 28, 29, 30, 32, 33,
35, 37, 41, 50, 51, 52. Formulas on other pages were taken from extracted text only:
pp. 7, 8, 11, 12 (Theorem 1 and Section 1.4), 15 to 22, 25 to 27, 31 (Proposition 43
proof sketch), 34 (Claim 48), 36 (Corollary 51, notation $\mathsf{AC}^0_d[O_1,\dots,O_d]$),
38 to 40 (proof of Theorem 52, $\mathrm{SIZE}_t$, Proposition 58), 42 to 46.

Not verified:

1. The journal version of record (10.1145/3538391) was not opened. Every item above may
   differ there. Its reference list has at least five works not cited in the manuscript
   (Section 0). Listed for the owner.
2. The comparisons of arXiv v1 with ECCC and with the manuscript are letter-level only.
   Formulas, subscripts and exponents were not compared between versions.
3. ITCS 2020 was spot-checked, not compared in full.
4. The meaning of $\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}$ (Theorems 47, 49) is my
   reading; the source does not define it.
5. All citations inside the paper ([AK10], [CT19], [LW13], [OS18], [OPS19], [MMW19],
   [OS15], [CS12], [Yao89], [HS17], [CKLM19], [Tal17a], [KR13]) were not opened. Their
   content is recorded only as this paper states it.
6. Proposition 63 and the "by inspection" items of Table 2A have no proof in the source.
   Claim 48 has its proof omitted.
