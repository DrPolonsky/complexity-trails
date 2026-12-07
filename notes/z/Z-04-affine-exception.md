# Z-04. The affine exception, and a test of T8

Scout note, 7 Dec 2026, first run. Nothing here is audited. Marks used:

- **[S]** sourced: the statement was read in the full text of the source, page given.
- **[S2]** sourced at second hand: a source read in full reports it; the primary source
  was not opened.
- **[D]** derived here: the argument is given here; not audited.
- **[C]** conjectured. **[O]** open.

Read depths per source are in §8. Steps taken on trust are in §9. Identifiers were
resolved by `checks/Z-04_identifier_check.py` (log `checks/Z-04_identifier_check.log`):
title, first author and year match for every one.

**The question.** In five settings a structural method fails on linear equations over a
finite abelian group, while Gaussian elimination solves them. For each: the method, the
statement of the failure, its source, and whether the hard instances are a twist in the
sense of `STATE.md` E1, that is, two systems with the same matrix whose right-hand sides
differ by a class in the cokernel that vanishes locally. Then the test of hypothesis T8.

**What "twist" means below.** Any unsolvable system $Ax=b$ has $[b]\ne0$ in
$\operatorname{coker}A$; that alone is empty. The twists of E1 carry two more features:
(i) a solvable partner $Ax=b'$ with the same $A$; (ii) local triviality: on every small
subsystem the two right-hand sides differ by a coboundary. Below, "twist: yes" means (i)
and (ii) hold for the hard pair. "Narrow twist" means moreover that the cokernel is one
copy of the group, $H^1\cong G$, as for CFI over a connected graph.

## 0. Summary

| Setting | Method | Fails exactly when | Source of the failure | Twist |
| --- | --- | --- | --- | --- |
| FPC, $C^\omega_{\infty\omega}$ | $C^k$-invariance (bijective games) | the core pp-constructs $E_{G,3}$ or is of unary type | ABD Thm 10, p. 1672 [S]; ABD Cor. 23 [S, via S-02]; "exactly": [D] | yes, narrow ($a\in G$) |
| Bounded width | $(k,l)$-consistency, Datalog | the core does not omit TCT types 1, 2; equivalently pp-constructs 3-LIN$(p)$ | Barto, Kozik 2014, Conj. 4.3 proved (p. 3:7, Thm 6.6 p. 3:10) [S]; BKW Thms 66, 67 (p. 31) [S] with [S2] for Feder, Vardi | yes, narrow (Tseitin over $G$) |
| Resolution, bounded-depth Frege, PC over $\mathbb R$ | width; closure under pp-interpretations | the language has unbounded width, i.e. pp-interprets 3LIN$(G)$ | Atserias, Ochremiak, Thm 1 and Cor. 1 (pp. 3–4), Thm 11 (p. 47), Thm 12 (p. 48), Lemma 23 (p. 49) [S] | yes, narrow |
| Sums of squares, Lasserre | level or degree | the language simulates $E_{G,3}$; equivalently the support violates the bounded width condition | Thapper, Živný Thm 2 (p. 12) [S]; base case Thm 3 (p. 14) [S2]; Atserias, Ochremiak Thm 10 (p. 46) [S] | yes, not narrow (random-like instances) |
| Overlap gap | stability of algorithms | random $k$-XORSAT above the core threshold | Yung 2024, Thm 1 (p. 3), Lemma 2 (p. 11) [S]; Achlioptas, Molloy Thm 1 (p. 4) [S] | **no**: a kernel phenomenon |

**T8 (§6).** Confirmed so far for decision problems and logics that contain FPC. Narrowed
in four ways. The nearest candidate refuter is Rossman 2010, Theorem 6.1: a function
problem in polynomial time (the set of hyperplanes of a vector space), proved not
computable in CPT with counting, with no twist. The nearest decision case is Bodirsky and
Rydval, Theorem 4.23: the template does not pp-construct equations over any abelian group,
yet the proof interprets a twist over $\mathbb Z_2$.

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

Gamarnik's survey does not state this exception. Its only mention of random K-XOR
(p. 19) is in the paragraph on weak clustering; its Table 1 (p. 20) lists no XOR model.
`STATE.md` E9 attributes "blind to linear algebra" to Gamarnik 2021 and Bresler, Huang
2022; the sources for it are Yung 2024 and Achlioptas, Molloy 2015.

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
| 6 | Temporal CSP | FPC | $\mathrm{CSP}(\mathbb Q;X)$ | **yes**, $\mathbb Z_2$ | see below | Bodirsky, Rydval Thms 1.4, 1.5 (p. 4), 4.23 (pp. 32–33) [S] |
| 7 | Grädel, Pakusa | $\mathrm{FPR}_\Omega$, $q\notin\Omega$ | CFI over $\mathbb F_q$ | yes, $\mathbb Z_q$ | T-06 §1 | T-06 (audited pass) |
| 8 | Lichter | IFP + uniform rank | CFI over $\mathbb Z_{2^q}$ | yes, $\mathbb Z_{2^q}$ | pairs with $\sum g=\sum f+2^{q-1}$ | Thm 67 (p. 60), Thm 68 (pp. 60–61) [S statement; proof uses Lemma 58, not read]; T-06 §6 |
| 9 | Dawar, Grädel, Lichter | invertible-map equivalence, all primes | CFI over $\mathbb Z_{2^i}$ | yes | as 8 | abstract (T-06) |
| 10 | CFI over non-abelian groups | any logic | — | — | no lower bound found | §7 |
| 11 | Bounded colour class size, non-abelian | FPC, rank | isomorphism | no non-abelian hard instances found | FPC bounds on this class are CFI (class size 4) | Hella p. 15 via Z-07; Lichter, Schweitzer 2020, abstract (positive result for dihedral classes in CPT) |
| 12 | Rossman | CPT with counting | **function**: $V\mapsto H(V)$, hyperplanes | **no** | support obstruction under $\mathrm{GL}(V)$ | Thm 6.1, Prop. 6.2 (p. 12), Prop. 4.3 (p. 9) [S statements] |
| 13 | Dahan 2026 | any logic for P | **function**: generating sets of accessible subgroups | no (as far as the abstract shows) | no symmetric generating set of polynomial size | arXiv 2609.00499, abstract only |
| 14 | Blass, Gurevich, Shelah | CPT without counting | parity; bipartite perfect matching | no | support of sets under $\mathrm{Sym}(n)$ | Pago thesis Thm 3.2.2 (p. 49) [S2] |
| 15 | Symmetric circuits and LPs | symmetric $\mathrm{MOD}_m$ circuits; symmetric extended formulations | AND; matching polytope | no | orbit and support counting | Pago 2026, abstract; Atserias, Dawar, Ochremiak 2019, abstract |
| 16 | Overlap gap | sequential local algorithms | random $k$-XORSAT | no | kernel weight gap (§5) | Yung 2024 [S] |
| 17 | Affine relaxations | $\mathbb Z$-affine $k$-consistency, BLP+AIP, CLAP | a Maltsev CSP; a coset-CSP over $S_{18}$ | yes, $\mathbb Z_2$ and $\mathbb Z_3$ | OR of two Tseitin systems | Lichter, Pago 2024, Thms 1.1–1.3 (pp. 2–3) [S statements] |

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
the parity result for CPT without counting and the support bound of Dawar, Richerby and
Rossman for CFI, which is not a non-definability result. So Rossman's is the only proved
non-definability for CPT with counting, and it is for a function problem [S2 for the
list].

**Verdict: confirmed so far, and narrowed.** No decision problem in P was found that is
proved undefinable in a logic containing FPC without a twist over a finite abelian group
in its hard instances. The search was not exhaustive (§7). Four narrowings are forced by
the evidence.

1. *Counting is required.* For logics without counting the hypothesis fails at once: CPT
   without counting does not define parity (row 14), with no twist. "Its extensions" must
   mean logics that contain FPC.
2. *Decision problems only.* Rossman's Theorem 6.1 (row 12) is a proved bound for CPT
   with counting, for a function problem in polynomial time, with no twist. If function
   problems count as "a problem in polynomial time", **T8 as worded is refuted** by it.
   Row 13 points the same way, read from an abstract only.
3. *"Interprets a twist" is about instances, not about the template.* Row 6: the
   template pp-constructs no abelian equations, yet the hard pair is a $\mathbb Z_2$ twist
   reached by a Datalog-style reduction. A version of T8 stated through pp-constructions
   would be false.
4. *The twist may sit deep.* Row 8: Lichter's hidden twist is $2^{q-1}$, an element of
   order 2 lying in $2\operatorname{coker}$ (T-06 §0). A twist "over an abelian group"
   must allow cyclic groups of prime-power order and depth in the filtration
   $p^d\operatorname{coker}$, not only $\mathbb F_p$-spaces.

For CPT the hypothesis is vacuous: no decision problem in P is known to be undefinable in
CPT (Pago thesis §3.2.2 [S2]; Q4 is open).

**The wording I would give T8.**

> **T8 (narrowed).** Let $L$ be a logic that contains FPC (rank logics, CPT with
> counting, $C^\omega_{\infty\omega}$, $L^\omega_{\infty\omega}(\mathbf Q_n)$). Every
> proof in the literature that a Boolean query in polynomial time is not definable in $L$
> exhibits, through an interpretation or reduction used in the proof, pairs of linear
> systems over a finite abelian group with the same matrix whose right-hand sides differ by
> a cokernel class that vanishes on every small subsystem. *Refuted by:* such a proof for a
> Boolean query whose hard pairs admit no such interpretation. *Known boundary:* the
> hypothesis fails for function problems (Rossman 2010, Thm 6.1) and for logics without
> counting (Blass, Gurevich, Shelah).

Status of this wording: conjectured, with the evidence of the table. It is a statement
about the literature as surveyed here, not a theorem.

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

How the nearest sources differ from a refuter: Brachter–Schweitzer and Lichter–Pago build
non-abelian objects (groups; a coset-CSP over $S_{18}$) whose hardness is inherited from
abelian CFI or Tseitin twists, and neither is an FPC bound for a problem in P. Rossman and
Dahan are bounds without twist, for function problems. Bodirsky–Rydval is a decision bound
whose template avoids abelian pp-constructions, but whose proof uses a $\mathbb Z_2$ twist.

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
| Gaevoy 2026, Dawar–Grädel–Kullmann–Pago 2025 | doi 10.4230/LIPIcs.MFCS.2026.97 as printed (not resolved); arXiv 2504.16820v1 (resolved) | held PDFs | abstracts only |

**Not opened (for the owner).** Feder, Vardi 1998 (SIAM J. Comput.; the primary source
that 3-LIN$(p)$ lacks bounded width). Larose, Zádori 2007. Chan 2016 (J. ACM; Theorem G.8),
Tulsiani 2009, Schoenebeck 2008, Grigoriev 2001 (the SoS base case). Torán 2013 (CFI
formulas in resolution). Mézard, Montanari 2009 (OGP of the XORSAT core). Lichter's
dissertation (TU Darmstadt; the repository refused automated access). None was searched
for an open copy in this run except Lichter's dissertation.

## 9. Not verified

- §1, "exactly": derived from four statements, two of them read only in a survey or in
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
