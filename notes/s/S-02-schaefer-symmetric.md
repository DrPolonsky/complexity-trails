# S-02. Schaefer's classes under symmetric solvers

Scout note, 7 Dec 2026. Status of the whole note: **derived**, built from sourced
pieces. Each statement carries its own status. Nothing here is audited.

Sources and read depths are in Section 5. Steps taken on trust are in Section 6.

## 0. The corrected table

$\Gamma$ is a finite set of relations on $\{0,1\}$. An instance is a finite structure
in the signature of $\Gamma$ (Section 1.2). A language can lie in several classes;
the first row that applies governs.

| $\Gamma$ | Complexity | FPC (and LFP) | $C^\omega_{\infty\omega}$ | CPT(Card) | Definable solution |
| --- | --- | --- | --- | --- | --- |
| 0-valid or 1-valid | trivial | yes, first-order | yes | yes | yes: the constant assignment |
| Horn, or dual Horn | P | yes, in LFP without counting; complement in monadic Datalog | yes | yes, even CPT without counting | yes: the least (greatest) solution, in LFP |
| bijunctive (2-SAT) | P | yes, in LFP without counting; complement in Datalog | yes | yes, even CPT without counting | no symmetric selector exists |
| affine, in no class above | P | no | no | open | no symmetric selector exists |
| in none of the six classes | NP-complete | no, unconditionally | no | no if $\mathrm{P}\ne\mathrm{NP}$; unconditionally open | no |

Status by cell: see Sections 2 and 3. The affine "no" is **sourced** for the
language $E_{\mathbb{Z}_2,3}$ and **derived** for every other language of that row
(Proposition A, with Lemma M computed for arities 4 to 8).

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

Polymorphism form (Chen 2006, Theorem 3.20, p. 11): $\mathrm{CSP}(\Gamma)$ is in P if
$\Gamma$ has one of the six polymorphisms: constant $0$, constant $1$, $\wedge$,
$\vee$, majority, minority $x\oplus y\oplus z$. Otherwise it is NP-complete. The
dictionary between the two forms (Horn iff preserved by $\wedge$, and so on) is
standard. Chen proves the easy directions (Examples 1.2, 1.3: $\wedge$ preserves
Horn clauses, majority preserves 2-clauses). The converse directions were **not read**
in this run. In this note the six classes mean the polymorphism form.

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
- ABD p. 1675, "Feasible$_2$": a system $Ax=b$ over $\mathbb{Z}_2$ as a two-sorted
  structure: rows, columns, the incidence relation of the 1-entries, and a unary
  relation for $b$.
- CNF with unbounded clauses (not used by ABD): universe = variables and clauses,
  binary relations $P(c,x)$ and $N(c,x)$ for positive and negative occurrences.

### 1.3 Definable, symmetric solver, selector

A class of instances is **definable** in a logic $L$ if it is the class of finite
models of one sentence of $L$. Every such sentence is invariant under isomorphism.
So is every CPT program (DRR 2008, p. 37: the set of active objects is closed under
all automorphisms of the input). A **symmetric solver** here means a decision
procedure of one of these kinds.

A **selector** for $\Gamma$ is a formula $\sigma(y)$ such that on every satisfiable
instance $A$ the set $\{y:A\models\sigma(y)\}$ is the set of variables set to 1 in
some solution.

### 1.4 The solver classes

- **LFP**: first-order logic with least fixed points. **Datalog**: existential
  positive formulas with recursion; it defines complements of CSPs, never CSPs
  themselves. ABD p. 1668.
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
  sets of rank at most 1, and uses counting only if the formula does (DRR 2008,
  Theorem 22, p. 43). So LFP $\subseteq$ CPT and FPC $\subseteq$ CPT(Card).
  CPT(Card) is not contained in $C^\omega_{\infty\omega}$: it decides the CFI query
  over ordered base graphs (DRR 2008, main result).

### 1.5 Reductions

ABD Definition 1, p. 1668. $\mathcal{C}\le_\Theta\mathcal{D}$ if a
$\Theta$-interpretation $I$ (dimension $k$, $p$ parameters) maps $A$ into
$\mathcal{D}$ for some, equivalently every, tuple of $p$ distinct parameters, exactly
when $A\in\mathcal{C}$. $\Theta$ is one of: positive quantifier-free ($\le_{pqf}$),
existential positive ($\le_{ep}$), Datalog ($\le_{datalog}$), of increasing power.
All three are transitive. Definability in $C^\omega_{\infty\omega}$ is preserved
downwards by all three (ABD p. 1668).

## 2. The cells

### 2.1 0-valid and 1-valid (no row in E5)

**Proposition T (derived).** Let $\Gamma$ be 0-valid. Then every instance is
satisfied by the all-zero assignment. $\mathrm{CSP}(B_\Gamma)$ is the class of all
structures, defined by the sentence $\top$. The selector $\sigma(y):=y\ne y$ defines
a solution. Dually for 1-valid.

If $\Gamma$ may contain the empty relation, "0-valid" should read "every non-empty
relation contains the zero tuple". Then $A$ is satisfiable iff $R^A=\emptyset$ for
every empty $R$, a first-order condition.

**Caveat on ABD Theorem 22 and Corollary 23 (derived, needs audit).** As printed
(p. 1682) they carry no core hypothesis. The proof of Theorem 22 begins: since
$\mathrm{CSP}(B)=\mathrm{CSP}(\mathrm{core}(B))$, assume $B$ is a core. But the
hypothesis concerns the algebra of $B$, and the algebra of the core can differ.
Example: $B=(\{0,1\};\{x+y+z=0\})$. Its polymorphisms are exactly the
$\mathbb{Z}_2$-linear maps (a polymorphism $f$ must satisfy $f(a+b)=f(a)+f(b)$).
So its algebra is term-equivalent to the module $\mathbb{Z}_2$, and its one prime
quotient has type 2 (tame congruence theory; not read). Yet $\mathrm{CSP}(B)$ is the
class of all structures. Corollary 23 then fails, and so does the conclusion of
Theorem 22: a reduction of $\mathrm{CSP}(E_{G,r})$ to the class of all structures
would make every system solvable, against ABD Lemma 7. The statements hold for cores,
which is how they are used below. Every Boolean language outside the 0-valid and
1-valid classes is a core (Section 2.5, step 2).

### 2.2 Horn and dual Horn

**Proposition H (derived, complete proof).** Let $\Gamma$ be Horn. Then:
(a) the complement of $\mathrm{CSP}(B_\Gamma)$ is defined by a monadic Datalog
program; (b) $\mathrm{CSP}(B_\Gamma)$ is defined in LFP without counting;
(c) on satisfiable instances, the least solution is defined by an LFP formula.
Dually for dual Horn, with the greatest solution.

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

**Proposition B (derived; one step from the literature not read).** Let $\Gamma$ be
bijunctive. Then the complement of $\mathrm{CSP}(B_\Gamma)$ is defined in Datalog,
and $\mathrm{CSP}(B_\Gamma)$ in LFP without counting. No formula of any logic, and no
CPT program, defines a selector for $\Gamma=\{\ne\}$.

*Proof.* Fix 2-CNFs $\varphi_R$. As in H, $\Phi_A$ is a 2-CNF over $A$. Its
implication graph has the literals $(y,b)$, $y\in A$, $b\in\{0,1\}$ as vertices.
Represent it by four binary relations $E_{bc}(y,z)$, "edge from $(y,b)$ to $(z,c)$",
each a finite disjunction of atoms $R(\bar z)$ with positions fixed: a clause
$\ell\vee\ell'$ gives edges $\neg\ell\to\ell'$ and $\neg\ell'\to\ell$; a unit clause
$\ell$ gives the edge $\neg\ell\to\ell$. Paths $P_{bc}$ are a simultaneous Datalog
fixed point. Goal: $\exists y\,(P_{01}(y,y)\wedge P_{10}(y,y))$, or an atom of an
empty relation. By the theorem of Aspvall, Plass and Tarjan (1979, **not read**), a
2-CNF is unsatisfiable iff some variable $y$ has paths $(y,0)\rightsquigarrow(y,1)$
and $(y,1)\rightsquigarrow(y,0)$.

Selector: let $A=(\{x,y\};R^A=\{(x,y),(y,x)\})$ with $R={\ne}$. Swapping $x,y$ is an
automorphism. An isomorphism-invariant selector must output a set fixed by it,
$\emptyset$ or $\{x,y\}$. Neither is a solution. $\square$

This is the argument of E6. It holds at any cost and in any isomorphism-invariant
model.

### 2.4 Affine

**Theorem (ABD Theorem 10, p. 1672; sourced, statement and proof read).** For every
non-trivial finite Abelian group $G$, $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$. Hence it is not definable in FPC (Section 1.4).

Hypotheses and presentation: the template $E_{G,3}$ of Definition 6 (equations with
coefficients 1, at most 3 variables, right-hand side in $G$); instances as in 1.2.
The proof: for a connected 3-regular graph $H$ of treewidth $>k$ and a vertex $u$,
systems $E_a^{H,u}$ (equations (1) to (3), p. 1670) are solvable iff $a=0$
(Lemma 7, p. 1670), and $E_0^{H,u}\equiv_{C^k}E_a^{H,u}$ (Lemma 9, p. 1671), by a
Duplicator strategy driven by the robber's strategy in the cops-and-robber game.
These are CFI-type systems over $H$.

Fields: every finite field, through its additive group. The result is for this
presentation; any presentation that interprets $E_{G,3}$-instances by a reduction of
Section 1.5 inherits it. ABD p. 1675 gives one: Feasible$_2$ (matrix presentation over
$\mathbb{Z}_2$) is not definable in $C^\omega_{\infty\omega}$.

*Remark (derived, minor).* The quantifier-free reduction to Feasible$_2$ on p. 1675
sets the matrix entry $(\text{row }(a,b,c),\text{column }d)$ to 1 when
$d\in\{a,b,c\}$. For a tuple with repeated entries, such as $(x,x,z)$, this gives
$x+z$ in place of $z$. The instances of Lemma 9 have no repeated entries, so the
conclusion stands. The entry $(d=a)\oplus(d=b)\oplus(d=c)$ is quantifier-free and
correct in general.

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
`checks/S-02_affine_minors_check.log`. Over $\mathbb{Z}_2$ the functions with all
minors affine form a subspace; its dimension is $n+1$, the dimension of the affine
functions, for $n=4,\dots,8$, and 5 for $n=3$. A brute-force count over all truth
tables, with the independent test $f(x)+f(y)+f(z)+f(x\oplus y\oplus z)=0$, agrees
for $n=3,4$.

**Lemma P (derived, complete proof).** An idempotent clone $C$ on $\{0,1\}$ that
contains a non-affine operation contains $\wedge$, $\vee$ or majority.

*Proof.* Take $f\in C$ non-affine of least arity $n$. Its identification minors lie in
$C$ and have arity $n-1$, so they are affine; by Lemma M, $n\le3$. All members of $C$
are idempotent. $n=1$ is impossible (the identity is affine). If $n=2$: $f(0,1)\ne f(1,0)$
would make $f$ a projection, so $f(0,1)=f(1,0)$ and $f$ is $\wedge$ or $\vee$. If
$n=3$: the minors are idempotent binary affine operations, that is projections. This
is the situation of Chen's case $m=3$ (proof of Theorem 5.1, p. 17, read): $f$ is
majority, minority, a projection, or generates majority. Minority and projections are
affine. $\square$

**Proposition A (derived).** Let $\Gamma$ be a finite Boolean language that is not
0-valid, not 1-valid, and has none of $\wedge$, $\vee$, majority as a polymorphism
(not Horn, not dual Horn, not bijunctive in the polymorphism form). Then
$\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$, and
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
otherwise it is not definable in $C^\omega_{\infty\omega}$** (derived). Unverified
inputs on the positive side only: Aspvall, Plass, Tarjan for the bijunctive case, and
the dictionary of 1.1 in the direction "$\wedge$ (or $\vee$, majority) is a
polymorphism, hence the relations are Horn (dual Horn, 2-CNF) definable".
$E_{\mathbb{Z}_2,3}$ lies in no other class: it contains $\{0\}$ and $\{1\}$, and
$x+y+z=0$ is not closed under $\wedge$, $\vee$ or majority
($011\wedge101=001$, $011\vee101=111$, $\mathrm{maj}(011,101,110)=111$).

**Affine in CPT: open, as far as the sources read show.** DRR 2008 (p. 49) leaves
open whether CPT(Card) defines the parity of unordered CFI graphs, and whether any
polynomial-time query is undefinable in CPT(Card). Pago 2023 (Section 1, pp. 1 to 2)
says that little is known about lower bounds for CPT, that the one known
non-definability result concerns a functional problem (the dual of a vector space),
and that CPT-definability of the CFI query on unordered instances is open. Neither
source names $\mathrm{CSP}(E_{\mathbb{Z}_2,3})$ itself. Known positive results cover
ordered and preordered CFI instances and base graphs of linear degree (as reported by
Pago 2023; the papers were not read here). Literature after Feb 2023 was not checked.

### 2.5 The NP-complete languages

**Proposition N (derived from sourced statements).** Let $\Gamma$ be a finite Boolean
language with none of the six Schaefer polymorphisms. Then
$\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$, and
$\mathrm{CSP}(B_\Gamma)$ is not definable in $C^\omega_{\infty\omega}$, hence not in
FPC. No assumption on P and NP is used.

*Proof.*
1. Chen Theorem 5.1 (pp. 16 to 17, proof read): a clone on $\{0,1\}$ either contains
   only essentially unary operations, or contains one of $\wedge$, $\vee$, majority,
   minority. Applied to $\mathrm{Pol}(\Gamma)$, which contains none of the four, every
   polymorphism is essentially unary. Since neither constant is a polymorphism, every
   polymorphism is $x\mapsto x_i$ or $x\mapsto\neg x_i$ (as in Chen's proof of
   Theorem 3.20, p. 18).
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
outside the six classes. So N covers every Boolean language for which E5 says
"NP-complete". Read this way, E5's "FPC no, unconditionally" is correct, and
strengthens to $C^\omega_{\infty\omega}$. 0-valid and 1-valid languages are not
covered and must not be: they are trivial (2.1).

*The same, by the general theorems.* ABD Theorem 22 (p. 1682, proof read): if $B$
is a core whose algebra generates a variety that admits type 1 or type 2, then
$\mathrm{CSP}(E_{G,r})\le_{datalog}\mathrm{CSP}(B)$ for some non-trivial finite
Abelian group $G$ and every $r$. Corollary 23: if $\mathrm{CSP}(B)$ is definable in
$C^\omega_{\infty\omega}$, the variety omits types 1 and 2. (Core hypothesis: see 2.1.)
For the Boolean languages of N the algebra has only essentially unary term operations,
which gives type 1; this step uses tame congruence theory and was not checked. The
route through steps 1 to 5 avoids it.

*Bounded width, and the connection.* Barto and Kozik 2014 prove: a constraint
language has bounded width iff it does not pp-construct the language of 3-LIN($p$)
for any prime $p$. This statement was read only as reported in Barto, Krokhin,
Willard 2017, Theorem 67 (p. 31), which cites it; the JACM paper was not opened. That
survey (p. 31) also records that bounded width is equivalent to definability of the
complement in Datalog. Together with ABD Corollary 23 and Larose and Zádori 2007
(cited by ABD, not read), this gives, for cores: $\mathrm{CSP}(B)$ is definable in
$C^\omega_{\infty\omega}$ iff it has bounded width iff its complement is in Datalog.
The equivalence of "omits types 1 and 2" with "no pp-construction of 3-LIN($p$)" was
not checked here. **The Boolean table does not need any of this**: its positive cells
are proved directly in 2.1 to 2.3, and its negative cells by Proposition N and
Proposition A.

### 2.6 The CPT column

- Rows 0-valid, 1-valid, Horn, dual Horn, bijunctive: **yes**. LFP $\subseteq$ CPT,
  without counting (DRR Theorem 22, p. 43), and Propositions T, H, B.
- Affine: **open** (2.4).
- NP-complete: CPT(Card) programs run in polynomial time (DRR Section 4.4). So **if
  $\mathrm{P}\ne\mathrm{NP}$, no CPT(Card) program decides any NP-complete
  $\mathrm{CSP}(B_\Gamma)$.** No unconditional result was found in the sources read;
  the search was not systematic (Section 6).
- *Transfer (derived; one step unverified).* By Proposition N,
  $\mathrm{CSP}(E_{\mathbb{Z}_2,3})\le_{datalog}\mathrm{CSP}(B_\Gamma)$ for every
  NP-complete $\Gamma$. More generally, step 4 alone gives
  $\mathrm{CSP}(B_{\Gamma'})\le_{datalog}\mathrm{CSP}(B_\Gamma)$ for every Boolean
  $\Gamma'$, since $\mathrm{Pol}(D)$ is the projections. If CPT(Card) is closed under
  Datalog-reductions (unverified: it needs closure of CPT under interpretations, which
  is standard but was not read), then a proof that CPT(Card) does not decide
  $\mathrm{CSP}(E_{\mathbb{Z}_2,3})$ gives the same for every NP-complete Boolean
  language. This is the sentence "a no in the affine row implies a no here" of the
  plan, made precise.

## 3. Corrections to E5

1. **Two rows are missing.** 0-valid and 1-valid languages are tractable, first-order
   definable (by $\top$), and have a definable solution. They are among Schaefer's six
   classes. Without them, "all others" in E5 is wrong: it would put the 0-valid and
   1-valid languages that lie in no other class into the NP-complete row.
2. **Row 1, "FPC yes, by fixed points".** True, and more: LFP without counting
   suffices; the complement is in Datalog (monadic for Horn). Status derived
   (Propositions H, B; B uses Aspvall, Plass, Tarjan, not read). The row conflates a
   decision and a solution: Horn and dual Horn have a definable canonical solution;
   2-SAT has none.
3. **Row 1, "CPT yes".** True: DRR Theorem 22 (sourced), even without counting.
4. **Row "affine | FPC no".** Wrong as worded. Affine languages that are also
   0-valid ($x+y+z=0$), 1-valid ($x+y+z=1$) or bijunctive ($\{x=y,\ x\ne y\}$) are
   definable. Correct form: "affine and in no other class: not definable in
   $C^\omega_{\infty\omega}$, hence not in FPC". Sourced for $E_{G,3}$, every
   non-trivial finite Abelian $G$ (ABD Theorem 10); derived for all such Boolean
   $\Gamma$ (Proposition A, Lemmas M and P).
5. **Row "affine | CPT open".** Supported as of the sources read (DRR 2008; Pago 2023
   introduction). Literature after Feb 2023 not checked.
6. **Row "all others | FPC no, unconditionally".** Correct for every language outside
   the six classes, and stronger: not in $C^\omega_{\infty\omega}$. Status: derived
   from sourced statements (Proposition N). The general theorem of ABD (Theorem 22,
   Corollary 23) needs a core hypothesis that is not printed (2.1).
7. **Row "all others | CPT unknown".** Sharpen: "no if $\mathrm{P}\ne\mathrm{NP}$;
   unconditionally open as far as found; a CPT lower bound for
   $E_{\mathbb{Z}_2,3}$ would transfer".
8. **Status line of E5.** ABD 2009 is now read in the journal text, the sections used
   (Section 5). Barto and Kozik 2014 is still not read; it is not needed for the Boolean
   table.

## 4. Deciders against solvers

Every statement of the table except the last column is about the decision problem.

- A definable selector yields a definable decision in the same logic: "the selected
  set is a solution" is first-order in the selector, since $\Gamma$ is fixed
  (derived). So the negative cells (affine, NP-complete) rule out definable selectors
  as well.
- Positive cells: 0-valid and 1-valid have a first-order selector. Horn and dual Horn
  have an LFP selector, the least or greatest solution. 2-SAT and affine have no
  isomorphism-invariant selector at all, by the instance $x\ne y$ of 2.3, which is
  both bijunctive and affine. This is E6, and by test 4 it bounds nothing.
- What a symmetric solver can still define for 2-SAT (derived, not verified): the set
  of literals forced in every solution, as $\{\ell:\neg\ell\rightsquigarrow\ell\}$ on
  satisfiable instances. It relies on the same Aspvall, Plass, Tarjan step.
- For affine systems with at most one solution, see E2 (Proposition U, derived there,
  not audited). Nothing in this note changes its status.

## 5. Sources and read depth

| Source | Identifier, check | Copy read | What was read |
| --- | --- | --- | --- |
| Atserias, Bulatov, Dawar, Affine systems of equations and counting infinitary logic, TCS 410 (2009) 1666 to 1683 | doi 10.1016/j.tcs.2008.12.049; Crossref title, first author, year match | `sources/pdf/atserias et al -- affine systems of equations and counting infinitary logic.pdf`, journal version (title page checked) | Sections: pp. 1666 to 1672 in full (Sections 1 to 3, Lemmas 7, 8, 9 with proofs, Theorem 10 with proof); p. 1675 (Feasible$_2$); Lemmas 11, 12 statements; Theorem 14 with proof (p. 1677); Theorem 18 with proof; Lemma 19 statement and first half of proof (pp. 1679 to 1680); Section 6.1 to 6.2: Lemmas 20, 21 with proofs, Theorem 22 with proof, Corollaries 23, 24 (pp. 1681 to 1682). Not read: most of Section 4, Lemma 13, Lemmas 15 to 17 |
| Chen, A rendezvous of logic, complexity, and algebra (Logic Column 17), 2006 | arXiv cs/0611018; title, first author, year match | `sources/pdf/Chen-2006-rendezvous-logic-complexity-algebra-arXiv-cs0611018.pdf` | Theorem 3.20 (p. 11); Section 5 in full: Theorem 5.1 with proof, Lemma 5.2 with proof, proof of Theorem 3.20 (pp. 16 to 18); Examples 1.2, 1.3; statements of Theorems 3.13, 3.15. Page numbers are those printed in the arXiv copy |
| Dawar, Richerby, Rossman, Choiceless polynomial time, counting and the CFI graphs, APAL 152 (2008) 31 to 50 | doi 10.1016/j.apal.2007.11.011; Crossref match | `sources/pdf/dawar et al -- choiceless ptime, counting etc..pdf`, journal version | Abstract; introduction pp. 31 to 32 in part; Section 4.4 (p. 37); Theorem 22 statement (p. 43); Corollary 41 and Section 9 (p. 49) |
| Pago, Lower bounds for CPT via symmetric XOR-circuits, 2023 | arXiv 2302.05426; title match | `sources/pdf/Pago2023-arXiv2302.05426v1.pdf` | Abstract and Section 1, pp. 1 to 2 |
| Barto, Krokhin, Willard, Polymorphisms, and how to use them, Dagstuhl Follow-Ups 7 (2017) | doi 10.4230/DFU.Vol7.15301.1; landing page title, authors, year match | `sources/pdf/Barto-Krokhin-Willard-2017-polymorphisms-how-to-use-them-DFU-Vol7.pdf` | Theorem 47 (p. 20); Section 5.5, Definitions 64, 65, Theorems 66, 67 (pp. 30 to 31); reference [14] |
| Barto, Kozik, CSPs solvable by local consistency methods, J. ACM 61(1) (2014) | doi 10.1145/2556646; Crossref title, first author, year match | **not opened** | Through Barto, Krokhin, Willard, Theorem 67 only |
| Dawar, Grädel, Holm, Kopczyński, Pakusa, Definability of linear equation systems over groups and rings, 2013 | arXiv 1204.3022; title, first author match | `sources/pdf/Dawar-Graedel-Holm-Kopczynski-Pakusa-2013-linear-equations-groups-rings-arXiv1204.3022.pdf` | Searched only, for CPT: no occurrence. Not used |
| Schaefer, The complexity of satisfiability problems, STOC 1978 | doi 10.1145/800133.804350; Crossref match | not opened | Used only through Chen Theorem 3.20 |

Cited and not read: Aspvall, Plass, Tarjan 1979; Larose, Zádori 2007; Hobby,
McKenzie 1988 (tame congruence theory); Blass, Gurevich, Shelah 1999 (arXiv
math/9705225, resolved, not read); Feder, Vardi 1998.

## 6. Not verified

- **Lemmas M and P** replace an appeal to Post's lattice. They are proved here and
  not audited. Lemma M is computed only for arities 4 to 8; the proof covers all
  arities. Lemma P uses Chen's case analysis for arity 3 as read.
- **Aspvall, Plass, Tarjan** criterion in Proposition B and in Section 4.
- **Type 2** of the algebra in the counterexample of 2.1, and type 1 in the TCT route
  of 2.5. The counterexample to Theorem 22 as printed does not depend on it; the one
  to Corollary 23 does.
- **Closure of CPT(Card) under Datalog-reductions** in 2.6.
- **Barto and Kozik 2014**: read only as reported by a survey.
- **The dictionary** between the relational and the polymorphism forms of the six
  classes, in the directions Chen does not prove.
- **State of CPT after Feb 2023**: not searched. No systematic search was made for
  unconditional CPT lower bounds for NP-complete CSPs.
- The remainder of ABD Lemma 19's proof (the existential positive interpretation) was
  not read.
