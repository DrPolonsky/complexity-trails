# T-09. Existence of odd meager hypergraphs: Gurevich and Shelah, Theorem 3.1

Builder run 1 of 7 Dec 2026. Hand-in: `ledger/2026-12-07-T-09-builder-1.md`. Audit:
`ledger/2026-12-07-T-09-auditor-1.md` (run 138, pass, four minor defects). Chair's
ruling: `ledger/2026-12-07-T-02-chair-2.md`. Builder run 2 of 7 Dec 2026 corrected the
wording after the audit; its changes are listed in Section 10 and are not audited.

**Status.** Theorem 3.1 of Gurevich and Shelah: **proved (audited, run 138)**, by
Sections 3–5 (Theorem D, P1 to P4, Theorem E and the proof of Thm 3.1). The audit also
checked Lemmas 6.1 to 6.3. The statements quoted from the paper are **sourced**, read
in full text on page images. The computations of Section 8 are **computed**; they test
nothing in general.

## 0. Result in brief

- The printed proof (journal, pp. 554–558) goes through. Section 7 lists thirteen
  local defects (eleven from run 1, two added in run 2 from the audit): typos,
  constants that work only for large $n$, citations left out, and one step left
  implicit (the mutual independence in Lemma 3.4). None of them stops the argument.
- Oddness is not proved by a rank argument. The paper proves a deterministic theorem
  (Thm 2.3.1): four conditions on $H$ make the hypergraph left after deleting the
  "red" vertices odd and $l$-meager. Two first-moment lemmas (3.3, 3.4) give the two
  conditions that yield oddness.
- Below is a complete proof with every estimate explicit (Sections 3–5). Its only
  change to the paper's argument is the choice of constants.
- Range of $n$: with $0<\varepsilon<1/(2l+3)$ and $p=n^{-2+\varepsilon}$, the
  construction works for every $n$ divisible by 4 with $n\ge16$ and $F(n)<1$, where
  $F$ is the explicit function of Section 5. $F(n)\to0$. For
  $(l,\varepsilon)=(2,1/8)$ this holds for all $n\ge 10^{33}$ (Section 8). That is
  astronomically large, but the theorem needs only existence.
- Proposition U needs, for each $k_0\ge0$, an odd $(3k_0+2)$-meager hypergraph.
  Theorem 3.1 as stated gives it (Section 2).

## 1. Source and read depth

Gurevich and Shelah, "On finite rigid structures", J. Symbolic Logic 61 (1996)
549–562, doi 10.2307/2275675. Copy:
`sources/pdf/Gurevich-Shelah-1996-finite-rigid-structures-JSL-published-ShelahArchive.pdf`
(cover page + pp. 549–562; journal page $q$ is PDF page $q-547$).

- **Read in this run on page images at 200 dpi, full text:**
  - p. 551: Defs 2.1.1 and 2.1.2, Lemma 2.1.1;
  - pp. 552–554: Section 2.2 and Section 2.3 up to Lemma 2.3.3 with proofs;
  - p. 555: Def 2.3.1, Thm 2.3.1 and its proof, Section 2.4 up to Lemma 2.4.2;
  - p. 556: Thm 2.4.1, Thm 3.1, the remark after it, the start of the proof, Claim 3.1;
  - p. 557: Lemmas 3.1–3.3 with proofs, Lemma 3.4 and the start of its proof;
  - p. 558: the end of the proof of Lemma 3.4, "Theorem 3.1 is proved", Defs 4.1, 4.2.
- So Sections 2.3 and 3 were read in full, with every proof.
- **Compared:** arXiv math/9411236, TeX source
  `sources/pdf/Gurevich-Shelah-1996-finite-rigid-structures-arXiv-math9411236-source.tex`,
  ll. 407–498 (Section 2.3) and ll. 570–707 (Section 3), read in full.
- **This note follows the journal version.** The differences in these parts are listed
  in Section 7.3.

## 2. Statements

**Definitions** (journal pp. 551, 554, 555; checked against the page images and against
`notes/t/T-01-statement-sheet.md`, which agrees). A hypergraph is $H=(U,T)$ with $U$
finite and nonempty and $T$ a set of 3-element subsets of $U$. For $X\subseteq U$:
$\|X\|=|X|$, and the weight $[X]$ is the number of $h\in T$ with $h\subseteq X$.

- $X$ is *dense* if $X\neq\emptyset$ and $|X|\le2[X]$. $H$ is *$l$-meager* if no dense
  $X$ has $|X|\le 2l$.
- $X$ is *super-dense* if $X\ne\emptyset$ and $|X|<2[X]$. $H$ is *$l$-modest* if no
  super-dense $X$ has $|X|\le2l$.
- $H$ is *odd* if every nonempty $X\subseteq U$ has some $h\in T$ with $|h\cap X|$ odd.
- $x\ne y$ are *adjacent* if $\{x,y\}\subseteq h$ for some $h\in T$.
- A *red block* is a minimal dense set of cardinality $\le 2l$ (minimal under
  inclusion among dense sets). A vertex is *red* if it lies in a red block, else
  *green*. The *green sub-hypergraph* is $G=(W,\{h\in T:h\subseteq W\})$, $W$ the set
  of green vertices.

Nonemptiness of dense sets is implicit in the paper ($[X]$ is defined for nonempty $X$).
A set with $|X|\le3$ is never dense, since then $[X]\le1$ and $[X]=1$ only if $|X|=3$.

**Theorem 3.1** (journal p. 556, read in full). "For any integers $l\ge2$ and $N>0$,
there exists an odd $l$-meager hypergraph of cardinality $>N$." The remark after it
claims, without proof, an odd $l$-meager hypergraph of cardinality exactly $N$ for
every large $N$, and says that this is not needed. It is not proved here either.

**The form U needs** (`notes/t/T-02-proposition-U.md`, 6.2, 6.3 step 1, 6.4). For each
$k_0\ge0$ one odd $(3k_0+2)$-meager hypergraph, and for part (b) one odd
$(3k_1+5)$-meager hypergraph, i.e. $k_0=k_1+1$. The proof of U uses one hypergraph
per $k_0$ and no bound on its size. Theorem 3.1 with $l=3k_0+2\ge2$ and any $N$ gives
this. Also, $l$-meager implies $l'$-meager for $l'\le l$.

## 3. The deterministic half: Theorem 2.3.1

Throughout this section, $l\ge2$ and $H$ is $(2l+2)$-modest.

**Fact 0.** If $V$ is dense and $|V|\le4l+4$, then $|V|=2[V]$. *Proof.* $V$ is not
super-dense, so $|V|\ge2[V]$; being dense, $|V|\le2[V]$. $\square$

**Fact R** (no modesty needed). Every dense $X$ with $|X|\le 2l$ contains a red block.
*Proof.* Take an inclusion-minimal dense subset $B\subseteq X$. A dense subset of $B$
is a dense subset of $X$, so $B$ is minimal among all dense sets, and $|B|\le2l$.
$\square$

**Lemma A** (paper Lemma 2.3.1). Distinct red blocks are disjoint. Hence every red
vertex lies in exactly one red block.

*Proof.* Let $X\ne Y$ be red blocks with $Z=X\cap Y\ne\emptyset$.
1. $Z\ne X$: otherwise $X\subsetneq Y$, against the minimality of $Y$.
2. So $Z$ is a nonempty proper subset of $X$. By minimality it is not dense:
   $|Z|>2[Z]$.
3. Put $V=X\cup Y$, so $|V|\le4l$. A hyperedge inside both $X$ and $Y$ lies inside $Z$.
   Hence $[V]\ge[X]+[Y]-[Z]$.
4. By Fact 0, $|X|=2[X]$ and $|Y|=2[Y]$. Then
   $$|V|=|X|+|Y|-|Z|<2[X]+2[Y]-2[Z]\le2[V].$$
5. So $V$ is super-dense with $|V|\le4l+4$, against modesty. $\square$

**Lemma B** (paper Lemma 2.3.2). Adjacent red vertices lie in the same red block.

*Proof.* Let $x\in X$, $y\in Y$ with $X\ne Y$ red blocks, and $h\ni x,y$.
1. By Lemma A, $X\cap Y=\emptyset$. So no hyperedge lies inside both, and
   $h\not\subseteq X$, $h\not\subseteq Y$.
2. Put $V=X\cup Y\cup h$. Then $|V|\le|X|+|Y|+1\le4l+1$ and $[V]\ge[X]+[Y]+1$.
3. By Fact 0, $|V|\le2[X]+2[Y]+1<2[V]$. This contradicts modesty. $\square$

**Lemma C** (paper Lemma 2.3.3). No green vertex is adjacent to two distinct red
vertices.

*Proof.* Let $b$ be green, adjacent to red $x\ne x'$ through $h\ni b,x$ and
$h'\ni b,x'$. Let $X,X'$ be the red blocks of $x,x'$ (Lemma A). Then
$b\notin X\cup X'$. Put $V=X\cup X'\cup h\cup h'$. In each case $V$ is super-dense with
$|V|\le4l+4$, against modesty.
- *Case $h=h'$.* Then $h=\{b,x,x'\}$, so $x,x'$ are adjacent, and $X=X'$ by Lemma B.
  So $V=X\cup\{b\}$, with $|V|=2[X]+1$ and $[V]\ge[X]+1$. Hence $|V|<2[V]$, and
  $|V|\le2l+1$.
- *Case $h\ne h'$, $X=X'$.* Write $h=\{b,x,u\}$ and $h'=\{b,x',u'\}$. Then
  $V\subseteq X\cup\{b,u,u'\}$, so $|V|\le2[X]+3$. Neither $h$ nor $h'$ lies inside
  $X$, since $b\notin X$, so $[V]\ge[X]+2$. Hence $|V|<2[V]$, and $|V|\le2l+3$.
- *Case $X\ne X'$.* Then $h\ne h'$, by the first case. $X\cap X'=\emptyset$ by
  Lemma A. As before, $|V|\le2[X]+2[X']+3$. The hyperedges inside $X$, those inside
  $X'$, and $h$, $h'$ are pairwise distinct, so $[V]\ge[X]+[X']+2$. Hence $|V|<2[V]$,
  and $|V|\le4l+3$. $\square$

**Theorem D** (paper Thm 2.3.1, journal form). Let $l\ge2$, let $H=(U,T)$ with
$|U|=n$, and let $0<n'<n$. Suppose:
- (M) $H$ is $(2l+2)$-modest;
- (R) fewer than $n'$ vertices are red;
- (L) every $X$ with $|X|\ge n'$ has $[X]\ge1$;
- (S) every nonempty $X$ with $|X|<n'$ has some $x\in X$ and distinct $h_1,h_2\in T$
  with $h_1\cap X=h_2\cap X=h_1\cap h_2=\{x\}$.

Then the green sub-hypergraph $G$ has more than $n-n'$ vertices, and it is odd and
$l$-meager.

*Proof.*
1. *Size.* By (R), $|W|>n-n'>0$. So $G$ is a hypergraph.
2. *$l$-meager* (uses neither (M) nor (L), (S)). Let $X\subseteq W$ with $|X|\le2l$
   be dense in $G$. The weight of $X$ in $G$ equals its weight in $H$, so $X$ is dense
   in $H$. By Fact R, $X$ contains a red block, hence a red vertex. This contradicts
   $X\subseteq W$.
3. *Odd, large sets.* Let $X\subseteq W$ be nonempty with $|X|\ge n'$. By (L) some
   $h\in T$ has $h\subseteq X\subseteq W$. So $h$ is a hyperedge of $G$, and
   $|h\cap X|=3$.
4. *Odd, small sets.* Let $X\subseteq W$ be nonempty with $|X|<n'$, and take
   $x,h_1,h_2$ from (S). Then $|h_1\cap X|=|h_2\cap X|=1$. If $h_1\subseteq W$ or
   $h_2\subseteq W$, that hyperedge belongs to $G$ and we are done.
5. Otherwise $h_1$ has a red vertex $r_1$ and $h_2$ a red vertex $r_2$. Both differ
   from $x$, since $x\in X\subseteq W$. As $h_1\cap h_2=\{x\}$, $r_1\ne r_2$. So the
   green vertex $x$ is adjacent to two distinct red vertices, against Lemma C, which
   uses (M). $\square$

## 4. The probabilistic half, with explicit bounds

**Setup.** Fix $l\ge2$ and a real $\varepsilon$ with $0<\varepsilon<1/(2l+3)$. Put
$\delta:=1-(2l+3)\varepsilon\in(0,1)$. Let $n\ge16$ with $4\mid n$, $U=\{1,\dots,n\}$,
$p:=n^{-2+\varepsilon}\in(0,1)$. Put each 3-subset of $U$ into $T$ independently with
probability $p$, and set $n'=n/4$. This is the paper's construction (p. 556); only
$n\ge16$ is added.

**Elementary facts.**
- (E1) $1-p\le e^{-p}$, so $(1-p)^x\le e^{-px}$ for $x\ge0$. The paper's Claim 3.1
  proves this with strict inequality; only this upper half is used.
- (E2) $\binom nm\le n^m/m!$.
- (E3) For fixed $X$ with $|X|=m$ and $k\ge1$:
  $\mathbf P\big[[X]\ge k\big]\le\binom{\binom m3}{k}p^k$. This is a union bound over
  the $k$-sets of triples inside $X$.
- (E4) If $n\ge8$ then $\binom{n/4}2\ge n^2/64$, since $n/4-1\ge n/8$. If $n\ge16$ then
  $\binom{n/4}3\ge n^3/1536$, since $n/4-1\ge n/4-2\ge n/8$.

**Lemma P1** (paper Lemma 3.1). $\mathbf P[\neg\mathrm{(M)}]\le C_1n^{-\delta}$, where
$k_m:=\lfloor m/2\rfloor+1$ and
$C_1:=\sum_{m=3}^{4l+4}\binom{\binom m3}{k_m}\big/m!$.

*Proof.*
1. $X$ with $|X|=m$ is super-dense iff $[X]\ge k_m$, the least integer $>m/2$. This is
   impossible for $m\le2$.
2. By the union bound with (E2) and (E3),
   $$\mathbf P[\neg\mathrm{(M)}]\le\sum_{m=3}^{4l+4}\binom nm\binom{\binom m3}{k_m}p^{k_m}
   \le\sum_{m=3}^{4l+4}\frac{\binom{\binom m3}{k_m}}{m!}\,n^{\,m-2k_m+\varepsilon k_m}.$$
3. Here $m\le2k_m-1$ and $k_m\le(4l+4)/2+1=2l+3$. So the exponent is
   $\le-1+(2l+3)\varepsilon=-\delta$. Since $n\ge1$, each power is $\le n^{-\delta}$.
   $\square$

**Lemma P2** (paper Lemma 3.2). $\mathbf P[\neg\mathrm{(R)}]\le4C_2n^{-1+l\varepsilon}
\le4C_2n^{-\delta}$, where $j_m:=\lceil m/2\rceil$ and
$C_2:=\sum_{m=4}^{2l}\binom{\binom m3}{j_m}\big/(m-1)!$.

*Proof.*
1. Let $r$ be the number of red vertices. A red vertex lies in a dense set $X$ with
   $4\le|X|=m\le2l$. Such an $X$ has $[X]\ge m/2$, i.e. $[X]\ge j_m$.
2. For a fixed vertex $v$ there are $\binom{n-1}{m-1}$ sets of size $m$ that contain
   it. By (E3) and linearity of expectation,
   $$\mathbf E[r]\le\sum_{m=4}^{2l}n\binom{n-1}{m-1}\binom{\binom m3}{j_m}p^{j_m}
   \le\sum_{m=4}^{2l}\frac{\binom{\binom m3}{j_m}}{(m-1)!}\,n^{\,m-2j_m+\varepsilon j_m}
   \le C_2\,n^{l\varepsilon},$$
   since $m-2j_m\le0$ and $j_m\le l$.
3. By Markov's inequality, $\mathbf P[r\ge n/4]\le4\mathbf E[r]/n$.
4. Finally, $-1+l\varepsilon<-\delta$. $\square$

**Lemma P3** (paper Lemma 3.3). $\mathbf P[\neg\mathrm{(L)}]\le
\exp\!\big(n\log2-n^{1+\varepsilon}/1536\big)$.

*Proof.*
1. If some $X$ with $|X|\ge n/4$ has weight 0, so does each of its subsets of size
   $n/4$. There are at most $2^n$ such subsets.
2. For a fixed $X$ of size $n/4$, by (E1) and (E4),
   $\mathbf P\big[[X]=0\big]=(1-p)^{\binom{n/4}3}\le\exp(-pn^3/1536)
   =\exp(-n^{1+\varepsilon}/1536)$. $\square$

**Lemma P4** (paper Lemma 3.4). $\mathbf P[\neg\mathrm{(S)}]\le
\exp\!\big(2n\,e^{-n^{\varepsilon}/64}\big)-1$.

*Proof.*
1. Fix a nonempty $X$ with $|X|=m<n/4$. Let $Y$ be the even and $Z$ the odd elements
   of $U\setminus X$. $U$ has $n/2$ of each, so $|Y|,|Z|\ge n/2-m>n/4$.
2. For $x\in X$, let $A_x$ be the event that $\{x,y_1,y_2\}\in T$ for some
   $y_1,y_2\in Y$. Let $B_x$ be the same with $Z$.
3. If $A_x\wedge B_x$ holds, then $h_1=\{x,y_1,y_2\}$ and $h_2=\{x,z_1,z_2\}$ witness
   (S) for $X$:
   - $h_i\cap X=\{x\}$, because $Y,Z\subseteq U\setminus X$;
   - $h_1\cap h_2=\{x\}$, because $Y\cap Z=\emptyset$; so $h_1\neq h_2$.
4. Hence $X$ violates (S) only if $\neg(A_x\wedge B_x)$ for every $x\in X$.
5. By (E1) and (E4),
   $\mathbf P[\neg A_x]=(1-p)^{\binom{|Y|}2}\le(1-p)^{\binom{n/4}2}\le e^{-pn^2/64}
   =e^{-n^\varepsilon/64}$. The same holds for $B_x$. So
   $\mathbf P[\neg(A_x\wedge B_x)]\le\beta:=2e^{-n^\varepsilon/64}$.
6. *Independence* (left implicit in the paper). The event $\neg(A_x\wedge B_x)$
   depends only on the coins of the triples $\{x,u,w\}$ with $u,w\in U\setminus X$.
   Such a triple meets $X$ exactly in $x$. So for distinct $x\in X$ these sets of
   triples are pairwise disjoint. The events, being functions of pairwise disjoint
   blocks of independent coins, are mutually independent. Hence
   $\mathbf P[X\text{ violates (S)}]\le\beta^m$.
7. By the union bound,
   $$\mathbf P[\neg\mathrm{(S)}]\le\sum_{m=1}^{n/4-1}\binom nm\beta^m\le(1+\beta)^n-1
   \le e^{n\beta}-1.\qquad\square$$

## 5. Conclusion and the range of $n$

**Theorem E** (explicit form of Thm 3.1). Let $l\ge2$, $0<\varepsilon<1/(2l+3)$,
$\delta=1-(2l+3)\varepsilon$, $n\ge16$, $4\mid n$. Put
$$F(n):=(C_1+4C_2)\,n^{-\delta}+\exp\!\Big(n\log2-\frac{n^{1+\varepsilon}}{1536}\Big)
+\Big(\exp\!\big(2n\,e^{-n^{\varepsilon}/64}\big)-1\Big).$$
If $F(n)<1$, there is an odd $l$-meager hypergraph whose number of vertices is greater
than $3n/4$ and at most $n$.

*Proof.* By P1–P4, (M), (R), (L), (S) hold together with probability at least
$1-F(n)>0$. Take such an outcome and apply Theorem D with $n'=n/4$. $\square$

**$F(n)\to0$.**
- $n^{-\delta}\to0$, because $\delta>0$.
- $n^{1+\varepsilon}/1536-n\log2\to\infty$.
- $2ne^{-n^\varepsilon/64}\to0$, so the last term tends to $e^0-1=0$.

**Monotonicity** (real $n$). Each term of $F$ is nonincreasing once
$n^\varepsilon\ge\max(1536,\,64/\varepsilon)$:
- The first term is decreasing.
- The derivative of $n\log2-n^{1+\varepsilon}/1536$ is
  $\log2-(1+\varepsilon)n^\varepsilon/1536<0$ when $n^\varepsilon\ge1536$.
- The derivative of $\log(2ne^{-n^\varepsilon/64})$ is $(1-\varepsilon n^\varepsilon/64)/n\le0$
  when $n^\varepsilon\ge64/\varepsilon$.

So if $n_0$ satisfies both bounds and $F(n_0)<1$, then $F(n)<1$ for every $n\ge n_0$.

**Proof of Theorem 3.1.** Given $l\ge2$ and $N>0$, fix $\varepsilon$ as above. Take
$n$ divisible by 4 with $n\ge\max(16,2N)$ and $F(n)<1$; such $n$ exist since
$F(n)\to0$. Theorem E gives an odd $l$-meager hypergraph with more than
$3n/4\ge3N/2>N$ vertices. $\square$

**Exact parameters.** The paper fixes neither $\varepsilon$ nor the threshold. This
note takes $p=n^{-2+\varepsilon}$, any $\varepsilon\in(0,1/(2l+3))$, $n'=n/4$, $4\mid n$,
$n\ge16$, and the constants $1/1536$ and $1/64$ in place of the paper's unspecified
$c$. The values of $n_0$ for three choices are in Section 8, Part A.

## 6. Lemmas used by the computation

**Lemma 6.1.** For $l\ge1$, $H$ has a dense set of size $\le2l$ iff some family
$F\subseteq T$ with $1\le|F|=j\le l$, connected (its hyperedges form a connected
intersection graph), has $|\bigcup F|\le2j$. The red blocks are exactly the
inclusion-minimal sets among such unions.

*Proof.*
- ($\Leftarrow$) $W=\bigcup F$ has $[W]\ge j$ and $|W|\le2j\le\min(2[W],2l)$.
- ($\Rightarrow$) Let $X'$ be a minimal dense subset of a dense set of size
  $\le2l$, and $s=|X'|\ge4$.
  - (a) Every $v\in X'$ lies in a hyperedge inside $X'$. Otherwise
    $X'\setminus\{v\}$ is nonempty, of the same weight, and dense.
  - (b) The hyperedges inside $X'$ form a connected family. Otherwise, by (a),
    $X'=A\sqcup B$ with $A,B$ nonempty and $[X']=[A]+[B]$. Then
    $|A|+|B|\le2[A]+2[B]$, so $A$ or $B$ is dense.
  - (c) Any $j:=\lceil s/2\rceil$ hyperedges inside $X'$ have union $X'$. Their union
    $W$ has $[W]\ge j\ge s/2\ge|W|/2$, so $W$ is dense, and $W=X'$ by minimality.
  - (d) $[X']\ge s/2$, so $[X']\ge j$. By (b), grow a connected subfamily of exactly
    $j$ hyperedges inside $X'$. By (c) its union is $X'$, with $s\le2j$ and $j\le l$.
- (Red blocks) Members of the family of unions are dense of size $\le2l$. Each red
  block is a member, by (d). A minimal member contains a red block (Fact R), which is
  a member, so the two are equal. $\square$

**Lemma 6.2** (girth form). For $l\ge2$, $H$ is $l$-meager iff its incidence graph has
no cycle of length $\le2l$. The incidence graph is bipartite on $U\sqcup T$, with
$v\sim h$ iff $v\in h$. Consequently, if $H$ is $l$-meager and $t\notin T$ is a
triple, then $H+t$ is $l$-meager iff no two vertices of $t$ are joined in $H$ by a
path through at most $l-1$ hyperedges.

*Proof.*
- ($\Leftarrow$) Suppose $H$ is not $l$-meager. Lemma 6.1 gives $F$ with $j\le l$ and
  $u:=|\bigcup F|\le2j$. The incidence graph restricted to $F\sqcup\bigcup F$ has
  $j+u$ nodes and $3j$ links. If it were a forest with $c\ge1$ components, then
  $3j=j+u-c$, so $u=2j+c>2j$. Hence it has a cycle. That cycle passes at most
  $j\le l$ hyperedge nodes, so its length is $\le2l$.
- ($\Rightarrow$) Let $v_1,h_1,\dots,v_t,h_t$ be a cycle with $2\le t\le l$ and
  $v_i,v_{i+1}\in h_i$. Then $W=h_1\cup\dots\cup h_t$ contains the $v_i$ and at most
  one more vertex from each $h_i$. So $|W|\le2t\le2[W]$, and $W$ is dense with
  $|W|\le2l$.
- (Insertion) A cycle of length $\le2l$ in $H+t$ must pass the node $t$, entering and
  leaving through two vertices $a,b\in t$. The rest is an $a$–$b$ path in the old
  graph of length $\le2l-2$, i.e. through at most $l-1$ hyperedges. Conversely, a
  shortest such path closes to a cycle. $\square$

Lemma 6.2 is not in the paper in this form. Its Thm 2.2.1 describes minimal dense
sets as witnessed cycles in modest hypergraphs. No literature search was made for
Lemma 6.2. It is used only by the computation, not by the proof of Theorem 3.1.

**Lemma 6.3** (oddness and rank). $H$ is odd iff the indicator vectors $1_h$ ($h\in T$)
span $\mathbb F_2^U$, i.e. the incidence matrix has rank $|U|$ over $\mathbb F_2$.

A *certificate* is a family $(S_v)_{v\in U}$ with $S_v\subseteq T$ and
$\sum_{h\in S_v}1_h=1_{\{v\}}$. It proves oddness directly: for nonempty $X$ and
$v\in X$,
$$\sum_{h\in S_v}|h\cap X|\equiv|X\cap\{v\}|=1\pmod 2,$$
so some $h\in S_v$ has $|h\cap X|$ odd.

*Proof.* The map $X\mapsto(|h\cap X|\bmod2)_h$ is linear. $H$ is odd iff its kernel is
$0$, iff the $1_h$ span $\mathbb F_2^U$. $\square$

An odd $H$ has $|T|\ge|U|$. So an odd $H$ is not $l$-meager when $|U|\le 2l$, since
then $U$ itself is dense (T-02, 6.6).

**Lemma 6.4** (connected unions; the reduction of the T-09 audit,
`ledger/2026-12-07-T-09-auditor-1.md`, Point 4, taken in here in builder run 2). $H$
is $l$-meager iff no union $W=\bigcup F$ of a connected family $F\subseteq T$ with
$|W|\le2l$ is dense. The number of hyperedges in $F$ is not bounded.

*Proof* (the audit's).
- If such a $W$ is dense, it is a dense set of size $\le2l$.
- Conversely, let $X$ be dense with $|X|\le2l$, and let $X'\subseteq X$ be a minimal
  dense subset, of size $s\ge4$.
  - (a) Every $v\in X'$ lies in a hyperedge inside $X'$. Otherwise $X'\setminus\{v\}$
    is nonempty, has the same weight, and is dense, against minimality.
  - (b) The family $E'=\{h\in T:h\subseteq X'\}$ is connected. Otherwise split
    $E'=E_1\sqcup E_2$, both nonempty and sharing no vertex, and put $A=\bigcup E_1$,
    $B=\bigcup E_2$. By (a), $A\sqcup B=X'$. Every $h\subseteq A$ lies in $E_1$, so
    $[A]=|E_1|$, $[B]=|E_2|$ and $[X']=[A]+[B]$. Then $|A|+|B|\le2[A]+2[B]$, so $A$
    or $B$ is a dense proper subset, against minimality.
  - Hence $X'=\bigcup E'$ is the union of a connected family, with
    $|X'|\le|X|\le2l$. $\square$

**Search M2 of the audit** (`checks/audit_T-09_verify.py`, function
`meager_by_connected_unions`). It enumerates every connected family whose union has at
most $2l$ vertices, growing each family by a hyperedge that meets the current union.
Every connected family has an order whose prefixes are connected, and unions only
grow, so the cut at $2l$ vertices loses no family. For each union $W$ it counts $[W]$
over all of $T$ and tests density. By Lemma 6.4, M2 decides $l$-meagerness exactly.
Unlike Lemma 6.1, it needs neither the bound $|F|\le l$ nor steps (c) and (d).

## 7. Does the printed proof go through?

**7.1 Verdict.** Yes. The journal proof proves Theorem 3.1 as stated, after the local
repairs below. Each repair is a line or two. Sections 3–5 carry them out.

**7.2 Defects found** (journal pages).
1. p. 554, Lemma 2.3.3, case $h=h'$: "$<2([X]+1)\le[V]$" should read "$\le2[V]$".
2. pp. 554–555: Lemmas 2.3.1–2.3.3 apply $(2l+2)$-modesty to $V$ without checking
   $|V|\le4l+4$. It holds: $|V|\le4l$, $4l+1$ and $4l+3$.
3. p. 554, Lemma 2.3.3 speaks of "the red block" of a red vertex. Its uniqueness is
   Lemma 2.3.1, used without mention.
4. p. 555, proof of Thm 2.3.1. "$G$ is obtained by removing all dense vertex sets of
   cardinality $\le2l$" needs Fact R and the equality of weights in $G$ and $H$. Both
   hold and are given in step 2 of Theorem D.
5. p. 557, Lemma 3.1: "$q_m<\dots$" is false as a strict inequality when $c=0$
   ($m=3$). Read "$\le$".
6. p. 557, Lemma 3.2: "$2k\le m+1<2l+1$" should read "$2k\le m+1\le2l+1$". The
   conclusion $k\le l$, hence $k\varepsilon<1$, stands. The arXiv text has
   "$2k\le m-1$", which is false, since $2k\ge m$.
7. pp. 557–558, Lemmas 3.3 and 3.4: "choose $c>0$ so small that
   $cn^3\le\binom{n/4}3$". No $c>0$ works for $n\in\{4,8\}$, and $c$ must not depend
   on $n$. Read "for all large $n$". This note takes $c=1/1536$ for $n\ge16$, and
   $1/64$ in Lemma 3.4 for $n\ge8$ (with $\le$; the paper's "<" needs a slightly
   smaller $c$).
8. p. 558: "$\mathbf P[\neg\sigma(x,X)\vee\neg\tau(x,Y)]$" should read $\tau(x,X)$.
9. p. 558: "$\mathbf P[X\text{ is bad}]<(\dots)^m$" uses the mutual independence of
   the events for the different $x\in X$. The paper does not state it. It holds (P4,
   step 6). This is the only step a reader must supply.
10. p. 557: "the green subgraph of $H$ is an odd $l$-meager graph" means hypergraph.
11. p. 557: "cardinality $>N$" uses green $>3n/4\ge3N/2$. This is not spelled out.

Two items of the same kinds, omitted in run 1 and reported by the T-09 audit (defect
2). [sourced: journal pp. 554 and 557, read in full on page images in builder run 2.]

12. p. 554, Lemma 2.3.2, and Lemma 2.3.3, case $X\ne X'$. The last step of each chain,
    "$\le2[V]$", counts the hyperedges inside the two red blocks separately and adds
    $h$ (resp. $h,h'$). This uses that the two red blocks are disjoint, which is Lemma
    2.3.1. Lemma 2.3.1 is not cited at these two places. In this note, Lemma B, step 1,
    and Lemma C, case $X\ne X'$, cite Lemma A for it. Of the same kind as item 3.
13. p. 557, Lemmas 3.1 and 3.2. Each display has strict inequalities whose sides are
    all 0 when $c=\binom Mk=0$, with $M=\binom m3$: in Lemma 3.1,
    $q_m<\binom nm cp^k<cn^mn^{(-2+\varepsilon)k}$; in Lemma 3.2,
    $n\binom{n-1}{m-1}cp^k<n\cdot n^{m-1}cp^k$. And $c=0$ exactly when $M<k$. Besides
    $m=3$ in Lemma 3.1 (item 5), this happens for $m\le2$ in Lemma 3.1 and for $m\le3$
    in Lemma 3.2. Read "$\le$". Of the same kind as item 5.

None of the thirteen is a gap.

**7.3 Journal against arXiv in these parts.**
- Thm 2.3.1, condition 4: the journal adds $h_1\cap h_2=\{x\}$; arXiv (TeX ll.
  482–484) has only $h_1\cap X=h_2\cap X=\{x\}$. With the arXiv condition one more
  step is needed [derived here]. If $|h_1\cap h_2|=2$, then $h_1\cup h_2$ is a 4-set
  of weight 2. It is dense, of size $4\le2l$, and minimal, because sets of size
  $\le3$ are never dense. So it is a red block, and $x$ is red, a contradiction. So
  the arXiv proof also goes through. In both versions, Lemma 3.4 delivers the
  stronger condition.
- Lemma 3.4: the journal statement adds "Almost surely".
- Lemma 3.2: see defect 6.
- Lemma 2.3.3: the arXiv text has "$\le[V]$" in the first and the third case; the
  journal corrects only the third.
- The remark after Thm 3.1: arXiv "precisely $N$"; journal "every sufficiently large
  $N$ … precisely $N$".

**7.4 What the issue anticipated and what was found.** The issue allowed that oddness
might need a rank argument for random sparse matrices. It does not. The paper's route
is deterministic given (M), (R), (L), (S). Those four are first-moment events, and the
only probabilistic subtlety is the mutual independence in P4.

## 8. Computation

Script `checks/T-09_sanity.py`, log `checks/T-09_sanity.log` (Python with `-I`, fixed
seed 20261207). Examples `checks/T-09_examples.json`, verifier
`checks/T-09_verify_examples.py`, log `checks/T-09_verify_examples.log`. The verifier
shares no code with the generator.

**Part A: the range of $n$ in Theorem E** [computed, floating point]. $F$ is
nonincreasing from $n^\varepsilon\ge\max(1536,64/\varepsilon)$ on (Section 5). At
$n_1$, a power of 10 above the point where $F$ crosses 1:

| $l$ | $\varepsilon$ | $C_1$ | $C_2$ | $F$ nonincreasing from | $n_1$ | $F(n_1)$ |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 1/8 | $1.12\cdot10^4$ | 1 | $10^{25.5}$ | $10^{33}$ | 0.84 |
| 3 | 1/10 | $7.99\cdot10^5$ | 15.5 | $10^{31.9}$ | $10^{60}$ | 0.80 |
| 5 | 1/14 | $2.83\cdot10^9$ | 1452 | $10^{44.6}$ | $10^{133}$ | 0.90 |

So, for example, for $l=2$, $\varepsilon=1/8$, the construction succeeds for every
$n\ge10^{33}$ divisible by 4. The first term $(C_1+4C_2)n^{-\delta}$ dominates. The
constants are crude. The theorem needs only that some $n$ works.

**Part B: random $H$ at the proof's parameters, moderate $n$** [computed].
$p=n^{-2+\varepsilon}$; $n=16,\dots,2000$; 10 to 200 samples per row (log, Part B).
- $H$ is $l$-meager in 5% to 75% of the samples. The share falls with $n$ for $l=5$
  and moves irregularly for $l=2,3$; the samples are small.
- $H$ is never odd. Its green sub-hypergraph is never odd either.
- The reason: at these sizes $H$ has fewer hyperedges than vertices. For example,
  at $n=1000$, $l=2$, the means are 397 hyperedges and 303 isolated vertices. An odd
  hypergraph needs $|T|\ge|U|$ (Lemma 6.3) and no isolated vertex.
- Condition (S) fails in every sample: no sample has minimum degree $\ge2$, which (S)
  needs for singletons. Condition (R) holds in 72% to 100% of the samples.
- The green sub-hypergraph was $l$-meager in every sample, as step 2 of Theorem D
  says it must be, unconditionally.

This is what the bounds predict. A heuristic estimate, not proved: the mean degree is
about $n^\varepsilon/2$. So isolated vertices disappear only once $n^\varepsilon$
exceeds about $2\log n$, i.e. $n\gtrsim10^{15}$ for $\varepsilon=1/8$.
**Small cases decide nothing about the theorem**, and at feasible sizes they do not
even reach the regime where the proof works.

**Part C: explicit odd $l$-meager hypergraphs** [computed]. These come from a random
greedy process, not the paper's process. It adds random triples that keep the
incidence girth $\ge2l+2$ (Lemma 6.2) and stops at rank $n$ over $\mathbb F_2$. All
three are in `checks/T-09_examples.json`, each with a certificate in the sense of
Lemma 6.3.

| $l$ | $n$ | $\vert T\vert$ | meager checked by | odd checked by |
| --- | --- | --- | --- | --- |
| 2 | 8 | 8 | definition (all 162 sets of size $\le4$); girth 6; generator: Lemma 6.1 | definition (all 255 sets); certificate |
| 3 | 22 | 22 | definition (all 110055 sets of size $\le6$); girth 8; generator: Lemma 6.1 | certificate |
| 5 | 200 | 200 | girth 12 (Lemma 6.2); generator: Lemma 6.1; M2 of the T-09 audit (Lemma 6.4): 21632 connected families, none dense | certificate; rank 200 (audit) |

The $l=2$ example, vertices $0,\dots,7$:
$\{0,1,7\},\{1,4,6\},\{2,3,4\},\{0,2,6\},\{0,4,5\},\{2,5,7\},\{1,3,5\},\{3,6,7\}$.
Any two of these triples share at most one vertex, and every vertex lies in three of
them.

- The greedy process found nothing for $l=2$ at $n=7$, for $l=3$ at $n\le21$, or for
  $l=5$ at $n=100$, within the seeds tried. This says nothing about whether smaller
  examples exist. No exhaustive search was made.
- The $l=5$ example covers $k_0=1$ of Proposition U ($l=3k_0+2=5$) in that one
  instance. U does not use it. Run 1 based its 5-meagerness on Lemmas 6.2 and 6.1,
  checked by two independent programs. The T-09 audit decided it exactly, without
  those lemmas, by Lemma 6.4 and its search M2: 21632 connected families with union of
  at most 10 vertices, none dense (`checks/audit_T-09_verify.py`, log
  `checks/audit_T-09_verify.log`, "ALL OK"). The audit also checked the proofs of
  Lemmas 6.1 to 6.3, and its girth test agrees. The definition was not checked
  directly: there are $2.4\cdot10^{16}$ sets of size at most 10.

## 9. Not verified

- [updated in run 2] Sections 2–8 were audited (run 138, pass). The corrections of
  run 2 (Section 10) are not audited.
- Section 8, Part A: the thresholds $n_0$ are computed in floating point. The claim
  "$F(n)<1$ for all $n\ge n_0$" rests on the monotonicity argument of Section 5 and on
  that value. The audit recomputed $F(n_1)$ in exact arithmetic with directed bounds
  (`checks/audit_T-09_bound.py`) and confirmed the table. The theorem does not depend
  on any particular $n_0$.
- Lemmas 6.2, 6.3 and 6.4 are used only by the computation. The audit checked 6.1 to
  6.3. Lemma 6.4 is the audit's own; run 2 restated it, and no audit has checked it.
- Builder run 2 read journal pp. 554 and 557 on page images (170 dpi), for items 12
  and 13 of Section 7.2. It did not rerun any script.
- The remark after Thm 3.1 (exact cardinality $N$) is neither proved in the paper nor
  here.
- pp. 552–553 (Section 2.2) were read, but their proofs were not checked. Nothing
  here uses them: Thm 2.2.1 is not used, as the paper itself says (p. 552).

## 10. Changes in builder run 2 (7 Dec 2026)

After the T-09 audit (`ledger/2026-12-07-T-09-auditor-1.md`, defects 1 to 3 and Point
4) and the chair's ruling (`ledger/2026-12-07-T-02-chair-2.md`). No proof step was
changed. Not audited.

| # | Location | Change | Basis |
| --- | --- | --- | --- |
| 1 | header, status line | status set to: proved (audited, run 138); audit, ruling and this list named | audit; ruling |
| 2 | §0, first bullet | eleven defects become thirteen; "mutual independence" | defects 2, 3 |
| 3 | §0, last bullet; §2, "The form U needs" | $k_0\ge1$ becomes $k_0\ge0$, and $l=3k_0+2\ge5$ becomes $\ge2$ | defect 1 |
| 4 | §4, P4 step 6 | "disjoint, and the events are independent" becomes "pairwise disjoint" and "mutually independent, being functions of pairwise disjoint blocks of independent coins" | defect 3 |
| 5 | §6, new Lemma 6.4 and the paragraph on M2 | the audit's reduction by connected unions, with its proof, credited to the audit | audit, Point 4 |
| 6 | §7.2, item 9; §7.4 | "independence" becomes "mutual independence" | defect 3 |
| 7 | §7.2, new items 12 and 13 and closing line | the two omitted slips, stated neutrally, checked on pp. 554 and 557 | defect 2 |
| 8 | §8, Part C, table row $l=5$ and the bullet on the $l=5$ example | 5-meagerness decided by the audit's M2 (Lemma 6.4), with the count; the audit's rank 200 added to the oddness cell | audit, Point 4 |
| 9 | §9, bullets 1, 2, 3, 4 | audit status; exact recomputation of $F$; status of Lemmas 6.1 to 6.4; pages read in run 2 | audit |
| 10 | §10 | this list | |

Defect 4 of the audit concerns the run-1 hand-in, which is not edited. The fact it
corrects (for $l=3$ the builder's verifier checks oddness by certificate only; the
audit checked it by definition) is recorded in `ledger/2026-12-07-T-09-builder-2.md`.
