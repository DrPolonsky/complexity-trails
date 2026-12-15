# K-37. Corollary M for $H'(t)$

Builder run 1 of 14 Dec 2026, run 377, branch `run/377-K-37`, cut from `team/k`. Issue
K-37 of `e2/BOARD.md`, ordered by the owner at gate E2-1 (`notes/gates/e2-gate-1.md`,
last section). Every statement argued here has the status **derived** (argued here, not
audited). The script `checks/K-37_selector_tree.py` has the status **computed** once an
auditor reruns it. Logarithms are base 2.

**What this note builds on, with the status that each ruling gives.**
- `notes/k/K-04-composition-form.md` (K-04), ruling `ledger/2026-12-09-K-04-chair-2.md`:
  **proved** for Lemma 0, Lemma R, Lemma 2, Lemma P2, among others. Used here: Section
  1.1 (circuits, $D$), Section 1.2 (composition; definitions), Section 1.3 ($T_{m,k}$,
  $n(m,k)$), Section 1.4 (P2), Section 1.5 ($H(t)$, $H'(t)$; definitions), Lemma 2,
  Lemma P2 items 1, 2 and 4 (item 1 in Corollary M$'$ (c); item 4 only in a remark of
  Section 4).
- `notes/k/K-05-oracle-gates-and-the-atom.md` (K-05), ruling
  `ledger/2026-12-09-K-05-chair-2.md`: **proved** for Definition R with Lemma R0
  (l. 330, l. 377), Lemma M (l. 416), Corollary M (l. 427), Lemma O1 (l. 139), and the
  others of its table. Used here: Section 1.1 ($h$-circuits, weighted depth,
  $D_{h,w}$, $D_{\{h_i\},w}$; definitions), Section 4.1 (depth bound, $D^{q,a}_{h,w}$,
  Definition R, N8's case, Remarks 1 and 2 after it, Lemma M, Corollary M and the
  paragraph "What Corollary M does not say"). Remarks 1 and 2 after Definition R are
  not in the table of the ruling; neither is a premise of a proof here. Remark 2 is
  cited in 1.5, beside Definition R$^\sharp$ (a definition of this note), and in
  Section 7, for its reading of Definition 11 of Chen and others. Remark 1 is not cited
  again. The withdrawn statements of run 1 are not
  used. **Remark 1 of K-05, Section 3** (the oracle form $O'(\rho)$ for $H'$) is not in
  the table of the ruling; K-06 calls it derived, audited. It is **not used** here.
- `notes/k/K-06-bridge-needed.md` (K-06), parts 3, 4 and 6: derived, audited. Used only
  for the terms of the issue (reason 5 of part 6).
- The owner's word of 14 Dec (`notes/gates/e2-owner-word-2026-12-14.md`, question 2):
  quoted once, in Section 3.2, as a remark that the owner marks "not audited". Nothing
  here rests on it; Lemma U below is proved here.

Nothing is taken from the seeds of `e2/STATE.md`, from the files `WP-K*.md`, or from
`notes/k/game/`.

## 0. The answer in short

1. **Corollary M holds for $H'(t)$** (Corollary M$'$, Section 3.4), for methods robust
   in the sense of K-05's Definition R, with the same robustness parameters. Lemma M$'$
   asks the allowed gate fan-in to reach $m+\lceil\log k\rceil$ in place of $m$. That is
   a sufficient condition of this proof; whether it is needed is not argued (Section 4).
   In N8's case (fan-in $\lfloor\log n\rfloor$, charge $c\log\log n$, no bound on the
   number of oracle gates), a method that certifies $H'(t)$ with threshold $m_0$ has:
   - $t(m)\le c(1+\log m)$ for every $m\ge\max(m_0,\log n_1)$ with $m=2$ or $m\ge4$
     (part (d), added in run 3);
   - $t(m)<c\log(2m+\log m)$ for every $m\ge\max(m_0,2,\frac12\log n_1)$ (part (b)).

   So it certifies $H'(t)$ for no $t$ with $t(m)/\log m\to\infty$.
   **Against the bound for $H$.** K-05's Corollary M (b) states $t(m)\le c(1+\log m)$
   for every $m\ge\max(m_0,2,\log n_1)$. Part (d) states the same bound for $H'$, on
   the same range, except at $m=3$. At $m=3$, part (a) gives no bound as low (Section
   3.4, the remark on $m=3$). Part (b) holds from $\frac12\log n_1$ on, below
   $\log n_1$. Where (b) and (d) both hold, (d) is the stronger. Section 3.4, "How (b)
   and (d) stand to each other", states all this with the ranges. (Changed in run 3.
   Runs 1 and 2 set only (b) against K-05's bound and called the difference
   $c\log(1+\frac{\log m}{2m})$ the price of the extension. That difference comes
   from the choice of $k$ in (b), not from the extension.)
   **K-04's route.** Corollary M$'$ (c): from a certificate of $H'(t)$, the bound on
   $D(T_N)$ that K-04 Lemma 2 gives is at most $2c\log N$. This holds at every
   $N\ge128$ with $m_2(N)\ge\max(m_0,3,\frac12\log n_1)$. It holds whether or not the
   gate $\sigma$ is allowed at the pair $(m_2(N),k_2(N))$ itself: it bounds $t(m)$
   through $k^*$ and multiplies by $k$. Part D of the script counts something else: the
   $N$ of one fixed finite set at which the fan-in condition of Lemma M$'$ holds at the
   pair itself. That condition depends on $L=\lfloor\log N\rfloor$ only; Section 4
   gives the count by $L$. (reading) It bears only on a version of the target that asks
   for the pairs of P2 alone, as K-06, part 6 states one: some
   $h_1,\dots,h_{k_2(N)}$ on $m_2(N)$ bits with
   $\limsup_ND(h_1\diamond\dots\diamond h_{k_2(N)})/\log N=\infty$. It does not bear
   on $H'(t)$, which asks for every $k$.
2. **Exactly one step of the proof for $H$ uses that the same function stands at every
   level.** It is in Lemma M: "the tree of Lemma O1a is an $h$-circuit for it", together
   with the use of Definition R "with the gate $h$". The table of 3.1 marks three rows
   "yes": the two lines of this step, and the definition of "certifies $H(t)$". That
   definition is replaced by the certificate of $H'(t)$; it is not a step of a proof.
   The tree for $h_1\diamond\dots\diamond h_k$ needs gates for $k$ functions;
   Definition R allows one gate function per circuit. This is K-05's own remark ("What
   Corollary M does not say", item 2). The step fails as written and is **replaced**:
   Lemma U hardwires the level into one gate function on $m+\lceil\log k\rceil$ bits
   through constant leaves.
3. For methods robust against gates for several functions in one circuit (Definition
   R$^\sharp$, Section 1.5), the proof for $H$ goes through for $H'$ unchanged in shape,
   with two steps replaced: Definition R$^\sharp$ with $r=k$ in place of Definition R,
   and Lemma T0 for the correctness of the tree. It gives the same $K(m)$, $W(m)$ and
   the same bound $c(1+\log m)$ (Corollary M$^\sharp$).
4. **The oracle form of $H'$ is not needed.** The proof of Corollary M uses Lemma M and
   Definition R only; it does not use Proposition E or any oracle form.

## 1. Definitions, as K-04 and K-05 have them

### 1.1 Circuits and depth (K-04, 1.1)

A circuit on $z_1,\dots,z_n$: a finite directed acyclic graph; leaves labelled by
literals $z_i,\neg z_i$ or constants $0,1$; other nodes $\wedge,\vee$ of fan-in 2; one
output; fan-out unbounded. Depth: the largest number of gates on a path from a leaf to
the output. $D(f)$: the least depth of a circuit for $f$. Non-uniform, any size.
Negations at the leaves only.

### 1.2 Composition (K-04, 1.2)

$(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$ for $f$ on $a$ bits, $g$ on $b$ bits, $x$ cut
into consecutive blocks of length $b$. For $h_1,\dots,h_k$ on $m$ bits:
$h_1\diamond\dots\diamond h_k=h_1$ if $k=1$, and $h_1\diamond(h_2\diamond\dots\diamond h_k)$
if $k\ge2$; a function on $m^k$ bits; $h^{\diamond k}$ when all $h_i=h$. Variables are
indexed by words $w\in[m]^k$, at position $\sum_{i=1}^k(w_i-1)m^{k-i}$. K-04 describes the
unfolding: the complete $m$-ary tree of height $k$, the node $v$ (a word of length $<k$)
computing $h_{|v|+1}$ of its children $v1,\dots,vm$, the leaf $w$ carrying $x_w$. That
description stands in the definitions of K-04, not among its numbered statements; I
prove it as Lemma T0 below, since the proof uses it.

### 1.3 The two hypotheses (K-04, 1.5, verbatim)

$t\colon\mathbb N\to\mathbb N$ arbitrary.
- **$H(t)$**: there is $m_0$ such that for every $m\ge m_0$ there is
  $h\colon\{0,1\}^m\to\{0,1\}$ with $D(h^{\diamond k})\ge k\,t(m)$ for every $k\ge1$.
- **$H'(t)$**: there is $m_0$ such that for every $m\ge m_0$ and every $k\ge1$ there are
  $h_1,\dots,h_k$ on $m$ bits with $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$.

**Where they differ in form.**
(i) The quantifiers: $H$ is $\exists m_0\,\forall m\ge m_0\,\exists h\,\forall k$; $H'$
is $\exists m_0\,\forall m\ge m_0\,\forall k\,\exists h_1,\dots,h_k$. In $H'$ the
functions may depend on $k$, and the function at level $i$ may change with $k$.
(ii) $H$ has one function at all levels; $H'$ one function per level.
(iii) What they share: "for all large $m$" is the same in both. The threshold $m_0$ is
one number for all $m$ and all $k$; $t$ is evaluated at the arity $m$ of the level
functions; the bound $k\,t(m)$ is linear in $k$ with a slope that depends on $m$ only.
$H(t)$ implies $H'(t)$ (take $h_i=h$; K-04, 1.5).

### 1.4 Oracle gates (K-05, 1.1 and 4.1)

Fix $m\ge1$, $h$ on $m$ bits, a charge $w\ge0$. An **$h$-circuit**: as in 1.1, with two
more kinds of gates, $h$-gates and $\bar h$-gates of fan-in $m$, with ordered inputs,
computing $h(u_1,\dots,u_m)$ and $\neg h(u_1,\dots,u_m)$; constants are allowed leaves.
**Weighted depth**: a leaf 0; a gate $v$: $c(v)+\max_u\mathrm{wd}(u)$ over its inputs,
with $c(v)=1$ for $\wedge,\vee$ and $c(v)=w$ for $h$- and $\bar h$-gates.
$D_{h,w}(f)$: the least weighted depth of an $h$-circuit for $f$. The **fan-in** of an
oracle gate is $m$, the arity of its function. **Restricted oracle depth**
$D^{q,a}_{h,w}(f)$ ($q,a\in\mathbb N\cup\{\infty\}$): the least weighted depth of an
$h$-circuit for $f$ with at most $q$ oracle gates ($h$- and $\bar h$-gates together) and
at most $a$ oracle gates on every path from a leaf to the output. K-05, 1.1: "The same
definition with gates for several functions $h_1,\dots,h_k$ of fan-in $m$, each charged
$w$, is written $D_{\{h_i\},w}$." I read "the same definition" as: gates for $h_j$ and
for $\bar h_j$, for each $j$ (my reading). I write $D^{q,a}_{\{h_j\},w}$ for the
restricted form, with $q$ and $a$ counting all oracle gates together (my definition).

### 1.5 Depth bounds, robustness, certificates (K-05, 4.1)

A **Boolean function on $n$ bits** carries $n$ as part of it. A **depth bound** is a map
$\mu$ from Boolean functions to $\mathbb R\cup\{-\infty\}$ with $\mu(f)\le D(f)$ for
all $f$ (the bound a method proves). "A method survives oracle gates" is made exact in
K-05 as robustness:

**Definition R (K-05, run 2; proved status in the sense that the ruling lists it).**
Parameters: $\ell\colon\mathbb N\to\mathbb N$ (bound on the fan-in of oracle gates),
$w\colon\mathbb N\to\mathbb R_{\ge0}$ (charge), $q,a\colon\mathbb N\to\mathbb N\cup\{\infty\}$
(number of oracle gates; number on a path), all functions of the input length $n$ of
the function computed, and $n_1\ge1$. $\mu$ is **robust with $(\ell,w,q,a)$ from $n_1$**
if for every $n\ge n_1$, every $f$ on $n$ bits, every $m$ with $1\le m\le\ell(n)$ and
every $h$ on $m$ bits: $\mu(f)\le D^{q(n),a(n)}_{h,w(n)}(f)$.

**N8's case (K-05):** $\ell(n)=\lfloor\log n\rfloor$, $q=a=\infty$, $w(n)=c\log\log n$ for
$n\ge4$, with a constant $c>0$.

**Definition R$^\sharp$ (mine).** $\mu$ is **robust$^\sharp$ with $(\ell,w,q,a)$ from
$n_1$** if for every $n\ge n_1$, every $f$ on $n$ bits, every $m$ with $1\le m\le\ell(n)$,
every $r\ge1$ and all $h_1,\dots,h_r$ on $m$ bits:
$\mu(f)\le D^{q(n),a(n)}_{\{h_j\},w(n)}(f)$. With $r=1$ it is Definition R, so
robust$^\sharp$ implies robust. K-05's Remark 2 after Definition R says: "Validity
against gates for several functions in one circuit (N8's "arbitrary gates"; Def. 11 with
one language $\mathcal O$, so one function per fan-in) is a stronger requirement."
Definition R$^\sharp$ is one form of that requirement, fixed here: several functions,
all of one fan-in, in one circuit. It is neither of the two examples that the remark
names in parentheses; it lies between Definition R and validity against N8's
"arbitrary gates". (Changed in run 3: run 2 called it "Remark 2 ... written out".)
In the grades of the owner's word of 14 Dec, question 2, robust$^\sharp$ is the grade "a function per gate" restricted to one fan-in,
and Definition R is close to the grade "one oracle language, for every language", with
one fan-in per circuit (my reading of the grades).

**Certificates.** K-05, Corollary M: $\mu$ **certifies $H(t)$** if there is $m_0$ such
that for every $m\ge m_0$ there is $h$ on $m$ bits with $\mu(h^{\diamond k})\ge k\,t(m)$
for every $k\ge1$. **Here:** $\mu$ **certifies $H'(t)$** if there is $m_0$ such that for
every $m\ge m_0$ and every $k\ge1$ there are $h_1,\dots,h_k$ on $m$ bits with
$\mu(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$. Since $\mu\le D$, a certificate of
$H'(t)$ gives $H'(t)$ with the same $m_0$; a certificate of $H(t)$ is one of $H'(t)$.

## 2. The oracle form of $H'$: not needed

The proof of Corollary M for $H$ (K-05, l. 443 to 453) uses Lemma M, Definition R, the
arithmetic of its part (b), and, in part (c), K-04 Lemma 2 and Lemma P2. It does not use
Proposition E, Lemma N, Lemma O1 (b) or any oracle form of a hypothesis. The proof of
Section 3 below has the same shape. So the oracle form of $H'$ is not needed for this
issue, and I do not prove it. Where it stands: K-05, Section 3, Remark 1 states
$O'(\rho)$, with gates for the $k$ functions in one circuit ($D_{\{h_i\},w_m}$), and the
equivalence $\exists t\,[t(m)/\log m\to\infty\wedge H'(t)]\iff\exists\rho\,[\rho\to
\infty\wedge O'(\rho)]$, with an argument written in K-05's run 2; the ruling
`ledger/2026-12-09-K-05-chair-2.md` does not list it; K-06, part 3.1, calls it "derived,
audited", "not ruled". This note leaves that status as it is.

## 3. Corollary M for $H'$

### 3.1 The proof for $H$, line by line

The proof for $H$ is Lemma M with its proof (K-05, l. 416 to 425) and Corollary M with
its proof (l. 427 to 453). Each line, and whether it uses that the same function stands
at every level:

| Line (K-05) | Content | Same function at every level? | For distinct $h_1,\dots,h_k$ |
| --- | --- | --- | --- |
| Lemma M, hypotheses | $n=m^k\ge n_1$, $m\le\ell(n)$, $q(n)\ge\frac{m^k-1}{m-1}$, $a(n)\ge k$ | no | the same, except that the fan-in condition becomes $m+\lceil\log k\rceil\le\ell(n)$ (Lemma M$'$); unchanged for robust$^\sharp$ (Lemma M$^\sharp$) |
| Lemma M, proof, l. 421 | "$h^{\diamond k}$ is a function on $n=m^k$ bits" | no | $h_1\diamond\dots\diamond h_k$ is on $m^k$ bits (K-04, 1.2) |
| l. 421 to 422 | "The tree of Lemma O1a is an $h$-circuit for it with one $h$-gate at each inner node" | **yes** | the tree has an $h_{|v|+1}$-gate at node $v$ (Lemma T0); it is an $\{h_1,\dots,h_k\}$-circuit, and an $h$-circuit for a single $h$ only when the levels agree. **Fails as written.** Replaced by Lemma U: a $\sigma$-circuit of the same shape, $\sigma$ one function on $m+\lceil\log k\rceil$ bits |
| l. 422 to 424 | $\frac{m^k-1}{m-1}$ oracle gates, $k$ on every path, weighted depth $k\,w(n)$ | no (shape of the tree only) | the same (Lemma U) |
| l. 424 to 425 | "Definition R with $f=h^{\diamond k}$ and the gate $h$, allowed since $m\le\ell(n)$" | **yes**: one gate function | Definition R with the gate $\sigma$, allowed iff $m+\lceil\log k\rceil\le\ell(n)$; for robust$^\sharp$, Definition R$^\sharp$ with $r=k$ and the gates $h_1,\dots,h_k$, allowed iff $m\le\ell(n)$ |
| Cor. M, the definition of "certifies" | one $h$ for all $k$ | **yes**, by definition | replaced by the certificate of $H'(t)$ (1.5) |
| Cor. M (a), l. 443 to 444 | "For $k\in K(m)$, with the certified $h$: $k\,t(m)\le\mu(h^{\diamond k})\le k\,w(m^k)$" | no: it uses the certificate at one $k$ at a time | with the tuple that the certificate gives for that $k$; $K(m)$ replaced by $K'(m)$ |
| Cor. M (b), l. 445 to 450 | the choice $k=\lceil m/\log m\rceil$ and its arithmetic | no | the fan-in condition changes, so the choice of $k$ changes: $k=\lceil2m/\log m\rceil$ (Corollary M$'$ (b)) |
| Cor. M (c), l. 451 to 453 | K-04 Lemma 2; $n(m,k)\le N$ under P2 | no: K-04 Lemma 2 is stated for distinct $h_1,\dots,h_k$ | the same |

So three rows are marked "yes". One of them is the definition of "certifies $H(t)$": a
definition, which this note replaces by the certificate of $H'(t)$ (1.5); it is not a
step of a proof. The other two are lines of the proof, and both belong to one step: the
oracle circuit for the composition is a circuit with gates for one function. Section
3.2 repairs that step.

### 3.2 The tree, and the level hardwired

**Lemma T0 (the tree computes the composition).** Let $m,k\ge1$ and $h_1,\dots,h_k$ on
$m$ bits. In the complete $m$-ary tree of height $k$ (K-04, 1.2), let the leaf $w\in[m]^k$
carry $x_w$, and let the node $v$ (a word of length $<k$) take the value
$h_{|v|+1}(\text{values of }v1,\dots,vm)$. Then the root takes the value
$(h_1\diamond\dots\diamond h_k)(x)$, with $x_w$ at position $\sum_{i=1}^k(w_i-1)m^{k-i}$.

*Proof.* Induction on $k$. $k=1$: the root is $h_1(x_1,\dots,x_m)$. $k\ge2$: let
$g=h_2\diamond\dots\diamond h_k$, on $m^{k-1}$ bits. For $j\in[m]$, the leaves below the
child $j$ are the words $jw'$, $w'\in[m]^{k-1}$, at positions
$(j-1)m^{k-1}+\sum_{i=2}^k(w_i-1)m^{k-i}$: these are the consecutive block $x_j$ of
length $m^{k-1}$, in the order of the positions of $w'$ in $[m]^{k-1}$. The subtree at
$j$ is the tree of height $k-1$ for $h_2,\dots,h_k$, with node $jv'$ at level
$|v'|+2$ computing $h_{|jv'|+1}=h_{|v'|+2}$. By induction it computes $g(x_j)$. The root
computes $h_1(g(x_1),\dots,g(x_m))=(h_1\diamond g)(x)$. $\square$

**The selector.** For $k\ge1$ let $b=\lceil\log k\rceil$ ($b=0$ for $k=1$), so
$k\le2^b$. For $s\in\{0,1\}^b$ let $\langle s\rangle=\sum_{j=1}^bs_j2^{b-j}$. Given
$h_1,\dots,h_k$ on $m$ bits, let $\sigma=\sigma_{h_1,\dots,h_k}$ on $m+b$ bits be
$$\sigma(s,y)=h_{\min(\langle s\rangle+1,\,k)}(y)\qquad(s\in\{0,1\}^b,\ y\in\{0,1\}^m),$$
the $b$ selector inputs first. For $1\le i\le k$ let $\beta_i\in\{0,1\}^b$ be the binary
word with $\langle\beta_i\rangle=i-1$ (it exists as $i-1<k\le2^b$). Then
$\sigma(\beta_i,y)=h_i(y)$.

**Lemma U (one gate function for all levels).** Let $m,k\ge1$, $b=\lceil\log k\rceil$,
$h_1,\dots,h_k$ on $m$ bits, $\sigma=\sigma_{h_1,\dots,h_k}$, $w\ge0$. Then
$h_1\diamond\dots\diamond h_k$ has a $\sigma$-circuit with exactly
$\sum_{i=0}^{k-1}m^i$ oracle gates, all of them $\sigma$-gates, no $\wedge,\vee$ gates,
at most $k$ oracle gates on every path from a leaf to the output, and weighted depth
at most $k\,w$. Hence $D^{q,a}_{\sigma,w}(h_1\diamond\dots\diamond h_k)\le k\,w$ for all
$q\ge\sum_{i=0}^{k-1}m^i$ and $a\ge k$. The fan-in of $\sigma$ is $m+\lceil\log k\rceil$.

*Proof.* Take the tree of Lemma T0. Put at the node $v$ a $\sigma$-gate whose first $b$
inputs are constant leaves spelling $\beta_{|v|+1}$ and whose last $m$ inputs are the
children $v1,\dots,vm$ (the leaves $x_{v1},\dots,x_{vm}$ when $|v|=k-1$). The gate at
$v$ computes $\sigma(\beta_{|v|+1},\cdot)=h_{|v|+1}$ of its children; by Lemma T0 the
root computes $h_1\diamond\dots\diamond h_k$. Constants are allowed leaves of an
$h$-circuit (K-05, 1.1; 1.4 here). Gates: one per word of length $<k$, that is
$\sum_{i=0}^{k-1}m^i$. A path from the leaf $x_w$ meets the $k$ gates at the prefixes of
$w$; a path from a constant leaf at node $v$ meets the $|v|+1$ gates at $v$ and at its
proper prefixes (the words of length $0,\dots,|v|-1$ that begin $v$), and $|v|+1\le k$
since $|v|\le k-1$. So every path from a leaf to the output meets at most $k$ oracle
gates. Leaves have weighted depth 0, so every path sum is at most $k\,w$.
$\square$

*The owner's remark.* The owner's word of 14 Dec, question 2, says: "The second grade
gives the first at a cost of $\lceil\log s\rceil$ in fan-in for $s$ oracle gates:
hardwire the gate's name into one universal function. This is my own short derivation,
not audited". Lemma U is that construction for this tree, with one name per level in
place of one per gate, so the cost is $\lceil\log k\rceil$ and not
$\lceil\log\sum_{i<k}m^i\rceil$. Lemma U is proved above and does not rest on the
remark.

### 3.3 Lemma M for distinct functions

**Lemma M$'$.** Let $\mu$ be robust with parameters $(\ell,w,q,a)$ from $n_1$
(Definition R). Let $m\ge2$, $k\ge1$, $n=m^k$, $b=\lceil\log k\rceil$, with
$$n\ge n_1,\qquad m+b\le\ell(n),\qquad q(n)\ge\frac{m^k-1}{m-1},\qquad a(n)\ge k.$$
Then $\mu(h_1\diamond\dots\diamond h_k)\le k\,w(n)$ for all $h_1,\dots,h_k$ on $m$ bits.

*Proof.* $f=h_1\diamond\dots\diamond h_k$ is on $n=m^k$ bits (K-04, 1.2). By Lemma U,
$D^{q(n),a(n)}_{\sigma,w(n)}(f)\le k\,w(n)$, as $\sum_{i<k}m^i=\frac{m^k-1}{m-1}$ for
$m\ge2$. $\sigma$ is on $m+b$ bits and $1\le m+b\le\ell(n)$. Definition R with $f$ and
the gate $\sigma$: $\mu(f)\le D^{q(n),a(n)}_{\sigma,w(n)}(f)\le k\,w(n)$. $\square$

**Lemma M$^\sharp$.** Let $\mu$ be robust$^\sharp$ with $(\ell,w,q,a)$ from $n_1$. Under
the hypotheses of K-05's Lemma M ($m\ge2$, $k\ge1$, $n=m^k\ge n_1$, $m\le\ell(n)$,
$q(n)\ge\frac{m^k-1}{m-1}$, $a(n)\ge k$): $\mu(h_1\diamond\dots\diamond h_k)\le k\,w(n)$
for all $h_1,\dots,h_k$ on $m$ bits.

*Proof.* The tree of Lemma T0 with an $h_{|v|+1}$-gate at node $v$ is an
$\{h_1,\dots,h_k\}$-circuit for the composition (Lemma T0), with $\frac{m^k-1}{m-1}$
oracle gates, $k$ on every path, weighted depth $k\,w(n)$ (no constant leaves).
Definition R$^\sharp$ with $r=k$. $\square$

### 3.4 The corollary

**Corollary M$'$.** Let $\mu$ be robust with parameters $(\ell,w,q,a)$ from $n_1$
(Definition R). For $m\ge2$ let $K'(m)$ be the set of $k\ge1$ that satisfy the
hypotheses of Lemma M$'$, and $W'(m)=\inf\{w(m^k):k\in K'(m)\}$, with $W'(m)=+\infty$
if $K'(m)$ is empty.
(a) If $\mu$ certifies $H'(t)$ with threshold $m_0$, then $t(m)\le W'(m)$ for every
$m\ge\max(m_0,2)$.
(b) In N8's case, for every $m\ge\max(2,\frac12\log n_1)$: $k^*=\lceil2m/\log m\rceil$
lies in $K'(m)$, and
$$W'(m)\ \le\ c\log(k^*\log m)\ <\ c\log(2m+\log m)\ \le\ c\log(3m).$$
Hence if $\mu$ certifies $H'(t)$ with threshold $m_0$, then $t(m)<c\log(2m+\log m)$ for
every $m\ge\max(m_0,2,\frac12\log n_1)$, and $t(m)\le2c\log m$ if moreover $m\ge3$. So
$\mu$ certifies $H'(t)$ for no $t$ with $t(m)/\log m\to\infty$, and for no $t$ with
$t(m)\ge c\log(3m)$ for infinitely many $m$.
(c) In N8's case, if $\mu$ certifies $H'(t)$ with threshold $m_0$, then for every
$m\ge\max(m_0,3,\frac12\log n_1)$ and every $k\ge1$, the bound
$D(T_{m,k})\ge k\,t(m)$ that K-04 Lemma 2 gives from the certified tuple
$h_1,\dots,h_k$ is at most $2c\log n(m,k)$. For $T_N$ under P2, that is for $N\ge128$
(K-04, 1.4), with $m_2(N)\ge\max(m_0,3,\frac12\log n_1)$, it is at most $2c\log N$.
(There $m_2(N)\ge4$ by K-04 Lemma P2, item 1, so the 3 in the maximum is met.)
(d) (Added in run 3.) In N8's case, if $\mu$ certifies $H'(t)$ with threshold $m_0$,
then $t(m)\le c(1+\log m)$ for every $m\ge\max(m_0,\log n_1)$ with $m=2$ or $m\ge4$.
Moreover $t(m)<c\log(m+2\log m+1)$ for every $m\ge\max(m_0,4,\log n_1)$.

*Proof.* (a) Let $m\ge\max(m_0,2)$. If $K'(m)$ is empty there is nothing to prove. For
$k\in K'(m)$ the certificate gives $h_1,\dots,h_k$ on $m$ bits with
$k\,t(m)\le\mu(h_1\diamond\dots\diamond h_k)$, and Lemma M$'$ gives
$\mu(h_1\diamond\dots\diamond h_k)\le k\,w(m^k)$. Divide by $k$; take the infimum over
$K'(m)$.
(b) Let $m\ge2$, so $\log m\ge1$. $k^*$ is the least integer with $k^*\log m\ge2m$.
*Fan-in.* $\lfloor\log m^{k^*}\rfloor=\lfloor k^*\log m\rfloor\ge2m$, as $2m$ is an
integer. $k^*\le2m$, since $2m/\log m\le2m$ and $2m$ is an integer; and $2m\le2^m$ for
$m\ge2$ (equality at $m=2$; from $m$ to $m+1$ the left side grows by 2 and the right by
$2^m\ge4$). So $k^*\le2^m$, $\lceil\log k^*\rceil\le m$, and
$m+\lceil\log k^*\rceil\le2m\le\ell(m^{k^*})$. *Size.* $m^{k^*}=2^{k^*\log m}\ge2^{2m}$,
which is $\ge n_1$ as $2m\ge\log n_1$, and $\ge16\ge4$. $q=a=\infty$. So $k^*\in K'(m)$
and $W'(m)\le w(m^{k^*})=c\log\log m^{k^*}=c\log(k^*\log m)$. *The value.* By minimality
$(k^*-1)\log m<2m$, so $k^*\log m<2m+\log m\le3m$, as $\log m\le m$. Then (a). For
$m\ge3$: $3m\le m^2$, so $c\log(3m)\le2c\log m$. If $t(m)/\log m\to\infty$ then
$t(m)>2c\log m$ for all large $m$, against the bound.
(c) $k\,t(m)\le2c\,k\log m=2c\log m^k\le2c\log n(m,k)$, by (b) and
$m^k\le n(m,k)=k2^m+m^k$ (K-04, 1.3). Under P2, $n(m_2(N),k_2(N))\le N$ (K-04 Lemma P2,
item 2; proved).
(d) (Added in run 3.) All in N8's case: $\ell(n)=\lfloor\log n\rfloor$,
$w(n)=c\log\log n$ for $n\ge4$, $q=a=\infty$. Let $m\ge\max(m_0,\log n_1)$.
*The case $m\ge4$.* Let $\lambda=\lceil\log m\rceil$ and let $k_m$ be the least integer
with $k_m\log m\ge m+\lambda$, that is, the least $k$ with $m^k\ge2^{m+\lambda}$.
(i) $k_m\le m$. By minimality $k_m-1<\frac{m+\lambda}{\log m}\le\frac{m+\lambda}2$, as
$\log m\ge2$. So $k_m<\frac{m+\lambda}2+1\le m$, since $\lambda\le m-2$: indeed
$\log m\le m-2$, as $m\le2^{m-2}$ for $m\ge4$ (equality at $m=4$; from $m$ to $m+1$ the
left side grows by 1, the right by $2^{m-2}\ge4$), and $m-2$ is an integer.
(ii) *Fan-in.* $k_m\le m\le2^\lambda$, so $\lceil\log k_m\rceil\le\lambda$. And
$\lfloor\log m^{k_m}\rfloor=\lfloor k_m\log m\rfloor\ge m+\lambda$, as $m+\lambda$ is an
integer. So $m+\lceil\log k_m\rceil\le m+\lambda\le\ell(m^{k_m})$.
(iii) *Size, number and charge.* $m^{k_m}\ge2^{m+\lambda}\ge2^m\ge n_1$, as
$m\ge\log n_1$; and $m^{k_m}\ge2^6\ge4$, so $w(m^{k_m})=c\log\log m^{k_m}$. $q=a=\infty$
meet $q\ge\frac{m^{k_m}-1}{m-1}$ and $a\ge k_m$. With $m\ge2$, $k_m\ge1$: $k_m\in K'(m)$.
(iv) *The value.* By (a), $t(m)\le W'(m)\le w(m^{k_m})=c\log(k_m\log m)$. By
minimality $(k_m-1)\log m<m+\lambda$, so $k_m\log m<m+\lambda+\log m<m+2\log m+1$, as
$\lambda<\log m+1$. This is the second claim. For $m\ge7$: $2\log m+1\le m$, that is
$2m^2\le2^m$ (at $m=7$: $98\le128$; from $m$ to $m+1$ the left side is multiplied by
$(1+\frac1m)^2\le\frac{64}{49}<2$, the right by 2). So $k_m\log m<2m$ and
$t(m)<c\log(2m)=c(1+\log m)$. For $m=4,5,6$: $k_m=3,4,4$ and
$m^{k_m}=64,625,1296\le4^m=256,1024,4096$, so $k_m\log m\le2m$ and
$t(m)\le c(1+\log m)$.
*The case $m=2$.* $k=4$: $n=2^4=16\ge n_1$, as $n_1\le2^m=4$; the fan-in
$2+\lceil\log4\rceil=4\le\lfloor\log16\rfloor=4$. So $4\in K'(2)$, and
$t(2)\le w(16)=c\log4=2c=c(1+\log2)$. $\square$

*Computed check* of the arithmetic of (b) for $2\le m\le3000$ in exact integers: the
script, part C (Section 6). Of (d), for $4\le m\le3000$ ($k_m\le m$, the fan-in,
$m^{k_m}\ge2^m$, $m^{k_m}\le4^m$, and $2m^2\le2^m$ from $m=7$) and for $m=2,3$: part E.

*Remark on $m=3$ (added in run 3).* In N8's case no $k\le3$ lies in $K'(3)$:
$3+\lceil\log k\rceil>\lfloor\log3^k\rfloor$ for $k=1,2,3$ ($4>1$, $4>3$, $5>4$). For
$k\ge4$, $w(3^k)=c\log(k\log3)\ge c\log(4\log3)$, and $4\log3=\log81>\log64=6$. So
$W'(3)>c\log6=c(1+\log3)$: part (a) does not give $t(3)\le c(1+\log3)$. Part (b) gives
$t(3)<c\log(6+\log3)$. Whether another circuit gives more at $m=3$ is not argued.

**How (b) and (d) stand to each other, and against K-05's bound for $H$** (added in
run 3; all in N8's case, for a $\mu$ that certifies $H'(t)$ with threshold $m_0$).
- (b) holds for every $m\ge\max(m_0,2,\frac12\log n_1)$: $t(m)<c\log(2m+\log m)$.
- (d) holds for every $m\ge\max(m_0,\log n_1)$ with $m=2$ or $m\ge4$:
  $t(m)\le c(1+\log m)=c\log(2m)$; and from $m\ge\max(m_0,4,\log n_1)$ also
  $t(m)<c\log(m+2\log m+1)$.
- Where both hold, (d) is the stronger: $c\log(2m)<c\log(2m+\log m)$ for $m\ge2$, and
  $c\log(m+2\log m+1)\le c\log(2m)$ for $m\ge7$. Only (b) holds for
  $\frac12\log n_1\le m<\log n_1$ (when $m\ge\max(m_0,2)$), and at $m=3$. The two differ
  in their choice of $k\in K'(m)$: (b) uses $k^*=\lceil2m/\log m\rceil$, which needs only
  $m\ge\frac12\log n_1$; (d) uses the smaller $k_m$, which needs $m\ge\log n_1$ in the
  proof above.
- K-05's Corollary M (b) states, for $H$: $t(m)\le c(1+\log m)$ for every
  $m\ge\max(m_0,2,\log n_1)$. Part (d) states the same bound for $H'$ on the same range,
  except at $m=3$. At $m=3$ part (a) gives no bound as low (the remark above).
- What Lemma M$'$ itself gives, against Lemma M: $K'(m)\subseteq K(m)$, since the fan-in
  condition of Lemma M$'$ implies that of Lemma M and the other hypotheses are the same;
  and $w(m^k)=c\log(k\log m)$ grows with $k$. So in N8's case $W'(m)\ge W(m)$, with
  equality iff the least elements of $K'(m)$ and $K(m)$ agree. Computed (part E), with
  $n_1\le2^m$: they agree for 860 of the values $2\le m\le3000$.

**Corollary M$^\sharp$.** Let $\mu$ be robust$^\sharp$ with $(\ell,w,q,a)$ from $n_1$. With
$K(m)$, $W(m)$ as in K-05's Corollary M (the set of $k$ that satisfy the hypotheses of
Lemma M, and the infimum of $w(m^k)$ over it): (a) if $\mu$ certifies $H'(t)$ with
threshold $m_0$, then $t(m)\le W(m)$ for every $m\ge\max(m_0,2)$; (b) in N8's case, if
$\mu$ certifies $H'(t)$ with threshold $m_0$, then
$t(m)\le c(1+\log m)\le2c\log m$ for every $m\ge\max(m_0,2,\log n_1)$; (c) as K-05's
Corollary M (c), with the certified tuple in place of the certified $h$.

*Proof.* (a) As in Corollary M$'$ (a), with Lemma M$^\sharp$ in place of Lemma M$'$. (b)
$K(m)$ and $W(m)$ depend only on $m$ and the parameters, not on $\mu$ or on any
function; the hypotheses of Lemma M$^\sharp$ are those of Lemma M. The first sentence of
K-05's Corollary M (b), proved by the ruling, states $W(m)\le c(1+\log m)$ for every
$m\ge\max(2,\log n_1)$ in N8's case. Then (a). (c) By (b) of this corollary,
$t(m)\le2c\log m$ for every $m\ge\max(m_0,2,\log n_1)$. Then as in K-05's proof of its
(c): $k\,t(m)\le2c\log m^k\le2c\log n(m,k)$, where $D(T_{m,k})\ge k\,t(m)$ comes from
K-04 Lemma 2, which holds for distinct functions; and $n(m_2(N),k_2(N))\le N$ by K-04
Lemma P2, item 2. $\square$

## 4. Does a step fail?

One step fails as written: the step of 3.1 in which the tree is an $h$-circuit and
Definition R is applied with the gate $h$. Lemma U replaces it, with the gate $\sigma$
of fan-in $m+\lceil\log k\rceil$. With that replacement the proof goes through. No lemma
is missing. (Changed in run 3: run 2 began this section with "No step fails".) What
this proof needs beyond the proof for $H$, and what it gives:
- *The fan-in condition.* Lemma M$'$ asks $m+\lceil\log k\rceil\le\ell(m^k)$, where
  Lemma M asks $m\le\ell(m^k)$. This is a sufficient condition of this proof. Whether a
  smaller fan-in would do is not argued (below).
- *The bound.* On K-05's range there is no loss, except at $m=3$. Part (d) gives
  $t(m)\le c(1+\log m)$, the bound that K-05 states for $H$, for every
  $m\ge\max(m_0,\log n_1)$ with $m=2$ or $m\ge4$. Part (b) gives
  $t(m)<c\log(2m+\log m)$ for every $m\ge\max(m_0,2,\frac12\log n_1)$. Section 3.4,
  "How (b) and (d) stand to each other", sets them side by side with their ranges.
  (Changed in run 3: runs 1 and 2 called the gap between (b) and K-05's bound the cost
  of the extension.) That gap, $c\log(1+\frac{\log m}{2m})$, comes from the choice
  $k^*=\lceil2m/\log m\rceil$ in (b). Its values: over the integers $m\ge2$ it is
  largest at $m=3$, $c\log(1+\frac{\log3}6)\approx0.338\,c$; at $m=2$ and $m=4$ it is
  $c\log\frac54\approx0.322\,c$; for $m\ge3$ it decreases, since $\frac{\ln x}x$
  decreases for $x>e$; it tends to 0. Part C of the script reports the largest value
  over $2\le m\le3000$, 0.3382 at $m=3$, in floating point.
- *Robust$^\sharp$ methods.* Nothing changes (Corollary M$^\sharp$).
- *K-04's route.* Corollary M$'$ (c), the bound on what K-04's route draws from a
  certificate of $H'(t)$, holds at every $N\ge128$ with
  $m_2(N)\ge\max(m_0,3,\frac12\log n_1)$. Nothing below restricts it.

**The count of part D, and what it measures.** It measures something narrower: at
which $N$ the fan-in condition of Lemma M$'$ holds at the pair $(m_2(N),k_2(N))$ itself.
At those $N$, Lemma M$'$, with the tree of Lemma U, applies directly to
$h_1\diamond\dots\diamond h_{k_2(N)}$ on $m_2(N)^{k_2(N)}$ bits (the condition
$n\ge n_1$ aside; other circuits are not considered). In N8's case the condition reads
$2^{m+\lceil\log k\rceil}\le m^k$; K-05's condition for the gate $h$ reads
$2^m\le m^k$. Both depend on $L=\lfloor\log N\rfloor$ only, since $m_2$ and $k_2$ do.
Under P2 the slack $\lfloor k\log m\rfloor-m$ is at most $\lceil\log L\rceil-1$, since
$m^k\le2^{L-1}$ and $m=L-\lceil\log L\rceil$; and $\lceil\log k\rceil$ is roughly
$\log L-\log\log L$, since $k>\frac{L-1}{\log L}-1$ (K-04 Lemma P2, item 4; "roughly" is
not made exact and nothing rests on it).
*Computed, by $L$* (part D2, added in run 3). For $7\le L\le20$ the condition for
$\sigma$ holds at $L\in\{7,15,16,17\}$; K-05's holds at every such $L$ except $L=14$.
For $21\le L\le400$ the condition for $\sigma$ holds at 103 of the 380 values of $L$,
K-05's at 360. For $1000\le L<3000$: at 477 and at 1919 of the 2000 values.
*Computed, by $N$* (part D). Over K-05's set of 1049590 values of $N$, K-05's condition
holds for 1033146 (as K-05's log says), the condition for $\sigma$ for 229813. The first
$N$ where $\sigma$ does not fit and $h$ does is $N=256$ ($m=5$, $k=3$:
$2^7=128>125=5^3$). These totals are weighted by the set: each $L\le19$ carries $2^L$
values of $N$, each $L$ from 20 to 399 carries 3, and $L=400$ carries 2 (part D2). Of
the 229813, 229504 come from the four values $L\in\{7,15,16,17\}$ and 309 from
$L\ge21$. So the ratio of the totals is a property of the chosen set, not a share of
all $N$; the counts by $L$ are the figures to read.
*What the count bears on.* It does not touch Corollary M$'$, which uses
$k^*=\lceil2m/\log m\rceil$, nor its part (c). (reading) It bears only on a version of
the target that asks for the pairs of P2 alone, as K-06, part 6 states one: some
$h_1,\dots,h_{k_2(N)}$ on $m_2(N)$ bits with
$\limsup_ND(h_1\diamond\dots\diamond h_{k_2(N)})/\log N=\infty$. That version asks
nothing at other pairs. So a method that certifies it need not certify $H'(t)$, and
Corollary M$'$ does not apply to it. Lemma M$'$ then applies directly only at the $N$
whose pair meets the condition, in the set or not (Section 5, item 1). It does not
bear on $H'(t)$.

**Not argued here.** Whether Lemma M$'$ holds with the plain fan-in condition
$m\le\ell(n)$ for one gate function per circuit. The script's part B shows only that the
tree of K-05's shape with gates for one function of fan-in $m$ (and its negation) does
not compute $h_1\diamond h_2$ for 120 of the 256 pairs on 2 bits (it does for 136),
$\mathrm{AND}\diamond\mathrm{XOR}$ among the 120; other circuits of small weighted
depth are not excluded. By part (d) the bound of Corollary M$'$ is already K-05's bound
for $H$ on K-05's range, except at $m=3$; I did not pursue the question.

## 5. What Corollary M$'$ says of methods for $H'$, and what it does not

Every sentence marked (reading) is my reading of the statements above.

*What it says.* (1) A depth lower-bound method that stays valid when gates for any one
function of fan-in at most $\lfloor\log n\rfloor$ are added to the circuits for a
function on $n$ bits, each such gate charged $c\log\log n$ in depth, with no bound on
the number of oracle gates or on their number per path (Definition R, N8's case),
certifies $H'(t)$ only if $t(m)\le c(1+\log m)$ for every $m\ge\max(m_0,\log n_1)$ with
$m=2$ or $m\ge4$ (Corollary M$'$ (d)), and $t(m)<c\log(2m+\log m)$ for every
$m\ge\max(m_0,2,\frac12\log n_1)$ (Corollary M$'$ (b)).
(2) A method that stays valid for gates of several functions in one circuit, with the
same fan-in and charge, certifies $H'(t)$ only if $t(m)\le c(1+\log m)$ for every
$m\ge\max(m_0,2,\log n_1)$: the same bound as for $H$ (Corollary M$^\sharp$). (3)
(reading) So the limit that K-05 proves for $H$ is not an artefact of the one function
at all levels. The working target $H'(t)$ with $t(m)/\log m\to\infty$, which the owner
fixed at gate E2-1, meets the same wall: on K-05's range, except at $m=3$, the bound
$c(1+\log m)$ that K-05 states for $H$ (Corollary M$'$ (d)). This holds as long as the
certificate is asked for every $k$, as $H'$ asks. (Changed in run 3: run 2 said "up to
a change of $c\log(1+\frac{\log m}{2m})$ in the bound".) The corollaries give an upper
bound on the rate that such a method can certify, with the constant $c$ of the charge;
no lower bound on what a robust method can certify is argued here.
(reading) For a version of the target that asks for the pairs of P2 alone, see item 1
below.

*What it does not say.* (1) It uses the certificate only at $k\in K'(m)$; in N8's case
the proof uses $k^*=\lceil2m/\log m\rceil$, and every $k\in K'(m)$ has
$m+\lceil\log k\rceil\le\lfloor k\log m\rfloor$, so $k\ge m/\log m$. A method that
proves $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$ only for smaller $k$ is not limited
by it. For a certificate of $H'(t)$, which asks for every $k$, Corollary M$'$ (c)
bounds what K-04's route draws at every $N\ge128$ with
$m_2(N)\ge\max(m_0,3,\frac12\log n_1)$. (reading) K-04's route uses one pair
$(m_2(N),k_2(N))$ per $N$. At that pair the fan-in condition of Lemma M$'$ holds in
N8's case iff $2^{m+\lceil\log k\rceil}\le m^k$ (the condition $n\ge n_1$ aside). It
depends on $L=\lfloor\log N\rfloor$ only. Computed (part D2): for $21\le L\le400$ it
holds at 103 of the 380 values of $L$, against 360 for the gate $h$ of K-05's Lemma M;
for $7\le L\le20$ at $L\in\{7,15,16,17\}$, against every $L$ but 14 (Section 4). Where
it fails, Lemma M$'$ says nothing directly about the bound that a method robust in N8's
case gives for $h_1\diamond\dots\diamond h_{k_2(N)}$ on $m_2(N)$ bits. (reading) This
matters only for a version of the target that asks for the pairs of P2 alone, such as
the one of K-06, part 6
($\limsup_ND(h_1\diamond\dots\diamond h_{k_2(N)})/\log N=\infty$). A method that
certifies that version need not certify $H'(t)$, so Corollary M$'$ does not apply to
it. Lemma M$'$ applies directly at fewer values of $L$ than K-05's Lemma M does for the
same version with one function. For robust$^\sharp$ methods, Lemma M$^\sharp$ applies
at the same values as K-05's Lemma M. Whether a method robust in N8's case can certify
that version where the condition fails is not argued here.
(2) It says nothing on $\mu(T_N)$,
for the reason K-05 gives for $H$ (its item 3): whether a method robust in N8's case can
have $\mu(T_N)=\omega(\log N)$ is not argued; $T_N$ reads its tables as inputs, and the
limit is about the composed functions with the tables fixed. (3) It is a limit on
certifying $H'(t)$, and on the bound that K-04's route draws from such a certificate
(part (c)); it is not a limit on $D(T_N)$, nor on $D(h_1\diamond\dots\diamond h_k)$.
(4) (reading) It says nothing on methods that are not robust in the sense of Definition
R: a method that fails when oracle gates of fan-in $\lfloor\log n\rfloor$ are added is
not limited by it. K-05, Section 4.2, records that none of the bounds of the sheets is
stated to survive such gates in the fan-in-2 depth model; it records no bound stated to
fail either, except the rows marked "no" there, none of which is in that model.
(5) It does not compare the gate $\sigma$ with the charge: $\sigma$ has fan-in
$m+\lceil\log k\rceil$ and is charged $w(n)$ as every oracle gate is (Definition R); a
charge that grows with the fan-in, such as $\lceil\log(\text{fan-in})\rceil$, is not
Definition R and is not treated here.

## 6. Sanity checks

Script `checks/K-37_selector_tree.py`, log `checks/K-37_selector_tree.log`, run through
the memory watch. Parts:
- **A.** Lemma T0 and Lemma U on small cases: for $m=2$, every tuple with $k=1,2,3$
  ($16$, $256$, $4096$ tuples); for $m=3$, $k=2$, 3000 random pairs; for $m=3$, $k=3$,
  200 random triples. The script builds the $\sigma$-circuit of Lemma U as a list of
  gates with constant leaves, evaluates it on every input (on 2000 random inputs for
  $m=k=3$), compares it with the recursive definition of K-04, 1.2, and checks the
  number of oracle gates, the largest and least number of oracle gates on a path from a
  variable leaf ($k$ and $k$), and the largest number on any path ($k$).
- **B.** The step that fails as written: for $m=2$, $k=2$, every pair $(h_1,h_2)$, is
  $h_1\diamond h_2$ computed by the tree of K-05's shape with gates for one function $g$
  on 2 bits (each node a $g$- or $\bar g$-gate, each leaf a literal of its own variable)?
- **C.** The arithmetic of Corollary M$'$ (b) for $2\le m\le3000$, in integers.
- **D.** Under P2, for $N\in[128,2^{20}]$, $N=2^{20}+1$ and $N=2^j-1,2^j,2^j+1$ for
  $21\le j\le400$ (the set of K-05, 1049590 values): the number of $N$ with $2^m\le m^k$
  (the condition of K-05; K-05's log gives 1033146) and with
  $2^{m+\lceil\log k\rceil}\le m^k$ (the condition here).
- **D2** (added in run 3). The same two conditions by $L=\lfloor\log N\rfloor$: the
  weight of each $L$ in the set; the $L$ in $[7,20]$ where each holds; how much of the
  count of D comes from which $L$; the number of $L$ in $[21,400]$ and in $[1000,3000)$
  where each holds.
- **E** (added in run 3). Corollary M$'$ (d) in exact integers: for $4\le m\le3000$,
  $k_m\le m\le2^{\lceil\log m\rceil}$, the fan-in condition, $m^{k_m}\ge2^m$,
  $m^{k_m}\le4^m$, and $2m^2\le2^m$ from $m=7$; the cases $m=2$ and $m=3$; and the
  number of $m\in[2,3000]$ where the least elements of $K'(m)$ and $K(m)$ agree.

**Results** (log `checks/K-37_selector_tree.log`; rerun in run 3: 11.9 s; peak
0.11 GB under the memory watch; every line of the log of run 1 is reproduced, except
the time and the peak):
- A: all assertions hold. $k=1$ is the degenerate case: $b=0$, $\sigma=h_1$, one gate.
  $k=2$, $m=2$, all 256 pairs: $\sigma$ on 3 bits, 3 gates, 2 on every path from a
  variable. $k=3$, $m=2$, all 4096 triples: $\sigma$ on 4 bits, 7 gates. Also $k=5$
  ($b=3$, with unused codes) on random tuples.
- B: such trees compute 136 functions on 4 bits; $h_1\diamond h_2$ is among them for 136
  of the 256 pairs; $\mathrm{AND}\diamond\mathrm{XOR}$ is not. So the step "the tree is an
  $h$-circuit" fails as written for distinct functions (for this shape of circuit only).
- C: all integer assertions hold for $2\le m\le3000$: $k^*\le2m$, $k^*\le2^m$,
  $2^{m+\lceil\log k^*\rceil}\le m^{k^*}$, $16\le m^{k^*}<4^m\,m$. The largest value of
  $\log(2m+\log m)-(1+\log m)$ in the range is 0.338, at $m=3$ (floating point, reported
  only, not used).
- D: 1049590 values of $N$; K-05's condition holds for 1033146 (the count of K-05's log,
  reproduced by an independent implementation of P2); the condition for $\sigma$ holds
  for 229813. It fails for $L=\lfloor\log N\rfloor\in\{8,\dots,14,18,19,20\}$ and for
  most $L\le400$ above (the list is in the log).
- D2: weights $2^L$ for $7\le L\le19$, 3 for $20\le L\le399$, 2 for $L=400$. For
  $7\le L\le20$ the condition for $\sigma$ holds at $L\in\{7,15,16,17\}$, K-05's at
  every $L$ but 14. Of the 229813, 229504 come from $L\in\{7,15,16,17\}$, 309 from
  $L\ge21$. For $21\le L\le400$: 103 and 360 of 380 values of $L$; for
  $1000\le L<3000$: 477 and 1919 of 2000.
- E: all assertions hold. $k_m=3,4,4$ at $m=4,5,6$, with $m^{k_m}=64,625,1296$ and
  fan-in $6\le6$, $7\le9$, $8\le10$. At $m=2$, $k=4$ fits ($4\le4$). At $m=3$, $k=1,2,3$
  do not fit and $3^4=81>64$. The least elements of $K'(m)$ and $K(m)$ agree for 860 of
  the values $2\le m\le3000$.

## 7. What is in print

This run makes no search. From the audited sheet `notes/k/K-05-prior-art.md` (passed
its third audit; Table A is the scout's comparison, status derived), row A4, for N8's
consequence. Among its nearest statements the sheet lists, in its words: "(a) Chen and
others, Sect. 1.3, pp. 25:7 to 25:8 (M-06 1.2): methods that handle oracles of small
fan-in "regardless of the function computed by these oracles" cannot prove the bounds
A1 to D1, since oracle circuits for those problems exist"; "(b) Pich, abstract, Thm
3.13, p. 28"; and "(h) Chen and others, p. 25:10 (page image): the wire bound
$\mathrm{Parity}_n\notin\mathsf{TC}^0_d[n^{1+c^{-d}}]$ [28] "cannot be extended to
circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large
enough depth $d$", because the oracle circuits of [3, 14] (row A2 (b)) exist". The
sheet's comparison: "The logical form of (a), (b) and (h) is the form of N8's
consequence: a method that is valid in the oracle model cannot prove a bound that the
oracle model beats. (h) is the nearest in kind". Its verdict: "No source found that
states the consequence for depth methods and $H(t)$, after a search under: S1 to S5; T2
to T4, T8, T9; K-04 search Q13 to Q15." Row A5 quotes M-06, Section 1: "There is no
formal definition of 'the locality barrier'". K-05, 4.3, records from M-06, 1.1, that
in Definition 11 of Chen and others the oracle circuits "compute $L$ for some language
$\mathcal O$"; K-05, 4.1, Remark 2, reads this as "one language $\mathcal O$, so one
function per fan-in".
For $H'(t)$, for distinct functions per level, and for the selector of Lemma U: not
searched in this run.

## 8. Verdict table

| Statement | Place | Status |
| --- | --- | --- |
| Definitions of $H$, $H'$, $D$, $D_{h,w}$, $D^{q,a}_{h,w}$, Definition R, N8's case, "certifies $H(t)$" | 1.2 to 1.5 | taken from K-04 and K-05 (definitions; K-05's Definition R is in the table of its ruling) |
| $D^{q,a}_{\{h_j\},w}$, Definition R$^\sharp$, "certifies $H'(t)$" | 1.4, 1.5 | definitions of this note |
| The oracle form of $H'$ is not needed | 2 | derived |
| The line-by-line table | 3.1 | derived |
| Lemma T0 | 3.2 | derived |
| Lemma U | 3.2 | derived; computed on small cases once rerun (part A) |
| Lemma M$'$ | 3.3 | derived (from Lemma U and K-05's Definition R) |
| Lemma M$^\sharp$ | 3.3 | derived |
| Corollary M$'$ (a), (b), (c) | 3.4 | derived; (b) arithmetic computed once rerun (part C); (c) uses K-04 Lemma 2 and Lemma P2 items 1 and 2, proved (`ledger/2026-12-09-K-04-chair-2.md`) |
| Corollary M$'$ (d), added in run 3: $t(m)\le c(1+\log m)$ for $m\ge\max(m_0,\log n_1)$, $m=2$ or $m\ge4$; $t(m)<c\log(m+2\log m+1)$ for $m\ge\max(m_0,4,\log n_1)$ | 3.4 | derived; $m=4,5,6$ and the arithmetic for $4\le m\le3000$ computed once rerun (part E) |
| Remark on $m=3$, added in run 3: $W'(3)>c(1+\log3)$ in N8's case | 3.4 | derived; computed once rerun (part E) |
| How (b) and (d) stand to each other, and against K-05's bound for $H$, added in run 3 | 3.4 | derived; the count 860 computed once rerun (part E) |
| Corollary M$^\sharp$ | 3.4 | derived; (b) rests on the arithmetic of K-05's Corollary M (b), proved (`ledger/2026-12-09-K-05-chair-2.md`) |
| One step fails as written and is replaced by Lemma U; what this proof needs beyond the proof for $H$; what the count of part D measures | 4 | derived; the counts under P2 computed once rerun (parts D, D2) |
| Part B: the one-function tree of K-05's shape misses $\mathrm{AND}\diamond\mathrm{XOR}$; 136 of 256 pairs | 6 | computed once rerun |
| Whether Lemma M$'$ holds with fan-in $m$ for one gate function | 4 | not argued |
| What the limit says and does not say | 5 | derived; the sentences marked (reading) are readings |
| What is in print | 7 | quoted from an audited sheet; nothing searched |

**Not verified.** (1) My reading of "the same definition" for $D_{\{h_i\},w}$ in K-05,
1.1 (gates for $\bar h_j$ included). It matters only for the sentence "robust$^\sharp$
implies robust" in 1.5, which no proof uses. Lemma M$^\sharp$ and Corollary M$^\sharp$
use $h_j$-gates only and the definitions of this note. (Changed in run 3: run 2 said
that Corollary M$^\sharp$ uses the reading.) (2) My reading of the owner's grades in 1.5. (3) The unfolding of K-04, 1.2 is a
description in a definitions section; I proved it as Lemma T0 rather than cite it.
(4) Part D of the script reimplements P2; its first count is checked against K-05's
log, not against K-04's script.
