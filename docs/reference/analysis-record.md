# Is P vs NP decided by ZFC? A critical analysis of the natural-independence hypothesis

Nov 22, 2026 · @Dr P

## Bottom line

No strong, robust evidence shows that ZFC decides P vs NP, and none can exist short of a proof. What the analysis delivers instead is a sharp account of what independence would have to be.

1. **Independence comes in exactly two types.** A true Π2 sentence is unprovable either because its witness function outgrows every provably total function, or because a true Π1 bound on that function is unprovable. This is a theorem, due to Ben-David and Halevi and to Kurtz, O'Donnell and Royer.
2. **The first type means SAT is almost polynomial.** It is excluded by any almost-everywhere quasi-polynomial hardness of SAT. The October 2026 refutation of ETH leaves that belief intact, since the new bound is 2^(n^(1−o(1))).
3. **The second type is Gödel-shaped.** Every fixed-polynomial lower bound is then provable, even in Robinson arithmetic, but not uniformly. ZFC + "P = NP" would be consistent while proving a false Σ1 sentence.
4. **It can be confirmed only by a proof.** A system that proves an explicit lower bound unrefutable in ZFC also proves the bound. Independence that no natural system detects leaves no observable trace.
5. **The three informal justifications fail as stated.** The density claim is false for the plain length measure and uses the wrong reference class. The other two would equally predict independence for P ≠ EXP, which is a theorem.
6. **Their kernel survives, and it coincides with item 3.** Independence that survives adding all true Π1 sentences does not depend on how a machine is presented; plain independence can. The surviving hypothesis is therefore the representation-dependent, intensional one.
7. **Side question.** A solver certified in time t yields ZFC proofs of length poly(t) for every instance. Certification gaps of any size exist for presentations that mention ZFC's proof predicate. For SAT, the diagonal method stops at a near-linear bound.

My credence that P vs NP is independent of ZFC is about 3–5%, with 1–10% defensible. That number is driven by priors about mechanisms, not by data. As a hypothesis test the framing is degenerate: until a proof appears, both hypotheses predict the same observations.

## Formulation and the two types of independence

P ≠ NP is a Π2 sentence of arithmetic, so its independence from ZFC, if real, must come from the integers of a nonstandard model.

**Logical form.** P ≠ NP says: for every machine and every polynomial clock, some input is decided wrongly. P = NP is the Σ2 negation. The nonuniform statement NP ⊄ P/poly is also Π2, and it quantifies over finite circuits only.

**Absoluteness.** Arithmetical sentences have the same truth value in every model of ZFC with standard integers. Forcing and inner models therefore cannot change P vs NP, and ZF, ZFC and ZFC + CH prove the same such sentences. Ben-David's talk makes the forcing point explicitly ([slides](https://simons.berkeley.edu/sites/default/files/docs/17458/shaibendavidtfcsjointslides.pdf)).

**A universal polynomial-time solver.** Let M\_c run the first c programs for n^c steps each and accept only if one outputs a satisfying assignment. M\_c never accepts an unsatisfiable formula, and P = NP holds exactly when some M\_c misses nothing. Let f(c) be the least length at which M\_c misses a satisfiable formula.

```latex
\mathrm{P}\neq\mathrm{NP}\iff\forall c\;\exists x\;\bigl[x\in\mathrm{SAT}\wedge M_c\text{ rejects }x\bigr]\iff f\text{ is total}
```

**Dichotomy.** Let T be a consistent, computably axiomatized theory containing EFA, and let T₁ be T plus all true Π1 sentences. Let φ = ∀x∃y θ(x,y) be true, with least-witness function g.

```latex
T_1\vdash\varphi\iff g\le h\text{ for some }T\text{-provably total }h
```

Right to left: "h bounds g" is a true Π1 sentence, and it implies φ over T. Left to right: if T + ∀u ψ(u) proves φ, then T proves ∀x∃w\[¬ψ(w) ∨ θ(x,w)\]. The search for such w is provably total, and since ψ always holds it computes g.

So a true but unprovable φ falls into exactly one class.

|  | Fast-growth type | Π1 type |
| --- | --- | --- |
| Definition | T₁ does not prove φ | T₁ proves φ, T does not |
| Witness function | Exceeds every provably total bound infinitely often | Bounded by a provably total h, but "h bounds g" is unprovable |
| The theory T + ¬φ | Consistent and Σ1-sound | Consistent, yet proves a false Σ1 sentence |
| Models are built by | Initial segments, as for Paris–Harrington | Gödel's method, for consistency statements |
| Survives re-presentation by an equivalent machine | Yes | No |
| Natural examples over PA or ZFC | Paris–Harrington, Goodstein, Kruskal | Consistency statements, Friedman's Π1 sentences |

This is the content of Ben-David and Halevi (1992) and of Kurtz, O'Donnell and Royer (1987). Chow restated it on the FOM list in 2008 ([post](https://cs.nyu.edu/pipermail/fom/2008-October/013064.html)). Nothing in this section is new.

**Applied to P ≠ NP.** Fast-growth independence from ZFC means f exceeds every ZFC-provably total h infinitely often. For each such h of mild constructibility, SAT is then solved in time n^(h⁻¹(n)+O(1)) on infinitely many long intervals of input lengths. Conversely, suppose no n^(log n+O(1)) algorithm is correct for SAT on infinitely many lengths. Then f(c) ≤ 2^c eventually, and EFA proves P ≠ NP from one true Π1 sentence:

```latex
\pi:\quad\forall c\ge c_0\;\exists x\;\bigl[\,|x|\le 2^{c}\wedge x\in\mathrm{SAT}\wedge M_c\text{ rejects }x\,\bigr]
```

Under that hardness assumption, "P ≠ NP is independent of ZFC" is equivalent to "ZFC proves no true sentence of this shape, for any provably total bound in place of 2^c".

**What the Π1 type amounts to.** Three readings, each equivalent or immediate:

- *ω-incompleteness.* For each fixed c, "M\_c misses some satisfiable formula" is a true Σ1 sentence, hence provable in Robinson's Q. Every fixed-polynomial lower bound is a theorem; only the uniform statement fails.
- *Nonstandard exponent.* Some model of ZFC contains a nonstandard c\* for which M\_c\* solves SAT on all inputs up to length 2^c\*.
- *Σ1-unsoundness.* ZFC + "P = NP" is consistent, yet proves that a finite object of a decidable kind exists when none does. ZFC + ¬Con(ZFC) behaves the same way.

**The Π1 lemma.** If a system S containing IΣ1 proves Con(ZFC + π), then S proves π. Reason: ¬π is Σ1, so S proves ¬π → "ZFC proves ¬π". In particular, a proof that π is unrefutable relative to Con(ZFC) is a proof of π in ZFC + Con(ZFC). Aaronson's survey states the PA version: "we can't prove a Π1-sentence independent of PA without proving the sentence" ([survey](https://logic.amu.edu.pl/images/4/4b/Compcompcol.pdf)). The lemma does not extend to the Π2 sentence P ≠ NP itself.

&#91;embedded content: hypothesis space · 2 cases, 2 sub-cases\]

Standard hardness beliefs remove the fast-growth case. What remains is the Π1 type, and its right-hand box has no observable signature.

## Arguments that ZFC decides P vs NP

Nine arguments bear on decidability; three are theorems that narrow the hypothesis, and six are inductive and of moderate weight at best.

| # | Argument | What it shows | Strongest objection | Weight |
| --- | --- | --- | --- | --- |
| A1 | Absoluteness | Forcing and inner models cannot apply. Choice and CH are irrelevant. | It removes one mechanism and says nothing about provability. | Decisive against analogies with CH; none as positive evidence |
| A2 | Dichotomy plus hardness | Independence must be of the Π1 type unless SAT is almost polynomial. | The Π1 residue is untouched. Hardness beliefs just lost ETH. | Strong narrowing; theorem plus a mild assumption |
| A3 | Π1 lemma | An explicit bound cannot be shown independent without being proved in ZFC + Con(ZFC). | Independence that is true but undetectable stays possible. | Strong on what could ever be known; none on truth |
| A4 | Consistency-strength regularity | Natural unprovable Π1 sentences sit at consistency strengths of natural theories. No mechanism links a circuit bound to Con(ZFC). | The regularity may only reflect our methods. | Moderate |
| A5 | Track record of finitary mathematics | Friedman conjectures that finitary theorems in the Annals are provable in EFA. Much complexity theory formalizes in bounded arithmetic. | Survivorship: resolved problems are provable by definition, and undetectable independence never registers. | Weak to moderate |
| A6 | Over-generation test | Sentences with the same logical markers are theorems: P ≠ EXP, parity outside AC0, NEXP outside ACC0. | Those fall to diagonalization or to restricted models. | Moderate against the stated markers |
| A7 | Machine-free analogues | Permanent versus determinant, matrix rigidity and explicit Ramsey graphs are equally stuck, with no universal machine in sight. | Those could be independent too. | Moderate against the diagnosis |
| A8 | Barriers are technique-relative | Relativization, natural proofs and algebrization have each been bypassed. Natural-proof unprovability needs feasible witnessing, which PA and ZFC lack. | An absolute barrier could still exist. | Moderate |
| A9 | October 2026 | ETH, 3SUM, APSP and hyperclique hypotheses were announced refuted by explicit algorithms. Decades of stagnation were a search failure. | All on the upper-bound side; no general lower bound fell. Review is pending. | Moderate against "stagnation implies independence" |

The weights for A4, A6, A7 and A8 were revised after comments; see Round 2.

**A4 in detail.** Montalbán and Walsh open with the observation that natural theories are well-ordered by consistency strength. They prove that no recursive monotone operator on sentences lies strictly between the identity and the consistency operator ([paper](https://arxiv.org/abs/1708.07615v2)). A natural Π1 sentence that is unprovable yet carries no consistency strength would be a new phenomenon. The only attempt at a link that I found is Williamson's, for P = NP and large cardinals; it rests on a conjecture ([paper](https://arxiv.org/abs/1907.11707v2)).

**A5 in detail.** Friedman's conjecture is in his 1999 FOM post ([post](https://cs.nyu.edu/pipermail/fom/1999-April/003014.html)). Oliveira's survey reports the PCP theorem formalized in PV1, and parity and clique lower bounds in APC1 ([survey](https://arxiv.org/html/2504.04416v1)). A 2026 report finds current algebraic circuit lower bounds provable at the level of NC² reasoning ([report](https://eccc.weizmann.ac.il/report/2026/277/)).

**A9 in detail.** Follow-up papers describe several central hardness hypotheses refuted within weeks, each by an algebraic algorithm ([hyperclique paper](https://arxiv.org/pdf/2611.03880), [constant-depth paper](https://arxiv.org/pdf/2611.06231)). The event shows that a field-wide failure to resolve a question can end abruptly, without any logical obstruction. It also shows that a hardness conjecture can be unprovable for the plainest reason: it is false.

## The three informal justifications

None of the three justifications survives as stated, but the third contains a precise and correct kernel.

### 1. Provable truths are a vanishing fraction

The true part is about definability, not density. The theorems of ZFC form a computably enumerable set, while the true Π1 sentences do not.

As a density claim it fails for the plain measure. Sentences of the form (0=0 ∨ ψ) are provable and make up a positive fraction of the sentences of each length. Refutable and independent sentences have positive density by the same padding.

The published formal version is Calude and Jürgensen (2005). Its probability is taken over all strings of a given length, with a special complexity measure ([paper](https://ar5iv.labs.arxiv.org/html/math/0408144)). By my reading it conflicts with the padding argument: their positive-density sentences "H(x) > m" pad to provable sentences of unbounded complexity. I have flagged this for audit, not settled it.

The decisive objection is the reference class. P vs NP is a short, arithmetical sentence that people chose to study. The relevant quantity is the rate of independence among such sentences, which is what A4 and A5 address.

### 2. ZFC was not built for complexity; the enumeration theorem is a marker

The historical premise is true and the inference fails. For arithmetical sentences only deductive strength matters, and ZFC has far more of it than PA.

Intensional systems add none. Type theories that treat programs as first-class objects are interpretable in ZFC, with inaccessible cardinals for the stronger ones. So any proof about P vs NP in such a system transfers. (Background knowledge; the exact interpretations are on the audit list.)

The enumeration theorem cannot be a sufficient marker. The time hierarchy theorem is that theorem diagonalized, and it is provable. NP ⊄ P/poly quantifies over finite circuits instead of programs, but its evaluator is no more elementary than a clocked universal machine (corrected in Round 2). That statement is stronger than P ≠ NP and equally stuck.

The Post's-problem illustration cuts the other way. Natural computably enumerable sets are computable or complete; intermediate degrees need priority constructions. The proof-theoretic counterpart is A4: natural sentences are provable or sit at a consistency strength. Under the analogy a natural P ≠ NP is "computable or complete", that is, provable or equivalent to a consistency statement.

### 3. Pathological ineffectiveness; an extensional metalanguage

Cook's problem statement supports the premise. He writes that attempts at super-linear circuit lower bounds have "met with total failure", and that the failure goes well beyond P vs NP ([statement](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)). His cited diagnosis is different, though: natural proofs, which fail if strong pseudorandom generators exist. On that account hardness itself blocks the known methods, with no independence involved.

The phrase "extensional metalanguage" runs two things together. Extensionality in ZFC concerns sets. Programs are sets too, as codes, and different programs are different sets. Running time is an arithmetical predicate of codes, and ZFC proves and refutes such predicates routinely.

The correct kernel is this. "L is in P" is an existential over codes of a Π1 property, and ZFC verifies that property only on a computably enumerable set of codes. A true Σ2 statement can therefore lack any certifiable witness. That is the Π1 type in the branch where P = NP.

Kurtz, O'Donnell and Royer make the connection exact. For a true Π2 assertion about a machine, independence from T plus all true Π1 sentences is unchanged when the machine is replaced by an equivalent one ([notes](http://people.cs.uchicago.edu/~odonnell/Scholar/Technical_papers/Logical_Independence/4.tex)). Plain independence is not, as Hartmanis and Hopcroft's examples show. So Π1-saturation removes dependence on representation, and the intensional thesis lives entirely inside the Π1-type hypothesis.

What is missing is an example: a canonically presented statement whose independence is of this type and which is not a consistency statement in disguise. Stagnation also has a third explanation, now with an instance: the conjecture may be false.

## Near-polynomial SAT and the "weak lenses" rejoinder

The rejoinder is half right: the Ben-David–Halevi argument is silent about Π1-type independence, but that silence is not evidence for it.

**Status of the premise.** ETH was announced refuted on October 26, 2026, by OpenAI and on the same day by Anthropic, each with a Lean formalization. Review led by the hypothesis's proposers is under way, and peer review is pending ([Wikipedia](https://en.wikipedia.org/wiki/Exponential_time_hypothesis)). The algorithm counts satisfying assignments of k-CNF formulas in time poly · 2^(O(n log log n / √log n)). The replacement hypothesis in the literature rules out 2^(n^(1−ε)) algorithms ([Stearns–Hunt hypothesis paper](https://arxiv.org/pdf/2611.02650)). Current belief therefore sits far above n^(log n), and far above what the argument needs.

**The theorem.** Ben-David states it as an equivalence. PA₁ proves P ≠ NP exactly when some Wainer function F\_α with α < ε₀ dominates the rate at which P approximates SAT ([slides](https://simons.berkeley.edu/sites/default/files/docs/17458/shaibendavidtfcsjointslides.pdf)). Fast-growth independence thus needs SAT to be easy on arbitrarily long stretches of input lengths. By the dichotomy above, the same holds for ZFC with its own provably total functions.

**Why known methods land there.** Paris–Harrington-style proofs pass to an initial segment of a nonstandard model. True Π1 sentences pass down to initial segments. Every such proof therefore gives independence from the Π1-saturated theory automatically.

**Assessment.**

1. *Correct as a rebuttal.* The theorem leaves Π1-type independence untouched. Chow made the same point in 2008: an independence proof for a more-than-barely-true P ≠ NP must not generalize to PA₁, and Friedman's Π1 sentences are immune to the theorem ([first post](https://cs.nyu.edu/pipermail/fom/2008-October/013064.html), [second post](https://cs.nyu.edu/pipermail/fom/2008-October/013071.html)).
2. *Not a weak lens.* The Π1-saturated notion is an exact characterization, and it is invariant under re-presentation. It partitions the hypothesis; it does not blur it.
3. *Not evidence for independence.* "Our methods cannot reach the residue" is equally expected if P ≠ NP is provable and if it is Π1-type independent. The likelihood ratio between those two is 1, while the fast-growth share is removed. The net effect on the probability of independence is slightly negative.

**What the residue needs.** A model of ZFC in which a true Π1 sentence fails. Four constructions are known.

| Construction | Preserves | Reaches the Π1 type? |
| --- | --- | --- |
| Forcing, inner models | All arithmetic | No |
| Initial segments | True Π1 sentences | No; fast-growth type only |
| Gödel's method | No true Π1 sentence in particular | Yes, for sentences that imply consistency |
| Witnessing-based models of PV1 and S¹₂ | Varies with the theory | Yes at the feasible level; needs feasible witnessing |

The live technical question is whether the fourth row scales beyond bounded arithmetic.

**The same phenomenon one level down.** Oliveira's survey notes that witnessing arguments survive the addition of all true universal sentences. A pure witnessing proof that PV1 does not prove P = NP would therefore prove P ≠ NP outright, and proof complexity seems unavoidable ([survey](https://arxiv.org/html/2504.04416v1)). The unconditional statement is listed there as an open problem. The field reads that situation as a need for new lower-bound techniques, not as a sign of independence.

## The best case for natural independence

The strongest support is that Π1-type independence without consistency strength would be invisible; the remaining evidence is real but stops at feasible theories.

| # | Evidence | Reach |
| --- | --- | --- |
| S1 | Whole families of techniques provably cannot settle the question: relativizing, natural and algebrizing arguments. | Technique-level; each barrier has been bypassed by some result |
| S2 | Unconditional unprovability in weak theories. PV1 does not prove certain average-case lower bounds. Intuitionistic S¹₂ does not prove that SAT needs co-nondeterministic circuits of size n^k. | Bounded arithmetic only |
| S3 | Lower-bound proofs undermine themselves. A constructive proof of hardness breaks the pseudorandomness that hardness provides. | Formal in bounded arithmetic, under generator assumptions |
| S4 | Feasible incompleteness is a standing conjecture. Pudlák conjectures that a theory T has no polynomial-size proofs of the finite consistency of T + Con(T). | Proof length, not provability |
| S5 | Relativized versions are independent of any given theory, for suitable computable oracles. | Gödel sentences attached to an oracle |
| S6 | Unobservability. No instance of undetectable Π1-type independence could ever be exhibited, so the absence of examples proves little. | Unlimited, and untestable |
| S7 | Cook's "total failure" on general lower bounds, now with a contrast: in 2026 upper bounds moved and lower bounds did not. | Suggestive only |

Sources: S2 from Oliveira's survey and Chen, Li and Oliveira ([survey](https://arxiv.org/html/2504.04416v1), [paper](https://arxiv.org/pdf/2404.11841)); S4 from Pudlák and from Freund and Pakhomov ([Pudlák](https://arxiv.org/abs/1601.01487v2), [Freund–Pakhomov](https://arxiv.org/abs/1712.03251v2)); S5 from Aaronson's survey ([survey](https://logic.amu.edu.pl/images/4/4b/Compcompcol.pdf)).

**S1 to S3 share a limit.** Natural-proof arguments need generators that fool the theory's own witnessing functions. Those functions are polynomial-time for PV1 but ε₀-recursive for PA, and no generator fools all of those. The mechanism cannot be scaled to PA or ZFC as it stands.

**S2 runs in both directions.** Weak theories also fail to prove upper bounds. Atserias and Müller showed in April 2026 that S¹₂ is consistent with EXP ⊄ P/poly, starting from a Gödel-type separation due to Takeuti ([abstract](https://www.alphaxiv.org/abs/2604.25251)). Weak theories are simply weak; their silence does not point one way.

**S4 concerns proof length for finite instances.** The uniform statement has a short description, which is exactly what Chaitin-style arguments cannot touch. Pudlák's handbook chapter calls a proof-length lower bound for a natural statement in ZF a very distant goal ([chapter](https://users.math.cas.cz/~pudlak/length.pdf)).

**S6 is correct and unanswerable.** That is also its weakness. A hypothesis whose central case admits no confirmation lies outside what evidence can adjudicate.

## Side question: certified algorithms and the proof checker

Yes, lower bounds follow, because a certified running time converts into proof length; but for SAT the method stops at a near-linear bound, and anything stronger is a proof-complexity lower bound for ZFC.

**Setting.** Fix a theory T, a presentation S(x) of a decision problem, a machine M and a clock t.

```latex
(M,t)\text{ is }T\text{-certified for }S\iff T\vdash\forall x\,\bigl[\,M\text{ halts on }x\text{ within }t(|x|)\text{ steps}\ \wedge\ (M\text{ accepts }x\leftrightarrow S(x))\,\bigr]
```

I read your first candidate as a certified lower bound: every ZFC-certified SAT solver runs in time at least g(n). The facts below are derived here unless a source is given, and are on the audit list.

1. **The strict-subset observation is right, and the gap is Π1-incompleteness.** For an NP presentation, correctness of a clocked machine is a Π1 sentence. The certified machines are a computably enumerable subset of the correct ones.
2. **Transfer.** If (M,t) is T-certified, every true instance S(a) or ¬S(a) has a T-proof of length poly(t(|a|)): the run of M plus the fixed certificate. A certified polynomial SAT solver therefore gives polynomial-size T-proofs of unsatisfiability, hence NP = coNP.
3. **So certified lower bounds are proof-length lower bounds.** Any family of unsatisfiable formulas needing T-proofs of length L(n) forces t ≥ L(n)^Ω(1). For PV1 this is the known route through extended Frege, and the unconditional result is still open ([survey](https://arxiv.org/html/2504.04416v1)).
4. **Where the checker enters.** A proof of length ℓ is checked in time c(ℓ), near-linear for ZFC. Guessing and checking a proof is a nondeterministic algorithm of time c(ℓ). Its soundness is the reflection principle for T, so T + Con(T) certifies it and T does not.
5. **Arbitrary gaps exist, unconditionally.** Let S(x) say "ZFC has no proof of 0=1 of length at most 2^|x|". It holds for every x, so the problem is decidable in constant time. A certified (M,t) yields ZFC proofs of these finite consistency statements of length poly(t(n)). The Friedman–Pudlák lower bound m^ε then forces t(n) ≥ 2^(ε'n) ([Pudlák 1986](https://webarchiv.lib.cas.cz/wayback/20110903002939/http://www.math.cas.cz/%7Epudlak/fin-con.pdf)).
6. **So your second candidate is true for presentations.** That S is a problem in P, indeed a trivial one, with no ZFC-certified subexponential algorithm. Replacing 2^n by any constructible h gives a gap of that size. With S(x) := Con(ZFC), no algorithm is certified at all.
7. **The checker's own problem.** Take S(x) := "x is not a ZFC proof of 0=1". The true complexity is constant. Suppose the encoding is such that changing any one symbol can destroy proofhood. A certified decider that always leaves a symbol unread would then let ZFC prove its own consistency, so certified complexity is at least n. The checker shows it is at most c(n).
8. **For SAT the diagonal method gives almost nothing.** A solver certified in time t yields proofs of "no contradiction of length m" of length about t(m · polylog m). Against Pudlák's bounds this gives at best t(n) above roughly n / polylog n, which every algorithm satisfies anyway. It cannot give more, because those statements do have polynomial-size proofs in T ([Freund–Pakhomov](https://arxiv.org/abs/1712.03251v2)).
9. **Why the cap is structural.** Diagonal bounds on proof length mirror the hierarchy theorems. On exponentially succinct instances they give exponential bounds, which hold for all algorithms anyway. A real gain needs superpolynomial ZFC-proof lower bounds for some family of coNP statements, which Pudlák's chapter calls a very distant goal ([chapter](https://users.math.cas.cz/~pudlak/length.pdf)).
10. **Certified complexity has a canonical optimum.** Hutter's algorithm runs within a factor 5 of every provably correct program with a provable time bound ([paper](https://arxiv.org/abs/cs/0206022)). So the T-certified complexity of S is attained by one explicit algorithm. It can only decrease as T grows through sound theories, and it converges to the true complexity.
11. **The gap is exactly the Π1 residue.** Relative to T plus all true Π1 sentences, every correct clocked algorithm for an NP presentation is certified. Certified complexity is a property of presentations; its Π1-saturated version is a property of problems.
12. **Complexity of witnesses is not the obstacle.** Any proof of P ≠ NP yields polynomial-time refuters that produce counterexamples for a given algorithm ([Chen, Jin, Santhanam and Williams](https://theoretics.episciences.org/12881)). Fine-grained witnessing is the engine of every unprovability result in bounded arithmetic. It does not scale, because the witnessing functions of PA and ZFC are far from feasible.

**On the bridging statement.** A ZFC proof of P ≠ NP need not prove "if a polynomial algorithm exists, a certified one exists"; that follows vacuously once P ≠ NP is proved. What a proof must survive is every model of ZFC, including those with nonstandard machines and exponents. The bridging statement itself is the denial of Π1-type independence in the branch where P = NP.

**Lineage.** With bounded proof search in place of SAT, this is Gödel's 1956 question to von Neumann: how fast can one decide whether a formula has a proof of length n? He noted a linear lower bound and asked about linear or quadratic upper bounds. Your question is his, restricted to certified algorithms.

## What would count as evidence

Five observations would shift the balance; none separates independence from a proof too long to find.

| # | Observation | Moves credence toward | Status, November 2026 |
| --- | --- | --- | --- |
| E1 | Unconditional unprovability of lower bounds of the NP ⊄ P/poly kind climbs from PV1 to S¹₂, the T₂ hierarchy, EFA and PA | Independence | Frontier at PV1, S¹₂ and T¹₂; tied to feasible witnessing |
| E2 | A theorem deriving a consistency statement from an explicit lower bound, or from P = NP | Π1 type, settled by stronger axioms | Only Williamson's conjectural link for P = NP |
| E3 | Superpolynomial ZFC-proof lower bounds for a natural family of coNP statements | The feasible form of the hypothesis; certified-solver bounds | Nothing beyond the finite Gödel theorem |
| E4 | Differential resistance: scaled proof search keeps settling old problems and refuting hardness hypotheses, while no general lower bound falls | Independence, or proofs of infeasible length | Upper bounds moved in October 2026; no general lower bound has |
| E5 | A conditional completeness theorem: enough hardness makes P ≠ NP provable in some fixed theory | Provability | None known |

E4 is new and is the closest thing to an experiment. The search effort applied to open problems is rising fast, and the two hypotheses predict different survival curves for lower-bound statements. Intermediate targets sharpen it: superlinear circuit bounds, Frege lower bounds, threshold circuits, permanent versus determinant.

No observation distinguishes independence from a proof of infeasible length. From outside, the two look the same.

## Round 2: replies to comments

Your comments change four weights, expose one error of mine, and lead to a sharper statement of the hypothesis: P ≠ NP as an arithmetical analogue of CH.

### Revised weights

| Argument | Was | Now | Reason |
| --- | --- | --- | --- |
| A4 | Moderate | Weak against the Π2 sentence; moderate only against explicit Π1 bounds | The regularity orders natural theories by their Π1 theorems. ZFC + P ≠ NP may have exactly the Π1 theorems of ZFC, as ZFC + CH does. |
| A6 | Moderate against the markers | Refutes sufficiency of the markers; no weight against the hypothesis | For general lower bounds the record is failure, as Cook says. One common cause explains that under either hypothesis, so it counts once. |
| A7 | Moderate against the diagnosis | Conditional on the analogues staying open | If they are solved, stagnation was not logical. If they are independent, the cause is not the enumeration theorem. |
| A8 | Moderate | Withdrawn as an argument for decidability | It only limits the reach of S1 to S3. |

What remains for decidability is the accepted narrowing (A1 to A3), a weak induction (A5) and A9. That is not strong evidence, which is what the bottom line says. I also agree that provability of independence bears on what can be observed, not on whether the hypothesis is true.

### The hypothesis restated

- Under the Π1 type, P ≠ NP follows from a true Π1 sentence. Adding true Π1 sentences does not change a theory's provably total functions, an observation credited to Kreisel ([FOM note](https://cs.nyu.edu/pipermail/fom/2013-August/017517.html)). So ZFC + P ≠ NP has the provably total functions of ZFC, and ordinal analysis cannot see the hypothesis.
- Its only possible extra strength lies in Π1 theorems. The pure form of your hypothesis says there are none: P ≠ NP is Π1-conservative over ZFC. For reflexive theories Π1-conservativity is equivalent to interpretability, by the Orey–Hájek theorem ([overview](https://arxiv.org/pdf/2006.10539)). ZFC then interprets ZFC + P ≠ NP.
- If P = NP is Π1-conservative as well, P ≠ NP is an Orey sentence of ZFC, in the way CH is one for ZF. Orey sentences exist by self-referential constructions, as do the doubly conservative sentences of Guaspari and Solovay ([survey](https://arxiv.org/pdf/2009.04887)). I know of no natural arithmetical example over PA or ZFC.

This is the precise sense in which the hypothesis is unprecedented. It also shows why A4 does not bite: such a sentence does not disturb the consistency-strength ordering.

### Could ZFC + ¬Con(ZFC) prove P = NP?

Only if P ≠ NP has consistency strength, and the one proved link of this kind points the other way.

1. *Equivalence.* For a theory T, T + ¬Con(T) proves P = NP exactly when T + P ≠ NP proves Con(T). A yes answer makes P ≠ NP unprovable in T and gives it consistency strength, which is the link E2.
2. *The inconsistency proof is Π1-inert.* Kreisel showed that ¬Con(T) is Π1-conservative over T ([paper](https://arxiv.org/pdf/2412.08208)). "Machine e decides SAT within n^k + k steps" is Π1 for standard e and k. So T + ¬Con(T) certifies no standard algorithm that T does not already certify. A proof of P = NP from ¬Con(T) must build its machine or its exponent from the nonstandard proof of 0=1.
3. *No hierarchy theorem is violated.* The time hierarchy theorem is a theorem of T for every exponent, so it holds in every model, nonstandard exponents included. A model can satisfy P = NP only through a nonstandard exponent k. For standard n, n^k then exceeds every standard bound, which is no violation inside the model.
4. *What the nonstandard proof would have to do.* With exponent k, brute force covers inputs up to length about k log k. Beyond that, the machine must beat brute force on formulas far longer than the proof it was built from. Which formulas are satisfiable is a matter of bounded facts, and ¬Con(T) cannot alter those. An inconsistency yields short proofs of both answers and no reflection. I see no mechanism.
5. *The proved precedent runs the other way.* Atserias and Müller obtain the consistency of EXP ⊄ P/poly with S¹₂ from a separation of V¹₂ from S¹₂, and that separation is a Gödel-type consistency statement due to Takeuti ([abstract](https://arxiv.org/abs/2604.25251)). As I read the abstract, if S¹₂ proved the upper bound it would prove that consistency statement. There the collapse carries the logical strength, not the lower bound.
6. *Nonstandard numbers do compute, as advice.* Seen from outside, a machine with a nonstandard parameter decides, on standard inputs, any set coded in the model, computable or not. That is non-uniformity. Inside the model the parameter is a finite lookup table and changes no complexity class.

Under the pure form of the hypothesis the answer is no by definition. If the answer were yes, P ≠ NP would carry at least the strength of Con(ZFC).

### What "intensional" means here: a guarded presentation

There is a re-presentation of the universal solver for which "P ≠ NP" is a theorem of EFA, and it coincides with the standard one whenever the Π1 bound holds. This is derived here and is on the audit list.

Let N\_c behave like M\_c, except on inputs long enough to check by brute force, in linear time, whether M\_c accepts every satisfiable formula of length at most 2^c. If that check succeeds, N\_c rejects.

- N\_c runs in polynomial time and accepts only satisfiable formulas.
- EFA proves that every N\_c misses a satisfiable formula. Either M\_c already fails at some length up to 2^c, where N\_c agrees with it, or the check succeeds and N\_c rejects all long inputs.
- If the bound π holds, no check ever succeeds, and N\_c computes the same function as M\_c for every c ≥ c₀.

So if π is true, (M\_c) and (N\_c) are the same sequence of functions. "No N\_c decides SAT" is provable in EFA. "No M\_c decides SAT" is P ≠ NP. The whole content of the Π1-type hypothesis is that ZFC cannot prove the guard never fires.

This is representation dependence in the sense of Kurtz, O'Donnell and Royer, made concrete. It also fixes what a change of presentation can achieve. A presentation that is provably equivalent to the standard one inherits its provability status. Only a presentation whose equivalence is itself an unprovable Π1 fact can differ.

### Density modulo provable equivalence

No version of the density claim both holds and discriminates between theories.

**Reading 1: equivalence and provability over the same theory T.** All theorems form one class. Among the classes with a representative of length at most n, exactly one is provable, so the density is zero trivially. The same holds for every consistent theory, T + P ≠ NP included. By a theorem of Pour-El and Kripke the Lindenbaum algebras of all such theories are recursively isomorphic ([remark 4.3 here](https://arxiv.org/pdf/2207.08174)). Nothing defined on the quotient can separate PA from ZFC plus large cardinals.

**Reading 2: equivalence over a base B, provability in a stronger T.** This is the reverse-mathematics reading. The T-provable classes form a non-principal filter F inside the ultrafilter U of true classes. Two facts, derived here:

- *Translation.* For a true sentence G that T does not prove, the map a ↦ (a ↔ G) is injective, sends F into U \\ F, and lengthens representatives by a constant. Sentences G that are pairwise inequivalent over T give disjoint images. So unprovable truths are at least as numerous as provable ones, up to a length shift.
- *Padding returns.* Take τ provable in T but not in B, such as Con(PA). Every class of τ ∨ ψ lies in F, and these classes correspond one to one with the classes of the theory B + ¬τ. Base-equivalence removes padding by 0=0, not padding by a theorem the base cannot prove.

Whether F vanishes in U therefore depends on comparing the class-counting functions of B and of B + ¬τ. Those are non-computable and sensitive to syntax. I can prove neither vanishing nor positivity, and I see no reason to expect vanishing.

Either way the statement concerns sentences of unbounded length. P vs NP is a question about sentences of low description length, where the relevant datum is how early independence appears among short sentences. That is the reference-class point again.

### Circuits and the T-predicate: a correction

You are right, and one sentence in my critique of justification 2 was wrong. Kleene's T-predicate is primitive recursive, and so is evaluation of a clocked machine. The circuit formulation is no freer of a universal evaluator than the clocked one. I have replaced that sentence.

P/poly places no computability condition on the map from n to C\_n. It contains undecidable unary languages, and uniformity is an extra condition. NP ⊄ P/poly is still Π2, because the family is quantified one length at a time.

ICC has the same split. Mazza and Terui characterize P/poly by a non-uniform affine λ-calculus ([paper](https://link.springer.com/10.1007/978-3-662-47666-6_28)). Its promotion rule may take a non-recursive function as a premise, which is how advice enters ([later account](https://arxiv.org/pdf/2308.07789)). Mazza compares affine versus full λ-calculus to circuits versus Turing machines ([abstract](https://researchportal.ip-paris.fr/en/publications/non-uniform-polytime-computation-in-the-infinitary-affine-lambda-/)).

What the non-uniform formulation changes is the witness. A collapse is witnessed by an exponent alone, and certifying it means proving a Π1 sentence about that exponent. The Π1-type analysis is unchanged.

On the refined justification 2: I accept the reading that complexity is intensional and that ZFC may lack the right axioms. Under the Π1 type the missing axioms are true Π1 sentences. Such axioms can be refuted by a finite object and never verified, and October 2026 shows that adopted hardness axioms do get refuted.

### ICC systems in which a SAT algorithm is a term of a given type

Yes: several light-logic systems are sound and complete for polynomial time, with cheap type checking. They do not remove the Π1 residue, because each is provably equivalent to clocked machines.

| System | Calculus and normalization | A SAT decider is | Typing | Source |
| --- | --- | --- | --- | --- |
| DLAL | Plain λ-terms under β-reduction; polynomial bound for every strategy | A term of the type of predicates on words, one type per depth | From a System F typing: polynomial time. Propositional fragment: decidable | [Baillot–Terui](https://arxiv.org/abs/cs/0402059), [Atassi–Baillot–Terui](https://lmcs.episciences.org/1234) |
| λLA, for ILAL | Untyped stratified λ-terms; polynomial-time strong normalization at fixed depth | The same, with types only classifying data | Stratification is a syntactic condition | [Terui](https://link.springer.com/article/10.1007/s00153-007-0042-6) |
| STA | Plain λ-terms; polynomially many β-steps | The soft-logic analogue | Propositional: polynomial time. Full system: type checking and inference undecidable (corrected in Round 3) | [Gaboardi–Ronchi](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi07csl.pdf), [type inference](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi08types.pdf) |
| STA with choice | λ-calculus with a nondeterministic choice operator | Characterizes NP, so P vs NP compares two type systems | Not checked | [Gaboardi–Marion–Ronchi](https://cs-people.bu.edu/gaboardi/publication/GaboardiMarionRonchi08lsfa.pdf) |
| LAST | Naive set theory over ILAL; proofs become λLA terms | A proof that a specified function is total; provably total equals polynomial-time | Proof checking | [Terui](https://api.philpapers.org/rec/TERLAS) |
| IS¹₂ and IPV^ω | Feasible functionals of finite type; realizability | A proof of ∀φ (Sat φ ∨ ¬Sat φ) | Proof checking | [Buss](https://www.math.ucsd.edu/~sbuss/ResearchWeb/intuitionisticBA), [Cook–Urquhart](https://dc2.philarchive.org/rec/COOFIO) |
| dℓPCF | PCF with linear dependent types | A term whose type states behavior and cost | Relative to an oracle for index terms | [Dal Lago–Gaboardi](https://lmcs.episciences.org/974) |

In DLAL the type is W ⊸ §ᵈ B, with W the Church words and B the booleans; the depth d plays the role of the exponent. The exact types are from my memory of the paper and are on the audit list.

**Canonical normalizing calculus.** For the light affine family it is Terui's λLA: untyped, with polynomial-time strong normalization. DLAL terms run by ordinary β-reduction. LAL-typed terms also run on sharing graphs by Lamping's abstract algorithm, without the oracle and with a polynomial bound ([Baillot–Coppola–Dal Lago](https://arxiv.org/pdf/0704.2448)). DLAL typings erase to System F typings.

**What this buys, and what it does not.**

1. *Typing replaces the clock.* P = NP becomes: some term is typable and decides SAT on every word. Typability is decidable and cheap; correctness is the Π1 clause. The sentence is still Σ2.
2. *Nothing changes for provability.* The translations between clocked machines and typed terms are explicit, and their correctness looks elementary. If so, the two formulations are provably equivalent in weak arithmetic, and they are independent together or not at all. (Derived; the formalization in EFA is on the audit list.)
3. *The nonstandard exponent becomes nonstandard depth.*
4. *Intensional incompleteness is forced.* The polynomial-time machines form a Σ2-complete set, by Hájek's theorem as cited on FOM ([thread](https://cs.nyu.edu/pipermail/fom/2011-December/016119.html)). No decidable discipline captures them all. dℓPCF gets relative completeness only by moving the difficulty into an oracle.
5. *Types that carry the specification turn certified P = NP into inhabitation.* In IS¹₂ every definable function is polynomial-time, so a proof of ∀φ (Sat φ ∨ ¬Sat φ) yields a polynomial-time decider. Inhabitation is Σ1. The gap between "true" and "inhabited" is the Π1 residue again.
6. *The enumeration theorem is tamed, not eliminated.* Normalization is the universal function. It is polynomial at each depth and not uniformly, which is the hierarchy theorem in this dress.
7. *Feasibly constructive systems already show the phenomenon you expect.* IS¹₂ cannot prove that extended Frege is not polynomially bounded (Cook–Urquhart). It also cannot prove certain fixed-polynomial lower bounds for SAT ([Chen–Li–Oliveira](https://arxiv.org/pdf/2404.11841)). Both rest on witnessing.

**Where an objection to the Π1 type could come from.** ICC turns "all polynomial-time algorithms" into an inductively generated set. An invariant proved by induction on derivations would hold for nonstandard terms too, since induction holds in every model. That is a proof method, not a shortcut. The nearest existing instance is in a restricted model: Pellissier and Seiller use graphings, a semantics that also models linear logic, to recover and extend Mulmuley's lower bound for algebraic PRAMs ([paper](https://arxiv.org/abs/1811.06787v1)).

## Round 3: uniformity, certification and the bridging principle

The per-exponent scenario is coherent and not implied by the hypothesis; in its uniform form it puts P ≠ NP inside ZFC + Con(ZFC). Clocks and ICC close the resource gap completely, and no system closes the correctness gap. "Solvable implies certifiable" is a bridging principle with no theorem behind it, and under the null hypothesis ZFC cannot prove it wherever it would help.

### For each k provable, for all k not

The answer depends on what is held fixed. Fixing the solver index gives the scenario for free; fixing only the exponent gives a new hypothesis.

| Held fixed | Instance | Form | Each instance | Under the Π1-type hypothesis |
| --- | --- | --- | --- | --- |
| c, bounding program index and exponent together | M\_c misses a satisfiable formula | Σ1 | True, hence provable in Robinson's Q | Automatic: every instance provable, the universal statement not |
| Exponent k, all programs | φ\_k: SAT ∉ DTIME(n^k) | Π2 | Not automatic; none is proved today for random-access machines | Open. This is your scenario |
| Exponent k, almost every length | Every SAT algorithm runs in time ω(n^k) | Π3 | Stronger than φ\_k | A different question: for all k it says SAT is hard at almost every length |

```latex
\varphi_k \;:\equiv\; \forall e\,\forall a\,\exists x\,\bigl[\,e \text{ clocked at } a(|x|+1)^k \text{ errs on } x\,\bigr], \qquad \mathrm{P}\neq\mathrm{NP} \iff \forall k\,\varphi_k
```

**Stratified independence** is the hypothesis that ZFC proves φ\_k for every standard k and does not prove ∀k φ\_k. It is consistent with the Π1-type hypothesis and not implied by it. The alternative is a **threshold**: ZFC proves φ\_k exactly for k below some k₀.

**Models.** Under stratified independence every model of ZFC + P = NP gives SAT an exact nonstandard degree: in DTIME(n^(k\*+1)) and not in DTIME(n^k\*), with k\* nonstandard. Under a threshold some model puts SAT in DTIME(n^k₀) for a standard k₀, by a nonstandard program or constant. Such a program is a lookup table for all standard instances.

**The missing step.** Under stratified independence ZFC proves each instance of φ\_k → φ\_(k+1) and not the universal statement. That statement says SAT has no exact polynomial degree.

**Uniform proofs give the mildest independence.** Suppose ZFC also proves that it proves every φ\_k. Then ZFC plus the 1-consistency of ZFC proves P ≠ NP. For the bounded forms π\_k, Con(ZFC) suffices. Here h is the provably total bound that the Π1-type hypothesis supplies.

```latex
\pi_k \;:\equiv\; \forall e\,\forall a\,\exists x\,\bigl[\,|x|\le h(e,a,k)\;\wedge\; e \text{ clocked at } a(|x|+1)^k \text{ errs on } x\,\bigr]
```

```latex
\mathrm{ZFC}\vdash\forall k\,\mathrm{Prov}_{\mathrm{ZFC}}(\ulcorner\pi_{\dot k}\urcorner)\;\Longrightarrow\;\mathrm{ZFC}+\mathrm{Con}(\mathrm{ZFC})\vdash\forall k\,\pi_k\;\Longrightarrow\;\mathrm{ZFC}+\mathrm{Con}(\mathrm{ZFC})\vdash\mathrm{P}\neq\mathrm{NP}
```

If π\_k failed, ZFC would prove ¬π\_k by Σ1-completeness and π\_k by hypothesis, against Con(ZFC).

**Precedents.** Known natural independence has this shape. PA proves the Paris–Harrington principle in each fixed dimension and not in all; ZFC proves the consistency of each finite fragment of itself and not Con(ZFC). Complexity theory has per-exponent theorems too, with the hard language varying: Kannan's theorem for Σ2P and circuits of size n^k, and [Krajíček–Oliveira](https://arxiv.org/abs/1605.00263v3) for PV.

**Limit of the precedent.** Paris–Harrington instances get harder because their witness functions climb the fast-growing hierarchy. Under the Π1-type hypothesis one provably total function bounds every witness. The non-uniformity would have to be Gödelian, as it is for finite fragments.

**Verdict.** No evidence separates the alternatives. A threshold at an intermediate exponent would depend on the machine model. The robust options are stratified independence and a threshold at the bottom, where ZFC proves no superlinear bound for SAT.

### The clocked-machines result

P has a decidable presentation by machines that carry their own time bound. The resource half of "polynomial-time algorithm" therefore never needs a proof.

1. A clocked machine is a pair (M, k): run M on x for |x|^k + k steps, then stop and reject. Every pair is an index, so the index set is decidable.
2. Soundness is syntactic. Each pair runs in time O(n^k), and a weak theory proves this for all pairs at once.
3. Completeness is extensional. If M halts within n^k + k steps on every input, then (M, k) computes what M computes. Every polynomial-time function has a clocked index.
4. Completeness is not intensional. The machines that run in polynomial time form a Σ2-complete set (Hájek, cited in Round 2). No decidable or r.e. set of programs contains them all.
5. Logical form. "P = NP" is Σ2 because its quantifier ranges over clocked machines: some pair agrees with SAT on every input.
6. Provability. For every sound theory T, the machines that T proves polynomial-time accept exactly the languages in P. Provability thins out the programs and loses no problem.
7. ICC is the same theorem with a typing discipline in place of the clock. DLAL-typable terms are a proper subset of the polynomial-time λ-terms and still represent every polynomial-time function.

Provable complexity properties in general are the subject of [Hartmanis's 1978 monograph](https://blackwells.co.uk/bookshop/product/Feasible-Computations-and-Provable-Complexity-Properties-by-Juris-Hartmanis/9780898710274), which ends on the possible independence of P vs NP.

### Two gaps, and which one typability addresses

Typability in DLAL or STA certifies running time and says nothing about SAT. The gap you describe is real for raw terms, and it is the harmless one.

Take three sets of programs.

- A: programs that decide SAT in polynomial time.
- B: programs of a resource-certified class that decide SAT.
- C: members of B whose correctness a fixed system 𝒮 proves.

"A nonempty implies B nonempty" is extensional completeness, a theorem for clocks, DLAL and STA. "B nonempty implies C nonempty" is the bridging principle below. Undecidable typability touches neither, because the quantifier can range over typing derivations, which form a decidable set.

**Decidable, normalizing classes of programs that are complete for P.**

| System | Index | Membership check | Completeness for P | Source |
| --- | --- | --- | --- | --- |
| Clocked Turing machines | Pair (M, k) | Trivial | By construction | Folklore |
| Safe recursion | Term of a function algebra with no explicit bounds | Syntax | Theorem | [Bellantoni–Cook](https://www.cs.utoronto.ca/~sacook/homepage/ptime.pdf) |
| λLA | Untyped stratified term | Syntax | Through ILAL | Terui, Round 2 |
| DLAL or STA, Church style | Typing derivation | Proof checking | Theorem | Round 2 table |
| MLSTA | λ-term with ML-style polymorphism | Type checking, inference and typability decidable; no complexity bound stated | Stated, by simulating deterministic Turing machines | [Chrząszcz–Schubert 2012](https://core.ac.uk/download/62917338.pdf) |

**Raw terms: is there a typing at the decider type?**

| System | Problem | Status | Source |
| --- | --- | --- | --- |
| STA, full | Type checking and type inference | Undecidable; semi-decidable by enumerating derivations | [Chrząszcz–Schubert 2016](https://doi.org/10.1016/j.ic.2015.12.011) |
| STA, propositional | Type inference | Polynomial time; completeness for P is stated only for the full system | [Gaboardi–Ronchi 2008](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi08types.pdf) |
| DLAL, from a System F typing | Decoration to a DLAL typing | Polynomial time | [Atassi–Baillot–Terui](https://lmcs.episciences.org/1234) |
| DLAL, raw term, second order | Type checking | No published result found; expected undecidable, as for STA and [System F](https://www.lfcs.inf.ed.ac.uk/events/lics/1994/Wells-Typabilityandtypech.html) | None |

For STA your question has no time bound, because the general problem is undecidable. I did not check that the proof survives fixing the target type to the type of deciders. Round 2 said "conjectured undecidable"; the conjecture is from 2008 and the proof from 2011.

**The correctness gap is Π1 per program and cannot be closed uniformly.**

- For a clocked or typed program t, "t decides SAT" is Π1.
- If P = NP, the correct clocked solvers form a Π1-complete set. Guard a correct solver with a check of a Π1 sentence up to length log|x|, and flip the answer when the check fails. The guarded machine is correct iff the sentence is true.
- So no sound r.e. system certifies every correct solver. This is your fudge-delay observation in sharp form.
- If P ≠ NP, each program's failure is a Σ1 fact, provable in Q. Certifying individual programs is then never the obstacle. What ZFC can lack is uniformity over all programs.

### The Agda tuple

With two repairs the tuple type states P = NP faithfully. A closed inhabitant exists exactly when the type theory proves P = NP.

- Run time is not a function of f : W → B. Extensionally equal functions differ in cost, so RunTime needs a code or an effect. Coq has the deep embedding: the [mechanized Cook–Levin theorem](https://drops.dagstuhl.de/opus/volltexte/2021/13915/) counts β-steps of a call-by-value λ-calculus, a model [polynomially equivalent to Turing machines](https://arxiv.org/pdf/1902.07515). In Agda, [calf](https://arxiv.org/abs/2107.04663v2) treats cost as an effect.
- As written, fSAT fails on unsatisfiable formulas. Let f return an assignment, and let fSAT say: if any assignment satisfies w, then f(w) does.

With the clock inside the evaluator, fP disappears.

```agda
record SAT∈P : Set where
  field
    c    : Code      -- a program of a fixed universal model
    k    : ℕ
    fSAT : ∀ w a → eval w a ≡ true
                 → eval w (runFor (k * (1 + size w) ^ k) c w) ≡ true
```

Here runFor n c w runs c on w for n steps and returns its output, or a default assignment. The tuple is a code, a number and one proof of a Π1 statement.

Four facts about it:

1. Inhabitation is Σ1. By canonicity a closed inhabitant yields a numeral and a concrete code. For a type theory, "a certified solver exists" and "the theory proves P = NP" are the same statement.
2. The code can be taken canonical. A certified tuple exists iff the system proves ψ(c) for some c, where ψ(c) says that M\_c misses no satisfiable formula. M\_c simulates any certified program, and the system proves the simulation. Delayed or obfuscated variants play no role.
3. Constructivity costs nothing here. PA certifies a solver iff HA proves P = NP, because PA is Π2-conservative over HA and HA has the numerical existence property. The same argument relates ZFC and IZF, using [Friedman's theorem](https://research.mietek.io/mi.Friedman1978.html) on provably recursive functions. Agda differs from ZFC in strength only.
4. A classical existence proof need not certify. ZFC could prove ∃c ψ(c) and no instance. Minor-closed graph classes show the pattern ([Fellows–Langston](https://doi.org/10.1145/44483.44491)): each has a polynomial-time test, and for knotless embedding the obstruction set is unknown, with [3,028 obstructions listed](https://arxiv.org/abs/2607.01414) by July 2026.

### "Solvable implies certifiable": the bridging principle

No theorem supports it. Under the null hypothesis ZFC cannot prove it for any system it can analyze.

```latex
\mathrm{BP}(\mathcal S):\qquad \mathrm{P}=\mathrm{NP}\;\longrightarrow\;\exists c\;\;\mathcal S\vdash\psi(c)
```

If P ≠ NP, BP(𝒮) is vacuously true. If P = NP, it says that 𝒮 proves some true Π1 sentence ψ(c). The sentences weaken as c grows, and BP fails only if 𝒮 proves none of them.

| Consideration | Bears on BP | Weight |
| --- | --- | --- |
| Every explicit polynomial-time algorithm in the literature is certified in ordinary mathematics | For | Weak. The sample is the algorithms that came with proofs |
| Correctness on infinitely many instances needs a reason, and the known unprovable Π1 truths are consistency-like | For | Weak. A fast solver could be proof search in a strong theory, correct for a consistency-like reason |
| BP(𝒮) gets easier as 𝒮 grows and is trivial for 𝒮 plus all true Π1 sentences | Neutral | It relocates the question to the Π1 part |
| BP fails for intensional presentations of trivial sets (side question, certification gaps) | Against any general argument | Decisive. A proof of BP must use SAT specifically |
| Correct solvers form a Π1-complete set when nonempty | Against "every correct solver is certifiable" | Decisive for "every", silent on "some" |
| A certified solver gives polynomial-size 𝒮-proofs of every unsatisfiability, including "T has no contradiction of length n" for every consistent T | States the price | BP(ZFC) says: if P = NP, ZFC feasibly proves the finite consistency of every consistent theory |
| Membership in P is sometimes known only non-constructively, as for graph minors | Against the first row | Moderate. No specific problem is known to lack a certified algorithm |

**Under the null hypothesis BP is the unprovable part.** Suppose P ≠ NP is true and ZFC does not prove it. Let 𝒮 be a system for which ZFC proves "𝒮 certifies no solver". Then ZFC does not prove BP(𝒮), although BP(𝒮) is true. Otherwise ZFC would prove P ≠ NP.

For 𝒮 = ZFC, "ZFC certifies no solver" implies Con(ZFC), so ZFC cannot prove that either. Every proof of P ≠ NP factors as non-certification plus bridging, for every sound 𝒮. The null hypothesis says one factor is always out of ZFC's reach.

### If "no certified solver in Agda" were proved

What follows depends on where the proof lives.

| Reading | What it is | What remains |
| --- | --- | --- |
| Internal: an Agda term of type ¬ SAT∈P | P ≠ NP itself. The quantifier ranges over all codes, typable or not | Nothing |
| External: no closed inhabitant exists | "Agda does not prove P = NP", a Π1 unprovability theorem. It implies Con(Agda), so it needs a stronger metatheory | BP(Agda), or the next rung |

On the external reading:

1. The frontier is far below Agda. Unprovability of P = NP in PV is open (Open Problem 5.3 in Oliveira's survey). The known unprovability results are per exponent.
2. The ladder PV, S¹₂, PA, Agda, ZFC with large cardinals has no top. P ≠ NP is equivalent to "no sound theory certifies a solver", and no rung gives it.
3. Under the null hypothesis the ladder is what ZFC can prove. Each rung can be a ZFC theorem; the statement for all sound theories at once is P ≠ NP.
4. A proof of non-certification can still pay. If it shows that 𝒮-certified solvers lie in a semantic class of algorithms, it is a lower bound against that class. Extending it to all algorithms is a simulation problem, which is BP again.

### Does a canonical representation preclude Π1-type independence?

No. A representation with a ZFC-provable adequacy theorem changes nothing, and one without it is not provably about P vs NP.

1. Adequate representations transfer independence. For clocks, safe recursion, DLAL and STA, soundness and extensional completeness are ordinary theorems. ZFC therefore proves that P ≠ NP over typed terms is equivalent to P ≠ NP over clocked machines.
2. The standard formulation hides no fudge. Representation-dependence in the sense of Kurtz, O'Donnell and Royer needs two presentations that are equal but not provably equal. M\_c is canonical, and SAT is given by a bounded quantifier.
3. In the P ≠ NP branch certifiability is not what is missing. Each program's failure is Σ1 and provable. The Π1-type hypothesis is a failure of uniformity over programs, and no choice of program syntax restores uniformity.
4. In the P = NP branch "solvable implies certifiable" is BP, the denial of the hypothesis there. No representation delivers it by construction: certified solvers form an r.e. set, correct solvers a Π1-complete one, and nothing forces the first to be nonempty when the second is.
5. What survives is the induction principle. An ICC system makes the polynomial-time programs an inductively generated set. A proof of P ≠ NP can go by induction on generation, with an invariant that every program keeps and SAT breaks. That is a proof method; it does not transfer the Π1-saturated bound.

### Effect on the assessment

- Credence for independence from ZFC stays at 5 to 8 percent.
- The hypothesis now splits three ways: stratified with uniform proofs, stratified without them, and threshold.
- In the first case P vs NP is decided by ZFC + Con(ZFC). The target statement is worth widening to "decided by ZFC plus a natural reflection principle".
- Under any Π1-type scenario P ≠ NP follows from ZFC plus one true Π1 sentence. [Turing's completeness theorem](https://plato.stanford.edu/entries/proof-theory/appendix-b.html) proves any such sentence at stage ω+1 of a consistency progression, along a contrived notation. The open question is how far the natural progression must go.
- The representation idea is reclassified: a proof method, not evidence against independence.

## Round 4: the two bridges, and what the autumn 2026 proofs change

Uniform stratified independence gives one direction only: Con(ZFC) would suffice for P ≠ NP and would not be equivalent to it. BP(ZFC) is almost certainly true and is not the lever. The lever is its mirror image on the lower-bound side, which is the null hypothesis restated. The new machine-checked proofs recalibrate "long failure" and turn the hypothesis into a dated forecast.

### One direction, not an equivalence

Uniform stratified independence makes Con(ZFC) sufficient for P ≠ NP over ZFC. It gives nothing in the other direction.

- The converse, ZFC + P ≠ NP ⊢ Con(ZFC), is the same statement as ZFC + ¬Con(ZFC) ⊢ P = NP. Round 2 found no mechanism for it, and it contradicts the Π1-conservative form of the hypothesis.
- The one-way version has a mechanism: reflection over a family of proofs that ZFC can verify. An equivalence would need SAT-hardness to yield a model of set theory.
- The hypothesis now has three branches: stratified with uniform proofs, stratified without them, and threshold.
- A by-product: if ZFC + Con(ZFC) ⊢ P ≠ NP, then ZFC ⊢ BP(ZFC). Inside ZFC, P = NP would give ¬Con(ZFC), and an inconsistent ZFC proves every ψ(c).

### Three readings of BP(ZFC)

BP(ZFC) is a conditional with antecedent P = NP, so it is true whenever P ≠ NP. Leaning against it means leaning toward "P = NP with no certified algorithm", which contradicts the null.

| Reading | Statement | Status |
| --- | --- | --- |
| Truth | If P = NP, then ZFC certifies some M\_c | True whenever P ≠ NP. Under the null it holds vacuously |
| Content | Given P = NP, a certified solver exists | What the Round 3 table weighs. My estimate: 80 to 95 percent |
| Provability | ZFC ⊢ BP(ZFC) | Follows from ZFC ⊢ P ≠ NP, and already from ZFC + Con(ZFC) ⊢ P ≠ NP. Its failure is stronger than the null |

A ZFC proof of P ≠ NP does not pass through certification. It is a reductio from the hypothesis "M is correct and fast", for arbitrary M. Whether M's correctness is provable never enters, as in the time hierarchy theorem. Delayed and obfuscated solvers satisfy the hypothesis and fall with the rest.

So the expectation of a ZFC proof does imply BP(ZFC), but only trivially. Doubt about the content row is doubt about the P = NP branch. It carries no weight against a proof of P ≠ NP.

### The mirror bridge

The bridge the null hypothesis denies sits on the lower-bound side, and it has the same logical shape as BP.

```latex
\mathrm{LB}(\mathrm{ZFC}):\qquad \mathrm{P}\neq\mathrm{NP}\;\longrightarrow\;\exists h\;\bigl[\,\mathrm{ZFC}\vdash h\text{ total}\;\wedge\;\mathrm{ZFC}\vdash\pi_h\,\bigr]
```

Here π\_h says that every M\_c misses a satisfiable formula of length at most h(c). LB(ZFC) is equivalent to "if P ≠ NP, then ZFC proves it". The null hypothesis is P ≠ NP together with the failure of LB(ZFC).

| Consideration | Upper-bound bridge BP | Lower-bound bridge LB |
| --- | --- | --- |
| Vacuous when | P ≠ NP | P = NP |
| What ZFC must prove | Some ψ(c): M\_c misses nothing | Some π\_h: every M\_c fails below h(c) |
| Shape of failure | A descending family of true Π1 sentences, none provable | The same |
| Record, with the same selection caveat | Published algorithms come certified; the October 2026 algorithms came with Lean proofs | Every long-open arithmetical problem that was resolved was resolved in ordinary mathematics; the Riemann hypothesis is the newest case |
| Fails for intensional presentations | Yes | Yes (Round 1, Kurtz–O'Donnell–Royer) |
| Index-set obstruction | Correct solvers are Π1-complete | True lower bounds are not r.e. |
| Price of the bridge holding | ZFC-proofs of unsatisfiability are polynomially bounded | A provably total hardness rate, which the Π1-type hypothesis already grants |

The table gives no reason to treat the bridges differently, except that the lower-bound bridge has no price. "Is LB(ZFC) true" is the original question, and its evidence is the list A1 to A9.

### "At the bottom" today

No superlinear lower bound for SAT is proved without a second resource constraint. Every hypothesis predicts this state, so it discriminates little.

| Model | Best proved bound for SAT or an explicit NP problem | Source |
| --- | --- | --- |
| Random-access machines, time only | None superlinear | [van Melkebeek's survey](https://eccc.weizmann.ac.il/report/2007/099/download) |
| Random-access machines with space n^o(1) | Time about n^1.80 | The same survey; [Williams's thesis](https://www.csd.cmu.edu/sites/default/files/phd-thesis/CMU-CS-07-147.pdf) |
| Boolean circuits | Linear | From memory |

1. For sparse problems the bottom is all-or-nothing. An n^(1+ε)-type bound for MCSP with a small size parameter already implies NP ⊄ P/poly ([hardness magnification](https://eccc.weizmann.ac.il/report/2019/118/download)). Under the null ZFC proves no such bound; under provability, proving one is as hard as the whole problem.
2. For SAT no magnification theorem is known. The stratified pattern stays possible there.
3. The automated search in Williams's thesis suggests the time–space method is exhausted near n^1.80.
4. The discriminating observable is the sequence of exponents proved for SAT on random-access machines. None ever: threshold at the bottom. One exponent at a time, by different proofs: stratified. All at once: the null is refuted.

### What the autumn 2026 proofs change

Two Millennium problems now have complete machine-checked solutions and a third has half of one. The Clay Institute has recognized none.

| Date | Result | Status | Source |
| --- | --- | --- | --- |
| 8 Sep 2026 | Finite-time singularity for 3D Navier–Stokes (OpenAI, about 10,000 agents) | Lean-checked; the match of the Lean statement to the problem is still being confirmed | [Quanta](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/) |
| 26 Oct 2026 | Exponential Time Hypothesis refuted (OpenAI; Anthropic) | Lean formalizations | Round 1 |
| 26 Oct to 10 Nov 2026 | Existence of pure Yang–Mills theory in four dimensions (OpenAI) | Lean-verified per the Gross committee, which does not claim to understand the proof; mass gap open; one critic disputes the existence standard | [CASRAI](https://casrai.org/news/ai-rivals-physics-mathematical-challenge-2026) |
| 20 to 21 Nov 2026 | Riemann hypothesis (Alpöge with Claude, about 17 million lines of Lean) | Certified by the Lean and Mathlib communities; the archive's GRH theorems for Dirichlet L-functions are not yet covered | [Independent tracker](https://riemannhypothesisclaude.org/has-the-riemann-hypothesis-been-solved); [AFP](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html), not opened |

1. Calibration. The Riemann hypothesis resisted for 167 years and was provable. A subexponential 3-SAT algorithm was missed for decades and exists. Long failure was a poor proxy for independence and for nonexistence. This weakens justification 3 as evidence and leaves the structural arguments alone.
2. A dated test. Let q be the chance that a ZFC-level proof of P ≠ NP is found within three years if one exists. Three years without one multiply the odds of the null by 1/(1 − q).

| q | Odds multiplier | A 6% null becomes | A 20% null becomes |
| --- | --- | --- | --- |
| 0.3 | 1.4 | 8.4% | 26% |
| 0.5 | 2 | 11% | 33% |
| 0.8 | 5 | 24% | 56% |
| 0.95 | 20 | 56% | 83% |

3. Reasons to keep q moderate. The Navier–Stokes result followed an existing human strategy. P vs NP has none on offer, and it has barrier theorems. October's complexity results were algorithms, not lower bounds.
4. Lean is not ZFC. Lean with Mathlib proves Con(ZFC); its strength is ZFC plus finitely many inaccessibles. A Lean proof of P ≠ NP refutes the null only after a universe audit. In the uniform stratified scenario Lean would prove P ≠ NP and ZFC would not.
5. Credence for independence from ZFC stays at 5 to 8 percent. The calibration point lowers it slightly. Roughly three months of large-scale machine effort on the Millennium problems without a P vs NP result raise it slightly.

## Status note: the public swarm at pequalnp.com, 23 Nov 2026

The swarm is in its first day and has produced nothing that bears on P vs NP. What it has checked is known mathematics, including preprint results from 2025 and 2026.

| Measure | Value | As of | Source |
| --- | --- | --- | --- |
| Clock | Hour 11 of day 1 | Site snapshot, time not shown | [Site](https://pequalnp.com/), through a search index |
| Agents working | 100, later 135 | Snapshot; 00:45 UTC 23 Nov | Site; [GeekNews](https://news.hada.io/topic?id=37682) |
| Lemmas checked | 340 of 392, later 345 of 483 | The same two times | The same |
| Checked lemmas aimed at P = NP | 0 | Snapshot | Site |
| Lemma files in the public repository | 370, plus 5 refutations, in about 117,000 lines of Lean | 02:27 UTC 23 Nov | [Repository](https://github.com/brilliant-hq/pequalnp-proofs), cloned and read |

| Program | Rungs | Frontier | Checked so far |
| --- | --- | --- | --- |
| Library of known results | 6 | None | Cook–Levin, Ladner, time hierarchy, Baker–Gill–Solovay, Razborov–Rudich, algebrization |
| Geometric complexity theory | 21 | L-gct-086: spaces on which perm(J + X) is constant have dimension O(n). May be false | Border determinantal complexity of perm\_m exceeds R·m² for every R; a smooth form of degree r in d variables needs size (r−1)(d−1)/11 |
| Circuit lower bounds via algorithms | 5 | L-clb-024, statement not seen | Parity outside AC0, MOD q outside AC0\[p\], threshold-circuit bounds; SAT needs more than 0.99n gates |
| Proof complexity | 20 | L-pcx-071, not seen | Lower bounds for Res(⊕), Res(lin) and cutting planes on pigeonhole formulas |
| Meta-complexity | 22 | L-meta-060, not seen | Partial MCSP in NP; limits of local reductions from parity to MCSP |
| P = NP algorithm search | 10 | L-alg-005, held | Three candidate premises refuted |

1. Nothing checked is beyond the published frontier. The geometric chain matches 2026 preprints, which already claim a [cubic bound](https://arxiv.org/pdf/2610.40484) from the same smooth-hypersurface inequality with constant 4e. The swarm's checked chain stops at superquadratic.
2. A cubic bound is far from the superpolynomial bound that separates permanent from determinant, and that separation is not P ≠ NP.
3. The formal setup matches Round 3. P and NP are predicates over codes of Mathlib's machine model, a deep embedding. The checker allows Lean's three standard axioms and nothing else.
4. The three barriers are formalized, and a barrier desk screens each approach. One formalized hypothesis was found vacuous and replaced (L-lib-093, L-lib-087).
5. The SAT circuit bounds are linear with constants near 1. This is the bottom case of Round 4.
6. The effort starts the dated test of Round 4. The observable to watch is the exponent ladder, not the lemma count.
7. Not verified: the repository was read, its checker was not run. The live pages need a browser, which was not connected, so the frontier statements of four programs were not seen.

## Status note: VP ≠ VNP claimed, 23 Nov 2026

The news report matches the repository and the Hexagon record in every checkable detail. The claimed theorem is the bottom rung of a ladder whose top is NP ⊄ P/poly: it settles nothing above itself. Its own proof says where it stops, at circuits that need only be right on inputs 0 and 1.

### Verification

| Claim in the report | Checked against | Result |
| --- | --- | --- |
| Paper and Lean proof posted on 23 Nov to anthropics/formal-math, folder vp-vnp | A clone of the [repository](https://github.com/anthropics/formal-math) | Commit at 20:04 UTC on 23 Nov, merged at 21:43 UTC |
| 70 pages; author line Claude, Anthropic | The PDF | 70 pages; author field "Claude (Anthropic)" |
| More than m^(c (log m)^(1/3)) gates for the Hamiltonian cycle polynomial over every field, and for the permanent outside characteristic 2; also for approximating circuits | README, Theorems 1.1 and 1.4, Statement.lean | As reported. The constant c is absolute; the threshold m₀ depends on the characteristic and is not effective |
| VP ≠ VNP, and VNP not in the closure of VP | Corollary 1.2, Theorem 1.4, Statement.lean | As reported, over every field |
| README: found by an internal research Claude model; written by AI models; no human mathematician has checked the proof | README | As reported, nearly word for word. It adds that this does not settle P vs NP |
| Hexagon 2611.00954v1, labelled a mix of human-written and AI-generated text | The [Hexagon record](https://hexagonmath.org/2611.00954v1) | As reported. Its provenance line says Anthropic researchers worked with Claude on the presentation; human understanding is marked as partial |
| A complete Lean 4 proof | The clone: 324 Lean files, about 73,000 lines; sorry only in Challenge.lean; no axiom declarations | Consistent with the README. I did not build it |
| The proof is correct | Nothing | Not verified. Per the paper, only AI readers judged whether the Lean statements say what is meant; my reading of Statement.lean found them faithful |

### What the theorem is

The theorem is an eventual lower bound with an unknown starting point. It is a Σ2 statement, not an explicit Π1 bound.

1. Form. There is c > 0, and for each characteristic an m₀, such that for all m ≥ m₀ every circuit has more than m^(c (log m)^(1/3)) gates. Circuits may use any constants and any depth.
2. The threshold is not effective. The proof splits into a flat case and a contracting case, shows that one of them holds over every field, and does not determine which. In the contracting case m₀ depends on an integer for which the proof gives no value.
3. The cases give different bounds: 2^(c (log m)^(4/3)) in the flat case and 2^(c (log m)² / log log m) in the contracting case.
4. The proof is not constructive. Its complexity measures are spectral points in the sense of Strassen, which exist by Zorn's lemma; it also uses ultrafilters and compactness. For an arithmetical conclusion these are removable in principle.
5. The Lean development uses Lean's three standard axioms. One consequence is not formalized: the permanent is not approximated by determinants of size m^(c (log m)^(1/3)). Over ℂ this is the Mulmuley–Sohoni conjecture.

### Import for P vs NP

None as a theorem. Valiant's conjecture follows from the Boolean conjectures and is not known to imply any of them.

```latex
\mathrm{NP}\not\subseteq\mathrm{P/poly}\;\Longrightarrow\;\oplus\mathrm{P}\not\subseteq\mathrm{P/poly}\;\Longrightarrow\;\mathrm{VP}\neq\mathrm{VNP}\ \text{over}\ \mathbb{F}_2
```

```latex
\mathrm{NP}\not\subseteq\mathrm{P/poly}\;\Longrightarrow\;\#\mathrm{P}\not\subseteq\mathrm{P/poly}\;\Longrightarrow\;\mathrm{VP}\neq\mathrm{VNP}\ \text{over}\ \mathbb{C}
```

- The first arrows are Valiant–Vazirani and the inclusion of NP in P^#P. The second arrows are Bürgisser's. Over F\_2 the Boolean part of VNP is ⊕P/poly and that of VP lies in NC²/poly ([as cited here](https://arxiv.org/pdf/1007.3804)). Over ℂ the arrow needs a generalized Riemann hypothesis ([as cited here](https://arxiv.org/pdf/2606.25121)).
- No arrow is known to reverse. The paper says so itself.
- The claim therefore removes one way the Boolean conjectures could have failed and confirms a prediction they made. NP ⊄ P/poly, and with it P ≠ NP, stay open.

### Where the proof stops for Boolean circuits

The gap is not the field, since F\_2 is covered. The gap is that a Boolean circuit only has to be right on inputs 0 and 1, so it may compute a different polynomial.

1. A Boolean circuit for the Hamiltonian cycle function is an arithmetic circuit over F\_2 that computes some g = HC + Σ (x\_i² − x\_i)·h\_i. The theorem says nothing about such g. In the paper's words it is "another polynomial and hence another tensor".
2. Two steps of the proof look inside the circuit, at the formal polynomial of each gate. One uses the part of that polynomial that is linear in each block of variables; the other uses its part of low degree. For g these parts need not be related to those of HC.
3. The steps that use the permanent are not the obstacle. They only substitute into the circuit, and for HC they send inputs 0 and 1 to inputs 0 and 1. Nothing is missing on the permanent's side.
4. Low degree is used essentially. The proof evaluates the low-degree part of a circuit far faster than gate by gate. A Boolean circuit has no degree bound, and no faster evaluation is known.
5. A second layer lies beyond the paper's account. Made Boolean, the theorem would bound the parity or the number of Hamiltonian cycles. That separates ⊕P or #P from P/poly, not NP, and the arrows above run the wrong way for more.
6. The proof itself counts. Its contracting case ends with a program whose value V satisfies V = 1 + V, which is impossible in a ring. Over the Boolean semiring V = 1 ∨ V has the solution V = 1.
7. For the permanent the point is sharper. Its existence version, perfect matching, is in P, so its hardness lies entirely in the counting.

### Can another approach avoid the gap

Not by staying algebraic. What is missing is a functional lower bound, and over F\_2 with unbounded degree that is a Boolean circuit lower bound by definition.

| Approach | What it replaces | Status |
| --- | --- | --- |
| Functional lower bounds: the circuit need only agree on {0,1}^n | The two inside-the-circuit steps | Known for depth 3 and restricted depth 4. For depth 4 and the permanent they would already bear on #P versus ACC0 ([Forbes–Kumar–Saptharishi](https://drops.dagstuhl.de/opus/volltexte/2016/5826/)) |
| An existential algebraic problem in place of a counting one: Hilbert's Nullstellensatz in the Blum–Shub–Smale model | The permanent | Also implied by Boolean separations and not conversely (from memory). A 2026 paper derives hardness of the permanent from it ([arXiv 2606.25121](https://arxiv.org/pdf/2606.25121)) |
| Geometric complexity theory's own function for P vs NP, a product of determinants | The permanent | Exponential degree, so the low-degree step fails; implied by NP ⊄ P/poly (from memory) |
| The shape of the contracting case: a small circuit would speed up every computation, then diagonalize | Nothing new. It resembles the time–space proofs for SAT | Those proofs stall near n^1.80 (Round 4), and a Boolean version would need existence in place of counting |
| Direct Boolean routes: circuit lower bounds for an NP function, NP ≠ coNP, uniform bounds from algorithms | Everything | Open; the natural-proofs barrier applies |

Every algebraic variant sits below the Boolean statement in the implication order. The algebraic setting is easier because it forbids exactly what Boolean circuits may do: use x² = x and unbounded degree.

### Import for the hypothesis

The nearest analog of P vs NP went from the bottom state to a superpolynomial bound in one step, inside ordinary mathematics. That weakens the calibration arguments for the null and leaves the structural ones in place.

1. The algebraic bottom state broke all at once. The best bound for general arithmetic circuits had been Ω(n log d) since 1983. Round 4 said the Boolean bottom state discriminates little; this is a realized case.
2. The proof is not effective. ZFC proves that a threshold m₀ exists and proves no instance. This is the lower-bound twin of Round 3's existence without certification.
3. The proof locates the difficulty where justification 3 points. It works on the formal polynomial, which a circuit must produce, and fails at the passage to functions on {0,1}^n. This supports "hard because extensional". It is not evidence of independence.
4. Correction to Round 4. I gave "the October results were algorithms, not lower bounds" as a reason to keep q moderate. This is a lower bound against general circuits, so that reason is weaker and q should rise.
5. The swarm's geometric program is overtaken. The claim implies its target, including the orbit-closure form.
6. Credence for independence of P vs NP from ZFC moves from 5 to 8 percent to about 4 to 7 percent. The move is small because a hypothesis that places independence in the extensional quotient predicted this outcome.
7. All of this is conditional on the proof surviving human review.

## Round 5: refresher and corrections, 24 Nov 2026

Answers to five questions of 24 Nov 2026. Three of the reconstructions put to us needed a correction. Each correction is marked. The section also records a second, independent VP ≠ VNP release.

### Invariance is exactly Π1-completeness

Question. Why does Π1-saturation give representation independence?

Setting. T is a sound r.e. theory containing EFA. T₁ is T plus all true Π1 sentences. A clocked index is a machine with an explicit elementary clock. Its output on x is val(e, x).

**Correction 1.** The relation proposed for extensional equality is compatibility.

```latex
e_1 \smile e_2 \;:\Longleftrightarrow\; \forall x\,\forall y_1\,\forall y_2\;\bigl(T(e_1,x,y_1)\wedge T(e_2,x,y_2)\rightarrow U(y_1)=U(y_2)\bigr)
```

It is Π1. It holds between the empty function and every function. It is not transitive. Equality of partial computable functions also needs equal domains, and that part is Π2. The equality relation is Π2-complete. T₁ misses true instances of it, because the theorems of T₁ form a Σ2 set.

On indices that T₁ proves total, compatibility and equality coincide. Clocked indices are such indices. Hence:

```latex
\varphi_{e_1}=\varphi_{e_2},\ \ e_1,e_2\ \text{clocked}\;\Longrightarrow\; T_1\vdash \forall x\ \mathrm{val}(e_1,x)=\mathrm{val}(e_2,x)
```

**Correction 2.** "Definable" should read "provable". Extensional equality is definable in every theory. What a theory may lack is the proof.

**Correction 3.** PTime(e) is not extensional. Two machines for one function can differ in running time. The extensional predicate speaks about the language:

```latex
\mathrm{InP}(e)\;:\Longleftrightarrow\;\exists d\ \bigl(d\ \text{polynomially clocked}\ \wedge\ \forall x\ \mathrm{val}(d,x)=\mathrm{val}(e,x)\bigr)
```

**Theorem.** For a theory T′ extending T the following are equivalent.

1. T′ proves every true Π1 sentence.
2. For all clocked e₁, e₂ computing the same function, and every formula S that T proves extensional on clocked indices, T′ proves S(e₁) ↔ S(e₂).

Proof. From 1 to 2: the equality of e₁ and e₂ is a true Π1 sentence, so T′ proves it, and T proves S extensional. From 2 to 1: let π = ∀z π₀(z) be true with π₀ bounded. Let e₁ reject every input. Let e₂ accept z exactly when π₀(z) fails. Both are clocked. Both decide the empty set. Let S(e) say that e rejects every input. T proves S(e₁). So T′ proves S(e₂), and T proves S(e₂) equivalent to π.

Consequences.

- No consistent r.e. theory is representation-invariant. Representation dependence over clocked presentations is Gödel incompleteness at the Π1 level and nothing more.
- In T₁ the sentence ψ(c) is decided for every c. Only the Π2 sentence ∀c ¬ψ(c) can stay open. By the dichotomy theorem it stays open only if the least-counterexample function outgrows every T-provably total function.
- Invariance stops at the clock. For indices whose totality T₁ does not prove, equality is Π2. Π2-saturation would restore invariance and would also settle P ≠ NP by fiat.

Status. The direction from 2 to 1 is our own argument. It replaces the unverified word "precisely" used for Kurtz, O'Donnell and Royer in an earlier round.

### Which emptiness statement is Π1

Question. ICC gives a provable bridge: if a polynomial-time SAT solver exists, a typed one exists. Does passing to the complement give a Π1 bound?

Answer. No. The typed terms form an r.e. set. The typed SAT solvers do not.

| Set | Membership | "The set is empty" | Link to P ≠ NP |
| --- | --- | --- | --- |
| Typed or clocked terms | decidable or r.e. | false | none |
| B: typed terms that solve SAT | Π1, since correctness ranges over all inputs | Π2 | equivalent, by the resource bridge, which PA proves |
| C: terms with an 𝒮-proof of ψ | Σ1 | Π1, this is ¬Cert | needs BP(𝒮), which ZFC does not prove under the null |
| Bounded form π\_h | not a set of solvers | Π1 | implies P ≠ NP outright; this is LB, not a bridge |

The typing discipline removes the resource quantifier. The correctness quantifier stays inside. So "no typed term solves SAT" reads ∀t ∃x and is Π2. That is the form P ≠ NP already had with clocked machines.

**Correction.** The bound certificate is a typing derivation. It is a finite object and its validity is decidable. The soundness of the type system is one arithmetical theorem. A ZFC proof would be needed for correctness of the solver, and ICC is silent on correctness.

What the bridge does give inside T₁. Every instance ¬ψ(t) is provable there. P ≠ NP then follows by one use of the ω-rule over typed terms. To internalize that step one needs either a bound h or a reflection principle. These are the two routes of Rounds 3 and 4.

### What a superpolynomial Π1 bound is

Position put to us: a superpolynomial Π1 bound will be found.

| Statement | Form | Gives P ≠ NP |
| --- | --- | --- |
| π\_h: every M\_c misses a satisfiable formula of length at most h(c) | Π1 for computable h | yes |
| LB(s, n₀): for every n ≥ n₀, no circuit of size s(n) decides SAT on length n | Π1 for computable s and a numeral n₀ | yes for superpolynomial s |
| λ(t, n₀): for every n ≥ n₀, Levin search runs longer than t(n) on some satisfiable formula of length n | Π1 | yes for superpolynomial t |
| ∃n₀ LB(s, n₀) | Σ2 | yes, but no instance need be provable |
| NP ⊄ P/poly | Π2 | yes |

**Weak reading.** ZFC proves P ≠ NP exactly when ZFC proves π\_h for some h that ZFC proves total. Take h to be the least-witness function of the given proof. On this reading the position says that ZFC proves P ≠ NP. It contradicts the null hypothesis.

**Strong reading.** The functions h and s and the number n₀ are explicit and elementary. This asks for more than a proof.

- A proof of the Π2 sentence always yields a computable h. Nothing makes h elementary.
- An eventual bound ∃n₀ LB(s, n₀) is Σ2. Classical theories have no numerical existence property for Σ2 theorems. A theory can prove an eventual bound and prove no instance of it.
- Each true instance is then a true Π1 sentence that the theory misses. This is a second possible seat of Π1-type incompleteness. It would survive a proof of P ≠ NP.

**Levin search.** One explicit algorithm is optimal for SAT search up to a constant factor. Every statement about its running time on a natural scale, upper or lower, with explicit constants, is Π1. T₁ decides all of them. An r.e. theory T splits the scale into three parts: lower bounds it proves, upper bounds it proves, and an undecided band between them. The null hypothesis says that the polynomial boundary lies inside the band of ZFC.

**This week's lower bounds.** All were posted without human review. We read statements, not proofs.

| Release | Claimed bound | Threshold |
| --- | --- | --- |
| Anthropic, 23 Nov: VP ≠ VNP over every field | more than m^(c (log m)^(1/3)) gates for HC, and for the permanent outside characteristic 2 | all large m; the paper says m₀ is not effective |
| OpenAI, 23 Nov: VP and VNP are different (result dated 6 Nov in its changelog) | exp(Ω((log n)^(5/4))) border bound for an explicit VNP family | large n |
| OpenAI, 24 Nov: Circuit lower bounds for Hamiltonian cycle and the permanent | exp(c (log N)² / (log log N)²) | c absolute; threshold depends only on the characteristic; effectivity not stated in the README |
| OpenAI, 24 Nov: Paths, trees and grids separate Valiant's hierarchy | VF ⊊ VBP ⊊ VP ⊊ VNP; n^(Ω((log n)^(1/12))) for a grid state sum | eventual |

Readings.

- All four are eventual bounds. As stated none is a Π1 sentence. OpenAI's Lean statement has the form: for every exponent C and characteristic q there is a threshold beyond which HC needs more than N^C gates.
- The bound is uniform in the exponent. Nothing like stratified independence shows up in the algebraic case.
- The two labs use different Lean statement files. That lowers the risk that VP and VNP are defined wrongly in both. The swarm's news page lists a note that Anthropic's release builds as stated. We built neither.
- The vocabulary overlaps: asymptotic spectrum, prices of tensors, Euclidean or CAT(0) geometry, then diagonalization. The discoveries look independent. The methods may not be.
- No new unconditional bound concerns a uniform Boolean model. OpenAI's lower bound for multiplication on Turing machines is conditional on a weak form of ETH. The bottom-case status of Round 4 is unchanged.

**Lean is not ZFC.** A Lean proof of a Π1 bound refutes the null only after a universe audit. In the uniform stratified branch ZFC + Con(ZFC) proves P ≠ NP, and Lean proves Con(ZFC) (from memory, Round 4).

### Theory strength and provable bounds

Question. Is the proof-theoretic or large cardinal hierarchy reflected in the Π1 bounds a theory proves? What is the upper bound? Are there droughts?

**Two axes of strength.**

| Axis | Measured by | Bearing on Π1 bounds |
| --- | --- | --- |
| Π2 strength | provably total functions, proof-theoretic ordinal | blind to Π1 content: T and T plus any true Π1 sentence have the same provably total functions and the same ordinal (Kreisel) |
| Π1 strength | consistency strength; ordinal of iterated consistency (Schmerl, Beklemishev) | the axis on which a Π1 bound is located; large cardinal axioms are ordered along it |

In principle the answer is yes. If T′ proves Con(T), then T′ proves every Π1 theorem of T and at least one more. So each large cardinal step adds Π1 theorems. In practice the Π1 theorems known to be gained are consistency statements and sentences built to be equivalent to them (Friedman).

**What a reflection in bounds would look like.** One consistency step turns a provably stratified family into a uniform theorem.

```latex
T\vdash \forall k\ \mathrm{Prov}_T(\ulcorner\pi_k\urcorner)\;\Longrightarrow\; T+\mathrm{Con}(T)\vdash \forall k\ \pi_k \qquad (\pi_k\in\Pi_1)
```

A ladder of bounds indexed by theories needs lower bounds that are stratified at every level. No known lower bound proof behaves like this. Two facts point the other way. This week's algebraic bounds are uniform in the exponent. In bounded arithmetic Chen, Li and Oliveira report an amplification effect: for some problems a weak n^(1+ε) bound is provable exactly when a strong n^c bound is. Provability is then all or nothing in the exponent.

**The upper bound.**

- The true complexity caps what any sound theory proves. Presented as "C(n) − 1" the true bound is provable in EFA and says nothing. The question has content only on a fixed natural scale.
- On a natural scale every true bound is a true Π1 sentence. T₁ proves all of them. Each one is provable in some sound r.e. theory. By Turing's completeness theorem each sits at stage ω + 1 of a consistency progression along a contrived notation. So no theory-independent barrier lies below the truth.
- For a fixed theory such as ZFC, a gap between provable and true bounds is possible. No known theorem forces one. No natural Π1-type precedent exists.
- Algorithms cap the scale from above. If the October refutation of ETH stands, no bound of the form 2^(εn) is true. OpenAI's multiplication paper of 24 Nov assumes only a weak ETH that excludes time 2^(O(v^(1−η))).

**Droughts.**

| Kind | Statement | Status |
| --- | --- | --- |
| Conservation | AC, CH, V = L and forcing extensions add no arithmetical theorem to ZF or ZFC. ACA₀ adds none to PA. WKL₀ adds no Π2 theorem to PRA | theorems |
| Wrong yardstick | Ordinal analysis cannot locate a Π1 bound. A rise in well-foundedness helps only through the consistency statements it brings | theorem (Kreisel) |
| Empirical | From EFA up to ZFC with large cardinals, no natural combinatorial Π1-type theorem is known to need the extra strength | observation; the main prior against the null |
| No closure | Every r.e. tower of axioms misses some true Π1 sentence | theorem (Gödel); it does not say which sentence |
| Bottom of the hierarchy | No drought. Over PV₁ some lower bounds are equivalent to weak pigeonhole principles. APC₁ proves some communication bounds and, under a cryptographic assumption, not others | theorems; the separations are conditional |

**Finite-domain analogue.** Pudlák's conjectures state a hierarchy without top for feasible provability: for each theory there are finite consistency statements of a stronger theory that it cannot prove by short proofs. They are formulated as the unprovability of particular Π1 sentences. They are at least as strong as P ≠ NP. They are the nearest existing formulation of the idea that the hierarchy of theories is reflected in feasible bounds.

### Swarm update, 24 Nov, and the term meta-complexity

Verdict on the site: still open. The address pequalnotp.com does not resolve; the project is at pequalnp.com. Its live pages need a browser, and none was connected. The numbers below come from search-index snapshots of the site, from press reports and from the public repository.

| Snapshot | Checked of stated | Agents | Sessions | Source |
| --- | --- | --- | --- | --- |
| 23 Nov, hour 19 of day 1 | 428 of 811 | 120 | 5,017 | press |
| 23 Nov, morning | 540 checked; 230 in programs aimed at P ≠ NP, 0 at P = NP |  |  | press, citing the site |
| 23 Nov, 22:13 UTC | 1,129 of 2,027 | 317 | 8,145 | press |
| day 2 | 1,575 checked; 43 claims refuted | 341 | 9,194 | about page |
| day 3, hour 5 | 1,744 of 4,097; 253 aimed at P ≠ NP, 0 at P = NP | 407 | 9,799 | front page |
| later | 2,246 of 5,903; 618 refuted; over 1,200 steps from over 350 outside contributors |  |  | feed page |

| Repository | 23 Nov, 02:27 UTC | 24 Nov, commit 2412d8a |
| --- | --- | --- |
| Lean lines | about 117,000 | 3,103,456 |
| Files from outside contributors | not recorded | 2,328 |
| Meta-complexity lemma files, in-house | 58 | 122 |
| GCT lemma files, in-house | 99 | 100 |
| Library, proof complexity, circuit lower bounds | 113, 72, 28 | 113, 72, 28 |

Findings.

- The growth is one program. Of the outside files, 1,611 are Meta-complexity proofs with 2.79 million lines. The median file has 487 lines and the largest 10,658. GCT has 43 outside files, proof complexity 9, library 6, circuit lower bounds 1. About 660 further files carry an R\_ prefix and were not opened.
- The content is finite. The statements are exact gate counts for the edge function of a small fixed graph, the OR over edges uv of x\_u AND x\_v, and similar claims about small set systems. Inputs number 6 to 13. A typical statement says that every fan-in-two circuit with at most 13 gates errs on some input.
- The repository's own note calls these bounds linear and says they do not bear on superlinear lower bounds. Their purpose is a reduction to the last-gate problem: given a circuit at most one gate above minimum, decide whether it is minimum.
- The counters overstate. The desk posts a statement and its negation as two lemmas. When one is checked the other is counted as refuted. The count of checked lemmas in programs aimed at P ≠ NP moved from 230 to 253 while the total moved from 540 to 1,744.
- GCT shows no visible change since the VP ≠ VNP releases. The site's news page lists an update saying that the outside VP versus VNP release builds as stated. Only the headline was readable.

**The term.** Meta-complexity is the complexity of problems that are themselves about complexity: MCSP, time-bounded Kolmogorov complexity. The swarm's program is meta-complexity in this sense. Our subject has a different name: the metamathematics of complexity theory (the title of Oliveira's survey), that is, which theories prove which bounds. An older name is independence results in computer science (Hartmanis and Hopcroft).

The two fields touch in one place. A natural proof is an efficient algorithm for an MCSP-type problem, and Razborov (1995) turns that into unprovability of lower bounds in bounded arithmetic. For ZFC no such link is known, because ZFC proofs carry no feasible witnessing.

## Round 6: Kreisel, the reference class, the probe, and droughts, 25 Nov 2026

Replies to the user's notes of 25 Nov 2026. One earlier claim of ours is withdrawn in this round. The user's weak reading of Round 5 is confirmed as the intended one.

### Natural types and clocks

Proposal put to us. A natural type is a family of sets of terms T\_X ⊆ Λ(X), closed under reduction and renaming, and enumerable uniformly in X. A standard type is one that is also separable.

| Property | Clocked machines | ICC typed terms | Natural types |
| --- | --- | --- | --- |
| Index set is r.e. | yes, decidable | yes | yes, by definition |
| Presents exactly P, extensionally | yes | yes | depends on the type |
| Closed under reduction | no | yes | yes, by definition |
| Compositional | no | yes | through the type structure |
| A term can tell elements apart | no | on data types | yes for standard types |

Reading. The arithmetical form of a statement depends only on the first two rows. Clocks already supply those. So "no solver in the type" stays Π2. The other rows are invisible to the arithmetical hierarchy. They are what a proof would use.

**Projectivity (sketch).** Take predicates up to β-equality, terms as morphisms, and surjections as epis. For an enumerable predicate P the following are then equivalent.

1. P is projective.
2. The enumeration map from the numerals onto P has a section.
3. P is uniformly separable: some term reads off an index from each element.

From 1 to 2, lift the identity along the enumeration. Items 2 and 3 say the same thing. From 3 to 1, read off the index, then search for a preimage along the given surjection. The search is effective because β-equality is r.e., and Kleene's enumerator turns the code found back into a term. This is the λ-calculus form of a known fact: among assemblies the regular projectives are the partitioned ones.

### The bound n^α(n) in exact form

The user's revised position: ZFC will prove that every SAT solver takes time of the order n^α(n), with α the inverse Ackermann function, or better.

Let T\_U(m) be the worst-case time of Levin search on satisfiable formulas of length m. Let E(n) be its record exponent up to length n.

```latex
E(n)\;=\;\max\{\,c\;:\;\exists m\le n\ \ T_U(m)>m^{c}+c\,\}
```

```latex
\mathrm{P}\neq\mathrm{NP}\iff E\ \text{is unbounded},\qquad\quad \pi_h\iff \forall n\ \ E(n)\ge h^{-1}(n)
```

| Form | Statement | Class |
| --- | --- | --- |
| infinitely often | E is unbounded | Π2; this is P ≠ NP |
| record | E(n) ≥ α(n) for all n; this is π\_h with h the Ackermann function | Π1 |
| almost everywhere | T\_U(n) > n^α(n) for all n ≥ n₀ | Π1 for a numeral n₀; Σ2 with ∃n₀ |

Points.

- P ≠ NP gives no rate. The gap between "E is unbounded" and "E ≥ α" is exactly the fast-growth scenario.
- If the record form is true, then T₁ proves P ≠ NP for every sound T that proves the Ackermann function total. The truth of the bound alone confines any independence from such T to the Π1 type.
- A ZFC proof of P ≠ NP yields π\_h for its own least-witness function. ZFC proves that function total. It need not lie below Ackermann. So the revised position predicts slightly more than a proof of P ≠ NP.
- A Π1 bound is only as good as the totality of h. Over T, π\_h gives P ≠ NP only if T proves h total. Ackermann is far inside what ZFC proves total.
- Dated test, as stated by the user: if no proof appears within three years, the prior moves back toward the null. The multiplier of Round 4 applies.

### Kreisel's argument

Statement. Let T contain EFA. Let Γ be a set of true Π1 sentences. Suppose T + Γ proves ∀x ∃y θ(x, y) with θ bounded. Then some function g that T proves total bounds the witnesses: ∀x ∃y ≤ g(x) θ(x, y) is true.

Proof.

1. By compactness, one true sentence π = ∀z π₀(z) with π₀ bounded suffices.
2. By the deduction theorem, T proves π → ∀x ∃y θ(x, y).
3. By classical logic this is a Π2 theorem of T, displayed below.
4. So the function g(x) = the least such w is T-provably total.
5. π is true. The first disjunct never holds. So the second component of g(x) is a witness for θ.

```latex
T\vdash\ \forall x\,\exists w\ \bigl(\neg\pi_0((w)_0)\ \vee\ \theta(x,(w)_1)\bigr)
```

What the proof uses. The search "find a counterexample to π or a witness for θ" terminates provably in T. A false alarm cannot occur because π is true. For a Π2 axiom ∀u ∃v ρ the same step leaves a Σ2 matrix. No bounded search results. That is why Π2 axioms do add provably total functions.

Consequences.

- T + Γ and T have the same provably total functions. They can differ in which indices they prove total.
- The proof-theoretic ordinal does not move. Ordinal analysis is blind to Π1 content.
- Statements of fast-growth type stay unprovable in T₁: Paris–Harrington and Goodstein over PA, for instance.
- The dichotomy: T₁ proves ∀c ∃x θ exactly when the least-witness function is bounded by a T-provably total function.

### The Π1 axis

| Question | Answer |
| --- | --- |
| What orders theories on this axis | T′ is above T when T′ proves every Π1 theorem of T. It suffices that T′ proves Con(T), since over a weak base Con(T) is Π1-reflection for T |
| What the steps are | Consistency statements and their iterates. For Π1 sentences, natural theories are equivalent to iterated consistency over a weak base (Schmerl, Beklemishev) |
| Why no natural steps lie between | Empirical law: natural theories are well-ordered by consistency strength. A partial explanation is a theorem of Montalbán and Walsh: no recursive monotone operator on sentences sends every consistent φ strictly between φ and φ ∧ Con(φ) |
| Known exception | Slow consistency (S. Friedman, Rathjen, Weiermann) lies strictly between PA and PA + Con(PA). It is built from a fast-growing function |
| Relation to the Π2 axis | Π1 strength can rise while Π2 strength stays fixed (Kreisel). In natural hierarchies the two rise together |
| Where a Π1 bound for SAT would sit | Unknown. See the three cases below |

### The reference-class objection

The user's objection. P vs NP is not a natural combinatorial statement of the classical kind. It quantifies over intensional objects, and no structure links the cases of that quantifier. The evidence that natural Π1-type statements never need strength comes from statements of another kind. A fairer prior would ask how often ZFC proves a true Π2 sentence taken at random.

**1. The concession.** The objection is fair. The reference class splits along the user's own fault line.

| Statements about all programs or circuits | Resolved cases | Outcome |
| --- | --- | --- |
| Diagonal and simulation results: hierarchy theorems, Rice, oracle constructions | many | provable in weak theories |
| Lower bounds in restricted models: AC⁰, monotone circuits, resolution, communication | many | provable in weak theories |
| General-model lower bounds, syntactic: arithmetic circuits, where the object computed is a polynomial | one, this week, unreviewed | proved in Lean |
| General-model lower bounds, functional: Boolean circuits, where one function has many representations | none | no data |

The empirical drought says little about the fourth row. We withdraw the phrase "the main prior against the null" for it.

**2. Random sentences do not calibrate the prior.**

- Sentences. Calude and Jürgensen show that the probability that a true sentence of length n is provable tends to zero.
- Machines. Hamkins and Miasnikov show that the halting problem is decidable on a set of machines of asymptotic probability one. Their proof depends on the machine model.
- These asymptotic results point in opposite directions. The answer depends on the encoding. Neither speaks at the size of P ≠ NP.
- Chaitin's heuristic says a theory cannot prove sentences much more complex than itself. P ≠ NP and ZFC have comparable description length. The heuristic is silent.

**3. The empirical scale for small intensional objects is the Busy Beaver frontier.**

| Machine size, two symbols | Status of the halting question |
| --- | --- |
| up to 5 states | all decided |
| 6 states | open cases of Collatz type |
| 643 states | some machine's non-halting is unprovable in ZFC (out of date: the record is 192 states, see Round 7) |
| a machine that halts iff a given Π1 bound fails | size unknown; our guess was a few thousand states (revised to a few hundred in Round 7) |

Reading. Size does not protect P ≠ NP. A machine equivalent to a Π1 bound for SAT seemed larger than machines already known to be independent. Round 7 withdraws this point until the count exists. It is also a cheap probe: build the machine and count its states.

### What the null commits to

Let φ be a true Π1 bound for SAT that ZFC does not prove. Exactly one of three cases holds.

| Case | Condition | Meaning | Precedent |
| --- | --- | --- | --- |
| E | ZFC + φ proves Con(ZFC) | hardness of SAT proves the consistency of set theory | only sentences built for the purpose (H. Friedman) |
| B | ZFC + Con(ZFC) proves φ, and ZFC + φ does not prove Con(ZFC) | a step strictly inside the first consistency gap; the uniform stratified branch of Round 3 lands here | only slow consistency, built from fast-growing functions |
| I | neither | a Π1 degree incomparable with Con(ZFC) | none among natural theories |

So the Π1-type null says that P ≠ NP generates a new natural Π1 degree. This is the exact content of "a different kind of statement". It is a cost for whoever trusts the linear order of natural theories. It is the predicted discovery for whoever does not. The disagreement is now located here and no longer in the empirical row.

### Growing the intensional probe

The user's methodological thesis. The aim is less a critique of ZFC than of method. We need languages that discriminate complexity classes better, and a definition of the collection of SAT solvers whose structure can be studied analytically.

Where intensionality sits.

- By the theorem of Round 5, T₁ is indifferent to representation. So the intensional difficulty belongs to r.e. theories, that is, to finding proofs. The methodological thesis and the provability hypothesis are separable.
- In a typed calculus the SAT solvers form a fibre. Let the semantics send typed terms of type F ⊸ B to functions. The solvers are the terms over the point SAT. P ≠ NP says that SAT lies outside the image.

```latex
\mathrm{Sol}=\{\,t:\ \vdash t:F\multimap B,\ \ [\![t]\!]=\mathrm{SAT}\,\},\qquad\quad \mathrm{P}\neq\mathrm{NP}\iff \mathrm{SAT}\notin \mathrm{im}\,[\![\cdot]\!]
```

- To study the image analytically is to find a property I with two halves. First, every typed term has I. This half goes by induction on typing derivations. It is the fundamental lemma of a logical relation. Second, SAT lacks I. This half is mathematics about one function.
- So the inductive type the user asks for exists. It is the type of derivations. What is missing is the predicate.

Design constraints on the predicate. These are the known barriers, restated.

| Barrier | Constraint on I |
| --- | --- |
| Relativization | I must fail to extend to the calculus with arbitrary oracle constants |
| Natural proofs | as a property of truth tables, I cannot be both dense and decidable in time polynomial in 2^n, if strong pseudorandom generators exist |
| Algebrization | I must not survive low-degree extensions of oracles |

Existing probes of this kind.

| Probe | Object attached to a program | Result so far |
| --- | --- | --- |
| Asymptotic spectrum (Strassen; this week's VP ≠ VNP releases) | monotone functionals on tensors; in Anthropic's proof they exist by Zorn's lemma | general arithmetic circuits, if the proofs stand |
| Geometric complexity theory | orbit closures and representation-theoretic obstructions | determinantal bounds; no separation |
| Graphings and entropy (Seiller, Pellissier) | dynamical systems that interpret programs; topological entropy | recovers and slightly extends algebraic and PRAM bounds |
| Semantics of light logics (obsessional cliques, discreet games, quantitative realizability) | denotations in models that characterize polynomial time | characterizations; no lower bound |

Two observations.

- In Anthropic's proof the invariants exist only non-constructively. That is one way for a probe to escape the constructivity half of the natural proofs constraint. It is also why the threshold is not effective.
- The Boolean gap of the VP ≠ VNP proofs is the intensional gap in exact form. An arithmetic circuit determines its polynomial. A Boolean function has many polynomial representations. The quantifier over representations is what the algebraic probe does not cross.

### The Agda certificate on the Π1 axis

- The certificate is a Π1 statement. Whether a system proves it depends on the Π1 strength of the system and on nothing else. For Π1 sentences, constructive and classical provability agree.
- Ordering on this axis: predicative Agda below ZFC below Lean.
- So an Agda certificate is harder to obtain than a ZFC one. "No Agda-certified solver" is a weaker conclusion than "no ZFC-certified solver". A drought for ZFC is at least as wide for Agda.

### The certification drought

Question. Could the true running time of Levin search be n^(log n) while ZFC certifies only algorithms of time 2^n / n^k?

Setting.

- Levin search checks its output. Its answers are correct by construction. What a theory can certify is a time bound. Each such statement is Π1.
- Let C(T) be the best time bound that T certifies:

```latex
C(T)\;=\;\text{the least } t \text{ on the scale with}\ \ T\vdash\ \forall x\,\bigl(\mathrm{sat}(x)\rightarrow \mathrm{time}_U(x)\le t(|x|)\bigr)
```

- C(T) does not increase as T grows. C(T₁) is the true speed of Levin search. Hutter's search over proofs runs within a factor 5 of the best T-certified algorithm, so C(T) is realized by one explicit algorithm.
- The drought is the statement that C(ZFC) is far above C(T₁). It is the mirror image of the null, on the upper side of the scale.

Answer. Yes, it is logically possible. No known theorem excludes it.

| Consideration | Bearing |
| --- | --- |
| Contrived witness. Let L be the set of x such that T has a proof of contradiction no longer than x. L is empty. T + Con(T) certifies the constant-time decider. T certifies no decider that T can prove always rejects | droughts exist for contrived problems |
| Proof length. If T certifies a t-time solver, each unsatisfiable formula of length n has a T-proof of that fact of length polynomial in t(n). In the drought ZFC is far from an optimal proof system for unsatisfiability | the price of the drought |
| Known mechanism. A derandomized algorithm is correct exactly when a certain lower bound holds. If that bound is true and unprovable, the algorithm is correct and uncertified | links this drought to the null |
| Accident. A program that solves SAT fast for no reason needs infinitely many coincidences. Collatz-type programs differ: a probabilistic heuristic supports them | against a drought for SAT |
| Selection. Textbook algorithms all have proofs in weak theories. But we accept only algorithms that we can prove | weakens the empirical case for certifiability |

Estimate. Given a quasi-polynomial algorithm for SAT, the chance that ZFC certifies none stays at 5 to 20 percent, as in Round 4. The unconditional chance is small because the premise is unlikely.

The degree question returns. The correctness statement of the fast solver is a true Π1 sentence. Its place relative to Con(ZFC) falls under the same three cases E, B and I.

### Swarm update, 25 Nov

The site still calls the problem open. No browser was used. The numbers come from search-index snapshots of the site and from the public repository.

| Snapshot | Checked of stated | Agents | Other | Source |
| --- | --- | --- | --- | --- |
| day 3 | 1,791 of 4,575 | over 400 | 216 refuted | press |
| 25 Nov, earlier | 3,579 checked | 235 | 1,107 refuted; 12,096 sessions | about page |
| day 4, hour 8 | 6,447 of 15,440; 488 in the last hour | 389 | 296 aimed at P ≠ NP, 0 at P = NP | front page |

| Repository | 24 Nov, commit 2412d8a | 25 Nov, commit 57c0cd3 |
| --- | --- | --- |
| Lean lines | 3.10 million | 14.55 million |
| Files from outside contributors | 2,328 | 8,091 |
| of which Meta-complexity lemma proofs | 1,611 | 6,269 |
| Highest pull request number seen | 11,099 | 21,877 |
| In-house lemma files: library, GCT, proof complexity, Meta-complexity, circuit lower bounds | 113, 100, 72, 122, 28 | 113, 100, 72, 123, 28 |

Findings.

- The checked count roughly tripled in a day. The growth is again Meta-complexity work by outside contributors. A contributor page counts 575 people who have proved a step.
- The content is now six-input functions. Two statement shapes dominate. One says that for a given function any AND/OR/NOT circuit of size s yields a monotone circuit of size at most s. The other gives exact values, such as size exactly 13. There are also bounds for whole lists of graphs on 8 vertices.
- Strategy note of day 4. The fleet reviewed ten outside papers attributed to automated systems. None is machine-checked. One reported error was confirmed and several gaps were found. None bears on circuits with NOT gates.
- A first write-up exists: Note 1 on the exact circuit size of the edge function, with 8 of 8 claims checked.
- Assessment. This is a verified catalogue of small exact circuit sizes. The count aimed at P ≠ NP moved from 253 to 296. No program reports a superlinear bound. GCT, proof complexity and circuit lower bounds are unchanged in the repository.

### The MCSP measure

Definition. The input is the truth table of a function f on n bits, a string of length N = 2^n, and a number s. The question is whether f has a circuit with at most s gates. The measure is the circuit size of a string read as a truth table. It is a computable cousin of Kolmogorov complexity.

| Property | Statement |
| --- | --- |
| Range of the measure | every function has a circuit of size about 2^n / n, and almost all functions need about that much (Shannon, Lupanov). The swarm's first lemma proves the bound 5·2^n |
| Membership | in NP: guess the circuit and check it on all N inputs |
| Completeness | open. Levin delayed his NP-completeness paper hoping to settle it |
| Why NP-hardness is hard to prove | under standard reductions it would give EXP ⊄ P/poly (Kabanets, Cai). Under any polynomial many-one reduction it would give EXP ≠ ZPP (Murray, Williams) |
| Evidence of hardness | if MCSP is in P there are no one-way functions (Razborov, Rudich; Kabanets, Cai). MCSP is hard for SZK |
| NP-hard variants | DNF (Masek), OR-AND-MOD circuits, constant-depth formulas, partial functions, circuits with a random oracle. Plain MCSP is NP-hard under cryptographic assumptions and quasi-polynomial reductions |
| Natural proofs | a natural property is an efficient test that accepts many truth tables of high measure and none of low measure. So an efficient MCSP algorithm yields natural proofs, and from them learning algorithms |
| Magnification | slightly superlinear lower bounds for some parameterizations would give NP ⊄ P/poly |
| Cryptography | one-way functions exist exactly when time-bounded Kolmogorov complexity is mildly hard on average (Liu, Pass) |
| The swarm's version | fan-in two AND, OR, NOT; every gate counted; inputs free; s in unary. L-meta-010 proves: if P = NP then MCSP is in P |

Relation to our subject. MCSP asks how hard it is to compute hardness. We ask how hard it is to prove hardness. The natural proofs row is where the two meet.

## Round 7: the machine probe starts, 25 Nov 2026

Replies to the user's second set of notes of 25 Nov 2026, a correction of our Busy Beaver figures, and the kickoff of the probe. The kickoff files were delivered separately as pih-kit.zip.

### MCSP as a modulus of definability

The user's reading: MCSP is a modulus of definability by formulas with sharing, taken as an operator on Boolean functions.

- Accepted. A circuit is a formula with sharing, that is, a straight-line program. Its size is the length of the shortest definition of the function in that language.
- Without sharing the same operator gives formula size. Its decision problem is the minimum formula size problem.
- The evaluator of the language is total and cheap. That is the difference from Kolmogorov complexity, and it is why the measure is computable.
- The power comes from one feature. An efficient test for a high modulus is a natural proof.

### The wording on the well-order

The user accepts "new natural Π1 degree" and rejects "breaks the well-order of natural theories", because a Π1 bound is not a natural consistency statement.

Our amended statement.

- Case I contradicts only the extrapolation of the well-order to the theory ZFC + φ. It leaves the well-order intact on the theories where it was observed.
- One caution. The evidence for the well-order does not consist of consistency statements. It consists of principles of other kinds: determinacy, forcing axioms, regularity properties of sets of reals. These turned out to line up with large cardinals. So the exemption for φ cannot rest on "φ is not a consistency statement". It rests on the hypothesis that φ is of a new kind, which is the null itself.
- "New degree" has two strengths.

| Strength | Meaning | Case of Round 6 |
| --- | --- | --- |
| Bounded by the chain | some consistency statement or large cardinal axiom proves φ, and φ proves none of them | B |
| Off the chain | no natural extension proves φ, and φ proves no consistency statement | I, at every level |

- With Lean as the standard foundation, case B relative to ZFC is no longer independence, because Lean proves Con(ZFC). The null then has to hold relative to Lean's theory.

### Three forms of a bound on Levin search

The user's clarification: the Π1 bound that is meant is a lower bound on the running time of Levin's algorithm, of the form Ω(f(n)).

| Form | Statement, for every n ≥ n₀ | Class |
| --- | --- | --- |
| Actual steps | universal search spends at least f(n) steps on some satisfiable instance of size at most n | Π1 |
| Level | some satisfiable instance of size at most n has level above log₂ f(n): no program p\_i solves it within f(n)/2^(i+1) steps | Π1 |
| Per program | each program p\_i needs more than f(n)/2^(i+1) steps on some instance of size at most n | Π1 for each i |

- The actual-steps form implies the level form up to a constant factor. The level form implies the per-program form.
- The level form does not imply the actual-steps form. If the first successful program has a large index but runs fast, the search stops early in actual steps.
- The level is Levin's Kt. It is the budgeted running time of the search. It does not depend on how the dovetailing is implemented.
- The level form yields "every SAT solver is Ω(f)" with the constants of Levin's theorem.
- The kit bounds the level by default. The actual-steps form is its variant V1. This is decision D1 for the user.

### Dense and not feasible

The user's position: the separating predicate is dense and not feasible. Question: does this correlate with the error term of an efficient approximator for MCSP?

Answer: yes, and exactly. Let N = 2^n be the length of a truth table. Let m\* be the typical value of the measure, about 2^n / n.

Definition. A certifier is an algorithm A, polynomial in N, with A(f) at most the circuit size of f for every f. It never overestimates. Its ratio is γ if A(f) is at least the circuit size of f divided by γ on a dense set of f.

```latex
\text{certifier of ratio } \gamma\ \Longleftrightarrow\ \text{natural property useful against size } s\approx m^*/\gamma
```

- From left to right, take the property A(f) > s. It is constructive because A is efficient. It is useful because A never overestimates. It is large because A is within γ on a dense set.
- From right to left, let A(f) be s + 1 on the property and 0 elsewhere.
- So the best ratio of an efficient certifier equals m\* divided by the largest size against which a natural proof exists.
- If strong pseudorandom functions exist, no natural proof works against polynomial size. Then every efficient certifier has ratio at least 2^n / poly(n). That is nearly the whole range of the measure.
- "Dense and not feasible" is therefore the statement that the modulus cannot be certified efficiently, even very roughly, on typical functions. A two-sided approximator of ratio γ yields a certifier of ratio γ², so the same holds for approximation in the usual sense.

The analogy with random 3-SAT, corrected in one place.

|  | Random 3-SAT | MCSP on random truth tables |
| --- | --- | --- |
| Control parameter | clause density | size bound s |
| Threshold | near 4.27; sharpness is proved, the location is not | near 2^n / n; the location is known to second order |
| Typical answer away from the threshold | satisfiable below, unsatisfiable above | no circuit below, a circuit above |
| Guessing the answer | easy away from the threshold | easy away from the threshold |
| Certifying the typical "no" | refutation; efficient methods are known only from about n^1.5 clauses, and Feige's hypothesis says it is hard at constant density | a natural property; believed impossible against polynomial size |
| Where the hardness sits | in certification, far beyond the threshold window | in certification, for all s from polynomial up to near the threshold |

The correction. The hard part is not confined to a narrow window at the threshold. In both problems the typical answer is easy to guess and hard to certify, across a wide range of the control parameter. The window is only where guessing becomes hard too. A natural proof is a certifier, so the right analogue of the natural proofs barrier is refutation above the threshold and not decision at the threshold.

A remark on the non-constructive escape. In Anthropic's VP ≠ VNP proof the invariants exist by Zorn's lemma. That is a dense and not feasible predicate in the algebraic setting.

### Busy Beaver state of the art

**Correction.** Round 6 gave 643 states for the smallest machine independent of ZF, with a claim of 432. That was out of date. The record stands at 192 states since 21 Nov 2026.

| Item | Value | Status |
| --- | --- | --- |
| S(5) | 47,176,870 | proved in Rocq, 2024; paper 2025 |
| S(6) | above 10↑↑10↑↑10↑↑8 | lower bound, June 2025 |
| Six-state holdouts | 608 up to equivalence | 30 Oct 2026 |
| Cryptids | Antihydra and about a dozen more, with Collatz-like halting problems | open |
| Smallest machine independent of ZF | 192 states | Lean, 21 Nov 2026 |
| of PA | 196 states | Lean, Nov 2026 |
| of NF | 177 states | Nov 2026 |
| of ZFC + I3, ZFC + I0 | 380, 451 states | 2026 |
| Lower bound for ZF | 6 | from S(5) |

The descent for ZF: 7910 (2016), 1919, 748, 745 (2023), 643 and 636 (2024), 588, 549 and 432 (2025), then 335, 254, 230, 215, 209 and 192 within six weeks of autumn 2026. Most of the last six were found or formalized with AI assistance. All but the first of them carry Rocq or Lean proofs.

### How the machines handle ZF

| Machine | Logic | Data | Program on the machine |
| --- | --- | --- | --- |
| Yedidia and Aaronson, 7910 | none: it tests a combinatorial statement of H. Friedman that implies Con(ZFC) | graphs | program written on the tape and run by a fixed interpreter of 3,860 states |
| O'Rear, 748 | Hilbert system after Tarski: two rules, eleven logical schemes, five set axioms; regularity and choice omitted | formulas and proofs are numbers under Cantor pairing | register program compiled to states, shared by decision diagrams |
| Chang, 192 | seven axiom heads, one set-existence scheme, modus ponens, generalization | numbers under Cantor pairing; code 1 is falsity | nine registers in unary on the tape, a binary instruction address, states that decode the address; table found by SAT search |

Answers to the user's questions.

- Does it implement a proof checker? It implements a proof enumerator. Nothing is checked after the fact. Each step can only push a theorem, so an ill-formed step pushes a harmless one.
- Are there syntax trees? No. A formula is a number. Its tree structure is the pairing structure of that number. There is no parser.
- How is the logic chosen? To have few side conditions. In O'Rear's words the state count depends strongly on the logic and much less on the length of the axioms.
- How is a contradiction detected? The machine halts when a fixed false formula is derived.
- Is the machine ever run? No. Registers are unary and codes are huge. Correctness is a proof, and for the recent machines a Lean or Rocq proof.

For NF the smallest machine already uses a combinatory-logic formulation of the theory.

### The π\_h machine

The user asked for kickoff files for the probe of Round 6, and whether a combinatory logic emulator would save time.

**Combinatory logic in two roles.**

| Role | Verdict | Reason |
| --- | --- | --- |
| Inner model: the programs that universal search runs are S, K terms, and time is the number of leftmost contractions | adopted | one reducer serves as universal machine, verifier and solver; with Cantor pairing every natural number is a program, so enumeration is counting |
| Host: the whole search is one term, and the machine only builds that term and reduces it | to be measured | building a term costs about one instruction per node; Yedidia and Aaronson needed about k/w states to print k bits, with w·2^w ≤ k, plus an interpreter |

The plan measures three routes: a functional machine (size in bits), a register program compiled to states, and a reducer plus term on the tape.

**The target sentence.** Instances, witnesses and programs are S, K terms. A witness and a solver output are quotations, a Scott encoding of the syntax tree. An instance x accepts w when x applied to the quotation of w reaches K within |x| steps. The level of x is the stage at which universal search finds a witness, with program i given the share 2^−(i+1).

```latex
\Lambda(g,n_0):\quad \forall n\ge n_0\ \ \exists x\ \bigl(|x|\le n\ \wedge\ x\in \mathrm{SAT}_c\ \wedge\ \mathrm{lev}(x)>g(n)\bigr)
```

The default threshold is g(n) = α(n)·⌊log₂ n⌋, so that 2^g(n) is about n^α(n). The machine halts iff the sentence is false. The sentence implies P ≠ NP once the problem is shown NP-complete and the cost model polynomially faithful. Those proofs are tasks of the plan.

Why quotation. An unquoted witness could swallow the verifier's stack and return K. Every verifier that looks at its argument would accept it. The problem would be trivial.

**Established by the reference run.**

| Fact | Evidence |
| --- | --- |
| The reference implementation agrees with itself in tree form and in pure number form | 10,050 test checks |
| The satisfiable instances have 0, 1, 0, 6, 28, 166 members at sizes 1 to 6 | exhaustive run |
| All 201 of them have level 8 | exhaustive run; program 7 outputs the quotation of S |
| The instance λy. y K S K has 12 leaves and accepts only K | run; witnesses checked up to 6 leaves |
| Its level is 1713 | programs 0 to 1799 all normalize; only program 1712 solves it |
| With the default threshold and start 12 the machine does not halt before size 2^429 | follows from the level |

**Revised estimate.** Round 6 guessed a few thousand states and concluded that size does not protect the sentence. With the record at 192 states and a nine-register search of 4,341 instruction sites inside it, the guess is now a few hundred states. The comparison can go either way. The point credited to the user in Round 6 is withdrawn until the count exists.

**Decisions for the user.**

| Id | Question | Default |
| --- | --- | --- |
| D1 | bound the level, or the actual steps of the search | level |
| D2 | weight programs by index, or by bit length | index |
| D3 | threshold | n^α(n), with n^(log n) reported too |
| D4 | proof standard for the machine | tests and independent audit; a formal proof optional |

## Round 8: design questions and the chair's first report, 25 Nov 2026

Replies to the user's notes of 25 Nov 2026, 20:00 and 20:02: five design questions about the machine, and a review of the first report of the Claude Code chair. An addendum for the chair was delivered separately as pih-addendum-01.zip.

### What the machine measures

The user asked whether the goal is to compare the Π1 bound with the smallest undecidable Π1 statement, and to beat the machine that searches for a contradiction in ZF. Yes, with two corrections.

- No smallest undecidable statement is known. The record is a 192-state machine whose non-halting ZF cannot prove. The true threshold lies between 6 and 192.
- Beating the record is conditional. A count below 192 says something about ZF only if Λ is independent of ZF.

Let N have k states and satisfy T1: N halts iff Λ is false. Let S(k) be the maximal number of steps of a halting k-state machine.

```latex
\textbf{M1.}\quad T \vdash \mathrm{T1},\;\; T \vdash S(k)=\overline{m}
\;\;\Longrightarrow\;\; T \vdash \Lambda \ \ \text{or}\ \ T \vdash \neg\Lambda
```

```latex
\textbf{M2.}\quad \Lambda \ \text{true},\;\; \mathrm{ZF} \nvdash \Lambda
\;\;\Longrightarrow\;\; \mathrm{ZF} \ \text{does not prove the value of } S(k)
```

Proof of M1. T checks by computation whether N halts within m steps. If it does, T proves ¬Λ. If it does not, T proves that N never halts, hence Λ. M2 follows.

- M1 is unconditional. If Λ is true, a theory that settles S(k) proves Λ, and so P ≠ NP.
- M2 is the null hypothesis read on the Busy Beaver scale. It gives news only when k is below 192.
- The count compares two descriptions, not two truths. It reflects effort: the ZF line fell from 7910 to 192 states in ten years. So the user is right that we must optimise.
- P ≠ NP is Π2. No single machine's halting expresses it. Λ is a Π1 stand-in, and the threshold g is part of the sentence.

Rules for optimising. Every change that alters the sentence is a named variant with its own proof of T1 and T3. Each row reports the first working count and the optimised count. No change is adopted only because it is cheaper.

The single default threshold becomes a table. Write L for ⌊log₂ n⌋.

| Threshold g(n) | Bound on universal search | Strength | Extra machinery |
| --- | --- | --- | --- |
| L · L | n^(log n) | strongest | none |
| log\*(n) · L | n^(log\* n) | middle | one loop |
| α(n) · L | n^α(n) | weakest; the user's phrase | Ackermann |

A cheaper threshold that grows faster is a stronger sentence. For the null hypothesis that is harmless. For the truth of Λ it is a risk.

### The System F proposal

The user proposed to encode Boolean formulas as a System F type BF, to enumerate combinator terms of type BF → B with B = ∀X. X → X → X, and to add a reducer. The proposal has three separable ingredients.

| Ingredient | Purpose | Verdict |
| --- | --- | --- |
| Enumerate terms of type BF → B | admit only typed programs | a proof enumerator for second-order propositional logic: a second logic engine of the size class of ZF192's |
| Fold-encoded formulas | make instances Boolean formulas | already inside our search problem: a fold-encoded formula with a decoder is one kind of instance; checking the shape would cost states |
| Canonical outputs by typing | replace the syntactic output check | the check on quotations is cheaper |

Why plain System F typing cannot carry the sentence.

- Truth-table evaluation is a term of type BF → B. So the sentence "no inhabitant of small index decides SAT up to size n" is false for every unbounded index bound.
- F types certify totality, not time. A clock is needed anyway. With a clock, typing adds nothing: untyped clocked terms give the same class.
- Typability of untyped terms in F is undecidable (Wells). So one cannot filter the untyped enumeration. One must enumerate derivations, that is, proofs. Inhabitation is undecidable too (Löb).
- The untyped enumeration is free: every number is a program.

What would work is a polynomial-time type discipline in place of the clock.

```latex
\Lambda_{\mathrm{ICC}}(m,n_0):\quad \forall n\ge n_0\;\; \forall D<m(n)\;\;
\exists \varphi,\ |\varphi|\le n:\quad \mathrm{term}(D)(\varphi)\;\neq\;\mathrm{SAT}(\varphi)
```

Here D ranges over typing derivations of the solver type in a light logic, for instance light affine types. The sentence is Π1, because a typed term runs within a bound that its derivation gives. It implies P ≠ NP when m is unbounded and the discipline captures every polynomial-time function. We record it as variant V-ICC. It is the precise form of the user's remark that proof search and program search coincide. It will not be small.

### The retraction, corrected

The user withdrew the claim that a SAT solver is realised by a System F term of type BF → B, and asked whether the claim would amount to a bridge principle for PA2.

The withdrawn claim is true.

- Unconditionally: truth tables.
- For a fast solver: suppose M decides SAT within n^c + c steps. Let M′ be M with that clock built in. M′ is primitive recursive. So its function is provably total in PA2, and by Girard's theorem a System F term computes it. No theory has to prove that M′ agrees with M, that M halts, or that M is correct.

What fails is the intensional version. A given solver program need not be typable. Strongly normalising terms without an F type exist.

```latex
\text{typing in F}\;\sim\;\text{totality }(\Pi_2),\qquad
\text{correctness of a clocked solver}\;\sim\;\Pi_1
```

So the plain type involves no bridge principle. A bridge appears only when the type states correctness: a dependent type, or a realiser extracted from a PA2 proof that the output equals SAT(φ) for all φ. Then "the function of every fast solver has such a term" is BP(PA2) of Round 3.

This is a pattern of the whole inquiry. Totality and time bounds can always be made provable, by clocking. Correctness cannot. The logical strength sits in the Π1 part.

### Definitions, substitution and the cost model

The user asked whether the language supports definitions and substitutions, so that unfolded combinators are never reduced. There are three levels.

| Level | Definitions and sharing | Reason |
| --- | --- | --- |
| Object language: programs, instances, witnesses | none; pure S, K trees | smallest semantics; a term is a number and copying a number costs no states; N never runs |
| Register language in which N is written (NQL) | procedures, inlined per argument pattern and shared by the compiler; no recursion | this is how the ZF machines are built |
| A term that carries N's own logic (Routes A and C) | de Bruijn terms with environments | definitions are redexes, and a closure machine never unfolds them |

- The clock counts leftmost contractions on trees. For weak reduction, counting each step as one unit loses at most a polynomial against Turing machines (Dal Lago and Martini, for call-by-value and call-by-name). The exact statement for S, K with full normalisation is still to be read. It is task 1.2 of the kit.
- Under leftmost reduction a duplicated redex is evaluated once per copy. So a fast solver must force its arguments. Plan for T2(d): a call-by-value source, a CPS transform, then bracket abstraction.
- Variant V-CEK: de Bruijn terms on a closure machine, with the clock on machine transitions. Gain: native sharing, and no forcing discipline in T2(d). Price: closures are not canonical, so the output needs a protocol. Wade's fork of NQL contains such an evaluator, with closures as Cantor pairs. Decide when its state count is known.

### Proof search and program search

The user remarked that universal proof search is similar to universal algorithm search. Agreed, in three senses.

- Shape. Both machines enumerate codes, check a decidable condition and halt on success. Each Π1 sentence says that the search never succeeds.
- Curry–Howard. Enumerating typed terms is enumerating proofs. This is the correct core of the System F proposal.
- Hutter's search of Round 6 runs a proof search inside a program search.

| Machine | Halts iff | Size |
| --- | --- | --- |
| ZF192 | ZF proves a contradiction | 192 states |
| N | some n ≥ n₀ has no hard instance | to be measured |
| N\*, a ZF enumerator with a goal formula | ZF proves Λ | not built |

The null hypothesis in these terms: N never halts, N\* never halts, and ZF proves neither. Universal program search is slow, and universal proof search never finds a proof of that.

One difference matters. Levin search needs no theory, because witnesses can be checked. Hutter's search needs proofs, so it depends on a theory. Λ concerns the first kind. That is why Λ is a sentence of arithmetic that mentions no theory.

### The chair's first report

Verdict: sound. Its three threats are well chosen: an error in N can never show; the meaning of Λ rests on the unproved T2; Λ may fail for dull reasons beyond the anchors. Two practical errors, both caught before any spend.

| Item | The chair | Finding |
| --- | --- | --- |
| Credit watch | read a token counter after each tool result, stop at 20% left | wrong quantity. A counter in the chair's context does not show the plan windows, and it does not show the builders. Replaced by measured values. |
| pyparsing pin | 2.2.0, from the README of the compiler | does not import on Python 3.13. Version 2.2.2 does. |
| Step A | two builders in parallel | one at a time first, to learn what a builder costs |
| Q5 | Λ is strictly stronger than P ≠ NP | correct and intended (T3, T4) |
| Q6 | the default threshold forces an Ackermann module | agreed; count it apart; see the table of thresholds |
| Q7 | under leftmost reduction a handler gets unevaluated arguments | correct; exact step counts below |
| Q8 | normal form, not head normal form | confirmed |
| Q9 | a small instance that rejects S would allow the start value 2 | settled: there is none up to 8 leaves. The least valid start is 9. |
| Q10 | the anchor method has a frontier | agreed; located below |
| Q11 | T2 needs explicit forcing | agreed; plan given above |
| Q12 | is the coded normaliser required? | advice only. The sentence is fixed; the representation is free. |

The measured watch. Claude Code hands the status line command the percentage used of the 5-hour window and of the 7-day window, with their reset times. A script saves them to a file. A hook reads the file after each tool call. It stays silent until a threshold is crossed, then puts one line in front of the model. Thresholds: 70 and 85 percent of the 5-hour window, 80 and 95 of the week. The first number means checkpoint and continue, the second means checkpoint, report and stop. The script passed 16 checks on mock input. It has not run in a live session.

### New facts, and the three regimes of the sentence

Computed in the analysis sandbox with the kit's reference implementation. The builders must reproduce them.

| Fact | Value |
| --- | --- |
| q(K) a b c | reaches a in 4 steps |
| q(S) a b c | reaches b in 2 steps |
| q(MN) a b c | reaches c (K q(M) c)(K q(N) c) in 6 steps |
| Satisfiable instances of at most 8 leaves that reject S | none among 129,956 terms |
| A 9-leaf instance that rejects S | x₉ = S(S(SSS)(KK))(KS); its only witness of at most 6 leaves is K; level 1713 |
| Programs 1800 to 2,000,000 on the quoted 12-leaf anchor, cap 5,000 steps | 258 reach no normal form |
| The first of them | p\_61053 = SSK(S(SSK)), 7 leaves |
| Longest halting run in that range | 901 steps |
| Index of the constant program for the witness KK | about 10^188 |

Consequences.

- With the default threshold, Λ fails at n = 8: every satisfiable instance of at most 8 leaves has level 8, and the threshold there is 9. So no start value below 9 works, and 9 does. The kit's SPEC called this open and used 12.
- Both anchors are capped at level 1713, because the constant program K q(K) has index 1712. A second anchor with a long witness lifts the cap.
- Simulation settles every program below index 61,053 on the anchor. With the default threshold that certifies Λ for n below 2^15264 at most. Beyond, each program that does not halt needs a proof that it does not.

The sentence has three regimes.

```latex
\underbrace{\;n \le \text{anchors}\;}_{\text{proved}}
\qquad
\underbrace{\;\text{middle}\;}_{\text{neither proved nor implied}}
\qquad
\underbrace{\;n \to \infty\;}_{\text{hardness conjecture}}
```

The middle regime is new to this record. There the admitted programs are tiny, and their budgets are far beyond simulation. Λ is very likely true there. But no hardness assumption implies it. Proving it there means deciding, for each small S, K program, whether it ever outputs a witness on a fixed input. That is a Busy Beaver problem of its own, inside the sentence we measure. It does not affect the machine or its count. It limits what we may claim about the truth of Λ.

## Round 9: the machine result examined; extensional and invariant selectors, 1 Dec 2026

Replies to the user's note of 1 Dec 2026. It has two parts: the report that the machine probe succeeded and is published, and new questions about selection functions for satisfiability. We examined the repository, and we answer the questions with corrections.

### The published result, examined

The user reports that the machine probe succeeded and is public at github.com/DrPolonsky/QTH. We cloned it at commit 5e71294 of 30 Nov 2026 and checked it.

| Check | How | Outcome |
| --- | --- | --- |
| The table is the published one | SHA-256 of `routeB/N_LL_final.tm` | equals the value in the README, 752dd2da…ab39 |
| State count | our own script, written here | 174 states, 348 rows, moves left and right only, one halting label, every state reachable, no two equivalent |
| The repository's check, from a fresh clone on Linux | `./check.sh` with the official Lean 4.35.0 release | all five steps pass; the build from source took 144 s |
| Axioms of the three theorems | printed by Lean in that run | `propext`, `Classical.choice`, `Quot.sound` and nothing else |
| Statement of Theorem A | the repository's comparison tool | the solution proves the statement of the challenge file |
| Definitions of P and NP | read `lean/PihN/Classes.lean`, 58 lines | the usual decider and verifier definitions, on single-tape two-symbol machines, with bounds n^c + c |

Not done here: Lean's comparator and the independent kernels; an audit of the Lean text of Λ; the paper proofs; the anchor computations.

What the repository proves. A two-symbol machine N with 174 states. Theorem A: N halts on the blank tape iff Λ is false. Theorem B: Λ implies P ≠ NP, for the classes as defined there. Λ says: for every n ≥ 2 some satisfiable instance below 2^n is not solved by universal search at level ⌊log₂ n⌋². The object language is now small two-symbol machines, not combinators. The threshold is the first row of the table of Round 8: the cheapest in states and the strongest as a sentence. Λ is verified by computation for n below 2^362. Beyond that the middle regime of Round 8 applies.

Our run adds one thing to the repository's own record. Its README says that Theorem B had not yet been re-checked on Linux. Here both theorems were built on Linux by Lean's kernel. With 174 below 192, statement M2 of Round 8 now carries its conditional news.

Three corrections to how the result is stated. They matter for a referee.

```latex
\text{If ZFC is consistent:}\qquad
\Lambda \text{ is false}\;\;\lor\;\; \mathrm{ZFC}\vdash\Lambda\;\;\lor\;\;
\big(\Lambda \text{ true},\ \mathrm{ZFC}\nvdash\Lambda,\ \text{and ZFC proves no bound on } S(174)\big)
```

- The user's summary reads: false, or true and hence P ≠ NP, or ZFC does not determine BB(174). The first two already exhaust all cases. The middle case must be "ZFC proves Λ". Then ZFC proves P ≠ NP.
- The README says that exactly one of three things holds, and states the third as "ZFC cannot bound the Busy Beaver function at 174 states". In that wording "exactly one" is not justified. ZFC may fail to bound S(174) because of some other machine, while Λ is false or provable. The file `notes/result_statement.md` has the correct wording: the third case is "Λ is true and ZFC does not prove it", and the missing bound is its consequence.
- "The previously known best bound was BB(192)" compares unlike things. The 192 needs only the consistency of ZF. The 174 holds only in the third case. An accurate sentence: settling S(174) in ZFC would settle Λ; so either ZFC decides Λ, or the frontier of what ZFC can say about the Busy Beaver function lies at or below 174 states.

### Selection functions: the setup, and two meanings of invariant

The user's setup. If P = NP, self-reducibility gives a polynomial-time map f from formulas in n variables to assignments such that, if φ(f(φ)) is false, then φ is unsatisfiable. In the terms of Escardó and Oliva, f is a selection function for the existential quantifier on the cube.

```latex
f_n:\mathrm{PF}(n)\to 2^n,\qquad \varphi(f_n(\varphi))\;=\;\exists a\,\varphi(a)
```

The greedy construction sets x₁ to true if the rest stays satisfiable, else to false, and goes on. Its output is the lexicographically greatest satisfying assignment, with true above false and x₁ most significant. On an unsatisfiable formula it returns all-false.

The user's first point is right: this f is extensional. It factors through the solution set S of φ.

```latex
f_n(\varphi)=\varepsilon_n(S_\varphi),\qquad
\varepsilon_n(S)=\max\nolimits_{\mathrm{lex}} S,\qquad \varepsilon_n(\emptyset)=0^n
```

Two different things can be called invariant: the map from φ to f(φ), or the computation that produces it. Everything below depends on keeping them apart. The map can be invariant while every fast computation of it is not.

### What the literature says about extensionality

| Source | Result | Bearing on the selector |
| --- | --- | --- |
| Krentel 1988 | Finding the lexicographically first satisfying assignment is complete for FP^NP | The greedy selector is the hardest function of its class. It is polynomial-time iff P = NP. |
| Escardó, Oliva 2010 | Selection functions form a strong monad J and have a binary product | Self-reduction is that product. See the formula below. |
| Folklore, adversary argument | With only black-box access to φ, finding a solution needs 2^n evaluations | Extensional as a map does not mean computable from the extension. Any fast selector reads the formula. In type-2 terms the quantifier is not a basic feasible functional. |
| Royer 1997 | Polynomial-time effective operations act on programs but respect their extensions. If P = NP they are strictly stronger than the basic feasible functionals. Relative to some oracle the two coincide. | This is the user's observation as a theorem. A polynomial-time analogue of Kreisel–Lacombe–Shoenfield would prove P ≠ NP. |
| Williams 2010 | A satisfiability algorithm for polynomial-size circuits that beats exhaustive search implies NEXP ⊄ P/poly | Using the code of the formula at all is already a source of lower bounds. |
| Borchert, Stephan 1997 | Every nontrivial counting property of circuits is UP-hard | Extensional plus invariant under all permutations of the cube is hard. Extensional alone is not: evaluating at a fixed point is extensional and easy. |
| Hemaspaandra, Naik, Ogihara, Selman 1996 | If an NP function can pick one satisfying assignment uniquely, the polynomial hierarchy collapses to ZPP^NP | A canonical choice of witness is costly even for nondeterministic machines. |
| Blass, Gurevich 1984; Fortnow, Grochow 2011; Grochow 2023 | Normal forms against first members of equivalence classes; polynomial-time forms of the axiom of choice | The general theory of canonical choice in polynomial time. The greedy selector is a first-member problem. |

The product. For selection functions ε on X and δ on Y:

```latex
(\varepsilon\otimes\delta)(p)=(a,\ \delta(p_a)),\qquad a=\varepsilon\big(x\mapsto \exists y\,p(x,y)\big),\qquad p_a=p(a,-)
```

The first component is chosen by ε against the quantifier of the rest. That is the reduction of search to decision. The greedy selector is the n-fold product of the one-bit selector that prefers true.

Two remarks of our own.

- If P = NP, every polynomial-time selector can be made extensional: first replace φ by a canonical equivalent formula, which is then computable in polynomial time. So extensionality is free if P = NP and empty if not. By itself it is not a lever.
- The lever is the gap between the rows "black box" and "Royer". A theorem of the form "every polynomial-time extensional functional on formulas can be computed with polynomially many evaluations" would give P ≠ NP at once. Royer's oracle shows that such a statement can hold in a relativised world. An oracle for P = NP gives a world where it fails, if his first result relativises. So no relativising argument settles it.

### No extensional selector is invariant under permutations of the variables

The user's first observation fails. Take two variables and φ = x₁ ⊕ x₂, and let π swap them.

```latex
S_\varphi=\{(T,F),(F,T)\},\qquad \pi\varphi\equiv\varphi,\qquad
f(\pi\varphi)=f(\varphi)\ \ \text{(extensional)},\qquad f(\pi\varphi)=\pi f(\varphi)\ \ \text{(invariant)}
```

So f(φ) would be a solution that the swap fixes. There is none.

In general an invariant extensional choice must pick, from each solution set S, a point fixed by the stabiliser of S. Solution sets without such a point exist from n = 2 on: 1 of the 15 nonempty sets for n = 2, and 12 of 255 for n = 3. This is the standard failure of the axiom of choice in nominal sets. Over an infinite supply of variable names there is no finitely supported extensional selector either: apply the argument to two names outside the support.

So the selector is not a morphism of nominal sets. The satisfaction relation is. There are four repairs, each well studied.

| Repair | Selector | What stays invariant | Literature |
| --- | --- | --- | --- |
| Use an order on the variables | the greedy one | extensional; natural for order-preserving injections of variable sets only | ordered analogues of FI and of nominal sets |
| Use the syntax | greedy, with the variables taken in order of first occurrence in the text | invariant under all renamings; not extensional | this is what solvers do |
| Use randomness | a uniformly random solution | extensional, and invariant under every bijection of the cube | Jerrum, Valiant, Vazirani; Bellare, Goldreich, Petrank: polynomial time with an NP oracle |
| Choose only inside orbits | any solution in an orbit of the automorphism group of φ, with the automorphisms as witnesses | invariant up to isomorphism | symmetric choice: Gire and Hoang; Lichter and Schweitzer |

Determinism, extensionality and symmetry cannot all hold. Each repair gives up one.

### The exact closure properties across dimensions

The user's second observation is right and can be made exact. We give five statements. They are our own derivations. Each was checked by brute force on small cubes.

**1. Independence of irrelevant alternatives.**

```latex
f(\varphi\wedge\psi)=f(\varphi)\quad\text{whenever}\quad f(\varphi)\models\psi
```

This is Sen's condition α for single-valued choice. An extensional selector has it iff it maximises a linear order on the cube. On the square, 24 of the 20,736 choice functions have it: the 24 linear orders. If P = NP, the polynomial-time selectors of this kind correspond to the polynomial-time decidable linear orders on cubes.

**2. Restrictions and weakening.** Ask in addition that restricting any variable to a constant gives the same selector one dimension down, and that a variable on which φ does not depend is set to true. Write a point of the cube as the set of its true variables.

```latex
A<B \iff A\cup\{i\}<B\cup\{i\}\quad (i\notin A\cup B),\qquad A<A\cup\{i\}
```

These are exactly the Boolean term orders of Maclagan, also known as comparative probability orders. We count 1, 2 and 12 of them for n = 1, 2, 3. The lexicographic order is one. Maximising the number of true variables, with lexicographic ties, is another.

If one asks only what the user's sentence says, that f(φ) is determined by the selections for φ(x₁ := T) and φ(x₁ := F), the class is larger. The two faces of x₁ carry the order of the lower cube, and they may be merged in any way.

**3. Products.**

```latex
\varepsilon_{m+n}=\varepsilon_m\otimes\varepsilon_n
```

Up to the value on unsatisfiable formulas, only two families have this: the greedy one, and its mirror image that prefers false. The monad J is strong but not commutative. Its two products decide the variables in opposite orders. That non-commutativity is the order dependence of the previous section.

**4. Substitutions.** A map g of cubes from 2^n to 2^m acts on selectors by J(g): solve the substituted formula p∘g, then apply g.

```latex
J(g)(\varepsilon_n)=\varepsilon_m
\iff g \text{ is onto},\quad g(0^n)=0^m,\quad s\mapsto \max g^{-1}(s)\ \text{is increasing}
```

| Substitution | Preserves the greedy selector |
| --- | --- |
| adding dummy variables, with the order of the variables kept | yes |
| a renaming that changes the order of the variables | no |
| y := x₁ ∧ x₂, and y := x₁ ∨ x₂ | yes |
| y := ¬x | no |
| y := x₁ ⊕ x₂ | no |

Checked on all maps: 16 from 2² to 2, 256 from 2³ to 2, and 65,536 from 2³ to 2². For restricting a variable to a constant, and for identifying two variables, only a conditional form holds: if the selected solution lies on the face or on the diagonal, it is the selected solution of the restricted formula.

**5. Images.** In the other direction the selector commutes with images of solution sets under every order-preserving map of cubes. This pins it down: on finite linear orders with order-preserving maps, maximum and minimum are the only natural choice functions.

The uniform random selector has the complementary class. It commutes with a substitution g iff all fibres of g have the same size. So it accepts ¬, ⊕, every projection and every affine map over the two-element field, and it rejects ∧ and ∨.

Summary in the user's terms. Over bijections there is no selector. Over order-preserving injections the greedy selector is strictly natural. Over restrictions and identifications of variables it is natural in the conditional form only. The right index category is the ordered one. Representation stability made the same move, from FI to its ordered version OI, when Gröbner methods needed an order.

### Can invariance force a non-polynomial path?

The user's third question has three readings, with three answers.

**Invariance of the map: no.** The identities of the previous section hold or fail as facts about functions, whatever the complexity of f. Time is measured in the size of the formula, and a substitution along a complicated g makes the formula large. No contradiction can come from the squares alone.

One true statement lives here. Apply the selector to the small circuit that says g(x) = s. It returns the greatest preimage of s.

```latex
\mathrm{P}=\mathrm{NP}\iff\text{every polynomial-time map } g \text{ of cubes has a polynomial-time section } s\mapsto\max g^{-1}(s)
```

So the morphisms one must be able to pass through are the inverses of polynomial-time maps. In the user's language this is the familiar fact that one-way functions cannot exist if P = NP.

**Invariance of the computation: yes, unconditionally.** This is a large literature.

| Result | Model that must respect symmetry | What it cannot do |
| --- | --- | --- |
| Cai, Fürer, Immerman 1992; Atserias, Bulatov, Dawar 2009 | fixed-point logic with counting | a polynomial-time graph property; solving linear equations over a finite field |
| Anderson, Dawar 2014 | symmetric circuits with majority gates | the same: the two models define the same queries |
| Dawar, Wilsenach 2020 | symmetric arithmetic circuits | the permanent needs exponential size, the determinant has polynomial size |
| Bojańczyk, Klin, Lasota, Toruńczyk 2013 | Turing machines in sets with atoms | deterministic machines are weaker than nondeterministic ones: P ≠ NP holds there |
| Yannakakis 1991 | symmetric linear programs | matching and the travelling salesman need exponential size |

These bounds measure the cost of breaking symmetry, not the cost of search. They defeat problems that are in P, such as systems of equations modulo 2. Dawar puts the distance between the two notions in one sentence: any invariant circuit can be made symmetric, but with a potentially exponential blow-up. And inside nominal sets, where the user proposes to work, P ≠ NP is already a theorem. It holds there for this reason, not for the reason one wants.

**Morphisms that do not increase size: this is the classical question.** Restrict substitutions to those that send each variable to a literal or to a constant. These are Valiant's projections. They never increase the size of a formula. "There is no polynomially bounded path of projections from the permanent to the determinant" is Valiant's conjecture. In the Boolean case, NP has small circuits iff satisfiability is a projection of circuit evaluation of polynomial size. So the user's question, made honest about size, is the algebraic approach to P versus NP. The two machine-checked proofs of VP ≠ VNP posted on 23 Nov 2026 would make its algebraic case a theorem. In the coverage we found, of about 28 Nov, no human expert had yet reviewed either.

### What we think

**H1. The productive form of the idea is a continuity principle.** "Every polynomial-time extensional functional on formulas is computable with polynomially many evaluations." It implies P ≠ NP, by Royer's first result read backwards. Against it: it cannot be proved by relativising means; we do not know whether P ≠ NP implies it; and for functionals defined only on special families of functions it fails under cryptographic assumptions, by the unobfuscatable functions of Barak and others. A possible first target is the same statement for a weak class in place of polynomial time.

**H2. There are two canonical selector families, and they are dual.** The greedy one is deterministic, needs an order, and is natural for the monotone connectives. The uniform one is random, needs no order, and is natural for the linear connectives. Each is fixed by a universal property: the first by naturality for order-preserving maps, the second by invariance under all bijections of the cube. Both are polynomial-time if P = NP. No single selector has both sets of properties. Against it: this is tidy, and we see no lower bound in it.

**H3. A classification problem.** Which families of Boolean term orders are coherent under all order-preserving injections of variable sets? The lexicographic and the graded lexicographic families are. The same question for monomial orders on infinitely many variables arises in equivariant Gröbner theory. We do not know the answer. It is finite combinatorics, with no complexity content of its own.

**H4. Symmetry has the wrong strength at both ends.** Full invariance of the computation proves too much: it separates classes inside P. Invariance of the map proves nothing. The constraints of interest lie between: morphisms of bounded size, as in Valiant's programme, or symmetry up to witnessed orbits, as in the search for a logic for P. For a theorem about selectors that bears on P versus NP, we would look at projections first.

## Round 10: non-commutative connectives do not help; the cubical structure of the selector, 1 Dec 2026

Reply to the user's follow-up of 1 Dec 2026, 22:33. Two points: whether a variant of SAT with only non-commutative operations avoids the swap obstruction of Round 9, and the remark that order-preserving injections give semi-simplicial sets.

### The answer is no: the obstruction is semantic

The user asks for an NP-complete variant of SAT whose operators are not commutative, hoping that the selector then has better invariance. Such variants exist, and they do not help.

- Lewis's dichotomy (1979). Satisfiability of formulas over a set B of connectives is NP-complete iff B can express x ∧ ¬y. Otherwise it is in P.
- The connective x ∧ ¬y, written x ↛ y, is itself not commutative. So formulas over this one connective already have an NP-complete satisfiability problem.
- It is still obstructed. The following formula uses ↛ only.

```latex
z \nrightarrow \big((z \nrightarrow (x \nrightarrow y)) \nrightarrow (y \nrightarrow x)\big)\;\equiv\; z\wedge(x\oplus y)
```

Its solutions are (T,F,T) and (F,T,T). Swapping x and y exchanges them and fixes neither. Checked by evaluation.

- So every NP-complete case of Lewis's dichotomy carries the obstruction. The functions expressible from x ∧ ¬y are the 1-separating ones, and z ∧ (x ⊕ y) is among them.
- The same holds for constraint satisfaction. A constraint language that can express x ≠ y is obstructed. By the algebraic dichotomy, an NP-complete language over a finite domain can express it, up to interpretation.

The obstruction depends on which solution sets are definable and on which group acts on the variables. It does not depend on the syntax. Two ways to say which commutativity matters.

- The block of quantifiers ∃x₁ … ∃xₙ is symmetric: existential quantifiers commute. Selection functions for them do not. That mismatch is the obstruction, and every NP search problem with independent witness bits has it.
- In proof-theoretic terms it is the exchange rule on contexts, not the commutativity of connectives. A logic without exchange has ordered contexts. Its context category is the ordered one of Round 9.

### Where a fully symmetric selector exists

| Instances | Canonical solution | Why it is symmetric | Price |
| --- | --- | --- | --- |
| Horn formulas | the least model | it is the meet of all solutions, so every symmetry of the solution set fixes it | the problem is in P |
| Constraint languages closed under a set function f (width 1) | a\*ᵢ = f(Sᵢ), where Sᵢ is the set of values of variable i over all solutions | it is built coordinate by coordinate from the solution set | in P, by arc consistency |
| Uniquely satisfiable formulas | the solution | there is nothing to choose | a promise; SAT reduces to this case only by a random reduction (Valiant, Vazirani) |
| Any formula | a uniformly random solution | Round 9 | randomness |

That a\* is a solution follows from the definition of a set function: applied to the projections of any nonempty set of tuples of a relation, it returns a tuple of the relation. This is our own short argument.

Reading: full symmetry of an extensional selector is bought with tractability, with a promise, or with randomness. We know no converse. Whether symmetric extensional selection for a constraint language forces width 1 is open to us.

### Semi-simplicial and cubical structure

The user's remark, made precise. Finite nonempty linear orders with order-preserving injections form the semi-simplex category. Presheaves on it are semi-simplicial sets. With the empty order included they are augmented. The presentation: generators dⁱ, the injection that skips i, with one family of relations.

```latex
d^{\,j}d^{\,i}=d^{\,i}d^{\,j-1}\qquad (i<j)
```

In our reading dⁱ inserts a dummy variable at position i into a formula, and its dual deletes coordinate i of an assignment.

- Assignments form the semi-simplicial set of binary words under deletion of letters. With duplication of letters as degeneracies it is the standard simplicial model of E(Z/2), the infinite sphere. Its free involution is global negation.
- Extensional selectors form a presheaf on the same category. To restrict a selector from n variables to m, pull a solution set back along the projection, select, and project. A coherent family is a global section of this presheaf.
- Over injections of unordered finite sets the same presheaf has no global section. That is the swap obstruction, stated once more.

The semi-simplicial part is only the weakening. Add the restrictions xᵢ := T and xᵢ := F and one gets the plain cube category: faces and degeneracies, no symmetries. Boolean functions form a cubical set: faces restrict a variable, degeneracies add a dummy variable. Add ∧ and ∨ and one gets cubical sets with connections.

| Generator of cube categories | As a substitution | Greedy selector | Uniform random selector |
| --- | --- | --- | --- |
| degeneracy | forget a variable | natural | natural |
| connection | xᵢ := y ∧ y′, or y ∨ y′ | natural | not natural |
| face | xᵢ := T, or F | conditional | conditional |
| diagonal | identify two variables | conditional | conditional |
| symmetry | swap two variables | not natural | natural |
| reversal | negate a variable | not natural | natural |

The column for the greedy selector was checked on all generators for cubes up to dimension 4. Conditional means: if the selected solution lies in the image of the map, it is the image of the selected solution of the substituted formula. The column for the uniform selector follows from the fibre criterion of Round 9.

Buchholtz and Morehouse classify cube categories by two things: the structural rules allowed on contexts (weakening, exchange, contraction) and the operations on the interval (endpoints, connections, reversal). In those terms the greedy selector respects weakening and the connections, respects endpoints and contraction only conditionally, and breaks exchange and reversal. The uniform selector respects weakening, exchange and reversal, and breaks the connections.

### A theorem of the kind the user is after

The user's programme is: invariance of a selection procedure should force complexity. One theorem does exactly this, in the black-box model.

Kahn, Saks and Sturtevant (1984). Call a Boolean function evasive if every decision tree for it must query all variables on some input. For a monotone function that is not evasive, the associated simplicial complex is collapsible. If a group of the right kind acts on a collapsible complex, it has a fixed point (Oliver). If the group permutes the variables transitively, the only invariant faces are the empty one and the full one. So the function is trivial.

```latex
f \text{ monotone, nontrivial, invariant under a transitive group of the right kind}\;\Longrightarrow\; f \text{ is evasive}
```

Consequence: every nontrivial monotone property of graphs on a prime-power number of vertices needs all queries.

The mechanism is the one behind our obstruction: what a sequential procedure selects must be fixed by the symmetries of the instance, and a fixed-point theorem decides whether that is possible. A decision tree is a selection procedure with an adaptive order of variables. Collapsibility is its trace in topology.

Two limits. The theorem concerns access to the function by evaluation only. That is the black-box side of the gap of Round 9, where exponential bounds are unconditional anyway. And it needs monotone functions. We know no analogue for algorithms that read the formula. Such an analogue is what the user's third question asks for.

## Round 11: how much invariance a selector can have, 1 Dec 2026

Reply to the user's question of 1 Dec 2026, 22:51: what further properties can be built into the selector to enlarge the category for which it is natural, given that checking bijections cannot give full invariance. The answer has three parts. The budget is exact. The greedy selector already spends all of it. More symmetry can be bought only by changing the type of the selector. These are our own derivations, checked by brute force on small cubes.

### The ceiling: no bijection

The setting is that of Rounds 9 and 10. A selector is a family of choice functions, one for each cube: ε\_n picks a point of every nonempty set S of points of 2ⁿ. A map g from 2ⁿ to 2ᵐ is natural when

```latex
g\bigl(\varepsilon_n(g^{-1}S)\bigr) \;=\; \varepsilon_m(S) \qquad \text{for every nonempty } S \subseteq 2^m .
```

One convention changes. In this round the selector gives no point on unsatisfiable inputs. Then a map that is not onto fails at once: some nonempty S has an empty preimage. So natural maps are surjections. Round 9 fixed the answer all-false on unsatisfiable inputs instead. That adds the condition that g sends all-false to all-false, and the counts 4, 64, 651 of Round 9 become 7, 127, 1701 here.

**Claim 1.** No selector is natural for a bijection θ of a cube, except the identity.

Proof. Let θ move the point x, and let S be the orbit of x under θ. Then θ⁻¹S = S, so naturality reads θ(ε(S)) = ε(S). The point ε(S) lies in S. But θ fixes no point of S. ∎

The bijections of the 2ⁿ points include the swaps of variables, the negations of variables and all affine maps. So the guess in the question holds in the strongest form: there is no symmetry at all, and no computation inside the selector changes that. The proof uses three properties only. The answer is a single point. It depends on the solution set alone. It is deterministic.

### The budget: one map per partition

**Claim 2.** Among the surjections 2ⁿ → 2ᵐ with the same fibres, at most one is natural.

Proof. Two such maps are g and θ∘g, with θ a bijection of the target. Suppose both are natural. Then for every S

```latex
\theta\bigl(\varepsilon_m(\theta^{-1}S)\bigr) \;=\; \theta\, g\bigl(\varepsilon_n(g^{-1}\theta^{-1}S)\bigr) \;=\; \varepsilon_m(S).
```

The first step is naturality of g at the set θ⁻¹S. The second is naturality of θ∘g at S. So θ is natural, and θ is the identity by Claim 1. ∎

The fibres of a surjection form a partition of the 2ⁿ points into 2ᵐ blocks. The number of such partitions is a Stirling number of the second kind. Each partition carries (2ᵐ)! surjections, one for each numbering of the blocks. So

```latex
\#\{\text{natural surjections } 2^n \to 2^m\} \;\le\; S(2^n, 2^m), \qquad \text{a fraction } \frac{1}{(2^m)!} \text{ of all surjections.}
```

The same proof on the source side gives the dual. For an injection the equation can be asked only when the chosen point of S lies in the image. Among the injections with the same image, at most one satisfies this conditional form.

| Kind of map | Maps with the same fibres | Budget |
| --- | --- | --- |
| Renaming y\_j := x\_σ(j), σ injective | the same variables kept, in another enumeration | one enumeration per set of variables: C(n, m) |
| One connective y := g(x₁, …, xₙ) | g and its negation | one of the two: 2^(2ⁿ − 1) − 1 |
| Any surjection 2ⁿ → 2ᵐ | all renumberings of the target points | S(2ⁿ, 2ᵐ) |

### The greedy selector spends the whole budget

**Claim 3.** Let the selector be given by linear orders on the cubes: ε\_n(S) is the greatest point of S. Then a surjection g is natural exactly when the map

```latex
s \;\longmapsto\; \max g^{-1}(s)
```

is increasing. Every partition has exactly one such numbering of its blocks: number them in the order of their greatest points.

Proof. The greatest point of g⁻¹S is the largest of the fibre maxima over S. Its image is the point of S whose fibre maximum is largest. This is the greatest point of S for every S exactly when the fibre maxima are ordered like the target points. Sets with two points suffice. ∎

Consequences.

- The greedy selector is the case of the lexicographic order with T above F. It is natural for exactly S(2ⁿ, 2ᵐ) surjections. Check: 7 of 14 for 4 → 2 points, 127 of 254 for 8 → 2, 1701 of 40,824 for 8 → 4, one for each partition.
- Every surjection of cubes becomes natural after one renumbering of the target points, and this renumbering is unique.
- Maximality. No selector has a class of natural maps that properly contains the class of the greedy selector. This follows from Claim 2.
- Gauge. Renumbering the points of each cube by bijections β\_n replaces the selector by its transport and the class by its conjugate, g ↦ β\_m g β\_n⁻¹. All linear orders are related in this way. So cleverness can choose which maps are natural. It cannot add any.
- The category. Objects are the chains of points of the cubes. Morphisms are the surjections with increasing fibre maxima. This is the category OS of ordered surjections of Sam and Snowden, restricted to chains with 2ⁿ points. They use fibre minima; reversing the orders translates. The unique renumbering is their factorisation of a surjection as an ordered surjection followed by a permutation. Dually, the conditional form holds exactly for the order-preserving injections of points, their category OI. Check: 6 of 12 injections for 2 → 4 points and 70 of 1680 for 4 → 8.
- Other selectors. Forty random pairs of choice functions for 8 → 4 points never had two natural maps on one partition. They had at most 16 natural maps, with median 2, against the budget of 1701. Our guess is that only linear orders attain the budget. This is not proved.

### What the maximal class contains

In terms of substitutions, for the greedy selector with T above F:

| Substitution | Natural | Reason |
| --- | --- | --- |
| Forget variables, keep the order of the others | yes | the fibre maximum sets the forgotten variables to T, and the order of the others is kept |
| Forget variables and permute the others | no | differs from the row above by a bijection |
| One connective y := g(x₁, …, xₙ) | exactly when g is onto and g(T, …, T) = T | the fibre of T must contain the greatest point |
| Such connectives on consecutive disjoint blocks of variables | yes | comparison block by block; 14 of 14 for 2³ → 2² |
| Insert a constant, identify two variables | conditional form only | injections of cubes; order-preserving on points |
| Any bijection other than the identity | no | Claim 1 |

**Renamings.** The natural renamings are the order-preserving injections of the sets of variables, checked for up to 4 variables. This is the semi-simplicial category of Round 10. It is forced. Suppose a selector is natural for one enumeration of every set of variables in every dimension, which is the whole budget for renamings. The enumerations of the pairs form a tournament on the n variables. Closure under composition makes every triple of variables a copy of the tournament in dimension 3. Every tournament on four points has a transitive triple. So the tournament in dimension 3 is transitive, the tournament in every dimension is a linear order, and the enumeration of a larger set is fixed by its pairs. So a selector with the whole budget on renamings is natural for exactly the order-preserving injections with respect to some linear orders on the variables. Up to renumbering the variables, the semi-simplicial category is the only maximum.

**Connectives.** The natural connectives form the clone of 1-reproducing functions, without the constant. It contains ∧, ∨, → and ↔. It does not contain ⊕, ↛ or NAND. The reason is general. For any selector, the sets {T} and {F} impose nothing, and the set {F, T} imposes one equation:

```latex
g \text{ is natural} \iff g \text{ is onto and } g\bigl(\varepsilon_n(2^n)\bigr) = \varepsilon_1(2^1).
```

So a connective is natural exactly when it sends the answer of the selector on a tautology in n variables to its answer on a tautology in one variable. Checked for 60 random selectors. With F above T the class is the mirror clone of 0-reproducing functions, which contains ∧, ∨, ⊕ and ↛, the connective of Round 10. No selector has both classes: ↔ and ⊕ have the same fibres, and Claim 2 allows one of them. This was checked over all 41,472 pairs of choice functions on 2² and 2¹.

### Where the complexity sits

Let g be a surjection of cubes given by circuits of polynomial size. Three tasks arise.

| Task | Complexity | Source |
| --- | --- | --- |
| Decide whether g is natural | in the polynomial hierarchy | onto is a ∀∃ condition; increasing fibre maxima is ∀∃∀ |
| Retraction: from x, the greatest point of the fibre of x | FP^NP; polynomial time for every g exactly when P = NP | Round 9; the first-member problem for the kernel of g |
| Renumbering: the bijection θ\_g of the target with θ\_g∘g natural | #P-hard; in FP^#P | this round |

The renumbering sends s to the point whose rank equals the rank of max g⁻¹(s) among all fibre maxima. Ranks count.

**Reduction from counting.** Let ψ be a predicate on 2ᵏ. The source points are triples (a, y, b), with a in {0, 1, 2, 3} most significant, then y in 2ᵏ, then one bit b. The target points are U(y), V(y), W(y), X(y).

| Source point | Target if ψ(y) | Target if not ψ(y) |
| --- | --- | --- |
| (0, y, 0) | U(y) | U(y) |
| (0, y, 1) | U(y) | V(y) |
| (1, y, 0) | V(y) | W(y) |
| (1, y, 1) | W(y) | W(y) |
| (2, y, b) and (3, y, b) | X(y) | X(y) |

The map is onto by construction. The fibre maxima with a = 0 are one for each y with ψ(y) and two for each other y. Mark the target V(0…0) if ψ(0…0) holds and W(0…0) otherwise. Its fibre maximum is the least one with a = 1. So

```latex
\operatorname{rank}\,\theta_g(\text{marked target}) \;=\; 2^{k+1} - \#\psi .
```

This was checked for all 256 predicates with k = 3. For the upper bound, the rank of s is the number of points below max g⁻¹(s) that are greatest in their own fibre. That condition is in coNP, and counting a coNP predicate reduces to #P (Toda and Watanabe, from memory).

**Reading.** Every surjection factors uniquely as an ordered surjection followed by a permutation. For a polynomial-time surjection of cubes the two factors are #P-hard in general. So the factorisation keeps polynomial time only if counting is polynomial, that is, if P = PP. This is not known to follow from P = NP. Under P = NP the selector is fast, the natural maps are recognised fast, and the retraction is fast. Passing an arbitrary substitution through the selector still needs a counting step. This is one precise form of question 3 of Round 9: invariance under all surjections of cubes does run through maps that are not known to be polynomial-time.

The limits of this statement: it concerns the greedy selector and its transports, and the uniform problem in which g is part of the input.

**Nearest known result.** The renumbering is a ranking function: it ranks a point among the fibre maxima. Ranking goes back to Goldberg and Sipser. Hemachandra and Rudich (1990) proved that every set in P has a polynomial-time ranking function exactly when P = P^#P. The set of fibre maxima is in coNP, so their theorem does not apply literally, and the reduction above is a direct proof for our case. Under P = NP the set is in P, and the renumbering is a ranking function in their sense. With the upper bound this gives an equivalence without hypotheses: all renumberings are polynomial-time exactly when P = PP.

### Symmetry outside the budget

Claims 1 and 2 need a single point, dependence on the solution set alone, and determinism. Giving up one of them brings symmetry back.

| Given up | Selector | Gained | Price |
| --- | --- | --- | --- |
| A single point on symmetric instances | choose in canonical coordinates: bring S to a canonical form under variable permutations, choose greedily there, carry the point back | equivariance under all variable permutations wherever the symmetries of S fix a solution | the answer is an orbit elsewhere: 12 of 255 sets for 3 variables, 279 of 65,535 for 4 |
| A single point always | all greatest points of a weak order, for example all solutions with the most true variables | natural for all variable permutations, for all projections in any enumeration, for 1-reproducing connectives and for ∧-connections | set-valued; ∨-connections fail |
| Determinism | a uniformly random solution | natural for all bijections of points and for all maps with fibres of equal size | ∧ and ∨ fail; random bits |
| Dependence on the solution set alone | choice by the syntax of the formula | whatever the syntax supports | not extensional |

**Canonical coordinates.** Two permutations that bring S to its canonical form differ by an automorphism of S. So the point carried back is determined up to the automorphism group of S. On a rigid S it is a single point, and the selector is exactly equivariant there. A refined version chooses among the solutions fixed by all automorphisms when there are any. By Round 9 an equivariant choice exists for S exactly in that case. So the refined selector has all the symmetry that a single-valued answer allows. This is what checking bijections can buy, and it was checked for 3 and 4 variables.

**Rigid sets are the rule.** Counts: 96 of 255 for 3 variables, 43,008 of 65,535 for 4. In general a permutation other than the identity has at most 3·2ⁿ⁻² orbits on the points, so

```latex
\Pr_S\bigl[\,S \text{ has a symmetry}\,\bigr] \;\le\; (n!-1)\cdot 2^{-2^{\,n-2}} ,
```

which is below 0.011 for 6 variables and below 2·10⁻⁶ for 7. Instances from practice are far from random and often have symmetries, so this is a statement about measure only.

**Complexity.** A canonical form of a formula under renaming of variables is definable in the polynomial hierarchy. So the selector in canonical coordinates is polynomial-time if P = NP.

**The price in substitutions.** Made total by taking the first canonising permutation, the selector in canonical coordinates is an ordinary selector, and Claim 2 applies to it. For 2³ → 2² it is natural for 1173 surjections, against the budget of 1701. The increasing projections are among them. It is not given by a linear order on 2³. This is one small case, and it depends on the canonical form chosen.

**Summary.** Inside the type of single-valued extensional selectors there is no magic: the greedy selector is at the maximum, and other selectors of that kind only move the class. Across types there is a real gain: symmetry under all variable permutations, single-valued on all instances that allow it, at the price of orbits on a vanishing fraction of instances and of part of the substitution budget.

## Round 12: self-evaluation, the diagonal and the selector, 1 Dec 2026

Reply to the user's question of 1 Dec 2026, 23:44. Read the code of a formula as an environment. Is there a circuit of polynomial size that evaluates a formula on its own code? Can the selector and a negation then be composed with it? The answer to the first question is yes. The composites are well defined and give no contradiction at any fixed size. The stratified forms of the idea are known theorems.

### The evaluator exists

Fix a coding in which every string w of n bits is a formula φ\_w in the variables x₁, …, xₙ. Strings that are not well formed stand for the constant false. Three maps of cubes:

```latex
\mathrm{ev}_n(w,a) = \varphi_w(a), \qquad \delta_n(w) = \mathrm{ev}_n(w,w), \qquad d_n = \neg\,\delta_n .
```

- Evaluation of a formula on an assignment is in ALOGTIME, which is uniform NC¹ (Buss 1987). So evₙ has circuits of logarithmic depth and polynomial size, and also formulas of polynomial size.
- δₙ is evₙ with both arguments wired to the same n bits. So the self-evaluator is a formula in n variables of size nᶜ for a fixed c.
- For circuits in place of formulas the value problem is complete for P, and polynomial size still holds. Valiant's universal circuits evaluate circuits with s gates using O(s log s) gates (from memory).

### The diagonal at a fixed size

**Claim 1.** dₙ is not φ\_u for any u of n bits.

Proof. dₙ(u) = ¬φ\_u(u). ∎

So the least code of dₙ has more than n bits and at most nᶜ bits. This is Cantor's argument in Lawvere's form: the map w ↦ φ\_w from 2ⁿ to the functions on 2ⁿ is not onto, and the diagonal names a function outside its image. The liar formula, false exactly on the codes of formulas that are true on themselves, would be a code of n bits for dₙ. The claim says there is none.

**Stratification.** The evaluator of level n lives at level nᶜ, as with universe levels. Formulas are a total language, so growth in size is the only way out. A Turing machine has a second way out, divergence or more time, and that gives the hierarchy theorems. The tower is consistent. At level N = nᶜ the formula dₙ depends on the first n of its N variables. On its own code u it returns ¬φ\_v(v), where v is the first n bits of u. No equation of the form x = ¬x arises. The claim holds with or without P = NP.

**Typing.** The identification of codes with environments is what makes δ typable. Typed self-interpreters for total calculi exist: Brown and Palsberg (2016) for Fω. There type checking excludes the diagonal term. Here codes and inputs have the same type on purpose, so Cantor applies in full.

### Three ways to add the selector

Let f be the selector on codes: f(w) is the chosen solution of φ\_w. With codes read as environments, f is an endomap of the cube.

| Composite | What it computes | What follows |
| --- | --- | --- |
| f applied to the formula dₙ | the first code w with φ\_w(w) false | nothing; any contradiction is such a w |
| dₙ∘f, that is w ↦ ¬φ\_f(w)(f(w)) | the diagonal at the chosen solution; an extensional function of w | if it had a code u of n bits, then f(u) ≠ u |
| w ↦ ¬evₙ(w, f(w)) | unsatisfiability of φ\_w; polynomial size if P = NP | no paradox, see below |

Second row: if dₙ∘f = φ\_u, then φ\_u(u) = ¬φ\_f(u)(f(u)). This is contradictory only when f(u) = u.

Third row: a formula of n bits that tests codes of n bits for unsatisfiability would be satisfiable, since contradictions exist, and would say so about itself. This is consistent. Cantor's argument does not exclude it from level n. Only its size does: for standard codings it depends on all n bits, so its code has more than n bits. A formula whose value is the constant "I am unsatisfiable" does not exist at any size, for a reason of parity that has nothing to do with complexity.

None of the three closes the loop. The selector does not shorten the evaluator.

### Where the same three parts work

**Kannan.** Diagonalise against all small circuits at once, and let the selector pick the first function that beats them. Kannan (1982): for each k there is a problem in Σ₂ᵖ ∩ Π₂ᵖ without circuits of size nᵏ. If P = NP the hierarchy is P, so some problem in P has no circuits of size nᵏ, for each k. Sketch under P = NP. Let m be about (k+2)·log₂ n. A truth table T on m variables has polynomially many bits. Call T good if no circuit of size nᵏ computes it. Good tables exist by counting. Goodness is a coNP property of T: every circuit disagrees with T at some point, and the points can be listed. The first good table is found by prefix search with questions in Σ₂ᵖ, in polynomial time if P = NP. The problem that reads T on the first m bits of the input is in P and has no circuits of size nᵏ. The evaluator runs each circuit, the negation is the disagreement, and the selector takes the first good table. The contrapositive: if P has circuits of size nᵏ for one fixed k, then P ≠ NP. Whether it has is open. So the composite turns P = NP into lower bounds, not into a contradiction.

**Refuters.** Negation after the selector is a counterexample finder: ε(¬p) is a point where p fails, if there is one. It is a selection function for ∀. Gutfreund, Shaltiel and Ta-Shma (2007): from the description of an efficient algorithm that fails to solve SAT in the worst case, one can efficiently generate at most three formulas, of increasing lengths, such that the algorithm errs on at least one. The proof gives the solver a formula that says that the solver fails on some formula of length n (from memory). That formula is longer than n. It speaks about shorter formulas, not about itself.

**Indirect diagonalisation.** Assume a fast algorithm for SAT, use it to speed up a simulation, and contradict a hierarchy theorem. This gives time and space lower bounds for SAT (Fortnow; Williams). The limits of its standard form are known (Buss and Williams). From memory.

**Universal search.** Levin's search is an evaluator composed with a selector: run all programs and return the first verified solution. The sentence Λ of the QTH repository puts a negation in front: universal search at the stated level fails on some satisfiable instance below 2ⁿ, for every n.

### Why the bare composite cannot refute P = NP

Two independent reasons.

- Size. Claim 1 does not depend on P versus NP, and the selector does not bring the evaluator back to level n.
- Relativisation. The composite uses the evaluator, the negation and the selector as black boxes. Take formulas with gates for a PSPACE-complete oracle A. Their evaluation is polynomial-time relative to A. Their satisfiability problem is in NP relative to A, which equals P relative to A (Baker, Gill, Solovay 1975). So the selector is polynomial-time relative to A. Everything in Rounds 9 to 11 holds for these formulas too, because it concerns choice functions on sets of points. An argument that uses only these parts cannot produce a contradiction.

A contradiction would need a part that does not relativise. The nearest one met so far is the gap between access to codes and access to values (Royer, Round 9). The map δ is the simplest map that is not extensional: two codes of the same function get different values. The selector is extensional. If P = NP it is polynomial-time on codes, while no procedure with access to values only finds a solution with fewer than 2ⁿ − 1 queries in the worst case. So under P = NP the selector is an extensional operation on codes that is not feasible on values. This is the phenomenon of Royer's theorem in a finite form.

## Round 13: a fixed-point operator from the selector, 2 Dec 2026

Reply to the user's question of 2 Dec 2026, 00:26: can the selector define an extensional fixed-point operator (Bⁿ → Bⁿ) → Bⁿ that works on n-tuples of formulas in n variables? The answer is yes, for a partial operator. It is the selector in another presentation. On monotone tuples it is total and canonical, and there it needs no selector.

### The operator

For a tuple F = (F₁, …, Fₙ) of formulas in x₁, …, xₙ put

```latex
E_F(x) \;=\; \bigwedge_{i=1}^{n} \bigl(x_i \leftrightarrow F_i(x)\bigr), \qquad \operatorname{fix}(F) \;=\; \varepsilon_n\bigl(\{x : F(x) = x\}\bigr).
```

- The formula E\_F has size Σ|Fᵢ| + O(n). Its solutions are the fixed points of F.
- fix(F) depends on F through its set of fixed points only. So the operator is extensional.
- F(fix F) = fix F whenever F has a fixed point. Otherwise fix F is undefined.
- A total operator is impossible: x₁ := ¬x₁ has no fixed point. In categorical terms this is the known clash between fixed-point operators and an object with a negation (Lawvere; Huwig and Poigné 1990).
- A map chosen uniformly has a fixed point with probability 1 − (1 − 2⁻ⁿ)^(2ⁿ), which tends to 1 − 1/e, about 63%. For n = 2 it is 175 of 256 maps.

### It is the selector again

For a formula φ let F\_φ flip x₁ where φ fails and change nothing where φ holds:

```latex
F_\varphi(x) \;=\; \bigl(\,x_1 \leftrightarrow \varphi(x),\; x_2,\; \dots,\; x_n\,\bigr), \qquad \{x : F_\varphi(x) = x\} \;=\; \{x : \varphi(x)\}.
```

- To decide whether a tuple of formulas has a fixed point is NP-complete. A tuple of n functions in n variables is a Boolean network, and this is its steady-state problem, known to be NP-complete.
- fix is polynomial-time on tuples of formulas exactly when P = NP.
- Selectors correspond one to one to the fixed-point operators that depend only on the set of fixed points: ε ↦ ε∘Fix in one direction, fix ↦ (S ↦ fix(F\_S)) in the other.
- An extensional fixed-point operator may use more of F than its fixed points, for example its dynamics. The last section says what that costs.
- The fixed points of F are also the supported models of the logic program with rules xᵢ ← Fᵢ, that is, the models of its completion (from memory).

### Which laws hold

| Law | Statement | Status for fix = ε∘Fix |
| --- | --- | --- |
| Fixed-point identity | F(fix F) = fix F | holds where defined |
| Uniformity | h(fix F) = fix G for h∘F = G∘h, when h reflects fixed points | holds exactly for the h that are natural for ε |
| Symmetry | fix(πFπ⁻¹) = π(fix F) for permutations π of the variables | fails, for every extensional operator |
| Dinaturality | fix(g∘f) = g(fix(f∘g)) | fails, for every operator defined at the identity |
| Bekić | a simultaneous fixed point from nested fixed points | fails |
| Product of selection functions | a simultaneous choice from nested choices | holds |

**Uniformity.** If h∘F = G∘h, then h sends fixed points of F to fixed points of G. Say that h reflects fixed points when Fix F = h⁻¹(Fix G). For such a square the law reads h(ε(h⁻¹S)) = ε(S) with S = Fix G. This is the naturality equation of Round 11. Every nonempty S and every surjection h occur in such a square: take G with fixed points S and values in the image of h elsewhere, and lift it along h, keeping the points over S fixed. So the law holds over h exactly when h is natural for ε. For the greedy selector these are the ordered surjections, and the budget of Round 11 applies unchanged.

**Symmetry.** The toggle x₁ := ¬x₂, x₂ := ¬x₁ commutes with the swap of the two variables. Its fixed points are (T, F) and (F, T), and the swap exchanges them. So no extensional fixed-point operator is invariant under the swap, whatever it uses of F. For two variables the toggle is the only obstruction: 16 maps commute with the swap, and exactly one of them has fixed points none of which the swap fixes.

**Dinaturality.** Take f = g = negation of one bit. Then g∘f and f∘g are the identity, and the law reads p = ¬p for p = fix(id). On 2² the law fails for 7,962 of the 48,616 pairs of maps where it is defined. So fix is not a Conway operator (term from memory).

**Bekić.** For F = (f, g) on A × B the rule takes b(a) = fix g(a, ·) and then a fixed point of a ↦ f(a, b(a)). The inner choice does not know the outer equation, and it can pick the wrong fixed point of g(a, ·). The rule fails for 25 of the 175 maps on 2 × 2 that have a fixed point. The product of selection functions makes the inner choice for the whole predicate, and it agrees with fix on all 175.

### Monotone tuples need no selector

Order Bⁿ componentwise, with F below T. Let F be monotone, for example a tuple of formulas without negation.

- The fixed points form a lattice (Knaster and Tarski). The least is Fⁿ(F, …, F) and the greatest is Fⁿ(T, …, T). So n rounds of evaluation suffice, in polynomial time with no hypothesis.
- The greedy selector with T above F returns the greatest fixed point. With F above T it returns the least. Checked for all monotone tuples with n = 2 and 3 (36 and 8000) and for 20,000 random ones with n = 4.
- For the least fixed point on monotone maps all the laws hold: dinaturality, Bekić, and uniformity for every map h that preserves all-false, since h(Fᵏ(⊥)) = Gᵏ(⊥). The map h need not be monotone. Dually for the greatest fixed point and maps that preserve all-true. Variable permutations are among them, so symmetry is full.
- This does not contradict the budget of Round 11. The budget needs every set S as an instance. The fixed points of a monotone map have a greatest element, which every symmetry of the map fixes. Restricting the instances is a third way to gain symmetry, next to changing the type of the selector. It is the Horn case of Round 10.

In terms of recursion theory: the first recursion theorem survives in the Boolean world, because monotone operators have least fixed points found by iteration. The second does not. Formulas are total, and a transformer of codes such as negation has no fixed point, literal or semantic (Round 12). The selector gives a partial substitute. A literal fixed point F(w) = w is an NP search. A semantic one, with F(w) equivalent to w as formulas, is a Σ₂ᵖ search. Both are polynomial-time if P = NP, and both succeed only when a fixed point exists.

### Three notions of fixed point, three classes

| Notion | Defined when | Cost on tuples of formulas | Logic on ordered structures |
| --- | --- | --- | --- |
| Least fixed point of a monotone tuple | always | P: n rounds | least fixed-point logic = P |
| Some fixed point of any tuple, chosen by the selector | a fixed point exists | an NP search | existential second-order logic = NP |
| Limit of the iteration from a start point | the orbit reaches a fixed point | PSPACE-complete (from memory) | partial fixed-point logic = PSPACE |

Abiteboul and Vianu (1991): the least and the partial fixed-point logics coincide on all finite structures exactly when P = PSPACE. The middle row is the operator of this round. It lies between the two classical operators.

Choices that use the dynamics of F, such as the fixed point reached from a given start or the one with the largest basin, are extensional and use more than the set of fixed points. They cost polynomial space. P = NP is not known to make them cheap.

## Round 14: feasible functionals, types for the selector, and the phase transition, 2 Dec 2026

Reply to three questions of 2 Dec 2026, 01:18. First: what are the feasible functionals, and what naturality do they admit? Second: how does the selector look in an ICC presentation, and is there a dependently typed form? Third, true or false: the hardest part for a feasible selector lies just above the satisfiability threshold of random formulas, and a continuity argument might show that consistent choices of witnesses cannot be kept there.

Short answers. The feasible functionals are those computed with polynomially many queries to the function argument, and the selector is not one of them, with no hypothesis. The type that takes a function is the black-box type, where the answer is known; P versus NP appears only when the argument is syntax. The third claim is false as stated and has a true core.

### What the feasible functionals are

Definition (Mehlhorn 1976; Cook and Urquhart; Kapron and Cook 1996). A functional F(f, x) of type 2 is basic feasible if an oracle Turing machine computes it in time P(|f|, |x|) for a second-order polynomial P. Here |f|(n) is the greatest length of f(y) over the y of length at most n.

In our setting the function argument is a predicate p on the cube 2ⁿ. Its values are bits, so the bound is a polynomial in n.

- A feasible functional of type (2ⁿ → B) → B or (2ⁿ → B) → 2ⁿ is a decision tree of polynomial depth over the 2ⁿ values of p, with polynomial-time bookkeeping.
- It is extensional by construction. It sees values only.
- It is continuous with a polynomial modulus: F(p) is fixed by the values of p at the polynomially many points that are asked.
- The class is closed under composition and λ-abstraction, and under substitution: if g is a polynomial-time map of cubes and F is feasible, so is p ↦ F(p∘g).

The selector is not feasible in this sense. To find a point where p holds takes 2ⁿ − 1 queries in the worst case: while two points are unasked and all answers were false, no answer is safe. This holds whether or not P = NP. Checked: 1, 3, 7, 15 queries for 2, 4, 8, 16 points.

### Two meanings of feasible

| Notion | The argument is given as | Feasible selector |
| --- | --- | --- |
| Basic feasible functional | values, through an oracle | none, with no hypothesis |
| Polynomial-time effective operation | a program or a formula; the output depends on its meaning only | exists exactly when P = NP |

Royer (1997) compared the two. If P = NP, the polynomial-time effective operations are strictly more powerful than the basic feasible functionals. If the machine may watch the computations of its argument but not read its text, the two notions have the same power. The greedy selector on formulas is the canonical witness of the first statement. So P versus NP lies in the gap between access to the text and access to the values, the gap named at the end of Round 12. Whether P ≠ NP implies the feasible form of the theorem of Kreisel, Lacombe and Shoenfield is not known to us.

### What naturality the feasible functionals admit

A family of decision functionals Dₙ is natural for a map g from 2ⁿ to 2ᵐ when Dₙ(q∘g) = D\_m(q) for all q. For a bijection θ of one cube this is invariance: D(q∘θ) = D(q).

- Point evaluations. D(p) = p(aₙ) is natural for g exactly when g(aₙ) = a\_m. For a = all-true these are the maps that preserve all-true, the class of Round 11 for connectives.
- Variable permutations. Invariance is affordable. p(T, …, T) uses one query. The majority of p over the n points with one true variable uses n queries. This group is not transitive on the points.
- Groups that are transitive on the 2ⁿ points, for example all negations of variables. Invariance is not affordable. Sun (2006): a nonconstant function of N bits that is invariant under a transitive group has block sensitivity at least N^(1/3). So a nonconstant invariant D needs at least 2^(n/3) queries. Rivest and Vuillemin (1976): if moreover D(all-false) ≠ D(all-true) and N is a prime power, then D needs all N queries. Here N = 2ⁿ.
- Checked for 4 points (all invariant functionals for two transitive groups) and for 8 points (a sample of 242): every nonconstant invariant functional examined needs all queries.

So in the black-box world the trade is sharp. Polynomially many queries exclude every symmetry group that is transitive on the points. The quantifiers ∃ and ∀ and all counting functionals are invariant under all bijections and need all queries.

For operations on formulas the naturality is that of Rounds 9 to 11, because such an operation with the selector property is an extensional selector.

### Types for the selector

The type ((Vars → B) → B) → Vars → B is the type of selection functions over environments. A term of this type can only apply its argument. In a calculus that is sound for polynomial time at this type, the term makes polynomially many calls, and by the count above it is not a selector. Calculi that capture exactly the basic feasible functionals exist, for example the tiered language of Hainry, Kapron, Marion and Péchoux. So this type is where the answer is known. It is not the type of the P versus NP question.

The type that carries the question takes syntax:

```latex
\mathrm{sel} : \Pi\, n.\ \mathrm{Formula}\; n \to \mathrm{Vec}\;\mathrm{Bool}\; n, \qquad
\mathrm{spec} : \mathrm{eval}\,\varphi\, e = \mathrm{true} \;\to\; \mathrm{eval}\,\varphi\,(\mathrm{sel}\; n\; \varphi) = \mathrm{true}.
```

- In a calculus complete for polynomial time, a term sel that satisfies spec exists exactly when P = NP.
- Extensionality is then a proof obligation: eval φ = eval ψ implies sel φ = sel ψ. It says that sel factors through formulas modulo equivalence. That quotient has the same elements as Vec Bool n → Bool but not the same measure of size, and the time bound refers to the size of the formula given.
- Dependent types. The black-box type Π n. ((Fin n → Bool) → Bool) → Fin n → Bool is well formed in any dependent type theory. In Martin-Löf type theory it has a correct inhabitant by exhaustive search. Atkey (2024) combines dependent types with linear type systems that capture polynomial time, with arbitrary computation in types. In a theory of that kind the black-box type has no correct inhabitant. The syntactic type together with spec has one exactly when some polynomial-time solver is correct and the theory proves it. Correctness of a clocked solver is a Π₁ statement (Round 8). The distance between true and provable at this point is where the independence hypothesis would act.
- A correction to the question. Fin n → Bool is Vec Bool n. So the type is (Vec Bool n → Bool) → Vec Bool n. The type Vec (Fin n) n is Fin n → Fin n, the maps of the set of variables to itself.

Naturality in n. The type is a contravariant functor of the set of variables. For σ from V to W the naturality equation is

```latex
\mathrm{sel}_V(q) \;=\; \mathrm{sel}_W\bigl(\lambda e.\ q(e\circ\sigma)\bigr)\circ\sigma ,
```

which is the equation of Round 11 for the cube map e ↦ e∘σ. A term defined by recursion on n sees Fin n through zero and successor, and the greedy selector is natural exactly for the order-preserving injections. If one quantifies over finite types instead, Π V : FinSet in a univalent theory, every term is invariant under all bijections of V. Then no term satisfies spec, feasible or not. This is the example x₁ ⊕ x₂ of Round 9, the failure of choice over the groupoid of finite sets. In the language of species, the selector is a morphism over linear orders and not over finite sets and bijections.

### The phase transition: false as stated, with a true core

| Part of the claim | Verdict | Reason |
| --- | --- | --- |
| Search is hardest just above the threshold | false | above the threshold there is nothing to find, with high probability; search is believed hard below it, between the algorithmic and the satisfiability thresholds |
| The rare satisfiable formulas above the threshold are the hard ones | false at high density | a random satisfiable formula with clause ratio above a constant has one cluster of solutions, and a polynomial-time algorithm finds one with high probability (Coja-Oghlan, Krivelevich, Vilenchik 2007) |
| What is hard above the threshold | another task | to certify unsatisfiability; this is about proofs, not selectors (from memory) |
| Naturality gets harder as witnesses dwindle | false in our framework | with one witness there is no choice; all selectors agree and the equation of Round 11 holds for every map; the obstruction and the budget come from many symmetric witnesses |
| Consistent choices cannot be kept as clauses are added | false | consistency under restriction is the condition of Round 9 that characterises linear orders; the greedy selector keeps it down to the last witness |
| A continuity argument exists | true, for restricted classes | the overlap gap property |

**Numbers for large k** (Bresler and Huang 2021). Satisfying assignments exist up to clause density about 2ᵏ ln 2. The best known polynomial-time algorithm works up to about 2ᵏ ln k / k. Low-degree polynomial algorithms fail from about 4.911 · 2ᵏ ln k / k. The proof uses an overlap gap property: solutions of related instances are either close or far, and a stable algorithm would have to cross the gap along an interpolation between instances.

**What that argument proves.** It excludes algorithms whose output is insensitive to small changes of the input (Gamarnik 2021). Its conclusion for a feasible selector is that the selector must be unstable. It does not exclude polynomial time: random XOR-SAT has the same disconnected geometry and is solved by Gaussian elimination.

**Unique witnesses.** Valiant and Vazirani: random parity constraints thin the witnesses to exactly one with probability at least 1/(8n) (from memory). So instances with one witness are as hard as all instances, under randomised reductions. The difficulty that remains when choice has gone is the difficulty of finding, that is, of passing from text to values.

**The black-box reading.** For functionals with access to values only the claim is true, and it is a theorem. With a fraction μ of witnesses, search needs about 1/μ queries, by a continuity argument: the finite modulus. This is the oracle argument of Baker, Gill and Solovay in another form. What is missing is a transfer to algorithms that read the formula, and no relativising argument supplies it (Round 12).

**Worst case and average case.** Hardness of random formulas is a separate conjecture. The refuters of Round 12 produce hard instances for a given solver by self-reference, not by statistics.

## Round 15: the cost of sameness, 5 Dec 2026

Reply to the user's message of 5 Dec 2026, 15:19, after a break of three days. The message asks for a refresher. It asks for the complexity-theoretic analogue of an earlier remark: in arithmetic, a theory respects all changes of machine representation exactly when it proves all true Π₁ sentences. It then states four points about equivalence certificates and extensional selectors.

### Where the inquiry stands

- The question: is P versus NP decided by ZFC? The user's null hypothesis is that P ≠ NP is true and independent, of Π₁ type. Our credence in independence is 4 to 7 percent.
- Rounds 1 to 4. No strong argument either way. The hypothesis split into stratified and threshold forms. A change of presentation matters only if its equivalence with the standard one is an unprovable Π₁ fact.
- QTH, 30 Nov. A machine with 174 states halts exactly when a Π₁ bound Λ on Levin's search fails. Λ implies P ≠ NP. We reproduced the Lean check on Linux.
- Rounds 9 to 11. The extensional selector that P = NP would give has no symmetry under any bijection. There is a budget of one natural map per partition, and the greedy selector attains it.
- Rounds 12 and 13. Self-evaluation and fixed points. The diagonal is stratified by size, and the bare argument relativises.
- Round 14. Feasible functionals are trees with polynomially many queries. The selector is not one. P versus NP lies between access to text and access to values.

### The arithmetical statement

Let M and M′ range over clocked machines, and write M ≡ M′ for ∀x M(x) = M′(x). Let P range over formulas about the function computed, not about the code.

```latex
\bigl(\text{for all } P \text{ and all } M \equiv M':\;\; T \vdash P(M) \leftrightarrow P(M')\bigr)
\;\iff\; T \vdash \sigma \ \text{ for every true } \Pi_1 \text{ sentence } \sigma .
```

From left to right, take P(F) to be F ≡ M. From right to left, M ≡ M′ is a Π₁ sentence. Every Π₁ sentence has the form M ≡ 0 for a machine M that checks computation histories in linear time. So sameness is Π₁-complete already for linear-time machines, and no consistent axiomatised theory respects all of it. This restates Round 2: a presentation differs only when its equivalence is an unprovable Π₁ fact.

### The analogue for circuits

|  | Arithmetic | Circuits |
| --- | --- | --- |
| Objects | clocked machines | circuits with n inputs and size s |
| Sameness | Π₁-complete | coNP-complete |
| Difference | an input: Σ₁ | an input of n bits: NP |
| Certifier | a sound axiomatised theory T | a proof system in the sense of Cook and Reckhow |
| Certifies all sameness | impossible (Gödel) | with short proofs exactly when NP = coNP; open |
| Decides sameness | impossible | exactly when P = NP |
| Own consistency | T does not prove Con(T) | T proves that it has no contradiction of length n, by proofs of polynomial length (Pudlák) |
| A strongest certifier | none: T + Con(T) is stronger | open: the problem of optimal proof systems |
| Best search on the positive side | not applicable | Levin's search for witnesses, optimal up to a constant |
| Best decision on the negative side | not applicable | exists exactly when a p-optimal proof system exists (Krajíček and Pudlák 1989) |

Three remarks.

- Once an equivalence has a short proof, invariance of every context is cheap. In a Frege system the replacement of equivalents costs a polynomial (from memory). The whole cost sits in proving the equivalence.
- A Frege proof of C ↔ C′ is in effect a conversion between two terms in the equational theory of Boolean algebras (from memory). Read this way, NP ≠ coNP says that equal terms can be far apart in every calculus.
- The analogue of Rice's theorem: every nontrivial counting property of circuits is UP-hard (Borchert and Stephan, Round 9). Properties decided from few values, such as the value at all-false, are extensional and easy. Round 14 gave the black-box form of the same line.

### Certificates of equivalence

| Certificate that C ≡ C′ | Cost | Status |
| --- | --- | --- |
| Truth table | 2ⁿ · poly(s) | trivial |
| Proof, deterministic verifier | polynomial for all pairs exactly when NP = coNP | open; the hypothesis NSETH says nothing much better than 2ⁿ for k-CNF as k grows |
| Proof, randomised verifier | about 2^(n/2) for counting the solutions of a formula; cⁿ with c < 2 for circuits of sublinear depth | theorem (Williams 2016) |
| Interactive proof | polynomial | theorem (Lund, Fortnow, Karloff, Nisan; from memory) |
| Certificate that C ≢ C′ | n bits | trivial |

For the strong proof systems, Frege and extended Frege, no superpolynomial lower bound is known.

### The (f, g) space

The question: consider algorithms of time f modulo equivalence certificates of cost g. Three readings.

**Uniform.** Machines with clock f, sameness on all inputs. Sameness is Π₁-complete for every f from linear time up. So the coordinate f is flat. The coordinate g is the strength of the theory that certifies. Provable sameness in T is a recursively enumerable relation, strictly finer than true sameness. It grows with T and never reaches it. There is no recursive bound on the length of proofs.

**Per length.** Machines with clock f, sameness on the inputs of length n. The statement is a tautology of size polynomial in f(n). So f is absorbed, and the space is that of propositional proof complexity: g against the size of the tautology. Sameness provable in a bounded arithmetic gives proofs of polynomial size in the matching proof system. The frontier is NP versus coNP, and beyond it the problem of optimal proof systems.

**By representation.** Here the shape is not flat.

| Representation | Sameness | Remark |
| --- | --- | --- |
| Ordered decision diagrams with a fixed order | linear time | canonical form; exponential size for some functions |
| Deterministic finite automata | polynomial time | the minimal automaton is canonical |
| Arithmetic circuits | randomised polynomial time | identity testing |
| DNF, CNF, formulas, circuits | coNP-complete |  |
| Nondeterministic automata, regular expressions | PSPACE-complete |  |
| Deterministic pushdown automata | decidable |  |
| Context-free grammars, clocked machines | Π₁-complete |  |

The table is from memory. The knowledge compilation map of Darwiche and Marquis (2002) charts the Boolean part: representation languages by succinctness against the queries that stay polynomial. Sameness is free where a canonical form exists, and canonical forms cost size.

### The four points

**Point 1.** As written, with P ≠ NP, it does not follow. The reduction p ≡ q iff p ⊕ q is unsatisfiable puts equivalence in coNP. P = NP gives a polynomial-time decision of equivalence, and then no certificate is needed. NP = coNP gives short certificates. P ≠ NP gives neither. A witness for SAT certifies difference, not sameness.

**Point 2.** Three corrections.

- A selector decides equivalence by one call on p ⊕ q and one evaluation. Extensionality plays no part: any selector does this. Checked with a selector that is not given by an order.
- Equal answers are not a witness of equivalence. A selector is an invariant with very large fibres. In the check, 112 of 395 pairs of random DNF formulas had the same answer and were not equivalent.
- The reduction needs a domain closed under ⊕. Without closure the two resources separate in both directions.

| Domain | Extensional selection | Equivalence |
| --- | --- | --- |
| DNF formulas | polynomial time: the best of the greatest points of the terms | coNP-complete |
| Monotone formulas | trivial: all-true | coNP-complete (from memory) |
| The formulas f(x) = y for a one-way permutation f | inversion of f | trivial: compare y |
| Domains closed under ⊕ and under fixing variables | one degree with satisfiability | the same degree |

What is true in point 2: with closure under blocking clauses, an extensional selector lists the solutions in a canonical order. That list is a complete invariant. So on instances with few solutions an extensional selector does bound equivalence.

Extensionality has a price of its own. The greedy answer is complete for FP^NP (Krentel, Round 9), above plain search. With random parity constraints one gets an extensional randomised selector with parallel queries (Valiant and Vazirani; from memory).

**Point 3.** The diagonalisation exists in three forms.

- Uniform. It works and is Gödel's. For each T the machine that searches for a T-proof of 0 = 1 equals the zero machine, and T cannot certify that.
- Finite. Against deciders it is P ≠ NP. Against proof systems it is NP ≠ coNP.
- Finite, by the Gödel route. It stalls. The finite consistency statements of T have short proofs in T itself. This is the stratification of Round 12 in another form. The surviving conjecture concerns a theory sufficiently weaker than T: that it has no short proofs of the finite consistency of T. This would imply P ≠ NP and more. In its non-uniform form it is equivalent to the absence of an optimal proof system for tautologies.

So the absence of a uniform bound within the class has a precise finite form: no optimal proof system, or, for algorithms, no almost optimal decision procedure for tautologies. In arithmetic the absence of a strongest certifier is a theorem. In the finite domain it is open.

**Point 4.** Agreed, with a sharper reading. The price of intensionality is the cost of sameness. It is paid in size where canonical forms exist. It is paid in proof length for formulas and circuits. For clocked machines it cannot be paid. Selectors sit downstream of it on closed domains and are independent of it elsewhere.

### What coheres, and one probe

- The invariant to study is the cost of sameness, not the selector.
- Levin's search makes the positive side universal. That is what allowed the Π₁ sentence Λ. On the negative side a universal certifier exists only if a p-optimal proof system does. So Λ has a twin for equivalence only relative to a fixed proof system.
- A possible probe. Fix a concrete strong system: extended Frege, or a formal system such as ZFC read as a proof system. Write the Π₁ sentence that for every n some pair of equal circuits of size at most n has no proof of equality of size at most g(n). For extended Frege its truth would be a major lower bound, and it is still weaker than NP ≠ coNP.

## Round 16: Friedman's sentences among the small machines, 5 Dec 2026

Reply to the user's question of 5 Dec 2026, 15:42: where do Friedman's short Π₁ incompleteness sentences land in the Busy Beaver hierarchy, and is a machine with a very small number of states conceivable for one of them, as for Goldbach?

Short answer. They land high. The one machine built from a Friedman Π₁ sentence has 7910 states. Everything smaller searches for proofs directly, and that line stands at 173 states for ZF since 3 Dec 2026. A very small machine is conceivable for independence in general. It is not in sight for a Friedman sentence. Friedman's Π₂ statements are a different matter: their kind is already at a few dozen states in the beeping hierarchy.

### The numbers

All machines have two symbols and start on the blank tape. Halting machines express Π₁ statements. Beeping machines express Π₂ statements: the statement holds when the machine beeps infinitely often.

| Statement | Class | States | Note |
| --- | --- | --- | --- |
| Erdős: 2ⁿ has a digit 2 in base 3 for n > 8 | Π₁ | 15 | Stérin and Woods |
| Goldbach | Π₁ | 25 | checked in Lean |
| Riemann hypothesis | Π₁ | 744 |  |
| Friedman's sentence on order-invariant graphs | Π₁ | 7910 | Yedidia and Aaronson 2016; its equivalence with the consistency of SRP has no published proof |
| Consistency of ZF, by proof search | Π₁ | 173 | 3 Dec 2026 |
| Consistency of NF, by proof search | Π₁ | 159 | a calculus of combinators with three nonlogical primitives |
| ZFC with arbitrarily large subtle cardinals | Π₁ | 493 | Feb 2026; uses a short set-theoretic proposition of Friedman as an axiom |
| Λ of the QTH repository | Π₁ | 174 |  |
| Twin primes | Π₂ | 18, beeping | not a halting statement |
| A statement independent of PA | Π₂ | 26 or 27, beeping | 29 Nov 2026 |
| A statement independent of Π¹₁-CA + BI | Π₂ | 59, beeping | 30 Nov 2026; a hydra game |

The bound for ZF fell quickly: 432 (Aug 2025), 335, 254, 230, 215 (Oct 2026), 209, 192 (21 Nov), 191 and 186 (30 Nov), 185 (1 Dec), 180 (2 Dec), 173 (3 Dec). The recent machines were produced with AI systems and checked in Rocq or Lean, according to the wiki.

### Where Friedman's sentences are

- His explicit Π₁ sentence was the route to the first machine in 2016. It was not used again. A program for it must handle tuples of rationals, order invariance and bounds such as (8knr)!. A search for proofs in a lean calculus is shorter.
- His short set-theoretic propositions serve as compact axioms for large cardinals. That is their present use among these machines.
- His finite forms of Kruskal's theorem are Π₂ (from memory). Statements of that kind belong to the beeping hierarchy, where machines with 26 to 59 states already pass PA and Π¹₁-CA + BI. Those machines encode hydra games, not Friedman's statements about trees.

### Is a very small machine conceivable?

- The floor is 6 states: the value of BB(5) is proved in Rocq. The open cases with 6 states are of Collatz type, such as Antihydra.
- Aaronson conjectured in 2020 that ZF fails at 20 states and PA at 10. In 2025 he mused about 7, 8 or 9.
- A count of information. A machine with n states carries about 2n(2 + log₂(n+1)) bits. That is about 58 bits for 6 states, 335 for 25, and 3270 for 173. A designed machine must fit a whole proof search, or an equivalent, in that budget. Friedman's sentences do not fit a small budget. A machine found in the wild could.
- So the designed route to small machines goes through logical sentences in lean calculi, not through combinatorial sentences. Shortness for a mathematician and shortness in states are different measures.

### Consequence for the QTH statement

By the wiki's count the bound for ZF is 173 since 3 Dec 2026, one below the 174 states of the QTH machine. A machine with 174 states can contain the machine with 173. So, given the consistency of ZF, ZFC proves no bound on S(174), whatever the status of Λ.

- The third case of the QTH trichotomy keeps its truth and loses its news: its consequence now holds outright.
- The sentence that the previous best bound was 192 was right on 29 Nov and is now out of date.
- What the result still has: a Lean proof that a machine with 174 states halts exactly when Λ fails, and that Λ implies P ≠ NP. That is a small machine for a natural Π₁ sentence of complexity theory.
- The margin is one state. The convention for counting the halting state should be checked on both sides.
- The QTH machine reused rows of the 192-state engine. The newer engines may shorten it.

## Round 17: why proof search is small, and what follows for the design, 5 Dec 2026

Reply to four questions of 5 Dec 2026, 16:35. How can a Friedman sentence cost more states than ZFC? Do the current machines encode the axioms as sentences or parse trees? What does the first-order calculus cost? Is there a tiny natural combinatorial problem that gives a Π₁ bound on the consistency of ZFC?

### What the count measures

States pay for distinct routines, that is, for control flow. They do not pay for the size of the objects on the tape or for the depth of the search.

- In the 192-state machine for ZF the finite control is a register-machine engine of 37 states and a decoder of 155 states. The decoder has about one state per distinct subtree of the program tree, of which there are 167. The unfolded program has 4,341 instruction sites and 174 distinct subtrees. These figures are from the audit note in the QTH repository.
- So a long program made of few distinct pieces is cheap, and each new kind of operation is expensive.

### The intuition was the published premise in 2016

- Yedidia and Aaronson chose Friedman's sentence because they expected a direct proof search to need a huge number of states: its program must handle the axioms and the inference rules of first-order logic.
- Within days a direct search by O'Rear had 5349 states, then 1919, and later 748.
- The comparison of 7910 with 173 is confounded. The direct line was optimised for ten years, first with better compilers and then by search. The Friedman program was never ported: the NQL compiler has no lists, and its README gives that as the reason.

### How the proof-search machines avoid syntax

From O'Rear's notes in the NQL source and from the QTH notes on the 192-state machine.

| Expected cost | What the machines do |
| --- | --- |
| Derivation trees | None. A proof is a number, read as a word of commands that act on a stack of theorems |
| Parse trees and a parser | A formula is a number built by Cantor pairing from four or five constructors. Nothing is parsed |
| Checking of formulas and proofs | Nothing is rejected. A step that does not apply pushes a harmless theorem |
| Free variables and substitution | The logic follows Tarski's system S2, which needs neither notion |
| The many axioms of set theory | One scheme, built by a fixed chain of pairings; O'Rear's version adds power set and union. Regularity, choice and extensionality are dropped, because they do not change the consistency strength |
| Recognising a contradiction | The formula x₀ ∈ x₀ has code 1. The machine halts when code 1 is derived |

O'Rear states the rule: the state count depends strongly on the logic and much less on the length of the axioms. So complexity is moved out of side conditions and into axioms.

The 192-state machine: formulas with four constructors (implication, membership, quantifier, equality); seven axiom heads; one scheme of set existence; modus ponens and generalisation. The candidates n = 2, 3, … are decoded by unpairing into words over three commands.

### What the first-order calculus costs

- In the 192-state machine about 155 states are the program, and the program is the calculus. The engine would serve any register program.
- The 173-state machine was cut from the 192-state one, by its own description.
- A calculus without variables. The NF machines search for an inconsistency in a calculus of combinators with application, one constant and one binary function, under six axioms. They stand at 159 states. The theories differ, so the gap of 14 states to ZF is not a clean measure of the cost of quantifiers.
- The QTH machine contains no logic. It took 36 engine states from the 192-state machine and runs its own program.

### What a Friedman sentence would need

Lists and finite sets of tuples of rationals. Comparison of order types. An enumeration of all order-invariant graphs. A search for free sets with the reduction and shift conditions. Bounds with factorials. Each is a routine of its own. That is more distinct control flow than two inference rules and a dozen builders. Our guess for a modern machine is several hundred to a few thousand states. It is only a guess.

### A tiny natural combinatorial Π₁ bound on Con(ZFC)?

We read the question as: a Π₁ sentence of natural combinatorial form that implies Con(ZFC) over a weak base. None is known that is tiny, and there is a reason.

| Source of natural independence | Form | Reach | Size as a machine |
| --- | --- | --- | --- |
| Ordinal analysis: hydras, Goodstein, Kruskal, matrix systems | Π₂ | with proofs, up to about Π¹₁-CA + BI; nothing near ZFC, which has no ordinal analysis | tiny: 26 to 59 states, beeping |
| Large-cardinal combinatorics: Friedman | Π₁ | past ZFC | heavy |
| Proof search in a lean calculus | Π₁ | any theory | 159 to 173 states; logical, not combinatorial |

- The closest tiny candidate is the Laver tables. The rule is p ⋆ 1 = p + 1 modulo 2ⁿ with left self-distributivity. The statement is that the periods of the first rows are unbounded. Every known proof uses the axiom I3. Primitive recursive arithmetic does not prove it. But the statement is Π₂, it is not known to be unprovable in ZFC, and it is not known to imply any consistency statement. So it is a candidate for independence, not a bound.
- If an instance of a universal combinatorial problem counts, the answer is yes and concrete. The tiling problem for the tile set of a ZF machine is equivalent to the consistency of ZF. Underivability of one equation in the six-axiom calculus of combinators bounds the consistency of NF. These are the proof search in another notation.
- For λ-calculus the analogue is a closed term whose lack of a normal form is equivalent to Con(ZF). The table of the Busy Beaver function for λ-calculus that we found has no such entry. Map theory (Grue), an equational theory over λ-terms with the strength of ZFC, would be a natural calculus to try (from memory).

### Consequences for the design of the probe

1. Pay for control flow only. Choose the calculus with the fewest rules and no side conditions, and put the complexity into data.
2. Make every command total. A step that does not apply must be harmless, not rejected.
3. Length is a new issue that the consistency machines never had. A sentence about proof length needs a coding in which length is additive. Cantor pairing is not: a list of k items has a code of about 2ᵏ bits (5, 9, 16, 31, 61, …, 7569 bits for k = 1 to 12). Balanced trees are harmless, with about 3.5 bits per leaf. So the bound must be on the number of commands and on the size of their parameters, not on the code of the proof.
4. Hence a calculus whose commands take small indices, not formulas. A candidate is extended Frege, or extended resolution, in a normal form where every line has constant size over extension variables and each new variable is defined from two earlier ones. Proof length is then the number of commands. That this normal form is polynomially equivalent to extended Frege is a standard argument, to be checked in the specification.
5. Lean as referee has a known trap for consistency statements. Its usual axioms prove Con(ZFC), so an equivalence of halting with the inconsistency of ZFC proves little there (Glazer). The sentence of the probe is not decided by Lean, so its equivalence theorem would not be empty. The same held for Λ.

## Round 18: what a solver certifies, extensionality on codes, bands, and the cubical question, 6 Dec 2026

Reply to the user's message of 6 Dec 2026, 17:49. Verdicts first.

- A polynomial-time solver gives polynomial certificates of equivalence, uniform in the strongest sense: all are instances of one schema per length. They are proofs in extended Frege only if the solver's correctness is feasibly provable.
- NP = coNP gives the type of a selector-or-refuter. P = NP gives the term. One oracle separates the two.
- The coherence idea is a theorem on function space and an open hypothesis on codes. The hypothesis is strictly stronger than P ≠ NP relative to an oracle.
- The band observation is numerically right for QTH v1. It has no bearing on the null hypothesis in either direction.
- The cubical question has a complete answer: both structures are present, on different objects.

### 1. Decision, counter-witness, proof

Three objects must be kept apart. Write Diff(p, q) for the set of assignments where p and q differ.

| Object | Specification | In polynomial time iff | Certifies itself? |
| --- | --- | --- | --- |
| Decider D(p, q) | says equal or different | P = NP | no |
| Counter-witness W(p, q) | lands in Diff(p, q) whenever it is non-empty | P = NP; as circuits, NP ⊆ P/poly | a difference yes, equality no |
| Proof system V(p, q, π) | sound, complete, a short π for every equivalent pair | NP = coNP | yes |
| Proof system with proof search | as above, π computed from (p, q) | P = NP | yes |

So the answer to the circuit question is yes. Under P = NP a circuit maps the two encodings to a point of Diff(p, q), and equivalence is decided by evaluating both formulas there. The output certifies equivalence only to someone who trusts the circuit.

A proof removes the trust. It has two parts: the run w of the solver on (p, q), and a proof that the solver is sound. Soundness of a fixed clocked solver D is a Π₁ sentence. Its propositional translation is one tautology per length:

```latex
\tau_n(p, q, w, a) \;:=\; \mathrm{Run}_D(p, q, w) \wedge \mathrm{out}(w) = \mathsf{equal} \;\rightarrow\; \bigl(p(a) \leftrightarrow q(a)\bigr)
```

Every certificate of equivalence is τₙ with p, q and w plugged in. This is the combinatorial object behind the selector on the code side: the family τₙ, or the Π₁ sentence that all τₙ are tautologies.

| Proof system | Short proofs of all equivalences, given a polynomial-time solver D? |
| --- | --- |
| "run D" | yes, trivially; sound only if D is |
| extended Frege plus the τₙ as axiom schemes | yes, and the proofs are computed in polynomial time |
| extended Frege | yes if PV or S¹₂ proves D sound (Cook 1975; Krajíček–Pudlák 1989); otherwise not known |
| Frege, the system closest to step-by-step rewriting of p into q | not known even then |

The certificates are uniform in four senses. One algorithm outputs them. They are substitution instances of one schema per length. The counter-witness can be made extensional, as the least element of Diff(p, q). The fourth sense, commuting with substitutions, splits. Proofs pull back along substitutions for free, because Frege systems are schematic. Witnesses push forward, and a selector that commutes with substitution is exactly the naturality of Round 11, with its budget. So naturality constrains the ∃ side only, and unconditionally.

Two cautions. The figure 2ⁿ for equivalence is the black-box count; nothing like it is known for formulas given as text. And short proofs do not give a way to find them: extended Frege is not automatable under cryptographic assumptions (Krajíček–Pudlák 1998), and resolution is NP-hard to automate (Atserias–Müller 2019).

### 2. Coherence and topology

**Where the idea is a theorem.** For functionals that see only the function, topology is query complexity. The selector needs 2ⁿ − 1 queries (Round 14). Evasiveness proofs use fixed points on simplicial complexes (Kahn–Saks–Sturtevant 1984).

**Why that cannot be the whole argument.** As an object on function space the extensional selector is trivial: take the least solution. It exists in every relativized world, including those with P = NP. No property of that object alone refutes its feasibility. The content is in the map from codes.

**The statement on codes.** Call a functional on circuits extensional if it depends only on the function computed. Call it polynomially continuous if a polynomial-time machine computes it from n, the size, and queries to the function. The feasible Kreisel–Lacombe–Shoenfield hypothesis, FKLS, says: every total polynomial-time extensional functional on circuits is polynomially continuous. This is the precise form of "polynomial-time selection would violate coherence". The formulation is this document's.

| Statement | Status |
| --- | --- |
| FKLS implies P ≠ NP, P ≠ ⊕P, and that no non-trivial counting property of circuits is in P | immediate; each needs at least 2ⁿ⁻¹ queries |
| P ≠ UP implies FKLS for counting properties | Borchert–Stephan 2000 |
| P ≠ NP implies FKLS | fails relative to the oracle of Beigel–Buhrman–Fortnow, where P = ⊕P and NP = EXP |
| FKLS for partial functionals | fails if one-way functions exist: Barak et al. 2001 extract by feeding a circuit its own code |
| FKLS for DNF or OBDD codes | false: emptiness is read off the code and needs 2ⁿ queries |
| the same question with access to computations but not to text | continuity holds (Royer 1997, Round 14) |

So the hypothesis is a Rice theorem for circuits. It is stronger than P ≠ NP. In the oracle world above, a maximally discontinuous extensional functional, the parity of the number of solutions, is easy while SAT is hard. Discontinuity is not what is hard.

**Isolation.** By Valiant–Vazirani, circuits that find the witness when there is exactly one yield circuits for SAT. On such instances every selector agrees, and extensionality and naturality hold vacuously. So for circuits, coherence among the witnesses of one instance is not where the difficulty is. For uniform deterministic algorithms the same holds if RP = P. The Beigel–Buhrman–Fortnow world is the exception: there P = UP, so all the difficulty of SAT is in choosing deterministically among many witnesses.

**"The threshold of sparse satisfiers"** has two readings. For random k-SAT near the satisfiability threshold the claim was examined in Round 14 and is false as stated. For worst-case instances with few witnesses it is right, by isolation, and it removes the choice that a coherence argument needs.

**A coherence method with a proved limit.** Ó Conghaile's cohomological k-consistency (2022) tests whether local solutions glue, using sheaf cohomology in the style of Abramsky. Lichter and Pago (2025) proved that for every fixed k it fails on an NP-complete template, and that it does solve their hard tractable example. Whether it solves every tractable template is open. This is the shape of theorem the program would aim for: an unconditional limit for one coherence-based family of algorithms.

### 3. Types and inductive structure

The type of a selector-or-refuter, for a fixed polynomial-time proof checker:

```latex
\mathsf{SelRef} \;:=\; \prod_{\varphi : \mathsf{Formula}} \Bigl(\sum_{a : \mathsf{Env}} \mathsf{eval}\,\varphi\,a = 1\Bigr) + \Bigl(\sum_{\pi : \mathsf{Proof}} \mathsf{check}\,\pi\,\varphi = 1\Bigr)
```

- NP = coNP holds iff for some checker every formula has a short inhabitant of one summand. The search problem is then total, and it is an FNP-complete problem inside TFNP (Megiddo–Papadimitriou 1991).
- A closed polynomial-time term of this type exists iff P = NP.
- NP = coNP does not give the term by any relativizing argument: in the Beigel–Buhrman–Fortnow world NP = coNP = EXP and P ≠ NP.
- Feasibly constructive NP = coNP does give the term. If S¹₂ proves totality for a sound checker, Buss's witnessing theorem produces a polynomial-time function, so P = NP. With T¹₂ in place of S¹₂ the problem lands in PLS.

The last point is the dictionary asked for. The principle that proves totality fixes the search class. The classes of TFNP are indexed by classical existence lemmas: the handshake lemma, the pigeonhole principle, the existence of a local optimum. Proof systems correspond to such classes (Buss–Fleming–Impagliazzo 2023; Göös et al. 2022).

**Calculi with structural recursion.** Ramified recurrence over arbitrary free algebras is sound for polynomial time when terms are shared as graphs (Dal Lago–Martini–Zorzi 2010; Avanzini–Dal Lago 2015). A 2022 preprint (arXiv 2205.10348) gives a formalism sound and complete for feasible structural recursion over lists and trees. Hofmann's LFPL allows nested iteration over trees. Light and soft linear logic reach the same functions through impredicative encodings. All are complete for polynomial-time functions as functions. So a selector term from the tree type of formulas exists in them iff P = NP, and its existence says nothing about its inductive shape.

**A fold cannot do it.** Let h be a homomorphism from the formulas over n variables to a carrier D, and suppose satisfiability of φ is a function of h(φ).

*Claim.* h(φ) = h(ψ) implies φ ≡ ψ. So D has at least 2^(2ⁿ) elements.

*Proof.* If φ(a) = 1 and ψ(a) = 0, let m be the conjunction of literals true exactly at a. Then φ ∧ m is satisfiable and ψ ∧ m is not, yet h gives them the same value. ∎

Equivalently, the minimal bottom-up tree automaton for the satisfiable formulas over n variables has 2^(2ⁿ) states, checked for n ≤ 3. The same holds for tautology and for parity of the number of models. Evaluation at a point needs 2 states. A feasible calculus escapes only because its recursion may carry syntax along, not a value.

**Where inductive structure does give lower bounds.** A run of DPLL is a tree-like resolution refutation, and a run of CDCL is a resolution refutation (Pipatsrisawat–Darwiche 2011; Atserias–Fichte–Thurley 2011). So resolution lower bounds are unconditional lower bounds for those solvers on unsatisfiable inputs. Nothing comparable is known for Frege or extended Frege.

### 4. Bands

State counts on the wiki, read 6 Dec 2026 through a summarising tool:

| Statement | States |
| --- | --- |
| Collatz variants, Conway's amusical permutation | 8 to 14 |
| Erdős on powers of 2 in base 3 | 14 |
| Goldbach | 19 to 25 |
| Legendre, odd perfect numbers, Brocard | 20 to 27 |
| A Laver table statement, q(5); not independently verified | 27 |
| Sierpiński and Riesel number statements | 40 and 45 |
| Riemann hypothesis | about 104 to 120 (from a repository note; the wiki row was not seen) |
| Con(NF) | 159 to 161 |
| Con(ZF) | 173 |
| QTH v1 | 174 |
| Con(PA) | 184 |
| ZFC with large cardinals | 181 to 469 |

So the observation is right as arithmetic: QTH v1 sits with the consistency machines. Four facts limit what follows.

1. Inside the consistency band the order is not strength: NF, then ZF, then PA, with large cardinals starting at 181.
2. Counts move with effort. The Riemann machine had 744 states until 2026. The ZF machine went from 192 to 173 in twelve days.
3. QTH v1 reuses 36 of the 37 engine states of ZF192. Its count is anchored by construction.
4. An interpreter is not what costs 150 states. A universal Turing machine exists with 15 states and 2 symbols (Neary–Woods 2009).

And a low state count does not mean provable: the 6-state cryptids are Π₁ statements with no known proof strategy. So the probe cannot move the null hypothesis in either direction. "Fails to disprove" is true and uninformative.

**Controls for version 2.** Compile three more machines through the same toolchain. Goldbach gives the toolchain's floor. A proved lower bound of the same logical form as Λ, such as parity against bounded-depth circuits with explicit bounds, tests the form. The consistency of a weak theory tests the syntax cost. If the proved lower bound lands next to Λ, the band reflects the form of the statement, not its logical status.

**Kleene's enumeration.** Λ is defined through Levin's universal search, so its statement literally runs a universal machine. That is a feature of this approximant. A circuit version, "for n ≥ n₀ no circuit with at most s(n) gates decides Circuit-SAT at length n", needs only a gate-list evaluator, and one evaluator serves both the candidate and the instance. Whether this lowers the count is untested.

**Decoupling.** The third horn of the QTH trichotomy should not be stated relative to the ZF record, which is 173 and moving.

**Two kinds of Π₁ incompleteness.** Consistency statements are unprovable for a structural reason. Cryptid statements are probviously true for a statistical reason, and to my knowledge no technique proves a statement of that kind independent. If the null hypothesis holds for P ≠ NP because polynomial-time algorithms behave pseudo-randomly on SAT, its comparison class is the cryptids, not consistency. The band of QTH v1 says nothing about that case.

### 5. Principles in classical language

The stance that the core is a classical combinatorial principle is the alternative to the null hypothesis. It is not a consequence of the probe. Candidates exist:

| Principle | Classical form | Consequence | Status |
| --- | --- | --- | --- |
| Permanent versus determinant (Pólya 1913; Valiant 1979) | the permanent is not a small projection of the determinant | VP ≠ VNP; follows from NP ⊄ P/poly under GRH (Bürgisser 2000) | proved: Lean-checked proofs of VP ≠ VNP were posted on 23 Nov 2026, with no human review found as of 5 Dec 2026 (see "What the theorem is" above and Round 19, section 0). This cell first said open; corrected 6 Dec 2026 |
| Real τ-conjecture (Koiran 2011) | a Descartes-type bound on the real roots of sums of products of sparse polynomials | the permanent needs superpolynomial arithmetic circuits | open |
| Matrix rigidity (Valiant 1977) | an explicit matrix keeps high rank after few changes | no linear-size logarithmic-depth circuits | open |
| Pigeonhole principle (Haken 1985) | no injection from n + 1 to n | exponential resolution refutations, hence DPLL and CDCL | proved |
| Handshake, pigeonhole, local optimum | existence lemmas | the classes of TFNP | separated relative to oracles |

In the first row the evaluator does not disappear. It becomes a classical universal object: the determinant is complete for formulas under projections. That is the sense in which Kleene's enumeration can be replaced, not removed.

### 6. Cubical, semi-cubical, semi-simplicial

Round 10 fixed this much. Order-preserving injections of variable sets form the semi-simplex category. Assignments form a semi-simplicial set under deletion of a coordinate. Boolean functions form a cubical set with degeneracies once restrictions are added, and with connections once ∧ and ∨ are substituted. Round 11 showed that the order-preserving renamings are forced. The complete statement:

| Operations admitted | Acts on | Structure |
| --- | --- | --- |
| restrictions xᵢ := 0 and xᵢ := 1 | formulas, functions | semi-cubical: two faces per variable |
| and dummy variables | formulas, functions | cubical with degeneracies |
| and substitution of operations from a clone C containing both constants | formulas, functions | presheaf on the Lawvere theory of C |
| deletion of a coordinate | assignments | semi-simplicial; with duplication, the model of E(Z/2) of Round 10 |
| projection ∃xᵢ | solution sets | semi-simplicial: one face per variable; with duplication of a variable, simplicial |

- The cubical side is about constants, the simplicial side about quantifiers. They are tied by ∃xᵢ φ = φ\[xᵢ := 0\] ∨ φ\[xᵢ := 1\].
- Linear orders on the variables decide only whether symmetries are present. They do not decide between cubes and simplices.
- Exactly seven clones contain both constants: projections only, with ¬, with ∧, with ∨, affine, monotone, all. So there are seven such cube categories, from cartesian cubes to the full subcategory of sets on the cubes. Checked on binary and ternary operations.
- In the largest one, Boolean functions are the representable presheaf of the 1-cube.
- Satisfiability is the augmentation of the simplicial set of solution sets.
- The least-solution selector commutes with deleting the last coordinate and with no other. For n = 4 it fails on 21,590, 17,990 and 8,738 of the 65,535 solution sets for the first three coordinates. Search-to-decision uses exactly that one tower.

## Round 19: a correction, Antihydra as a family, SAT as an augmentation, isolation, and the feasible KLS hypothesis, 6 Dec 2026

Reply to the user's message of 6 Dec 2026, 18:55. Seven parts, in the order asked, after one correction.

### 0. Correction to Round 18

Round 18 listed permanent versus determinant as open. That was wrong against this document's own record. The Lean-checked proofs of VP ≠ VNP posted on 23 Nov 2026 give more than m^(c (log m)^(1/3)) gates for the permanent outside characteristic 2. Determinants have polynomial circuits, so the permanent is not a projection of determinants of polynomial size. The row in Round 18 is corrected.

Status in coverage dated 3 to 5 Dec 2026: both proofs are machine-checked in their authors' repositories, and no human review was found. Under the convention of this inquiry the question is settled.

### 1. Is there a Boolean bridge of the same kind

The user's reading is right. The algebraic proofs work because every gate computes a formal polynomial, and the decomposition by degree is respected gate by gate. A Boolean circuit need only agree on inputs 0 and 1, and x² = x erases the grading. This is the earlier section "Where the proof stops for Boolean circuits".

What else is respected by every circuit, from any approach:

| Structure | How circuits respect it | Reach | Status |
| --- | --- | --- | --- |
| Degree of polynomials | components distribute over + and × at every gate | all algebraic circuits | used in the November proofs; no Boolean analogue |
| Restrictions, the cubical faces | restricting inputs restricts every gate | bounded depth (switching lemma); about 3n gates in general | proved, limited |
| Approximation by low-degree polynomials or by a lattice | ∧ and ∨ are approximated gate by gate | bounded depth with counting gates; monotone circuits | proved, limited |
| Communication games (Karchmer–Wigderson 1988) | a formula is a protocol tree, exactly | formula depth; strong bounds only monotone | exact characterisation |
| Fusion, the generalised approximation method (Razborov 1989) | circuit size is a cover number on the truth table, up to a polynomial | all circuits | exact, not constructive |
| Projections onto complete families (Skyum–Valiant 1985) | every small circuit is a projection of circuit evaluation | all circuits | a restatement |
| Algorithms that use the code (Williams 2010) | a satisfiability algorithm faster than exhaustive search gives a lower bound against the class | ACC⁰ so far | the one route past both classical barriers |

No row gives a grading for general Boolean circuits. If strong pseudorandom functions exist, the natural-proofs barrier (Razborov–Rudich 1997) rules out any such invariant that is constructive and large. The last row differs in kind. It crosses from a use of the code to an extensional lower bound, and section 7 returns to it.

### 2. Antihydra as one member of a family

Let H(n) = ⌊3n/2⌋. Start from any m with empty counter. An even term adds 2 to the counter, an odd term subtracts 1, and the process halts at an odd term met with counter 0. Let T(m) be the index of that term. Antihydra is the start m = 8.

**Fact 1, exact.** The first K parities of the orbit of m depend only on m mod 2ᴷ, and the map from residues to parity vectors is a bijection.

*Proof.* Write n = 2j + b. Then H(n) = 3j + b. The parity b is free, and j mod 2ᴷ⁻¹ determines H(n) mod 2ᴷ⁻¹ bijectively because 3 is odd. Induct on K. ∎

So over the residues mod 2ᴷ the first K parities are exactly fair coin flips. On the 2-adic integers H is conjugate to the Bernoulli shift, and Haar measure goes to the fair-coin measure. This is the analogue for H of Terras's theorem for the Collatz map. Checked for K ≤ 14.

**Fact 2, exact densities.** Halting can occur only at indices divisible by 3, and

```latex
\operatorname{dens}\{m : T(m) = 3u\} \;=\; \frac{1}{3u+1}\binom{3u+1}{u}\,2^{-(3u+1)}, \qquad \sum_{u \ge 0} \;=\; \frac{\sqrt5 - 1}{2} \approx 0.618
```

The values are 1/2, 1/16, 3/128, 3/256, 55/8192. The count is the number of walks with steps +2 and −1 that first reach −1 at time 3u + 1, a Fuss–Catalan number.

**Fact 3, the rate.** The part of the limit not yet reached at index 3u is about C·u^(−3/2)·(27/32)ᵘ. That is a factor 3/2^(5/3) ≈ 0.945 per step. It is the large-deviation rate of the walk.

So the answers are yes and yes, for the family. The fraction of starting values that have halted increases with the clock to 0.618, and probability theory gives the rate exactly.

**The horizon.** For m < 2ᴷ only the first K parities are random by Fact 1. A counting argument gives an upper bound up to about 1.09·K terms: the halting patterns of length t number about 1.89ᵗ, and this stays below 2ᴷ while t < 1.089·K. Beyond that nothing is proved. So the starts that ever halt have lower density at least 0.618. Whether their density equals 0.618 is open, as far as I know. An experiment with all m < 2¹⁶ and 300 terms each:

| Halting index | Observed | Walk model × 2¹⁶ | Status |
| --- | --- | --- | --- |
| 0, 3, 6, 9, 12, 15 | 32768, 4096, 1536, 768, 440, 273 | the same numbers | exact, as proved |
| 18 | 176 | 178.5 | experiment |
| 21 | 108 | 121.1 | experiment |
| 24 | 86 | 84.5 | experiment |
| 27 | 60 | 60.2 | experiment |
| 16 to 300, total | 600 | 622.5 | experiment |
| not halted after 300 terms | 25,055, that is 0.3823 | 0.3820 | experiment |

The model keeps describing the family well past the horizon. That is evidence, not proof.

**One orbit.** A statement about the family says nothing about one member, and Antihydra is one member.

- Known for every orbit from n ≥ 2: the parity sequence is not eventually periodic. If it were, n would satisfy n′ = (3ᵖn − c)/2ᵖ along a period, and integrality for all time forces a fixed point, while the orbit increases.
- Unknown to me: any nontrivial bound on the frequency of odd terms.
- Primes play no role. The classical tools are metric. For almost every real ξ the sequence ξ(3/2)ᵏ is equidistributed mod 1, with discrepancy of iterated-logarithm size. The orbit of 8 corresponds to one specific ξ.
- The parity sequence is close to the minimal words of the base 3/2 number system of Akiyama, Frougny and Sakarovitch. Their normality is a conjecture of 2025 (Andrieu–Eliahou–Vivion).
- Tao's 2019 theorem on the Collatz map is the model for carrying a 2-adic statistical statement to almost all integers for all time. I know of no analogue for H. Its orbits never descend, so Tao's first-passage argument has no direct counterpart.

### 3. Extended abstract: satisfiability as an augmentation

**Objects.** For n ≥ 0 let Fₙ be the formulas in x₁, …, xₙ built from 0, 1, ¬, ∧, ∨. Let Bₙ be the set of subsets of the cube 2ⁿ. An element of Bₙ is read as a Boolean function or as a solution set. Sat: Fₙ → Bₙ sends a formula to its set of models.

**The cubical structure, by inverse images.** Let g: 2ᵐ → 2ⁿ be a map whose coordinates are variables or constants. Substitution gives g\*: Fₙ → Fₘ, and inverse image gives g\*: Bₙ → Bₘ. The faces are the restrictions xᵢ := 0 and xᵢ := 1. The degeneracies add a dummy variable. Faces alone make F a semi-cubical set.

1. Every g\* commutes with ¬, ∧, ∨. So F is a cubical object in term algebras, B is a cubical Boolean algebra, and Sat is a morphism between them.
2. F is the free term algebra on the cubical interval, whose n-cubes are x₁, …, xₙ, 0, 1. B is the free Boolean algebra on it, with the endpoints as constants.

**The simplicial structure, by direct images.** Let r be an order-preserving map from the variables x₁, …, xₘ to x₁, …, xₙ. It induces a map 2ⁿ → 2ᵐ on assignments. Let ∃ᵣ: Bₙ → Bₘ be the direct image along it. Injections give the faces dᵢ = ∃xᵢ, the projections of a solution set. Surjections give the degeneracies, which duplicate a variable.

3. B with these maps is an augmented simplicial set. Each ∃ᵣ preserves ∅ and ∪, and in general neither ∩ nor complement.
4. The augmentation Bₙ → B₀ = {0, 1} is non-emptiness. This is SAT.
5. Universal quantification gives a second simplicial structure, by maps that preserve ∩. Its augmentation is TAUT. Complement exchanges the two.

**The link.**

```latex
\exists_g \dashv g^{*} \dashv \forall_g, \qquad d_i = \partial_i^{0} \cup \partial_i^{1}, \qquad \exists_i\,(S \cap \pi_i^{*}T) = \exists_i S \cap T
```

6. Simplicial faces are the left adjoints of cubical degeneracies. Each face is the union of the two cubical faces, which is Shannon's expansion. The third identity is Frobenius reciprocity. With the Beck–Chevalley condition this is Lawvere's hyperdoctrine of subsets over the cubes.

**SAT on formulas.**

7. There is a unique family σₙ: Fₙ → {0, 1} with σ₀ = evaluation and σₙ(φ) = σₙ₋₁(∂ᵢ⁰φ) ∨ σₙ₋₁(∂ᵢ¹φ). Call it the ∨-augmentation of the semi-cubical set F. Then σ is the augmentation of B composed with Sat.
8. There are two ways to compute it. By cubical faces: splitting on a variable, the DPLL procedure, whose refutations are tree-like resolution. By simplicial faces: eliminating a variable, the Davis–Putnam procedure, where the face of a clause set is computed by resolution. On formulas the face ∃xᵢ is φ\[0\] ∨ φ\[1\]. It doubles the size, and the simplicial identities then hold only up to associativity and commutativity of ∨.

**Homotopy type.**

9. Adjoining a first variable fixed to 0 is an extra degeneracy. So B retracts by deformation onto B₀. Its realisation has two contractible components, and π₀(B) = {SAT, UNSAT}.
10. As a cubical set B is contractible. It is the 0-coskeleton of a two-point set.

So the homotopy type holds the decision problem and nothing else. No obstruction theory is available at this level.

**Where the content is.**

11. Algebra. SAT is a homomorphism for ∨ and not for ∧. Frobenius gives the exception: conjunction with a formula that does not contain the eliminated variable.
12. Substructures. A family of subsets of the Bₙ closed under ∩, ∃ and the renaming and identification of variables, and containing equality, is a co-clone. Co-clones correspond to clones of polymorphisms (Geiger 1968; Bodnarchuk and others 1969). Schaefer's theorem (1978) then reads: for conjunctions of constraints from a fixed language, the augmentation is in P if the polymorphisms of the language contain a constant, ∧, ∨, majority or x ⊕ y ⊕ z, and it is NP-complete otherwise.
13. Size. P = NP iff σ is computable in time polynomial in the size of φ. Size is a filtration of F that the cubical faces respect and the syntactic ∃-faces do not.

**Open.** Whether a refinement has homotopy content. Two candidates: B filtered by formula size, and the solution complex of a single formula, where connectivity already has a dichotomy (Gopalan, Kolaitis, Maneva, Papadimitriou 2009).

**Status.** Items 1 to 8 and 11 are routine. Items 9 and 10 use the standard fact about extra degeneracies; the components and the identities were checked for up to 3 variables. Item 12 restates known theorems. Nothing here is a complexity result.

### 4. Substitution Frege, and why ZF is cheap to implement

A Frege system has formulas as lines and finitely many sound schematic rules, complete for implication, for instance axiom schemes with modus ponens.

| System | Extra rule | A checker must also |
| --- | --- | --- |
| Frege | none | match each line against a scheme |
| Extended Frege | introduce a name: p ↔ A, with p fresh | check freshness |
| Substitution Frege | from A infer A with formulas substituted for its variables | check that one line is a substitution instance of another |

- The two extensions simulate each other polynomially (Cook–Reckhow 1979 one way; Dowd 1985 and Krajíček–Pudlák 1989 the other). From memory.
- In extended Frege every formula can be named, so every line can have constant size. A proof is then a circuit plus constant-size steps, and checking is table lookup. Substitution Frege needs a tree-matching routine. For a small machine the first is cheaper.

**"How can ZF be easier to implement than system F?"** Two readings.

- If F is a Frege system: it is not harder than ZF. The ZF machines implement a Hilbert calculus whose propositional part is a Frege system. What costs more in the probe is what surrounds the checker. A consistency machine enumerates proofs and stops at a contradiction. The twin of Λ must also decide which formulas are tautologies, search proofs up to a size bound, and compute the bound.
- If F is Girard's System F: O'Rear's ZF design uses Tarski's system S2. It has no substitution, no free-variable conditions and no well-formedness check, and formulas are numbers under pairing (Round 17). A checker for System F needs capture-avoiding substitution, type application and contexts. Each is a routine, and routines are what cost states. A presentation by combinators would remove the binders, as the NF machines do.

In both readings the count follows the number of routines, not logical strength. PA stands at 184 and ZF at 173.

### 5. What the probe can and cannot show

The user's two corrections are accepted.

- A natural sentence that implies P ≠ NP over a weak base theory, with a machine in the two-digit range, would have been evidence against the null. The probe was a fair test in that direction.
- The cost is not the universal machine. It is the arithmetic of the bound and the search that the sentence quantifies over.

What remains of my Round 18 remark is narrower.

| Outcome | If P ≠ NP is independent | If ZFC proves P ≠ NP | Verdict |
| --- | --- | --- | --- |
| a natural sentence with a two-digit machine | not expected | possible | evidence against the null |
| the consistency band, as observed | expected | expected | ratio near 1 |

Why the second row is expected under both hypotheses. Every sentence about what devices can compute has to enumerate devices and run them. Proved theorems of that form pay the same price. Two examples, written as Π₁ sentences: an instance of the time hierarchy theorem, and "no depth-3 circuit below Håstad's bound computes parity". I expect their machines in the same band. This is a prediction, and the control machine of Round 18 tests it. If a proved lower bound lands far below, the band carries information after all.

Two further limits.

- A machine count is an upper bound. The probe shows that no small machine was found, not that none exists.
- The test needs both conditions the user states: the sentence is natural, and its implication to P ≠ NP is proved in a weak theory. Without the second the question is empty. If ZFC proves P ≠ NP, then ZFC proves that every sentence implies it, including one with a one-state machine.

On the last point, that the enumeration stays implicit in the statement: agreed, as a description of every known sentence that implies P ≠ NP. By the theorem of Matiyasevich, Robinson, Davis and Putnam each Π₁ sentence is equivalent to the unsolvability of one Diophantine equation. So the enumeration can always be traded for arithmetic. The trade costs size, and the count of states records that cost.

### 6. Valiant–Vazirani: what it says and what it does not

**The theorem (1986).** Let S be a non-empty set of assignments to n variables. Pick k uniformly from 2, …, n + 1 and a random affine map h from n-bit strings to k-bit strings. Then exactly one element of S satisfies h(x) = 0 with probability at least 1/(8n). The constraints are XOR equations and can be added to any circuit.

**Consequence.** Call USAT the promise problem: the circuit has at most one satisfying assignment; decide whether it has one. If a polynomial-time algorithm is correct on USAT, with any behaviour elsewhere, then NP = RP.

**Correction to Round 18.** I called this the main objection to an obstruction built on coherent choice among witnesses. That was too strong. The theorem is not a barrier to any proof. A proof may still run on instances with many witnesses. What the theorem gives is an exact split.

```latex
\mathrm{P} \neq \mathrm{NP} \iff \bigl(\mathrm{USAT}\ \text{is hard}\bigr) \ \lor\ \bigl(\mathrm{USAT}\ \text{is easy and}\ \mathrm{P} \neq \mathrm{RP}\bigr)
```

*Proof.* If P = NP then USAT is easy and P = RP. If USAT is hard then P ≠ NP. If USAT is easy then NP = RP by the theorem, so P ≠ NP iff P ≠ RP. ∎

|  | Case 1: USAT is hard | Case 2: USAT is easy and P ≠ RP |
| --- | --- | --- |
| Where the difficulty is | instances with one witness, where nothing is chosen | choosing one witness among many without randomness |
| Extensionality and naturality of a selector | automatic for every correct algorithm, by the lemma below | not automatic: ties must be broken, and no selector commutes with all permutations of the variables |
| An argument from coherence of choice | cannot be the whole explanation: the difficulty persists where coherence is automatic | is of the right type; it would prove P ≠ RP |
| When it holds | whenever P ≠ NP and P = RP; whenever injective one-way functions exist | relative to the oracle of Beigel, Buhrman and Fortnow, where P = ⊕P and NP = RP = EXP |

**Lemma (vacuity as a constraint).** Let U be the circuits with exactly one satisfying assignment. Let s be any function on U with C(s(C)) = 1. Then s is extensional. It is also natural: if g is a substitution with C and g\*C both in U, then g(s(g\*C)) = s(C).

*Proof.* s(C) is the unique solution, and that depends only on \[C\]. If b is the solution of g\*C = C∘g, then g(b) solves C, so g(b) = s(C). ∎

**What is not vacuous.** On U the task itself is extensional. The function \[C\] is a point function δₐ, and the algorithm must output a. All of the difficulty is in reading a off the code. Example: for a one-way permutation f and a target y, the circuit x ↦ \[f(x) = y\] has one solution, and finding it inverts f. So "extensionality is vacuous in the hard regime" is true of the constraint and false of the task. Round 18 ran the two together, and the user was right to doubt it.

**The picture for counter-witnesses.** Take the cube whose vertices are the Boolean functions of n variables. Two functions are joined when they differ at one point, and the edge is labelled by that point. A counter-witness functional W(C, C′) must return the label when \[C\] and \[C′\] are joined. Otherwise it may return any point where they differ. The same random constraints, put on both circuits, turn a distant pair into an edge with probability at least 1/(8n). So in Case 1 the hard part of W is to read the label of an edge from the two codes. The freedom of choice at distant pairs is hard only in Case 2.

**Bearing on the user's proposal.** The proposal placed the obstruction near the threshold of sparse satisfiers. The theorem agrees and sharpens it. The limit case is one satisfier, and there the object to study is the family of classes \[0\] and \[δₐ\] in the space of codes. An obstruction that lives in the choice alone needs P ≠ RP. If P = RP, only the decoding is left. The standard belief is P = BPP. It follows from circuit lower bounds for exponential time (Impagliazzo–Wigderson 1997) and is not proved.

**Caveats.** The reduction is randomized. The class of instances must be closed under adding XOR constraints. For k-CNF this needs care (Calabro, Impagliazzo, Kabanets, Paturi 2008).

### 7. The feasible KLS hypothesis

**Definitions.** C is a Boolean circuit with n inputs, |C| is its size, \[C\] its function.

- A functional A from circuits to strings is *extensional* if \[C\] = \[C′\] implies A(C) = A(C′).
- A is *polynomially continuous* if an oracle machine M, in time polynomial in n + s, computes A(C) from 1ⁿ, 1ˢ and queries to \[C\], for every C with |C| ≤ s.
- **FKLS.** Every extensional A computable in polynomial time is polynomially continuous.

The bound s must be given to M. For circuits of size 2ⁿ the whole table can be read in polynomial time, and M may do the same.

**Added in Round 20.** FKLS is the deterministic form of the Black-Box Hypothesis (Barak and others 2001, Conjecture 5.1; named by Impagliazzo and others 2017). Round 20, section 1, gives the prior art, an announced refutation, and a version of Corollary 2 that needs only NP ≠ RP.

**What is known.**

| Statement | Status | Source |
| --- | --- | --- |
| Effective operations on total computable functions are continuous | theorem | Kreisel–Lacombe–Shoenfield 1957; Ceitin 1959 |
| At type 2 over programs: polynomial-time effective operations compute only basic feasible functionals | false if P = NP; true relative to an oracle; true if the machine sees computations of its argument and not its text | Royer 1997 |
| FKLS for circuits | open; implies P ≠ NP; false relative to an oracle | adversary argument below; Beigel–Buhrman–Fortnow 1998 |
| FKLS for functionals defined only under a promise | false if one-way functions exist | Barak and others 2001 |
| FKLS with DNF or ordered decision diagrams as codes | false: satisfiability is in P and needs 2ⁿ queries | elementary |
| No nontrivial property of the number of satisfying assignments is in P, unless P = UP | theorem | Borchert–Stephan 1996; Hemaspaandra–Rothe 2000 |
| A regular property of the truth table is either black-box and in P, or hard for UP or coUP | theorem; so FKLS holds for regular properties if P ≠ UP | Glaßer 2004 |
| Extensional properties of circuits are the leaf languages | theorem | Borchert–Lozano 1996; Veith 1998 |
| Weak form: if A(C) ≠ A(C′), a point where C and C′ differ is found in polynomial time | theorem | the splicing lemma, this round |

**The splicing lemma.** Let A be extensional and computable in polynomial time. There is a polynomial-time W such that A(C) ≠ A(C′) implies that C and C′ differ at the point W(C, C′).

*Proof.* Read inputs as numbers below 2ⁿ. For 0 ≤ t ≤ 2ⁿ let Sₜ be the circuit that computes C′(x) if x < t and C(x) otherwise. Its size is |C| + |C′| + O(n). The first splice computes \[C\] and the last computes \[C′\], so A differs at the two ends. Binary search finds t with A(Sₜ) ≠ A(Sₜ₊₁), with n + 2 calls of A. These two circuits can differ only at the point t, where one gives C(t) and the other C′(t). Since A is extensional they do differ there. ∎

- The lemma needs A to be total. The splices leave any promise. This is why the promise version can fail.
- Without extensionality the same search, started from two end splices on which A differs, returns either a point of difference, or two neighbouring splices that compute one function and get different values. So every failure of extensionality shows on an elementary pair: a circuit and its trivial splice, or two neighbouring splices at a point where C and C′ agree.
- The splices are a path in the cube of section 6 from \[C\] to \[C′\], one point per step, through functions with small circuits. Equivalence of two circuits is a chain of 2ⁿ such steps with no change. P = NP says the chain can be replaced by one polynomial-time invariant.

**Corollary 1.** If USAT is hard, no polynomial-time extensional A is sensitive, along a polynomial-time family of base circuits, to switching on each single point of a subcube of polynomial dimension. This covers satisfiability, parity, counting modulo p and majority.

**Corollary 2.** If injective one-way functions exist, then for every polynomial-time extensional A and every polynomial-time family of base circuits Bₙ, the fraction of points a with A(Bₙ ⊕ δₐ) ≠ A(Bₙ) is negligible.

*Proof.* Given y = f(a), form the circuit Bₙ(x) ⊕ \[f(x) = y\]. It differs from Bₙ exactly at a. If A separates the two, W returns a. ∎

So every feasible extensional functional is blind to almost every single point, at every simple base. This is continuity in measure. It is weaker than FKLS.

**How P ≠ NP follows from FKLS.** Let A decide satisfiability in polynomial time. Take M from FKLS with s = cn, enough for the constant 0 and for every point function. Run M with all answers 0. It asks fewer than 2ⁿ questions, so some a is never asked. Then M answers alike on 0 and on δₐ. Contradiction. The same argument works at any base where A is sensitive to each point of a subcube. So FKLS gives P ≠ ⊕P and P ≠ PP in the same way.

**How the statements are ordered.**

| Arrow | Status |
| --- | --- |
| P ≠ UP ⇒ USAT hard ⇒ no point-sensitive property in P ⇒ P ≠ NP | proved |
| FKLS ⇒ no point-sensitive property in P | proved, by the adversary argument |
| P ≠ NP ⇒ no point-sensitive property in P | holds if P = RP; fails relative to the oracle of Beigel, Buhrman and Fortnow |
| USAT hard ⇒ FKLS | open: a dichotomy of Rice type. From the stronger P ≠ UP it is proved for regular and for counting properties |
| FKLS ⇒ USAT hard | open |

**Where the bridge is crossed.**

| Step | Classical proof | Feasible analogue | Status |
| --- | --- | --- | --- |
| A code that switches behaviour | by the s-m-n theorem: follow f until a machine halts, then leave f | the splice: C′ below t, C from t on | available |
| From "A separates two codes" to a point of the extension | search for the stage where the output changes | binary search over t | theorem, the splicing lemma |
| A switch that cannot be located | the halting problem, by diagonalization | a hidden point: x ↦ \[f(x) = y\] for one-way f | assumption; Case 1 of section 6 |
| From "A sees no hidden switch" to "A is computed from few values" | finitely many values decide | sparse sets of sensitive points would have to be found by queries | open in general |

The first two rows are where code meets extension, and they are free. The third is where hardness enters. In the classical proof the hidden switch comes from diagonalization. A small circuit cannot simulate a longer computation, so the feasible proof needs hiding of another kind. That kind is one-wayness. The fourth row is the gap between Corollary 2 and FKLS.

**Uses of the code that do not cross.**

- Arithmetization uses the formula as a polynomial. Its value at a non-Boolean point is not extensional: x ∧ x becomes x². The extensional object is the multilinear extension of \[C\], and evaluating it is #P-hard.
- The unobfuscatable families of Barak and others let one extract a secret from any code of a function in the family. The extractor is extensional only under the promise.
- Satisfiability is in polynomial time for DNF and for decision diagrams. These are failures of FKLS for restricted codes. For ACC⁰ there is an algorithm with a saving over 2ⁿ that is more than polynomial. That is a failure of the analogue of FKLS at exponential scale, and by Williams's theorem such savings give lower bounds against the class.

**Why the algebraic case is different.** A non-zero polynomial of degree d over a field F vanishes on at most a fraction d/|F| of the points. So no algebraic circuit of small degree computes a point function, and identity of two circuits is tested by random queries. In the Boolean case δₐ has a circuit of size O(n). The point function is the obstruction. This restates section 1.

**Assessment.**

- FKLS implies P ≠ NP in three lines, and every proof of FKLS proves P ≠ NP. No such proof can relativize.
- It does not shorten the road. Its value is as a formulation: no feasible invariant of codes tells the classes \[0\] and \[δₐ\] apart.
- What can be proved today: the splicing lemma, and from one-wayness the blindness of Corollary 2.
- A combinatorial principle of classical form is not in sight here either. The hiding step is a statement about all polynomial-time algorithms.

## Round 20: prior art for FKLS, a library, and obstruction by naturality as a program, 6 Dec 2026

Reply to the user's message of 6 Dec 2026, 20:43.

### 0. Decisions recorded

- The workplan is queued until QTH v2 is published and announced. The control machine specification is parked there.
- "System F" meant Girard's. Round 19, section 4, answered that reading.

### 1. FKLS has been defined before: it is the Black-Box Hypothesis

This corrects Round 19, which said I had not found the statement in this form. It exists, with a literature. I had searched under "Kreisel–Lacombe–Shoenfield" and "Rice analogue" and missed the name.

| Item of Round 19 | Earlier form | Source | Difference |
| --- | --- | --- | --- |
| FKLS | "Scaled-down Rice's theorem", Conjecture 5.1: a semantic language of circuits in BPP is decided by a probabilistic polynomial-time simulator with oracle access to \[C\] and input 1^\|C\| | Barak and others 2001, section 5 | BPP and a randomized simulator; ours has P and a deterministic one |
| the same, named | Black-Box Hypothesis: white-box BPP equals black-box BPP; the black-box algorithm gets n and a bound on the circuit size | Impagliazzo, Kabanets, Kolokolova, McKenzie, Romani 2017 (IKKMR) | none |
| the size bound must be given | Theorem A.2 against Theorem A.4, for Turing machines | Barak and others, appendix A | computability setting |
| FKLS ⇒ P ≠ NP | both conjectures fail if NP ⊆ BPP, since satisfiability is not decidable from black-box access | Barak and others; IKKMR | the same argument |
| promise version false with one-way functions | Conjecture 5.2 and Theorem 5.3 | Barak and others | none |
| false for restricted codes | false for read-once branching programs; for AC⁰ a strong counterexample gives a nontrivial satisfiability algorithm; CNF open | IKKMR, section 7 | ours named DNF and decision diagrams |
| Corollaries 1 and 2 | Lemma 4.2: an input of sensitivity s gives a randomized algorithm for Circuit-SAT with success probability about s/2ⁿ. Theorem 4.1: sensitivity 2^Ω(n) at a function of circuit size 2^o(n) puts Circuit-SAT in size 2^o(n). For symmetric properties Circuit-SAT is in P/poly | IKKMR | theirs is stronger: a random shift replaces our one-way function |
| the open step "USAT hard ⇒ FKLS" | conjecture: the hypothesis is false iff Circuit-SAT has a somewhat efficient algorithm | IKKMR | theirs is the sharper statement |
| the same step for other codes | with nondeterministic circuits as codes, satisfiability is outside the analysts' class iff the hypothesis holds for those analysts; for several pairs of codes and analysts known lower bounds imply the hypothesis | Chapman–Williams 2021 | a theorem where ours was a question |
| the relativized form | BCSV theorem: B is polylog-time reducible to C iff the balanced leaf class of B lies in that of C relative to every oracle | Bovet–Crescenzi–Silvestri 1992; Vereshchagin 1994 | see the reading below |
| the type-2 form | polynomial-time effective operations against basic feasible functionals | Royer 1997 | programs for total functions |
| special cases | counting properties are UP-hard; gap theorem for regular properties | Borchert–Stephan 2000; Hemaspaandra–Rothe 2000; Hemaspaandra–Thakur 2004; Glaßer 2004 | none |
| the splicing lemma | not found; IKKMR has no such lemma | — | elementary; may be folklore |
| one table placing P ≠ UP, USAT and the Beigel–Buhrman–Fortnow oracle | not found as a table; each arrow is a short consequence of known theorems | — | assembled in Round 19 |

**Status of the hypothesis.**

- Barak and others leave Conjecture 5.1 open (their section 9).
- IKKMR conjecture that it holds exactly when Circuit-SAT is hard.
- A 2025 paper of Ilango says that follow-up work refutes the scaled-down Rice conjecture, using zero-knowledge proofs without interaction. Corrected in Round 21: the paper has now been read in full. It contains the announcement only, and the follow-up was not found. The paper's own assumptions imply NP ≠ coNP. They do not exclude subexponential circuits for Circuit-SAT, so a refutation under them need not contradict the conjecture of IKKMR.
- For total search problems the same question is studied by Komargodski, Naor and Yogev (2019). Under collision-resistant hashing the Ramsey problem stays hard when the graph is given by a circuit. Black-box hardness does not transfer in general.

**Why a refutation is compatible with Round 19.** The black-box algorithm is bounded in time, not only in queries. A property can depend on few values of f and still be hard to compute from them, if a code supplies a secret that the values do not. This lies in the gap that Round 19 left between blindness and FKLS. Blindness itself is safe: it is a theorem under NP ≠ RP, as follows.

**Corollary 2 of Round 19, improved.** With the random shift of IKKMR no one-way function is needed.

*Statement.* Let A be extensional and computable in polynomial time. Let Bₙ be a polynomial-time family of circuits. Suppose that for some polynomial p and almost all n, at least a fraction 1/p(n) of the points a satisfy A(Bₙ ⊕ δₐ) ≠ A(Bₙ). Then NP = RP. If the family Bₙ has polynomial size but is not uniform, then NP ⊆ P/poly.

*Proof.* Let D have at most one satisfying assignment. Pick r at random and form the circuit Bₙ(x) ⊕ D(x ⊕ r). If D is unsatisfiable it computes \[Bₙ\]. If D has the solution a, it computes \[Bₙ\] changed at the point a ⊕ r, which is uniform. So A separates it from Bₙ with probability at least 1/p(n), and never when D is unsatisfiable. This decides USAT with one-sided error. Valiant–Vazirani gives NP = RP. ∎

**Deterministic and probabilistic forms.** FKLS has P and a deterministic simulator. The hypothesis has BPP and a probabilistic one. FKLS gives the conclusion of the hypothesis for properties in P. I know no implication between the two as wholes.

**Reading of the relativized form.** Take for C a language whose leaf class is P. By BCSV, a property of truth tables is in P relative to every oracle iff it is decidable in polylogarithmic time from the table. So for each property that is not black-box there is an oracle relative to which it is hard. By Beigel–Buhrman–Fortnow there is an oracle relative to which parity is easy. Hence neither a proof nor a refutation of FKLS can relativize. A counterexample needs an algorithm that uses the code in a non-relativizing way and is still extensional. This reading is mine; the sources state the theorem for leaf languages.

### 2. Should the follow-up build a complexity library

Not from scratch. A Lean 4 library exists and is active.

| Topic | Complexitylib, as its page stood on 2 Dec 2026 | Use for this program |
| --- | --- | --- |
| Machines, classes, Cook–Levin, time hierarchy, PCP theorem | yes, on multi-tape Turing machines; exact bounds first, asymptotic corollaries second; no sorry, no custom axioms | reuse |
| Boolean circuits with size and depth, P/poly, lower bounds | yes | reuse |
| Finite structures, first- and second-order logic, definability | yes | base for the symmetric track of section 3 |
| Oracle machines, relativization | not mentioned | needed for statements of BCSV type |
| Promise problems, UP, Valiant–Vazirani | not mentioned | needed for Round 19, section 6 |
| Query and decision-tree complexity | not mentioned | needed for the black-box side |
| Proof complexity | not mentioned | needed for the twin of Λ |

A proposed order, smallest first.

1. Semantic functionals on circuits, and the splicing lemma. This needs only circuits, evaluation and size. It would be a verified lemma that I did not find in the literature.
2. The query model, the adversary bound, the Black-Box Hypothesis as a definition, and "the hypothesis implies SAT is not in P" as a theorem.
3. Promise problems, USAT, the isolation lemma, the split of Round 19 and the improved Corollary 2.
4. Solution sets as an augmented simplicial object with an extra degeneracy; the cubical complex of Schnider and Weber.
5. For the symmetric track: counting logic, pebble games, the twisted systems of Atserias, Bulatov and Dawar.

Steps 1 to 4 need no machine model. A library of hardness reductions in Lean (HardnessReductionsLean) works in that style: problems as predicates, reductions as verified maps, no Turing machine. Mathlib has simplicial objects and extra degeneracies; that is from memory, not checked.

### 3. The program: obstruction by naturality

The user's proposal, in three steps. Step 1: for each separation question, name the complete problem, the quantifier over algorithms, and the universal object that exists if the separation fails. Step 2: find the uniformity and naturality that domain and codomain impose on it. Step 3: show that the object must carry higher structure from one side to the other, and that the other side cannot hold it.

**3.1 The schema has worked before.**

| Problem and model | What forces the solver to be natural | Obstruction | Result |
| --- | --- | --- | --- |
| Roots of a complex polynomial; computation trees | arithmetic nodes are continuous, only branch nodes cut | a root selector is a section of a covering; Schwarz genus; cohomology of braid groups | more than (log₂ d)^(2/3) branch nodes (Smale 1987) |
| Wait-free tasks; asynchronous shared memory | processes cannot tell executions apart | a protocol is a simplicial map from a subdivision of the input complex | solvable tasks characterized; set agreement impossible (Herlihy–Shavit 1999) |
| Graph properties; decision trees | the property is invariant under a transitive group | few queries make a complex collapsible; a group acting on it then has a fixed point | evasiveness for prime-power sizes (Kahn–Saks–Sturtevant 1984) |
| Arrangements; linear decision trees | leaves are convex cells | Betti numbers of the complement | lower bounds on trees (Björner–Lovász–Yao 1992) |
| Linear equations over Z₂; logics invariant under permutations | invariance, and bounded variables see bounded parts | a twist that no bounded part sees; pebble games | not definable in fixed-point logic with counting (Cai–Fürer–Immerman 1992; Atserias–Bulatov–Dawar 2009) |
| Permanent; symmetric arithmetic circuits | invariance, and small orbits force small supports | the same twist, through counting width | exponential size for the permanent, polynomial for the determinant in characteristic 0 (Dawar–Wilsenach 2020) |
| Hyperplanes of a vector space; choiceless polynomial time | the same | supports | not computable (Rossman 2010); decision problems open |
| H-colouring; polymorphisms | a polymorphism acts on every solution set | a Taylor operation makes each component of Hom(K₂, H) contractible; a fixed-point theorem then forces a loop | a non-bipartite loopless H has no Taylor polymorphism, so H-colouring is NP-complete (Meyer–Opršal 2025, a new proof of Hell–Nešetřil 1990) |
| Boolean CSP; solution sets as cubical complexes | the tractable classes are closed under projection | homology vanishes for Horn, dual Horn and 2-SAT; affine solution complexes are discrete | projection-universal iff NP-complete in Schaefer's classification (Schnider–Weber 2024) |

Geometric complexity theory is the same idea for the permanent (Mulmuley–Sohoni 2001). Its coarsest obstructions do not exist (Bürgisser–Ikenmeyer–Panova 2019).

The last row uses exactly the user's two structures: the cube, and deletion of coordinates.

**3.2 The oracle test.** One constraint binds every instance of Step 3.

- Relative to a PSPACE-complete oracle, P = NP. The universal objects then exist in polynomial time: the least-solution selector, the canonical form.
- Whatever follows from extensionality and from the structure of domain and codomain holds for these objects.
- So structure alone cannot obstruct. The resource bound must enter, and in a way that does not relativize.

In each row above a lemma turns the resource into structure.

| Model | Lemma that turns cost into structure |
| --- | --- |
| computation trees | k branch nodes give k + 1 pieces with continuous output |
| wait-free protocols | r rounds give the r-th subdivision |
| decision trees | depth d gives subcubes of codimension d |
| symmetric circuits | orbit size 2^o(n) gives supports of size o(n) |
| AC⁰ | a random restriction gives a shallow decision tree |
| polymorphisms | none needed: naturality is the definition |
| general circuits | none known; with pseudorandom functions, none that is constructive and large |

The last line is the whole difficulty. For general circuits the only structure forced on a solver is extensionality of its output. Round 19 found what that gives: the splice, and blindness.

**3.3 A first theorem in the user's objects, and its lesson.** A selector assigns to each non-empty set S of assignments an element s(S) of S.

*Lemma (monodromy).* No selector commutes with all deletions of a coordinate.

*Proof.* Let S = {01, 10}. Deleting either coordinate from S gives the full set {0, 1}. If s(S) = 01, deleting the first coordinate gives 1 and deleting the second gives 0. Naturality demands that s{0, 1} be both. The case s(S) = 10 is symmetric. ∎

In the simplicial set of solution sets, S is a loop at the vertex {0, 1}. Over this loop the solutions form the connected double cover. So the bundle of solutions over the satisfiable component has no section. This is a fact of the same kind as Smale's. It sharpens Round 18, where the least-solution selector commuted only with deletion of the last coordinate.

The lesson is in the difference. In Smale's model the monodromy costs branch nodes. Here it costs nothing. It holds for every selector at every cost, and a solver is free to be unnatural: it takes the least solution. So selection is the wrong object for Step 3. This agrees with Round 19: where instances are hard, selection is forced.

**3.4 The amendment: aim at natural operations, not at the selector.**

- A polymorphism of a constraint language acts coordinatewise on every solution set. The relations definable from the language are exactly those it preserves (Geiger; Bodnarchuk and others). In this sense polymorphisms are the natural operations of the solution functor.
- Tractability is the existence of one nontrivial natural operation, a Taylor polymorphism (Bulatov 2017; Zhuk 2020). Without one the problem is NP-complete (Bulatov–Jeavons–Krokhin 2005).
- Taylor operations come from topology. Taylor (1977) introduced them to study homotopy groups of topological algebras: a group with a compatible Taylor operation is abelian.
- So Steps 1 to 3, with "natural operation" in place of "selector", are the algebraic approach to constraint satisfaction with its recent topological proofs. Step 3 is the proof of Meyer and Opršal.

What this gives: a classification of where hardness lives. It proves NP-completeness, not lower bounds. For SAT itself the solution functor has only trivial natural operations, and that is why SAT is complete. Whether an unnatural algorithm exists is P versus NP, and the oracle test applies.

**3.5 Natural examples.**

| Tier | Problem | Status | Why it fits |
| --- | --- | --- | --- |
| A. conditional | H-colouring; Boolean CSP | proved (Meyer–Opršal; Schnider–Weber) | topology obstructs natural operations |
| A, open | approximate colouring: is it NP-hard to colour a 3-colourable graph with 6 colours? | open in the sources I read (2020 to 2023); 5 colours is NP-hard | the live technique is the topology of Hom complexes (Krokhin, Opršal, Wrochna, Živný 2023) |
| B. unconditional, naturality forced by the model | XOR-SAT against fixed-point logic with counting; the permanent against symmetric circuits | proved | the support lemma passes the oracle test |
| B, open | does choiceless polynomial time decide the CFI query, or solvability of linear equations over a finite field? | open in the sources I read (latest 2025); lower bounds are known for function problems only | a separation would show without assumptions that polynomial time needs choice; the obstruction is a twist, a class in first cohomology |
| C. the user's setting | SAT with the variables as a finite set, against symmetric solvers | follows Schaefer's classes: Horn and 2-SAT are definable by fixed points without an order; affine is not, even with counting | to take finite sets or finite linear orders as contexts is to choose this model or the ordinary one |

On tier C: with an order on the structure, fixed-point logic captures polynomial time (Immerman 1986). So order-preserving naturality costs nothing, and naturality under all bijections is the symmetric model. The question of 1 Dec, which maps the selector respects, is this choice.

If one problem is wanted, it is the open entry of tier B. It has the exact shape of the program, the obstruction is cohomological, and what is missing is a support lemma for the higher-order sets of choiceless computation.

**3.6 The steps, amended.**

- Step 1′. For each entry record also the category of instance maps under which the problem is closed, and the natural operations of its solution functor.
- Step 2′. Work where naturality is forced: symmetric models, or polymorphisms. Elsewhere look first for the lemma that turns cost into structure.
- Step 3′. Aim obstructions at natural operations and at invariant decisions, with a size parameter. Not at selectors.
- Kept from Round 19: structures filtered by size, where a class of equivalent codes may be connected only through larger codes. The (f, g) idea of 5 Dec would live there. Nothing is proved.

**3.7 A seed for the catalogue of Step 1.**

| Question | Complete problem | Object that exists if the separation fails | Structure it is forced to respect |
| --- | --- | --- | --- |
| P vs NP | SAT | selector; canonical form; counter-witness functional | extensionality only |
| P vs UP | USAT | decoder of point functions | none beyond correctness |
| NP vs coNP | TAUT | polynomially bounded proof system | proofs pull back along substitution |
| P vs ⊕P | parity of the number of solutions | parity functional | extensional, sensitive at every point |
| P vs PSPACE | QBF | strategy selector for the quantifier game | restriction to subgames |
| NP vs P/poly | SAT | a family of circuits | none: no uniformity |
| classes of total search | Sperner, pigeonhole, parity argument | total search functional | the combinatorial lemma that proves totality |
| a logic vs P | CFI query; linear equations | invariant definition | all automorphisms, by the model |

## Round 21: the project document for the follow-up program, and Ilango's paper read, 6 Dec 2026

**Message of 21:19.** The user wants to pursue all three settings of Round 20, section 3.5, and a further line that scouts the ground. "More intensional metatheory" means a portfolio of bridges from intensional to extensional, with their common obstacles and themes. It does not mean types in place of sets. The user asked for a project document that starts with choiceless polynomial time against the CFI query, and supplied the PDF of Ilango's paper.

**1. The project document.** [Intensional metatheory: a portfolio of bridges from code to extension](https://claude.ai/artifact/PEBMf1jen8hJ9mA4DzxyR6). It defines a bridge as a cost-to-structure lemma plus an obstruction. It fixes a template with four tests. It plans four lines: Line 1, choiceless polynomial time against CFI; Line 2, topology of polymorphisms; Line 3, SAT over contexts; Line 0, scouting, with seven theme hypotheses. It has a roadmap with three gates, an order for the Lean library, and odds.

**2. What Ilango's paper settles.** The paper was read in full (ePrint 2025/1296, 48 pages). Its theorem: assume witness-indistinguishable proofs for SAT without interaction, and that no proof system is optimal infinitely often. Then for every proof system L there is a perfectly sound prover, without interaction or setup, that is effectively zero-knowledge to L. The refutation of the scaled-down Rice conjecture is announced in one sentence of section 3.6. It is not in the paper. A search on 6 Dec found neither the follow-up nor the companion manuscript. Krajíček (arXiv 2607.13540, July 2026) restates the construction in proof complexity; I read its abstract only.

**3. A correction to Round 20.** Round 20 said that a refutation under assumptions that keep satisfiability hard would also refute the conjecture of IKKMR. That does not follow. The paper's assumptions imply NP ≠ coNP, so SAT is not in P. They do not exclude circuits of subexponential size for Circuit-SAT, and the conjecture of IKKMR speaks of those.

**4. New in this round.**

- The CFI twist in cohomological form. For the cover by vertex gadgets, with coefficients in the local automorphisms, H⁰ is the cycle space and H¹ is Z₂. Derived here. Checked by ranks over the field of two elements for 11 graphs, and by exhaustive isomorphism search on K₄, K₃,₃ and Q₃.
- For hypercubes the symmetry group of the base passes N² only near n = 18, where N is the size of the CFI graph. Small cases cannot show the asymptotic obstruction.
- Schaefer's classes under symmetric solvers. Horn, dual Horn and 2-SAT are definable in fixed-point logic with counting. Affine is not. For choiceless polynomial time the affine class is the open case.
- Two questions. Is solvability of linear systems with at most one solution definable in fixed-point logic with counting? Is there a scaled-down Rice theorem for symmetric analysts? Both are open to me. Nothing is proved.
- "Hiding by unprovability" as a third way a code hides its extension, beside diagonalization and one-wayness. This is a reading of Ilango's theorem, not his wording.

## Round 22: Krajíček's paper, the unique-solution result, the best bridges, and the launch package, 6 Dec 2026

**Message of 22:14.** The user asked to delete the remark on "intensional metatheory", to attribute the targets and remove their horizon, and to plan for variable load: an intensive swarm that spends a weekly allowance in a day, with a dial down to the standard rate or to half a weekly budget. The twist as a class becomes a work item with one standard team. The main expedition is where Lines 1 and 3 meet, with a team of teams. The user supplied Krajíček's paper and asked for a summary and its relation to the natural-proofs barrier; for a check of the unique-solution result; for the best bridge known for the null; for a positive example for SAT; for more informative versions of the simplicial and cubical natural transformations; whether an ICC foundation is needed; and for the launch instructions.

### 1. Krajíček 2026, read in full

The paper (arXiv 2607.13540, 11 pages) restates Ilango's effectively zero-knowledge proofs in the language of theories and models.

- **Definition 2.1.** A prover is zero-knowledge relative to a theory T if T has no short proofs of "no small simulator exists". The simulator need not exist. Its non-existence must be infeasible to prove.
- **Theorem 2.2.** Assume a non-interactive witness-indistinguishable proof system, and tautologies ψₙ, constructible in polynomial time, that are hard for a theory T\* extending T. Then the prover that proves "φ or not ψₙ" is zero-knowledge relative to T. The proof takes a non-standard model, extends it to one where ψₘ is falsified, and uses the falsifying assignment as a witness. Witness indistinguishability turns that into a simulator inside the model.
- **Theorem 2.4.** Ilango's property "indistinguishable from true" follows from the definition. In Ilango's paper it is part of the definition.
- **Section 3.** T cannot prove that the ψₙ are tautologies, so prover and verifier must trust soundness. If the verifier adds that statement as an axiom, the property is lost for the stronger theory. Nobody knows how to construct tautologies hard for a given strong system. With demi-bits and a shared random string, hard formulas come from proof complexity generators, and the result is zero-knowledge in the usual sense.

**Relation to the natural-proofs barrier: direct, in three ways.**

1. Demi-bits are Rudich's primitive of 1997, introduced to extend the natural-proofs barrier to nondeterministic properties.
2. Krajíček builds on a second paper of Ilango (ECCC report 190 of 2025, abstract read). Its assumption is Rudich's conjecture that no NP-constructive natural property is useful against P/poly. From it Ilango derives one non-uniform proof complexity generator that is hard for all proof systems, and zero-knowledge without interaction in the non-uniform setting.
3. The barrier says that efficient algorithms cannot certify that a random truth table is hard. The generator statement says the same of proofs in any system. So one-wayness against nondeterministic certifiers yields unprovability. The second and third rows of the hiding table of Round 21 are linked by an implication.

Unprovability therefore has two strengths: relative to one theory, which is fragile under new axioms, and against all proof systems, which is at present obtained only from the nondeterministic form of the barrier. Neither paper contains the announced refutation of the scaled-down Rice conjecture.

### 2. The unique-solution result

Round 21 asked whether solvability of linear systems with at most one solution is definable in fixed-point logic with counting (FPC). The answer is no, by an argument derived here from Gurevich and Shelah 1996.

| Kernel | Cokernel | Example | FPC |
| --- | --- | --- | --- |
| Trivial | Trivial | Square nonsingular systems | The solution is definable |
| Trivial | Non-trivial | Multipedes; overdetermined systems | Solvability is not definable |
| Non-trivial | Non-trivial | Tseitin systems, CFI | Not definable |
| Non-trivial | Trivial | Full row rank | Always solvable; no solution definable in general |

**Proposition U.** No formula of FPC decides solvability on systems over the two-element field with at most one solution, and none defines the solution.

1. Take an odd, 2k-meager hypergraph and the multipede over it. Oddness makes the incidence map injective.
2. The feet-system has a variable for each foot. It says that one foot per segment is chosen and that each positive triple holds an odd number of chosen feet. It is definable without choices and has at most one solution.
3. Adding "foot f is chosen" keeps at most one solution, and the result is solvable exactly when f is in the orientation.
4. By Lemma 4.2 of Gurevich and Shelah, counting logic with k variables cannot separate the two feet of a segment. A formula deciding solvability would.

Steps 2 and 3 hold on 400 random systems (unique\_solution\_check.py). Step 4 uses the lemma as read through a summary; its first line was cut off. The first work item of the project audits it.

So the dividing line is the cokernel, not the kernel. With a square nonsingular system there is no twist and the solution is definable: the inverse of a square matrix over a finite field is definable in FPC, and for a system with differently indexed rows and columns one multiplies by the transpose. With an overdetermined system the right-hand side has a class in the cokernel, and that class is invisible. The least-squares route fails because over the two-element field the normal equations can be singular. For every feet-system they are.

This settles the unique-witness test for the proved bridge: it passes, and the obstruction lives in the family. It also gives a counterexample candidate to hypothesis T4, since the unique solution is a selector.

### 3. The best bridges for unrestricted Boolean code

| Bridge | Cost-to-structure lemma | Obstruction | Reach |
| --- | --- | --- | --- |
| Gate elimination | Fewer than about 3.1n gates: the circuit is constant on a large affine subspace | Affine dispersers | Linear bounds only |
| Collapse | NP in P/poly: the hierarchy collapses to its second level | Diagonalization at that level | Fixed polynomials from the second level up; relativizes |
| Easy witnesses | NEXP in P/poly: witnesses have small circuits | A satisfiability algorithm that beats exhaustive search | The lemma holds for all circuits; the obstruction is proved only up to ACC |
| Alternation trading | Fast SAT in small space speeds up alternation | Hierarchy theorems | SAT is not in time n^1.8 with small space |
| Proofs as codes | A short resolution refutation is narrow | Expansion; Tseitin formulas, the twist again | Resolution and its relatives |
| Stable algorithms | Low degree or locality gives stability under small changes of the instance | The overlap gap of random k-SAT | Average case; blind to linear algebra |
| Theories as codes | A proof in a weak arithmetic yields a feasible witness | Known hardness | Theories near PV; nothing for ZFC |
| Formal complexity measures | Amortized complexity equals the best formal measure | None yet | Amortized models only |

Every source of this table is cited from memory and not read in full; the identifiers were resolved.

- **For general circuits the cleanest bridge is conditional on an algorithm.** The easy-witness lemma is proved for all circuits. What is missing is an algorithm for circuit satisfiability that beats exhaustive search by more than a polynomial factor. Such an algorithm is exactly a case where reading the code helps. The Black-Box Hypothesis says it never does. So for general code the lower-bound question and the black-box question are two sides of one coin.
- **The arithmetic bridge differs in kind.** An arithmetic circuit determines its polynomial, and equality of arithmetic codes is easy with randomness. The record of 23 Nov notes that the VP ≠ VNP proofs use invariants that exist by Zorn's lemma.
- **For the null.** Bridges with theories as codes exist only near PV. No witnessing theorem reaches a theory that proves exponentiation total. The work of Ilango and Krajíček adds, under hypotheses, true finite statements without short proofs in any fixed theory. That is feasible incompleteness, not independence of P versus NP.

### 4. Positive examples for SAT

Three are proved without assumptions, each for restricted code: resolution-based solvers, symmetric solvers in FPC, and stable algorithms on random instances. For the first two the hard instances are twisted linear systems. For the third, random XOR-SAT shows the same overlap gap and is easy by elimination, so the obstruction is blind to linear algebra. In all three Gaussian elimination is the algorithm that the restricted class cannot imitate. Call this the affine exception; it is hypothesis T8 of the project. It is the reason the main expedition sits on linear equations.

### 5. More informative versions of the simplicial and cubical transformations

Round 19 found that the augmented simplicial object of one solution set has trivial homotopy type. Four upgrades keep information.

| Upgrade | Object | What it measures | In print |
| --- | --- | --- | --- |
| Local sections | The presheaf of partial solutions on contexts of size at most k | Local consistency is a non-empty coherent subpresheaf; the obstruction to a global section is a Čech class, graded by k | Abramsky and others 2015; Ó Conghaile 2022 |
| Operations | The minion of polymorphisms, a functor from finite sets to sets | Natural transformations between minions are exactly the maps that give reductions | Barto, Bulín, Krokhin, Opršal 2021 |
| Symmetry | The same objects with their group actions | Fixed points and monodromy, as in the evasiveness argument | Kahn, Saks, Sturtevant 1984 |
| Size | A filtration by the size of codes or certificates | When two codes become connected, and at what cost: the (f, g) space of 5 Dec | Nothing found |

The second row is the closest match to the user's question. A minion is a functor on finite sets, and the theory of promise constraints is a theory of natural transformations between such functors.

### 6. An ICC foundation?

Not as a foundation. Every proved bridge uses a code class whose cost is a syntactic parameter: size, number of variables, a clock, declared bounds. A common graded interface covers them all, and a calculus that is complete for polynomial time gives no shortcut to bounds, because it simulates clocked machines.

One instance is still worth building, for what typing adds: naturality from parametricity. A term that is polymorphic in the type of variable names, with only an equality test, is natural under partial injections of names. Without the equality test it is natural under all relations, which includes the identification of variables. This is the dividing line the user asked about on 1 Dec between injective and surjective maps of contexts. With formulas over an abstract type of finite sets, name-parametric terms are symmetric solvers by typing. Whether they define the same class as choiceless polynomial time is not known to me. It is work package 3.6 of the project.

### 7. Changes to the project document

- The remark on "intensional metatheory" is deleted. The title still carries the phrase.
- Targets are attributed to Claude and carry no dates. Odds are attributed too.
- A new section, the main expedition, holds the table of kernels and cokernels, Proposition U and six teams.
- Phases became stages without dates. Load profiles: burst, standard, capped. Roles of a standard team, and the team of teams.
- Hypothesis T8 added; T4 marked with its counterexample candidate. Library steps L0 and L7 added.

### 8. The launch package

The file bridges-kit.zip holds a repository skeleton: charter, state of knowledge, a board with 29 work items, protocol, load dial, the opening prompt for the chair, a prompt for team chairs, four role files, the catalogue template with one entry, and the check scripts. BOOTSTRAP.md gives the steps. The load figures are a starting calibration from the earlier workplan in this document; the first four runs recalibrate them.

## Proposed workplan

**Status, 6 Dec 2026.** Queued by the user until QTH v2 is published and announced. Parked here:

- The control machine: a machine for a proved lower bound of the same logical form as Λ, to test whether the consistency band is specific to Λ (Round 18, controls; Round 19, section 5).
- The proof system for the twin of Λ: constant-width extended Frege or substitution Frege. Undecided.
- The follow-up program of Round 20, to start after the probe: library steps 1 to 5, and the amended Steps 1′ to 3′.

Project document for the follow-up program, added in Round 21: [Intensional metatheory: a portfolio of bridges from code to extension](https://claude.ai/artifact/PEBMf1jen8hJ9mA4DzxyR6). Its start date is open.

Launch package for that project, added in Round 22: the file bridges-kit.zip, with BOOTSTRAP.md and the opening prompt for the chair. This project is separate from the QTH workplan below and does not wait for it.

Three phases establish whether this analysis is sound; a fourth, optional, attempts something new. Workers are Opus 5.5 at extra effort, one issue per run, capped at 45 minutes; Fable chairs.

| Phase | Goal | Opus runs | Chair time | Deliverable | Gate |
| --- | --- | --- | --- | --- | --- |
| 1. Source audit | Exact statements and hypotheses, from primary sources, for every claim on the audit list | 4 | 20 min | Annotated bibliography | Every claim here traced to a page or struck |
| 2. Formal core | Full proofs: the dichotomy for general T; the ZFC form of Ben-David–Halevi with its exact almost-everywhere hypothesis; the Π1 lemma; items 2 to 9 of the side question with an explicit machine model | 5 | 30 min | A note of 10 to 15 pages | Each proof passes an independent checker run |
| 3. Adversarial pair | One run argues independence, one argues provability; each must name a prediction; one rebuttal each | 4 | 30 min | Revised sections and credences | Chair ruling |
| 4. Probes (optional) | Can witnessing-based models reach theories with exponentiation? Are items 5 and 7 already in the literature? Is there a natural problem in P with no PA-certified algorithm? Formalize the dichotomy and the Π1 lemma in Agda | 6 to 10 | 40 min | Findings memos; go or no-go on a short paper | Your decision |
| 5. Synthesis | Final report | 1 to 2 | 30 min | This doc, final | Your countersign |

**Budget.** Phases 1 to 3 take 13 runs, about 10 agent-hours, plus 80 minutes of Fable. On the per-hour shares estimated in your GRH plan, that is roughly a fifth of one week's allowance. Phase 4 adds 10 to 14 points and phase 5 about 5. Those shares were one account's measurements; the meter decides.

**Rules.**

- Every run ends with a written hand-in appended to a ledger file.
- A run that fails twice on an item marks it stuck; a third attempt needs a chair ruling.
- No phase starts before the previous gate is passed.
- Work pauses when the usage meter reaches the day's share, or when you say so.

**Audit list for phase 1.**

- [ ] Calude–Jürgensen's density theorem against the padding argument
- [ ] Ben-David–Halevi (1992): exact statement, and whether the general-T form is in print
- [ ] Kurtz–O'Donnell–Royer (1987): exact invariance theorem
- [ ] Interpretations of Lean-style and Agda-style type theories in ZFC with large cardinals
- [ ] Razborov (1995), Pich–Santhanam, Li–Oliveira: theories and statements
- [ ] Pudlák's bounds: hypotheses on T and on the length measure; applicability to ZFC
- [ ] Gödel's 1956 letter: wording of the linear bound
- [ ] Baker (1979) and Hartmanis (1978) on provable analogues of P and NP
- [ ] Williamson's conjecture and Dowd's reply

**Added in round 2.**

- [ ] DLAL: exact types of words, booleans and deciders, and the degree bound in terms of depth
- [ ] Whether soundness and completeness of DLAL and λLA formalize in EFA
- [ ] Atserias–Müller: the mechanism, from the paper rather than the abstract
- [ ] IS¹₂: whether a PV-certified decider yields a proof of ∀φ (Sat φ ∨ ¬Sat φ)
- [ ] The guarded presentation: full proof in EFA
- [ ] The Orey-sentence reformulation, including CH over ZF
- [ ] Density, reading 2: growth of the class-counting functions

**Added in round 3.**

- [ ] Friedman 1978: which formulation of IZF, and the numerical existence property for it (Beeson)
- [ ] Chrząszcz–Schubert 2016: does undecidability hold with the target type fixed to the decider type
- [ ] DLAL: any published decidability result for raw-term second-order type checking
- [ ] MLSTA: exact statement of the completeness theorem
- [ ] Π1-completeness of the set of correct clocked solvers (derived here)
- [ ] The uniform-stratification lemma, and the model-theoretic reading of stratified versus threshold (derived here)
- [ ] "A certified tuple exists iff the system proves ψ(c) for some c" (derived here)
- [ ] Stated from memory: Kannan's theorem; Paris–Harrington in fixed dimension; no superlinear SAT lower bound on random-access machines
- [ ] Whether knotless embedding has an explicit algorithm by another route
- [ ] Whether the Coq complexity library defines P, and whether an Agda counterpart exists

**Added in round 4.**

- [ ] Lean's logical strength, and that Lean with Mathlib proves Con(ZFC) (from memory: Carneiro; Flypitch)
- [ ] Whether any superlinear time-only lower bound for SAT has appeared since the 2007 survey, and the best explicit circuit bound (from memory: linear)
- [ ] Hardness magnification: exact hypotheses, and whether any uniform-time version reaches SAT
- [ ] "ZFC + Con(ZFC) ⊢ P ≠ NP implies ZFC ⊢ BP(ZFC)" and the equivalence of LB(ZFC) with provability of P ≠ NP (derived here)
- [ ] Status of the autumn 2026 results: statement fidelity for Navier–Stokes, the existence standard for Yang–Mills, certification of the GRH theorems
- [ ] A template for the universe and axiom audit of a Lean proof of an arithmetical statement

**Added with the swarm status note.**

- [ ] Run the repository's checker on the geometric chain (L-gct-024, L-gct-056, L-gct-070, L-gct-074)
- [ ] Read the live frontier statements L-clb-024, L-pcx-071, L-meta-060 and L-alg-005
- [ ] Compare the swarm's geometric chain with the 2026 preprints on border determinantal complexity (arXiv 2606.13628, 2606.15970, 2609.34462, 2610.40484)

**Added with the VP ≠ VNP note.**

- [ ] Build vp-vnp, run PrintAxioms, and confirm the Comparator and nanoda checks
- [ ] An independent reading of Statement.lean against Theorems 1.1 and 1.4 and Corollary 1.2
- [ ] Bürgisser 2000: exact hypotheses for finite fields and for characteristic zero
- [ ] The entries marked "from memory" in the table of approaches
- [ ] Whether the two cases can be decided, which would make m₀ effective
- [ ] Follow the human review of the proof

**Round 5 items (24 Nov 2026)**

- The converse half of the invariance theorem is our own two-line argument. Check it against Kurtz, O'Donnell and Royer (1987).
- Effectivity of the thresholds in the VP ≠ VNP proofs. Anthropic's paper says m₀ is not effective. OpenAI's README says only that the threshold depends on the characteristic. Is either threshold computable from the proof?
- None of OpenAI's family 379 proofs was read. Only the READMEs, the scope note and two Lean statement files were read. Nothing was built.
- The status of the October refutation of ETH was not rechecked. Compare its time bound with the Weak ETH hypothesis used in OpenAI's multiplication paper.
- The statements on iterated consistency ordinals (Schmerl, Beklemishev), on Turing's completeness theorem and on Razborov 1995 are from memory.
- The swarm's counters come from search-index snapshots of its pages. The live pages were not read.
- The claim that the two labs share a framework rests on vocabulary in READMEs and Lean scope notes, not on the proofs.

**Round 6 items (25 Nov 2026)**

- The projectivity equivalence is a sketch. Check it against the user's intended category. The fact about partitioned assemblies (Robinson and Rosolini; Carboni) is from memory.
- The three cases E, B, I are exhaustive by logic. Their weight rests on the empirical linear order of natural theories. The Montalbán and Walsh theorem concerns operators, not single sentences.
- Slow consistency (S. Friedman, Rathjen, Weiermann) is quoted from memory.
- Busy Beaver: the settlement of the five-state case in 2024 is from memory. The figure 643 is Aaronson's of 2025. The figure 432 was seen only in a list of constants.
- The size of a machine equivalent to a Π1 bound is a guess. Building it is a proposed probe.
- The ordering Agda below ZFC below Lean on the Π1 axis is from memory.
- Discreet games (Murawski, Ong), obsessional cliques (Laurent, Tortora de Falco) and quantitative realizability (Dal Lago, Hofmann) are cited from memory.
- Shannon and Lupanov bounds are from memory.
- The swarm's dashboard was not read. No browser was connected, and the user said to continue without one.

**Round 7 items (25 Nov 2026)**

- The theorems T1 to T6 of the kit's SPEC have proof ideas only. No implementation of the machine exists and no state count.
- The cost-model lemma (leftmost steps on trees simulated in polynomial time) is cited from memory to Dal Lago and Martini.
- Whether a satisfiable instance with 7 to 11 leaves rejects the witness S is open. The start value 12 depends on it.
- The anchor argument excludes an early halt only up to size 2^429.
- The Shannon–Lupanov window, Feige's hypothesis and the refutation threshold near n^1.5 clauses are from memory.
- The equivalence between approximation ratio and natural properties is our own statement of a standard argument. Check constants and one-sidedness.
- The Busy Beaver Gauge figures were read as program sizes in bits. The page labels the column differently.
- Wade's compiler was not read. The ZF192 Lean proof was not built.
- The first estimate of the machine's size, a few hundred states, is a guess.

**Round 8 items (25 Nov 2026)**

- The usage watch was tested on mock input only. Its behaviour in a live session, its refresh while only subagents work, and whether its hook fires inside subagents are not verified.
- pyparsing: the import was tested on Python 3.13. The NQL compiler was not run with any version.
- The negative result for instances of at most 8 leaves rests on a hand argument that witnesses beyond 4 leaves cannot matter within 8 steps.
- The program p\_61053 was run for 20,000 steps. That it never halts is not proved.
- Girard's theorem, Wells, Löb, the untypable strongly normalising terms and light affine types are cited from memory.
- That the variant V-ICC implies P ≠ NP needs a type discipline that is extensionally complete for polynomial time. Not checked for a specific system.
- Dal Lago and Martini: titles and abstracts were confirmed by search. The exact statements were not read.
- We assumed that the chair's token counter shows its own context or output. We did not see it.
- The step counts 4, 2 and 6 for quotations and the level of the 9-leaf instance come from our own reference code. The builders must reproduce them.

**Round 9 items (1 Dec 2026)**

- The Lean check here was the repository's own script on Linux: Lean's kernel, a build from source. Lean's comparator and the independent kernels were not run.
- We read the definitions of P and NP and the machine semantics. We did not audit the Lean text of Λ, the paper proofs or the anchor computations.
- The criterion for substitutions that preserve the greedy selector is our own. It was checked on all maps of cubes up to 2³ → 2².
- The correspondence between restriction-compatible selectors and Boolean term orders is our own. It was checked by count for n ≤ 3 only.
- That maximum and minimum are the only natural choice functions for order-preserving maps is our own. The proof is three lines. It was checked up to size 4.
- Royer's paper: only the abstract was read. That his first result relativises is assumed.
- Whether P ≠ NP implies the polynomial-time analogue of Kreisel–Lacombe–Shoenfield: we do not know.
- From memory: Sen's condition α; Jerrum, Valiant and Vazirani; Bellare, Goldreich and Petrank; Yannakakis; Skyum and Valiant; Sam and Snowden; Barak and others; Cook and Kapron; Cai, Fürer and Immerman; Gire and Hoang.
- The status of the VP ≠ VNP claims is taken from press coverage of about 28 Nov 2026.

**Round 10 items (1 Dec 2026)**

- Lewis's dichotomy and the base of the clone of 1-separating functions were taken from secondary sources. Lewis's paper was not opened.
- The statement that width 1 is the same as closure under a set function is from memory. The paper of Dalmau and Pearson was found, not read.
- The algebraic dichotomy for constraint satisfaction, and Valiant and Vazirani's reduction, are from memory.
- That assignments with deletion and duplication of letters form the standard model of E(Z/2) is our own identification.
- The presheaf of extensional selectors and its global sections is our own formulation. Nothing was proved about it beyond the cases checked.
- Kahn, Saks and Sturtevant: the abstract and two expositions were read, not the paper.
- We know no converse to the table of symmetric selectors: whether symmetric extensional selection for a constraint language forces width 1 is open to us.

**Round 11 items (1 Dec 2026)**

- The ceiling, the budget and the attainment by linear orders are our own statements. The proofs are short and written out. The counts were checked for cubes with 4 and 8 points only.
- That no selector outside the linear orders attains the budget is a guess. Forty random choice functions came nowhere near it. The selector in canonical coordinates reached 1173 of 1701. Neither is a proof.
- The reduction from counting to the renumbering is our own construction. It was checked for all predicates on 3 variables. The upper bound by a counting oracle uses Toda and Watanabe from memory.
- The argument that coherent choices of enumerations force a linear order on the variables is ours. It uses that every tournament on four points contains a transitive triple, which was checked over all 64.
- The definition of ordered surjections was read in a paper that quotes Sam and Snowden. Their own section was not opened.
- That canonical forms of formulas under renaming lie in the polynomial hierarchy is a routine argument, not checked against the literature on formula isomorphism.
- The counts for canonical coordinates are for one canonical form, the least truth table, and for 3 and 4 variables only. The bound on the fraction of sets with a symmetry is ours.
- For 4 variables the checks on renamings ran over a sample of 3000 sets of points, not over all 65,535.
- This round leaves unsatisfiable inputs out. Round 9 fixed the value there as all-false, which adds one condition to every criterion.

**Round 12 items (1 Dec 2026)**

- The reading of the question is ours: three ways of composing the selector with the self-evaluator. The user may mean a fourth.
- Claim 1 and the three composites are elementary and our own. No computation was run in this round.
- Buss's theorem was read in the author's abstract. That the look-up of variable values keeps the problem in NC¹ is routine and was not checked.
- Kannan's theorem was read in secondary statements. The sketch under P = NP is the standard argument, written from memory.
- The lemma of Gutfreund, Shaltiel and Ta-Shma was read in the abstract. The description of its proof is from memory.
- Indirect diagonalisation, its limits, universal circuits and the oracle of Baker, Gill and Solovay are from memory.
- The remark on typed self-interpreters rests on the abstract of Brown and Palsberg. The comparison with our setting is ours.
- The link to Royer's theorem is an analogy. It was not checked against his proof.

**Round 13 items (2 Dec 2026)**

- The operator, the map F\_φ and the correspondence with selectors are elementary and our own.
- That uniformity holds exactly for the maps natural for the selector is our statement. It reduces to the checks of Round 11 and was not tested again.
- The failures of symmetry, dinaturality and Bekić's rule are our own examples. Counts are for two variables only.
- The monotone case is standard lattice theory. That the greedy selectors return the greatest and least fixed points was checked up to 4 variables, with a sample for 4.
- NP-completeness of the existence of a fixed point in a Boolean network was read in secondary statements, which attribute it to Akutsu and others and to Kosub.
- The facts on fixed-point logics were read in lecture notes and in one paper's introduction. PSPACE-completeness of the iteration limit for tuples of formulas is from memory.
- Supported models, the completion of a program and the comparison with the two recursion theorems are from memory and by analogy.
- For Huwig and Poigné the reference was confirmed. The statement was read in a secondary summary.

**Round 14 items (2 Dec 2026)**

- The definition of the basic feasible functionals was read in two recent papers that quote Kapron and Cook. The reduction to decision trees of polynomial depth for predicates on the cube is ours.
- Royer's theorem was read in the abstract. That the greedy selector is its canonical witness is our remark.
- Sun's bound and the theorem of Rivest and Vuillemin were read in abstracts and secondary statements. Their use for predicates on the cube with the group of variable negations is ours. The check for 8 points is a sample of 242 functionals.
- The analysis of types is ours. Atkey's paper was read in the abstract only. Whether his system is sound at type 2 in the sense of the basic feasible functionals was not checked; the argument needs only that a term calls its argument polynomially often.
- The statement about finite types in a univalent theory is ours. It rests on the example of Round 9.
- For the phase transition: numbers from the abstract of Bresler and Huang; the easy regime from the abstract of Coja-Oghlan, Krivelevich and Vilenchik; stability from the abstract of Gamarnik; the exception of XOR-SAT from secondary statements. Hardness of refutation above the threshold, the isolation lemma and the oracle argument are from memory.
- The verdict table reflects our reading of the user's claim. The claim is informal and admits other readings.

**Round 15 items (5 Dec 2026)**

- The arithmetical equivalence is elementary, and the wording is ours. The user's recollection matches Round 2 in substance; the sentence as the user states it was not found word for word in the doc.
- The dictionary between arithmetic and circuits is ours. Its entries rest on Cook and Reckhow, Pudlák, and Krajíček and Pudlák, read in abstracts and secondary statements.
- NSETH and Williams' protocol were read in abstracts. The exact scope of the bound 2^(n/2), formulas or circuits, should be checked before it is used.
- The table of sameness by representation is from memory throughout.
- The two separations of selection from equivalence are our examples. The DNF case was checked by script. The other needs a permutation that is hard to invert in the worst case, which exists exactly when P ≠ UP ∩ coUP (Grollmann and Selman; from memory).
- Replacement in Frege systems, the equational reading, coNP-completeness for monotone formulas and the randomised extensional selector are from memory.
- We read point 1 as a slip for P = NP. That is our assumption.
- The probe at the end is a suggestion. Its feasibility was not examined.

**Round 16 items (5 Dec 2026)**

- The numbers for ZF, NF, PA and the beeping machines come from the wiki of the Busy Beaver Challenge, read on 5 Dec 2026 through a tool that summarises pages. The Lean and Rocq files were not opened.
- The convention for the halting state in the 173-state machine was not checked. The comparison with 174 depends on it.
- That no smaller machine was built from Friedman's Π₁ sentence is our reading of the wiki's history, not a statement found there.
- That Friedman's finite forms of Kruskal's theorem are Π₂, and their strength, are from memory.
- The count of bits per machine is a rough count of transition tables. It ignores symmetries.
- The statement that the third case of the trichotomy lost its news is ours. It uses only that a larger machine can contain a smaller one.

**Round 17 items (5 Dec 2026)**

- The design of O'Rear's machine was read in the comment block of zf2.nql, in the local copy of Wade's fork. The facts on the 192-state machine come from the QTH repository's own notes. The third-party repository was not read again today.
- That the 173-state machine keeps the design of the 192-state one rests on two news items and the wiki, not on its files.
- The guess for a modern Friedman machine has no basis beyond the list of routines.
- The reach of ordinal analysis and the strength of hydra statements are from memory.
- Laver tables: read in three sources today. That the statement implies no consistency statement means only that we know of no such result.
- Map theory is from memory.
- The normal form of extended Frege with lines of constant size is a standard argument recalled from memory. It was not checked.
- The lengths of pairing codes were computed (round17.py).

**Round 18 items (6 Dec 2026)**

- The reflection route of section 1 is standard. The statements about extended Frege (Cook 1975; Krajíček–Pudlák 1989, 1998) and about automatability (Atserias–Müller 2019) are from memory and were not re-read.
- FKLS is this document's formulation. No source stating it in this generality was found, and none was searched for at length. Its listed consequences are elementary except the Borchert–Stephan theorem and the oracle.
- The oracle facts come from the abstract of Beigel–Buhrman–Fortnow 1998: P = ⊕P, NP = EXP, P = UP ≠ NP = coNP. Their use against FKLS and against "NP = coNP gives the term" is ours and assumes circuits with oracle gates.
- The witnessing argument of section 3 is ours in this form. It needs the checker to be sound in the standard model and totality to be provable as a bounded-existential statement.
- The fold claim is proved in the text and checked for n ≤ 3. The count of seven clones is Post's classification, from memory, checked on binary and ternary operations with an elementary shortcut.
- Wiki counts were read through a summarising tool, and both pages were cut at 100,000 characters. The Riemann figure is from a repository note seen in a search result. The QTH numbers are from earlier rounds.
- The Laver row was not interpreted: what the 27-state machine tests was not read.
- The circuit version of Λ and the three control machines are suggestions. No state count was estimated.
- "No technique proves a probvious statement independent" states the author's knowledge. It is not a surveyed fact.
- Not re-read this round: Royer 1997; Barak et al. 2001; Kahn–Saks–Sturtevant 1984; Megiddo–Papadimitriou 1991; Valiant–Vazirani 1986; Ó Conghaile 2022; Bürgisser 2000 (seen through citing texts); Bürgisser–Ikenmeyer–Panova 2016; Pipatsrisawat–Darwiche 2011; Atserias–Fichte–Thurley 2011.
- Open: whether FKLS holds relative to some oracle, and whether P ≠ NP, P ≠ ⊕P and P ≠ UP together imply it.

**Round 19 items (6 Dec 2026)**

- Round 18 said permanent versus determinant was open. That was wrong and is corrected. Human review of the two November proofs: none found in coverage up to 5 Dec 2026. I did not open the Lean files.
- Antihydra as a family: Facts 1 to 3 are proved in the text and checked by computation. Open, as far as I know: whether the halting starts have density exactly 0.618; any all-time statement for almost all starts; any nontrivial bound on the frequency of odd terms in one orbit. I found no analogue of Tao's theorem for ⌊3n/2⌋. That is absence of evidence only.
- The first draft of the round gave the range of the counting bound as 1.08·K. The right value is 1.089·K. Corrected in the text and in the checks.
- Extended abstract: items 9 and 10 rest on two standard facts (extra degeneracy; contractible 0-coskeleton), checked by computation only for up to 3 variables. Nothing in it is a complexity result.
- Substitution Frege: the mutual simulation with extended Frege is from memory (Cook–Reckhow 1979; Dowd 1985, unpublished; Krajíček–Pudlák 1989). "System F" was read two ways. The user should say which was meant.
- Probe: the prediction that proved lower bounds land in the consistency band is untested. The control machine decides it.
- Valiant–Vazirani: the Round 18 wording is withdrawn. The split into two cases is exact. That P = BPP is the standard belief is a report of belief.
- The splicing lemma and its two corollaries are ours and elementary. The search logic was checked on all pairs of functions of 3 variables for seven functionals. I did not search for a reference. It is close to the usual reduction of search to decision and may be folklore.
- FKLS: Royer 1997 and Glaßer 2004 were read at the level of abstracts and of one summarising fetch. For Glaßer the abstract states the dichotomy: the class is contained in P, or it contains UP or coUP. That the easy side is exactly the polylog-time decidable languages is Corollary 4.6 as that fetch reported it. I did not read the proof. Borchert–Lozano, Veith, Barak and others, and Beigel–Buhrman–Fortnow are cited from abstracts or memory. Whether FKLS implies that USAT is hard: not known to me. The dichotomy of Rice type is open. Round 20 corrects the rest of this item: the dichotomy is a conjecture of Impagliazzo and others (2017), and FKLS is the deterministic form of their Black-Box Hypothesis.
- From memory, not re-read this round: Karchmer–Wigderson; Razborov 1989 and the fusion method; Skyum–Valiant; Williams; Schaefer; Geiger; Bodnarchuk and others; Gopalan and others; Terras; Tao; Weyl, Koksma, Philipp, Fukuyama; Impagliazzo–Wigderson; Calabro and others; the Schwartz–Zippel lemma; Håstad's bound.
- References: 31 were looked up at Crossref this round. 30 are the cited works. Kreisel–Lacombe–Shoenfield 1959 has no DOI of its own. This checks identity, not content.

**Round 20 items (6 Dec 2026)**

- Round 19 missed the literature on the Black-Box Hypothesis. FKLS is its deterministic form. The sentence "I did not find it stated in this form" is withdrawn.
- Corollary 2 of Round 19 is superseded by the version without one-way functions. The idea is Lemma 4.2 of Impagliazzo and others. Our three-line proof was not checked by machine.
- Ilango's paper of 2025: read in full in Round 21, from the PDF the user supplied. It contains the announcement only. The follow-up was not found on 6 Dec 2026, so whether the hypothesis is false under standard assumptions is still unknown to me.
- Chapman–Williams was read in abstract only. The equivalence for nondeterministic codes is quoted from the abstract.
- The BCSV theorem was read as stated by Glaßer, Travers and Wagner (their Theorem 2.3). The step to "in P relative to every oracle iff decidable in polylog time" is my reading and was not checked against a source.
- Barak and others (section 5, appendix A, section 9), Impagliazzo and others, Atserias–Bulatov–Dawar, Dawar–Wilsenach, Meyer–Opršal, Schnider–Weber and Rossman were read through a fetch tool's account of the full text, not the text itself. Exact numbers should be checked in the papers before reuse.
- Status claims rest on dated sources: "open" for choiceless polynomial time against P on sources up to 2025; for colouring 3-colourable graphs with 6 colours on sources of 2020 to 2023. A newer result may exist.
- Complexitylib is described from its package page of 2 Dec 2026, not from its code. "Not mentioned" does not mean absent.
- The monodromy lemma is ours and trivial. That polymorphisms are the natural operations of the solution functor is the Galois correspondence restated; I did not prove a characterization of all natural transformations.
- The oracle test is an argument about what a proof must use. It is not a theorem that none exists.
- References: the 31 listed under Round 20 sources were each checked at Crossref or DataCite. One further lookup failed and that reference was dropped (Vassiliev 1988).

**Round 21 items (6 Dec 2026)**

- The cohomological form of the CFI twist is elementary and was derived here. I did not find it in this form in a source. The published treatments (Abramsky and others 2015; Ó Conghaile 2022) use another presheaf and were not read in full.
- Line 1: Pago 2023 is known through a summary of its full text: definitions, both theorems, open questions. Its proofs were not read. All other sources of Line 1 were not read in full.
- The remark on subgroups of small index in the hypercube group is my reading. It agrees with the supporting partitions of Pago's appendix as summarized, and was not checked against the paper.
- The suggestion that linear systems with at most one solution stay hard for counting logic rests on memory of the abstract of Gurevich and Shelah 1996.
- The reading of the frontier for 3 against 6 colours, by spheres of growing dimension, is mine and unchecked.
- The odds in the project document are judgments.
- References: 53 DOIs and 4 arXiv records were resolved and compared with the citations. The details are in the last section of the project document.

**Round 22 items (6 Dec 2026)**

- Proposition U is derived here. Its step 4 rests on Lemma 4.2 of Gurevich and Shelah 1996 as read through summaries of the arXiv full text; the first line of the lemma was cut off. The proposition may be in print: Grädel and Pakusa 2019 name multipedes among classes whose isomorphism reduces to linear systems.
- That FPC defines the inverse of a square matrix over a finite field is taken from Dawar and others 2013, read through a summary, which credits work of 2002 and 2009. The step through the transpose is mine.
- The table of best bridges is from memory. No source in it was read in full.
- Krajíček 2026 was read in full. Ilango's report 190 of 2025 is known from its abstract. Rudich 1997 is cited from memory. The exact relation between demi-bits and Rudich's conjecture on NP-natural properties was not checked.
- That minions are functors and their homomorphisms natural transformations is from memory of Barto and others 2021.
- The claims on parametricity (partial injections with equality, all relations without) are standard in form but not checked against a source for a light or soft calculus. The comparison with choiceless polynomial time is a conjecture.
- The affine exception, hypothesis T8, is a pattern noticed here across results cited from memory.
- The load figures descend from the workplan's estimate of 13 runs for a fifth of a weekly allowance, which was itself one account's measurement.
- Facts about Claude Code in the launch package come from its documentation as fetched on 6 Dec 2026.

## Checkpoint log and verification status

All work is saved in this doc; nothing depends on the chat session.

| Checkpoint | Content | State |
| --- | --- | --- |
| CP0 | Outline | Saved |
| CP1 | Sources checked; bottom line, formulation, arguments, justifications, rejoinder, best case | Saved |
| CP2 | Side question | Saved |
| CP3 | Evidence table, workplan, hypothesis-space diagram, read-through | Saved |

CP4, saved: Round 2 replies. Revised weights, the ¬Con(ZFC) question, the guarded presentation, density modulo equivalence, the P/poly correction and the ICC systems. Round 2 used 16 searches and 1 page read, with no sub-agents.

CP5, saved: Round 3 replies. Stratification by exponent, the clocked-machines summary, the two gaps, the Agda tuple, the bridging principle and the representation question. Round 3 used 14 searches and 2 page reads, with no sub-agents. Three items rest on search excerpts only: Friedman 1978, the Coq and calf formalizations, and knotless embedding.

CP6, saved: Round 4. The one-way correction, three readings of BP(ZFC), the mirror bridge, the state of lower bounds, and the autumn 2026 proofs as calibration and as a dated test. Round 4 used 6 searches and 3 page reads, with no sub-agents. The AFP report on the Riemann hypothesis could not be opened; its content is from the search excerpt.

CP7, saved: status note on the public swarm at pequalnp.com. It used 5 searches, 9 page reads of which 3 failed or returned no data, and one repository clone, with no sub-agents.

CP8, saved: status note on the claimed proof of VP ≠ VNP. It used 8 searches, 2 page reads, a repository clone and a reading of the paper's main text and remarks, with no sub-agents.

**Checkpoint 9, 24 Nov 2026.** Round 5 saved. Three reconstructions corrected. New: representation invariance over clocked presentations is equivalent to Π1-completeness. New: eventual lower bounds are Σ2, so an ineffective threshold is a second possible seat of Π1-type incompleteness. The swarm stands near 2,250 checked lemmas, most of them finite circuit cases from outside contributors. OpenAI posted its own VP ≠ VNP proof on 23 Nov and a larger family on 24 Nov. Credence in independence stays at about 4 to 7%. Next: kickoff files for phases 1 and 2, on the user's go-ahead, with an effectivity audit of the two VP ≠ VNP proofs as an added probe.

**Checkpoint 10, 25 Nov 2026.** Round 6 saved. The user confirms the weak reading and now expects a ZFC proof of a bound of the order n^α(n), with a three-year dated test. Kreisel's argument is written out. Withdrawn: the empirical drought as the main prior against the null. Added: the three cases E, B, I, by which the Π1-type null amounts to a new natural Π1 degree. Added: the certification drought as the mirror image of the null. The swarm stands at 6,447 checked lemmas of 15,440 and 14.5 million Lean lines, nearly all finite circuit cases. Credence in independence stays at about 4 to 7%. Proposed probes now number four: exponent ladder, Lean universe audit, effectivity audit, and the size of a machine equivalent to a Π1 bound.

**Checkpoint 11, 25 Nov 2026.** Round 7 saved and the kickoff kit delivered (21 files, tests included). Corrected: the smallest ZF-independent machine has 192 states, not 643. The target sentence is fixed as a Π1 bound on the level of universal search over combinatory logic. Established by the reference run: all 201 satisfiable instances up to 6 leaves have level 8; an explicit 12-leaf instance has level 1713; with the default threshold the machine does not halt before size 2^429. Open for the user: decisions D1 to D4 of the kit. Credence in independence stays at about 4 to 7%.

**Checkpoint 12, 25 Nov 2026.** Round 8 saved and an addendum for the Claude Code chair delivered: rulings on its questions Q5 to Q12, a measured usage watch, two new variants. Corrected: the user's retraction on System F (clocked solvers are representable, typing certifies totality only); the chair's credit watch (it watched the wrong quantity); the chair's pyparsing pin (2.2.0 does not import on Python 3.13). Established with the reference implementation: no satisfiable instance of at most 8 leaves rejects S; a 9-leaf instance of level 1713 exists, so the least valid start value is 9; the first program that simulation cannot settle on the anchor has index 61,053. Recorded: the three regimes of the target sentence. Claude Code run: at Step A of phase 0, waiting for the operator. Credence in independence stays at about 4 to 7%.

**Checkpoint 13, 1 Dec 2026.** Round 9 saved. The machine probe is finished and published by the user at github.com/DrPolonsky/QTH: a 174-state machine N with Lean proofs that N halts iff Λ is false and that Λ implies P ≠ NP. Verified here: the repository's check passes on Linux from a fresh clone (Lean 4.35.0, build from source, the three standard axioms only), and an independent counter finds 174 states. Corrected: three statements of the trichotomy (the middle case is "ZFC proves Λ"; "exactly one" fails in the README's wording; the 174 is conditional where the 192 is not). New topic: extensional and invariant selectors. Corrected: the user's claim that the greedy selector is invariant under permutations of the variables; no extensional selector is. Established by our own derivations with brute-force checks: the exact class of substitutions that preserve the greedy selector, and that restriction-compatible selectors are Boolean term orders. Located in the literature: Royer's polynomial-time analogue of Kreisel–Lacombe–Shoenfield, which fails if P = NP. Credence in independence stays at about 4 to 7%.

**Checkpoint 14, 1 Dec 2026.** Round 10 saved. Answered: no variant of SAT with non-commutative connectives removes the swap obstruction. By Lewis's dichotomy every NP-complete satisfiability problem over a set of connectives contains a swap-symmetric formula with no symmetric solution, and the single non-commutative connective x ∧ ¬y is already such a set. Located: where symmetric selection does exist (Horn formulas, width 1, unique solutions, random sampling). Established with checks up to dimension 4: the greedy selector is natural for the degeneracies and connections of the cube category, conditional for faces and diagonals, and fails for symmetries and reversals. Pointer: Kahn, Saks and Sturtevant on evasiveness. Credence in independence unchanged.

**Checkpoint 15, 1 Dec 2026.** Round 11 saved. Established, with proofs and small-case checks: an extensional selector is natural for no bijection of a cube except the identity; hence for at most one surjection per kernel partition; the selectors given by linear orders, the greedy one among them, are natural for exactly one, so their class cannot be enlarged. That class is the category of ordered surjections of Sam and Snowden on the points of the cubes; the semi-simplicial category on variables is its part made of renamings, and is maximal there. For single connectives the class is the maximal clone of 1-reproducing functions. Located where the complexity sits: the retraction to fibre maxima is as hard as SAT, the renumbering as hard as counting. Symmetry beyond the budget needs orbit-valued output, a weak order, randomness or syntax.

**Checkpoint 16, 1 Dec 2026.** Round 12 saved. Self-evaluation of formulas has polynomial size (Buss). Its negation has no code at its own level (Cantor), with or without P = NP. Three ways of adding the selector give no contradiction, because the selector does not shorten the evaluator. The stratified forms of the idea are known theorems: Kannan (P = NP gives lower bounds nᵏ for P, for each k), Gutfreund, Shaltiel and Ta-Shma (refuters), indirect diagonalisation. The bare composite relativises, and so do Rounds 9 to 11. The credence in independence is unchanged.

**Checkpoint 17, 2 Dec 2026.** Round 13 saved. The selector defines a partial extensional fixed-point operator on tuples of formulas, fix F = ε(Fix F). It is the selector in another presentation: existence of a fixed point is NP-complete, and the operator is polynomial-time exactly when P = NP. Laws: the fixed-point identity holds; uniformity holds exactly for the maps natural for the selector; symmetry, dinaturality and Bekić's rule fail; the product of selection functions holds. On monotone tuples the operator is total, equals the greatest or least fixed point, needs n rounds and no selector, and satisfies all the laws with full symmetry. Three notions and three classes: least fixed point in P, chosen fixed point in NP, iteration limit in PSPACE. Script round13.py.

**Checkpoint 18, 2 Dec 2026.** Round 14 saved. First: the feasible functionals are the oracle-polynomial-time ones; on the cube they are decision trees of polynomial depth; the selector needs 2ⁿ − 1 queries and is not among them; invariance under a group transitive on the points costs at least 2^(n/3) queries, and all 2ⁿ if the two constants are separated; P versus NP lies in the gap between text and values (Royer). Second: the type with a function argument is the black-box type; the syntactic type with a specification is inhabited exactly when P = NP, and its certified form asks for provable correctness, a Π₁ statement; the user's vector type was corrected to Vec Bool n; over finite types up to bijection no selector exists. Third: the claim about the phase transition is false as stated: search is hard below the threshold, naturality becomes trivial with one witness, and the known continuity argument proves instability, not infeasibility; for oracle functionals the claim is true and is the query bound. Script round14.py.

**Checkpoint 19, 5 Dec 2026.** Round 15 saved, with a refresher of the whole inquiry. The analogue of the arithmetical remark: sameness of circuits is coNP-complete; short certificates for all of it exist exactly when NP = coNP, and a decision exactly when P = NP. The (f, g) space is flat in f in the uniform and per-length readings; its real coordinates are the strength of the certifier and, across representations, succinctness. Corrections to the four points: point 1 needs P = NP; a selector decides equivalence only on domains closed under ⊕, and extensionality plays no part in that; selection and equivalence separate in both directions on other domains. The Gödel route to a finite diagonalisation stalls, because finite consistency statements have short proofs; what survives is the open problem of optimal proof systems, which is stronger than NP ≠ coNP. Script round15.py.

**Checkpoint 20, 5 Dec 2026.** Round 16 saved. Friedman's explicit Π₁ sentence gave the first machine independent of set theory, with 7910 states, and has not been used since; proof search in lean calculi now gives 173 states for ZF and 159 for NF. Statements of the Π₂ kind are at 26 to 59 states in the beeping hierarchy. A very small independent machine is conceivable, with a floor of 6 states, but not by design from a Friedman sentence. News for the QTH statement: the bound for ZF went from 192 to 173 between 21 Nov and 3 Dec 2026, below the 174 states of the QTH machine, so the third case of the trichotomy no longer gives a new bound. Next: the specification of a twin of Λ for a fixed proof system.

**Checkpoint 21, 5 Dec 2026.** Round 17 saved. States pay for distinct routines, not for data. The proof-search machines have no syntax handling: formulas and proofs are numbers, nothing is parsed or rejected, the logic has no side conditions, and set theory is one scheme. In the 192-state machine the calculus is about 155 states of program on a 37-state engine. A Friedman sentence needs more distinct routines, and its program was never ported or optimised. No tiny natural combinatorial Π₁ bound on Con(ZFC) is known: ordinal analysis gives tiny Π₂ statements far below ZFC, and large-cardinal combinatorics gives heavy Π₁ statements. For the probe: commands with small indices, total commands, and a measure of proof length that is additive, which Cantor pairing is not.

**Checkpoint 22, 5 Dec 2026.** Side request, answered in a separate doc: [BB(6): the landscape, cryptids, and the simplest Collatz-type problems](https://claude.ai/artifact/W7SiRWTLoUUso7dHqzrGoJ). Recorded there: S(6) > 2↑↑↑5 (champion of 25 June 2025, Rocq proof linked on the wiki); 515 holdouts on 29 November 2026; about twenty cryptids; Antihydra halts iff the orbit of 8 under n ↦ ⌊3n/2⌋ ever has more than twice as many odd as even terms. Checked by direct simulation: the 5-state winner, Antihydra's rule (23 applications), Bigfoot's rules (33 applications). Scripts: bb6\_checks.zip. The credence in independence is unchanged (4–7%). Still open: the choice of proof system for the Round 17 probe.

**Checkpoint 23, 6 Dec 2026.** Round 18 saved. Established: a solver's certificates of equivalence are substitution instances of its soundness tautologies; NP = coNP gives the type of a selector-or-refuter, P = NP the term, and one oracle (P = UP = ⊕P, NP = coNP = EXP) separates them; a fold with a small carrier cannot decide SAT; Boolean functions carry the cubical structures of exactly seven clones, and solution sets a simplicial structure whose augmentation is SAT. Proposed: the feasible Kreisel–Lacombe–Shoenfield hypothesis as the code-level form of the coherence idea, strictly stronger than P ≠ NP relative to that oracle. Assessed: the band of QTH v1 does not bear on the null hypothesis; three control machines would show what the band measures. Scripts: round18\_checks.zip. The credence in independence is unchanged (4–7%). Open with the user: the proof system for the Round 17 probe, and whether to pursue FKLS.

**Checkpoint 24, 6 Dec 2026.** Round 19 saved. Corrected: permanent versus determinant is proved (Lean, 23 Nov 2026), not open; the Round 18 wording on Valiant–Vazirani is withdrawn. Antihydra as a family: the first K parities of ⌊3n/2⌋ are exactly uniform over the residues mod 2ᴷ; the density of starts that halt by index 3u is an explicit sum with limit (√5 − 1)/2 ≈ 0.618 and rate 0.945 per step; nothing is proved past about 1.09·K terms, and for one orbit only non-periodicity. SAT is the augmentation of the simplicial set of solution sets and the unique ∨-augmentation of the semi-cubical set of formulas; the homotopy type is two points, so the content is in the algebra, the co-clones and size. Valiant–Vazirani gives an exact split: P ≠ NP iff unique-witness instances are hard, or they are easy and P ≠ RP. New: the splicing lemma. Every polynomial-time extensional functional on circuits has a polynomial-time difference finder, and with injective one-way functions it is blind to almost every single point. FKLS implies P ≠ NP by an adversary argument, cannot relativize, and is known for regular and counting properties from P ≠ UP; the step from blindness to few queries is open. Checks: round19\_checks.zip, all pass. Open for the user: which system F was meant; the proof system for the probe; whether to run the control machine. Credence in independence stays at about 4 to 7%.

**Checkpoint 25, 6 Dec 2026.** Round 20 saved. Corrected: FKLS is the deterministic form of the Black-Box Hypothesis (Barak and others 2001, Conjecture 5.1; Impagliazzo and others 2017), and known results cover most of the table of Round 19; the splicing lemma was not found. Corollary 2 now needs only NP ≠ RP. A refutation of the scaled-down Rice conjecture was announced in 2025 and not seen. Library: build on Complexitylib (Lean 4), and add semantic functionals and the splicing lemma first. Program: obstruction by naturality has precedents (Smale; Herlihy–Shavit; evasiveness; symmetric circuits; polymorphisms). Each has a lemma that turns cost into structure. General circuits have none, and by the oracle test structure alone cannot obstruct. Amendment: aim at natural operations and invariant decisions, not at selectors. Natural examples: H-colouring and Boolean CSP (proved, conditional); XOR-SAT and the permanent against symmetric computation (proved, unconditional); approximate colouring and choiceless polynomial time (open). Parked in the workplan: the control machine and the proof system for the probe. Credence in independence stays at about 4 to 7%.

**Checkpoint 26, 6 Dec 2026.** Round 21 saved. The project document for the follow-up program exists: [Intensional metatheory](https://claude.ai/artifact/PEBMf1jen8hJ9mA4DzxyR6). A bridge is a cost-to-structure lemma plus an obstruction. The document has a template with four tests, Lines 1 to 3 and a scouting line, and a roadmap with three gates. Ilango 2025 was read in full: it holds only the announcement of the refutation of the scaled-down Rice conjecture, and the follow-up is unseen. Corrected: such a refutation need not contradict the conjecture of IKKMR. New: the CFI twist as a class in H¹, checked numerically; the table of group order against graph size for hypercubes; two open questions for symmetric solvers. Files: line1\_twist\_check.py with its log, and project\_citation\_check.json. Parked as before: the QTH workplan, the control machine, the proof system for the probe. Credence in independence stays at about 4 to 7%.

**Checkpoint 27, 6 Dec 2026.** Round 22 saved. Krajíček 2026 read in full and summarized: it relates to the natural-proofs barrier through demi-bits and through Ilango's second paper, so unprovability against all proof systems is obtained from the barrier in its nondeterministic form. New: Proposition U, that FPC cannot decide solvability of linear systems with at most one solution, derived from Gurevich and Shelah 1996 and awaiting audit; the table of kernels and cokernels; the affine exception as hypothesis T8; name-parametric terms as a typed route to symmetric computation. Answered: the best bridges for unrestricted Boolean code, positive examples for SAT, four upgrades of the simplicial picture, and that no ICC foundation is needed. The project document is revised: no dates, attributed targets, a main expedition with six teams, load profiles. The launch package bridges-kit.zip is delivered. Files: unique\_solution\_check.py with its log, round22\_citation\_check.json. Credence in independence stays at about 4 to 7%.

**How each kind of claim was checked.**

- *Read from a source or its abstract this session:* the ETH refutation and its follow-ups; Ben-David's statement of the theorem; Aaronson's survey; the Kurtz–O'Donnell–Royer invariance statement; Oliveira's survey; Montalbán–Walsh; Pudlák's bounds and conjecture; Hutter; Cook; Friedman's conjecture; Williamson; constructive separations. For ETH I read Wikipedia and three follow-up papers, not the two original manuscripts.
- *Derived here:* the dichotomy proof sketch; the Σ1-soundness reading; the ZFC form of the fast-growth conclusion; the general Π1 lemma; side-question items 2 to 11; the padding argument. These use standard techniques and have had no independent referee.
- *Background knowledge, not re-checked:* absoluteness of arithmetic; the three barriers; interpretability of type theories in ZFC; Gödel's letter; the Paris–Harrington method; the examples in A6 and A7.

**Session cost.** One session with no sub-agents: 19 searches and 10 page reads. I cannot see your credit meter from here.

## References

Pages opened or excerpted this session.

**P vs NP and independence**

- Aaronson, [Is P versus NP formally independent?](https://logic.amu.edu.pl/images/4/4b/Compcompcol.pdf) (2003)
- Ben-David, [Can the P vs NP question be independent of the axioms of mathematical reasoning?](https://simons.berkeley.edu/sites/default/files/docs/17458/shaibendavidtfcsjointslides.pdf) (talk slides)
- Chow and Urquhart, FOM thread of October 2008: [Urquhart](https://www.cs.nyu.edu/pipermail/fom/2008-October/013063.html), [Chow](https://cs.nyu.edu/pipermail/fom/2008-October/013064.html), [Chow](https://cs.nyu.edu/pipermail/fom/2008-October/013071.html)
- Kurtz, O'Donnell and Royer, [How to prove representation-independent independence results](https://people.cs.uchicago.edu/~odonnell/OData/Technical_Papers/Logical_Independence/description.html) (1987)
- Cook, [The P versus NP problem](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)
- Williamson, [On the difficulty of proving P equals NP in ZFC](https://arxiv.org/abs/1907.11707v2) (2019); Dowd, [reply on FOM](https://cs.nyu.edu/pipermail/fom/2020-February/022033.html) (2020)
- Friedman, [grand conjectures](https://cs.nyu.edu/pipermail/fom/1999-April/003014.html) (FOM, 1999)
- Aaronson, [Is the P vs. NP problem ill-posed?](https://scottaaronson.blog/?p=1948)

**Metamathematics of complexity**

- Oliveira, [Meta-mathematics of computational complexity theory](https://arxiv.org/html/2504.04416v1) (2025)
- Chen, Li and Oliveira, [On the unprovability of circuit size bounds in intuitionistic S¹₂](https://arxiv.org/pdf/2404.11841)
- Atserias and Müller, [From Gödel incompleteness to the consistency of circuit lower bounds](https://www.alphaxiv.org/abs/2604.25251) (2026)
- [Meta-mathematics of algebraic complexity](https://eccc.weizmann.ac.il/report/2026/277/) (ECCC TR26-277)
- Chen, Jin, Santhanam and Williams, [Constructive separations and their consequences](https://theoretics.episciences.org/12881)

**Proof theory and proof length**

- Montalbán and Walsh, [On the inevitability of the consistency operator](https://arxiv.org/abs/1708.07615v2)
- Pudlák, [On the length of proofs of finitistic consistency statements](https://webarchiv.lib.cas.cz/wayback/20110903002939/http://www.math.cas.cz/%7Epudlak/fin-con.pdf) (1986); [The lengths of proofs](https://users.math.cas.cz/~pudlak/length.pdf); [Incompleteness in the finite domain](https://arxiv.org/abs/1601.01487v2) (2017)
- Freund and Pakhomov, [Short proofs for slow consistency](https://arxiv.org/abs/1712.03251v2)
- Hutter, [The fastest and shortest algorithm for all well-defined problems](https://arxiv.org/abs/cs/0206022)
- Calude and Jürgensen, [Is complexity a source of incompleteness?](https://arxiv.org/abs/math/0408144)

**October 2026**

- Wikipedia, [Exponential time hypothesis](https://en.wikipedia.org/wiki/Exponential_time_hypothesis)
- [ETH is Dead, Long Live SH](https://arxiv.org/pdf/2611.02650)
- [The Hyperclique Hypothesis is False](https://arxiv.org/pdf/2611.03880)
- [Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors](https://arxiv.org/pdf/2611.06231)

**Round 2**

- Kreisel's conservativity result, as stated in [A variety of partially conservative sentences](https://arxiv.org/pdf/2412.08208)
- Orey–Hájek characterization, as stated in [Provability and interpretability logics with restricted realizations](https://arxiv.org/pdf/2006.10539)
- [Current research on Gödel's incompleteness theorems](https://arxiv.org/pdf/2009.04887)
- Avigad, [FOM note on true Π1 sentences and provably total functions](https://cs.nyu.edu/pipermail/fom/2013-August/017517.html)
- Pour-El and Kripke's theorem, as stated in [There are no minimal essentially undecidable theories](https://arxiv.org/pdf/2207.08174)
- Atserias and Müller, [arXiv listing](https://arxiv.org/abs/2604.25251)
- Baillot and Terui, [Light types for polynomial time computation in lambda-calculus](https://arxiv.org/abs/cs/0402059)
- Atassi, Baillot and Terui, [Type inference in dual light affine logic](https://lmcs.episciences.org/1234)
- Terui, [Light affine lambda calculus and polynomial time strong normalization](https://link.springer.com/article/10.1007/s00153-007-0042-6); [Light affine set theory](https://api.philpapers.org/rec/TERLAS)
- Gaboardi and Ronchi Della Rocca, [A soft type assignment system for λ-calculus](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi07csl.pdf); [Type inference for a polynomial lambda calculus](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi08types.pdf)
- Gaboardi, Marion and Ronchi Della Rocca, [Soft linear logic and polynomial complexity classes](https://cs-people.bu.edu/gaboardi/publication/GaboardiMarionRonchi08lsfa.pdf)
- Baillot, Coppola and Dal Lago, [Light logics and optimal reduction](https://arxiv.org/pdf/0704.2448)
- Buss, [The polynomial hierarchy and intuitionistic bounded arithmetic](https://www.math.ucsd.edu/~sbuss/ResearchWeb/intuitionisticBA)
- Cook and Urquhart, [Functional interpretations of feasibly constructive arithmetic](https://dc2.philarchive.org/rec/COOFIO)
- Dal Lago and Gaboardi, [Linear dependent types and relative completeness](https://lmcs.episciences.org/974)
- Mazza and Terui, [Parsimonious types and non-uniform computation](https://link.springer.com/10.1007/978-3-662-47666-6_28); Mazza, [Non-uniform polytime computation in the infinitary affine lambda-calculus](https://researchportal.ip-paris.fr/en/publications/non-uniform-polytime-computation-in-the-infinitary-affine-lambda-/)
- Hájek's theorem, as cited in an [FOM thread](https://cs.nyu.edu/pipermail/fom/2011-December/016119.html)
- Pellissier and Seiller, [PRAMs over integers do not compute maxflow efficiently](https://arxiv.org/abs/1811.06787v1)

**Round 3**

- [Wells, typability and type checking in System F](https://www.lfcs.inf.ed.ac.uk/events/lics/1994/Wells-Typabilityandtypech.html)
- [Chrząszcz–Schubert, the role of polymorphism in soft types](https://doi.org/10.1016/j.ic.2015.12.011)
- [Chrząszcz–Schubert, ML with PTIME complexity guarantees](https://core.ac.uk/download/62917338.pdf)
- [Gaboardi–Ronchi Della Rocca, type inference for a polynomial λ-calculus](https://cs-people.bu.edu/gaboardi/publication/GaboardiRonchi08types.pdf)
- [Bellantoni–Cook, safe recursion](https://www.cs.utoronto.ca/~sacook/homepage/ptime.pdf)
- [Gäher–Kunze, the Cook–Levin theorem in Coq](https://drops.dagstuhl.de/opus/volltexte/2021/13915/)
- [Forster–Kunze–Roth, the weak call-by-value λ-calculus is reasonable](https://arxiv.org/pdf/1902.07515)
- [Niu–Sterling–Grodin–Harper, a cost-aware logical framework](https://arxiv.org/abs/2107.04663v2)
- [Friedman, classically and intuitionistically provably recursive functions](https://research.mietek.io/mi.Friedman1978.html)
- [Fellows–Langston, nonconstructive tools for polynomial-time decidability](https://doi.org/10.1145/44483.44491)
- [Mattman–Pavelescu, three thousand obstructions to knotless embedding](https://arxiv.org/abs/2607.01414)
- [Miller–Naimi, detecting intrinsically knotted graphs](https://arxiv.org/pdf/1109.1030)
- [Krajíček–Oliveira, unprovability of circuit upper bounds in PV](https://arxiv.org/abs/1605.00263v3)
- [Turing's completeness theorem, SEP supplement](https://plato.stanford.edu/entries/proof-theory/appendix-b.html)
- [Hartmanis, Feasible Computations and Provable Complexity Properties](https://blackwells.co.uk/bookshop/product/Feasible-Computations-and-Provable-Complexity-Properties-by-Juris-Hartmanis/9780898710274)

**Round 4**

- [Quanta, AI and the Navier–Stokes problem, 8 Sep 2026](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/)
- [Independent verification tracker for the Riemann hypothesis proof](https://riemannhypothesisclaude.org/has-the-riemann-hypothesis-been-solved)
- [AFP report on the Riemann hypothesis announcement](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html)
- [CASRAI on the Yang–Mills existence proof](https://casrai.org/news/ai-rivals-physics-mathematical-challenge-2026)
- [van Melkebeek, a survey of lower bounds for satisfiability](https://eccc.weizmann.ac.il/report/2007/099/download)
- [Williams, thesis on time–space lower bounds](https://www.csd.cmu.edu/sites/default/files/phd-thesis/CMU-CS-07-147.pdf)
- [Chen–Jin–Williams, hardness magnification for all sparse NP languages](https://eccc.weizmann.ac.il/report/2019/118/download)
- [Computational Complexity blog, "Respect the P v NP Problem", 10 Jun 2026](https://blog.computationalcomplexity.org/2026/06/respect-p-v-np-problem.html)

**Swarm status note**

- [pequalnp.com](https://pequalnp.com/), with its [method page](https://pequalnp.com/how) and [about page](https://pequalnp.com/about)
- [Proofs repository](https://github.com/brilliant-hq/pequalnp-proofs)
- [GeekNews summary with Hacker News comments](https://news.hada.io/topic?id=37682)
- [Cubic lower bounds for the permanent in odd characteristic, arXiv 2610.40484](https://arxiv.org/pdf/2610.40484)
- [Lean-verified quadratic border bound for the power sum, arXiv 2606.13628](https://arxiv.org/pdf/2606.13628)
- [Kumar–Volk, a lower bound on determinantal complexity](https://arxiv.org/pdf/2009.02452)

**VP ≠ VNP note**

- [anthropics/formal-math, folder vp-vnp, with paper.pdf](https://github.com/anthropics/formal-math)
- [Hexagon record 2611.00954v1](https://hexagonmath.org/2611.00954v1)
- [Forbes–Kumar–Saptharishi, functional lower bounds for arithmetic circuits](https://drops.dagstuhl.de/opus/volltexte/2016/5826/)
- [Grenet et al., symmetric determinantal representations, citing Bürgisser's Boolean parts](https://arxiv.org/pdf/1007.3804)
- [Intractability of Hilbert's Nullstellensatz implies algebraic hardness of permanent, arXiv 2606.25121](https://arxiv.org/pdf/2606.25121)
- [Status tracker for the claim](https://vibemathlab.com/guide/is-vp-vs-vnp-solved)

**Round 5 sources**

- I. C. Oliveira, Meta-Mathematics of Computational Complexity Theory, ECCC TR25-041 and SIGACT News Complexity Theory Column 118 (2025). https://eccc.weizmann.ac.il/report/2025/041
- L. Chen, J. Li, I. C. Oliveira, Reverse Mathematics of Complexity Lower Bounds, ECCC TR24-060, FOCS 2024. https://eccc.weizmann.ac.il/report/2024/060/
- P. Pudlák, Incompleteness in the finite domain, Bulletin of Symbolic Logic 23 (2017). https://arxiv.org/abs/1601.01487
- E. Khaniki, New relations and separations of conjectures about incompleteness in the finite domain, Journal of Symbolic Logic (2021). https://arxiv.org/abs/1904.01362
- Simons Institute, Meta-Complexity program (2023). https://old.simons.berkeley.edu/node/18512
- OpenAI, openai/math repository, commit 3344da5 of 24 Nov 2026: history.md, lean/docs/379.md, and the READMEs of VP and VNP are different; Paths, trees and grids separate Valiant's hierarchy; Circuit lower bounds for Hamiltonian cycle and the permanent; The logarithmic exponent of integer multiplication on tapes. https://github.com/openai/math
- brilliant-hq/pequalnp-proofs, commit 2412d8a of 24 Nov 2026, including notes/note-1-edge-function-exact-size.md. https://github.com/brilliant-hq/pequalnp-proofs
- pequalnp.com front page, about page, feed and news, as indexed on 23 to 24 Nov 2026. https://pequalnp.com
- Press snapshots of the swarm counters: FourWeekMBA (23 Nov), pasqualepillitteri.it (23 Nov), traictory.com (24 Nov).
- From memory, not re-read: Hartmanis and Hopcroft, Independence results in computer science (1976); Levin, Universal sequential search problems (1973); Razborov, Unprovability of lower bounds on circuit size in certain fragments of bounded arithmetic (1995); Beklemishev, Proof-theoretic analysis by iterated reflection (2003).

**Round 6 sources**

- A. Montalbán, J. Walsh, On the inevitability of the consistency operator, Journal of Symbolic Logic 84 (2019). https://arxiv.org/abs/1708.07615
- C. S. Calude, H. Jürgensen, Is complexity a source of incompleteness? (2004). https://arxiv.org/abs/math/0408144
- J. D. Hamkins, A. Miasnikov, The halting problem is decidable on a set of asymptotic probability one, Notre Dame J. Formal Logic 47 (2006). https://arxiv.org/abs/math/0504351
- S. Aaronson, BusyBeaver(6) is really quite large (2025). https://scottaaronson.blog/?p=8972
- A. Yedidia, S. Aaronson, A relatively small Turing machine whose behavior is independent of set theory (2016). https://arxiv.org/abs/1605.04343
- M. Hutter, The fastest and shortest algorithm for all well-defined problems (2002). https://arxiv.org/abs/cs/0206022
- T. Seiller, L. Pellissier, U. Léchine, Unifying lower bounds for algebraic machines, semantically. https://arxiv.org/abs/1811.06787
- E. Allender, The new complexity landscape around circuit minimization (survey). https://par.nsf.gov/servlets/purl/10167515
- C. Murray, R. Williams, On the (non) NP-hardness of computing circuit complexity. https://eccc.weizmann.ac.il/report/2014/164/
- S. Hirahara, NP-hardness of learning programs and partial MCSP (FOCS 2022).
- R. Ilango, SAT reduces to the minimum circuit size problem with a random oracle. https://eccc.weizmann.ac.il/report/2023/165/
- NP-hardness of the minimum circuit size problem from well-studied assumptions (IEEE). https://ieeexplore.ieee.org/iel8/11368763/11368766/11369200.pdf
- pequalnp.com front page, about page, papers page and a contributor page, as indexed on 25 Nov 2026; brilliant-hq/pequalnp-proofs at commit 57c0cd3.

**Round 7 sources**

- bbchallenge wiki, Logical independence (read 25 Nov 2026). https://wiki.bbchallenge.org/wiki/Independence\_from\_ZFC
- bbchallenge wiki, BB(6). https://wiki.bbchallenge.org/wiki/BB(6)
- The bbchallenge Collaboration, Determination of the fifth Busy Beaver value (2025). https://arxiv.org/abs/2509.12337
- J. Chang, ZF192: paper and Lean proof, commit 88c1fdb. https://github.com/jamesyc/BusyBeaver
- S. O'Rear, NQL and the 748-state ZF machine, commit 0b8032c. https://github.com/sorear/metamath-turing-machines
- J. Riebel, The undecidability of BB(748), bachelor thesis (2023). https://www.ingo-blechschmidt.eu/assets/bachelor-thesis-undecidability-bb748.pdf
- A. Yedidia, S. Aaronson, A relatively small Turing machine whose behavior is independent of set theory (2016). https://arxiv.org/abs/1605.04343
- J. Tromp, The largest number representable in 64 bits (2026 revision); OEIS A333479. https://tromp.github.io/blog/2026/01/28/largest-number-revised
- Busy Beaver Gauge, binary lambda calculus. https://bbgauge.info/binary-lambda-calculus.html
- Claude Code documentation: subagents; model configuration. https://code.claude.com/docs/en/sub-agents.md
- The kickoff kit pih-kit.zip: SPEC.md, WORKPLAN.md, REFERENCES.md, ref/pi\_ref.py.

**Round 8 sources**

- Claude Code documentation, status line: rate limit fields, refresh interval, workspace trust (read 25 Nov 2026). https://code.claude.com/docs/en/statusline.md
- Claude Code documentation, hooks: PostToolUse, PostToolBatch, additionalContext. https://code.claude.com/docs/en/hooks.md
- Claude Code documentation, costs: /usage, subagent usage, the spinner token count. https://code.claude.com/docs/en/costs.md
- A. J. Wade, fork of NQL with a lambda-calculus evaluator, commit 92375ea. https://github.com/andrew-j-wade/metamath-turing-machines
- U. Dal Lago, S. Martini, An invariant cost model for the lambda calculus (2005); The weak lambda calculus as a reasonable machine, TCS 398 (2008). https://arxiv.org/abs/cs/0511045
- U. Dal Lago, S. Martini, On constructor rewrite systems and the lambda calculus (2012). Seen in a Mathematical Reviews entry only.
- B. Accattoli, U. Dal Lago, (Leftmost-outermost) beta reduction is invariant, indeed (2016). https://arxiv.org/abs/1601.01233
- Y. Forster, F. Kunze, M. Roth, The weak call-by-value λ-calculus is reasonable for both time and space, POPL 2020. https://arxiv.org/abs/1902.07515
- From memory, not opened: J.-Y. Girard (1972) on System F and second-order arithmetic; J. B. Wells (1999) on typability in System F; M. H. Löb (1976) on second-order propositional logic; P. Giannini, S. Ronchi Della Rocca (1988); P. Baillot, K. Terui, Light types for polynomial time computation in lambda calculus (2009).
- The addendum pih-addendum-01.zip: ADDENDUM-01.md, tools/usage\_watch.py, tools/usage\_watch\_settings.json.

**Round 9 sources**

- The repository of the machine result, commit 5e71294 of 30 Nov 2026. https://github.com/DrPolonsky/QTH
- J. Royer, Semantics versus syntax versus computations: machine models for type-2 polynomial-time bounded functionals, JCSS 54 (1997). Abstract read. https://ieeexplore.ieee.org/document/514726/
- M. Krentel, The complexity of optimization problems (1988), as reported in S. Reith, H. Vollmer. https://arxiv.org/abs/cs/9809116
- M. Escardó, P. Oliva, Selection functions, bar recursion and backward induction, MSCS 20 (2010). https://martinescardo.github.io/papers/selection-escardo-oliva.pdf
- B. Borchert, F. Stephan, Looking for an analogue of Rice's theorem in circuit complexity theory (1997). https://eccc.weizmann.ac.il/report/1996/060
- L. Hemaspaandra, J. Rothe, A second step towards complexity-theoretic analogs of Rice's theorem (2000). https://arxiv.org/abs/cs/9907038
- L. Hemaspaandra, A. Naik, M. Ogihara, A. Selman, Computing solutions uniquely collapses the polynomial hierarchy, SICOMP 25 (1996). https://epubs.siam.org/doi/10.1137/S0097539794268315
- A. Blass, Y. Gurevich, Equivalence relations, invariants, and normal forms, SICOMP 13 (1984). https://web.eecs.umich.edu/\~gurevich/Opera/55.pdf
- L. Fortnow, J. Grochow, Complexity classes of equivalence problems revisited (2011). https://arxiv.org/abs/0907.4775
- J. Grochow, Polynomial-time axioms of choice and polynomial-time cardinality (2023). https://arxiv.org/abs/2301.07123
- R. Williams, Improving exhaustive search implies superpolynomial lower bounds (2010). https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf
- M. Anderson, A. Dawar, On symmetric circuits and fixed-point logics (2014). https://arxiv.org/abs/1401.1125
- A. Dawar, Limits of symmetric computation, ICALP 2024; and his slides on symmetric circuits. https://www.cl.cam.ac.uk/\~ad260/talks/indouk.pdf
- A. Dawar, G. Wilsenach, Symmetric arithmetic circuits (2020). https://arxiv.org/abs/2002.06451
- M. Bojańczyk, B. Klin, S. Lasota, S. Toruńczyk, Turing machines with atoms, LICS 2013. https://www.cs.ox.ac.uk/people/bartek.klin/papers/lics13.pdf
- M. Lichter, P. Schweitzer, Choiceless polynomial time with witnessed symmetric choice, JACM 71 (2024). https://arxiv.org/abs/2205.14003
- D. Maclagan, Boolean term orders and the root system B\_n (1999). https://arxiv.org/abs/math/9809134
- Status of the VP ≠ VNP claims. https://blog.computationalcomplexity.org/2026/11/vp-vnp.html and https://insertfuture.com/en/article/anthropic-openai-vp-vnp-proof-ai
- From memory, not opened: A. Sen (1971); M. Jerrum, L. Valiant, V. Vazirani (1986); M. Bellare, O. Goldreich, E. Petrank (2000); M. Yannakakis (1991); S. Skyum, L. Valiant (1985); S. Sam, A. Snowden (2017); B. Barak and others (2001); S. Cook, B. Kapron (1990); J. Cai, M. Fürer, N. Immerman (1992); A. Atserias, A. Bulatov, A. Dawar (2009); F. Gire, H. Hoang (1998).

**Round 10 sources**

- H. Lewis, Satisfiability problems for propositional calculi (1979), as reported in O. Beyersdorff and others, The complexity of propositional implication. https://arxiv.org/abs/0811.0959
- E. Böhler, N. Creignou, S. Reith, H. Vollmer, Playing with Boolean blocks, part I: Post's lattice with applications to complexity theory (2003). https://www.cs.hs-rm.de/\~reith/resources/Veroeffentlichungen/bo-cr-re-vo03.pdf
- V. Dalmau, J. Pearson, Closure functions and width 1 problems, CP 1999. https://justinkennethpearson.github.io/files/pubs/papers/1999\_cp.pdf
- U. Buchholtz, E. Morehouse, Varieties of cubical sets (2017). https://arxiv.org/abs/1701.08189
- nLab, category of cubes. https://ncatlab.org/nlab/show/category+of+cubes
- J. Kahn, M. Saks, D. Sturtevant, A topological approach to evasiveness, Combinatorica 4 (1984). https://link.springer.com/doi/10.1007/BF02579140
- Expositions of that paper: D. Galvin's notes, https://www3.nd.edu/\~dgalvin1/pdf/evasiveness.pdf ; C. Miller, Evasiveness of graph properties and topological fixed-point theorems, https://arxiv.org/abs/1306.0110
- From memory, not opened: L. Valiant, V. Vazirani (1986); A. Bulatov (2017) and D. Zhuk (2017) on the dichotomy; M. Grandis, L. Mauri (2003); R. Brown, P. Higgins on connections; T. Feder, M. Vardi (1998).

**Round 11 sources**

- S. Sam, A. Snowden, Gröbner methods for representations of combinatorial categories, J. AMS 30 (2017): the categories OI and OS. https://arxiv.org/abs/1409.1670
- P. Tosteson, Categorifications of rational Hilbert series and characters of FS^op modules: quotes the definition of ordered surjections. https://arxiv.org/abs/2105.01711
- L. Hemachandra, S. Rudich, On the complexity of ranking, J. Comput. Syst. Sci. 41 (1990) 251–271: P is P-rankable exactly when P = P^#P. Abstract read in a secondary listing. https://doi.org/10.1016/0022-0000(90)90038-M
- J. Goldsmith, M. Ogihara, J. Rothe, Tally NP sets and easy census functions: restates that result as P = PP. Authors from memory. https://arxiv.org/abs/cs/9809002
- The Post lattice sources of Round 10, for the clone of 1-reproducing functions.
- From memory, not opened: S. Toda, O. Watanabe (1992) on counting classes; M. Agrawal, T. Thierauf (2000) on formula isomorphism.

**Round 12 sources**

- S. Buss, The Boolean formula value problem is in ALOGTIME, STOC 1987. https://www.math.ucsd.edu/\~sbuss/ResearchWeb/Boolean
- R. Kannan, Circuit-size lower bounds and non-reducibility to sparse sets (1982). https://dspace.mit.edu/handle/1721.1/149016
- L. Fortnow, R. Santhanam, R. Williams, Fixed-polynomial size circuit bounds (2009): states Kannan's theorem. https://people.csail.mit.edu/rrw/circuit.pdf
- R. Williams, lecture notes: fixed-polynomial circuits for P are open. https://people.csail.mit.edu/rrw/cs294-2018/Ppoly-lbs2.txt
- D. Gutfreund, R. Shaltiel, A. Ta-Shma, If NP languages are hard on the worst-case, then it is easy to find their hard instances, Comput. Complexity 16 (2007). https://link.springer.com/article/10.1007/s00037-007-0235-8
- M. Brown, J. Palsberg, Breaking through the normalization barrier: a self-interpreter for F-omega, POPL 2016. https://popl16.sigplan.org/details/POPL-2016-papers/52/Breaking-Through-the-Normalization-Barrier-A-Self-Interpreter-for-F-omega
- From memory, not opened: F. W. Lawvere (1969) on diagonal arguments; T. Baker, J. Gill, R. Solovay (1975); L. Valiant (1976) on universal circuits; L. Fortnow (2000) and R. Williams (2008 to 2013) on lower bounds for SAT; S. Buss, R. Williams (2012) on the limits of alternation-trading proofs.

**Round 13 sources**

- F. Bridoux, A. Durbec, K. Perrot, A. Richard, Complexity of fixed point counting problems in Boolean networks: recalls that deciding whether a network has a fixed point is NP-complete. https://arxiv.org/abs/2012.02513
- T. Akutsu, survey note on attractors of Boolean networks: NP-completeness of singleton attractors, #P-completeness of counting them. https://www.kurims.kyoto-u.ac.jp/\~kyodo/kokyuroku/contents/pdf/1644-11.pdf
- L. Segoufin, lecture notes on the theorem of Abiteboul and Vianu. https://lsv.ens-paris-saclay.fr/\~segoufin/Varia/MPRI2-Lec6.pdf
- A. Dawar, S. Lindell, S. Weinstein, Infinitary logic and inductive definability over finite structures: the least and partial fixed-point logics on ordered structures. https://repository.upenn.edu/cis\_reports/365
- H. Huwig, A. Poigné, A note on inconsistencies caused by fixpoints in a cartesian closed category, Theoret. Comput. Sci. 73 (1990) 101–112. https://doi.org/10.1016/0304-3975(90)90165-E
- From memory, not opened: Knaster and Tarski; Bekić; Plotkin on uniformity; A. Simpson, G. Plotkin (2000) on axioms for fixed-point operators; K. Clark (1978) on completion; Kleene's two recursion theorems.

**Round 14 sources**

- E. Hainry, B. Kapron, J.-Y. Marion, R. Péchoux, Complete and tractable machine-independent characterizations of second-order polytime: the definition after Kapron and Cook. https://arxiv.org/abs/2208.14739
- J. Royer, Semantics vs syntax vs computations: machine models for type-2 polynomial-time bounded functionals, J. Comput. Syst. Sci. 54 (1997) 424–436. https://surface.syr.edu/lcsmith\_other/19
- R. Atkey, Polynomial time and dependent types, POPL 2024. https://arxiv.org/abs/2307.09145
- X. Sun, Block sensitivity of weakly symmetric functions (2006). https://doi.org/10.1007/11750321\_32
- A. Drucker, Block sensitivity of minterm-transitive functions: states Sun's bound. https://arxiv.org/abs/1001.2052
- Using Brouwer's fixed point theorem (survey chapter): states the theorem of Rivest and Vuillemin for prime powers. https://arxiv.org/abs/1409.7890
- A. Coja-Oghlan, M. Krivelevich, D. Vilenchik, Why almost all satisfiable k-CNF formulas are easy (2007). https://dmtcs.episciences.org/3538
- G. Bresler, B. Huang, The algorithmic phase transition of random k-SAT for low degree polynomials (2021). https://arxiv.org/abs/2106.02129
- D. Gamarnik, The overlap gap property: a topological barrier to optimizing over random structures (2021). https://arxiv.org/abs/2109.14409
- From memory, not opened: K. Mehlhorn (1976); S. Cook, A. Urquhart (1993); B. Kapron, S. Cook (1996); P. Beame and others (1998) on search problems of type 2; L. Valiant, V. Vazirani (1986); U. Feige (2002) on refuting random formulas; A. Bogdanov, L. Trevisan (2006).

**Round 15 sources**

- S. Cook, R. Reckhow, The relative efficiency of propositional proof systems, J. Symb. Logic 44 (1979). https://www.cs.utoronto.ca/\~sacook/homepage/cook\_reckhow.pdf
- J. Krajíček, P. Pudlák, Propositional proof systems, the consistency of first order theories and the complexity of computations, J. Symb. Logic 54 (1989). https://www.karlin.mff.cuni.cz/\~krajicek/scan10.pdf
- A later paper that restates their theorem on almost optimal algorithms. https://link.springer.com/chapter/10.1007%2F10703163\_13
- P. Pudlák, Incompleteness in the finite domain (2017). https://arxiv.org/abs/1601.01487
- T. Dose, An oracle separating conjectures about incompleteness in the finite domain: lists the conjectures. https://arxiv.org/abs/1904.06175
- R. Williams, Strong ETH breaks with Merlin and Arthur (2016). https://arxiv.org/abs/1601.04743
- S. Akmal and others, Improved Merlin–Arthur protocols for central problems in fine-grained complexity (2023). https://link.springer.com/article/10.1007/s00453-023-01102-6
- A. Darwiche, P. Marquis, A knowledge compilation map (2002). https://arxiv.org/abs/1106.1819
- From memory, not opened: Lund, Fortnow, Karloff, Nisan (1990); Carmosino and others (2016) on NSETH; Bryant (1986); Hopcroft and Karp; Meyer and Stockmeyer (1972); Sénizergues (1997); Grollmann and Selman (1988); Krentel (1988); Valiant and Vazirani (1986); Levin (1973).

**Round 16 sources**

- Busy Beaver Challenge wiki, Logical independence: history of machines for ZF, table of results by theory, beeping machines. https://wiki.bbchallenge.org/wiki/Logical\_independence
- Busy Beaver Challenge wiki, Beeping Busy Beaver: the twin prime machine with 18 states. https://wiki.bbchallenge.org/wiki/BBB
- A. Yedidia, S. Aaronson, A relatively small Turing machine whose behavior is independent of set theory (2016). https://arxiv.org/abs/1605.04343
- The bbchallenge collaboration, Determination of the fifth Busy Beaver value: Goldbach with 25 states, Riemann with 744, Antihydra. https://arxiv.org/abs/2509.12337
- T. Stérin, D. Woods, Hardness of busy beaver value BB(15). https://arxiv.org/abs/2107.12475
- Busy Beaver Challenge wiki, Busy Beaver Frontier: Aaronson's conjectures. https://wiki.bbchallenge.org/wiki/Busy\_Beaver\_Frontier
- S. Aaronson, BusyBeaver(6) is really quite large (2025). https://scottaaronson.blog/?p=8972

**Round 17 sources**

- A. Yedidia, S. Aaronson (2016), sections 1 and 3: the choice of Friedman's sentence. https://arxiv.org/abs/1605.04343
- S. Aaronson, Three announcements (2016): O'Rear's direct search with 5349 and 1919 states. https://scottaaronson.com/blog/?p=2741
- Local copy of the NQL repository (fork of A. Wade): README and the notes in zf2.nql. https://github.com/andrew-j-wade/metamath-turing-machines
- J. Ketchersid, verified machines of O'Rear's lineage. https://github.com/jeff87654/busy-beaver/tree/main/ZF
- News item on the 173-state machine. https://runtimewire.com/article/google-deepmind-merges-a-173-state-machine-that-halts-only-if-zf-is-inconsistent
- E. Glazer, post on the proof for the 215-state machine and on Lean and Rocq. https://x.com/ElliotGlazer/status/2113685618773639586
- Busy Beaver Challenge wiki, Logical independence: the calculus of combinators for NF. https://wiki.bbchallenge.org/wiki/Logical\_independence
- P. Dehornoy, survey on elementary embeddings and self-distributivity. https://dehornoy.lmno.cnrs.fr/Surveys/Dgs.pdf
- Non-dyadic Laver algebras (2026). https://arxiv.org/abs/2610.06106
- Busy Beaver Challenge wiki, Lambda calculus. https://wiki.bbchallenge.org/wiki/BB%CE%BB
- From memory, not opened: A. Tarski (1965) on the system S2; K. Grue on map theory; W. Buchholz on hydras; J. Krajíček and P. Pudlák on substitution Frege.

**Round 18 sources**

- R. Beigel, H. Buhrman, L. Fortnow, NP might not be as easy as detecting unique solutions, STOC 1998. https://cis.temple.edu/\~beigel/papers/bbf-oracle-tr.html
- B. Borchert, F. Stephan, Looking for an analogue of Rice's theorem in circuit complexity theory, Math. Log. Q. 46 (2000); ECCC TR96-060. https://eccc.weizmann.ac.il/report/1996/060
- L. Hemaspaandra, J. Rothe, A second step towards complexity-theoretic analogs of Rice's theorem (2000). https://arxiv.org/abs/cs/9907038
- S. Buss, N. Fleming, R. Impagliazzo, TFNP characterizations of proof systems and monotone circuits, ITCS 2023. https://eccc.weizmann.ac.il/report/2022/141/download
- M. Göös et al., Separations in proof complexity and TFNP (2022). https://arxiv.org/pdf/2205.02168v3.pdf
- M. Lichter, B. Pago, Limitations of affine integer relaxations for solving constraint satisfaction problems, ICALP 2025. https://arxiv.org/abs/2407.09097
- U. Dal Lago, S. Martini, M. Zorzi, General ramified recurrence is sound for polynomial time (2010). https://doi.org/10.4204/EPTCS.23.4
- M. Avanzini, U. Dal Lago, On sharing, memoization, and polynomial time, STACS 2015. https://ar5iv.arxiv.org/html/1501.00894
- General ramified recurrence and polynomial-time completeness, arXiv 2205.10348 (2022; submitted by J. Royer). https://export.arxiv.org/abs/2205.10348
- T. Neary, D. Woods, Four small universal Turing machines, Fundamenta Informaticae 91 (2009). https://mural.maynoothuniversity.ie/id/eprint/12416/
- P. Koiran, Shallow circuits with high-powered inputs (2010). https://arxiv.org/abs/1004.4960v1
- P. Bürgisser, Cook's versus Valiant's hypothesis, Theoret. Comput. Sci. 235 (2000). Seen through https://arxiv.org/pdf/1307.3863 and https://arxiv.org/pdf/2606.25121
- bbchallenge wiki, Logical independence. https://wiki.bbchallenge.org/wiki/Logical\_independence
- bbchallenge wiki, Cryptids. https://wiki.bbchallenge.org/wiki/Cryptids
- From memory, not opened: S. Cook 1975; J. Krajíček and P. Pudlák 1989 and 1998; A. Atserias and M. Müller 2019; S. Buss 1986; N. Megiddo and C. Papadimitriou 1991; L. Valiant and V. Vazirani 1986; B. Barak et al. 2001; J. Kahn, M. Saks, D. Sturtevant 1984; A. Ó Conghaile 2022; K. Pipatsrisawat and A. Darwiche 2011; A. Atserias, J. Fichte, M. Thurley 2011; A. Haken 1985; L. Valiant 1977 and 1979; P. Bürgisser, C. Ikenmeyer, G. Panova 2016; E. Post 1941.

**Round 19 sources**

Each reference below was looked up at Crossref on 6 Dec 2026. "Matches" means that the registry's title, first author and year agree with the citation. It says nothing about whether the paper supports the claim made from it. No record carried a retraction, correction or expression of concern. Only Crossref was read for such notices.

| Citation | Verdict | DOI |
| --- | --- | --- |
| L. Valiant, V. Vazirani, NP is as easy as detecting unique solutions, Theoret. Comput. Sci. 47 (1986) | matches | [10.1016/0304-3975(86)90135-0](https://doi.org/10.1016/0304-3975%2886%2990135-0) |
| R. Beigel, H. Buhrman, L. Fortnow, NP might not be as easy as detecting unique solutions, STOC 1998 | matches | [10.1145/276698.276737](https://doi.org/10.1145/276698.276737) |
| B. Borchert, F. Stephan, Looking for an analogue of Rice's theorem in circuit complexity theory, Math. Logic Quart. 46 (2000) | matches | [10.1002/1521-3870(200010)46:4<489::AID-MALQ489>3.0.CO;2-F](https://doi.org/10.1002/1521-3870%28200010%2946:4%3C489::AID-MALQ489%3E3.0.CO%3B2-F) |
| L. Hemaspaandra, J. Rothe, A second step towards complexity-theoretic analogs of Rice's theorem, Theoret. Comput. Sci. 244 (2000) | matches | [10.1016/S0304-3975(98)00344-2](https://doi.org/10.1016/S0304-3975%2898%2900344-2) |
| C. Glaßer, Languages polylog-time reducible to dot-depth 1/2, J. Comput. System Sci. 73 (2007) | matches; the gap between P and UP quoted in section 7 is taken from the report ECCC TR04-011, listed below | [10.1016/j.jcss.2006.09.004](https://doi.org/10.1016/j.jcss.2006.09.004) |
| J. Royer, Semantics vs syntax vs computations: machine models for type-2 polynomial-time bounded functionals, J. Comput. System Sci. 54 (1997) | matches | [10.1006/jcss.1997.1487](https://doi.org/10.1006/jcss.1997.1487) |
| B. Borchert, A. Lozano, Succinct circuit representations and leaf language classes are basically the same concept, Inform. Process. Lett. 59 (1996) | matches | [10.1016/0020-0190(96)00096-8](https://doi.org/10.1016/0020-0190%2896%2900096-8) |
| H. Veith, Succinct representation, leaf languages, and projection reductions, Inform. and Comput. 142 (1998) | matches | [10.1006/inco.1997.2696](https://doi.org/10.1006/inco.1997.2696) |
| B. Barak, O. Goldreich, R. Impagliazzo, S. Rudich, A. Sahai, S. Vadhan, K. Yang, On the (im)possibility of obfuscating programs, J. ACM 59 (2012); first at CRYPTO 2001 | matches | [10.1145/2160158.2160159](https://doi.org/10.1145/2160158.2160159) |
| S. Akiyama, C. Frougny, J. Sakarovitch, Powers of rationals modulo 1 and rational base number systems, Israel J. Math. 168 (2008) | matches | [10.1007/s11856-008-1056-4](https://doi.org/10.1007/s11856-008-1056-4) |
| T. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022); preprint 2019 | matches | [10.1017/fmp.2022.8](https://doi.org/10.1017/fmp.2022.8) |
| R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) | matches | [10.4064/aa-30-3-241-252](https://doi.org/10.4064/aa-30-3-241-252) |
| T. Schaefer, The complexity of satisfiability problems, STOC 1978 | matches | [10.1145/800133.804350](https://doi.org/10.1145/800133.804350) |
| P. Gopalan, P. Kolaitis, E. Maneva, C. Papadimitriou, The connectivity of Boolean satisfiability: computational and structural dichotomies, SIAM J. Comput. 38 (2009) | matches | [10.1137/07070440X](https://doi.org/10.1137/07070440X) |
| S. Cook, R. Reckhow, The relative efficiency of propositional proof systems, J. Symbolic Logic 44 (1979) | matches | [10.2307/2273702](https://doi.org/10.2307/2273702) |
| J. Krajíček, P. Pudlák, Propositional proof systems, the consistency of first order theories and the complexity of computations, J. Symbolic Logic 54 (1989) | matches | [10.2307/2274765](https://doi.org/10.2307/2274765) |
| R. Williams, Nonuniform ACC circuit lower bounds, J. ACM 61 (2014) | matches | [10.1145/2559903](https://doi.org/10.1145/2559903) |
| A. Razborov, S. Rudich, Natural proofs, J. Comput. System Sci. 55 (1997) | matches | [10.1006/jcss.1997.1494](https://doi.org/10.1006/jcss.1997.1494) |
| M. Karchmer, A. Wigderson, Monotone circuits for connectivity require super-logarithmic depth, SIAM J. Discrete Math. 3 (1990) | matches | [10.1137/0403021](https://doi.org/10.1137/0403021) |
| R. Impagliazzo, A. Wigderson, P = BPP if E requires exponential circuits: derandomizing the XOR lemma, STOC 1997 | matches; the registry's title omits the subtitle | [10.1145/258533.258590](https://doi.org/10.1145/258533.258590) |
| C. Calabro, R. Impagliazzo, V. Kabanets, R. Paturi, The complexity of unique k-SAT: an isolation lemma for k-CNFs, J. Comput. System Sci. 74 (2008) | matches | [10.1016/j.jcss.2007.06.015](https://doi.org/10.1016/j.jcss.2007.06.015) |
| F. W. Lawvere, Adjointness in foundations, Dialectica 23 (1969) | matches | [10.1111/j.1746-8361.1969.tb01194.x](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x) |
| A. Razborov, On the method of approximations, STOC 1989 | matches | [10.1145/73007.73023](https://doi.org/10.1145/73007.73023) |
| S. Skyum, L. Valiant, A complexity theory based on Boolean algebra, J. ACM 32 (1985) | matches | [10.1145/3149.3158](https://doi.org/10.1145/3149.3158) |
| D. Geiger, Closed systems of functions and predicates, Pacific J. Math. 27 (1968) | matches | [10.2140/pjm.1968.27.95](https://doi.org/10.2140/pjm.1968.27.95) |
| M. Davis, H. Putnam, A computing procedure for quantification theory, J. ACM 7 (1960) | matches | [10.1145/321033.321034](https://doi.org/10.1145/321033.321034) |
| K. Fukuyama, The law of the iterated logarithm for discrepancies of {θⁿx}, Acta Math. Hungar. 118 (2008) | matches; the registry gives 2007, the year it appeared online | [10.1007/s10474-007-6201-8](https://doi.org/10.1007/s10474-007-6201-8) |
| W. Philipp, Limit theorems for lacunary series and uniform distribution mod 1, Acta Arith. 26 (1975) | matches | [10.4064/aa-26-3-241-251](https://doi.org/10.4064/aa-26-3-241-251) |
| V. Bodnarchuk, L. Kaluzhnin, V. Kotov, B. Romov, Galois theory for Post algebras, Cybernetics 5 (1969) | matches; the record found is part II of the two-part paper | [10.1007/BF01267873](https://doi.org/10.1007/BF01267873) |
| J. Håstad, Almost optimal lower bounds for small depth circuits, STOC 1986 | matches | [10.1145/12130.12132](https://doi.org/10.1145/12130.12132) |
| G. Kreisel, D. Lacombe, J. Shoenfield, Partial recursive functionals and effective operations, in Constructivity in Mathematics (1959) | unverified: no DOI of its own. Crossref's nearest record is a review of the authors' work on effective operations by Y. Moschovakis, J. Symbolic Logic (1966) | [10.2307/2269822](https://doi.org/10.2307/2269822) (the review) |

Not in Crossref, or not papers:

- Anthropic, VP ≠ VNP over every field, paper and Lean development, 23 Nov 2026. https://github.com/anthropics/formal-math/tree/main/vp-vnp
- OpenAI, VP and VNP are different, paper and Lean development, 23 Nov 2026. https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026
- Status of the two proofs a week on (kernel-checked; no human review): https://fourweekmba.com/ai-two-vp-vnp-proofs-checked-whats-verified-a-week-on/
- C. Glaßer, Counting with counterfree automata, ECCC TR04-011 (2004): the gap theorem for balanced regular leaf languages. https://eccc.weizmann.ac.il/report/2004/011
- B. Borchert, F. Stephan, ECCC TR96-060 (1996): report version of the paper above. https://eccc.weizmann.ac.il/report/1996/060
- J. Royer, technical report SU-CIS-94-10 (1994): report version, with the abstract quoted in section 7. https://surface.syr.edu/eecs\_techreports/149
- M. Andrieu, S. Eliahou, L. Vivion, A normality conjecture on rational base number systems, arXiv 2510.11723 (2025); record confirmed at arXiv. https://arxiv.org/abs/2510.11723
- M. Dowd, Model-theoretic aspects of P ≠ NP, manuscript (1985): cited from memory, unpublished, not checked.
- G. Ceitin (1959) on effective operations in constructive metric spaces: cited from memory, not checked.
- Checks for this round: round19\_checks.zip (script, log, README).

**Round 20 sources**

Checked on 6 Dec 2026. "Matches": the registry's title, first author and year agree with the citation. "DOI exists": the DOI is registered at DataCite and is printed on the paper, the registry returned no title, and notices were not checked. No Crossref record carried a retraction, correction or expression of concern. "Read" says how far: F is a fetch tool's account of the full text, A is abstract or statement only, N is not opened.

| Citation | Verdict | Read | DOI |
| --- | --- | --- | --- |
| B. Barak, O. Goldreich, R. Impagliazzo, S. Rudich, A. Sahai, S. Vadhan, K. Yang, On the (im)possibility of obfuscating programs, CRYPTO 2001 | matches | F | [10.1007/3-540-44647-8\_1](https://doi.org/10.1007/3-540-44647-8_1) |
| R. Impagliazzo, V. Kabanets, A. Kolokolova, P. McKenzie, S. Romani, Does looking inside a circuit help?, MFCS 2017 | DOI exists | F | [10.4230/LIPIcs.MFCS.2017.1](https://doi.org/10.4230/LIPIcs.MFCS.2017.1) |
| B. Chapman, R. Williams, Black-box hypotheses and lower bounds, MFCS 2021 | DOI exists | A | [10.4230/LIPIcs.MFCS.2021.29](https://doi.org/10.4230/LIPIcs.MFCS.2021.29) |
| R. Ilango, Gödel in cryptography: effectively zero-knowledge proofs for NP with no interaction, no setup, and perfect soundness, FOCS 2025 | matches | N | [10.1109/FOCS63196.2025.00058](https://doi.org/10.1109/FOCS63196.2025.00058) |
| I. Komargodski, M. Naor, E. Yogev, White-box vs. black-box complexity of search problems, J. ACM 66 (2019) | matches | A | [10.1145/3341106](https://doi.org/10.1145/3341106) |
| D. Bovet, P. Crescenzi, R. Silvestri, A uniform approach to define complexity classes, Theoret. Comput. Sci. 104 (1992) | matches | N | [10.1016/0304-3975(92)90125-Y](https://doi.org/10.1016/0304-3975%2892%2990125-Y) |
| N. Vereshchagin, Relativizable and nonrelativizable theorems in the polynomial theory of algorithms, Izv. Math. 42 (1994) | matches | N | [10.1070/IM1994v042n02ABEH001537](https://doi.org/10.1070/IM1994v042n02ABEH001537) |
| C. Glaßer, S. Travers, K. Wagner, Perfect correspondences between dot-depth and polynomial-time hierarchies, J. Comput. System Sci. 80 (2014) | matches | F, report version | [10.1016/j.jcss.2014.03.006](https://doi.org/10.1016/j.jcss.2014.03.006) |
| L. Hemaspaandra, M. Thakur, Lower bounds and the hardness of counting properties, Theoret. Comput. Sci. 326 (2004) | matches | N | [10.1016/j.tcs.2004.03.004](https://doi.org/10.1016/j.tcs.2004.03.004) |
| S. Smale, On the topology of algorithms, I, J. Complexity 3 (1987) | matches | A | [10.1016/0885-064X(87)90021-5](https://doi.org/10.1016/0885-064X%2887%2990021-5) |
| M. Herlihy, N. Shavit, The topological structure of asynchronous computability, J. ACM 46 (1999) | matches | N | [10.1145/331524.331529](https://doi.org/10.1145/331524.331529) |
| J. Kahn, M. Saks, D. Sturtevant, A topological approach to evasiveness, Combinatorica 4 (1984) | matches | N | [10.1007/BF02579140](https://doi.org/10.1007/BF02579140) |
| A. Björner, L. Lovász, A. Yao, Linear decision trees: volume estimates and topological bounds, STOC 1992 | matches; the registry's title omits the subtitle | N | [10.1145/129712.129730](https://doi.org/10.1145/129712.129730) |
| J.-Y. Cai, M. Fürer, N. Immerman, An optimal lower bound on the number of variables for graph identification, Combinatorica 12 (1992) | matches | N | [10.1007/BF01305232](https://doi.org/10.1007/BF01305232) |
| A. Atserias, A. Bulatov, A. Dawar, Affine systems of equations and counting infinitary logic, Theoret. Comput. Sci. 410 (2009) | matches | F, conference version | [10.1016/j.tcs.2008.12.049](https://doi.org/10.1016/j.tcs.2008.12.049) |
| M. Anderson, A. Dawar, On symmetric circuits and fixed-point logics, Theory Comput. Syst. 60 (2017) | matches; the registry gives 2016 | N | [10.1007/s00224-016-9692-2](https://doi.org/10.1007/s00224-016-9692-2) |
| A. Dawar, G. Wilsenach, Symmetric arithmetic circuits, ICALP 2020; arXiv 2002.06451 | DOI exists; arXiv record confirmed | F, arXiv v3 | [10.4230/LIPIcs.ICALP.2020.36](https://doi.org/10.4230/LIPIcs.ICALP.2020.36) |
| A. Blass, Y. Gurevich, S. Shelah, Choiceless polynomial time, Ann. Pure Appl. Logic 100 (1999) | matches | N | [10.1016/S0168-0072(99)00005-6](https://doi.org/10.1016/S0168-0072%2899%2900005-6) |
| B. Rossman, Choiceless computation and symmetry, in Fields of Logic and Computation, LNCS 6300 (2010) | matches | F | [10.1007/978-3-642-15025-8\_28](https://doi.org/10.1007/978-3-642-15025-8_28) |
| B. Pago, Lower bounds for choiceless polynomial time via symmetric XOR-circuits, MFCS 2023; arXiv 2302.05426 | DOI exists; arXiv record confirmed | A | [10.4230/LIPIcs.MFCS.2023.73](https://doi.org/10.4230/LIPIcs.MFCS.2023.73) |
| N. Immerman, Relational queries computable in polynomial time, Inform. and Control 68 (1986) | matches | N | [10.1016/S0019-9958(86)80029-8](https://doi.org/10.1016/S0019-9958%2886%2980029-8) |
| W. Taylor, Varieties obeying homotopy laws, Canad. J. Math. 29 (1977) | matches | A | [10.4153/CJM-1977-054-9](https://doi.org/10.4153/CJM-1977-054-9) |
| A. Bulatov, P. Jeavons, A. Krokhin, Classifying the complexity of constraints using finite algebras, SIAM J. Comput. 34 (2005) | matches | N | [10.1137/S0097539700376676](https://doi.org/10.1137/S0097539700376676) |
| A. Bulatov, A dichotomy theorem for nonuniform CSPs, FOCS 2017 | matches | N | [10.1109/FOCS.2017.37](https://doi.org/10.1109/FOCS.2017.37) |
| D. Zhuk, A proof of the CSP dichotomy conjecture, J. ACM 67 (2020) | matches | N | [10.1145/3402029](https://doi.org/10.1145/3402029) |
| P. Hell, J. Nešetřil, On the complexity of H-coloring, J. Combin. Theory Ser. B 48 (1990) | matches | N | [10.1016/0095-8956(90)90132-J](https://doi.org/10.1016/0095-8956%2890%2990132-J) |
| S. Meyer, J. Opršal, A topological proof of the Hell–Nešetřil dichotomy, SODA 2025; arXiv 2409.12627 | matches | F, arXiv v2 | [10.1137/1.9781611978322.154](https://doi.org/10.1137/1.9781611978322.154) |
| A. Krokhin, J. Opršal, M. Wrochna, S. Živný, Topology and adjunction in promise constraint satisfaction, SIAM J. Comput. 52 (2023) | matches | A | [10.1137/20M1378223](https://doi.org/10.1137/20M1378223) |
| P. Schnider, S. Weber, A topological version of Schaefer's dichotomy theorem, SoCG 2024; arXiv 2307.03446 | DOI exists; arXiv record confirmed | F, arXiv v1 | [10.4230/LIPIcs.SoCG.2024.77](https://doi.org/10.4230/LIPIcs.SoCG.2024.77) |
| P. Bürgisser, C. Ikenmeyer, G. Panova, No occurrence obstructions in geometric complexity theory, J. Amer. Math. Soc. 32 (2019) | matches; the registry gives 2018 | N | [10.1090/jams/908](https://doi.org/10.1090/jams/908) |
| K. Mulmuley, M. Sohoni, Geometric complexity theory I, SIAM J. Comput. 31 (2001) | matches | N | [10.1137/S009753970038715X](https://doi.org/10.1137/S009753970038715X) |

Not in a registry, or not papers:

- Complexitylib, a Lean 4 library of complexity theory; package page read on 6 Dec 2026. https://reservoir.lean-lang.org/@SamuelSchlesinger/complexitylib
- HardnessReductionsLean, a Lean 4 library of reductions without a machine model. https://github.com/DominikPeters/HardnessReductionsLean/
- Full versions read through a fetch tool: Barak and others, https://www.boazbarak.org/Papers/obfuscate.pdf ; Impagliazzo and others, https://www2.cs.sfu.ca/\~kabanets/papers/Rice-SAT.pdf ; Rossman, https://www.math.utoronto.ca/rossman/yg70.pdf ; Atserias, Bulatov and Dawar, https://www.cl.cam.ac.uk/\~ad260/papers/abd-icalp07.pdf
- C. Glaßer, S. Travers, K. Wagner, ECCC TR05-035: the statement of the BCSV theorem. https://eccc.weizmann.ac.il/report/2005/035
- R. Ilango, ePrint 2025/1296: the site refused the fetch; read in full in Round 21 from the PDF the user supplied. https://eprint.iacr.org/2025/1296
- B. Pago, lecture notes on choiceless polynomial time, ESSLLI 2025: the latest status source I read. https://www.cl.cam.ac.uk/\~btp26/esslli/lecture5.pdf

**Round 21 sources**

The 58 works cited in Round 21 are linked in the [project document](https://claude.ai/artifact/PEBMf1jen8hJ9mA4DzxyR6), with the read depth of each. Read in full: R. Ilango, Gödel in cryptography, ePrint 2025/1296, FOCS 2025, https://doi.org/10.1109/FOCS63196.2025.00058. Read through a summary of the full text: B. Pago, Lower bounds for choiceless polynomial time via symmetric XOR-circuits, MFCS 2023, https://doi.org/10.4230/LIPIcs.MFCS.2023.73.

**Round 22 sources**

Read in full: J. Krajíček, A proof complexity perspective on effectively zero-knowledge proofs, https://arxiv.org/abs/2607.13540. Read in part: Y. Gurevich and S. Shelah, On finite rigid structures, https://doi.org/10.2307/2275675 (arXiv math/9411236); A. Dawar and others, Definability of linear equation systems over groups and rings, https://doi.org/10.2168/LMCS-9%284:12%292013. Abstract only: R. Ilango, The oracle derandomization hypothesis is false (and more) assuming no natural proofs, https://eccc.weizmann.ac.il/report/2025/190/.

Cited from memory, identifiers resolved on 6 Dec 2026 (round22\_citation\_check.json): Rudich 1997, https://doi.org/10.1007/3-540-63248-4\_8; Krajíček and Pudlák 1990, https://doi.org/10.1007/3-540-52753-2\_40; Abu Zaid and others 2014, https://doi.org/10.1007/978-3-662-44522-8\_5; Li and Yang 2022, https://doi.org/10.1145/3519935.3519976; Karp and Lipton 1980, https://doi.org/10.1145/800141.804678; Kannan 1982, https://doi.org/10.1016/S0019-9958%2882%2990382-5; Impagliazzo, Kabanets, Wigderson 2002, https://doi.org/10.1016/S0022-0000%2802%2900024-7; Williams 2014, https://doi.org/10.1145/2559903; Murray and Williams 2018, https://doi.org/10.1145/3188745.3188910; Williams 2008, https://doi.org/10.1007/s00037-008-0248-y; Urquhart 1987, https://doi.org/10.1145/7531.8928; Ben-Sasson and Wigderson 2001, https://doi.org/10.1145/375827.375835; Gamarnik 2021, https://doi.org/10.1073/pnas.2108492118; Bresler and Huang 2022, https://doi.org/10.1109/FOCS52979.2021.00038; Krajíček and Oliveira 2017, https://doi.org/10.23638/LMCS-13%281:4%292017; Li and Oliveira 2023, https://doi.org/10.1145/3564246.3585144; Robere and Zuiddam 2022, https://doi.org/10.1109/FOCS52979.2021.00079; Beeri, Milo, Ta-Shma 1996, https://doi.org/10.1145/237661.237689. Claude Code documentation, read on 6 Dec 2026: https://code.claude.com/docs/en/agents and the pages on subagents, agent teams and workflows linked from it.
