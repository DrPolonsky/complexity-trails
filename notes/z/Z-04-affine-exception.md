# Z-04. The affine exception, and a test of T8

Scout note, 7 Dec 2026. First run; reworked in a second run after the first audit
(`ledger/2026-12-07-Z-04-auditor-1.md`, verdict fail). Nothing here is audited. The
changes are listed in §10. Marks used:

- **[S]** sourced: the statement was read in the full text of the source, page given.
- **[S2]** sourced at second hand: a source read in full reports it; the primary source
  was not opened.
- **[D]** derived here: the argument is given here; not audited.
- **[C]** conjectured. **[O]** open.
- **[U]** claimed in an unrefereed source; the source's own statement of its standing is
  quoted where it gives one. Not a proved result for this note.

Read depths per source are in §8. Steps taken on trust are in §9. Identifiers were
resolved by `checks/Z-04_identifier_check.py` (log `checks/Z-04_identifier_check.log`):
title, first author and year match for every one.

**The question.** In five settings a structural method fails on linear equations over a
finite abelian group, while Gaussian elimination solves them. For each: the method, the
statement of the failure, its source, and whether the hard instances are a twist in the
sense of `STATE.md` E1. Then the test of hypothesis T8.

**What "twist" means below (revised after audit defect 4).** In E1 a twist is a pair of
structures built on one base from two charge vectors (or, for a linear system, two
right-hand sides) whose difference is a non-zero class in a cokernel over a finite abelian
group, and which agree on every small part (local triviality). For a linear system
$Ax=b$ the first half is empty: every system has the solvable partner $Ax=0$, so "twist:
yes" for a hard linear instance says only that it is unsolvable and locally consistent,
which is what any hard instance for a local method must be. So in settings 1 to 4 the
column "Twist" records two things only: the hard instances are linear systems over a
finite abelian group (or CFI-type structures with charges), and whether the twist is
*narrow*, that is, the cokernel is one copy of the group, $H^1\cong G$, as for CFI over a
connected graph. The content of T8 is the first of these.

## 0. Summary

| Setting | Method | Fails when | Source of the failure | Twist |
| --- | --- | --- | --- | --- |
| FPC, $C^\omega_{\infty\omega}$ | $C^k$-invariance (bijective games) | exactly when the core pp-constructs equations over a non-trivial finite abelian group (finite templates) | ABD Thm 10, p. 1672 [S]; ABD Cor. 23 [S, via S-02]; "exactly": Bodirsky, Rydval Thm 1.1 (p. 3) [S, a compilation of cited results]; my derivation [D] | yes, narrow ($a\in G$) |
| Bounded width | $(k,l)$-consistency, Datalog | exactly when the core does not omit TCT types 1, 2; equivalently pp-constructs 3-LIN$(p)$ | Barto, Kozik 2014, Conj. 4.3 proved (p. 3:7, Thm 6.6 p. 3:10) [S]; BKW Thms 66, 67 (p. 31) [S] with [S2] for Feder, Vardi | yes, narrow (Tseitin over $G$) |
| Resolution, bounded-depth Frege, PC over $\mathbb R$ | width; closure under pp-interpretations | exactly when the language has unbounded width, i.e. pp-interprets 3LIN$(G)$ | Atserias, Ochremiak, Thm 1 and Cor. 1 (pp. 3–4), Thm 11 (p. 47), Thm 12 (p. 48), Lemma 23 (p. 49) [S] | yes, narrow |
| Sums of squares, Lasserre | level or degree | exactly when the language simulates $E_{G,3}$; equivalently the support violates the bounded width condition | Thapper, Živný Thm 2 (p. 12) [S]; base case Thm 3 (p. 14) [S2]; Atserias, Ochremiak Thm 10 (p. 46) [S] | yes, not narrow (random-like instances) |
| Overlap gap | stability of algorithms | one direction only, with conditions: every strictly $2\mu(k,r)$-free sequential local algorithm fails whp on random $k$-XORSAT, $k\ge3$, $r_{\mathrm{core}}(k)<r<r_{\mathrm{sat}}(k)$; applied to unit clause propagation ($k\ge9$) and exact-marginal rules ($k\ge13$). No converse is sourced | Yung 2024, Thms 1–3 (pp. 3–4), Lemma 2 (p. 11) [S]; Achlioptas, Molloy Thm 1 (p. 4) [S] | **no**: a kernel phenomenon |

**T8 (§6).** T8 is in print in substance, for FPC and as a statement about reductions:
Pakusa's dissertation (p. 69) says that most known separating examples reduce to linear
systems over finite fields; Bodirsky and Rydval (arXiv 2002.09451v8, p. 2) say that all
known such decision problems are at least as hard as solvability over a fixed non-trivial
finite abelian group (§6.1). Confirmed so far for
decision problems and logics that contain FPC; one narrowing (decision problems only) and
three clarifications. The nearest decision candidate is the unrefereed OpenAI preprint of
23 Sep 2026 (doi 10.83295/w6f2-js7n) [U]: a query in P claimed not definable in CPT with
counting, whose hard structures have a non-abelian automorphism group; its hard pair is
still a twist, a charge in $\mathbb F_3$, so it would not refute T8 if correct. The
nearest refuters are two refereed bounds that are not on decision problems, if such
problems count: Rossman 2010, Theorem 6.1 (CPT with counting cannot construct the
hyperplanes of a vector space) and Pago, CSL 2021, Corollary 3 (no CPT program computes a
preorder with classes of logarithmic size on every hypercube); neither has a twist.

## 1. FPC and infinitary counting logic

**Method.** A sentence of $C^k_{\infty\omega}$ defines a query constant on
$\equiv_{C^k}$-classes. Every FPC sentence is equivalent to one of
$C^\omega_{\infty\omega}$. Both facts, their sources and their audit state are in
`catalogue/entries/B-002-affine-systems-fpc.md` (cost-to-structure row) and
`notes/z/Z-07-hella-1996.md`.

**The failure.** ABD Theorem 10 (p. 1672): for every non-trivial finite abelian group $G$,
$\mathrm{CSP}(E_{G,3})$ is not definable in $C^\omega_{\infty\omega}$ [S; B-002, audited
pass; also S-02 §2.4, second audit pass]. The general form: ABD Theorem 22 (p. 1682) and
Corollary 23: if $\mathrm{CSP}(B)$ is $C^\omega_{\infty\omega}$-definable, the
variety of the algebra of the core of $B$ omits types 1 and 2 [S as read in S-02 §2.5; the
repository record says the printed statement lacks the core hypothesis].

**"Exactly": in print.** Bodirsky and Rydval, Theorem 1.1 (p. 3): for a finite structure
$B$, $\mathrm{CSP}(B)$ is expressible in Datalog iff in FP iff in FPC iff $B$
pp-constructs no equations over a non-trivial finite abelian group, iff over no
$\mathbb Z_p$, iff it has weak near-unanimity polymorphisms of almost all arities [S, the
statement; it is a compilation credited there to ABD, Barto–Kozik and others]. Datalog
there means expressibility of the CSP's complement, as in Feder–Vardi (the paper's
convention, not checked). My own derivation of the same, before I found this statement,
follows.

**"Exactly" [D].** For a core $B$ the following are equivalent.
(a) $\mathrm{CSP}(B)$ is $C^\omega_{\infty\omega}$-definable.
(b) The variety of $B$ omits types 1 and 2.
(c) $B$ has bounded width.
(d) The complement of $\mathrm{CSP}(B)$ is Datalog-definable, so $\mathrm{CSP}(B)$ is
LFP-definable.
(a)⇒(b) is ABD Cor. 23. (b)⇔(c) is the theorem of Barto and Kozik (§2). (c)⇔(d) is the
Feder–Vardi definition of bounded width as Barto and Kozik restate it (p. 3:5) [S2].
(d)⇒(a): Datalog and LFP formulas are equivalent to $C^\omega_{\infty\omega}$ formulas
(ABD p. 1668, as read in S-02 §1.4), and $C^\omega_{\infty\omega}$ is closed under
negation. Within tractable cores, type 1 is excluded (Taylor algebras omit type 1: Hobby
and McKenzie, **not read**), so FPC fails on a tractable core exactly when type 2, the
affine type, appears. S-02 §2.5 marked this combination conjectured because the
Barto–Kozik statement had not been read; it is now read, so the combination is derived,
not audited. The equivalence of (b) with "no pp-construction of 3-LIN$(p)$" is BKW
Theorem 67 [S, survey].

**Twist: yes, narrow.** The hard pair $E^{Hu}_0$, $E^{Hu}_a$ of ABD (Lemmas 7, 9,
pp. 1670–1671) differs only in the charge $a\in G$ at one vertex. The class of $a$ is the
twist of E1 over $G$ (B-002, Obstruction row).

## 2. Bounded width

**Method.** The $(k,l)$-consistency algorithm (Barto, Kozik, Algorithm 1, p. 3:5). It
returns the largest family $F$ of partial assignments on at most $l$ variables that
satisfies the constraints and is closed under restriction and extension up to $k$
variables. A language has width $(k,l)$ if a non-empty $F$ always implies a solution
(Definition 3.1, p. 3:6). Structure: $F$ is closed under all polymorphisms (footnote 3,
p. 3:6) [S].

**The failure.** Barto and Kozik prove Conjecture 4.3 of Larose and Zádori (p. 3:7): for a
core $D$, $\mathrm{CSP}(D)$ has bounded width iff $D$ generates a variety omitting TCT
types 1 and 2 [S, statement; the reduction of §5 (pp. 3:7–3:8) read; Theorem 6.6
(p. 3:10) stated; its proof in §8 not read]. The direction "type 1 or 2 present ⇒ not
bounded width" is credited to Larose and Zádori, and for linear equations to Feder and
Vardi (p. 3:6–3:7) [S2]. In the survey of Barto, Krokhin and Willard (BKW), Theorem 66
(p. 31): 3-LIN$(p)$ does not have bounded width; Theorem 67 (p. 31): bounded width iff no
pp-construction of 3-LIN$(p)$ for any prime $p$ [S, survey statements; primary proofs not
read]. Atserias and Ochremiak, Theorem 11 (p. 47): $B$ fails bounded width iff
$B(G,3)$ is pp-interpretable in the expansion of the core of $B$ by constants, for some
non-trivial finite abelian $G$ [S, statement; credited there to Barto–Kozik and Bulatov].
BKW Theorem 68 (p. 32): bounded width is equivalent to width $(2,3)$, to singleton arc
consistency, and to decision by the canonical SDP relaxation [S, survey].

A remark of my reading [D, not audited]: §5 of Barto and Kozik runs the
$(2n^2,3n^2)$-consistency algorithm, $n$ the largest arity, and reduces to a
$(2,3)$-consistent binary instance with the same solvability. Together with Theorem 6.6
this gives width $(2n^2,3n^2)$ for every language of bounded width. BKW p. 32 states the
stronger width $(2,3)$, citing a later paper.

**Twist: yes, narrow.** The obstruction instances used by Atserias and Ochremiak are the
Tseitin systems $A(H,\sigma)$ over $\mathbb Z_q$ on expanders (p. 48). Lemma 23 (p. 49):
for connected $H$, $A(H,\sigma)$ is solvable iff $\sum_v\sigma(v)=0$ [S, statement and
proof read]. So the solvable and unsolvable systems share the matrix and differ by the
charge in $G=\operatorname{coker}\partial$, as in E1. Lemma 24 (p. 50): on a set $W$
inducing a connected subgraph, an assignment to the boundary edges extends to a solution
of the equations at $W$ iff it satisfies the one summed equation [S]. That is the local
triviality. That $k$-consistency fails on these instances for every constant $k$ is
reported by Lichter and Pago 2024 (p. 3, citing Atserias and others) [S2].

## 3. Resolution and other proof systems

**Method.** Resolution width. Atserias and Ochremiak, Theorem 8 (§5): $B$ has bounded
width iff $B$ has resolution refutations of constant width; the proof uses the existential
pebble game characterization of width [S, statement]. Their Theorems 5 to 7: refutation
complexity in Frege-type, PC, SA, SOS and LS systems is preserved by pp-interpretations,
homomorphic equivalence and adding constants to a core [S, statements only].

**The failure.** Theorem 1 (p. 3) and Corollary 1 (pp. 3–4): for a finite language $B$,
exactly one of: constant-width resolution refutations exist; or there are no
subexponential bounded-depth Frege refutations, and no sublinear-degree refutations in PC
over $\mathbb R$ or in SOS. Polynomial-size resolution, constant width and bounded width
coincide (Cor. 1, items 1–5) [S, statements]. By Theorem 11 (§2), the second case holds
exactly when $B$ pp-interprets 3LIN$(G)$ for a non-trivial finite abelian $G$. The lower
bounds: Theorem 12 (p. 48), depth-$d$ Frege needs size $2^{n^\delta}$ on Tseitin systems
over $G$ (proof adapts a reduction from the pigeonhole principle; not read); Theorem 15
(p. 54), PC over $\mathbb R$ needs degree $\delta n$ (from Buss, Grigoriev, Impagliazzo,
Pitassi, Cor. 21, their Theorem 16, p. 55) [S statements; S2 for the cited proofs].

**Where linear algebra wins.** (1) PC over a field of characteristic $p$ refutes systems
over $\mathbb Z_p$ efficiently (Atserias, Ochremiak p. 4, stated as straightforward) [S as
a remark]. (2) Bounded-degree Lovász–Schrijver refutes unsolvable systems over
$\mathbb Z_2$ in polynomial size: it simulates Gaussian elimination by low-degree
inequalities (Theorem 2, p. 4; Theorem 18) [S, statement]. (3) Schweitzer and Seebach,
Theorem 1 (p. 2): with Krishnamurthy's local symmetry rule (SRC-II), inconsistent systems
of bounded width over $\mathbb F_p$ have polynomial-length resolution refutations; the CFI
formulas already have polynomial SR-I refutations, against the exponential resolution
lower bound of Torán (their Theorem 13, citing Torán 2013, Cor. 5.2) [S, statements;
Torán not read]. So symmetry, not only algebra, removes this obstruction.

**Twist: yes, narrow.** The hard formulas are Tseitin systems over $G$ (Lemma 23 above),
and for CFI formulas (Torán) the $\mathbb Z_2$ twist of E1.

**Not used.** Itsykson, Riazanov, Smirnov 2022 (regular resolution on Tseitin, in terms
of treewidth), Bonacina, Bonet, Levy 2023 (polynomial calculus for MaxSAT), Grädel, Grohe,
Pago, Pakusa 2018 and Pago 2022 (proof complexity and pebble games): held, not read in
this run. Gaevoy 2026 (resolution with small symmetries): abstract only.

## 4. Sums of squares and the Lasserre hierarchy

**Method.** A level-$t$ Lasserre solution: vectors for the partial assignments on at most
$t$ variables, locally consistent (Thapper, Živný, Fig. 2 and Def. 15, p. 12). A gap
instance: unsolvable, yet level $t$ is feasible.

**The failure.** Thapper and Živný, Theorem 2 (p. 12): for a general-valued language
$\Gamma$ of finite size, these are equivalent: (i) $\mathrm{VCSP}(\Gamma)$ requires linear
levels of Lasserre; (ii) $\Gamma$ can simulate $E_{G,3}$ for some non-trivial abelian
$G$; (iii) the support of $\Gamma$ violates the bounded width condition. Corollary 1
(p. 12): either the third Sherali–Adams level solves $\mathrm{VCSP}(\Gamma)$, or linear
Lasserre levels are needed; Corollary 2 (p. 13) for crisp languages [S, statements]. The
base case, Theorem 3 (p. 14): $\mathrm{VCSP}(E_{G,3})$ requires linear levels; credited
to Chan (all abelian groups), Tulsiani (prime order), Schoenebeck and Grigoriev (Boolean)
[S2]. Page 4 says that linear equations are solved exactly by Gaussian elimination [S].
Atserias and Ochremiak, Theorem 10 (p. 46): bounded width iff subexponential
bounded-depth Frege iff sublinear degree in PC over $\mathbb R$ iff sublinear degree in
SOS; Theorem 17 (p. 56), from Chan's Theorem G.8 [S statement; S2 proof].

**The bridge to FPC.** Dawar and Wang (arXiv 1602.05409v2): for each $t$ the level-$t$
Lasserre program of a VCSP instance is FPC-interpretable with $O(t)$ variables, and its
optimum is FPC-definable; so a lower bound on counting width gives a lower bound on the
Lasserre level (abstract; §1; proof of Lemma 17, pp. 25–26) [S, read in parts]. Their
dichotomy concerns finite-valued CSPs not solved by the basic LP; these are NP-hard
(p. 2). So the SoS failure for those problems is a consequence of the $C^k$ failure.

**Twist: yes, not narrow [D].** Chan's instances (as described by Atserias and Ochremiak,
p. 56) use the constraints $c_1+c_2+c_3=b$ over $G$. The unsolvable instance and its
homogeneous companion ($b=0$, solvable by $0$) share the matrix; the right-hand side is a
nonzero cokernel class. The Lasserre solution of value 1 for $cn$ rounds is the local
triviality. The instances are random-like, so $\operatorname{coker}A$ is large, not one
copy of $G$ (not checked; Chan not read).

## 5. The overlap gap

**Method.** Gamarnik's survey (arXiv 2109.14409v1; PNAS 2021), pp. 11–12: suppose every
two near-optimal solutions of an interpolated family of instances are at distance at most
$\nu_1$ or at least $\nu_2$, the end points are far apart, and an algorithm moves its
output by less than $\nu_2-\nu_1$ per step. Then the algorithm fails somewhere on the
path [S, argument read]. Cost-to-structure: an algorithm that is stable (or local, or of
low degree) maps small changes of the input to small changes of the output.

**The failure.** Yung 2024 (ICALP; arXiv 2404.17775v2). Lemma 2 (p. 11): for
$k\ge3$ and $r_{\mathrm{core}}(k)<r<r_{\mathrm{sat}}(k)$, whp any two solutions of the core
of a random $k$-XORSAT instance are at distance $o(n)$ or more than $\epsilon(k,r)n$
(credited to Mézard and Montanari; not read). Lemma 3 (p. 11): the solution space splits
into clusters accordingly (proof read). Theorem 1 (p. 3): every strictly
$2\mu(k,r)$-free sequential local algorithm fails whp in that range; Theorems 2 and 3
(pp. 3–4) apply it to unit clause propagation ($k\ge9$) and to exact-marginal rules such
as belief and survey propagation ($k\ge13$) [S, statements]. Page 2: "some standard linear
algebra methods such as the Gaussian elimination" decide, solve and count in polynomial
time [S]. Achlioptas and Molloy, Theorem 1 (p. 4): the same gap for 2-core variables;
p. 2: Gaussian elimination solves the systems, and MAX-XOR-SAT and nearest-solution are
NP-complete [S]. So the overlap gap, which rules out stable and local algorithms, holds
for a problem in polynomial time.

What is sourced is one direction, under Yung's conditions: $k\ge3$,
$r_{\mathrm{core}}(k)<r<r_{\mathrm{sat}}(k)$, and a sequential local algorithm that is
strictly $2\mu(k,r)$-free (Theorem 1); the freeness is verified only for unit clause
propagation with $k\ge9$ (Theorem 2) and for exact-marginal rules with $k\ge13$
(Theorem 3). Neither source states a converse. Yung says (p. 3) that the best known
linear-time algorithm (Ibrahimi and others) succeeds whp below $r_{\mathrm{core}}$; that
algorithm is not shown to be a sequential local algorithm of his class. So the first run's
"fails exactly when" for this row is withdrawn (audit defect 3).

Gamarnik's survey does not state this exception. Its only mention of random K-XOR
(p. 19) is in the paragraph on weak clustering; its Table 1 (p. 20) lists no XOR model.
`STATE.md` E9 attributes "blind to linear algebra" to Gamarnik 2021 and Bresler, Huang
2022. Gamarnik does not state it (searched above). Bresler, Huang 2022 was not read by me;
the audit's term search of it found no such statement. Sources found: Yung 2024 states
the exception directly (Gaussian elimination, p. 2, with Theorem 1); Achlioptas, Molloy
2015 give the solution geometry and the Gaussian elimination remark (p. 2, Theorem 1), not
an algorithmic lower bound.

**Twist: no [D].** The instances are satisfiable ($r<r_{\mathrm{sat}}$); Achlioptas and
Molloy take $b=0$ without loss (p. 3). Two solutions differ by a vector of $\ker A$, so
the gap says: no kernel vector of the core matrix has weight between $o(n)$ and
$\epsilon n$. That is a property of the kernel, a code with a weight gap. No cokernel
class is involved. In the table of E2 these are rows 3 or 4 (non-trivial kernel), on the
solvable side. This is the one setting of the five where the affine exception is not a
twist.

## 6. The test of T8 (Q10)

T8 (charter): every proved bound for FPC and its extensions inside polynomial time
interprets a twist over an abelian group; refuted by a problem in polynomial time, proved
undefinable there, with no twist.

| # | Candidate | Logic or model | Problem | Twist over an abelian group | Why | Source, read depth |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Affine systems | $C^\omega_{\infty\omega}$, FPC | $\mathrm{CSP}(E_{G,3})$ | yes, $G$ | charge $a$ (§1) | ABD, §3 full (B-002) |
| 2 | CFI | FPC | CFI query | yes, $\mathbb Z_2$ | E1 | T-04 (audited) |
| 3 | Uncolored CFI | FPC | CFI query without colours | yes, $\mathbb Z_2$ | same graphs, colours forgotten | Chen, Flum, Liu 2025, abstract |
| 4 | Hella's hierarchy | $L^\omega_{\infty\omega}(\mathbf Q_n)$ | Lemma 8.4 query | yes, $\mathbb Z_2$ | parity of $\lvert S\rvert$, Lemma 8.2 (p. 15) | Z-07 note (audited pass) |
| 5 | Multipedes, Prop. U | $C^\omega_{\infty\omega}$ | solvability with at most one solution | yes, $\mathbb Z_2$, trivial kernel | feet systems, row 2 of E2 | Bodirsky, Rydval Prop. 4.21 (p. 31) [S]; T-02, T-03 |
| 6 | Temporal CSP | FPC | $\mathrm{CSP}(\mathbb Q;X)$ | **yes**, $\mathbb Z_2$, trivial kernel | see below; local triviality: Duplicator wins the existential $\ell$-pebble game on $A'_1$ and $E_{\mathbb Z_2,3}$ (proof of Prop. 4.21, p. 32) | Bodirsky, Rydval Thms 1.4, 1.5 (p. 4), 4.23 (pp. 32–33) [S] |
| 7 | Grädel, Pakusa | $\mathrm{FPR}_\Omega$, $q\notin\Omega$ | CFI over $\mathbb F_q$ | yes, $\mathbb Z_q$ | T-06 §1 | T-06 (audited pass) |
| 8 | Lichter | IFP + uniform rank | CFI over $\mathbb Z_{2^q}$ | yes, $\mathbb Z_{2^q}$ | pairs with $\sum g=\sum f+2^{q-1}$ | Thm 67 (p. 60), Thm 68 (pp. 60–61) [S statement; proof uses Lemma 58, not read]; T-06 §6 |
| 9 | Dawar, Grädel, Lichter | invertible-map equivalence, all primes | CFI over $\mathbb Z_{2^i}$ | yes | as 8 | abstract (T-06) |
| 10 | CFI over non-abelian groups | any logic | — | — | no lower bound found | §7 |
| 11 | Bounded colour class size, non-abelian colour groups | FPC; CPT | isomorphism; a linear-consistency query | yes wherever a hard pair is given (rows 20, 21) | the refereed FPC bounds on this class are CFI (class size 4); the claimed CPT bounds with non-abelian colour groups (Liston, Thm 7) use a charge over $\mathbb F_2$: the non-abelian group is the colour group, not the coefficient group of the twist | Hella p. 15 via Z-07; Lichter, Schweitzer 2020, abstract (positive, dihedral classes in CPT); Liston 2026 [U] |
| 12 | Rossman | CPT with counting | **function**: $V\mapsto H(V)$, hyperplanes | **no** | support obstruction under $\mathrm{GL}(V)$ | Thm 6.1, Prop. 6.2 (p. 12), Prop. 4.3 (p. 9) [S statements] |
| 13 | Dahan 2026 | any logic for P | **function**: generating sets of accessible subgroups | no (as far as the abstract shows) | no symmetric generating set of polynomial size | arXiv 2609.00499, abstract only |
| 14 | Blass, Gurevich, Shelah | CPT without counting (not a logic containing FPC; outside T8) | parity; bipartite perfect matching | no | support of sets under $\mathrm{Sym}(n)$ | parity: Rossman 2010, Thm 3.3 (p. 7) and the Support Theorem 5.1 (§5), crediting Blass, Gurevich, Shelah [S, statements]; matching: Pago thesis Thm 3.2.2 (p. 49) [S2] |
| 15 | Symmetric circuits and LPs | symmetric $\mathrm{MOD}_m$ circuits; symmetric extended formulations | AND; matching polytope | no | orbit and support counting | Pago 2026, abstract; Atserias, Dawar, Ochremiak 2019, abstract |
| 16 | Overlap gap | sequential local algorithms | random $k$-XORSAT | no | kernel weight gap (§5) | Yung 2024 [S] |
| 17 | Affine relaxations | $\mathbb Z$-affine $k$-consistency, BLP+AIP, CLAP | a Maltsev CSP; a coset-CSP over $S_{18}$ | yes, $\mathbb Z_2$ and $\mathbb Z_3$ | OR of two Tseitin systems | Lichter, Pago 2024, Thms 1.1–1.3 (pp. 2–3) [S statements] |
| 18 | OpenAI, 23 Sep 2026 [U] | CPT with counting | consistency of a linear system over $\mathbb F_3$, 8 binary relations | **yes**, $\mathbb F_3$, narrow | charges $b^0=0$, $b^1=1_{v^*}$ on the box grid; Prop. 5 (p. 9): $Q(A_b)$ implies $\sum_v b_v=0$ in $\mathbb F_3$, so the invariant is $\sum b\in\operatorname{coker}\partial\cong\mathbb F_3$; local triviality: "a charge discrepancy can be moved along paths" (p. 6; §4.3). The automorphism group $H$ is non-abelian, a central extension with centre $K=\ker\partial$ (§3.1); it enters only the support argument | doi 10.83295/w6f2-js7n; Thm 1, Prop. 2, Cor. 3 (p. 3), §1.4 (pp. 5–6), Prop. 5 (p. 9), §3.1 and Lemma 6 (pp. 10–11) [U; statements read] |
| 19 | OpenAI, 24 Sep 2026 [U] | CPT with counting against CPT+WSC | a query definable with one WSC operator | **yes**, $\mathbb F_3$ | the same charged grids: total divergence 0 and 1 (proof strategy, p. 3); "total charges in $\mathbb F_3$ are respectively 0 and 1" (§3, p. 8) | doi 10.83295/pybe-sguw (DataCite: preprint, Valency, 2026; resolved in the third run); same repository and commit as row 18 (`preprints/Witnessed-symmetric-choice-...-September-24-2026/paper.pdf`, SHA-256 `d648a0d8…db9f`); Thm 1.1 (p. 2), pp. 1–4, p. 8 [U; statements read] |
| 20 | Liston, 7 Nov 2026, Thms 1, 6 [U] | CPT; Thm 1 also CPT with every finite-field linear-algebraic operator | a query on connected graphs of maximum degree three | **yes**: Thm 6 over $\mathbb F_2$ (charges 0, 1); Thm 1 over $\mathbb Z/2^{2e}$ (charges $0$, $2^{2e-1}$) | the witnesses are the charged Heisenberg grids of row 18, encoded into subcubic graphs (§3.1, p. 14); the Thm 1 twist is an element of order 2 in $2\operatorname{coker}$, as in row 8 | doi 10.5281/zenodo.24048227; Thm 1 (pp. 7–8), Thm 6 (p. 11), §3.1 (pp. 13–14) [U] |
| 21 | Liston, Thm 7 [U] | CPT | a query on structures with colour classes of size $\le2^{29}$ whose colour groups are 2-groups of class $\le2$, exponent dividing 4 | **yes**, $\mathbb F_2$ | charged grids over $\mathbb F_2$ (§3.1); the colour groups are non-abelian Heisenberg-type groups acting regularly; the query is definable with rank over $\mathbb F_2$ | Thm 7 and Cor. 7.1 (pp. 11–12) [U] |
| 22 | Liston, 6 Nov 2026, *The A-group dichotomy …*, Thm B [U] | CPT | for every minimal non-abelian $p$-group $M$ (e.g. $D_8$, $Q_8$): a PTIME query (feasibility of a fixed Mal'tsev coset CSP), vocabulary of arity 8, colour bound $\lvert M\rvert$, colour groups among the subgroups of $M$ | **yes**, $\mathbb Z/p=\langle c\rangle$, $c=[a,b]$ central in $M$ | witnesses on a triangulated 3-torus: face entries $a^{U_e}b^{V_e}c^{z_e}$, "the constraints together say $d_2z=b$"; the query holds on the witnesses exactly when $\sum_t b_t=0$; witnesses $b_0=0$ and a single unit charge (§3.3 (3)–(4), p. 12); local triviality: the defect charge is moved through a giant component (§3.3 (6), p. 12). That the cokernel of $d_2$ is $\mathbb Z/p$ ($H^3$ of the 3-torus) is my reading [D]; the deposit states the sum criterion. $M$ is the colour group and the group of the coset system, not the group of the twist | doi 10.5281/zenodo.24025833 (DataCite: preprint, 2026); p. 1 (provenance), abstract, Thm B (p. 7), §3.1 (pp. 9–10), §3.3 (pp. 10–12) [U; statements read] |
| 23 | Lichter, arXiv 2210.07869v8 | IFPC+WSC (contains FPC) | isomorphism of asymmetric structures combining CFI graphs and multipedes; Thm 1.3, a CFI query | yes, $\mathbb Z_2$ | CFI and multipede twists; asymmetric structures make WSC useless, so IFPC+WSC $=$ IFPC on them (pp. 4–5) | Thms 1.1–1.3 (p. 4), pp. 4–5 [S statements; §7 not read] |
| 24 | Gkantzounis, arXiv 2611.26672v1 | cohomological $k$-equivalence (an equivalence, not a logic containing FPC; outside T8) | isomorphism of a pair of graphs | not a twisted pair in the sense above | non-isomorphism couples a non-zero cokernel class over $\mathbb F_3$ (admitting only even permutations of an index set) with an $\mathbb F_2$ part admitting only odd ones; the pair is separated in polynomial time by an invariant combining both (abstract) | abstract and §1 (pp. 1–2) [S, preprint] |
| 25 | Pago, CSL 2021 | CPT with counting | **not a decision problem**: computing, on every hypercube $H_n$, a total preorder with colour classes of size $O(n)=O(\log\lvert H_n\rvert)$ | **no** | such preorders have super-polynomially large orbits (Theorem 13, §6, p. 33:8), so no CPT program computes one (Corollary 3); the input is a plain hypercube; no cokernel class and no pair of instances | doi 10.4230/LIPIcs.CSL.2021.33 = arXiv 2401.07147v1; abstract, Thm 2 and Cor. 3 (p. 33:4), the opening of §3 (p. 33:4: "a non-definability result for a functional problem") [S] |
| 26 | Dawar, Richerby, Rossman 2008 | CPT(Card) programs with sets of rank $o(\log n/\log\log n)$, in particular of bounded rank; this fragment contains FPC (their Thm 22: FPC formulas become rank-1 programs) | parity of pre-ordered CFI graphs (a decision problem, in CPT by their Thm 17) | **yes**, $\mathbb Z_2$ | the CFI pair $G^0,G^1$ over 3-regular base graphs (proof of Thm 40) | doi 10.1016/j.apal.2007.11.011 (resolved: title, first author, year match); author copy: abstract, Thm 40 and Cor. 41 (p. 31) [S] |

**Row 6 in detail.** Bodirsky and Rydval, Theorem 1.5 (p. 4): $\mathrm{CSP}(\mathbb Q;X)$,
with $X=\{(x,y,z): x=y<z\vee x=z<y\vee y=z<x\}$, is not expressible in FPC, but
$(\mathbb Q;X)$ pp-constructs no equations over any non-trivial finite abelian group.
Theorem 1.4 (p. 4): it is expressible in FPC with the mod-2 rank operator, hence in P.
Section 4.2 (p. 29) says that this inexpressibility "cannot be shown" by a pp-construction
of mod-2 equations. The proof instead: Proposition 4.12 (p. 29) recasts
$\mathrm{CSP}(\mathbb Q;X)$ as a question on homogeneous mod-2 systems; Proposition 4.21
(p. 31) gives systems $A_1,A_2$ over $\mathbb Z_2$ with the same homogeneous companion
(only the trivial solution), $A_1$ unsolvable, $A_2$ solvable, $A_1\equiv_{C^\ell}A_2$,
built from an odd meager multipede and a construction of Atserias and Dawar (Lemma 4.22,
p. 32); Theorem 4.23 (pp. 32–33) turns them into $C^\ell$-equivalent instances of a
structure pp-definable in $(\mathbb Q;X)$, one in the CSP and one not [S, statements and
the proof of 4.23 read]. The pair $A_1,A_2$ is a twist over $\mathbb Z_2$: the same matrix,
right-hand sides differing by a cokernel class, trivial kernel (row 2 of E2). So T8
survives. What fails is the algebraic stand-in "the template pp-constructs linear
equations over an abelian group": the twist enters through the instances, not through the
template's polymorphisms.

**Row 12 in detail.** Rossman, Theorem 6.1 (p. 12): no CPT+C program computes
$V\mapsto H(V)$ over finite vector spaces over a fixed finite field. The cost-to-structure
step is Proposition 4.3 (p. 9): the output of a program in $\mathrm{BGS}(n^k)$ of variable
rank $\le r$ is $(k,r)$-constructible (Definition 4.1, p. 8). Proposition 6.2 (p. 12):
for $\dim V>r^2k^2$, $\mathrm{GL}(V)$ has the $(k,r)$-support property, so such outputs
are $k$-supported. A hyperplane has least support size $n-1$, $n=\dim V$ [S, statements
and the derivation of 6.1 from 6.2; proofs of 4.3 and 6.2 not read]. The obstruction is
the support size of the output under $\mathrm{GL}(V)$; the input is an abelian group, but
no cokernel class and no pair of instances occurs. Pago's thesis (§3.2.2, pp. 49–51)
lists this as one of three support–orbit arguments in the literature. The other two are
the parity result for CPT without counting and the result of Dawar, Richerby and Rossman,
which is a non-definability result for a fragment containing FPC: the parity of
pre-ordered CFI graphs is not computed by CPT(Card) programs using sets of rank
$o(\log n/\log\log n)$ (their Thm 40, p. 31; row 26; a $\mathbb Z_2$ twist) [S]. For
CPT with counting and no bound on rank, the refereed non-definability results read here
are two, and both are for problems that are not decision problems: Rossman's Theorem 6.1
and Pago, CSL 2021, Corollary 3 (row 25; preorders on hypercubes) [S] (corrected in the
third run, second audit defects A and B). Since September 2026 unrefereed preprints claim
decision problems in P that CPT with counting does not define (rows 18 to 22); each of
their hard pairs is a twist over an abelian group.

### 6.1 T8 is in print in substance (rule 6)

- **Bodirsky and Rydval, arXiv 2002.09451v8, p. 2:** "all known decision problems for
  finite structures that provably separate FPC from Ptime are at least as hard as
  deciding solvability of systems of equations over a fixed non-trivial finite Abelian
  group", citing Pakusa's dissertation [their 56] [S].
- **Pakusa, dissertation 2015, p. 69 (opening of Chapter 4):** "most of the known
  examples which separate FPC from Ptime, like (variants of) the CFI-construction or the
  construction of multipedes, reduce to solving linear equation systems over finite
  fields"; p. 73 (§4.1) says the same for the examples separating rank logic from FPC [S].
  The opening of Chapter 5 (p. 113) adds that CFI isomorphism can be rephrased as a cyclic
  linear equation system over $\mathbb Z_2$, so solvability of such systems is not
  FPC-definable [S]. (The audit placed the "most known examples" sentence at the opening
  of Chapter 5; in the copy held it opens Chapter 4.)
- Pakusa, p. 67 (end of Chapter 3): solvability over every non-abelian group is
  NP-complete, and "it would be very interesting to prove a separation from, say rank
  logic, without using any complexity theoretic assumptions" [S]. So the non-abelian case
  was named as open in print in 2015.

**How T8 differs from these.** (1) Both are stated for FPC (Pakusa also for rank logic);
T8 also speaks of extensions of FPC. (2) They speak of reductions ("at least as hard",
"reduce to"); T8 speaks of the hard instances ("interprets a twist"). (3) Pakusa says
"most" and "finite fields"; T8 says "every" and "abelian group". So T8 as a hypothesis is
in print in substance. Bodirsky and Rydval themselves separate the two readings for their
own theorem (p. 4; §4.2, p. 29). For the distinction (2) as a general reading of T8, and
for its test against the literature after 2015: no source found after a search under the
terms listed in §7 (third run).

**The tension that clarification 3 is about.** Bodirsky and Rydval's own p. 4: there is a
straightforward FP-reduction from 3-Ord-Xor-Sat (equivalent to $\mathrm{CSP}(\mathbb
Q;X)$, Prop. 4.12) to satisfiability of mod-2 equations, but "it is unclear whether there
exists an FP-reduction in the opposite direction"; their inexpressibility proof uses a
Datalog-reduction only from mod-2 systems "which have at most one solution" [S]. So for
their own FPC separator, Theorem 4.23, being "at least as hard as deciding solvability of
systems of equations over a fixed non-trivial finite Abelian group" is not shown: only the
restriction to systems with at most one solution is reduced to it. Read literally, their
p. 2 sentence is not established for their Theorem 4.23. Read at the level of instances,
it holds: the hard pair of Prop. 4.21 is a twist over $\mathbb Z_2$ with trivial kernel.
This is why T8 must speak of the hard instances, not of reductions of the full problem.

### 6.2 Verdict

**Confirmed so far, with one narrowing and three clarifications.** No decision problem in
P was found that is proved, or claimed, undefinable in a logic containing FPC without a
twist over a finite abelian group in its hard instances. This includes the unrefereed
claims of 2026 (rows 18 to 22; row 22 determined in the third run). The search was not
exhaustive (§7).

**The narrowing.**

1. *Decision problems only.* Rossman's Theorem 6.1 (row 12) and Pago's Corollary 3,
   CSL 2021 (row 25), are proved, refereed bounds for CPT with counting, for problems in
   polynomial time that are not decision problems, with no twist. If such problems count
   as "a problem in polynomial time", **T8 as worded is refuted** by each of them. Row 13
   points the same way, read from an abstract only.

**The clarifications** (they do not restrict T8 as worded; audit defect 6).

2. *Scope.* "FPC and its extensions" means logics that contain FPC. CPT without counting
   (row 14) was never in scope; that it fails on parity with no twist says nothing about
   T8.
3. *Instances, not templates or reductions.* Row 6 and §6.1: the template pp-constructs no
   abelian equations, and no reduction from full abelian-equation solvability is known; the
   hard pair is still a $\mathbb Z_2$ twist. A version of T8 stated through
   pp-constructions or through reductions of the full problem would be false or unproved.
4. *"Abelian group" includes cyclic groups of prime-power order, and the twist may sit
   deep.* Row 8 (and row 20, Thm 1): the hidden twist is $2^{q-1}$, an element of order 2
   in $2\operatorname{coker}$ (T-06 §0). $\mathbb Z_{2^q}$ is abelian, so this restricts
   nothing; it says which twists occur.

**On CPT (rewritten after audit defect 1).** In the refereed literature read here no
decision problem in P is proved undefinable in CPT with counting (Pago 2023, §3.2.2
[S2]; Q4 is open in the literature; the project's answer is under audit). Unrefereed preprints and deposits of September to November 2026 claim
such problems (rows 18 to 22). The first two are by OpenAI as an organisation, "preprint"
by record type, not refereed; the Liston deposit states on p. 1 that "The proofs in this
deposit were produced by AI models", that some records were audited by AI referees, and
"There has been no human refereeing yet, and there is no machine-checked formal proof"
[U]. Every hard pair given in them is a twist over an abelian group ($\mathbb F_3$,
$\mathbb F_2$, $\mathbb Z/2^{2e}$), with a non-abelian automorphism group used in the
support argument. If correct, they would make T8 non-vacuous for CPT and would confirm it.
Whether such claims count as "proved bounds" is for the chair and the owner.

**On non-abelian colour groups (rewritten after audit defect 1).** Liston's Theorem 7
[U] claims a CPT failure on bounded colour classes whose colour groups are non-abelian
2-groups of class at most two. Its hard pair is a charge over $\mathbb F_2$. A non-abelian
group appears as the automorphism group of the colour classes, not as the coefficient
group of the twist. No source read gives a hard pair whose twist lives in a non-abelian
group; Pakusa (p. 67) names such a separation as a wish. Liston's Theorem B (row 22) [U],
for every minimal non-abelian $p$-group, such as $D_8$ or $Q_8$: the hard pair is a single
unit charge in $\mathbb Z/p=\langle c\rangle$, central in $M$, against charge 0; again
the non-abelian group is the colour group, not the group of the twist (opened in the third
run).

### 6.3 The wording I propose for T8 in the charter

Not edited into `CHARTER.md`; proposed for the themes memo and the owner. Replaced in the
third run by the text the second audit allows (`ledger/2026-12-07-Z-04-auditor-2.md`,
"The wording of T8 I would allow"), unchanged:

> | T8 | Every proved bound for a decision problem in polynomial time against fixed-point
> logic with counting, or against a logic that contains it, rests on hard instances that
> are, or interpret, a twist over a finite abelian group: two structures on one base whose
> charges, or right-hand sides, differ by a non-zero cokernel class that vanishes on every
> part of bounded size. In substance, for FPC and as a statement about reductions, this
> hypothesis is in print: Pakusa (dissertation, RWTH Aachen 2015, p. 69; p. 73 for rank
> logic against FPC) writes that most known separating examples reduce to linear equation
> systems over finite fields. Bodirsky and Rydval (arXiv 2002.09451v8, p. 2) write that all
> known such decision problems are at least as hard as solvability over a fixed non-trivial
> finite abelian group. It is stated here for the hard instances, because no such reduction
> is known for their own Theorem 4.23 (p. 4). | A decision problem in polynomial time, proved
> undefinable in a logic that contains FPC, whose hard instances interpret no such twist.
> "Proved" means proved in refereed print or in this repository; unrefereed claims are
> recorded and do not count. Problems that are not decision problems are outside T8: Rossman
> 2010, Thm 6.1 (the hyperplanes of a vector space), and Pago, CSL 2021 (a preorder with
> classes of logarithmic size on hypercubes), are bounds for choiceless polynomial time with
> counting with no twist. |

Status: conjectured, with the evidence of the table. It is a statement about the
literature as surveyed here, not a theorem. "Interprets" is meant at the level of the
instances used in the proof (clarification 3).

## 7. Search record

**No source found after a search under** (web, 7 Dec 2026; standard mode):

1. "overlap gap property random k-XORSAT Gaussian elimination stable algorithms fail
   linear structure" — nearest: Yung 2024 (read, §5).
2. "Cai-Fürer-Immerman construction non-abelian groups gadgets lower bound counting logic
   rank logic" — nearest: Brachter and Schweitzer (arXiv 2003.13745v2, resolved; groups built from
   CFI graphs; group isomorphism, not known to be in P; not read); Ó Conghaile 2022
   (cohomological algorithms; abstract read; no lower bound with a non-abelian twist).
3. "\"bounded color class\" OR \"bounded colour class\" isomorphism non-abelian groups
   rank logic lower bound undefinable" — nearest: Lichter, Schweitzer 2020 (positive,
   dihedral classes; abstract); Lichter, Raßmann, Schweitzer 2024 (WL dimension; abstract);
   Lichter's dissertation (TU Darmstadt; the repository page refused automated access;
   **not opened**, listed for the owner); Lichter, Pago 2024 (read in part, row 17).
4. "polynomial-time query not definable in fixed-point logic with counting without linear
   equations or CFI construction" — every hit was CFI-based or a positive result.
5. "rank logic or counting logic inexpressibility via structures with non-abelian colour
   class automorphism groups, generalized CFI over groups" — nearest: Dahan 2025, 2026
   (group order logic; abstracts read, rows 8 and 13).

Term searches in held full texts for "non-abelian", "nonabelian", "non-Abelian",
"nonsolvable": Pago's dissertation (one passage, pp. 47–48: CPT canonizes dihedral colour
classes; no lower bound), Pago 2024, Dawar–Grädel–Pakusa 2019, Lichter 2021,
Bodirsky–Rydval: no lower bound over a non-abelian group.

**Second run (rework).** No further web search. The audit's nine searches found four sources
this note had missed (rows 18–21, 23). I read their statements (read depth in §8) and the
repository record `notes/a/A-08-novelty-search.md` §2.8, which had recorded the first
OpenAI preprint and the Liston deposit before the first run of this note: the first run
should have checked the repository's own record. Term searches in held texts this run:
Pakusa's dissertation for "non-Abelian", "all known", "most of the known", "reduce to"
(pp. 67, 69, 73 found); Bodirsky–Rydval v8 pp. 2–4 read in full; the two OpenAI
preprints, the Liston deposit and Lichter 2210.07869 for "charge", "twist", "non-abelian",
"nonabelian", "multipede".

How the nearest sources differ from a refuter: the OpenAI preprints and the Liston deposit
[U] give decision problems in P with claimed CPT lower bounds and non-abelian automorphism
or colour groups, but their hard pairs are charges over $\mathbb F_3$, $\mathbb F_2$ or
$\mathbb Z/2^{2e}$. Gkantzounis couples an $\mathbb F_3$ cokernel class with a sign, but for
an equivalence relation, not a logic containing FPC. Brachter–Schweitzer and Lichter–Pago build
non-abelian objects (groups; a coset-CSP over $S_{18}$) whose hardness is inherited from
abelian CFI or Tseitin twists, and neither is an FPC bound for a problem in P. Rossman and
Dahan are bounds without twist, for function problems. Bodirsky–Rydval is a decision bound
whose template avoids abelian pp-constructions, but whose proof uses a $\mathbb Z_2$ twist.

**Third run: the search record for §6.1 (second audit defect E).** The claim searched:
T8 read at the level of hard instances (every lower bound for a decision problem against
FPC or a logic containing it rests on a twist over a finite abelian group), as opposed to
the reduction-level statements in print, and tested against the literature after 2015.
No source found after a search under (web, 7 Dec 2026, standard mode):

6. "all known lower bounds fixed-point logic with counting rank logic choiceless
   polynomial time rely on linear equations over abelian groups CFI twist observation";
7. "hard instances descriptive complexity lower bounds cokernel class cohomology
   obstruction CFI charge abelian group every known separation";
8. "\"Cai-Fürer-Immerman\" lower bounds survey \"abelian\" obstruction non-abelian
   \"no known\" separation logic polynomial time 2025 OR 2026".

Nearest hits, how each differs, read depth: Berkholz and Grohe (arXiv 1607.04287v1, resolved) say the
CFI construction is the only systematic construction of hard examples for graph
isomorphism known (search snippet only; about graph isomorphism algorithms, not about the
form of the obstruction). Dawar, ICALP 2024 invited paper "Limits of symmetric
computation" (doi 10.4230/LIPIcs.ICALP.2024.1, resolved: "Limits of Symmetric Computation (Invited Talk)", Dawar, 2024; snippet only): a survey
of CFI-type lower bounds for symmetric models, no instance-level hypothesis seen in the
snippet. Ó Conghaile 2022 and Pago's dissertation: already listed. Bodirsky and Rydval
(read) separate the two readings for their own Theorem 4.23 (p. 4; §4.2, p. 29), not in
general. Three search names do not make a novelty search; the owner decides.

## 8. Sources and read depth

Identifiers resolved by the script of `checks/` (log lists title, first author, year).
PDF copies saved this run in `sources/pdf/` are marked (copy saved).

| Source | Identifier | Version read | Read depth |
| --- | --- | --- | --- |
| Atserias, Bulatov, Dawar 2009 | doi 10.1016/j.tcs.2008.12.049 | journal, via B-002 and S-02 | not reread; cited by note |
| Barto, Kozik, *CSPs solvable by local consistency methods*, J. ACM 61(1) 2014 | doi 10.1145/2556646 | published text, `Barto-Kozik-2014-...JACM61-published.pdf` | full text pp. 3:1–3:10 (abstract, §§1–6, Thm 7.1); §§7–8 statements located only |
| Barto, Krokhin, Willard, *Polymorphisms, and how to use them* (DFU 7, 2017) | doi 10.4230/DFU.Vol7.15301.1 (DataCite) | held PDF | sections: Example 8 (p. 5), §5.5–5.6 (pp. 30–32) |
| Atserias, Ochremiak, *Proof complexity meets algebra* | arXiv 1711.07320v2 (copy saved) | v2, 25 Sep 2018 | sections: abstract, §1 (pp. 1–5), Thm 8 statement (§5), §6 opening, §§6.1–6.4 statements, Lemmas 23–24 with proofs (pp. 49–50), Thm 17 discussion (p. 56) |
| Thapper, Živný, *The limits of SDP relaxations for general-valued CSPs* | arXiv 1612.01147v3 (copy saved) | v3, 13 Mar 2018 | sections: abstract, §1 (pp. 1–5), §3.3 (pp. 12–13), §3.4 opening (pp. 13–14) |
| Dawar, Wang, *Lasserre lower bounds and definability of semidefinite programming* | arXiv 1602.05409v2 (copy saved) | v2 | sections: abstract, §1 (pp. 1–3), proof of Lemma 17 and §7 (pp. 25–27) |
| Gamarnik, *The overlap gap property* | arXiv 2109.14409v1 (copy saved); PNAS doi 10.1073/pnas.2108492118 | arXiv v1. The arXiv page now gives the title with "Geometric barrier"; the PDF and PNAS say "Topological barrier" | sections: abstract, pp. 11–12, pp. 19–20; term search for XOR |
| Yung, *Limits of sequential local algorithms on the random k-XORSAT problem*, ICALP 2024 | arXiv 2404.17775v2 (copy saved); doi 10.4230/LIPIcs.ICALP.2024.123 | arXiv v2 | sections: abstract, §1.1–1.2 (pp. 1–4), §2 (pp. 9–11) |
| Achlioptas, Molloy, *The solution space geometry of random linear equations* | arXiv 1107.5550v2 (copy saved) | v2, 9 Oct 2015 | sections: abstract, §1–§1.1 (pp. 1–4) |
| Bodirsky, Rydval, *On the descriptive complexity of temporal CSPs* | arXiv 2002.09451v8 | v8, 7 Jun 2022 | sections: abstract, §1.1 (pp. 3–5), Thm 2.3 (p. 8), §4.2 (pp. 29–33) |
| Rossman, *Choiceless computation and symmetry* | doi 10.1007/978-3-642-15025-8_28 | author copy | sections: abstract, §4 (pp. 8–9: Def. 4.1, Lemma 4.2, Prop. 4.3), §6 (p. 12: Thm 6.1, Prop. 6.2, proof of 6.1) |
| Lichter, *Separating rank logic from polynomial time*, J. ACM 70(2) 2023 | doi 10.1145/3572918; arXiv 2104.12999v5 | arXiv v5 | Thm 67 with proof outline, Thm 68 with proof (pp. 60–61); §5 opening (p. 9); rest via T-06 §1 |
| Schweitzer, Seebach, *Resolution with symmetry rule applied to linear equations* | arXiv 2101.05142v1 | v1 | abstract and §1 (pp. 1–2) |
| Lichter, Pago, *Limitations of affine integer relaxations for solving CSPs* | arXiv 2407.09097v3 | v3, 8 Jan 2026 (scratch copy, not saved to `sources/pdf/`) | abstract and §1 (pp. 1–3) |
| Pago, *Limitations of choiceless computation*, dissertation, RWTH 2023 | no DOI resolved | held PDF | §3.2.1 end and §3.2.2 (pp. 47–51) |
| Chen, Flum, Liu 2025 | arXiv 2507.01459v1 (resolved this run) | held PDF | abstract only |
| Dahan, *Group order logic* | arXiv 2505.15359v1 | — | abstract only |
| Dahan, *Subgroup accessibility in group order logic* | arXiv 2609.00499v1 | — | abstract only |
| Lichter, Schweitzer, *Canonization for bounded and dihedral color classes in CPT* | arXiv 2010.12182v1 | — | abstract only |
| Pago 2026, *Optimal lower bounds for symmetric modular circuits* | arXiv 2604.04760v2 (resolved this run) | held PDF | abstract only |
| Atserias, Dawar, Ochremiak 2019, *On the power of symmetric linear programs* | arXiv 1901.07825v1 (resolved this run) | held PDF | abstract only |
| Ó Conghaile 2022 | arXiv 2206.15253 | held PDF | abstract only |
| Gaevoy 2026, Dawar–Grädel–Kullmann–Pago 2025 | doi 10.4230/LIPIcs.MFCS.2026.97 (resolved in the second run); arXiv 2504.16820v1 (resolved) | held PDFs | abstracts only |
| *Second run:* OpenAI, *Choiceless polynomial time with counting does not capture polynomial time*, 23 Sep 2026 | doi 10.83295/w6f2-js7n (DataCite: preprint, publisher Valency) | `paper.pdf` of commit `adc7f12…` of the repository linked from the DOI, SHA-256 `3e16a83b…f10f` (same as the audit's); copy saved as `sources/pdf/OpenAI-2026-CPT-with-counting-does-not-capture-P-preprint-doi10.83295-w6f2-js7n.pdf` | statements: abstract, §1 (pp. 1–6), Prop. 5 (p. 9), §3.1 and Lemma 6 (pp. 10–11). Proofs not read. Unrefereed [U]. The DOI record lists Lean files as supplements; not examined |
| *Second run:* OpenAI, *Witnessed symmetric choice is strictly stronger than choiceless polynomial time with counting*, 24 Sep 2026 | doi 10.83295/pybe-sguw (resolved in the third run); same repository and commit | SHA-256 `d648a0d8…db9f` (same as the audit's); copy saved as `sources/pdf/OpenAI-2026-witnessed-symmetric-choice-stronger-than-CPT-preprint.pdf` | statements: abstract, §1 (pp. 1–3), p. 8. Unrefereed [U] |
| *Second run:* Liston, *Choiceless polynomial time on graphs of maximum degree three*, version 1, 7 Nov 2026 | doi 10.5281/zenodo.24048227 (DataCite) | held, `sources/pdf/Liston-2026-CPT-max-degree-three-towers.pdf` | statements: p. 1 (provenance and status), abstract (pp. 1–2), Thm 1 (pp. 7–8), Thms 5–7 and Cor. 7.1 (pp. 10–12), §3.1 (pp. 13–14). States that its proofs were produced by AI models and not refereed by humans [U] |
| *Second run:* Lichter, *Witnessed symmetric choice and interpretations in fixed-point logic with counting* | arXiv 2210.07869v8 | held, v8 of 13 Apr 2026 | abstract and §1 (pp. 1–5): Thms 1.1–1.3 (p. 4); §7 not read |
| *Second run:* Gkantzounis, *Cohomological k-equivalence does not capture graph isomorphism* | arXiv 2611.26672v1 | held | abstract and §1 (pp. 1–2) |
| *Second run:* Bodirsky, Rydval, again | arXiv 2002.09451v8 | as above | added: pp. 2–3 (the sentence on all known FPC separations; Thm 1.1) and p. 4 (the reduction remark) in full |
| *Second run:* Pakusa, *Linear equation systems and the search for a logical characterisation of polynomial time*, dissertation, RWTH Aachen 2015 | no DOI resolved (title page checked in T-06) | held, `...-Pakusa16.pdf`; printed page numbers | pp. 67, 69, 73 and the opening of Chapter 5 (pp. 113–114), in full |
| *Second run:* Rossman 2010, again | as above | as above | added: Thm 3.3 (p. 7) and the Support Theorem 5.1 (§5), statements |
| *Third run:* Pago, *Choiceless computation and symmetry: limitations of definability*, CSL 2021, LIPIcs 183, 33:1–33:26 (the page range of the held copy; corrected by the chair on 8 Dec at the owner's word) | doi 10.4230/LIPIcs.CSL.2021.33 (DataCite: conference paper, Pago, 2021); the same paper is arXiv 2401.07147v1 (13 Jan 2024; its only version; arXiv records the DOI and "Appeared at CSL 2021") | held, `Pago-2021-...-arXiv2401.07147v1.pdf` (a byte-identical second copy, `Pago-2024-...-arXiv2401.07147.pdf`, was deleted on 8 Dec); pages 33:n of the LIPIcs layout | abstract, Thm 2 and Cor. 3 (p. 33:4), opening of §3 (p. 33:4) |
| *Third run:* Dawar, Richerby, Rossman, *Choiceless polynomial time, counting and the Cai–Fürer–Immerman graphs* | doi 10.1016/j.apal.2007.11.011 | held author copy, `Dawar-Richerby-Rossman-2008-CPT-CFI-authorcopy.pdf` | abstract; Thm 40 and Cor. 41 (p. 31); statements of Thms 17 and 22 located |
| *Third run:* Liston, *The A-group dichotomy for choiceless polynomial time on bounded colour classes*, version 1, 6 Nov 2026 | doi 10.5281/zenodo.24025833 (DataCite: preprint) | Zenodo PDF, SHA-256 `e56dc348…2824` (same as the second audit's); copy saved as `sources/pdf/Liston-2026-A-group-dichotomy-CPT-bounded-colour-classes-zenodo24025833.pdf` | statements: p. 1 (provenance: proofs produced by an AI model; two AI referees; "no human refereeing yet, and there is no machine-checked formal proof"), abstract, Thm B (p. 7), §3.1 (pp. 9–10), §3.3 (pp. 10–12). Unrefereed [U] |

**Not opened (for the owner).** Feder, Vardi 1998 (SIAM J. Comput.; the primary source
that 3-LIN$(p)$ lacks bounded width). Larose, Zádori 2007. Chan 2016 (J. ACM; Theorem G.8),
Tulsiani 2009, Schoenebeck 2008, Grigoriev 2001 (the SoS base case). Torán 2013 (CFI
formulas in resolution). Mézard, Montanari 2009 (OGP of the XORSAT core). Lichter's
dissertation (TU Darmstadt; the repository refused automated access). None was searched
for an open copy in this run except Lichter's dissertation. *Second run:* Liston's
"A-group dichotomy" deposit [Lis26c] (cited for Theorem B, minimal non-abelian
$p$-groups) was not searched for or opened. *Third run:* it is now opened (row 22).

## 9. Not verified

- §1, "exactly": stated in print as Bodirsky–Rydval Thm 1.1 (a compilation; second
  run). My own derivation uses four statements, two of them read only in a survey or in
  S-02; that Taylor algebras omit type 1 is not read. The printed ABD Theorem 22 lacks a
  core hypothesis (repository record).
- §2: the primary proofs that 3-LIN$(p)$ lacks bounded width (Feder, Vardi) and of the
  necessity of omitting types 1 and 2 (Larose, Zádori) are not read. My reading of width
  $(2n^2,3n^2)$ is derived, not audited.
- §3: the proofs of Atserias–Ochremiak Theorems 5–8 and 12 are not read. Torán's lower
  bound is cited through Schweitzer–Seebach.
- §4: the base Lasserre lower bound (Chan, Tulsiani, Schoenebeck, Grigoriev) is second
  hand; the claim that Chan's instances have a large cokernel is not checked.
- §5: Lemma 2 of Yung is credited there to Mézard and Montanari, not read. The kernel
  reading of the gap is a one-line derivation of mine.
- §6, row 8: Lichter's main theorem is sourced as a statement; its proof rests on the
  blurrers of Sections 6–9, not read (T-06 §8).
- §6, row 12: the proofs of Rossman's Propositions 4.3 and 6.2 are not read.
- §6, rows 3, 9, 13, 15: abstracts only.
- §7: five web searches and term searches in held texts; not a systematic literature
  search. A source with an FPC or rank-logic bound over a non-abelian twist may exist.
- *Second run.* Rows 18–22: the OpenAI preprints and the Liston deposit are unrefereed;
  only their statements were read; their proofs and their correctness are not assessed
  (another scout reads the first preprint in full under A-13). Row 22: statements only,
  unrefereed; that the cokernel of $d_2$ on the triangulated 3-torus is $\mathbb Z/p$ is my
  reading, not computed. Row 23: Lichter's §7 not read. Row 24: abstract and introduction
  only.
- *Second run, closed in the third.* That the isomorphism type of the structures of row
  18 depends only on the total charge is derived by the second audit from (7)–(8) of the
  preprint and computed for $L=2$ (`checks/audit2_Z-04_checks.py`, part A3; with A4,
  $\dim\operatorname{coker}\partial=1$ for $L=2,3,4$). Derived by the audit, not by me;
  not audited further. So the hard pair of row 18 is a narrow twist over $\mathbb F_3$.
- *Third run.* Rows 25, 26: statements read; the proofs of Pago's Theorem 2 and of DRR
  Theorem 40 are not read.
- *Second run.* Bodirsky–Rydval Thm 1.1 is a compilation of cited results; its
  convention for "Datalog" was not checked against the paper's §2.4.

## 10. Changes after the first audit

Audit: `ledger/2026-12-07-Z-04-auditor-1.md` (fail; three major, eight minor defects).

| Defect | Where | Change |
| --- | --- | --- |
| 1 (major) | §0, §6 table, §6 row 12, §6.2, §7 | Rows 18–23 added: the two OpenAI preprints [U], the Liston deposit (Thms 1, 6, 7 and the cited Thm B) [U], Lichter 2210.07869. Each with its standing and its twist: rows 18–21 and 23 are twists over an abelian group ($\mathbb F_3$; $\mathbb F_3$; $\mathbb F_2$ and $\mathbb Z/2^{2e}$; $\mathbb F_2$; $\mathbb Z_2$); row 22 is not determined. The audit's reading of the first preprint is confirmed: a charge in $\mathbb F_3$ (Prop. 5, p. 9). The three false sentences are rewritten: "the only proved non-definability for CPT with counting" (now: the only one in the refereed literature read, with the 2026 claims named); "for CPT the hypothesis is vacuous" (now: no refereed decision bound; unrefereed claims exist and fit T8); row 11 "no non-abelian hard instances found" (now: non-abelian colour groups occur in Liston's claimed bound, but the twist is over $\mathbb F_2$). Row 24 (Gkantzounis) added from the audit's list |
| 2 (major) | §0, added §6.1 | The printed form of T8 cited: Bodirsky–Rydval v8 p. 2; Pakusa pp. 67, 69, 73, 113. Rule 6: T8 is in print in substance. The tension with Bodirsky–Rydval p. 4 drawn: for their own Theorem 4.23 the "at least as hard" reading is not shown. The "most known examples" sentence is at the opening of Chapter 4 (p. 69), not Chapter 5, in the copy held |
| 3 (major) | §0 table, §5 | "Fails exactly when" for the overlap gap replaced by the one-directional statement with Yung's conditions; the converse is not sourced. Rows 1–4 keep "exactly", each with its two-sided source; row 1 now also cites Bodirsky–Rydval Thm 1.1 (p. 3) |
| 4 | twist paragraph | Criterion (i) declared vacuous for linear systems; the column now records only "linear systems over an abelian group" and narrowness |
| 5 | §6 row 6; B-021 | Local triviality cited: Duplicator's existential $\ell$-pebble game strategy (proof of Prop. 4.21, p. 32) |
| 6 | §6.2; hand-in | "Four narrowings" replaced by one narrowing (decision problems) and three clarifications. The "known boundary: logics without counting" removed from the wording |
| 7 | §5 | E9: "sources found:" wording; Bresler–Huang marked not read by me; the follow-up names both Gamarnik and Bresler–Huang |
| 8 | B-022 | Unique-witness test: T3 does not apply; a function problem has no witnesses (read against the reworded T3 on `main`) |
| 9 | B-020 | Oracle test: one answer, "not applicable, because …" |
| 10 | §6 row 14 | Parity cited first hand: Rossman Thm 3.3 (p. 7), Thm 5.1 |
| 11 | §8 | Gaevoy DOI resolved (`checks/Z-04_identifier_check.log`) |

Also changed: the T8 wording (§6.3) now speaks of charges on one base, as in E1, so that
CFI-type structures (rows 2, 18–21) and linear systems are both covered; the identifier
script now resolves five DataCite DOIs and retries once on failure.

## 11. Changes after the second audit

Audit: `ledger/2026-12-07-Z-04-auditor-2.md` (fail on defect A); third attempt under the
chair's ruling `ledger/2026-12-07-Z-04-chair-1.md` (on `main`): defects A to H only.

| Defect | Where | Change |
| --- | --- | --- |
| A (major) | §0; §6 row 12 detail; rows 25, 26; §6.2 item 1; §6.3; B-022 Reach | The sentence "in the refereed literature read here, Rossman's is the only non-definability result for CPT with counting" is replaced in the note and in B-022: for CPT with counting and unbounded rank the refereed results read are Rossman 2010, Thm 6.1, and Pago, CSL 2021, Cor. 3 (p. 33:4, read), both for problems that are not decision problems, both with no twist. Pago's paper is named beside Rossman in §0, §6.2 and §6.3. Row 25 added |
| B | §6 row 12 detail; row 26 | Dawar–Richerby–Rossman reported correctly: a non-definability result for CPT(Card) with sets of rank $o(\log n/\log\log n)$, a fragment containing FPC (Thm 40, Cor. 41, p. 31); a $\mathbb Z_2$ twist. Row 26 added |
| C | row 19; §8 | doi 10.83295/pybe-sguw cited (resolved) |
| D | row 22; §6.2; §8; §9 | Liston's Theorem B read (statements): a unit charge in $\mathbb Z/p=\langle c\rangle$, central in $M$; unrefereed |
| E | §6.1; §7 | The contribution sentence replaced by a qualified one, with a search record of three further queries |
| F | §0; §6.3 | "say it" replaced by "as a statement about reductions", with "most" and "all known"; §6.3 now carries the second audit's text unchanged |
| G | §6.2 | "Q4 is open" replaced by "open in the literature; the project's answer is under audit" |
| H | §9 | The item on the isomorphism type of the charged grids is recorded as derived by the second audit (A3, computed for $L=2$) |

Nothing else in the note or in B-020, B-021 was changed in the third run.
