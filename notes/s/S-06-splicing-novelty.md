# S-06: novelty search for the splicing lemma

Scout run, 7 Dec 2026. Status of the lemma is unchanged: **derived**. This note
reports what the literature says. It claims no proof.

## 1. The statement searched

From `STATE.md` E8 and `catalogue/entries/B-004-splicing-lemma.md` (branch `team/z`).

Let $A$ be a total, deterministic functional from circuits to strings. Let it be
extensional: $[C]=[C']$ implies $A(C)=A(C')$, for circuits with the same number $n$ of
inputs. Read inputs as numbers $0\le x<2^n$. For $0\le t\le 2^n$ let $S_t$ compute
$C'(x)$ for $x<t$ and $C(x)$ for $x\ge t$. Then $\lvert S_t\rvert=\lvert C\rvert+\lvert C'\rvert+O(n)$.
If $A(C)\ne A(C')$, binary search over $t$ finds, with $n+2$ calls of $A$, a point $t$
with $C(t)\ne C'(t)$. If $A$ runs in polynomial time, so does the search.

Three features matter for the comparison below.

- (F1) $A$ is exactly extensional and deterministic.
- (F2) No bound on the number of points where $C$ and $C'$ differ.
- (F3) One search path, exactly $n+2$ calls.

## 2. Queries

Tools: a general web search engine (standard and extended modes), the arXiv API (title
and abstract search), Crossref and doi.org for identifiers. Queries, in order:

1. indistinguishability obfuscation implies differing-inputs obfuscation circuits
   differing on polynomially many inputs binary search
2. "binary search" hybrid argument find input where two circuits differ distinguisher
3. extensional property of circuits polynomial time find a point where two circuits
   differ "Rice" circuits black-box
4. Boyle Chung Pass "On Extractability Obfuscation" pdf
5. "extractability obfuscation" Boyle Chung Pass "differ on polynomially many inputs"
   indistinguishability obfuscation implies (extended)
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
    (extended)
16. obfuscation hybrid "one input at a time" exponentially many hybrids iO "2^n
    hybrids" input-by-input
17. exact learning equivalence query counterexample "binary search" between two
    hypotheses find point of disagreement membership queries Rivest Schapire

The search engine returned few primary sources. Its free-text answers were not used as
evidence; only opened full texts were.

## 3. Sources opened, and how each differs

Identifiers were resolved on 7 Dec 2026; the log is `checks/S-06_citation_check.json`.
PDFs are in `sources/pdf/` of the main checkout under the names given.

### 3.1 Boyle, Chung, Pass: the nearest source

*On Extractability (a.k.a. Differing-Inputs) Obfuscation.* Full version dated 16 April
2014, author copy from the page of the second author. Cryptology ePrint 2013/650
(abstract page: title and authors match). Proceedings: TCC 2014, LNCS 8349,
doi 10.1007/978-3-642-54242-8_3 (Crossref: "On Extractability Obfuscation", Boyle,
2014; match). File:
`Boyle-Chung-Pass-2014-extractability-obfuscation-full-version-2014-04-16-authorcopy-Chung-page.pdf`.
Read depth: Section 6.1 in full (Definition 6.1, Theorem 6.2, Lemma 6.3 with Claims
1–3, pp. 31–36); the introduction's paragraph on Theorem 1.5; abstract. The
proceedings version was not opened.

*Statement, in my words.* Theorem 6.2: an indistinguishability obfuscator $O$ for
P/poly is also a weak extractability obfuscator. That is: for every probabilistic
polynomial-time adversary that distinguishes $O(C_0)$ from $O(C_1)$ with advantage
$1/p(k)$, there is a probabilistic polynomial-time extractor that, given $C_0,C_1$ and
the auxiliary input, outputs a point where $C_0$ and $C_1$ differ. This holds whenever
$C_0,C_1$ differ on at most $d(k)$ inputs, for a polynomial $d$. The extractor's time
is polynomial in $k$ and $d(k)$. Lemma 6.3 gives success probability $1-\mathrm{negl}(k)$.

*Proof, in my words.* For $v\in\{0,\dots,2^n\}$ the circuit $C_v$ computes $C_0(x)$ for
$x<v$ and $C_1(x)$ for $x\ge v$; its size is $O(\lvert C_0\rvert+\lvert C_1\rvert)$.
The extractor runs a binary search over $v$. At each node it estimates, by sampling,
the adversary's advantage between the obfuscations of the left pair and of the right
pair. It recurses into every half whose estimate exceeds a threshold
$\varepsilon/(kd)$. At depth $n$ the two circuits differ in one known point; the
adversary still separates them, so by the security of $O$ they are not equivalent,
and that point is a differing input (Claim 2). Claim 3 shows a path survives: the
advantage splits additively, and so does the count of differing points below a node,
so the ratio of advantage to count is kept on some branch. Claim 1 bounds the visited
nodes by $n\cdot d$.

The text also gives the case of a single differing input $x^*$ as a warm-up. There the
middle circuit is equivalent to one end, so the advantage passes to one half up to a
negligible amount, and $n$ halvings determine $x^*$. It explains why plain binary
search fails in its setting when $d$ is superpolynomial: the advantage may halve at
each step.

*How it differs from the splicing lemma.*

- **Same construction.** The circuits $C_v$ are the splices $S_t$ of the lemma, with
  the roles of the two circuits exchanged. The final step is the same: neighbouring
  splices differ in one point, and a separation there yields a point of difference.
- **Another setting.** In place of an extensional $A$ the source has a probabilistic
  adversary applied to obfuscations. In place of extensionality it has the security of
  $O$: equivalent circuits give obfuscations that the adversary separates only with
  negligible advantage. Equality of values is replaced by estimated advantages.
- **Weaker in (F2).** The source needs a polynomial bound on the number of differing
  points; the lemma needs none. The bound is needed there because advantages split; in
  the exact setting the values $A(S_\ell)\ne A(S_h)$ cannot split, since $A(S_m)$
  differs from at least one of them.
- **Weaker in (F3).** The source visits up to $n\cdot d$ nodes, each with many
  samples, and succeeds with overwhelming probability. The lemma follows one path with
  $n+2$ deterministic calls.
- **Stronger in another direction.** The source's adversary need only be
  computationally extensional (through $O$), and it may err.
- **Formal relation.** Neither statement implies the other as stated. A conditional
  link, derived here and not audited: if an indistinguishability obfuscator for P/poly
  exists and $A$ is a deterministic extensional decision in polynomial time, then
  $\tilde C\mapsto A(\tilde C)$ separates $O(C_0)$ from $O(C_1)$ with advantage $1/2$
  whenever $A(C_0)\ne A(C_1)$, because $O(C_b)$ computes $[C_b]$. Theorem 6.2 then gives
  a probabilistic extractor for pairs with polynomially many differing points. That is
  weaker than the lemma and rests on an assumption.
- **Attribution.** The source presents the argument as its own. It cites no earlier
  binary search of this kind in Section 6.1.

*Classification.* Same idea, same splices, in another setting. The source's warm-up
treats one differing input informally. The exact deterministic case with any number of
differing points, which is the lemma, is not stated there.

### 3.2 Nishimaki, Wichs, Zhandry: the same search reused, in traitor tracing

*Anonymous Traitor Tracing: How to Embed Arbitrary Information in a Key*, EUROCRYPT
2016, doi 10.1007/978-3-662-49896-5_14 (Crossref: title, Nishimaki, 2016; match).
ePrint 2015/750. Opened: only the talk slides from the third author's page,
`Nishimaki-Wichs-Zhandry-2016-anonymous-traitor-tracing-slides-Zhandry-page.pdf`. Read
depth: slides, read in full as text. The paper itself was not opened.

The slides pose an "oracle jump finding" problem: a function on $[0,N]$ with a few
jumps, small at $0$ and large at $N$; find one jump. The earlier tracing algorithm of
Boneh, Sahai and Waters (2006) uses a linear scan. The slides use binary search that
"always recurse[s] on gap", and credit the algorithm to "[BCP'14], entirely different
context". *Difference:* the index set is user indices of a broadcast scheme, not
inputs of a circuit; the values are estimated probabilities. Same idea in another
setting. Evidence, from slides only, that in this literature the binary search over
threshold hybrids is attributed to Boyle, Chung and Pass, not treated as folklore.

### 3.3 Barak and others: the differing-inputs notion, without a search

*On the (Im)possibility of Obfuscating Programs.* Author copy dated 18 July 2010,
`Barak-et-al-2010-07-18-impossibility-obfuscating-programs-authorcopy-boazbarak.pdf`.
Journal version: J. ACM 59(2), 2012, doi 10.1145/2160158.2160159 (Crossref: title,
Barak, 2012; match). The journal version was not opened; numbering below is that of
the 2010 copy. Read depth: Section 5 (Conjecture 5.1, the scaled-down Rice theorem)
and Section 7 (Definition 7.1, Propositions 7.2 and 7.3, Definition 7.4) in full;
the rest searched as text for "hybrid", "differ", "binary search".

Definition 7.4 (differing-inputs obfuscator) asks for an algorithm that, from a
distinguisher, outputs an input where two circuits differ. That is the output of the
lemma. Proposition 7.3 shows that an efficient indistinguishability obfuscator is
competitive with any other obfuscator; the text infers that if differing-inputs
obfuscators exist, any indistinguishability obfuscator is essentially one. *Difference:*
no splice and no binary search; the link from distinguishing to a differing input goes
through another obfuscator, not through a search. The hybrids in the paper range over
bits of secrets and over oracle queries, not over inputs of a circuit.

### 3.4 Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani: no such lemma

*Does Looking Inside a Circuit Help?*, MFCS 2017, doi 10.4230/LIPIcs.MFCS.2017.1
(doi.org: title, Impagliazzo, 2017; match). File:
`Impagliazzo-Kabanets-Kolokolova-McKenzie-Romani-2017-looking-inside-circuit-MFCS-LIPIcs.pdf`.
Read depth: Sections 3 and 4.1 in full; the whole text searched.

Lemma 3.6 (black-box query lower bound from sensitivity), Lemma 3.8 (a symmetric
property has a sensitive input $f(x)=1$ iff $x<k$, an AC$^0$ threshold function), and
Lemma 4.2 (from an $s$-sensitive easy input, a randomized Circuit-SAT algorithm that
tests $A_F(C_f)\ne A_F(C'(x\oplus r)\oplus C_f)$ after Valiant–Vazirani). *Difference:*
all of these decide; none searches for a point where two given circuits differ, and
there is no binary search. The threshold function of Lemma 3.8 is a splice of the
constants, used for another purpose. This confirms the record's Round 20 finding.

### 3.5 Chapman and Williams: a Rice-type switch, no search

*Black-Box Hypotheses and Lower Bounds*, MFCS 2021, doi 10.4230/LIPIcs.MFCS.2021.29
(doi.org: title, Chapman, 2021; match). File:
`Chapman-Williams-2021-black-box-hypotheses-lower-bounds-MFCS-LIPIcs.pdf`. Read depth:
Theorem 16 and its proof in full; the rest searched as text.

The proof of Theorem 16 uses $D_y(x)=C_k(x)\wedge F_n(y)$: a semantic property $P$ then
satisfies $P(D_y)=f(y)$, which reduces $f$ to $P$. *Difference:* this is the code that
switches behaviour, the first row of the record's table, used for a decision lower
bound. No point of difference is searched for.

### 3.6 Borchert and Stephan: decision reductions for counting properties

*Looking for an Analogue of Rice's Theorem in Complexity Theory*, ECCC TR96-060
(1996). Later versions: Kurt Gödel Colloquium 1997, doi 10.1007/3-540-63385-5_37;
Math. Logic Quarterly 46 (2000), doi 10.1002/1521-3870(200010)46:4<489::aid-malq489>3.0.co;2-f
(Crossref: both titled "Looking for an analogue of Rice's Theorem in circuit
complexity theory", Borchert, 1997 and 2000; match). File:
`Borchert-Stephan-1996-analogue-Rice-theorem-ECCC-TR96-060.pdf`. The text layer is not
readable; pages 1–6 were read as rendered images. Read depth: pages 1–6 (introduction,
Definition 2, Theorem 3 with proof). Pages 7–14 not read.

Theorem 3: for a nonempty proper subset $A$ of $\mathbb N$, one of NP, coNP,
UP $\oplus$ coUP many-one reduces to the absolute counting problem for $A$. The proof
pads Cook's circuit to shift the count. *Difference:* hardness of deciding a counting
property; no search for a differing point.

### 3.7 Hemaspaandra and Rothe

*A Second Step Towards Complexity-Theoretic Analogs of Rice's Theorem*, arXiv
cs/9907038v1 (API: title, Hemaspaandra, 1999; match); TCS 244 (2000), doi
10.1016/S0304-3975(98)00344-2 (Crossref: title, Hemaspaandra, 2000; match). File:
`Hemaspaandra-Rothe-2000-second-step-Rice-analogs-arXiv-cs9907038v1.pdf`. Read depth:
abstract and introduction; the full text searched for "binary", "hybrid", "differ",
"self-reduc", "lexicograph". *Difference:* SPP- and constant-ambiguity hardness of
counting properties; no search for a differing point was found by the text search.
Not read line by line.

## 4. Sources found but not opened (for the owner)

| Source | Identifier | Why not opened | What it might hold |
| --- | --- | --- | --- |
| Ananth, Boneh, Garg, Sahai, Zhandry, *Differing-Inputs Obfuscation and Applications* | ePrint 2013/689 (abstract page: title matches) | ePrint PDF behind a bot check; no other copy found | other results relating iO and diO |
| Hemaspaandra, Thakur, *Lower bounds and the hardness of counting properties*, TCS 326 (2004) | doi 10.1016/j.tcs.2004.03.004 (Crossref match) | publisher refused the request; no preprint found | named by the chair; a Rice-type hardness paper |
| Royer, *Semantics vs Syntax vs Computations*, JCSS 54 (1997) | doi 10.1006/jcss.1997.1487 (Crossref match, found by bibliographic query) | CORE copy behind a bot check; no PDF link on the Syracuse repository page | the feasible Kreisel–Lacombe–Shoenfield question at type 2 |
| Rivest, Schapire, *Inference of Finite Automata Using Homing Sequences*, Inf. Comput. 103 (1993) | doi 10.1006/inco.1993.1021 (Crossref match) | not searched for an open copy, for time | binary search over a counterexample to find where predictions switch |
| Boyle, Chung, Pass, TCC 2014 proceedings version | doi 10.1007/978-3-642-54242-8_3 | IACR archive copy refused | whether Section 6.1 is in the proceedings version |

A search result offered doi 10.1007/978-3-662-46497-7_26 for the paper of Ananth and
others. Crossref resolves it to Ishai, Pandey, Sahai, *Public-Coin Differing-Inputs
Obfuscation and Its Applications*. It was not used.

## 5. Related ideas known from memory or snippets only

Read depth: memory or search snippets. Nothing here is sourced.

- **Search to decision.** With $A=\mathrm{SAT}$ and $C$ the constant $0$, the splice
  $S_t$ is satisfiable iff $C'$ has a satisfying point below $t$; the search returns the
  least satisfying point. With $A(X)=[X\equiv C]$ for a fixed $C$, the search returns the
  least point where $C$ and $C'$ differ, using an oracle for "do they agree below $t$".
  So the lemma contains the usual binary search for a least witness as the case of one
  particular extensional property (derived here, not audited). Its extra content is that
  any extensional functional that separates $C$ from $C'$ will do.
- **Hybrid argument.** A chain $H_0,\dots,H_m$ with a distinguisher on the ends has a
  distinguished neighbouring pair; usually $i$ is chosen at random. Binary search over
  the chain is the deterministic way to locate a pair when values are exact.
- **Input-by-input hybrids in obfuscation.** Proofs of indistinguishability that
  change a circuit one input at a time over all $2^n$ inputs, with a loss linear in
  $2^n$ (snippets of query 16; no paper opened). They prove indistinguishability; they
  do not search for a differing input.
- **Learning.** Rivest and Schapire locate, by binary search over the splits of a
  counterexample, where the hypothesis' prediction switches (snippets of query 17 and
  memory). Same idea, other objects: strings and automata, not functions and circuits.
- **Kreisel–Lacombe–Shoenfield.** The classical proof searches for the stage where the
  output changes. The record's table already names this analogy. Bauer, arXiv
  2307.07830 (synthetic KLS), was found by the arXiv API; title only.

## 6. Result

Found in: Boyle, Chung, Pass, *On Extractability (a.k.a. Differing-Inputs)
Obfuscation*, full version of 16 April 2014, Section 6.1, proof of Theorem 6.2
(Lemma 6.3). The same splices and the same binary search appear there in the setting
of indistinguishability obfuscation: a probabilistic distinguisher, security of the
obfuscator in place of extensionality, and a polynomial bound on the number of
differing inputs. The binary search over threshold hybrids is reused in traitor tracing
(Nishimaki, Wichs, Zhandry 2016, slides), credited there to that paper.

For the exact deterministic form (F1)–(F3), no source found after a search under:
splicing lemma; hybrid argument with binary search; truth-table hybrids; binary search
for a distinguishing input; extensional functionals on circuits; Rice's theorem for
circuits and the scaled-down Rice theorem; Borchert and Stephan; Hemaspaandra and Rothe;
Hemaspaandra and Thakur (title only); Kreisel–Lacombe–Shoenfield and feasible
analogues; the Black-Box Hypothesis (Barak and others; Impagliazzo and others 2017;
Chapman and Williams 2021); differing-inputs and extractability obfuscation;
input-by-input hybrids; oracle jump finding; search to decision for semantic
properties; counterexample search in exact learning.

Whether the exact case counts as folklore: the obfuscation source treats it only as a
warm-up remark inside its own proof, and a later paper credits the search to that
source. That is evidence about attribution, not a proof that no earlier source exists.

## 7. Questions for an expert

1. Is the deterministic statement, for every extensional functional and any number of
   differing points, stated before 2014: in structural complexity (Rice-type theorems,
   leaf languages, self-reducibility), in Barak and others, or in learning theory?
2. In obfuscation, is the binary search over threshold circuits $C_v$ older than Boyle,
   Chung and Pass, for example in work on point-function or multipoint obfuscation?
3. Does the TCC 2014 proceedings version contain Section 6.1 as in the full version?
4. Is $n+2$ calls optimal for a decision $A$, or can fewer calls suffice in the worst
   case? (Not examined here.)
5. Do Hemaspaandra and Thakur (2004), or Glaßer (2004) on regular properties, contain a
   search version of their dichotomies?
