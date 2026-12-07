# S-02. Schaefer's classes under symmetric solvers

Scout note, 7 Dec 2026, second run after the first audit
(`ledger/2026-12-07-S-02-auditor-1.md`), third run after the second audit
(`ledger/2026-12-07-S-02-auditor-2.md`, pass). Each statement carries its own status.
The text of the second run passed the second audit. The third run corrects the
defects E1 to E6 of that audit; these corrections are not audited. Sources and read
depths: Section 5. Steps taken on trust: Section 6. Changes after the first audit:
Section 7. Changes after the second audit: Section 8.

## 0. The corrected table

$\Gamma$ is a finite set of relations on $\{0,1\}$. An instance is a finite structure
in the signature of $\Gamma$ (Section 1.2). The six classes are taken in the
polymorphism form (Section 1.1). A language can lie in several classes; the first row
that applies governs.

| $\Gamma$ | Complexity | FPC (and LFP) | $C^\omega_{\infty\omega}$ | CPT(Card) | Definable solution |
| --- | --- | --- | --- | --- | --- |
| 0-valid or 1-valid | trivial | yes, first-order | yes | yes | yes: the constant assignment |
| Horn, or dual Horn | P | yes, in LFP without counting; complement in monadic Datalog | yes | yes, even CPT without counting | yes: the least (greatest) solution, in LFP |
| bijunctive (2-SAT) | P | yes, in LFP without counting; complement in Datalog | yes | yes, even CPT without counting | no isomorphism-invariant selector (Proposition S) |
| affine, in no class above | P | no | no | open as far as the sources read show | no isomorphism-invariant selector (Proposition S) |
| in none of the six classes | NP-complete | no, without any assumption | no | no if $\mathrm{P}\ne\mathrm{NP}$; without that assumption, no source found (search terms in 2.6) | no (Proposition S, and 4) |

Status by cell: Section 3. The affine "no" is **sourced** for $E_{\mathbb{Z}_2,3}$ and
**derived** for every other language of that row (Proposition A). The selector cells
of rows 3 to 5 rest on Lemma Q and Proposition S, written in the second run; the
second audit confirmed every step (status: the chair's ruling). They hold only under
the convention above: a bijunctive or affine language that also lies in an earlier
class has a definable selector (first-order if 0-valid or 1-valid, in LFP if Horn or
dual Horn; for Horn and dual Horn in the polymorphism reading this needs the unread
dictionary direction, 2.7 Scope) (Section 3). The bijunctive cell rests on the
Aspvall, Plass, Tarjan criterion (not read).

## 1. Definitions

### 1.1 Schaefer's classes

A Boolean constraint language is a finite set $\Gamma$ of relations
$R\subseteq\{0,1\}^r$. Relational form of the six classes:

- **0-valid**: every relation contains the all-zero tuple. **1-valid**: dually.
- **Horn**: every relation is the solution set of a CNF whose clauses have at most
  one positive literal. **Dual Horn**: at most one negative literal.
- **Bijunctive**: every relation is the solution set of a 2-CNF.
- **Affine**: every relation is the solution set of a system of linear equations
  over $\mathbb{Z}_2$.

Polymorphism form (Chen 2006, Theorem 3.20, p. 12): $\mathrm{CSP}(\Gamma)$ is in P if
$\Gamma$ has one of the six polymorphisms: constant $0$, constant $1$, $\wedge$,
$\vee$, majority, minority $x\oplus y\oplus z$. Otherwise it is NP-complete.

The dictionary between the two forms (Horn iff preserved by $\wedge$, dual Horn iff
by $\vee$, bijunctive iff by majority, affine iff by minority, 0-valid iff by
constant 0) is standard. Chen gives only easy directions for two of them. Example 1.2
(p. 3) verifies that $\wedge$ preserves every Horn clause; Example 1.3 (p. 3) that an
operation preserving each clause preserves their conjunction. That majority preserves
every 2-clause is stated on p. 4 ("It is straightforward to verify"), with a short
verification in footnote 2 (p. 4) (corrected after the second audit, E5). The other
directions were **not read**. In this note the six classes mean
the polymorphism form. Where a statement needs the relational form, the note says so
(see 2.4, after Proposition A).

### 1.2 Instances as structures

Atserias, Bulatov, Dawar 2009 (below: ABD), Section 2.1, p. 1668. Let $B_\Gamma$ be
the structure with universe $\{0,1\}$ and one relation symbol per relation of
$\Gamma$. An instance is a finite structure $A$ in the same signature. Its universe
is the set of variables. A tuple in $R^A$ is a constraint. $A$ is satisfiable iff
there is a homomorphism $A\to B_\Gamma$. $\mathrm{CSP}(B_\Gamma)$ is the class of
such $A$.

The variables carry no order. This is the point of the whole line.

Other presentations appear below where they matter:

- ABD Definition 6, p. 1670: $E_{G,r}$ has universe a finite Abelian group $G$ and
  relations $R^j_a=\{(x_1,\dots,x_j): x_1+\dots+x_j=a\}$ for $a\in G$, $1\le j\le r$.
  An instance of $\mathrm{CSP}(E_{G,r})$ is a system of equations with at most $r$
  variables each and coefficients 1.
- ABD p. 1675, "Feasible$_2$": a system $Ax=b$ over $\mathbb{Z}_2$ as a structure
  whose universe is the disjoint union of rows and columns, with the incidence
  relation of the 1-entries and a unary relation for $b$.
- CNF with unbounded clauses (not used by ABD): universe = variables and clauses,
  binary relations $P(c,x)$ and $N(c,x)$ for positive and negative occurrences.

### 1.3 Definable, symmetric solver, selector

A class of instances is **definable** in a logic $L$ if it is the class of finite
models of one sentence of $L$. Every such sentence is invariant under isomorphism.
So is every CPT program (DRR 2008, Section 4.4, p. 37: the set of active objects is
closed under all automorphisms of the input). A **symmetric solver** here means a
decision procedure of one of these kinds.

A **selector** for $\Gamma$ is a formula $\sigma(y)$ such that on every satisfiable
instance $A$ the set $\{y:A\models\sigma(y)\}$ is the set of variables set to 1 in
some solution. An **isomorphism-invariant selector** is any map $A\mapsto S_A$ of
this kind with $\pi(S_A)=S_{\pi A}$ for every isomorphism $\pi$; every selector
defined by a formula or a CPT program is one.

### 1.4 The solver classes

- **LFP**: first-order logic with least fixed points. **Datalog**: "the extension of
  existential positive formulas with a recursion mechanism for building least
  fixed-points" (ABD p. 1668). ABD pp. 1666 to 1667 say that many tractable CSPs are
  definable in Datalog, "or, to be precise, their complements are", and that every
  Datalog-definable class is decidable in polynomial time.
- **FPC** (written LFP + C in ABD, IFP + C in DRR): LFP with counting. Every class
  definable in it is decidable in polynomial time (ABD p. 1668).
- **$C^\omega_{\infty\omega}=\bigcup_k C^k_{\infty\omega}$**: infinitary logic with
  counting quantifiers $\exists^{\ge i}$ and $k$ variables. Every formula of Datalog,
  LFP and FPC is equivalent to one of $C^\omega_{\infty\omega}$ (ABD p. 1668). It is
  not a polynomial-time logic: it defines non-computable classes. Equivalence in
  $C^k_{\infty\omega}$ is characterized by Hella's bijective $k$-pebble game (ABD
  p. 1670).
- **CPT** and **CPT(Card)**: Choiceless Polynomial Time of Blass, Gurevich and
  Shelah, without and with counting. Polynomial bounds on stages and on active
  objects make every CPT(Card) program simulable in polynomial time (DRR 2008,
  Section 4.4, p. 37). Every FPC formula is simulated by a CPT(Card) program that uses
  sets of rank at most 1, and uses counting if and only if the formula does (DRR 2008,
  Theorem 22, p. 43). So LFP $\subseteq$ CPT and FPC $\subseteq$ CPT(Card).
  CPT(Card) is not contained in $C^\omega_{\infty\omega}$: it decides the parity of
  pre-ordered CFI graphs (DRR 2008, main result, abstract and Section 9).

### 1.5 Reductions

ABD Definition 1, p. 1668. $\mathcal{C}\le_\Theta\mathcal{D}$ if there is a
$\Theta$-interpretation $I$ ($k$-ary, with $p$ parameters) such that **for every
structure $A$ with at least $p$ points** the following are equivalent: $A\in\mathcal{C}$;
$I(A,\bar c)\in\mathcal{D}$ for every proper $\bar c$; $I(A,\bar c)\in\mathcal{D}$ for
some proper $\bar c$. A proper $\bar c$ is a tuple of $p$ pairwise distinct points.
$\Theta$ is one of: positive quantifier-free ($\le_{pqf}$), existential positive
($\le_{ep}$), Datalog ($\le_{datalog}$), of increasing power. All three are
transitive. Definability in $C^\omega_{\infty\omega}$ is preserved downwards by all
three; the finitely many structures with fewer than $p$ points "can be handled
individually" (ABD p. 1668).

## 2. The cells

### 2.1 0-valid and 1-valid (no row in E5)

**Proposition T (derived).** Let $\Gamma$ be 0-valid. Then every instance is
satisfied by the all-zero assignment. $\mathrm{CSP}(B_\Gamma)$ is the class of all
structures, defined by the sentence $\top$. The selector $\sigma(y):=y\ne y$ defines
a solution. Dually for 1-valid.

If $\Gamma$ may contain the empty relation, "0-valid" should read "every non-empty
relation contains the zero tuple". Then $A$ is satisfiable iff $R^A=\emptyset$ for
every empty $R$, a first-order condition.

**Caveat on ABD Theorem 22 and Corollary 23 (derived, needs audit).** As printed in
the journal text (p. 1682) they carry no core hypothesis: "Let $B$ be a finite
structure and let $\mathbf{B}$ be its algebra." The proof of Theorem 22 begins: since
$\mathrm{CSP}(B)=\mathrm{CSP}(\mathrm{core}(B))$, assume $B$ is a core. But the
hypothesis concerns the algebra of $B$, and the algebra of the core can differ.

Example: $B=(\{0,1\};\{x+y+z=0\})$. Facts used, with their status:

1. *(derived, complete)* The polymorphisms of $B$ are exactly the $\mathbb{Z}_2$-linear
   maps: applying $f$ to the columns $(a_i,b_i,a_i+b_i)$ gives
   $f(a)+f(b)+f(a+b)=0$, so $f$ is additive; conversely linear maps preserve the
   subspace.
2. *(derived, complete)* $\mathrm{CSP}(B)$ is the class of all structures: the
   all-zero map is a homomorphism.
3. *(sourced through ABD's quotation only)* ABD p. 1682: "It is known that
   $\mathrm{typ}(\eta,\theta)\in\{1,2\}$ if and only if $\theta$ centralizes itself
   modulo $\eta$ (see [18, Theorem 7.2])", with the term condition defined on the same
   page. [18] is Hobby and McKenzie 1988, **not read**.
4. *(derived, complete)* In the two-element algebra $\mathbf{B}$ the only prime
   quotient is $0\prec1$, and $1$ centralizes itself modulo $0$: for a linear term
   $f(\bar x,\bar y,\bar z)=L_1(\bar x)+L_2(\bar y)+L_3(\bar z)$, the premise
   $f(\bar a^1,\bar b^1,\bar c)=f(\bar a^1,\bar b^2,\bar c)$ says
   $L_2(\bar b^1)=L_2(\bar b^2)$, which is also the conclusion for $\bar a^2$.

By 3 and 4, $\mathrm{typ}(0,1)\in\{1,2\}$, so $\mathrm{var}(\mathbf{B})$ admits type 1
or 2. **Both** counterexamples depend on fact 3. With it: Corollary 23 fails, since
$\mathrm{CSP}(B)$ is defined by $\top$ (fact 2). Theorem 22 fails too: its
conclusion would make every system $E^{H,u}_a$ with at least $p$ points solvable,
against ABD Lemma 7 (p. 1670). The first run said that the counterexample to Theorem 22
did not need the type fact; that was wrong (audit D1): $B$ refutes Theorem 22 only if
it meets its hypothesis.

Other versions (completed after the second audit, E2). The ICALP 2007 author copy,
Theorem 15 and Corollary 16, has the same wording as the journal ("Let $B$ be a finite
structure"); statements read. The Newton preprint NI07002, Theorem 26 (p. 18),
assumes that the algebra of $B$ is idempotent, which makes $B$ a core. But its
Corollary 27 (p. 19, statement and proof read) has no hypothesis: "If
$\mathrm{CSP}(B)$ is definable in $C^\omega_{\infty\omega}$, then $\mathrm{var}(\mathbf B)$
omits the unary and affine types." Its proof applies Lemma 22 (p. 15, statement read),
which gives $\mathrm{CSP}(D)\le_{ep}\mathrm{CSP}(B)$ only "if $B$ is a core with at
least two points". So the same $B$ refutes NI07002 Corollary 27 and ICALP
Corollary 16 as printed, again conditional on fact 3. The statements hold for cores,
which is how they are used below. Every Boolean language outside the 0-valid
and 1-valid classes is a core (2.5, step 2).

### 2.2 Horn and dual Horn

**Proposition H (derived, complete proof).** Let every relation of $\Gamma$ be given
by a Horn CNF. Then: (a) the complement of $\mathrm{CSP}(B_\Gamma)$ is defined by a
monadic Datalog program; (b) $\mathrm{CSP}(B_\Gamma)$ is defined in LFP without
counting; (c) on satisfiable instances, the least solution is defined by an LFP
formula. Dually for dual Horn, with the greatest solution.

*Proof.* Fix for each $R\in\Gamma$ of arity $r$ a Horn CNF $\varphi_R(x_1,\dots,x_r)$
defining $R$. For an instance $A$ let
$\Phi_A=\bigwedge_{R}\bigwedge_{\bar a\in R^A}\varphi_R(\bar a)$, a Horn CNF over the
variables $A$. Its models are exactly the homomorphisms $A\to B_\Gamma$. Repeated
entries in $\bar a$ do no harm: $\varphi_R(\bar a)$ is a substitution.

Define $T$ by the rules: for each $R$, each clause $C$ of $\varphi_R$ with positive
literal $x_j$ and negative literals $\neg x_i$ $(i\in N_C)$,
$$T(y)\leftarrow R(z_1,\dots,z_r)\wedge y=z_j\wedge\textstyle\bigwedge_{i\in N_C}T(z_i).$$
These are monadic Datalog rules; finitely many, since $\Gamma$ is fixed. Add, for each
clause $C$ with no positive literal, the goal rule
$\mathrm{Goal}\leftarrow R(z_1,\dots,z_r)\wedge\bigwedge_{i\in N_C}T(z_i)$.

The least fixed point $T$ is the set of variables true in every model of $\Phi_A$:
by induction on stages, each variable put in $T$ is forced; and the assignment
$\chi_T$ satisfies every clause with a positive literal, because $T$ is closed under
the rules. So $\chi_T$ is a model iff no all-negative clause has all its variables in
$T$, iff Goal fails. If Goal holds, a negative clause is violated by every model,
because its variables are forced. Hence $A$ is unsatisfiable iff Goal holds; this is
(a). LFP is closed under negation, which gives (b). If $A$ is satisfiable, $\chi_T$ is
a model and lies below every model, which gives (c). $\square$

The same proof works for Horn CNF in the clause presentation:
$T(y)\leftarrow\exists c\,(P(c,y)\wedge\forall x\,(N(c,x)\to T(x)))$, positive in $T$;
this is LFP, not Datalog.

### 2.3 Bijunctive (2-SAT)

**Proposition B (derived; one step from the literature not read).** Let every
relation of $\Gamma$ be given by a 2-CNF. Then the complement of
$\mathrm{CSP}(B_\Gamma)$ is defined in Datalog, and $\mathrm{CSP}(B_\Gamma)$ in LFP
without counting.

*Proof.* Fix 2-CNFs $\varphi_R$. As in H, $\Phi_A$ is a 2-CNF over $A$. Its
implication graph has the literals $(y,b)$, $y\in A$, $b\in\{0,1\}$ as vertices.
Represent it by four binary relations $E_{bc}(y,z)$, "edge from $(y,b)$ to $(z,c)$",
each a finite disjunction of atoms $R(\bar z)$ with positions fixed: a clause
$\ell\vee\ell'$ gives edges $\neg\ell\to\ell'$ and $\neg\ell'\to\ell$; a unit clause
$\ell$ gives the edge $\neg\ell\to\ell$. Paths $P_{bc}$ are a simultaneous Datalog
fixed point. Goal: $\exists y\,(P_{01}(y,y)\wedge P_{10}(y,y))$, or an atom of an
empty relation. By the theorem of Aspvall, Plass and Tarjan (1979, **not read**), a
2-CNF is unsatisfiable iff some variable $y$ has paths $(y,0)\rightsquigarrow(y,1)$
and $(y,1)\rightsquigarrow(y,0)$. $\square$

The selector question for this row is in 2.7.

### 2.4 Affine

**Theorem (ABD Theorem 10, p. 1672; sourced, statement and proof read).** For every
non-trivial finite Abelian group $G$, $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$. Hence it is not definable in FPC (Section 1.4).

Hypotheses and presentation: the template $E_{G,3}$ of Definition 6 (equations with
coefficients 1, at most 3 variables, right-hand side in $G$); instances as in 1.2.
The proof: for a connected 3-regular graph $H$ of treewidth $>k$ and a vertex $u$,
systems $E_a^{H,u}$ are built from ternary vertex equations (1), (2) and binary edge
equations (3) (p. 1670). They are solvable iff $a=0$ (Lemma 7, p. 1670), and
$E_0^{H,u}\equiv_{C^k}E_a^{H,u}$ (Lemma 9, p. 1671), by a Duplicator strategy driven
by the robber's strategy in the cops-and-robber game. These are CFI-type systems over
$H$.

Fields: every finite field, through its additive group. The result is for this
presentation; any presentation that receives $E_{G,3}$-instances by a reduction of
Section 1.5 inherits it.

*Remark on Feasible$_2$ (derived; corrected after audit D5).* ABD p. 1675 claims a
quantifier-free reduction from $\mathrm{CSP}(E_{\mathbb{Z}_2,3})$ to Feasible$_2$ and
concludes that Feasible$_2$ is not definable in $C^\omega_{\infty\omega}$. As printed,
the reduction has at least four gaps (list completed after the second audit, E4a).
Two more, besides (i) and (ii) below: the printed case split "if $R_0$ and $R_1$ are
not disjoint, $C$ is just a fixed unsatisfiable instance of Feasible$_2$" (p. 1675,
read) is not quantifier-free; and the disjoint union of rows (triples) and columns
(points) inside one interpretation is not specified.
(i) It reads an instance as a structure "with two ternary relations $R_0$ and $R_1$"
only. Definition 6 also has unary and binary relations, and the instances
$E^{H,u}_a$ of Lemmas 7 and 9 contain the binary edge equations (3). These are not
encoded, so the image of $E^{H,u}_a$ is not equivalent to it.
(ii) The matrix entry for row $(a,b,c)$ and column $d$ is 1 when $d\in\{a,b,c\}$. For
a tuple with repeated entries, such as $(x,x,z)$, this gives $x+z$ in place of $z$.
The instances $E^{H,u}_a$ have no repeated entries, so (ii) does not affect them.
A repair (derived, not written out in full): add rows for the tuples of the binary
(and unary) relations, with right-hand side read from the relation symbol, and set the
entry to $(d=a)\oplus(d=b)\oplus(d=c)$. Rows of different arities must be told apart
in the interpretation, for example by parameters, which Definition 1 allows. The
conclusion for Feasible$_2$ should be read as "true after this repair". No cell of the
Boolean table uses Feasible$_2$.

**Lemma M (derived, complete proof; computed for $4\le n\le 8$).** Let
$f\colon\{0,1\}^n\to\{0,1\}$ with $n\ge4$. If every minor $f_{ij}$ obtained by
identifying $x_j$ with $x_i$ is affine (degree at most 1 over $\mathbb{Z}_2$), then
$f$ is affine. For $n=3$ this fails: majority.

*Proof.* Write $f=\sum_M c_Mx^M$ in algebraic normal form, $M\subseteq V=\{1..n\}$.
Identification sends $x^M$ to $x^{M[j\to i]}$, where $M[j\to i]=(M\setminus\{j\})\cup\{i\}$
if $j\in M$ and $M$ otherwise. So the coefficient of $S$ in $f_{ij}$ is the sum of
$c_M$ over $M[j\to i]=S$. If $i\notin S$ the only such $M$ is $S$. If $i\in S$,
$j\notin S$, they are $S$, $S\cup\{j\}$ and $(S\setminus\{i\})\cup\{j\}$. Suppose
$d=\deg f\ge2$ and let $M$ have degree $d$ with $c_M=1$.
(i) If two indices $i,j$ lie outside $M$, then $M$ survives in $f_{ij}$ with
coefficient 1, so $f_{ij}$ has degree $\ge2$. Hence $d\ge n-1$.
(ii) If $d=n$: for $S=V\setminus\{j\}$ in $f_{ij}$ the coefficient is
$c_{V\setminus j}+c_{V\setminus i}+1$, of degree $n-1\ge2$, so it is 0. For three
indices $i,j,k$ this gives three equations $c_{V\setminus i}+c_{V\setminus j}=1$ and
so on, whose sum reads $0=1$.
(iii) If $d=n-1$: for $S=V\setminus\{i,j\}$ (degree $n-2\ge2$, uses $n\ge4$) the only
preimage is $S$, so $c_{V\setminus\{i,j\}}=0$ for all pairs. For $S=V\setminus\{j,k\}$
with $k\ne i,j$ the coefficient is $c_{V\setminus\{j,k\}}+c_{V\setminus\{i,k\}}+c_{V\setminus k}=c_{V\setminus k}$,
which must be 0. Every $k$ has such $i,j$. So no monomial of degree $n-1$ remains,
against $d=n-1$. $\square$

Computation: `checks/S-02_affine_minors_check.py`, log
`checks/S-02_affine_minors_check.log`; confirmed independently by the first audit
(`checks/audit_S-02_check.log`, part 1).

**Lemma P (derived, complete proof).** An idempotent clone $C$ on $\{0,1\}$ that
contains a non-affine operation contains $\wedge$, $\vee$ or majority.

*Proof.* Take $f\in C$ non-affine of least arity $n$. Its identification minors lie in
$C$ and have arity $n-1$, so they are affine; by Lemma M, $n\le3$. All members of $C$
are idempotent. $n=1$ is impossible (the identity is affine). If $n=2$: $f(0,1)\ne f(1,0)$
would make $f$ a projection, so $f(0,1)=f(1,0)$ and $f$ is $\wedge$ or $\vee$. If
$n=3$: the minors are idempotent binary affine operations, that is projections. This
is the situation of Chen's case $m=3$ (proof of Theorem 5.1, pp. 17 to 18, read): $f$
is majority, minority, a projection, or generates majority. Minority and projections
are affine. $\square$

**Proposition A (derived).** Let $\Gamma$ be a finite Boolean language that is not
0-valid, not 1-valid, and has none of $\wedge$, $\vee$, majority as a polymorphism.
Then $\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$, and
$\mathrm{CSP}(B_\Gamma)$ is not definable in $C^\omega_{\infty\omega}$. In particular
this holds for every affine language in no other class.

*Proof.* $B_\Gamma$ is a core with two points: its endomorphisms are unary
polymorphisms, and neither constant is one, so they are bijections. Let $D$ be the
singleton expansion; $\mathrm{Pol}(D)$ is the idempotent part of $\mathrm{Pol}(\Gamma)$
(ABD p. 1679), an idempotent clone. It does not contain $\wedge$, $\vee$ or majority,
which are idempotent and not polymorphisms of $\Gamma$. By Lemma P every member is
affine and idempotent: $c+\sum_{i\in S}x_i$ with $c=0$ and $|S|$ odd. Such odd sums
preserve every $R^j_a$ of $E_{\mathbb{Z}_2,3}$: summing the coordinates of
$f(\bar a_1,\dots,\bar a_m)$ gives $\sum_{i\in S}a=|S|\,a=a$ (the computation of ABD
Lemma 21, p. 1682). So $\mathrm{Pol}(D)\subseteq\mathrm{Pol}(E_{\mathbb{Z}_2,3})$.
Conclude by steps 4 and 5 of Proposition N below. $\square$

Proposition A contains Proposition N. Together with Propositions T, H and B it gives
the Boolean dichotomy for symmetric definability: **$\mathrm{CSP}(B_\Gamma)$ is
definable in LFP if $\Gamma$ is 0-valid, 1-valid, Horn, dual Horn or bijunctive;
otherwise it is not definable in $C^\omega_{\infty\omega}$** (derived).

*Which inputs are unverified (corrected after audit D7).* It depends on the reading.
(a) **Polymorphism reading** (the six classes as polymorphisms, as in this note): the
negative side (Propositions A, N) uses only sourced statements and proofs given here.
The positive side uses Aspvall, Plass, Tarjan (bijunctive case) and the dictionary in
the direction "$\wedge$ (or $\vee$, majority) is a polymorphism, hence every relation
is Horn (dual Horn, 2-CNF) definable", since Propositions H and B take CNFs as input.
(b) **Relational reading** (the labels of E5, "affine and in no other class", "all
others"): the negative side also needs the dictionary, in the contrapositive form "not
Horn implies $\wedge$ is not a polymorphism", and likewise for $\vee$, majority and the
constants. That direction is the same unread one.

**Affine in CPT: open, as far as the sources read show.** DRR 2008 (p. 49) leaves
open whether CPT(Card) defines the parity of unordered CFI graphs, and whether any
polynomial-time query is undefinable in CPT(Card). Pago 2023 (Section 1, pp. 1 to 3)
says that little is known about lower bounds for CPT, that the one known
non-definability result concerns a functional problem (the dual of a vector space),
and that CPT-definability of the CFI query on unordered instances is open. Bodirsky and
Moorhead 2025 (arXiv 2505.11395v1, Section 1, p. 3) state that it is open whether
Maltsev CSPs can be expressed in rank logic or in CPT; affine Boolean languages have
the Maltsev polymorphism minority, but the statement is about the whole class. None of
these sources names $\mathrm{CSP}(E_{\mathbb{Z}_2,3})$ itself. Known positive results
cover ordered and pre-ordered CFI instances and base graphs of linear degree (DRR 2008;
others as reported by Pago 2023, not read here). Literature after May 2025 was not
checked.

### 2.5 The NP-complete languages

**Proposition N (derived from sourced statements).** Let $\Gamma$ be a finite Boolean
language with none of the six Schaefer polymorphisms. Then
$\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$, and
$\mathrm{CSP}(B_\Gamma)$ is not definable in $C^\omega_{\infty\omega}$, hence not in
FPC. No assumption on P and NP is used.

*Proof.*
1. Chen Theorem 5.1 (p. 17, proof read, pp. 17 to 18): a clone on $\{0,1\}$ either
   contains only essentially unary operations, or contains one of $\wedge$, $\vee$,
   majority, minority. Applied to $\mathrm{Pol}(\Gamma)$, which contains none of the
   four, every polymorphism is essentially unary. Since neither constant is a
   polymorphism, every polymorphism is $x\mapsto x_i$ or $x\mapsto\neg x_i$ (as in
   Chen's proof of Theorem 3.20, p. 18).
2. The endomorphisms of $B_\Gamma$ are its unary polymorphisms: the identity, and
   perhaps $\neg$. Both are bijective. So $B_\Gamma$ is a core with two points.
3. Let $D$ be the singleton expansion of $B_\Gamma$ (add $\{0\}$ and $\{1\}$).
   $\mathrm{Pol}(D)$ is the set of idempotent polymorphisms of $B_\Gamma$ (ABD p. 1679).
   By step 1 these are the projections. Projections preserve every relation, so
   $\mathrm{Pol}(D)\subseteq\mathrm{Pol}(E_{\mathbb{Z}_2,3})$.
4. ABD Theorem 14 (p. 1677, proof read): if $\mathrm{Pol}(A)\subseteq\mathrm{Pol}(B)$
   then $\mathrm{CSP}(B)\le_{datalog}\mathrm{CSP}(A)$. So
   $\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(D)$.
   ABD Lemma 19 (p. 1679, statement read; proof read in part): if $B$ is a core with at
   least two points, $\mathrm{CSP}(D)\le_{ep}\mathrm{CSP}(B)$. By transitivity
   (p. 1668), $\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$.
5. Downward preservation (p. 1668) and ABD Theorem 10 with $G=\mathbb{Z}_2$. $\square$

*Coverage.* By Chen Theorem 3.20, the languages of Proposition N are exactly those
outside the six classes in the polymorphism form; in the relational form, under the
dictionary of 1.1 (see 2.4, D7 paragraph). So N covers every Boolean language for
which E5 says "NP-complete". Read this way, E5's "FPC no, unconditionally" is
correct, and strengthens to $C^\omega_{\infty\omega}$. 0-valid and 1-valid languages
are not covered and must not be: they are trivial (2.1).

*The same, by the general theorems.* ABD Theorem 22 (p. 1682, proof read): if $B$
is a core whose algebra generates a variety that admits type 1 or type 2, then
$\mathrm{CSP}(E_{G,r})\le_{datalog}\mathrm{CSP}(B)$ for some non-trivial finite
Abelian group $G$ and every $r$. Corollary 23: if $\mathrm{CSP}(B)$ is definable in
$C^\omega_{\infty\omega}$, the variety omits types 1 and 2. (Core hypothesis: see 2.1.)
For the Boolean languages of N the algebra has only essentially unary term operations,
which gives type 1; this step uses tame congruence theory and was not checked. The
route through steps 1 to 5 avoids it.

*Bounded width (rewritten after the second audit, E3; no cell of the table depends
on it).* Barto and Kozik 2014 is now held and was read in sections (pp. 3:6 to 3:7 and
3:10 by me; pp. 3:1 to 3:8 in full and parts of 3:9 to 3:18 by the second audit).
- Definition 3.1 (p. 3:6): $D$ has bounded width if $(k,l)$-consistency checking
  decides $\mathrm{CSP}(D)$ for some $k,l$.
- Conjecture 4.3 (p. 3:7), attributed to Larose and Zádori 2007: **for a core $D$,
  $\mathrm{CSP}(D)$ has bounded width iff $D$ generates a variety omitting types 1
  and 2.** The paper credits to Larose and Zádori the direction "type 1 or 2 in the
  variety implies not bounded width" (p. 3:7). It proves the other direction: Section 5
  (pp. 3:7 to 3:8) reduces it to binary instances, and p. 3:10 says "In order to
  confirm Conjecture 4.3, it remains to prove the following theorem", Theorem 6.6.
- Status: **sourced** in this form (cores, omitting types 1 and 2), Barto and Kozik
  2014, Conjecture 4.3 (p. 3:7) confirmed through Theorem 6.6 (p. 3:10), read depth
  sections. The proof of Theorem 6.6 (Sections 6 to 8) was not checked. The direction
  credited to Larose and Zádori 2007 was not read in their paper.
- The wording "bounded width iff no pp-construction of 3-LIN($p$) for any prime $p$"
  is **not** in Barto and Kozik; the paper does not mention pp-constructions. It is the
  restatement of the survey of Barto, Krokhin and Willard 2017, Theorem 67 (p. 31),
  which credits Barto and Kozik and an unpublished manuscript of Bulatov. That form is
  a survey statement only.

*Combined equivalence for a finite core $B$ (derived; was conjectured).* The
following are equivalent: (a) $\mathrm{CSP}(B)$ is definable in
$C^\omega_{\infty\omega}$; (b) $\mathrm{var}(\mathbf B)$ omits types 1 and 2;
(c) $B$ has bounded width; (d) the complement of $\mathrm{CSP}(B)$ is definable in
Datalog. (a)$\Rightarrow$(b) is ABD Corollary 23, valid for cores (2.1).
(b)$\Rightarrow$(c) is Barto and Kozik as above. (c)$\Rightarrow$(d) is stated without
proof by Barto and Kozik (pp. 3:2 and 3:5, citing Feder and Vardi 1998) and by the
survey (p. 31); the proof was not read. (d)$\Rightarrow$(a): Datalog is in LFP, LFP is
closed under negation, and every LFP formula is equivalent to one of
$C^\omega_{\infty\omega}$ (ABD p. 1668). Neither the pp-construction form nor Larose
and Zádori is needed. The core hypothesis is needed for (b): $B$ of 2.1 has (a), (c)
and (d) and not (b) (conditional on fact 3). The Boolean table does not use the
combination: its positive cells come from Propositions T, H, B and its negative cells
from Propositions A and N.

### 2.6 The CPT column

- Rows 0-valid, 1-valid, Horn, dual Horn, bijunctive: **yes**. LFP $\subseteq$ CPT,
  without counting (DRR Theorem 22, p. 43), and Propositions T, H, B.
- Affine: **open as far as the sources read show** (2.4).
- NP-complete: CPT(Card) programs run in polynomial time (DRR Section 4.4, p. 37). So
  **if $\mathrm{P}\ne\mathrm{NP}$, no CPT(Card) program decides any NP-complete
  $\mathrm{CSP}(B_\Gamma)$** (sourced pieces: DRR 4.4 and Chen Theorem 3.20).
- Without that assumption: **no source found after a search under:**
  "choiceless polynomial time lower bound NP-complete problem not definable
  unconditional"; "choiceless polynomial time 3-colourability OR satisfiability not
  expressible CPT"; "\"choiceless polynomial time\" \"constraint satisfaction\" linear
  equations Z2 definability" (web search, 7 Dec 2026; not a systematic literature
  search). The nearest hits: Pago 2024 (arXiv 2401.07147), which says that whether CPT
  captures polynomial time has been open for over 20 years (search snippet only, not
  read); Rossman's result on CPT(Card), for a function problem on vector spaces (as
  reported by Pago 2023); Blass, Gurevich, Shelah 1999, on perfect matching for CPT
  without counting (not read). One hit, Schewe, arXiv 2005.04598, makes claims about a
  different logic ("insignificant choice polynomial time"), including a claim that
  SAT is not decided in it; not read, not assessed.
- *Transfer (derived, and conditional on a closure step that has no source).* By
  Proposition N, $\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$
  for every NP-complete $\Gamma$. Step 4 alone gives
  $\mathrm{CSP}(B_{\Gamma'})\le_{datalog}\mathrm{CSP}(B_\Gamma)$ for every Boolean
  $\Gamma'$, since $\mathrm{Pol}(D)$ is the projections. **If** CPT(Card) is closed
  under Datalog-reductions, then a proof that CPT(Card) does not decide
  $\mathrm{CSP}(E_{\mathbb{Z}_2,3})$ gives the same for every NP-complete Boolean
  language. The closure step is plausible (Datalog is in LFP, LFP is in CPT by DRR
  Theorem 22, and a program can range over all proper parameter tuples), but running a
  CPT(Card) program on an interpreted structure whose universe consists of tuples was
  not read in any source.

### 2.7 Selectors (corrected after audit D2)

The first run proved "no isomorphism-invariant selector" only for $\Gamma=\{\ne\}$,
and by the same instance for every $\Gamma$ that contains $\ne$. It claimed the whole
bijunctive and affine rows without argument. The second run gave an argument for the
whole rows: Lemma Q and Proposition S below, written in that run and confirmed step by
step by the second audit (status: the chair's ruling). Lemma Q is a consequence of
Post's classification of Boolean clones (cited by Chen, p. 17). No novelty search was
made for Lemma Q or Proposition S, and none is claimed (wording corrected after the
second audit, E6).

**Lemma Q (derived, complete proof; case analysis computed for arity $\le4$).** Let
$C$ be a clone on $\{0,1\}$ that contains neither constant operation, nor $\wedge$,
nor $\vee$. Then every $f\in C$ is self-dual: $f(\neg\bar x)=\neg f(\bar x)$.

*Proof.* Let $f\in C$ be $n$-ary and $\bar a$ a tuple with $f(\neg\bar a)=f(\bar a)=:c$.
If $\bar a$ is constant, then $f(0,\dots,0)=f(1,\dots,1)$, so the unary operation
$f(x,\dots,x)\in C$ is constant: excluded. Otherwise let $g(x,y)=f(\bar t)$ with
$t_i=x$ if $a_i=1$ and $t_i=y$ if $a_i=0$. Then $g\in C$, $g(1,0)=f(\bar a)=c$,
$g(0,1)=f(\neg\bar a)=c$, $g(0,0)=f(\bar0)$, $g(1,1)=f(\bar1)$. If
$f(\bar0)=f(\bar1)$, a constant lies in $C$: excluded. If $f(\bar0)=0$, $f(\bar1)=1$,
then $g$ is $\wedge$ ($c=0$) or $\vee$ ($c=1$): excluded. If $f(\bar0)=1$,
$f(\bar1)=0$, then $g$ is NOR ($c=0$) or NAND ($c=1$); then $\neg x=g(x,x)\in C$ and
$\neg g$ is $\vee$ or $\wedge$: excluded. $\square$

**Proposition S (derived; checked on all 46 single relations of arity $\le3$ that meet
the hypothesis).** Let $\Gamma$ be a finite Boolean language with none of constant 0,
constant 1, $\wedge$, $\vee$ as a polymorphism. Then there is a satisfiable instance
$A$ and an automorphism $\sigma$ of $A$ that fixes no solution. Hence
$\mathrm{CSP}(B_\Gamma)$ has no isomorphism-invariant selector: none defined by a
formula of any logic, none computed by a CPT program, at any cost.

*Proof.* By Lemma Q every polymorphism of $\Gamma$ is self-dual, so it preserves
${\ne}=\{(0,1),(1,0)\}$: columns $(a_i,\neg a_i)$ go to $(f(\bar a),\neg f(\bar a))$.
By Chen Theorem 3.13 (p. 9: $\langle\Gamma\rangle=\mathrm{Inv}(\mathrm{Pol}(\Gamma))$)
with Definition 3.7 (p. 8), $\ne$ has a pp-definition $\exists\bar z\,C(x,y,\bar z)$,
with $C$ a conjunction of $\Gamma$-constraints and equalities. Eliminate the
equalities by substitution; $x$ and $y$ are never identified, since the defined
relation contains no pair $(u,u)$. This leaves $\exists\bar z\,\psi(x,y,\bar z)$ with
$\psi$ a conjunction of $\Gamma$-atoms. Let $A$ have the variables $x,y,\bar z,\bar z'$
and the atoms of $\psi(x,y,\bar z)$ and of $\psi(y,x,\bar z')$. The map $\sigma$ that
swaps $x\leftrightarrow y$ and $z_i\leftrightarrow z_i'$ sends the first set of atoms
onto the second and back, so it is an automorphism. $A$ is satisfiable: choose
witnesses for $(x,y)=(0,1)$ in the first copy and for $(y,x)=(1,0)$ in the second.
Every solution $s$ has $s(x)\ne s(y)$, while a $\sigma$-invariant one has
$s(x)=s(\sigma x)=s(y)$. An isomorphism-invariant selector must output a
$\sigma$-invariant set. $\square$

Scope: the hypothesis holds for every language of the rows bijunctive, affine and
NP-complete of the table in Section 0, in the polymorphism reading and under the
convention of Section 0 (the first row that applies governs). A bijunctive or affine
language that is also 0-valid, 1-valid, Horn or dual Horn does not meet it and has a
definable selector: $\{x\le y\}$ and $\{x=y\}$ (bijunctive, 0-valid), $x+y+z=0$
(affine, 0-valid). The hypothesis fails exactly for the rows that have a definable
selector (0-valid, 1-valid, Horn, dual Horn). So, if Lemma Q and Proposition S stand,
the selector column is a dichotomy, **in the polymorphism reading: a definable
selector exists iff $\Gamma$ is 0-valid, 1-valid, Horn or dual Horn** (that is, has
constant 0, constant 1, $\wedge$ or $\vee$ as a polymorphism). The negative side is
Proposition S. The positive side for Horn and dual Horn also needs the unread
dictionary direction "$\wedge$ (or $\vee$) is a polymorphism, hence every relation is
given by a Horn (dual Horn) CNF", since Proposition H takes Horn CNFs as input (1.1;
computed for arity $\le3$ by the second audit, part D; qualifier added after the second
audit, E4b). If Lemma Q and Proposition S fall, the cells for rows 3 and 4 revert to
"proved for $\Gamma$ that pp-defines $\ne$ without equalities; open for the rest of the
row".

Computation: `checks/S-02_selector_check.py`, log `checks/S-02_selector_check.log`.
Part 1 checks the case analysis of Lemma Q for every non-self-dual operation of arity at
most 4 and every witness. Part 2 checks Proposition S on the 46 single relations of
arity at most 3 that meet the hypothesis: each has a pp-definition of $\ne$ with at most
two atoms, and the symmetrised instance is satisfiable with no invariant solution. This
is evidence, not a proof.

## 3. Corrections to E5, cell by cell

Support marks: **source** = a statement read in the full text (named); **proof** = a
proof in this note (named; derived, not audited); **not supported**.

| E5 cell | Corrected wording | Support |
| --- | --- | --- |
| (missing row) 0-valid, 1-valid | P (trivial); first-order definable; CPT yes; constant solution definable. "All others" must exclude these rows | Proof: Proposition T. Source: Chen Theorem 3.20 (p. 12) names the constants among the six |
| Horn, dual Horn, 2-SAT: polynomial time "yes" | yes | Source: Chen Theorem 3.20 (p. 12), statement; the tractability half of its proof (Chen Section 4) not read |
| Horn, dual Horn, 2-SAT: FPC "yes, by fixed points" | yes; LFP without counting suffices; the complement is in Datalog, monadic for Horn | Proof: Propositions H and B, for languages given by Horn CNFs or 2-CNFs. B uses Aspvall, Plass, Tarjan (not read). For the polymorphism form also the unread dictionary direction |
| Horn, dual Horn, 2-SAT: CPT "yes" | yes, even CPT without counting | Source: DRR Theorem 22 (p. 43); proof: Propositions H, B |
| (split off) a definable solution | Horn, dual Horn: least or greatest solution, in LFP. Bijunctive **and in no class above** (not 0-valid, 1-valid, Horn or dual Horn): no isomorphism-invariant selector. Without the qualifier the cell is false: $\{x\le y\}$ and $\{x=y\}$ are bijunctive and 0-valid and have a first-order selector (second audit, E1) | Proof: Proposition H(c); Proposition S with Lemma Q (written in the second run; every step confirmed by the second audit). For $\Gamma\ni{\ne}$: the instance of 2.7, audited in the first run |
| affine: polynomial time "yes" | yes | Source: Chen Theorem 3.20 (p. 12) |
| affine: FPC "no" | **Not supported as worded**: affine languages that are also 0-valid ($x+y+z=0$), 1-valid ($x+y+z=1$) or bijunctive ($\{x=y,\ x\ne y\}$) are definable. Corrected: affine and in no other class: not definable in $C^\omega_{\infty\omega}$, hence not in FPC | Source: ABD Theorem 10 (p. 1672), for $E_{G,3}$, every non-trivial finite Abelian $G$. Proof: Proposition A with Lemmas M, P, for every such $\Gamma$ (polymorphism reading; the relational reading also needs the unread dictionary direction, 2.4) |
| affine: CPT "open" | open as far as the sources read show | Source: DRR Section 9 (p. 49); Pago 2023 Section 1 (pp. 1 to 3); Bodirsky, Moorhead 2025 Section 1 (p. 3), for Maltsev CSPs as a class. These record that the question is open; they do not prove that it is. Literature after May 2025 not checked |
| affine: a definable solution (cell missing in E5) | affine **and in no class above** (in no other of the six classes): no isomorphism-invariant selector. Without the qualifier the cell is false: $x+y+z=0$ is affine and 0-valid and has a first-order selector (second audit, E1) | Proof: Proposition S with Lemma Q (every step confirmed by the second audit) |
| all others: "NP-complete" | yes, for languages outside all six classes (0-valid and 1-valid excluded) | Source: Chen Theorem 3.20 (p. 12) with its hardness proof (pp. 17 to 18) |
| all others: FPC "no, unconditionally" | supported; holds for $C^\omega_{\infty\omega}$ too | Proof: Proposition N, from ABD Theorems 10, 14, Lemma 19 and Chen Theorem 5.1 (all read). The general ABD Theorem 22 / Corollary 23 need a core hypothesis (2.1) |
| all others: CPT "unknown" | "No if $\mathrm{P}\ne\mathrm{NP}$." Without that assumption: no source found after a search under the terms of 2.6. A CPT(Card) lower bound for $E_{\mathbb{Z}_2,3}$ would transfer **if** CPT(Card) is closed under Datalog-reductions | "No if P≠NP": source, DRR Section 4.4 (p. 37) with Chen Theorem 3.20. Search: 2.6. Transfer: proof (Proposition N, step 4), conditional on a closure step with no source |
| E5 status line | ABD 2009 read in the journal text, sections used. Barto and Kozik 2014 read in sections (third run, and the second audit); not needed for the Boolean table | Section 5 |

## 4. Deciders against solvers

Every statement of the table except the last column is about the decision problem.

- A definable selector yields a definable decision in the same logic: "the selected
  set is a solution" is first-order in the selector, since $\Gamma$ is fixed
  (derived). So the negative cells (affine, NP-complete) rule out definable selectors
  as well, independently of Proposition S.
- Positive cells: 0-valid and 1-valid have a first-order selector. Horn and dual Horn
  have an LFP selector, the least or greatest solution. Bijunctive languages **in no
  class above** (not 0-valid, 1-valid, Horn or dual Horn) have a definable decision
  but no isomorphism-invariant selector (Proposition S; for $\Gamma\ni{\ne}$ by the
  instance $x\ne y$). The qualifier is needed: $\{x\le y\}$ and $\{x=y\}$ are
  bijunctive and 0-valid and have a first-order selector (second audit, E1). This is
  E6, and by test 4 it bounds nothing.
- What a symmetric solver can still define for 2-SAT (derived, not verified): the set
  of literals forced in every solution, as $\{\ell:\neg\ell\rightsquigarrow\ell\}$ on
  satisfiable instances. It relies on the same Aspvall, Plass, Tarjan step.
- For affine systems with at most one solution, see E2 (Proposition U, derived there,
  not audited). Nothing in this note changes its status.

## 5. Sources and read depth

| Source | Identifier, check | Copy read | What was read |
| --- | --- | --- | --- |
| Atserias, Bulatov, Dawar, Affine systems of equations and counting infinitary logic, TCS 410 (2009) 1666 to 1683 | doi 10.1016/j.tcs.2008.12.049; Crossref title, first author, year match | `sources/pdf/atserias et al -- affine systems of equations and counting infinitary logic.pdf`, journal version (title page checked) | Sections: pp. 1666 to 1672 in full (Sections 1 to 3, Lemmas 7, 8, 9 with proofs, Theorem 10 with proof); p. 1675 (Feasible$_2$); Lemmas 11, 12 statements; Theorem 14 with proof (p. 1677); Theorem 18 with proof, Lemma 19 statement and first half of proof (pp. 1679 to 1680); Section 6: Lemmas 20, 21 with proofs, the term condition and the quotation of [18, Theorem 7.2], Theorem 22 with proof, Corollaries 23, 24 (pp. 1681 to 1682). Not read: most of Section 4, Lemma 13, Lemmas 15 to 17 |
| Atserias, Bulatov, Dawar, ICALP 2007 author copy, and Newton Institute preprint NI07002 (2007) | versions of the above | `sources/pdf/Atserias-Bulatov-Dawar-2007-affine-systems-ICALP-author-copy.pdf`; `sources/pdf/Atserias-Bulatov-Dawar-2007-affine-systems-Newton-preprint-NI07002.pdf` | Statements only: ICALP Theorem 15 and the first lines of its proof, ICALP Corollary 16; NI07002 Lemma 22 (p. 15), Theorem 26 (p. 18); NI07002 Corollary 27 with its proof (p. 19) (third run) |
| Chen, A rendezvous of logic, complexity, and algebra (Logic Column 17), 2006 | arXiv cs/0611018; title, first author, year match | `sources/pdf/Chen-2006-rendezvous-logic-complexity-algebra-arXiv-cs0611018.pdf` | Examples 1.2, 1.3 (p. 3); the majority remark and footnote 2 (p. 4, third run); Definition 3.7 (p. 8); Theorem 3.13 (p. 9) statement; Theorem 3.15 (p. 11) statement; Theorem 3.20 (p. 12); Section 5 in full: Theorem 5.1 with proof (pp. 17 to 18), Lemma 5.2 with proof, proof of Theorem 3.20 (p. 18). PDF page = printed page |
| Dawar, Richerby, Rossman, Choiceless polynomial time, counting and the CFI graphs, APAL 152 (2008) 31 to 50 | doi 10.1016/j.apal.2007.11.011; Crossref match | `sources/pdf/dawar et al -- choiceless ptime, counting etc..pdf`, journal version | Abstract; introduction pp. 31 to 32 in part; Section 4.4 (p. 37); Theorem 22 statement (p. 43); Corollary 41 and Section 9 (p. 49) |
| Pago, Lower bounds for CPT via symmetric XOR-circuits, 2023 | arXiv 2302.05426; title match | `sources/pdf/Pago2023-arXiv2302.05426v1.pdf` | Abstract and Section 1, pp. 1 to 3 (the "Results" part on p. 3 in part) |
| Bodirsky, Moorhead, Conservative Maltsev constraint satisfaction problems, 2025 | arXiv 2505.11395v1; title, authors, date match | `sources/pdf/Bodirsky-Moorhead-2025-conservative-Maltsev-CSPs-arXiv2505.11395v1.pdf` | Section 1, pp. 2 to 3 |
| Barto, Krokhin, Willard, Polymorphisms, and how to use them, Dagstuhl Follow-Ups 7 (2017) | doi 10.4230/DFU.Vol7.15301.1; landing page title, authors, year match | `sources/pdf/Barto-Krokhin-Willard-2017-polymorphisms-how-to-use-them-DFU-Vol7.pdf` | Theorem 47 (p. 20); Section 5.5, Definitions 64, 65, Theorems 66, 67 (pp. 30 to 31); reference [14] |
| Barto, Kozik, CSPs solvable by local consistency methods, J. ACM 61(1) (2014) | doi 10.1145/2556646; Crossref title, first author, year match (also resolved by the second audit) | `sources/pdf/Barto-Kozik-2014-CSPs-solvable-by-local-consistency-JACM61-published.pdf`, journal version (owner's copy, received after the second run) | Sections (third run, text extracted page by page): pp. 3:2 and 3:5 (the Datalog description, statements only), p. 3:6 (Definition 3.1), p. 3:7 (Section 4, Conjecture 4.3 and the attribution of one direction to Larose and Zádori; start of Section 5), p. 3:10 (the sentence before Theorem 6.6, Theorem 6.6, Theorem 7.1). Not read: the proofs, Sections 6 to 8. The second audit read pp. 3:1 to 3:8 in full |
| Dawar, Grädel, Holm, Kopczyński, Pakusa, Definability of linear equation systems over groups and rings, 2013 | arXiv 1204.3022; title, first author match | `sources/pdf/Dawar-Graedel-Holm-Kopczynski-Pakusa-2013-linear-equations-groups-rings-arXiv1204.3022.pdf` | Searched only, for CPT: no occurrence. Not used |
| Schaefer, The complexity of satisfiability problems, STOC 1978 | doi 10.1145/800133.804350; Crossref match | not opened | Used only through Chen Theorem 3.20 |

Search hits named in 2.6 and not read: Pago 2024 (arXiv 2401.07147, identifier and
title resolved); Schewe (arXiv 2005.04598, not resolved); Lichter and Pago 2024/2025
(arXiv 2407.09097, doi 10.4230/LIPIcs.ICALP.2025.166, resolved; not read).
Cited and not read: Aspvall, Plass, Tarjan 1979; Larose, Zádori 2007; Hobby, McKenzie
1988; Blass, Gurevich, Shelah 1999 (arXiv math/9705225, resolved); Feder, Vardi 1998;
Post's classification of Boolean clones (cited through Chen, p. 17).

## 6. Not verified

- **Hobby and McKenzie, Theorem 7.2**, quoted on ABD p. 1682: both counterexamples of
  2.1 depend on it (fact 3), through "admits type 1 or 2". The type of the module
  itself (type 2) is not needed.
- **Aspvall, Plass, Tarjan** criterion in Proposition B and in Section 4.
- **The dictionary** between the relational and the polymorphism forms, in the
  directions Chen does not prove. Which statements need it: 2.4, the D7 paragraph.
- **Type 1** in the tame-congruence route of 2.5 (not used by the main route).
- **Closure of CPT(Card) under Datalog-reductions** (2.6): the transfer is conditional
  on it.
- **Barto and Kozik 2014**: statements read (2.5); the proof of Theorem 6.6
  (Sections 6 to 8) not checked; the direction credited to Larose and Zádori 2007 not
  read in their paper. The equivalence of bounded width with a Datalog complement:
  stated by Barto and Kozik and by the survey, proof not read. No cell depends on it.
- **The repair of the Feasible$_2$ reduction** in 2.4: sketched, not written out; it
  addresses gaps (i) and (ii) only, not the two further gaps of the list.
- **Lemma Q and Proposition S** were written in the second run and confirmed by the
  second audit. The qualifier "and in no class above" of Sections 3 and 4 (third run)
  is not audited.
- **The dictionary for Horn and dual Horn** in the positive side of the selector
  dichotomy (2.7).
- **State of CPT after May 2025**, and any systematic search for unconditional CPT
  lower bounds for NP-complete CSPs: not done beyond the web search of 2.6.
- The remainder of ABD Lemma 19's proof (the existential positive interpretation) was
  not read.

## 7. Changes after the first audit

- **D1.** 2.1 now lists the four facts behind the counterexample and says that both
  counterexamples depend on fact 3 (ABD's quotation of Hobby and McKenzie,
  Theorem 7.2). The type-2 classification is replaced by the weaker "type 1 or 2",
  obtained from the term condition printed on ABD p. 1682. Section 6 is corrected.
- **D2.** Added 2.7: Lemma Q and Proposition S give the selector claim for every
  language with no constant, $\wedge$ or $\vee$ polymorphism, which covers the
  bijunctive, affine and NP-complete rows. They are marked not audited, and the
  fallback wording is stated.
- **D3.** 1.4: "never CSPs themselves", credited to ABD p. 1668, is removed. In its
  place is what ABD say on pp. 1666 to 1668.
- **D4.** Chen Theorem 3.20 is cited as p. 12, and Theorem 5.1 as pp. 17 to 18, after
  extracting page by page (PDF page = printed page).
- **D5.** 2.4: the Feasible$_2$ remark now names the unencoded binary (and unary)
  relations, which the instances of Lemmas 7 and 9 use, and gives a repair sketch.
- **D6.** Table, NP-complete CPT cell: "unconditionally open" is replaced by "no
  source found after a search under ...". Correction table: the transfer is marked
  conditional on the closure step.
- **D7.** 2.4: the inputs that remain unverified are now listed separately for the
  polymorphism reading and the relational reading.
- **D8.** 1.5 restores "for every structure with at least $p$ points". The Pago read
  depth is now Section 1, pp. 1 to 3.
- **Chair, Barto and Kozik.** The bounded-width paragraph (2.5) is marked not sourced.
  It names the survey and Theorem 67, marks the combined equivalence as conjectured,
  and says that no cell depends on it.
- **Chair, "unconditionally open".** Replaced as in D6, with the search terms (2.6).
- **Chair, CPT transfer.** Marked derived and conditional (2.6, Section 3).
- **Added.** Bodirsky and Moorhead 2025 for the affine CPT cell. The two 2007 versions
  of ABD's Theorem 22 (statements read). Section 3 rewritten as a table with support
  marks.

## 8. Changes after the second audit (7 Dec 2026, third run)

Audit: `ledger/2026-12-07-S-02-auditor-2.md` (pass, one moderate defect E1, minor
E2 to E6). No proof step is changed.

- **E1** (Section 3, cell "(split off) a definable solution" and cell "affine: a
  definable solution"; Section 4, second bullet; also Section 0 status paragraph and
  2.7 Scope): the qualifier "and in no class above" added, with the counterexamples
  $\{x\le y\}$, $\{x=y\}$, $x+y+z=0$.
- **E2** (2.1, "Other versions"): ICALP Corollary 16 and NI07002 Corollary 27 (p. 19)
  named; both lack the core hypothesis; the proof of Corollary 27 uses Lemma 22
  (p. 15), which needs a core. Section 5, ABD versions row.
- **E3** (2.5, bounded-width paragraph; Section 3 last row; Section 5 Barto and Kozik
  row; Section 6): Barto and Kozik 2014 read in sections. The core form with types is
  sourced (Conjecture 4.3, p. 3:7, confirmed through Theorem 6.6, p. 3:10). The
  pp-construction wording is credited to the survey (Theorem 67, p. 31). The combined
  equivalence for cores moves from conjectured to derived, with its links named.
- **E4** (a) 2.4, Feasible$_2$: the list of gaps completed (four, not two); Section 6
  says the repair covers (i) and (ii) only. (b) 2.7 Scope: the dichotomy is marked as
  the polymorphism reading, with the unread dictionary direction for Horn and dual
  Horn named; Section 6 bullet added.
- **E5** (1.1): Chen's Examples 1.2, 1.3 credited for $\wedge$ and conjunctions only;
  majority is stated on p. 4 with a verification in footnote 2. Remark: the audit says
  Chen "only asserts" this; footnote 2 (p. 4) gives a short verification. Section 5,
  Chen row.
- **E6** (2.7, Section 6, Section 7 item D2, Section 3 support cells): every use of
  the word that rule 6 forbids is removed or replaced by "written in the second run"
  or "added"; 2.7 now says that
  Lemma Q follows from Post's classification and that no novelty search was made.
- Header and Section 0 status paragraph updated to the state after the second audit.
