# Round 1, refuter line (K-33, run 352)

Builder's move sheet, 14 Dec 2026. Everything argued here is **derived** (not audited).
Script and log: `checks/G1-refuter_contexts.py`, `checks/G1-refuter_contexts.log`
(computed; peak 0.01 GB, 1 s). Conventions: De Morgan formulas, fan-in 2, negations at
the leaves, depth counts gates on the longest path, $L$ counts leaves, non-uniform; as
in `e2/STATE.md` (opening) and `notes/k/K-28-one-bit-obstruction.md`, section 1. A
*context* of row $i$, *kept* leaves, $o_{ij}$: as in K-28, section 6.

**Order.** GO-4, GO-1, GO-3 first: their texts in `GAME.md` are readings wider than the
proofs, and they sit closest to the shape test of N56, claim 8; then GO-7 (no audit, no
note); GO-5, GO-2, GO-6 last (counting or elementary, with full proofs).

## 1. Reply

**GO-4 (N54; K-28, section 6).** *Statement.* Props 6.2, 6.3, 6.4 of K-28 read step by
step; no defect. The text of GO-4 (N54, claim 4: "at the floor one set of leaves serves
all contexts ... the composed formula is the opposite extreme") is not what Prop 6.4
proves, and it is false.

*Counterexample.* For $m\ge3$ let $h_m(y)=y_1\oplus(y_2\wedge\dots\wedge y_m)$ and
$F_m=(y_1\wedge\neg A)\vee(\neg y_1\wedge A)$, with $A$ a balanced AND of
$y_2,\dots,y_m$ and $\neg A$ its dual: $2m$ leaves. Let $\Phi_m=F_m\circ F_m$ be the
composed formula (K-28, Prop 6.3 (1)). Then $L(\Phi_m)=4m^2\le4\,m\,L(h_m)$, since
$h_m$ depends on all $m$ inputs and so $L(h_m)\ge m$. So $\Phi_m$ satisfies the
hypothesis of Prop 6.3 (2) with $C=4$, for every $m$; row 1 has $4m\le2C\,L(h_m)$
leaves. Every context $Z$ of row 1 is live, since $h_m=y_1\oplus A(c)$. By Prop 6.4 (2)
the kept leaves are the copies at the leaves of the simplified $F_m|_{c_{-1}}$. If
$A(c)=0$ this is $y_1$; if $A(c)=1$ it is $\neg y_1$. So the contexts fall into two
classes whose kept sets are disjoint, $2m$ leaves each, half of row 1. No leaf of row 1
serves all contexts. Computed for $m=3,4$ (all 64 and 4096 contexts; $\Phi_m=h_m\diamond
h_m$ on all 512 and 65536 inputs): script, part A.

*The other direction.* In the composed formula for $\mathrm{maj}_3\diamond\mathrm{maj}_3$
with $F=(y_1\wedge(y_2\vee y_3))\vee(y_2\wedge y_3)$, row 1 carries one copy (5 leaves),
and all 32 live contexts of both classes $(0,1)$, $(1,0)$ keep it; rows 2 and 3 have two
disjoint kept sets (script, part B). A composed formula shares one set across all
contexts of every row that $F$ reads once. So the property separates in neither
direction.

*What Prop 6.4 (3) gives (corrected reading).* If $\sum_jo_{ij}\le2C\,L(g)$, every live
row context keeps at least the fraction $1/(2C)$ of the leaves of row $i$. Hence, for
every distribution on the live contexts, some leaf of row $i$ is kept with probability
at least $1/(2C)$: the expected number kept is at least $L(g)$, out of at most
$2C\,L(g)$.

*Scope.* Prop 6.3 (2) assumes the size floor $L(\Phi)\le C\,m\,L(h)$. A refuter (N47,
words) has depth $C(m+2\log m)$ at $k=2$, so size up to $2^{Cm}m^{2C}$, while
$m\,L(h)\le m\,2^{D(h)}\le2m^2\,2^m$ (DNF bound $D(h)\le m+\lceil\log m\rceil$). For
$C>1$ the ratio may reach $2^{(C-1)m}m^{2C-2}/2$. So GO-4 applies to a refuter only if
its size is also within a constant factor of $m\,L(h)$.

**Broken:** the reading of GO-4 (N54, claim 4). Counterexample: $h_m$, $\Phi_m$ above, at
$C=4$ for every $m\ge3$. The statements of K-28, Props 6.2 to 6.4, stand.

**GO-1 (N51; K-28, section 3).** *Statement and proof.* Props 3.1 to 3.3 and Cor 3.4
read step by step: the substitution of $r^{y_i}$ in (i), the fixed blocks in (ii),
$D(h)\le D(\rho)+D(\nu)$ in (iii), and Cor 3.4 (2) for $k\ge2$. No defect. *Small cases.*
At $D(h)=2$ no factorization has $D(M)\le1$. Suppose it has. By Prop 3.3,
$D(\rho)=D(\nu)=1$, so some $\nu_j$ is a gate on literals of two variables $y_a\ne y_b$,
and $M_j=\lambda\rho(r_a)\star\lambda'\rho(r_b)$ on $R^m$. A formula of depth at most 1
for it depends on both blocks, so it is $\ell_a\star'\ell_b$ with $\ell_a$ in block $a$,
$\ell_b$ in block $b$. Fix $r_b$ with $\lambda'\rho(r_b)$ neutral for $\star$. Then the
non-constant $\lambda\rho$ equals $\ell_a$ on $R$, so $D(\rho)=0$: a contradiction.
K-28, part B ($m=2$, $c=2$) finds none either. **Stands**, in the form of Cor 3.4: "no
factorization telescopes" holds as "per-level cost at least $D(h)/2$"; as "saves
nothing" it is a reading, as K-28 says.

**GO-3 (N48, claims 2 and 5).** *Claim 2* (K-27, Prop 3.3): (a) to (c) read step by
step; (c) needs only that a binary tree with $s$ leaves has depth $\ge\lceil\log s\rceil$.
No defect.
*Claim 5.* I sharpen it, for every $f$ and every $g$ that depends on an input $j_0$.
Take $r^0,r^1$ that differ only at $j_0$, with $g(r^b)=b$. On the pairs with all rows in
$\{r^0,r^1\}$ (inside the hard family of N47), let $X_i=r^{a_i}$ and $Y_i=r^{b_i}$.
Then for every linear form $L$ on the $mn$ entries,
$L(X)\oplus L(Y)=\bigoplus_{i\in S}(a_i\oplus b_i)$ with $S=\{i:L_{i,j_0}=1\}$. So every
protocol that outputs an $L$ with $L(X)\ne L(Y)$ solves the parity game of $f$. Its cost
is at least $D_\oplus(f)\ge D(f)-2\lceil\log m\rceil$. The first inequality is the
protocol-to-formula induction with parity leaves (not checked here). The second holds
because $\oplus_t$ has depth $2\lceil\log t\rceil$. The adversary of the seed is not
needed. **Stands:** both claims, claim 5 in this form. (Remark for part 2: every
protocol outputs the linear form $e_{ij}$.)

**GO-7 (N58; seed text only).** (1) Claim 1: the count is
$(2m+2)^{2^d}2^{2^d-1}\le(8m)^{2^d}$, and the sum over $d\le2m$ is
$(2m+1)2^{-2m}$. No defect. (2) Claim 2: the arithmetic needs $m\ge2$. The step "a
protocol gives a formula" is needed for a partial function ($G$ against $h^{-1}(0)$);
K-12, Lemma 2.1 is cited for total $f$ (not checked here). (3) Claim 4, the list: it is
not needed. A list with its naming is one protocol on $U\times h^{-1}(0)$, with
$U=\bigcup_jG_j$, so claim 2 applies to it directly. This also covers names of unequal
length, where the cost $\max_j(\mathrm{len}_j+c_j)$ can be below
$\log\#S+\max_jc_j$. (4) The product step $E_A\subseteq\prod_vU^A_v$ needs the lists at
the lowest level to be fixed by the advice. If they also depend on Bob's earlier
messages, the step fails as written. Alice's own messages can be counted into $\alpha$.
(5) "A quarter of the trees have value 1" and $D(h)\le m-\log\log m+O(1)$ are not proved
in the seed. **Stands** on the seed's text, in the scope of (4). The other line's
proofs of this round were not seen.

**GO-5 (N55; K-28, section 4).** Lemmas 4.1 to 4.3 read step by step (the forest
argument, and the cycle components with at least two edges). So were the independence of
the $E_t$ and the conditioning in Prop 4.4. Arithmetic checked:
$0.05188-0.02735=0.0245$ in Prop 4.6, and $0.125-0.0547\ge0.07$ in Prop 4.7. The count
of equations $\ge2^{m-1}$ in Prop 4.7 also holds. **Stands**, as corrected by K-28 ($m\ge3$).

**GO-2 (N52, claim 1; K-28, Lemma 2.1).** Items (1) to (4) read step by step. No defect.
**Stands**, with K-28's correction ($h$ not constant).

**GO-6 (N36).** Claims 1 to 3: induction on the tower; claim 3 by restarting the tower
past the last exception. Claims 4 and 5 computed for $b=2,3$ (script, part C): the
fixed points are exactly the constants and the projections (4 and 5 functions), and the
positions are $c(n-1)/(b-1)$ up to $n=256$ and $6561$. **Stands.**

## 2. Lean

*GO-1.* Closed: per-level schemes through a factorization $h=\rho\circ\nu$ of a one-bit
kernel cost at least $D(h)/2$ per level. Their saving is at most the defect of one
composition $\nu_{j^*}\diamond\rho$ with a *partial* inner $\rho$ on $R$. Open: a saving
up to $D(h)/2$ per level is not excluded, and the partial inner function is the place
to look. At $D(h)=2$ the road is empty (part 1).

*GO-2.* Closes no class of protocols: it is a statement about inputs (K-28 says so). Any
construction must make its correlations itself, through messages. That is the only
road it leaves, and it leaves it whole.

*GO-3.* Closed: guess-and-check formulas of the syntactic shape of K-27, Prop 3.3, and
the protocol that sums all rows. Not closed: anything wider. A coordinate is a linear
form, and from a form $L$ with $L(X)\ne L(Y)$ a search by parities finds a differing
entry in $2\lceil\log mn\rceil$ bits. So on every family of inputs, finding such an $L$
costs the game up to $2\lceil\log mn\rceil$: linear superposition (road (d) of N56) is
no separate class. My target stays: a form found cheaply on the hard family.

*GO-5.* Closed: exact identities $h\diamond h=h\circ\sigma$ with $D(\sigma)\le
m-\log m-\log\log m-7$. Also closed: $h\diamond h=\Phi\circ\Sigma$ with $\Sigma$ of at
most $m-2$ output bits of depth at most $m-\log m-\log\log m-6$. Both hold for almost
every $h$. Open: $\Sigma$ with at least $m-1$ output bits (claim 5). A refuter needs a
formula, not an identity: GO-5 closes only refuters that factor through such a $\Sigma$.

*GO-6.* Closed: exact self-similarity as a source of structure. An exact tower is
$\beta^{\diamond2^j}$ itself, and the diagonal fixed point forces a constant or a
projection. Open: everything about rates; GO-6 says nothing on $\delta(\beta)$.

*GO-7.* Closed: one-sided schemes whose lists at the lowest level are fixed by
$\alpha\le N$ bits of advice of one player. On a generic kernel each such node costs at
least $D(h)-O(1)$ (seed, from memory in its last step). Open: lists that depend on
both players' messages. These are row GP-6. Also open: protocols that do not walk the
tree level by level (N47, claim 4).

**Row taken up: GO-4** ("how many contexts can one leaf serve? The refuter line looks for
a small case in which a leaf serves two (GA-0)"). Done: a leaf serves two context classes
already in a composed formula: $\mathrm{maj}_3$, row 1, classes $(0,1)$ and $(1,0)$. At
$C=4$, disjoint kept sets occur for every $m$ ($h_m$). So the count of contexts per leaf
does not separate a refuter from the composed formula. Proposed form: compare
$\sum_jo_{ij}/L(h)$ with $o^F_i$ for the least formulas $F$ for $h$. A floor formula has
the first at most $2C$ on more than half of the rows (Prop 6.3 (2)); the composed
formula has $o^F_i$, of average $L(F)/m\ge L(h)/m$. Request in part 6.

## 3. New items

None in this round.

## 4. Test set

No new item. The counterexample $\Phi_m$ of part 1 is a composed formula: its depth is
$2D(h_m)$, and it saves nothing. It contradicts none of T1, T2, T4, T7.

## 5. Depends on

K-28, sections 2 to 4 and 6 (derived, handed in, not audited). K-27, section 3.3 (the
same). K-14 (proved), through K-28 only. Seeds N36, N48 (claim 5), N52, N54, N55 and N58
(claims of an analysis session; attacked, not used as steps). The DNF bound
$D(h)\le m+\lceil\log m\rceil$ (argued in one line above). The script and log above. What
is in print: from `notes/k/K-28-prior-art.md` (not audited) only as K-28, section 8,
quotes it. For the counterexample to GO-4 and the sharpened claim 5: no search was made
in this run, and the record is open.

## 6. Requests

*Scout.* A primary source, read in the full text with its page, for "every function of
$m$ variables has formula depth at most $m-\log\log m+O(1)$". N58, claim 4 uses it from
memory, and GO-7 rests on it.

*Computation (GA-0).* For every kernel $h$ on 2 bits and for $\mathrm{maj}_3$, over all
formulas for $h\diamond h$ of least size (or of least size plus 2), two numbers: the least
$\sum_jo_{1j}/L(h)$, against $\min_Fo^F_1$ over the least formulas $F$ for $h$; and the
number of distinct kept sets of row 1. Bound the enumeration before the run.

## 7. Not verified

- The protocol-to-formula step with parity leaves (GO-3) and for partial functions
  (GO-7, claim 2). Both are the standard induction; neither was written out here.
- K-28 and K-27 are not audited. I checked the steps named in part 1. I did not rerun
  their scripts.
- In GO-7: the bias of $h^{\diamond k}$ for a generic $h$, and the bound
  $D(h)\le m-\log\log m+O(1)$ (memory in the seed).
- The counterexample to GO-4 for $m\ge5$ rests on the argument with K-28, Prop 6.4 (2).
  The script covers $m=3,4$.
