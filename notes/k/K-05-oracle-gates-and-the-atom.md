# K-05. Oracle gates, what the cubic bound charges for, and the atom (seeds N8, N9)

Builder run 1 of 9 Dec 2026, run 241, branch `run/241-K-05`. Repaired in builder run 2
of 9 Dec 2026, run 246, branch `run/246-K-05`, after the first audit
(`ledger/2026-12-09-K-05-auditor-4.md`, verdict fail: defects M1, M2, m1 to m7). Every
change of run 2 is marked "run 2" at its place. Every statement argued
here has the status **derived** (argued here, not audited). The two scripts in
`checks/` have the status **computed** once an auditor reruns them. Nothing here is
built on a seed of `e2/STATE.md`: N8 and N9 are checked, not used.

**What this note builds on, with status.**
- `notes/k/K-04-composition-form.md` (K-04): **proved** for the numbered statements
  listed in `ledger/2026-12-09-K-04-chair-2.md`. Used: Section 1.1 (circuits, $D$),
  Lemma 0, Lemma R, Lemma S, Lemma A, Section 1.3 ($T_{m,k}$), Section 1.4 (P2),
  Section 1.5 ($H(t)$, $H'(t)$), Lemma 2, Lemma P2, Theorem 4 items 1 and 3, Prop. 5,
  Lemma 6 (with a step of its proof, 6b), Lemma 7. Lemma 1U is a sketch and is not used.
- Audited sheets, **sourced**, version read as each names it: K-02
  (`notes/k/K-02-karchmer-raz-wigderson-1995.md`), K-03a, K-03b
  (`notes/k/K-03a-composition-table-part-1.md`, `notes/k/K-03b-composition-table-part-2.md`),
  M-06 (`notes/m/M-06-chen-et-al-2022-locality.md`, on `main`; read there), M-01.
- The scout's note `notes/k/K-05-prior-art.md` (K-05-PA), passed its third audit
  (`ledger/2026-12-09-K-05-auditor-3.md`, two minor defects n5, n6, both in row B1). Its
  Section 2 is **sourced**; Section 2.6 (Laplante, Lee, Szegedy) is **sourced (version
  read: the preprint)**, arXiv quant-ph/0501057 v2, and every use below carries that
  status. Its Tables A, B and Section 5.3 are the scout's comparison and inference,
  **derived**; I take leads from them and prove what I use.

Where a sheet records a statement, I cite the source's number and page as the sheet
gives them, and the sheet. I did not open the sources. Logarithms are base 2.

## 0. Verdicts, claim by claim

| Seed part | Verdict | Where |
| --- | --- | --- |
| N8, model | made exact: $D_{h,w}$, gates for $h$ and $\neg h$, additive charge $w$ | 1.1 |
| N8, "$h^{\diamond k}$ has depth $kw$" | **corrected**: at most $kw$; at least $k\log m$ when $h$ depends on all its variables and $w\ge\log m$; can be less than $kw$ | Lemma O1 |
| N8, "$w=\lceil\log m\rceil$, the depth of an AND of $m$ bits" | **confirmed**: $D(\mathrm{AND}_m)=\lceil\log m\rceil$ | Lemma O2 (c) |
| N8, "this is $\log(m^k)\le\log N$" | **corrected**: true for the charge $w=\log m$; for $w=\lceil\log m\rceil$ the charge sum $kw=k\lceil\log m\rceil$ (the upper bound of Lemma O1 a) is $<(1+\frac1{\log m})\log N$ under P2, and exceeds $\log N$ for some $N$ (first $N=256$). For the depth $D_{h,w}(h^{\diamond k})$ itself only $k\log m\le D_{h,w}(h^{\diamond k})\le kw$ is derived (Lemma O1 c); whether it exceeds $\log N$ is not determined (changed in run 2; first audit, minor m4) | Lemma O3; `checks/K-05_oracle_depth.py` |
| N8, reading of $H(t)$ | **corrected**: "a hardest function" is not needed; exact form with all quantifiers | Lemma O4 |
| N8, consequence for methods | **corrected**, derived in an exact form (run 2; run 1's form was degenerate, first audit, defect M1): with gate fan-in at most $\lfloor\log n\rfloor$ and charge $c\log\log n$ for functions on $n$ bits (Definition R), a method robust against gates for one function at a time certifies $H(t)$ only if $t(m)\le c(1+\log m)$ for large $m$; the definition does not bound every robust method by $O(\log n)$ (Lemma R0); nothing is derived on $\mu(T_N)$ | Def. R, Lemma R0, Lemma M, Cor. M |
| N8, audit line "the formal definition of the locality barrier (M-06)" | **corrected**: M-06 records that the paper has no formal definition of the barrier; the nearest formal object, Def. 11, has no depth charge | 4.3 |
| "Equivalence with S-K" | made exact and **derived**: $\exists t\,[t(m)/\log m\to\infty\wedge H(t)]$ iff $\exists\rho\,[\rho\to\infty\wedge O(\rho)]$ | Lemma N, Prop. E |
| N9, sentence 1 | part 1.1 confirmed (K-03a); part 1.2 **corrected**: the bound charges $\log L(h)-O(1)$ in depth for the outer level, by counting, beyond $D(\oplus_m)$ (Ta-1 reading) | Lemma C, Section 6 |
| N9, sentences 2 to 4 | as K-03a 5.3: corrected, confirmed, corrected | Section 6 |
| N9, sentence 5 (no bound with $g$ random or a composition) | **refuted as written**, for $g$ random and for $g$ a composition (run 2): every non-constant $g$ with $D(g)\le D(h)-\omega(\log m)$ gets a derived gain $\omega(\log m)$ (Lemma T$'$), e.g. $g$ random on $\lfloor m/2\rfloor$ bits or $\oplus_a^{\diamond j}$ with $a^j\le2^{m/3}$; inner parity of every size gets $\log L(h)-O(1)$ (Lemma C, Ta-1 reading). **Corrected** form: these two cases; none derived when $D(g)\ge D(h)-O(\log m)$ and $g$ is not a parity; no source found for $g$ random on $m'\ge m$ bits or $g$ an iterate of a hard function | Lemma T$'$, Lemma C, Cor. C, Section 6 |
| N9, sentence 6 (the atom) | **corrected**: the existential two-level case is trivial; a case the sheets leave open is two independent random levels, stated exactly; nothing beyond gain 0 is derived here or recorded in the sheets; "first" is not supported by any sheet | Section 7 |
| N9, audit line (adversary bounds) | sumPI and ADV: per-level limit **derived** from sourced ingredients except one definition; $\mathrm{ADV}^\pm$: one ingredient has no source in the sheets; maxPI: no composition statement | Section 8 |

## 1. The oracle-gate model

### 1.1 Definition

Fix $m\ge1$, a function $h\colon\{0,1\}^m\to\{0,1\}$ and a real number $w\ge0$, the
**charge**. An **$h$-circuit** on variables $z_1,\dots,z_n$ is a finite directed acyclic
graph whose leaves are labelled by literals $z_i,\neg z_i$ or constants $0,1$, and whose
other nodes are gates of four kinds: $\wedge$, $\vee$ of fan-in 2; $h$-gates and
$\bar h$-gates of fan-in $m$, with ordered inputs $u_1,\dots,u_m$, computing
$h(u_1,\dots,u_m)$ and $\neg h(u_1,\dots,u_m)$. One node is the output. Fan-out is
unbounded. Negations stand only at the leaves, as in K-04, 1.1; the $\bar h$-gates take
the place that a NOT after an oracle gate has in other conventions.

**Weighted depth.** A leaf has weighted depth 0. A gate $v$ has weighted depth
$c(v)+\max_u\mathrm{wd}(u)$ over its inputs $u$, with $c(v)=1$ for $\wedge,\vee$ and
$c(v)=w$ for $h$- and $\bar h$-gates. The weighted depth of the circuit is that of its
output; equivalently, the largest sum of charges along a path from a leaf to the output.
$$D_{h,w}(f)=\min\{\text{weighted depth of an $h$-circuit computing $f$}\}.$$
**Size**, where mentioned: the number of gates, every gate counted 1. No statement below
uses size. Non-uniform throughout. The same definition with gates for several functions
$h_1,\dots,h_k$ of fan-in $m$, each charged $w$, is written $D_{\{h_i\},w}$.

**Lemma O0.** For every $h$ on $m$ bits, $w\ge0$, and Boolean $f$:
(a) $D_{h,w}(f)\le D(f)$; (b) $D_{h,w}(f)\le D_{h,w'}(f)$ if $w\le w'$;
(c) if $w\ge D(h)$ then $D_{h,w}(f)=D(f)$;
(d) $D_{h,w}(\neg f)=D_{h,w}(f)$, and every $f$ has an $h$-circuit of weighted depth
$D_{h,w}(f)$ in which each node $v$ has a partner node computing $\neg v$ with weighted
depth at most that of $v$;
(e) fixing variables of $f$ to constants does not increase $D_{h,w}$.

*Proof.* (a) A circuit of 1.1 of K-04 is an $h$-circuit without $h$-gates. (b) Every
path sum grows with $w$. (d) Two rails, as in K-04 Lemma 0b: leaves give the literal
pair; $v=a\wedge b$ gives $v^+=a^+\wedge b^+$, $v^-=a^-\vee b^-$, dually for $\vee$;
$v=h(a_1,\dots,a_m)$ gives $v^+=h(a_1^+,\dots,a_m^+)$, $v^-=\bar h(a_1^+,\dots,a_m^+)$,
and symmetrically for $\bar h$-gates. By induction $v^\pm$ have weighted depth at most
that of $v$. The output's partner computes $\neg f$; by symmetry equality.
(c) $D_{h,w}(f)\ge D(f)$: take a two-rail circuit by (d). Replace each $h$-gate on inputs $u_i$ by a copy
of a circuit of depth $D(h)$ for $h$ whose leaves $y_i,\neg y_i$ are the nodes
$u_i^+,u_i^-$; each $\bar h$-gate by the dual copy (K-04 Lemma 0d). On every path a charge
$w$ is replaced by at most $D(h)\le w$. The result has no $h$-gates. With (a), equality.
(e) As K-04 Lemma R. $\square$

So an $h$-gate changes anything only when $w<D(h)$.

### 1.2 Lower bounds by counting variables

A function **depends on** $z_i$ if some two inputs that differ only at $z_i$ get
different values. $r(f)$ is the number of variables $f$ depends on.

**Lemma O2.** Let $h$ be on $m$ bits and $w\ge\log m$ (real). (a) In every $h$-circuit,
the function computed at a node of weighted depth $d$ depends on at most $2^d$
variables. (b) Hence $D_{h,w}(f)\ge\log r(f)$ for every $f$ with $r(f)\ge1$, and
$D(f)\ge\log r(f)$. (c) $D(\mathrm{AND}_m)=\lceil\log m\rceil$ for every $m\ge1$.

*Proof.* (a) Induction over the circuit. A leaf depends on at most $1=2^0$ variable. A
fan-in-2 gate of weighted depth $d$ has inputs of weighted depth at most $d-1$; its
function depends on at most $2\cdot2^{d-1}=2^d$ variables. An $h$- or $\bar h$-gate of
weighted depth $d$ has inputs of weighted depth at most $d-w$; at most
$m\cdot2^{d-w}\le2^d$, since $m\le2^w$. (b) From (a); for $D$, take a circuit without
$h$-gates. (c) $\ge$: (b) with $r=m$, and $D$ is an integer. $\le$: a balanced tree of
$\wedge$ gates. $\square$

### 1.3 The conventions in print, beside this one

From K-05-PA, Section 2.17 (sourced, each with its source as recorded there) and M-06,
Section 6 (sourced). "Reading" marks a reading of the sheet's scout, as the sheet marks
it.

| Source, place (as recorded) | Depth charge of an oracle gate | Size charge |
| --- | --- | --- |
| Allender, Koucký, Def. 3.2, p. 14:12; fn. 3, p. 14:10 (K-05-PA 2.10) | 1 ("each oracle gate is considered to have depth 1") | wires, those into oracle gates included |
| Cook 1985, Wilson 1990, as reported by Allender, Koucký fn. 3 and Aehlig, Cook, Nguyen pp. 2, 4 (K-05-PA 2.3, 2.10) | the logarithm of the fan-in; "contributes $\log(m)$ to the depths of its parents"; whether rounded: not determined (Cook and Wilson not opened) | not stated in the pages read |
| Pich, Sect. 2, p. 11; Thm 3.13, p. 28 (K-05-PA 2.1) | depth counts edges; an oracle adds 1 (reading) | 1 per gate (reading) |
| Chen and others, Def. 11, p. 25:13 (M-06 1.1) | not stated in the source | not stated in the source |
| Chen and others, $\mathsf{AC}^0_d[O_1,\dots,O_d]$, Prop. 40, Lemma 42, Thm 53 (M-06 1.4) | one level per oracle gate (reading) | polynomial size; per gate not stated |
| Chen and others, oracle formulas, $\mathrm{SIZE}_t$, p. 25:39 (M-06 6) | no depth used | an oracle of fan-in $\beta$ multiplies the sizes below it by $\beta^{t-1}$, $t=3$ in Thm 60 |
| Hrubeš, Rao, pp. 381 to 382 (K-05-PA 2.4) | none used | 1 per gate |
| Aehlig, Cook, Nguyen, Thm 14, p. 10 (K-05-PA 2.3) | 1 level per gate | gates, size $<2^n$ (reading) |

**Which convention N8 uses** (my reading of N8's text). N8 charges each $h$-gate a depth
$w$ in a fan-in-2 circuit, additively along paths, as $D_{h,w}$ does; its case of
interest is $w=\lceil\log m\rceil=D(\mathrm{AND}_m)$ (Lemma O2c). That is the Cook and
Wilson charge as Allender, Koucký and Aehlig, Cook, Nguyen report it, with a ceiling
added; with $w=\log m$ it is that charge as reported. It is not the charge 1 of Allender,
Koucký, Pich, or the level counts of Chen and others, and Def. 11 states no charge. N8
uses one fixed function $h$ for all oracle gates, where the oracle models above use a
language (one function per input length).

## 2. The claims of N8

**Lemma O1 (the depth of $h^{\diamond k}$).** For all $m\ge1$, $h$ on $m$ bits, $k\ge1$,
$w\ge0$:
(a) $D_{h,w}(h^{\diamond k})\le kw$;
(b) if $h$ depends on all $m$ variables and $w\ge\log m$, then
$D_{h,w}(h^{\diamond k})\ge k\log m$;
(c) with $w=\lceil\log m\rceil$ and $h$ depending on all variables:
$k\log m\le D_{h,w}(h^{\diamond k})\le k\lceil\log m\rceil$. For $m$ a power of 2 the
two ends coincide. The upper end is not always the value. Example: $h=\mathrm{AND}_3$,
$k=3$: $D_{h,2}(h^{\diamond3})\le D(\mathrm{AND}_{27})=5<6=3\lceil\log3\rceil$.

*Proof.* (a) The complete $m$-ary tree of height $k$ (K-04, 1.2) with an $h$-gate at
every inner node and $x_w$ at the leaf $w$: every leaf-to-root path meets $k$ gates.
(b) $h^{\diamond k}$ depends on all $m^k$ variables. Since $h$ depends on a variable, $h$
and every $h^{\diamond j}$ are non-constant (induction), so every subtree function takes
both values. Fix a leaf $w$ and the path from the root to it. For each inner node $u$ on
the path, $h$ depends on the input that comes from the path child; choose values of the
other inputs of $u$ under which $h$ is a non-constant function of that input, and fix the
leaves of each off-path child of $u$ so that the child takes the chosen value. Then, from
the bottom up, every node on the path computes $x_w$ or $\neg x_w$. Lemma O2b.
(c) From (a), (b). The example: $h^{\diamond3}=\mathrm{AND}_{27}$ (associativity of
$\wedge$), Lemma O0a and Lemma O2c ($\lceil\log27\rceil=5$). $\square$

**Lemma O3 (against $\log N$).** (a) For all $m\ge1$, $k\ge1$:
$k\lceil\log m\rceil<k\log m+k$, and $k\log m=\log(m^k)$.
(b) Under P2 (K-04, 1.4), for every $N\ge128$, with $m=m_2(N)$, $k=k_2(N)$, $L=\lfloor\log N\rfloor$:
$$k\log m\le L-1<\log N,\qquad k\lceil\log m\rceil<\Big(1+\frac1{\log m}\Big)(L-1)<\Big(1+\frac1{\log m}\Big)\log N .$$
(b$'$) Under P1, for every $N\ge16$, with $\ell=\log N$, $\lambda=\log\ell$:
$k\log m\le\ell-\lambda$ and $k\lceil\log m\rceil<\ell-\lambda+\frac\ell\lambda-1$.
(c) $k\lceil\log m\rceil>\log N$ for some $N$ in the range of P2; the first is $N=256$
($L=8$, $m=5$, $k=3$, $k\lceil\log m\rceil=9$).

*Proof.* (a) $\lceil x\rceil<x+1$. (b) $m^k\le2^{L-1}$ (K-04 Lemma P2, item 2), so
$k\log m\le L-1$ and $k\le\frac{L-1}{\log m}$; then (a). $L\le\log N$. (b$'$)
$m^k\le N/\ell$ (K-04 Lemma P1, item 2) and $k\le\frac\ell\lambda-1$; then (a). (c)
Computed. $\square$

*Computed* (counts corrected in run 2; first audit, minor m2). `checks/K-05_oracle_depth.py`
checks (b) and counts the cases of (c) for every $N\in[128,2^{20}]$ and for
$N=2^j-1,2^j,2^j+1$ above $2^{20}$, $j\le400$, each $N$ once; integer comparisons except
the last inequality of (b), which is checked in floating point with a printed margin
(smallest margin 5.68). Log `checks/K-05_oracle_depth.log`: 33884 distinct values of $N$
with $k\lceil\log m\rceil>\log N$, of which 33024 in $[128,2^{20}]$ and 860 above. The
largest ratio $k\lceil\log m\rceil/\log N$ is 1.125 on $[128,2^{20}]$ (at $N=2^8$) and
1.1364 among the values above $2^{20}$ (at $N=2^{22}$). Run 1 counted 6 values twice
(33890) and gave 1.1364 as if in $[128,2^{20}]$. Since $m_2(N)\to\infty$, the ratio is
$1+o(1)$ by (b).

*Against N8.* "This is $\log(m^k)\le\log N$" holds for the charge $w=\log m$: then
$kw=\log(m^k)\le L-1$. For $w=\lceil\log m\rceil$ it is false as written (c); the
corrected statement is (b).

**Lemma O4 (the reading of $H(t)$).** Assume $H(t)$ with threshold $m_0$, and
$t(m)/\log m\to\infty$. For every $C>0$ there is $m_C$ such that for every
$m\ge\max(m_0,m_C,2)$, the function $h$ that $H(t)$ gives for $m$ satisfies, for every
$k\ge1$:
$$D(h^{\diamond k})\ \ge\ k\,t(m)\ \ge\ C\,k\,D(\mathrm{AND}_m)\ \ge\ C\,D_{h,D(\mathrm{AND}_m)}(h^{\diamond k}).$$

*Proof.* Choose $m_C$ with $t(m)\ge2C\log m$ for $m\ge m_C$. For $m\ge2$,
$\lceil\log m\rceil\le2\log m$, so $t(m)\ge C\lceil\log m\rceil=C\,D(\mathrm{AND}_m)$
(Lemma O2c). The last step is Lemma O1a with $w=D(\mathrm{AND}_m)$. $\square$

*Against N8.* N8 says "a hardest function of $m$ bits". $H(t)$ is about some $h$ for
each $m$, not a hardest one (as K-04 Lemma 7 already notes). With that change, N8's
sentence is Lemma O4: the iterate of $h$ costs more than $C$ times what it costs with
$h$-gates priced as an AND of $m$ bits, for every $C$, uniformly in $k$, for all large $m$.

## 3. The equivalence with S-K

"S-K" is taken from K-04: the hypothesis of K-04 Theorem 4 in the form with $H$,
$$\mathrm{(SK)}\qquad \exists t\colon\mathbb N\to\mathbb N\ \big[\,t(m)/\log m\to\infty\ \wedge\ H(t)\,\big],$$
which gives $D(T_N)=\omega(\log N)$ and $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$
(K-04 Theorem 4, items 1 and 3). For $\rho\colon\mathbb N\to\mathbb R_{>0}$ and
$w_m=\lceil\log m\rceil$ define

- **$O(\rho)$**: there is $m_0$ such that for every $m\ge m_0$ there is $h$ on $m$ bits
  that depends on all $m$ variables and has
  $D(h^{\diamond k})\ge\rho(m)\,D_{h,w_m}(h^{\diamond k})$ for every $k\ge1$;
- **(SK$'$)**: $\exists\rho\,[\rho(m)\to\infty\wedge O(\rho)]$.

**Lemma N (a witness that depends on all variables).** Let $m\ge1$, $h$ on $m$ bits,
$k\ge1$, and suppose $h$ is not constant. Let $S$ be the set of variables $h$ depends on,
and $h'(x)=h(x)\wedge\bigwedge_{j\notin S}x_j$. Then $h'$ depends on all $m$ variables,
and $D(h'^{\diamond k})\ge D(h^{\diamond k})$.

*Proof.* Write $h(x)=h_S(x_S)$. Dependence: for $j\in S$, set $x_j=1$ for $j\notin S$;
then $h'=h_S$, which depends on $x_j$. For $j\notin S$: $h_S$ takes the value 1 somewhere
($h$ not constant); there $h'$ equals $x_j$ when the other variables outside $S$ are 1.
Depth: every $h'^{\diamond i}$ ($i\ge0$) is non-constant, hence takes the value 1 on some
input $e_i$ ($h'^{\diamond0}$ is the identity on one bit, $e_0=1$). Restrict
$h'^{\diamond k}$: for every inner node $u$ of the tree (K-04, 1.2) reached from the root
through children with index in $S$, and every child $uj$ with $j\notin S$, fix the leaves
below $uj$ to $e_{k-|u|-1}$. By induction on the height, every node $u$ reached through
indices in $S$ then computes $h_S^{\diamond(k-|u|)}$ of the leaves below it with all
indices in $S$, because $h'(y)=h_S(y_S)$ when $y_j=1$ for $j\notin S$. Likewise
$h^{\diamond k}$ depends only on the leaves in $S^k$ and equals $h_S^{\diamond k}$ there.
So the restriction of $h'^{\diamond k}$ is $h^{\diamond k}$ up to dummy variables. Lemma R
and Lemma 0d of K-04. $\square$

*Computed.* `checks/K-05_constructions.py`, part (A): for $m=3$, all 36 functions $h$ with
$1\le r(h)\le2$, $k=2,3$: $h'$ depends on all variables, and the restriction equals
$h^{\diamond k}$ on 300 random inputs each. Log `checks/K-05_constructions.log`.

**Proposition E.** Let $t\colon\mathbb N\to\mathbb N$ and $\rho\colon\mathbb N\to\mathbb R_{>0}$.
(a) If $H(t)$ holds with threshold $m_0$, and $t(m)\ge1$ for every $m\ge m_0'$, then
$O(\rho)$ holds with threshold $\max(m_0,m_0',2)$ and $\rho(m)=t(m)/\lceil\log m\rceil$
for those $m$.
(b) If $O(\rho)$ holds with threshold $m_0$, then $H(t)$ holds with
$t(m)=\lfloor\rho(m)\log m\rfloor$ and threshold $\max(m_0,2)$.
(c) (SK) $\iff$ (SK$'$). More precisely: $t(m)\ge C\log m$ for large $m$ gives
$\rho(m)\ge C\log m/\lceil\log m\rceil\ge C/(1+\frac1{\log m})$; and $\rho(m)\ge C$
gives $t(m)\ge\lfloor C\log m\rfloor$.

*Proof.* (a) Let $h$ be given by $H(t)$; $D(h)\ge t(m)\ge1$, so $h$ is not constant. By
Lemma N, $h'$ depends on all variables and $D(h'^{\diamond k})\ge D(h^{\diamond k})\ge
k\,t(m)$. By Lemma O1a, $D_{h',w_m}(h'^{\diamond k})\le kw_m$. So
$D(h'^{\diamond k})\ge\frac{t(m)}{w_m}D_{h',w_m}(h'^{\diamond k})$.
(b) Let $h$ be given by $O(\rho)$. By Lemma O1b ($w_m\ge\log m$),
$D_{h,w_m}(h^{\diamond k})\ge k\log m$. So $D(h^{\diamond k})\ge k\rho(m)\log m\ge
k\lfloor\rho(m)\log m\rfloor$.
(c) ($\Rightarrow$) $t(m)\ge1$ for large $m$ since $t(m)/\log m\to\infty$; by (a),
$\rho(m)=t(m)/\lceil\log m\rceil\ge t(m)/(2\log m)\to\infty$; values of $\rho$ below the
threshold are irrelevant. ($\Leftarrow$) By (b), $t(m)\ge\rho(m)\log m-1$, so
$t(m)/\log m\to\infty$. The constants: $\lceil\log m\rceil<\log m+1$. $\square$

**Remarks.** (1) *The version with distinct functions per level* (argument written out
in run 2; run 1 marked it derived without one: first audit, minor m6). Let $O'(\rho)$
say: there is $m_0$ such that for every $m\ge m_0$ and every $k\ge1$ there are
$h_1,\dots,h_k$ on $m$ bits, each depending on all $m$ variables, with
$D(h_1\diamond\dots\diamond h_k)\ge\rho(m)\,D_{\{h_i\},w_m}(h_1\diamond\dots\diamond h_k)$.
*Claim:* $\exists t\,[t(m)/\log m\to\infty\wedge H'(t)]$ iff
$\exists\rho\,[\rho(m)\to\infty\wedge O'(\rho)]$, with the constants of Prop. E.
*Argument.* (N$'$) Let $h_1,\dots,h_k$ on $m$ bits be non-constant, $S_i$ the set of
variables $h_i$ depends on, $h_i'(x)=h_i(x)\wedge\bigwedge_{j\notin S_i}x_j$. Each $h_i'$
depends on all $m$ variables (Lemma N, first part, for each $i$). A composition of
non-constant functions is non-constant (the inner one is onto), so each
$h'_i\diamond\dots\diamond h'_k$ takes the value 1 on some input $e_i$; let $e_{k+1}=1$.
In the tree of $h'_1\diamond\dots\diamond h'_k$ (K-04, 1.2), for every node $u$ reached
from the root through children $u_1\in S_1,\dots,u_{|u|}\in S_{|u|}$, and every child
$uj$ with $j\notin S_{|u|+1}$, fix the leaves below $uj$ to $e_{|u|+2}$, so that $uj$
takes the value 1. Since $h_i'(y)=h_i(y)$ when $y_j=1$ for $j\notin S_i$, by induction from
the bottom each such $u$ computes on the free leaves below it what node $u$ of
$h_1\diamond\dots\diamond h_k$ computes. The free leaves are those in
$S_1\times\dots\times S_k$, and $h_1\diamond\dots\diamond h_k$ depends only on them (node
$u$ ignores its children outside $S_{|u|+1}$). So, as in Lemma N, K-04 Lemma R and
Lemma 0d give $D(h_1'\diamond\dots\diamond h_k')\ge D(h_1\diamond\dots\diamond h_k)$.
(O1$'$) If each $h_i$ depends on all $m$ variables and $w\ge\log m$, then
$k\log m\le D_{\{h_i\},w}(h_1\diamond\dots\diamond h_k)\le kw$: the upper bound by the
tree with an $h_{|u|+1}$-gate at node $u$; the lower bound by Lemma O2 a, whose
induction holds verbatim for gates of several functions of fan-in $m$, each charged $w$,
and by the path argument of Lemma O1 b with $h_{|u|+1}$ at node $u$, which shows that the
composition depends on all $m^k$ variables. ($\Rightarrow$) Given $h_1,\dots,h_k$ from
$H'(t)$ with $t(m)\ge1$: the composition has depth $\ge1$, so it is not constant, so no
$h_i$ is constant (a constant $h_i$ makes every node at level $i$, hence the root,
constant). Apply (N$'$) and the upper bound of (O1$'$) with $w=w_m$:
$\rho(m)=t(m)/w_m$, as in Prop. E (a), (c). ($\Leftarrow$) The lower bound of (O1$'$)
with $w_m\ge\log m$, as in Prop. E (b), (c). Status: derived. (2) Why "depends on all variables" is in $O(\rho)$: without it, (b)
fails in its proof, since Lemma O1b needs it; an $h$ with few relevant variables has
small $D_{h,w_m}(h^{\diamond k})$ and the ratio says little about $t$. Lemma N is what
makes (a) still hold. (3) My reading: (SK$'$) is about the iterate of one fixed $h$ per
$m$. It says nothing directly about $T_N$, whose tables are inputs; one fixed oracle
function does not make $T_N$ easy by any argument here. The two meet through K-04
Lemma 2 (restriction), which is how $H(t)$ enters Theorem 4. The scout's note records the
same contrast in print, in formula size, for one level: Andreev's function, with the
table as input, keeps its bound with oracle gates of fan-in $N^\beta$ (Chen and others,
Thm 48 (2), p. 25:32), while a variant with a fixed hard function $f_{\mathrm{hard}}$
does not localize (Thm 50, p. 25:34; K-05-PA 2.2; M-06 Sects. 3, 4). The comparison is
mine.

## 4. The consequence for methods, made exact

### 4.1 Definition and limitation

*Changed in builder run 2.* Run 1's Definition R let the gate fan-in $m$ range over all
$m\ge m_1$, with no tie to the input length $n$ of $f$. With $m=n$ and $h=f$ it gave
$\mu(f)\le D_{f,w(n)}(f)\le w(n)$ for every $f$; so every method robust in that sense was
bounded by $c\log n$ on every function on $n$ bits, and run 1's proof of Corollary M (a)
used exactly that case ($k=1$). First audit, defect M1. Run 1's Definition R, Lemma M and
Corollary M are **withdrawn**; what follows replaces them.

A **Boolean function on $n$ bits** is a map $f\colon\{0,1\}^n\to\{0,1\}$; the number $n$
is part of $f$. A **depth bound** is a map $\mu$ from Boolean functions to
$\mathbb R\cup\{-\infty\}$ with $\mu(f)\le D(f)$ for all $f$ (the bound a method proves
for $f$; a method that proves nothing for $f$ has $\mu(f)=-\infty$).

**Restricted oracle depth.** For $h$ on $m$ bits, $w\ge0$ and
$q,a\in\mathbb N\cup\{\infty\}$, $D^{q,a}_{h,w}(f)$ is the least weighted depth (1.1) of
an $h$-circuit computing $f$ that has at most $q$ oracle gates ($h$- and $\bar h$-gates
together) and at most $a$ oracle gates on every path from a leaf to the output. So
$D^{\infty,\infty}_{h,w}=D_{h,w}$, and $D_{h,w}(f)\le D^{q,a}_{h,w}(f)\le D(f)$, since a
circuit without oracle gates is allowed.

**Definition R (run 2).** The parameters are four functions of the input length $n$ and
a threshold:
- $\ell\colon\mathbb N\to\mathbb N$, the bound on the fan-in of oracle gates ("locality"
  in Def. 11 of Chen and others, M-06 1.1);
- $w\colon\mathbb N\to\mathbb R_{\ge0}$, the depth charge of an oracle gate;
- $q,a\colon\mathbb N\to\mathbb N\cup\{\infty\}$, the number of oracle gates and the number
  on a path ("quantity" and "adaptivity" in Def. 11);
- $n_1\ge1$.

A depth bound $\mu$ is **robust with parameters $(\ell,w,q,a)$ from $n_1$** if for every
$n\ge n_1$, every $f$ on $n$ bits, every $m$ with $1\le m\le\ell(n)$ and every $h$ on $m$
bits:
$$\mu(f)\ \le\ D^{q(n),a(n)}_{h,w(n)}(f).$$

**N8's case, with a constant $c>0$:** $\ell(n)=\lfloor\log n\rfloor$, $q=a=\infty$, and
$w(n)=c\log\log n$ for $n\ge4$. N8 writes fan-in $\log N$; the floor is my reading, since
a fan-in is an integer. N8's "cost $O(\log\log N)$" is a function of the input length, so
$w$ is one too.

**Remarks.** (1) Robust with $(\ell,w,q,a)$ implies robust with $(\ell',w',q',a')$ when
$\ell'\le\ell$, $w'\ge w$, $q'\le q$, $a'\le a$ pointwise: fewer circuits are allowed, or
they cost more (Lemma O0b). In particular a method robust at a charge
$w(n)\le c\log\log n$ is robust at $c\log\log n$. (2) The definition asks validity
against gates for one function $h$ per circuit, but for every choice of $h$. Validity
against gates for several functions in one circuit (N8's "arbitrary gates"; Def. 11 with
one language $\mathcal O$, so one function per fan-in) is a stronger requirement. So
every limitation below covers methods valid in that stronger sense too, with the same
parameters. (3) Beside Def. 11 (M-06 1.1): the same parameters $q,\ell,a$ as functions of
the input length; Def. 11 has no charge and asks $E_n\in\mathcal C$; here the class is
the fan-in-2 circuits of 1.1 with oracle gates, measured by weighted depth.

**The degenerate cases, checked.**
(i) *The gate equal to the target; fan-in equal to the input length.* For $f$ on $n$
bits, $h=f$ is an allowed gate iff $n\le\ell(n)$. Then $\mu(f)\le D^{q,a}_{f,w(n)}(f)\le
w(n)$ whenever $q(n),a(n)\ge1$ (one gate over the leaves). This was run 1's case. It does
not occur when $\ell(n)<n$, in particular not in N8's case.
(ii) *$k=1$.* Lemma M below at $k=1$ has $f=h$ on $m$ bits with a gate of fan-in $m$; it
needs $m\le\ell(m)$, the case (i). In N8's case Lemma M applies only when
$m\le\lfloor k\log m\rfloor$, so $k\ge m/\log m$.
(iii) *Padding.* Let $f$ be on $n$ bits and $f^+$ on $n'>n$ bits with
$f^+(x,y)=f(x)$. If $n\le\ell(n')$, then $h=f$ is an allowed gate for $f^+$, and
$\mu(f^+)\le w(n')$ when $q(n'),a(n')\ge1$. In N8's case this needs $n'\ge2^n$. So the
definition does bound $\mu$ on functions with exponentially many dummy variables. Lemma M
does not use this: if $h$ depends on all $m$ variables, then $h^{\diamond k}$ depends on
all $m^k$ (proof of Lemma O1 b).
(iv) *The definition does not bound every robust method by $O(\log n)$.* Lemma R0.

**Lemma R0 (most functions keep a large robust bound).** Let $n\ge4$; let
$1\le\ell(n)\le\log n$, $w(n)>0$, and $q(n),a(n)$ arbitrary; let
$\beta=\max\big(1,\log\ell(n)/w(n)\big)$. For $f$ on $n$ bits let
$$\mu^*(f)=\min\big\{D^{q(n),a(n)}_{h,w(n)}(f):\ 1\le m\le\ell(n),\ h\text{ on }m\text{ bits}\big\}.$$
Then $\mu^*(f)\le D(f)$; every depth bound robust with $(\ell,w,q,a)$ from some
$n_1\le n$ satisfies $\mu(f)\le\mu^*(f)$ for all $f$ on $n$ bits; and more than half of
the functions $f$ on $n$ bits have
$$\mu^*(f)\ >\ \frac{n-2-\log\log(2n+6)}{\beta}.$$
In N8's case $\beta\le\max(1,1/c)$, since $\log\lfloor\log n\rfloor\le\log\log n$. So for
every $n\ge4$ more than half of the functions on $n$ bits have
$\mu^*(f)>\min(1,c)\,(n-2-\log\log(2n+6))$.

*Proof.* $\mu^*\le D$: $D^{q,a}_{h,w}(f)\le D(f)$. The second claim is Definition R.
The count: fix $m\le\ell(n)$ and $h$ on $m$ bits; write $w=w(n)$.
If $m=1$, $h$ is a constant or a literal, so $D(h)=0\le w$, and
$D^{q,a}_{h,w}(f)\ge D_{h,w}(f)=D(f)$ by Lemma O0c.
If $m\ge2$, take an $h$-circuit for $f$ of weighted depth $d$ and unfold it into a tree
(copy shared subcircuits); the function and the weighted depth stay the same. By
induction over the tree, a node of weighted depth $d'$ has at most $2^{\beta d'}$ leaves
below it: a leaf has 1; a fan-in-2 gate at most $2\cdot2^{\beta(d'-1)}\le2^{\beta d'}$,
as $\beta\ge1$; an oracle gate at most $m\,2^{\beta(d'-w)}\le2^{\beta d'}$, as
$\log m\le\log\ell(n)\le\beta w$. So the tree has $s\le S:=\lfloor2^{\beta d}\rfloor$
leaves. Every inner node has 2 or $m\ge2$ children, so the tree has at most $2s-1$
nodes. Its labels in preorder determine it, since a label fixes the number of children;
there are $b=2n+6$ labels ($\wedge,\vee,h,\bar h$, $2n$ literals, 2 constants). The
sequences of length 1 to $2S-1$ number $\sum_{j=1}^{2S-1}b^j<b^{2S}$. So fewer than
$(2n+6)^{2^{\beta d+1}}$ functions on $n$ bits have $D_{h,w}\le d$. The same bound holds
for $D\le d$ (the case $m=1$), by the same count without oracle labels, as $\beta\ge1$.
The pairs $(m,h)$ number $\sum_{m=1}^{\ell(n)}2^{2^m}\le\ell(n)\,2^{2^{\ell(n)}}\le
\log n\cdot2^n$. So fewer than $2^E$ functions have $\mu^*(f)\le d$, with
$E=\log\log n+n+2^{\beta d+1}\log(2n+6)$. Take $\beta d=n-2-\log\log(2n+6)$; then
$2^{\beta d+1}\log(2n+6)=2^{n-1}$. For $n\ge4$, $\log\log n+n+1\le2^{n-1}$ (at $n=4$:
$6\le8$; going from $n$ to $n+1$ the left side grows by less than 2 and the right side by
$2^{n-1}\ge8$; computed check for $n\le2000$: `checks/K-05_constructions.py`, part C4). So $E\le2^n-1$, and fewer than half of the $2^{2^n}$ functions have
$\mu^*(f)\le d$. $\square$

Lemma R0 shows only that robustness in N8's case leaves room. It says nothing about
$\mu^*$ of a given function, such as $T_N$.

**Lemma M (run 2).** Let $\mu$ be robust with parameters $(\ell,w,q,a)$ from $n_1$. Let
$m\ge2$, $k\ge1$ and $n=m^k$, with
$$n\ge n_1,\qquad m\le\ell(n),\qquad q(n)\ge\frac{m^k-1}{m-1},\qquad a(n)\ge k.$$
Then $\mu(h^{\diamond k})\le k\,w(n)$ for every $h$ on $m$ bits.

*Proof.* $h^{\diamond k}$ is a function on $n=m^k$ bits. The tree of Lemma O1a is an
$h$-circuit for it with one $h$-gate at each inner node: $\sum_{i=0}^{k-1}m^i=
\frac{m^k-1}{m-1}$ oracle gates, $k$ on every path from a leaf to the output, weighted
depth $k\,w(n)$. So $D^{q(n),a(n)}_{h,w(n)}(h^{\diamond k})\le k\,w(n)$. Definition R
with $f=h^{\diamond k}$ and the gate $h$, allowed since $m\le\ell(n)$. $\square$

**Corollary M (run 2).** Let $\mu$ be robust with parameters $(\ell,w,q,a)$ from $n_1$.
Say that $\mu$ **certifies $H(t)$** if there is $m_0$ such that for every $m\ge m_0$
there is $h$ on $m$ bits with $\mu(h^{\diamond k})\ge k\,t(m)$ for every $k\ge1$. For
$m\ge2$ let $K(m)$ be the set of $k\ge1$ that satisfy the hypotheses of Lemma M, and
$W(m)=\inf\{w(m^k):k\in K(m)\}$, with $W(m)=+\infty$ if $K(m)$ is empty.
(a) If $\mu$ certifies $H(t)$ with threshold $m_0$, then $t(m)\le W(m)$ for every
$m\ge\max(m_0,2)$.
(b) In N8's case, $W(m)\le c\,(1+\log m)$ for every $m\ge\max(2,\log n_1)$. Hence if $\mu$
certifies $H(t)$, then $t(m)\le c(1+\log m)\le2c\log m$ for every
$m\ge\max(m_0,2,\log n_1)$. So $\mu$ certifies $H(t)$ for no $t$ with
$t(m)/\log m\to\infty$, and for no $t$ with $t(m)>c(1+\log m)$ for infinitely many $m$.
(c) In N8's case, if $\mu$ certifies $H(t)$, then for every $m\ge\max(m_0,2,\log n_1)$
and $k\ge1$ the bound $D(T_{m,k})\ge k\,t(m)$ that K-04 Lemma 2 gives from the certified
$h$ is at most $2c\log n(m,k)$; for $T_N$ under P2, with $m_2(N)\ge\max(m_0,2,\log n_1)$,
it is at most $2c\log N$.

*Proof.* (a) For $k\in K(m)$, with the certified $h$: $k\,t(m)\le\mu(h^{\diamond k})\le
k\,w(m^k)$ by Lemma M. Divide by $k$ and take the infimum.
(b) Let $k=\lceil m/\log m\rceil$. Then $k\log m\ge m$, so $\lfloor\log m^k\rfloor\ge m$,
as $m$ is an integer: $m\le\ell(m^k)$. Also $m^k=2^{k\log m}\ge2^m\ge\max(n_1,4)$, and
$q=a=\infty$. So $k\in K(m)$ and $W(m)\le w(m^k)=c\log(k\log m)$. Now
$k\log m<(\frac m{\log m}+1)\log m=m+\log m\le2m$, so $W(m)\le c\log(2m)=c(1+\log m)$.
Then (a). For $m\ge2$, $1+\log m\le2\log m$. (Computed check of $2^m\le m^k$ and
$k\log m\le2m$ for $2\le m\le3000$: `checks/K-05_constructions.py`, part C5.)
(c) $k\,t(m)\le c\,k(1+\log m)\le2c\,k\log m=2c\log m^k\le2c\log n(m,k)$, as
$m^k\le n(m,k)=k2^m+m^k$ (K-04, 1.3). Under P2, $n(m_2(N),k_2(N))\le N$ (K-04, 1.4).
$\square$

*What Corollary M does not say.* (1) It uses the certificate only at
$k\ge m/\log m$ (degenerate case ii). A method that proves $D(h^{\diamond k})\ge k\,t(m)$
only for smaller $k$ is not limited by it. K-04's route uses one pair
$(m_2(N),k_2(N))$ per $N$. For that pair the gate of fan-in $m_2(N)$ is allowed for
$h^{\diamond k_2(N)}$ in N8's case iff $2^{m}\le m^k$. Computed: this holds for 1033146
of the 1049590 values of $N$ checked (all $N\in[128,2^{20}]$, and $N=2^j-1,2^j,2^j+1$
above $2^{20}$, $j\le400$), and fails for instance at $N=2^{14}$ ($m=10$, $k=3$);
`checks/K-05_oracle_depth.py`, its log. (2) It says nothing on $H'(t)$: the tree for
$h_1\diamond\dots\diamond h_k$ needs gates for $k$ functions, and Definition R allows one.
(3) It says nothing on $\mu(T_N)$. Whether a method robust in N8's case can have
$\mu(T_N)=\omega(\log N)$ is **not argued** here. Lemma R0 shows only that robustness
in N8's case does not by itself bound $\mu$ by $O(\log n)$ on all functions; it does not
show that $\mu^*(T_N)$ is large, which would give $D(T_N)=\omega(\log N)$.

*Against N8.* N8: "a lower-bound method for depth that stays valid when arbitrary gates
of fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for such $t$."
Corrected, and derived as Corollary M (b): (i) the fan-in bound and the charge are
functions of the input length of the function computed: $\ell(n)=\lfloor\log n\rfloor$,
$w(n)=c\log\log n$; no bound on the number of oracle gates or on the number per path;
(ii) robustness against gates for one function at a time, for each function, suffices;
"arbitrary gates" is more than needed (Remark 2); (iii) "cannot prove $H(t)$" is made
exact as "does not certify $H(t)$", and the certificate is used only for
$k\ge m/\log m$; (iv) the limitation is $t(m)\le c(1+\log m)$ for large $m$. It is a limit
on certifying $H(t)$, and on the bound that K-04's route draws from such a certificate
(c). It is not a limit on $D(T_N)$ or on $\mu(T_N)$ (3 above).

### 4.2 What the sheets record as surviving oracle gates, and with which charge

Statements of sources as the sheets record them (K-05-PA Sects. 2, 5.2; M-06 Sects. 3, 4,
6). The last column is **my comparison** with Definition R.

| Bound (source, number, page) | Survives oracle gates? (as printed) | Model; oracle charge as recorded | My comparison with Def. R |
| --- | --- | --- | --- |
| Approximation method, Pich Thm 3.7 item 1, p. 20 | yes, $k$ oracles of arity $m$, loss $O(knm)$ | fan-in-2 basis, size; charge 1 per gate (reading) | size, not depth: not a depth bound |
| Approximation method, Pich Thm 3.13, p. 28 | yes, depth $d$, loss $\mathrm{poly}(kdn(2^{m/d}+1))$ | unbounded fan-in $\wedge_a,\vee_a$, constant depth; oracle adds 1 (reading) | depth in another basis; not $D$ of 1.1 |
| Polynomial method, Chen and others, Prop. 40 with Lemma 42, pp. 25:28 to 25:29 | yes, oracle fan-in $O_i$ per level, $\prod O_i\le\sqrt N/\omega(\log N)^d$ | depth-$d$ $\mathsf{AC}^0[\oplus]$; one level (reading) | constant depth, unbounded fan-in |
| Formula-XOR, Chen and others, Thm 2 = Prop. 44, pp. 25:8, 25:29 | yes, fan-in $N^\delta$, at most $N^{2-3\delta}$ oracles above the XOR leaves | formulas; size charge not stated (reading: 0) | size |
| Almost-formulas, Chen and others, Thm 47, p. 25:31 | yes, fan-in $<n^\varepsilon$, bottom of principal formulas | leaves; oracles cost nothing (reading) | size |
| Andreev shrinkage, Chen and others, Thm 48 (2), p. 25:32 | yes, fan-in $N^\beta$, $\beta<\varepsilon$, top GapAND | size charge not stated | size; tables are inputs (Section 3, remark 3) |
| Compression games, Chen and others, Props. 43, 51, pp. 25:29, 25:34 | yes, total oracle input wires bounded | polynomial size; per gate not stated | constant depth |
| MCSP in $\mathsf{AC}^0_d$, Chen and others, Thm 53, p. 25:36 | yes, $\prod O_i\le N/(\log N)^{\omega(1)}$ | levels (reading: one per oracle) | constant depth |
| MCSP formulas, Chen and others, Thm 60, p. 25:39 | yes, adaptivity $o(\log N/\log\log N)$ | $\mathrm{SIZE}_3$: fan-in $\beta$ multiplies by $\beta^2$ | size; note the adaptivity bound: the tree for $h^{\diamond k}$ under P2 has adaptivity $k_2(N)>\frac{\log N-2}{\log\log N}-1$ (K-04 Lemma P2 item 4), at that threshold's order |
| Nechiporuk, Hrubeš, Rao, Thm 3, p. 383 | yes, arbitrary gates of fan-in $k$ | formulas, leaves; 1 per gate | size |
| Oracle iteration, Aehlig, Cook, Nguyen, Thm 14, p. 10 | yes, for all oracles | every gate one level, size $<2^n$ | depth, charge 1, sequential iteration: a lower bound $d\ge\ell$ that holds for every oracle, one level per iterate (the iterate is computed with $\ell$ oracle gates in sequence). Compare Lemma M with $w\equiv1$: at most $k$ for the tree composition $h^{\diamond k}$, when $m\le\ell(m^k)$. Not the fan-in-2 model, and not the tree composition |
| Monotone bounds, Yao 1989, as reported by Chen and others, p. 25:9, and Pich, p. 8 | yes, monotone oracles of bounded fan-in | not opened | monotone |
| Wire bound for parity in $\mathsf{TC}^0_d$ [IPS97], Chen and others, p. 25:10 | **no**: "cannot be extended to circuits containing a certain number of oracles of fan-in $n^\varepsilon$, for a large enough depth $d$" | wires; depth charge not stated on the page | constant depth with majority gates |
| Chen and others, Thm 50, p. 25:34 | **no**: "does not localize in the sense of Theorem 48" | size charge not stated; no construction printed | size; its function is a fixed hard function over parities (reading); Lemma C below is a depth analogue |
| Uniform lower bound of [Oli19], Chen and others, fn. 14, p. 25:11 | **no** | uniform randomized algorithms | not circuits |

**My comparison** (changed in run 2). None of the bounds recorded in the sheets is a
depth lower bound in the fan-in-2 model of 1.1 that is stated to survive oracle gates
charged $\lceil\log m\rceil$, $\log m$ or $O(\log\log n)$. Two robust depth bounds are
immediate here, and neither is a method from a source: $\log r(f)$ is robust with
parameters $(\ell,w,\infty,\infty)$ whenever $w(n)\ge\log\ell(n)$ for all $n$ (Lemma O2 b,
which needs $w\ge\log m$ for each allowed fan-in $m$), so in N8's case with $c\ge1$; and
$\mu^*$ of Lemma R0 is robust by definition. No source found that states a depth lower
bound for the model of 1.1 as valid in the sense of Definition R, after a search under
the terms of K-05-PA Section 0: S1 to S5; T2 to T4, T8, T9; K-04 search Q13 to Q15.

### 4.3 Against "the formal definition of the locality barrier (M-06)"

M-06, Section 1 (sourced): "There is no formal definition of 'the locality barrier'".
The formal object is Definition 11 (p. 25:13): $L\in[q,\ell,a]\text{–}\mathcal C$ if some
oracle circuits $E_n\in\mathcal C$ with at most $q(n)$ oracle gates of fan-in at most
$\ell(n)$ and adaptivity at most $a(n)$ compute $L$ for some language $\mathcal O$; how
an oracle gate counts towards size or depth is not stated (M-06 1.1, 1.4).

My comparison (changed in run 2). The tree of Lemma O1a is such an oracle circuit for
$h^{\diamond k}$, on $n=m^k$ inputs, with $q=\frac{m^k-1}{m-1}$ gates of fan-in $m$,
adaptivity $a=k$, and $\mathcal O\cap\{0,1\}^m=h^{-1}(1)$; one $h$ per $m$ fits Def. 11's
single language. It meets a locality bound $\ell(n)$ only if $m\le\ell(m^k)$; for
$\ell(n)=\lfloor\log n\rfloor$ that needs $k\ge m/\log m$. Definition R (run 2) takes
Def. 11's parameters $q,\ell,a$ as functions of the input length, adds the charge $w$,
uses the fan-in-2 circuits of 1.1 with weighted depth in place of a class $\mathcal C$,
and allows one gate function per circuit. It is my formalization; it is not Def. 11 and
not the barrier, which has no formal form in the source.

## 5. What the cubic bound charges for

### 5.1 The statements in print (from the audited sheets)

- **Hå-1** (K-03a; Håstad, Thm 8.1, p. 16): Andreev's function $A$ on $2n$ inputs,
  $L(A)=\Omega\big(n^3/((\log n)^{7/2}(\log\log n)^3)\big)$; de Morgan formulas, leaves.
  K-03a 5.3: for fixed $H$ the function is $H\diamond\oplus_{n/\log n}$ (scout's reading).
- **Ta-1** (K-03a; Tal, Lemma 7.1, p. 12, revision 1): for every $h\colon\{0,1\}^r\to
  \{0,1\}$ and $m$, $L(h\circ\oplus_m)=\Theta(L(h)\cdot L(\oplus_m))=\Theta(L(h)\cdot m^2)$;
  no condition on $h,r,m$; constants not stated (the proof uses "some universal constant
  $C$", p. 13); the proof recalls $m^2\le L(\oplus_m)\le\frac98m^2$ (Fact 4.1 and
  Khrapchenko). Tal's $f\circ g$ is outer first on consecutive blocks (K-05-PA 2.11),
  so $h\circ\oplus_m=h\diamond\oplus_m$ of K-04, 1.2.
- **Ta-2** (K-03a; Tal, Thm 7.2, p. 13): $L(A)\ge\Omega(n^3/(\log^2n\log\log n))$, via
  $A_h=h\circ\oplus_m$ and Lemma 7.1.
- **DM-1, DM-4** (K-03a; Dinur, Meir, Thm 1.2, p. 4; Thm 1.1, p. 3): for non-constant $f$,
  $L(f\diamond\oplus_n)\ge L(f)L(\oplus_n)/2^{\tilde O(\sqrt{m+\log n})}$; $L(\mathrm{And}_n)\ge
  n^{3-o(1)}$, which for fixed $f$ "is exactly" $f\diamond\oplus_{n/2m}$ (p. 18).
- **Filmus, Meir, Tal**, ToC 2023, Sect. 1.1.1, p. 3, and p. 5 (K-05-PA 2.15): the
  Andreev function "is at least as hard as" the composition of a maximally hard $f$ on
  $\log n$ bits with $\mathsf{Parity}_{n/\log n}$; the formula size of $f$ is
  $\tilde\Omega(n)$, that of the parity $\Theta(n^2/\log^2n)$; with $p=1/m$, "on average
  each copy of $g$ simplifies to a single input variable". Explanations, no theorem
  number; formula size.
- **Gál, Tal, Trejo Nuñez**, p. 35:6 (K-05-PA 2.8): hardest functions on $b=\log n$ bits
  have formula complexity at least $\frac n{2\log\log n}$ [their 15]; Thm 3.1: $\mathcal
  L(h\circ\mathrm{Maj}_m)\ge\mathcal L(h)m^2/\mathrm{polylog}(bm)$.
- **Chen and others**, Thm 48 (2), p. 25:32, and Thm 50, p. 25:34, with proofs (K-05-PA
  2.2; M-06 Sects. 3, 4): as in 4.2.

So in print the cubic bound is a formula-size bound that charges $L(h)$ for the outer
function, obtained by counting, and $\Theta(m^2)$ for the inner parity, obtained by
shrinkage under restrictions. No sheet states it in depth.

### 5.2 Three lemmas of mine

**Lemma D.** For every non-constant $f$: $L(f)\le2^{D(f)}$, so $D(f)\ge\log L(f)$.

*Proof.* A circuit of depth $d$ for $f$ without constant leaves (K-04 Lemma 0a) unfolds
into a formula of depth at most $d$ in the same basis (copy shared subcircuits); a binary
tree of depth $d$ has at most $2^d$ leaves. K-04's formulas (1.1, leaves literals, gates
$\wedge,\vee$ of fan-in 2) are the de Morgan formulas of Ta-1, with size in leaves.
$\square$

**Lemma P (parity).** For every $m\ge1$: $2\log m\le D(\oplus_m)\le2\lceil\log m\rceil$.

*Proof.* $\le$: two rails over a balanced split, $u^+=(a^+\wedge b^-)\vee(a^-\wedge b^+)$,
$u^-=(a^+\wedge b^+)\vee(a^-\wedge b^-)$ for $u=a\oplus b$; depth 2 per level,
$\lceil\log m\rceil$ levels. $\ge$: Lemma D and $L(\oplus_m)\ge m^2$, as Ta-1 records it
from Tal's proof (Fact 4.1 and Khrapchenko; sourced through K-03a). $\square$

*Computed.* `checks/K-05_constructions.py`, part (B): the circuit has depth exactly
$2\lceil\log m\rceil$ for $m=1,\dots,64$ and computes $\oplus_m$ and its negation
(exhaustively for $m\le14$).

**Lemma F (counting, formula size).** For every $r\ge1$: (a) some $h$ on $r$ bits has
$L(h)\ge\frac{2^r-1}{4+\log(r+1)}$; (b) a uniformly random $h$ on $r$ bits has
$L(h)\ge\frac{2^{r-1}-1}{4+\log(r+1)}$ with probability at least $1-2^{-2^{r-1}}$.

*Proof.* A formula with $s\ge1$ leaves has $s-1$ gates. Shapes: at most the Catalan
number $C_{s-1}\le4^{s-1}$; gate labels $2^{s-1}$; leaf labels $(2r+2)^s$. So at most
$(16(r+1))^s$ formulas with $s$ leaves, and at most $2(16(r+1))^S$ with at most $S$
leaves (geometric sum, ratio $\ge32$). (a) Let $S$ be the largest integer with
$1+S\log(16(r+1))<2^r$. Then fewer than $2^{2^r}$ functions have $L\le S$, so some $h$ has
$L(h)\ge S+1\ge\frac{2^r-1}{\log(16(r+1))}$, by maximality of $S$. (b) Let $S$ be the
largest integer with $1+S\log(16(r+1))\le2^{r-1}$. At most $2^{2^{r-1}}$ functions have
$L\le S$, a fraction at most $2^{-2^{r-1}}$; and $S+1>\frac{2^{r-1}-1}{\log(16(r+1))}$.
$\log(16(r+1))=4+\log(r+1)$. $\square$

This agrees with the statement Gál, Tal, Trejo Nuñez cite (5.1), which gives
$L(h)\ge2^r/(2\log r)$ for a hardest $h$ on $r\ge2$ bits; Lemma F is self-contained and
is what I use.

### 5.3 The lemma: what the bound gives in depth for $h\diamond\oplus_m$

**The Ta-1 reading** (changed in run 2: run 1 presented it as a record; first audit,
minor m1). *Reading:* there is a constant $c_1>0$ with
$L(h\circ\oplus_m)\ge c_1\,L(h)\,m^2$ for all $r$, all $h$ on $r$ bits and all $m\ge1$.
This is a reading of Ta-1, not a record. K-03a records Ta-1 with no condition on
$h,r,m$, and the constants of $\Theta$ as "not stated". The "universal constant $C$" of
Tal's proof (p. 13) is an additive constant, not this factor. The first audit read
Tal's pp. 12 to 13 on page images and found the reading supported: the proof's case
$1\le L(h)<2C$ gives a factor $1/(2C)$, and Tal's Thm 7.2 applies the lemma to an $h$
that depends on the input length (`ledger/2026-12-09-K-05-auditor-4.md`, Evidence). The
source does not state it in words. The value of $c_1$ is not stated. Every statement
that uses $c_1$ is marked "(Ta-1 reading)".

*What stands without the reading:* the upper bounds of Lemma C; Lemmas D, P, F;
Corollary C (c); Lemma T$'$; and the corrected form of N9 sentence 5, case (i), which
covers inner parity $\oplus_{m'}$ when $2\lceil\log m'\rceil\le D(h)-\omega(\log m)$
(Section 6). *What needs it:* the first display of Lemma C; Corollary C (a), (b); the
outer charge in "What the cubic bound charges for" below; precision (2) of 5.4; the depth
display of Section 6, sentence 1; case (ii) of Section 6, sentence 5.

**Lemma C** (the first display: Ta-1 reading; the upper bounds: without it). For
every $r\ge1$, every non-constant $h$ on $r$ bits and every $m\ge1$:
$$D(h\diamond\oplus_m)\ \ge\ \log L(h)+2\log m+\log c_1\ >\ D(\oplus_m)+\log L(h)+\log c_1-2,$$
while
$$D(h\diamond\oplus_m)\le D(h)+D(\oplus_m)\qquad\text{and}\qquad D_{h,w}(h\diamond\oplus_m)\le w+D(\oplus_m)\ \ (w\ge0).$$

*Proof.* $h\diamond\oplus_m$ is not constant ($h$ is not, and $\oplus_m$ is onto). Lemma D,
then the Ta-1 reading: $D\ge\log(c_1L(h)m^2)$. By Lemma P,
$2\log m\ge D(\oplus_m)-2(\lceil\log m\rceil-\log m)>D(\oplus_m)-2$. Upper bounds: K-04
Lemma S; and one $h$-gate over $r$ copies of the circuit of Lemma P (positive rails as
inputs). $\square$

**Corollary C** ((a), (b): Ta-1 reading; (c): without it). (a) For every $r\ge3$, the function $h$ on $r$ bits of Lemma F (a)
satisfies, for every $m\ge1$,
$$D(h\diamond\oplus_m)-D(\oplus_m)\ >\ r-3-\log(4+\log(r+1))+\log c_1;$$
for $r\ge4$, a uniformly random $h$ on $r$ bits satisfies, with probability at least
$1-2^{-2^{r-1}}$, for every $m\ge1$,
$$D(h\diamond\oplus_m)-D(\oplus_m)\ >\ r-4-\log(4+\log(r+1))+\log c_1.$$
In both cases the gain over $D(\oplus_m)$ is $r-O(\log\log r)$, which is $\omega(\log r)$.
(b) With $w=\lceil\log r\rceil=D(\mathrm{AND}_r)$:
$D(h\diamond\oplus_m)-D_{h,w}(h\diamond\oplus_m)>\log L(h)-\lceil\log r\rceil+\log c_1-2$.
(c) For every $a\ge2$, $j\ge1$: $\oplus_{a^j}=\oplus_a^{\diamond j}$. So in (a) the inner
function may be taken to be the composition $g=\oplus_a^{\diamond j}$, $m=a^j$.

*Proof.* (a) Lemma C gives a gain $>\log L(h)+\log c_1-2$. Lemma F (a):
$\log L(h)\ge\log(2^r-1)-\log(4+\log(r+1))\ge r-1-\log(4+\log(r+1))$, since
$2^r-1\ge2^{r-1}$. Lemma F (b): $\log L(h)\ge r-2-\log(4+\log(r+1))$, since
$2^{r-1}-1\ge2^{r-2}$ for $r\ge2$. Lemma C needs $h$ non-constant. A constant has
$L=1$. In the proof of Lemma F, $S\ge1$ when $1+\log(16(r+1))<2^r$ in (a), true for
$r\ge3$, and when $1+\log(16(r+1))\le2^{r-1}$ in (b), true for $r\ge4$; then
$L(h)\ge S+1\ge2$. (b) Lemma C, both
displays, with Lemma P for $D(\oplus_m)\le2\lceil\log m\rceil$ and
$2\log m>2\lceil\log m\rceil-2$. (c) Induction on $j$ with K-04 Lemma A:
$(\oplus_a\diamond\oplus_{a^{j}})(x)=\bigoplus_i\bigoplus_\ell x_{i,\ell}=\oplus_{a^{j+1}}(x)$.
$\square$

**What the cubic bound charges for, in the terms of K-04** (my reading of Lemma C; Ta-1
reading). In depth, the bound charges $D(\oplus_m)$ up to 2 for the inner parity, and
$\log L(h)-O(1)$ for the outer level. For a hard outer $h$ on $r$ bits that is
$r-O(\log\log r)$, the counting bound for one function; for a random $h$ the same with
probability $1-2^{-2^{r-1}}$. By (b), an $h$-gate at the price of an AND of $r$ bits
lowers the depth of $h\diamond\oplus_m$ by more than
$\log L(h)-\lceil\log r\rceil+\log c_1-2$; that is a lower bound on what the gate
removes, and whether it removes exactly the outer charge is not shown (changed in run 2;
first audit, minor m5). So the bound of Lemma C, read as a depth bound
$\mu(h\diamond\oplus_m)=\log(c_1L(h)m^2)$, is not robust in the sense of Definition R
for any parameters that allow the gate $h$ for $h\diamond\oplus_m$ (that is,
$rm\ge n_1$, $r\le\ell(rm)$ and $q(rm),a(rm)\ge1$) at a charge $w(rm)\le\log L(h)+\log c_1-2$: the
circuit of Lemma C has one oracle gate and weighted depth below
$w(rm)+2\log m+2$. It charges for one level, the outer one; it
gets the inner level's cost from the easy parity, whose iterates are themselves parity
(c), so it gives no gain for a second hard level.

### 5.4 The scout's remark (K-05-PA, row B5), checked as a statement

The remark: "Lemma 7.1, $D\ge\log_2L$, and the standard bound $D(\oplus_m)\le
2\lceil\log m\rceil$ (not read in a source here) give $D(h\circ\oplus_m)\ge D(\oplus_m)+
\log L(h)-O(1)$; for a hardest $h$ on $r$ bits, $\log L(h)\ge r-\log r-1$ by Gál, Tal,
Trejo Nuñez p. 35:6 [...] put $n=2^r$, a gain $\omega(\log r)$ over $D(g)$."

Verdict: **correct**, with four precisions. (1) $h$ must be non-constant, for
$\log L(h)$ and for Lemma D. (2) The $O(1)$ is $2-\log c_1$, with $c_1$ the constant of
the Ta-1 reading (Lemma C; Ta-1 reading). (3) $D(\oplus_m)\le2\lceil\log m\rceil$ is
derived here (Lemma P), so the remark no longer rests on an unread fact. (4) Gál, Tal, Trejo Nuñez's
statement gives $\log L(h)\ge r-1-\log\log r$ for $r\ge2$, which implies the remark's
$r-\log r-1$; Lemma F gives a self-contained $r-1-\log(4+\log(r+1))$. What it means for
N9 is in Section 6, sentence 5.

## 6. N9, sentence by sentence

Sentences 1 to 4: K-03a 5.3 (audited) gives the verdicts against Håstad; I keep them and
add what this note proves.

1. "The cubic bound for Andreev's function, which is $h\diamond\oplus$, charges for one
   random level." Part 1.1 (Andreev's function is $h\diamond\oplus$ for a fixed table):
   **confirmed**, K-03a 5.3 (Hå Sect. 8, p. 16; DM p. 18 "is exactly"; Ta p. 13). FMT p. 3
   says "at least as hard as" (K-05-PA, minor n6 of the third audit). Part 1.2:
   **corrected**. The corrected statement: in formula size the bound charges $L(h)$
   for the outer function and $\Theta(m^2)$ for the inner parity (Ta-1); in depth it
   gives $D(h\diamond\oplus_m)>D(\oplus_m)+\log L(h)+\log c_1-2$ (Lemma C; Ta-1
   reading). The level
   charged beyond $D(\oplus_m)$ is the outer one; its cost comes from counting over a
   hard function, which a random function is with probability $1-2^{-2^{r-1}}$
   (Lemma F b); the random object in the proofs is the restriction (K-05-PA, row B1).
2. "Random restrictions turn each parity block into a literal or a constant."
   **Corrected** (K-03a 5.3): Håstad keeps at least one live variable per group; Tal's
   distribution keeps exactly one per row, so each block becomes a literal and none a
   constant (Tal, p. 12, as K-05-PA 2.11 and K-03a record).
3. "Shrinkage bounds what is left of the formula." **Confirmed** (K-03a 5.3; Hå Thm 8.1,
   p. 16).
4. "What is left must still compute a random function of about $\log N$ bits, and that
   costs by counting." **Corrected** (K-03a 5.3): Håstad fixes a function that "there
   is", of formula size $\Omega(n/\log\log n)$, not a random one. Lemma F (b) adds: a
   random function has that cost up to a constant factor, with probability
   $1-2^{-2^{r-1}}$.
5. "The analysis session knows no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ in
   which $g$ is a random function or a composition." **Refuted as written, for $g$
   random and for $g$ a composition** (changed in run 2; run 1 refuted it for
   compositions only, and its corrected form was false: first audit, defect M2). Here $h$
   is on $m$ bits (N9's letters), and $g$ is non-constant on $m'$ bits, $m'$ free. Write
   $\delta(x)=1+\log(1+\log(2x+2))$; then $x-\delta(x)$ increases for $x\ge1$ (its
   derivative is $1-1/((\ln2)^2(x+1)(1+\log(2x+2)))$, positive at $x=1$ and increasing;
   computed check: `checks/K-05_constructions.py`, part C1).

   **Corrected form (derived).** The note derives a gain $D(h\diamond g)-D(g)=\omega(\log m)$
   in exactly two cases, (i) and (ii); the case (iii) is left.

   (i) *Every inner function of smaller depth.* $D(h\diamond g)-D(g)\ge D(h)-D(g)$
   (Lemma T$'$). So for every function $s$, a gain $\ge s(m)$ holds for every non-constant
   $g$ with $D(g)\le D(h)-s(m)$, random, composed or other. Let $h$ satisfy
   $D(h)>m-\delta(m)$: a uniformly random $h$ does with probability $>1-2^{-2^{m-1}}$
   (Lemma T2), and some $h$ does (K-04 Lemma 6b). Then:
   - $g$ uniformly random on $m'\le m$ bits: $D(g)\le m'+\lceil\log m'\rceil$ (K-04
     Lemma 6a), and $g$ is non-constant with probability $1-2^{1-2^{m'}}$. Gain
     $>m-m'-\lceil\log m\rceil-\delta(m)$, which is $\omega(\log m)$ when
     $m-m'=\omega(\log m)$. For $m'=\lfloor m/2\rfloor$: gain
     $>\lceil m/2\rceil-\lceil\log m\rceil-\delta(m)$.
   - $g=\oplus_a^{\diamond j}=\oplus_{a^j}$, $a\ge2$, $j\ge1$, with $a^j\le2^{m/3}$:
     $D(g)\le2\lceil j\log a\rceil\le\frac{2m}3+2$ (Lemma P, Corollary C c). Gain
     $>\frac m3-2-\delta(m)$. No use of the Ta-1 reading.
   - every composition $g=g_1\diamond g_2$ of non-constant functions with
     $D(g_1)+D(g_2)\le D(h)-s(m)$ (K-04 Lemma S): gain $\ge s(m)$.

   (ii) *Inner parity of every size* (**Ta-1 reading**, Section 5.3). For every
   non-constant $h$ on $m$ bits and every $m'\ge1$:
   $D(h\diamond\oplus_{m'})-D(\oplus_{m'})>\log L(h)+\log c_1-2$ (Lemma C). For the $h$
   of Lemma F (a), $m\ge3$: $>m-3-\log(4+\log(m+1))+\log c_1$ (Corollary C a), which is
   $\omega(\log m)$, for every $m'$, also when $D(\oplus_{m'})\ge D(h)$; the same for
   $g=\oplus_a^{\diamond j}$ (Corollary C c). This is where inner parity differs from (i):
   the gain does not depend on the inner size. Without the Ta-1 reading, inner parity is
   covered only by (i), that is for $2\lceil\log m'\rceil\le D(h)-\omega(\log m)$.

   (iii) *Left: $g$ not a parity, with $D(g)\ge D(h)-C\log m$ for a constant $C$.* Here
   Lemma T$'$ gives at most $C\log m$, and the note derives no gain $\omega(\log m)$. Two
   cases of this class, with the reason they are in it:
   - $g$ uniformly random on $m'\ge m$ bits. With probability $>1-2^{-2^{m'-1}}$,
     $D(g)>m'-\delta(m')\ge m-\delta(m)\ge D(h)-\lceil\log m\rceil-\delta(m)$ (Lemma T2;
     monotonicity of $x-\delta(x)$; $D(h)\le m+\lceil\log m\rceil$ by K-04 Lemma 6a).
     The case $m'=m$ is two random levels, Section 7.
   - $g=h_2^{\diamond j}$, $j\ge1$, with $h_2$ on $m\ge3$ bits and $D(h_2)>m-\delta(m)$.
     As $m-\delta(m)\ge0$ for $m\ge3$ ($=0$ at $m=3$, then increasing; part C3), $h_2$ is not constant, nor are its iterates (proof
     of Lemma O1 b). So $D(g)\ge D(h_2)$ (Lemma T$'$ for $j\ge2$), and $D(g)\ge D(h)-\lceil\log m\rceil-
     \delta(m)$ as above. This is the case that K-04 Lemma 7 needs, with $h_2=h$.

   What the sheets record for class (iii). Formula-size bounds with a general inner
   function: FMT-1, FMT-3 (every non-constant $g$, measured by $\mathrm{Adv}_s(g)$ or
   $\mathrm{Khr}(g)$; K-03b), FMT-2 ($g$ with $\mathrm{Adv}_s^2(g)\ge
   L(g)^{1-O(1/\sqrt{\log L(g)})}$); with inner majority or majority-like functions:
   Gál, Tal, Trejo Nuñez Thms 3.1, 4.2 (K-05-PA 2.8, row B5 b); a communication bound
   with the multiplexer function as inner function: MS-1 (K-03b), whose proof rests on
   the bound KM-3, with its proof deferred to a version not found (K-03b, scout's
   remarks). I derive no depth gain from any of them. MS-1, with the equality of depth
   and the communication complexity of the Karchmer–Wigderson relation and an upper
   bound $D(M_n)\le n+O(\log n)$, might give one for $g=M_n$; neither step is taken from
   a sheet or written out here, so I make no claim either way for $g=M_n$. For $g$
   uniformly random on $m'\ge m$ bits, FMT-1 cannot give one (my comparison): it bounds
   $L(h\diamond g)^{1+O(1/\sqrt{\log L(h\diamond g)})}$ from below by
   $L(h)\,\mathrm{Adv}_s^2(g)/O(m^4)$, with $\mathrm{Adv}_s(g)\le m'$ (Remark 7.8, as
   K-05-PA records it; reading: the $O(m^4)$ is at least 1 and the exponent is at least
   1); through Lemma D this
   certifies at most $\log L(h)+2\log m'\le m+\lceil\log m\rceil+2\log m'$ (Lemma D, K-04
   Lemma 6a), which exceeds $m'-\delta(m')$ by at most
   $\lceil\log m\rceil+2\log m+\delta(m)$ for $m\ge4$, since $2\log x+\delta(x)-x$
   decreases for $x\ge4$ (its derivative $\frac2{x\ln2}+\delta'(x)-1$ is negative at
   $x=4$ and decreases; computed check: part C2 of the same script).
   **No source found** that states a gain $D(h\diamond g)\ge D(g)+\omega(\log m)$ for $g$
   uniformly random on $m'\ge m$ bits, or for $g=h_2^{\diamond j}$ with $h_2$ as above,
   after a search under: S6 to S9; T5, T10 (K-05-PA Section 0); and the sources of K-03a
   and K-03b. For the other functions of class (iii) I make no claim either way.

   Run 1's last remark stands: for $h=\oplus_a$ itself,
   $D(\oplus_a^{\diamond k})=D(\oplus_{a^k})\le2\lceil k\log a\rceil<2k\log a+2$ (Lemma P,
   Corollary C c), so $D(\oplus_a^{\diamond k})\ge k\,t(a)$ for all $k$ forces
   $t(a)\le2\log a$: the case $C=2$ of K-04 Prop. 5.

   *Check against the other statements of this note* (run 2). Lemma C and Corollary C
   are case (ii). Section 7, "Why both levels must be random", is case (i). Lemma T,
   "What is derived for two random levels" and Atom$(t)$ are case (iii) with $m'=m$; they
   derive gain 0 there, which (iii) allows. Lemma A and Section 8 give upper limits on
   what adversary bounds certify, not gains. Section 5.3 ("no gain for a second hard
   level") is about parity iterates, case (ii). No statement of the note derives a gain
   $\omega(\log m)$ in class (iii).
6. "If that is right, the first open case, the atom, is two random levels."
   **Corrected**, Section 7: the existential two-level case is trivial; with both
   levels independent random functions on $m$ bits, this note derives a gain of 0, and
   no more is derived here or recorded in the sheets (case iii of sentence 5);
   Atom$(t)$ below is the exact statement. That it is "the first"
   open case: no source names it so, after a search under: S7, S9; T5, T10 (K-05-PA,
   row B6). The sheets name one random level (random inner with arbitrary outer, or
   random outer with arbitrary inner) as sufficient and not proved (K-03a Sect. 3, 4:
   Koroth, Meir p. 48:5; GMWW fn. 3, p. 115); each of those implies the two-random-level
   statement for the same measure, so two random levels is the weaker case (my reading).

## 7. Two random levels

Notation as K-04. $h,g$ on $m$ bits, $h\diamond g$ on $m^2$ bits.

**Lemma T.** For all non-constant $h$, $g$ on $m$ bits:
$\max(D(h),D(g))\le D(h\diamond g)\le D(h)+D(g)\le2(m+\lceil\log m\rceil)$.

*Proof.* Upper: K-04 Lemma S and Lemma 6a. $\ge D(g)$: $h$ depends on some $y_i$; fix
$y_j$ ($j\ne i$) so that $h$ becomes $y_i$ or $\neg y_i$, and fix block $j$ to an input
$x_j$ with $g(x_j)=y_j$ ($g$ is onto). The restriction is $g$ or $\neg g$ on block $i$;
K-04 Lemma R, Lemma 0d. $\ge D(h)$: $g$ depends on some position $p$; in every block fix
the other positions so that $g$ becomes $x_p$ (or $\neg x_p$), the same assignment in each
block. The restriction is $h$ of the literals $x_{i,p}$ (or of their negations); flipping
the literals at the leaves of a circuit for $h$ shows that $h(\neg z)$ has depth $D(h)$.
$\square$

**Lemma T$'$ (added in run 2).** For every $m,m'\ge1$, every $h$ on $m$ bits and every
non-constant $g$ on $m'$ bits: $D(h\diamond g)\ge D(h)$.

*Proof.* The proof of "$\ge D(h)$" in Lemma T. It uses only that $g$ depends on some
position $p$, which holds as $g$ is not constant, and not that $m'=m$; nor that $h$ is
not constant. $\square$

**Lemma T2 (random levels have depth near $m$).** For a uniformly random $h$ on $m\ge1$
bits, $D(h)>m-1-\log(1+\log(2m+2))$ with probability greater than $1-2^{-2^{m-1}}$.

*Proof.* From the proof of K-04 Lemma 6b: for every $d\ge0$, the functions on $m$ bits of
depth at most $d$ number less than $2^{2^d(1+\log(2m+2))}$. Case 1: some $d\ge0$ has
$2^d(1+\log(2m+2))\le2^{m-1}$; let $d$ be the largest. Fewer than $2^{2^{m-1}}$
functions have $D\le d$, a fraction below $2^{2^{m-1}-2^m}=2^{-2^{m-1}}$. By maximality
$2^{d+1}(1+\log(2m+2))>2^{m-1}$, so $d+1>m-1-\log(1+\log(2m+2))$; and $D(h)\ge d+1$ for
the other functions. Case 2: no such $d$; then $1+\log(2m+2)>2^{m-1}$, so
$m-1-\log(1+\log(2m+2))<0\le D(h)$ for every $h$. $\square$

**What is derived for two random levels.** From Lemmas T, T2 (derived here), for
independent uniform $h,g$ on $m$ bits, with probability greater than
$1-2\cdot2^{-2^{m-1}}$:
$$m-1-\log(1+\log(2m+2))\ <\ D(h\diamond g)\ \le\ 2(m+\lceil\log m\rceil),\qquad D(h\diamond g)-D(g)\ \ge\ 0.$$
The lower gain over $D(g)$ that these give is 0, and $D(h)-D(g)$ can be as low as
$-\lceil\log m\rceil-1-\log(1+\log(2m+2))$ by them. From the sheets (statements as
recorded; comparisons mine):
- Formula size. Filmus, Meir, Tal, Thm 8.1, p. 33, with Remark 7.8, p. 31 (K-05-PA 2.15):
  $L(h\diamond g)^{1+O(1/\sqrt{\log L(h\diamond g)})}\ge L(h)\mathrm{Adv}_s^2(g)/O(m^4)$ and
  $\mathrm{Adv}_s(g)\le m$; so it gives at most $L(h)/O(m^2)$ on the right, less than
  $L(h)\le L(h\diamond g)$, which restriction already gives (Lemma T's argument for
  formulas). My reading: it gives nothing for two random levels. Tal's Lemma 7.1 and
  GTT need inner parity or majority.
- Communication, with relations. Wu-4 (K-03b; Wu Thm 4.2, p. 23): outer the universal
  relation $U_m$, inner a random $f$ on $n$ bits, $CC(U_m\diamond KW_f)\ge m+n-O(\sqrt m)$
  for $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$. Chukhin and others, Cor. 2, p. 26:3:
  outer $\mathrm{XOR}_m$, inner random, strong composition. Me-1 (K-03b): outer every
  $f$, inner some $g$, strong composition. KM-2 (K-03a): $U_m\diamond U_n$. None has two
  random functions.
- Adversary bounds: at most $2\log m+O(1)$ per level in depth (Section 8).

**A case the sheets leave open, stated exactly** (heading changed in run 2; run 1 wrote
"the first case", which no sheet supports: first audit, minor m7). For
$t\colon\mathbb N\to\mathbb N$:
$$\mathrm{Atom}(t):\quad\exists m_0\ \forall m\ge m_0:\quad\Pr_{h,g}\big[D(h\diamond g)\ge D(g)+t(m)\big]\ \ge\ \tfrac12,$$
$h,g$ independent and uniform on $\{0,1\}^m\to\{0,1\}$, $D$ as in K-04, 1.1. Derived
here: Atom$(0)$ (Lemma T). For no $t$ with $t(m)\ge1$ for all large $m$ is Atom$(t)$
recorded in the sheets or derived here: no source found after a search under: S7, S9; T5, T10 (K-05-PA
Section 0); K-03a and K-03b sources. The case that K-04's threshold names is
$t(m)/\log m\to\infty$.

*Why both levels must be random* (derived). The existential two-level form is trivial:
let $m$ be even, $h$ on $m$ bits with $D(h)>m-1-\log(1+\log(2m+2))$ (Lemma T2), and
$g(x)=u(x_1,\dots,x_{m/2})$ with $u$ on $m/2$ bits of the same kind. Then
$D(g)\le\frac m2+\lceil\log\frac m2\rceil$ (Lemma 6a, dummies) and $D(g)\ge\frac m2-1-
\log(1+\log(m+2))$, while $D(h\diamond g)\ge D(h)$ (Lemma T; $g$ non-constant), so
$D(h\diamond g)-D(g)\ge\frac m2-O(\log m)$. So "there are $h,g$ with $D(g)\ge t(m)$ and
$D(h\diamond g)\ge D(g)+t(m)$" holds with $t(m)=\frac m2-O(\log m)$; this is the case $k=2$
of the step of K-04 Lemma 7 (variant with distinct functions), and it shows nothing for
large $k$. Whether Atom$(t)$ implies or is implied by $H(t)$ or $H'(t)$: **not argued**.

## 8. What adversary bounds give for $h\diamond g$

### 8.1 Which measures compose, and how (statements as recorded in K-05-PA)

| Measure | Composition law (source, number, page) | Formula-size bound |
| --- | --- | --- |
| sumPI | upper: $\mathrm{sumPI}(h(g_1,\dots,g_n))\le ab$ if $\mathrm{sumPI}(g_j)\le a$, $\mathrm{sumPI}(h)\le b$ (LLS Lemma 14, p. 5); exact for iterates, $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$ (Cor. 17, p. 6) | $\mathrm{sumPI}^2\le\mathrm{maxPI}^2\le CD(R_f)\le L(f)$ (Thm 24, p. 8) |
| maxPI | none in the sources read | Thm 24 |
| ADV (nonnegative) | exact: $\mathrm{ADV}_\alpha(h)=\mathrm{ADV}_\beta(f)$, $\beta_i=\mathrm{ADV}_{\alpha^i}(g_i)$; $a\cdot\mathrm{ADV}(f)\le\mathrm{ADV}(h)\le b\cdot\mathrm{ADV}(f)$ when $a\le\mathrm{ADV}(g_i)\le b$, $h=f\circ(g_1,\dots,g_k)$ on disjoint inputs (HLS 2005/06 Thm 3, Cor. 4, p. 3; HLS 2007 Thm 12, Cor. 14, p. 15) | $\mathrm{ADV}^2\le L$ (HLS 2007, p. 10, credited to LLS) |
| $\mathrm{ADV}^\pm$ (general) | lower: $\mathrm{ADV}^\pm_\alpha(h)\ge\mathrm{ADV}^\pm_\beta(f)$ (HLS 2007 Thm 13, p. 15); upper: $\mathrm{Adv}^\pm(f\circ g^n)\le\mathrm{Adv}^\pm(f)\gamma_2(J-G|\Delta)$ (LMRSS Lemma 5.1, p. 11), with $\gamma_2(J-G|\Delta)=\mathrm{Adv}^\pm(g)$ for Boolean $g$ (Thm 3.4, p. 5); lower $\mathrm{Adv}^\pm(f\circ g^n)\ge\mathrm{Adv}^\pm(f)\mathrm{Adv}^\pm(g)$ (Lemma 5.2, p. 11) | $(\mathrm{ADV}^\pm)^2\le C^D(R_f)\le L(f)$ (HLS 2007 Thm 7, p. 10) |
| soft adversary $\mathrm{Adv}_s$ (inner only) | $L(f\diamond g)^{1+O(1/\sqrt{\log L})}\ge L(f)\mathrm{Adv}_s^2(g)/O(m^4)$ (FMT Thm 8.1, p. 33); $\mathrm{Adv}_s\le n$ (Remark 7.8) | through Thm 8.1 |

LLS = Laplante, Lee, Szegedy, **sourced (version read: the preprint)**. HLS = Høyer,
Lee, Špalek. LMRSS = Lee, Mittal, Reichardt, Špalek, Szegedy. FMT = Filmus, Meir, Tal.

### 8.2 A per-level limit

**Certificate complexity** (the definition I use; **not recorded in the sheets**): for
$f$ on $n$ bits and $b\in\{0,1\}$, $C_b(f)=\max_{x\in f^{-1}(b)}\min\{|S|:\forall y\,
(y_S=x_S\Rightarrow f(y)=b)\}$. Taking $S=[n]$ shows $C_b(f)\le n$.

**Lemma A.** Let $\mu\in\{\mathrm{sumPI},\mathrm{ADV}\}$. For every total Boolean $h$ on
$m$ bits, every Boolean $g$ and every $k\ge1$:
(a) $\mu(h)\le m$; (b) $\mu(h\diamond g)\le m\,\mu(g)$; (c) $\mu(h^{\diamond k})\le m^k$;
(d) the formula-size bound $\mu^2\le L$ certifies at most $L(h^{\diamond k})\ge m^{2k}$,
and through Lemma D at most $D(h^{\diamond k})\ge2k\log m$: at most $2\log m$ per level,
the case $C=2$ of K-04 Prop. 5.

*Proof.* (a) sumPI: $\mathrm{sumPI}(h)\le\mathrm{maxPI}(h)$ (LLS Thm 24) $\le
\sqrt{C_0(h)C_1(h)}$ (LLS Lemma 33, total $h$) $\le m$. ADV:
$\mathrm{ADV}(h)\le\sqrt{C_0(h)C_1(h)}$ for total Boolean $h$ (HLS 2007, p. 2, stated there
with citation [Zha05, SS06], text layer) $\le m$. (b) sumPI: LLS Lemma 14 with
$a=\mathrm{sumPI}(g)$, $b=\mathrm{sumPI}(h)\le m$. ADV: HLS Cor. 4 (= HLS 2007 Cor. 14)
with all $g_i=g$, $b=\mathrm{ADV}(g)$: $\mathrm{ADV}(h\diamond g)\le\mathrm{ADV}(g)\,
\mathrm{ADV}(h)\le m\,\mathrm{ADV}(g)$. (c) Induction with $h^{\diamond(k+1)}=h\diamond
h^{\diamond k}$ (K-04, 1.2), base (a). (d) $\mu(h^{\diamond k})^2\le m^{2k}$; Lemma D. $\square$

**Ingredients and their status.** Sourced: LLS Thm 24, Lemma 14, Lemma 33 (version
read: the preprint); HLS 2005/06 Cor. 4; HLS 2007 Cor. 14 and the p. 2 statement (a
statement with citation, read on the text layer). Derived here: (c), (d), Lemma D.
**Without a source in the sheets:** the definition of $C_0,C_1$; that the sources use the
definition above is not checked.

**$\mathrm{ADV}^\pm$.** The composition law holds in both directions for Boolean
functions (8.1). The step that is missing is a bound $\mathrm{ADV}^\pm(h)\le c\,m$ for
every $h$ on $m$ bits. The sheets give $\mathrm{ADV}^\pm(h)\le\sqrt{L(h)}$ (HLS 2007
Thm 7), which allows $2^{m/2}$, and HLS 2007 Thm 2: $Q_\epsilon(h)\ge c_\epsilon
\mathrm{ADV}^\pm(h)$; combined with $Q_\epsilon(h)\le m$ it would give the bound. **The
ingredient with no source in the sheets: $Q_\epsilon(h)\le m$** (the query complexity of
a function on $m$ bits is at most $m$), or any direct $\mathrm{ADV}^\pm(h)=O(m)$. With it,
Lemma A holds for $\mathrm{ADV}^\pm$ with $c_\epsilon m$ in place of $m$, giving
$2\log m+O(1)$ per level. This agrees with K-05-PA 5.3 (scout's inference), which I have
now derived for sumPI and ADV with the one definitional gap stated.

**maxPI**: no composition statement in the sheets; its growth per level is not
determined here.

## 9. Status, and what an audit must check first

Table updated in run 2. "Run 2" marks a statement that run 2 added or changed.

| Statement | Status | Evidence |
| --- | --- | --- |
| Definition 1.1, Lemma O0 | derived | Section 1.1 |
| Lemma O2 | derived | Section 1.2 |
| Lemma O1 | derived | Section 2 |
| Lemma O3 | derived; (c) and (b) on the range computed | Section 2; `checks/K-05_oracle_depth.py`, `.log` (counts corrected in run 2) |
| Lemma O4 | derived | Section 2 |
| Lemma N | derived; small cases computed | Section 3; `checks/K-05_constructions.py`, `.log` (A) |
| Proposition E | derived | Section 3 |
| Remark 1 of Section 3 ($H'$ version), run 2: argument written out | derived | Section 3 |
| Definition R, Lemma M, Corollary M of run 1 | **withdrawn** (degenerate; first audit, M1) | Section 4.1 |
| Definition R (run 2), Lemma R0 (run 2), Lemma M (run 2), Corollary M (run 2) | derived; arithmetic steps of R0 and Cor. M (b) computed on a range; the P2 count of "What Corollary M does not say" computed | Section 4.1; `checks/K-05_constructions.py` (C4, C5); `checks/K-05_oracle_depth.py` (5) |
| Table 4.2 | statements of the sheets (sourced); last column my comparison (derived) | M-06, K-05-PA |
| Lemma D, Lemma P, Lemma F | derived; Lemma P's circuit computed | Section 5.2; `checks/K-05_constructions.py` (B) |
| Lemma C, Corollary C | derived; the first display of Lemma C and Cor. C (a), (b) on the **Ta-1 reading** (a reading of a sourced statement; run 2 marks it); the upper bounds of Lemma C and Cor. C (c) without it | Section 5.3 |
| Verdict on the scout's remark (row B5) | derived; precision (2) on the Ta-1 reading | Section 5.4 |
| Section 6, verdicts on N9; corrected form of sentence 5 (run 2) | derived (sentences 2 to 4 restate K-03a, sourced); sentence 5 case (ii) on the Ta-1 reading; its arithmetic facts computed on a range | Section 6; `checks/K-05_constructions.py` (C1 to C3) |
| Lemma T, Lemma T$'$ (run 2), Lemma T2, Atom$(t)$ as stated | derived | Section 7 |
| Lemma A | derived from sourced statements; one definition without source | Section 8 |

**An audit should check first** (run 2):
1. Definition R (run 2): that it ties the gate fan-in and the charge to the input length
   as N8 and Def. 11 (M-06 1.1) do; the degenerate cases (i) to (iii); Lemma R0's count,
   in particular the leaf bound $2^{\beta d}$ and the label count.
2. Corollary M (run 2): that $k=\lceil m/\log m\rceil$ is in $K(m)$ in N8's case, and that
   "What Corollary M does not say" claims no more than is shown.
3. Section 6, sentence 5: the three cases of the corrected form; that every statement of
   the note agrees with them (the check at the end of sentence 5); the FMT-1 comparison
   in case (iii), with its reading of the $O$-notation.
4. Lemma T$'$: that the proof of "$\ge D(h)$" in Lemma T uses neither $m'=m$ nor that
   $h$ is non-constant.
5. Remark 1 of Section 3, now written out: the restriction (N$'$) with a different
   relevant set per level.
6. The marks of the Ta-1 reading, and the list of what stands without it (Section 5.3).

**Not verified here.** Every statement of a source is taken from a sheet; I opened no
source. The constant $c_1$ is a reading of Ta-1 (Section 5.3), supported by the first
audit's reading of Tal's page images, not stated in the source. The HLS 2007 p. 2 bound
$\mathrm{ADV}\le\sqrt{C_0C_1}$ is a cited statement, read by the scout on the text layer.
In Section 6, sentence 5 (iii): the reading that the $O(m^4)$ of FMT-1 is at least 1
and its exponent at least 1; MS-1 is not used, and the two steps that would connect it
to depth are not taken. The floating-point step of `checks/K-05_oracle_depth.py` (the
last inequality of Lemma O3 b) is checked with a margin, not in exact arithmetic; the
inequality itself is argued in the text. Part C of `checks/K-05_constructions.py` checks
on finite ranges, in floating point except C5's first test; the facts are argued in the
text for all values.
