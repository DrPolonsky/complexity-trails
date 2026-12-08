# Trail map of expedition 2

Text of `EXPEDITION-2.md`, section 4, copied at setup on 8 Dec 2026.

A trail is a line of inquiry with a question, anchors in print, entry issues and a
kill criterion. Seven are defined. Two are worked now.

| Trail | Question | Status | Teams |
| --- | --- | --- | --- |
| C1 | When is formula depth additive under composition? | Statement half active; research half defined | K |
| C2 | Which bound, slightly above a proved one, would separate; and which proved lemmas could reach it? | Active | M, R |
| C3 | How much naturality can an implementation of $\exists$ on codes keep, class by class? | Defined | Z holds the sheet |
| C4 | Which internal structure of an NP-complete problem buys savings over exhaustive search? | Defined | Z holds the sheet |
| C5 | Which base graphs and templates admit a symmetric compositional summary? | Defined; continues expedition 1 | Z holds the sheet |
| C6 | Do oracle machines present the extensional analysts of code? When does reading the code help? | Alongside | P |
| C7 | Which axioms about computation decide which separations? | Defined | Z holds the sheet |

Identifiers are in Appendix D of `EXPEDITION-2.md`. "To locate" means the scout
resolves the identifier first.

## C1. Composition as coordination

- **Question.** For $f\diamond g$, is $D(f\diamond g)$ about $D(f)+D(g)$? The upper
  bound is trivial. The lower bound for all $f,g$ would give
  $\mathsf{P}\not\subseteq\mathsf{NC}^1$.
- **Why it fits the lens.** Depth is exactly the communication complexity of a
  relation defined by the extension. Composition ties the relations of different
  sizes. The conjecture says that an optimal protocol respects the tie.
- **Anchors.** Karchmer, Wigderson 1990. Karchmer, Raz, Wigderson 1995. Håstad 1998.
  Edmonds and others 2001. Gavinsky and others 2017. Dinur, Meir 2018. De Rezende and
  others 2024. Meir 2025. Tree evaluation: Cook and others 2012; Cook, Mertz 2024.
  To locate: Koroth, Meir; Mihajlin, Smal; Filmus, Meir, Tal; Wu.
- **Entry issues.** K-01 to K-09 (the statement half).
- **Kill criterion for the research half.** If K-07 finds a method that saves depth
  per level in the way catalytic computation saves space, the trail turns into the
  study of that method.
- **Risk.** An expert area. A map and formalizations are likelier than theorems.

## C2. Amplification and locality

- **Question.** For each separation: the exact threshold, the best proved bound in the
  same model and measure, the reduction that sets the threshold, and whether a local
  witness explains the gap. Then: which proved lemmas for unrestricted code are not
  local, and how far above linear they reach.
- **Why it fits the lens.** Amplification is coordination used as an upper bound. The
  locality barrier is the oracle test in graded form.
- **Anchors.** Allender, Koucký 2010. Chen, Tell 2019. Lipton, Williams 2013.
  Oliveira, Santhanam 2018. Oliveira, Pich, Santhanam 2021. McKay, Murray, Williams
  2019. Chen, Jin, Williams 2019 and 2020. Chen and others 2022. Impagliazzo,
  Kabanets, Kolokolova 2009. To locate: Arora, Impagliazzo, Vazirani (draft, 1992);
  Murray, Williams 2017.
- **Entry issues.** M-01 to M-10, R-01 to R-05.
- **Caution.** Self-reducibility relativizes. Coordination alone cannot settle P
  against NP.
- **Risk.** This is the field's known wall.

## C3. The naturality spectrum of quantifier elimination

- **Question.** $\exists$ is left adjoint to weakening, and SAT is that adjoint applied
  to all variables. On codes, which classes implement $\exists$ so that it commutes
  with restriction and substitution, and at what cost?
- **Anchors.** Darwiche, Marquis 2002, the knowledge compilation map: in effect a table
  of code classes against natural operations. To locate: Lawvere 1969 on adjointness;
  the few-subpowers theorem; parametricity (Reynolds; Wadler).
- **Seeds from the analysis record (derived, not audited).** No extensional selector
  for SAT is equivariant under a non-trivial group of variable permutations ("exactly
  one variable of a cycle is true"). Boundary summaries of a sub-instance with $k$
  boundary variables need $O(k^2)$ bits for 2-CNF and for affine systems, at least
  $\binom{k}{k/2}$ for Horn, $2^k$ for 3-CNF. The cube of restrictions commutes on
  extensions and not on codes: merging equal residual functions gives decision
  diagrams, merging equal residual codes gives caching.
- **Kill criterion.** If the knowledge-compilation literature already holds the
  spectrum as a theorem, the trail becomes a catalogue entry.
- **Risk.** May be known to another community.

## C4. NP-complete problems by internal structure

- **Question.** Symmetries, stratifications and self-reductions of each problem, and
  what each buys below $2^n$.
- **Anchors (all to locate).** The isomorphism conjecture of Berman and Hartmanis. The
  CSP dichotomy (Bulatov; Zhuk). Random self-reducibility (Feigenbaum, Fortnow).
  Compositions and kernel lower bounds (Bodlaender and others; Fortnow, Santhanam;
  Drucker). Exact algorithms.
- **Tension to hold.** At the coarse level the NP-complete problems are conjectured
  isomorphic, and in the algebraic theory of CSPs they are the problems with no higher
  symmetry. The content is fine-grained.
- **Risk.** Sprawl.

## C5. Shapes with partial symmetry

- **Question.** The continuation of expedition 1: which base graphs and templates
  admit a symmetric compositional summary, as hypercubes do (root notes `A-09`,
  `A-11`).
- **First issue, mechanical and decisive.** Build the Lean files that the unrefereed
  preprint of September 2026 claims (doi 10.83295/w6f2-js7n; see root note `A-13`).
  Not scheduled. The owner's word is needed.
- **Also here.** The open issues of the frozen board.
- **Risk.** Such results measure the lack of an order.

## C6. Semantic classes and presentations

- **Question.** A procedure on codes is extensional if it depends only on the function
  computed. The owner's conjecture: for an extensional function or predicate on codes
  of functions of a given type, the best running times are attained by black-box
  algorithms. Where is this true, and what does it cost to look inside?
- **Anchors.** Royer 1997 (journal version; held in `sources/pdf/`). To locate:
  Chapman, Williams 2021; the scaled-down Rice conjecture in Barak and others; the
  black-box hypothesis of Impagliazzo and others 2017; Ilango, ePrint 2025/1296, and
  its announced follow-up.
- **Seeds.** N23.
- **Entry issues.** P-01 to P-05.
- **Risk.** Narrow.

## C7. The axiomatic lens and the hardness spectrum

- **Question.** Which axioms about computation decide which separations? Where do
  proved lower bounds sit among theories, and what is independent of what?
- **Anchors.** Impagliazzo, Kabanets, Kolokolova 2009. Razborov 1995 (two papers).
  Müller, Pich 2020. Pich, Santhanam 2021. Li, Oliveira 2023. Atserias, Buss, Müller
  2023. Chen, Li, Oliveira 2024. Krajíček, Oliveira 2017. Pudlák 2017. Beklemishev
  2003. To locate: Arora, Impagliazzo, Vazirani (draft).
- **Link to C2.** Chen, Li, Oliveira 2024 report an amplification phenomenon for
  provability. Issue M-09 reads it now.
- **Seeds from the analysis record (derived, not audited).**
  - $\mathrm{Con}(T)$ implies every $\Pi_1$ theorem of $T$. $T+\neg\mathrm{Con}(T)$ is
    $\Pi_1$-conservative over $T$.
  - For a $\Pi_1$ lower bound $\sigma$: $T\vdash\neg\mathrm{Con}(T)\to\neg\sigma$ iff
    $T\vdash\sigma\to\mathrm{Con}(T)$, and then $T\nvdash\sigma$.
  - Twisted presentation. Let $L$ be the satisfiable formulas $\varphi$ such that no
    $T$-proof of a contradiction is shorter than $\log\log|\varphi|$. Then $L$ is SAT,
    and "$L\notin\mathsf{P}$" implies $\mathrm{Con}(T)$ over a weak theory, so $T$
    does not prove it. The same twist can be put into the cost model, or into the
    definition of "prime" in Goldbach's statement. Provability belongs to the class of
    a sentence under equivalence provable in a weak theory, not to the extension.
  - Padding. In a model with a circuit of size $(n^*)^k$ for SAT at a non-standard
    length $n^*$, SAT has polynomial-size circuits at every length polynomially
    related to $n^*$.
- **Risk.** Abstract and slow.
