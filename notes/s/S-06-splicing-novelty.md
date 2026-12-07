# S-06: novelty search for the splicing lemma

Scout, 7 Dec 2026, second run (rework after the audit
`ledger/2026-12-07-S-06-auditor-1.md`, verdict fail). The lemma's status in the
project is unchanged: **derived**. The specialization in §3.1 is an argument made
here; it is **derived**, not audited. Statements of sources are reported with their
read depth.

## 1. The statement searched

From `STATE.md` E8 and `catalogue/entries/B-004-splicing-lemma.md` (branch `team/z`).

Let $A$ be a total, deterministic functional from circuits to strings. Let it be
extensional: $[C]=[C']$ implies $A(C)=A(C')$, for circuits with the same number $n$ of
inputs. Read inputs as numbers $0\le x<2^n$. For $0\le t\le 2^n$ let $S_t$ compute
$C'(x)$ for $x<t$ and $C(x)$ for $x\ge t$. Then $\lvert S_t\rvert=\lvert C\rvert+\lvert C'\rvert+O(n)$.
If $A(C)\ne A(C')$, binary search over $t$ finds, with $n+2$ calls of $A$, a point $t$
with $C(t)\ne C'(t)$. If $A$ runs in polynomial time, so does the search.

Features used in the comparisons below:

- (F1) $A$ is exactly extensional and deterministic; its values are strings.
- (F2) No bound on the number of points where $C$ and $C'$ differ.
- (F3) One search path; $n+2$ calls, both ends included.

## 2. Queries

Tools: a general web search engine (standard and extended modes), the arXiv API,
Crossref and doi.org, direct downloads. The engine returned few primary sources. Its
free-text answers were not used as evidence; only opened texts were.

Run 1:

1. indistinguishability obfuscation implies differing-inputs obfuscation circuits
   differing on polynomially many inputs binary search
2. "binary search" hybrid argument find input where two circuits differ distinguisher
3. extensional property of circuits polynomial time find a point where two circuits
   differ "Rice" circuits black-box
4. Boyle Chung Pass "On Extractability Obfuscation" pdf
5. "extractability obfuscation" Boyle Chung Pass "differ on polynomially many inputs"
   indistinguishability obfuscation implies (extended mode)
6. arXiv API: ti:Rice AND ti:analogs; ti:counting AND ti:properties AND
   au:Hemaspaandra; ti:looking AND ti:inside AND ti:circuit; ti:black AND ti:box AND
   ti:hypothes; ti:Rice AND ti:circuit; abs:"black-box hypothesis";
   abs:"Kreisel-Lacombe-Shoenfield"
7. Hemaspaandra Thakur "Lower bounds and the hardness of counting properties" pdf
8. Chapman Williams "black-box hypothesis" circuits lower bounds pdf
9. Borchert Stephan "Looking for an analogue of Rice's theorem in circuit complexity
   theory"
10. Royer 1997 "Semantics versus syntax versus computations" type-2 polynomial-time
    functionals pdf
11. Ananth Boneh Garg Sahai Zhandry "Differing-Inputs Obfuscation and Applications" pdf
12. traitor tracing "jump finding" binary search Nishimaki Wichs Zhandry anonymous
    traitor tracing pdf
13. feasible Kreisel-Lacombe-Shoenfield theorem polynomial time circuits effective
    operations continuity
14. Hemaspaandra Thakur "hardness of counting properties" technical report Rochester
    arXiv cs
15. "search to decision" semantic property circuits "differing input" OR
    "distinguishing input" extensional deterministic binary search hybrid circuits Rice
    (extended mode)
16. obfuscation hybrid "one input at a time" exponentially many hybrids iO "2^n
    hybrids" input-by-input
17. exact learning equivalence query counterexample "binary search" between two
    hypotheses find point of disagreement membership queries Rivest Schapire

Run 2 (the terms the audit found missing, and two framings of the dispatch):

18. "splicing lemma" circuits extensional functional binary search
19. "truth table" hybrids circuits binary search find input where two circuits differ
20. "scaled-down Rice" theorem circuits find differing input search version
21. "program equivalence" oracle find distinguishing input "interpolate" between two
    circuits hybrid binary search
22. The author page of the first author of Rivest and Schapire (publication list),
    for an open copy.

Queries 18–21 returned no source that states the lemma or a search version of it.

The audit ran 22 further web queries (W1–W22) and arXiv and Crossref queries; they are
recorded in its hand-in. They are not repeated here.

## 3. Sources, and how each relates to the lemma

Identifiers were resolved on 7 Dec 2026 (`checks/S-06_citation_check.json`; the audit
re-resolved them in `checks/audit_S-06_citations.log`). PDFs are in `sources/pdf/` of
the main checkout under the names given.

### 3.1 Boyle, Chung, Pass: the lemma is found there in substance

**Copies.**

- Full version, dated 16 April 2014, author copy from the second author's page:
  `Boyle-Chung-Pass-2014-extractability-obfuscation-full-version-2014-04-16-authorcopy-Chung-page.pdf`.
  Cryptology ePrint 2013/650 (abstract page: title and authors match). Read depth: §6
  introduction and §6.1 in full (Definition 6.1, Theorem 6.2, the overview on
  pp. 32–33, Figure 2, Lemma 6.3 with Claims 1–3, pp. 31–36); the introduction's
  paragraph on Theorem 1.5; the abstract.
- Proceedings version: TCC 2014, LNCS 8349, pp. 52–73, doi
  10.1007/978-3-642-54242-8_3 (Crossref: "On Extractability Obfuscation", Boyle, 2014;
  match). Open from the publisher:
  `Boyle-Chung-Pass-2014-extractability-obfuscation-TCC2014-LNCS8349-publisher-rd.springer.pdf`.
  Read depth: §6 opening and §6.1, pp. 66–68. It has Definition 9 and Theorem 12 (the
  full version's 6.1 and 6.2) and the overview with the one-input warm-up. It defers
  the proof: "In the full version, we prove …". The formula for $C_v$, Figure 2 and
  Lemma 6.3 are only in the full version. (The audit found this first.)

**Statement, in my words, with all its conditions.** Definition 6.1 (weak
extractability obfuscation): a uniform transformation $O$ for a class
$\mathcal M=\{\mathcal M_k\}$ is a weak extractability obfuscator if the following
holds. For every probabilistic polynomial-time adversary $\mathcal A$ and every
polynomial $p$ there are a probabilistic polynomial-time algorithm $E$ and polynomials
$p_E$, $t_E$ such that: for every polynomial $d$, for all sufficiently large $k$, for
every pair $M_0,M_1\in\mathcal M_k$ that differ on at most $d(k)$ inputs, and for every
auxiliary input $z$, if
$$\Pr\bigl[b\leftarrow\{0,1\};\ \tilde M\leftarrow O(1^k,M_b):\ \mathcal A(1^k,\tilde M,M_0,M_1,z)=b\bigr]\ \ge\ \tfrac12+\tfrac1{p(k)},$$
then $\Pr[x\leftarrow E(1^k,M_0,M_1,z): M_0(x)\ne M_1(x)]\ge 1/p_E(k)$, and $E$ runs in
time $t_E(k,d(k))$. Note that the adversary sees $M_0$, $M_1$ and $z$ in the clear.
Theorem 6.2: every indistinguishability obfuscator for P/poly is a weak extractability
obfuscator for P/poly. Lemma 6.3 gives, for the extractor built in the proof, success
probability $1-\mathrm{negl}(k)$ and running time $t_E(k,d(k))$.

**The argument of §6.1, in my words.** For $v\in\{0,\dots,2^n\}$ the circuit $C_v$
computes $C_0(x)$ for $x<v$ and $C_1(x)$ for $x\ge v$. So the circuit with index
$v=0$ computes $[C_1]$ and the one with $v=2^n$ computes $[C_0]$. The extractor searches over $v$. At each node with window $[v^L,v^R]$ and
midpoint $v^M$ it estimates, by sampling, the signed advantage of $\mathcal A$ between
the obfuscations of $C_{v^L}$ and $C_{v^M}$, and between those of $C_{v^M}$ and
$C_{v^R}$. It recurses into every half whose estimate exceeds a threshold
$\varepsilon/(kd)$, with error $\varepsilon/(k^2d)$. Claim 2: when the window is one
input, a noticeable advantage and the security of $O$ give $C_{v^L}\not\equiv C_{v^R}$,
so the point is a differing input. Claim 3.1: a node with no differing input below it
has negligible advantage, by the security of $O$. Claim 3.2: the signed advantages
split additively, $\varepsilon^L+\varepsilon^R=\varepsilon'$, and so do the counts of
differing inputs, so some branch keeps the ratio of advantage to count. Claim 1: the
visited nodes number at most $n\cdot d$. The text says why a bound on $d$ is needed
(p. 32): the advantage "could split by as much as half" at each step, so with
superpolynomially many differing inputs plain binary search can fail.

**The specialization, checked step by step.** The audit found it (auditor's hand-in,
§(1)); I checked each step against the text and in a script. Take $O$ the identity, a
deterministic extensional $A$ with string values, and the bit
$b(X)=[A(X)=A(C_1)]$, with the reference value $A(C_1)$ put in $z$ once.

1. *Where the proof uses the security of $O$.* Only in two forms, both for the
   adversary at hand. (a) Claim 2: a noticeable advantage between two circuits implies
   they are not equivalent. (b) Claims 1 and 3.1: equivalent circuits get negligible
   advantage. The theorem's hypothesis is not met (the identity is not an
   indistinguishability obfuscator), but the proof needs only (a) and (b) for this one
   adversary.
2. *(b) holds with advantage exactly $0$.* If $[X]=[Y]$ then $A(X)=A(Y)$ by
   extensionality, so $b(X)=b(Y)$.
3. *(a) holds exactly.* If $b(X)\ne b(Y)$ then $A(X)\ne A(Y)$, so $[X]\ne[Y]$. This is
   the contrapositive of extensionality.
4. *Estimates are exact.* $b$ is deterministic; take error $0$ and evaluate each
   circuit once.
5. *Root.* $C_{v=0}$ computes $[C_1]$, so $b(C_{v=0})=1$. $C_{v=2^n}$ computes $[C_0]$
   and $A(C_0)\ne A(C_1)$, so $b(C_{v=2^n})=0$. The signed advantage is
   $\varepsilon'=b(C_{v^L})-b(C_{v^R})=1$.
6. *One child.* Signed advantages lie in $\{-1,0,1\}$ and are exactly additive:
   $\varepsilon^L+\varepsilon^R=(b_L-b_M)+(b_M-b_R)=\varepsilon'$. If $\varepsilon'=1$
   then $b_L=1$, $b_R=0$, and $b_M\in\{0,1\}$: exactly one child has advantage $1$, the
   other $0$. With any threshold in $(0,1)$ exactly one path is followed. The invariant
   $b(C_{v^L})=1$, $b(C_{v^R})=0$ is kept.
7. *Unused parts.* The bound $d$, the ratio argument of Claim 3.2, the threshold's
   dependence on $d$ and the count of Claim 1 are never used.
8. *End.* When $v^R=v^L+1$, the circuits $C_{v^L}$ and $C_{v^L+1}$ agree except at
   $x=v^L$, where they give $C_1(v^L)$ and $C_0(v^L)$. By step 3 they differ there, so
   $C_0(v^L)\ne C_1(v^L)$.
9. *Count.* Reusing values: the reference $A(C_1)$ (or equally $A$ at $v=0$, by
   extensionality), $A(C_{v=2^n})=A(C_0)$, and one midpoint per level, $n$ levels:
   $n+2$ calls. Given the hypothesis $A(C_0)\ne A(C_1)$, the value at $v=2^n$ is never
   compared, so $n+1$ calls suffice (derived here; checked by the script below).

With $C_0:=C'$ and $C_1:=C$, the circuit $C_v$ is the splice $S_v$ of §1, and steps
1–9 are the proof of the splicing lemma. Check: `checks/S-06_specialization_check.py`,
log `checks/S-06_specialization_check.log`: all pairs of distinct truth tables for
$n\le 3$ and 3000 sampled pairs for each $4\le n\le 8$, seven extensional functionals,
434695 separated cases; at every node the advantages add up and exactly one child has
advantage $1$; the output is always a differing point; always $n$ levels and $n+2$
calls. The audit's script `checks/audit_S-06_splice.py` (Part B) checks the same with
its own code.

**Slips in the printed algorithm of the full version.** The audit found these. I
checked each against the extracted text of pp. 33–35; the audit also checked them on
rendered pages and in Part B and C of its script.

- Figure 2 returns $v^L$ at level $m=1$. The first call has window $[0,2^n]$ at level
  $n$, and each recursion halves the window, so at level $1$ the window still holds two
  inputs. Claim 2's "identical except on input $v^L$" needs the stop at level $0$.
  Example from the audit: $C_0=0000$, $C_1=0100$ returns $0$, where they agree.
- The update $v^M\leftarrow\lceil(v^R-v^L)/2\rceil$ omits the offset $v^L$; the
  midpoint is $v^L+(v^R-v^L)/2$.
- Claim 2 writes $C_{v^L}(v^L)=C_0(v^L)$ and $C_{v^R}(v^L)=C_1(v^L)$. Under the
  definition of $C_v$ the two values are the other way round. The conclusion is
  unaffected.
- Claim 3 uses additivity $\varepsilon^L+\varepsilon^R=\varepsilon'$. Figure 2, step 2
  passes $C_{v^L},C_{v^M}$ (and $C_{v^M},C_{v^R}$) to the adversary as its extra
  inputs, so the three estimates are taken with different extra inputs; additivity
  then needs an adversary that ignores them. The audit's Part C exhibits an adversary
  for which the extractor as printed fails, and passes when $C_0,C_1$ are given
  throughout. In the specialization above the bit $b$ depends only on the circuit and
  $z$, so this point does not arise.

None of the slips affects the specialization, which uses the repaired indices and an
adversary that ignores extra inputs. Cite "the argument of §6.1", not Figure 2 or
Lemma 6.3 as printed.

**What the deterministic statement adds, in neutral words.** It states the exact case
on its own, outside cryptography, for every deterministic extensional functional with
string values. It needs no bound on the number of differing inputs, follows one search
path, and gives an exact count of $n+2$ calls, all on splices. The source's theorem
does not state this case; its warm-up treats one differing input in the iO setting.

**Classification.** Found in substance, by specialization of the argument (steps 1–9).
Not a consequence of the statement of Theorem 6.2.

### 3.2 Rivest and Schapire: the same exact search, earlier, in automata learning

*Inference of Finite Automata Using Homing Sequences*, Information and Computation 103
(1993) 299–347, doi 10.1006/inco.1993.1021 (Crossref: title, Rivest, 1993; match).
Open scan on the first author's page:
`Rivest-Schapire-1993-inference-finite-automata-homing-sequences-InfComput103-scan-Rivest-page.pdf`.
The scan has no text layer. Read depth: §4.5 "Improving Angluin's $L^*$ Algorithm",
pp. 318–320, in full, from OCR of pages rendered at 200 dpi, with pp. 318–319 also read
as images. The rest of the paper was not read. Conference version: STOC 1989, doi
10.1145/73007.73047 (Crossref match; not opened by me; the audit reports that p. 415
credits the bound to "an unpublished result due to Schapire").

*The search, in my words.* The learner holds a hypothesis automaton $M'$ and receives a
counterexample $z$ on which $M'$ and the target $M$ give different outputs. For
$0\le i\le\lvert z\rvert$ split $z=p_ir_i$ with $\lvert p_i\rvert=i$; let $s_i$ be the
state of $M'$ after $p_i$, written as an access string. Let $\alpha_i$ be the target's
output on $s_ir_i$: roughly, the first $i$ symbols are processed by $M'$ and the rest
by $M$. Then $\alpha_0$ and $\alpha_{\lvert z\rvert}$ differ. "Using a kind of binary
search" one finds $i$ with $\alpha_i\ne\alpha_{i+1}$ in $\lg\lvert z\rvert$ membership
queries. The suffix $r_{i+1}$ is then an experiment that separates two states
(p. 319–320).

*How it relates.* Same idea: an exact binary search along a chain of hybrids whose
ends differ, ending at a neighbouring pair whose difference is local. Other setting:
the hybrid index is a position in one string, and the functional is fixed (membership
of the target), not an arbitrary extensional $A$ on circuits. Neither result implies
the other. It is older than Boyle, Chung and Pass by two decades.

### 3.3 Nishimaki, Wichs, Zhandry: the search reused in traitor tracing

*Anonymous Traitor Tracing: How to Embed Arbitrary Information in a Key*, EUROCRYPT
2016, doi 10.1007/978-3-662-49896-5_14 (Crossref match). ePrint 2015/750. Opened: the
talk slides from the third author's page,
`Nishimaki-Wichs-Zhandry-2016-anonymous-traitor-tracing-slides-Zhandry-page.pdf`. Read
depth: slides only, in full as text; the paper was not opened.

The slides pose "oracle jump finding": a function on $[0,N]$, small at $0$, large at
$N$, with a few jumps; find one. The earlier tracing of Boneh, Sahai, Waters (2006)
scans linearly. The slides use binary search that "always recurse[s] on gap", credited
to "[BCP'14], entirely different context". Same idea, other setting (user indices,
estimated probabilities). It shows the search attributed to Boyle, Chung and Pass in
that literature.

### 3.4 Barak and others: the differing-inputs notion, without a search

*On the (Im)possibility of Obfuscating Programs*, author copy of 18 July 2010,
`Barak-et-al-2010-07-18-impossibility-obfuscating-programs-authorcopy-boazbarak.pdf`;
J. ACM 59(2) (2012), doi 10.1145/2160158.2160159 (Crossref match; journal version not
opened). Numbering is that of the 2010 copy. Read depth: §5 (Conjecture 5.1) and §7
(Definitions 7.1, 7.4; Propositions 7.2, 7.3) in full; the rest searched as text.

Definition 7.4 asks for an algorithm that, from a distinguisher, outputs an input where
two circuits differ: the output of the lemma. Proposition 7.3 shows an efficient
indistinguishability obfuscator is competitive with any other obfuscator. No splice and
no binary search.

### 3.5 Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani: no search lemma

*Does Looking Inside a Circuit Help?*, MFCS 2017, doi 10.4230/LIPIcs.MFCS.2017.1
(doi.org match). File:
`Impagliazzo-Kabanets-Kolokolova-McKenzie-Romani-2017-looking-inside-circuit-MFCS-LIPIcs.pdf`.
Read depth: §3 and §4.1 in full; the rest searched as text.

Lemma 3.6 (query lower bound from sensitivity), Lemma 3.8 (a symmetric property has a
sensitive input of the form $f(x)=1$ iff $x<k$) and Lemma 4.2 (Circuit-SAT from a
sensitive easy input, by testing $A_F(C_f)\ne A_F(C'(x\oplus r)\oplus C_f)$ after
Valiant–Vazirani). All decide; none searches for a point where two given circuits
differ. The audit also searched the full version, ECCC TR17-109, as text, with the same
finding.

### 3.6 Chapman and Williams: a Rice-type switch, no search

*Black-Box Hypotheses and Lower Bounds*, MFCS 2021, doi 10.4230/LIPIcs.MFCS.2021.29
(doi.org match). File: `Chapman-Williams-2021-black-box-hypotheses-lower-bounds-MFCS-LIPIcs.pdf`.
Read depth: Theorem 16 and its proof; the rest searched as text. The proof uses
$D_y(x)=C_k(x)\wedge F_n(y)$, so a semantic $P$ has $P(D_y)=f(y)$. A decision
reduction; no point of difference is searched for.

### 3.7 Borchert and Stephan: decision reductions for counting properties

*Looking for an Analogue of Rice's Theorem in Complexity Theory*, ECCC TR96-060.
Later versions: doi 10.1007/3-540-63385-5_37 (1997) and doi
10.1002/1521-3870(200010)46:4<489::aid-malq489>3.0.co;2-f (2000); Crossref match for
both. File: `Borchert-Stephan-1996-analogue-Rice-theorem-ECCC-TR96-060.pdf`. The text
layer is unreadable; pages 1–6 were read as images (Definition 2, Theorem 3 with
proof); pages 7–14 not read. Theorem 3: for a nonempty proper subset $A$ of
$\mathbb N$, one of NP, coNP, UP $\oplus$ coUP many-one reduces to the absolute counting
problem for $A$. No search.

### 3.8 Hemaspaandra and Rothe

arXiv cs/9907038v1 (match); TCS 244 (2000), doi 10.1016/S0304-3975(98)00344-2
(match). File: `Hemaspaandra-Rothe-2000-second-step-Rice-analogs-arXiv-cs9907038v1.pdf`.
Read depth: abstract and introduction; full text searched as text for "binary",
"hybrid", "differ", "self-reduc", "lexicograph". Hardness of counting properties; the
text search found no search for a differing point. Not read line by line.

### 3.9 Found by the audit, not read by me

From `ledger/2026-12-07-S-06-auditor-1.md`, with the audit's read depth:

- Doron, Moshkovitz, Oh, Zuckerman, ECCC TR26-082: binary search along a random walk
  for the step where a distinguisher's value changes (overview paragraph only). Same
  idea, other setting, later.
- MIT 6.5630, Problem Set 2 (Nov 2024), problem 1: iO is diO for circuits that differ
  on at most one input (problem statement only; no stable identifier). The warm-up of
  §3.1 as an exercise.

## 4. Sources not opened (for the owner)

| Source | Identifier | Why not opened |
| --- | --- | --- |
| Ananth, Boneh, Garg, Sahai, Zhandry, *Differing-Inputs Obfuscation and Applications* | ePrint 2013/689 (abstract page: title matches) | ePrint refuses automated PDF requests. Boyle, Chung and Pass say (p. 5) that this work does not study the relation of iO to extractability obfuscation; that is their claim |
| Hemaspaandra, Thakur, *Lower bounds and the hardness of counting properties*, TCS 326 (2004) | doi 10.1016/j.tcs.2004.03.004 (Crossref match) | The audit reports an Elsevier open-archive license; the site refuses automated access. Downloadable in a browser |
| Royer, *Semantics vs Syntax vs Computations*, JCSS 54 (1997) | doi 10.1006/jcss.1997.1487 (Crossref match) | The audit reports a CC BY-NC-ND license; ScienceDirect, CORE and the Syracuse repository refuse automated access. Downloadable in a browser. The most relevant unopened lead: a feasible KLS proof could contain a splice argument |

Not used: doi 10.1007/978-3-662-46497-7_26, offered by a search result for the paper of
Ananth and others, resolves to Ishai, Pandey, Sahai, *Public-Coin Differing-Inputs
Obfuscation and Its Applications*.

## 5. Related ideas, from memory or snippets only

Nothing here is sourced.

- **Search to decision.** With $A=\mathrm{SAT}$ and $C$ the constant $0$, the search
  returns the least satisfying point of $C'$. With $A(X)=[X\equiv C]$ for a fixed $C$,
  it returns the least point where $C$ and $C'$ differ. So the usual binary search for
  a least witness is the case of one particular extensional property (derived here,
  not audited).
- **Input-by-input hybrids in obfuscation.** Proofs that change a circuit one input at
  a time over all $2^n$ inputs (snippets of query 16; no paper opened). They prove
  indistinguishability; they do not search for a differing input.
- **Kreisel–Lacombe–Shoenfield.** The classical proof searches for the stage where the
  output changes; the record's table names this analogy. Bauer, arXiv 2307.07830, was
  found by title only.

## 6. Result

The exact binary search over a chain of hybrids whose ends differ is older, in another
setting: Rivest, Schapire, Inf. Comput. 103 (1993), §4.5, doi 10.1006/inco.1993.1021.
The same search over threshold circuits is reused in traitor tracing (Nishimaki, Wichs,
Zhandry 2016, slides), credited there to Boyle, Chung and Pass.

What the deterministic statement adds to the source's argument: no bound on the number
of differing inputs, one search path, and an exact count of $n+2$ calls on splices.
These follow from the argument once advantages are exact (steps 6 and 9 of §3.1).

For an explicit statement of the deterministic case for circuits, no source found after
a search under: binary search for a point where two circuits differ; hybrid argument
with binary search; "truth table" hybrids; "splicing lemma"; extensional properties and
functionals on circuits; search to decision for semantic properties; "scaled-down
Rice" with a search version; Rice-type theorems for circuits (Borchert and Stephan;
Hemaspaandra and Rothe; Hemaspaandra and Thakur, by title only); the Black-Box
Hypothesis (Barak and others; Impagliazzo and others 2017; Chapman and Williams 2021);
Kreisel–Lacombe–Shoenfield and its feasible analogues (Royer, by title only);
differing-inputs and extractability obfuscation; input-by-input hybrids; oracle jump
finding in traitor tracing; program equivalence oracles and interpolation between two
circuits; counterexample search in exact learning (Rivest and Schapire). The audit's
queries W1–W22 add further framings; they are listed in its hand-in.

Found in substance in: the argument of Boyle, Chung, Pass (ePrint 2013/650, section
6.1; TCC 2014, doi 10.1007/978-3-642-54242-8_3), by specialization.

## 7. Proposed text for other teams' files (not edited here)

**`STATE.md`, E8.** The kickoff text is left as written; replace the bullet "E8" under
"Updates after block 1" by:

> - **E8.** The splicing lemma is derived, not computed. Audit scripts test it for
>   $n\le 10$, exhaustively for $n\le 3$. Found in substance in: the argument of Boyle,
>   Chung, Pass (ePrint 2013/650, section 6.1; TCC 2014, doi
>   10.1007/978-3-642-54242-8_3), by specialization to the identity as obfuscator and a
>   deterministic extensional functional; there the bound on the number of differing
>   inputs and the branching drop out. The exact binary search over a hybrid chain is
>   older, in automata learning (Rivest, Schapire 1993, §4.5, doi
>   10.1006/inco.1993.1021). Rests on S-06, second run; its audit is pending.

**`catalogue/entries/B-004-splicing-lemma.md`.** Replace the row "Status in the
literature" by:

> | Status in the literature | Found in substance in: the argument of Boyle, Chung, Pass (ePrint 2013/650, section 6.1; TCC 2014, doi 10.1007/978-3-642-54242-8_3), by specialization: with the identity as obfuscator and a deterministic extensional $A$, advantages are exact, one path is followed, and the bound on differing inputs is not used (derived in `notes/s/S-06-splicing-novelty.md` §3.1, not audited). Cite the argument, not Figure 2 or Lemma 6.3 as printed: the printed indices need repair. The exact binary search over a hybrid chain is older, in another setting: Rivest, Schapire 1993, §4.5, doi 10.1006/inco.1993.1021. For an explicit statement of the deterministic case for circuits, no source found after the searches of S-06 |

Replace the row "Known upper bound" by:

> | Known upper bound | Not recorded. The lemma uses $n+2$ calls of $A$. Given the hypothesis $A(C)\ne A(C')$, the right end need not be evaluated, so $n+1$ calls suffice (derived in S-06, checked for $n\le 8$ by `checks/S-06_specialization_check.py`, not audited). Whether fewer suffice was not examined |

Replace the bullet "Novelty" under "Notes" by:

> - **Novelty.** Examined in S-06 (two runs and one audit). See "Status in the
>   literature". The record's guesses "elementary" and "close to search to decision"
>   stand; the nearest source is in the obfuscation literature.

## 8. Questions for an expert

1. Is the deterministic case, for every extensional functional and any number of
   differing points, stated anywhere: in lecture notes or textbooks on iO and diO, or in
   structural complexity? Is it treated as folklore?
2. Is the binary search over threshold circuits older than Boyle, Chung and Pass, for
   example in traitor tracing (subset-cover tracing) or multipoint obfuscation?
3. Do Royer (1997) or Hemaspaandra and Thakur (2004) contain a search version, such as
   a patch or splice argument?
4. Is $n+1$ calls optimal in the worst case, given the hypothesis $A(C)\ne A(C')$?
