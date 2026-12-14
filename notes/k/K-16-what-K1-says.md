# K-16. What kernel K1 says about the bridge

For the owner, 14 Dec 2026. **[p]** proved by a ruling; **[da]** derived in an audited note, not
ruled; **[ca]** computed, audited; **[s]** sourced; **[h]** derived here, not audited, tested
over its range by `checks/K-16_arith.py`. Places: Annex A.

*Terms.* De Morgan formulas, fan-in 2, depth in gates. $T=T_2^n$ (1 iff two of $n$ bits are 1),
$n=2^b$ unless said; $h^{\diamond k}$: $h$ at every node of the complete tree of height $k$;
$a(k)=D(T^{\diamond k})$; $\varepsilon(n)=\lim_k\frac{a(k)}k-\log n$. In $\mathrm{KW}_f$ Alice
holds $x\in f^{-1}(1)$, Bob $y\in f^{-1}(0)$, and they name $i$ with $x_i\ne y_i$; $\mathrm{CC}$
is its cost; $D(f)=\mathrm{CC}(\mathrm{KW}_f)$ for $f$ non-constant **[p]**. *One-sided coins*
$(c_0,p)$: a tree of depth $\le c_0$ per coin string; \"good\" reads the input of one player,
the voucher; each of the voucher's inputs has a fraction $\ge p$ of good strings, each correct
against all inputs of the other; $D^1=\inf(c_0+\log\frac1p)$. $\mathcal W_k$: Alice's witness
trees (K-12 §1.4); $\lambda_k=\log\ln|\mathcal W_k|$. $A$: an adversary bound in depth,
unrounded: $k\log2(n-1)$ (Khrapchenko, K-13) or $\log\mu^2$, $\mu$ sumPI or ADV (K-05 §8).
$H(t)$: for all large $m$ some $h$ on $m$ bits has $D(h^{\diamond k})\ge kt(m)$ for all $k\ge1$;
$H'(t)$: $k$ functions $h_i$; bridge hypothesis: $H(t)$ for a $t$ with $t/\log m\to\infty$
(K-06).

## 1. What is charged once, and what per level

*One level*, $b\ge2$: $a(1)=b+\lceil\log b\rceil$ **[da]**, the lower half on $L(T)\ge n\log n$
**[s]** (its printed proof uses a lemma not proved there; base 2 is a reading); exact values for
$n\le8$ agree **[ca]**. Khrapchenko gives $b+1$ and, for any sets, no more **[da]**; the excess
is $\lceil\log b\rceil-1$ **[h]**. *$k$ levels*, $b,k\ge1$: $a(k)\le kb+6k+\lceil\log b\rceil+1$
**[p]** (for any $n\ge2$ with $\lceil\log n\rceil$ for $b$). Its proof charges per level $b$
(Bob's bit, Alice's rank) and 1 (an index bit), unary codes of at most $5k$ in all, and once
$\lceil\log b\rceil+1$. *Why once:* one random system of colourings is named for all levels
**[da]**; it covers $\mathcal W_k$, $|\mathcal W_k|=\binom n2^{2^k-1}$ **[p]**; so for $b\ge2$,
$k\ge1$: $\lambda_k=\log(2^k-1)+\lambda_1$, $\lambda_1<\log b+0.4713$, $\lambda_k-\lambda_1<k$
**[h]**. *From below*, $b,k\ge1$: $a(k)\ge kb+\max(\lceil\log b\rceil,\lceil
k\log\frac{2(n-1)}n\rceil)$, the first term on the printed bound; for all $n\ge2$,
$\varepsilon(n)\ge1-\log\frac n{n-1}$ (both **[da]**, audited once); and $\varepsilon(2^b)\le6$
**[p]**. *Open:* the constant between; whether the lower terms add. *The saving shows* **[ca]**
in depth iff $\lceil\log b\rceil\ge7$, i.e. $n>2^{64}$; in size from $b=25$ (\"none\" for
$b\le24$, $k\le2000$: K-15 l. 178).

## 2. The ceiling

**[p]** For $m,k\ge1$, $h$ non-constant on $m$ bits, one-sided coins for
$\mathrm{KW}_{h^{\diamond k}}$, either voucher: $c_0+\log\frac1p>D(h^{\diamond k})-k\log
m-0.472$; for monotone $h$ and its monotone game, likewise with $D_m$. *Why:*
$\mathrm{CC}<c_0+\log\frac1p+\log\ln|X|+1$, $X$ the voucher's side, $|X|\ge2$ **[p]**; and
$|X|<2^{m^k}$. *Reading* **[da]**: such coins, however organised, save less than $\log
m+\frac{0.472}k$ per level; \"It says nothing about how small $D^1(\mathrm{KW}_f)$ itself is\"
(K-14 l. 326). If \"good\" reads both inputs: product coins save less than $2\log m+\frac1k$ per
level; joint goodness admits no bound $\alpha k\log m+\beta$ at $k=1$ (both **[da]**); \"For
$k\ge2$ nothing is proved here\" (K-14 l. 325). *Marked gap*, for $h=\bigvee_\pi g_\pi$ with
each 1-input in a fraction $\ge p$ of the $g_\pi$: for monotone $h,g_\pi$, Prop. 9.3 **[p]**
pays $\log\log M$ once with $c_0^m$, the largest cost of the monotone games of the $g_\pi$; with
the general cost, or $h$ not monotone, open (K-14 l. 1028 to 1033). Outside that setting, Thm
7.1 **[p]** treats non-monotone $h$ under its hypothesis $\mathrm H^\pm$, with a term paid once
(its remark (1) **[da]**).

## 3. What this means for the bridge (terms of K-06)

*$H(t)$.* For $n=2^b$, in the limit $T$ costs between $\log2(n-1)$ and $\log n+6$ per level: the
floor $\log m$ **[da]** plus a constant; no candidate. For $m,k\ge1$ and $h$ non-constant on $m$
bits: $D(h^{\diamond k})\ge kt(m)$ gives $D^1>k(t(m)-\log m-1)$, and $D^1\le D$ **[p]**; so the
bridge hypothesis, and its $H'$ form, read the same with $D^1$ for $D$ **[h]**. *Reason (3).*
One level pays $\lceil\log b\rceil$, on the printed bound **[da]**. So for $b,k\ge1$, $k$ levels
cost at least $(k-1)\lceil\log b\rceil-6k-1$ less than $k$ single levels, positive for some $k$
iff $b\ge65$ **[ca]**. Reading **[h]**: that is what naming one system once saves, and one-sided
coins take less than $\log m+\frac{0.472}k$ per level from $D$, lower order against $t(m)$. For
coins that read both inputs the files give the bounds of §2; for these and other devices reason
(3) stands. Pudlák's two-level example ($-\log\log n$) is printed without proof **[s]**.

## 4. What replaces K1 as the small case

*The atom* **[da]**. Atom$(t)$: for all large $m$, uniform independent $h,g$ on $m$ bits have
$D(h\diamond g)\ge D(g)+t(m)$ with probability $\ge\frac12$. Atom(0) holds; Atom$(t)$, $t\ge1$,
is open; its relation to $H$, $H'$ is not argued. *Tiny cases*: in the cells K-15b settles,
$D(\beta\diamond\beta)=2D(\beta)$ **[ca]** (three lower bounds derived, audited);
$D(T_2^4\diamond T_2^4)=6$ meets Khrapchenko. *Not known*, De Morgan depth:
$D(\oplus_3\diamond\oplus_3)\in\{7,8\}$, $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\in\{5,6\}$
(monotone: 6); Atom$(t)$, $t\ge1$; $D(f\diamond g)-D(f)-D(g)$ for uniform $f,g$ on 3, 4 bits,
and one-sided coins on them (in none of K-04, K-05, K-06, K-11 to K-15b, K-18). Iterated
$\mathrm{maj}_3$: these files give $4^k\le L\le5^k$ (leaves), not the base. For $b\le4$,
$\lceil\log b\rceil-1\le1$ **[h]**.

## 5. For the catalogue: "is the excess of union-bound type?" (builder's proposal)

For one-sided coins in witness form with $|\mathcal W|\ge2$, the test records the leftover
$\Delta=c_0+\log\frac1p-A$. By K-14 Lemma 2.2, items 3, 5 **[p]**,
$\mathrm{CC}<c_0+\log\frac1p+\log\ln|\mathcal W|+1$, so $D-A<\Delta+\log\ln|\mathcal W|+1$
**[h]**. The excess is of union-bound type when $\Delta$ is small against the last term. K1, one
level, $b\ge2$: the coins of K-14 §8 give $\Delta=0$; the excess, $\lceil\log
b\rceil-1+\log\frac n{n-1}$ on the printed bound, is below $\lambda_1+1$ **[h]**. $k$ levels,
$b\ge2$, $k\ge1$: the protocol of K-14 §4 gives $\Delta=4k+1+k\log\frac n{n-1}$, and
$\lambda_k+1<k+2+\log b$ **[h]** (K-14: $\lambda_k<k+1+\log b$ **[da]**). So $\Delta$ is of the
term's order; the lemma isolates the $\log b$ paid once, not the rest. A kernel fails when every
such protocol has large $\Delta$; by §2, for $\mathrm{KW}_{h^{\diamond k}}$, $\Delta>(D-A)-k\log
m-0.472$ for each **[h]**. With $A=\log\mu^2\le2k\log m$ **[da]** and $D(h^{\diamond k})\ge
kt(m)$: $\Delta>k(t(m)-3\log m)-0.472$ **[h]**. Beside it, not ranked: FKNN 1995, §3
(doi:10.1137/S0097539792235864): by K-11's reading a $\log\log$ naming cost shared by many
instances. No search was made for the test.

## Annex A. Statements, files, places, status (outside the page)

| § | Statement | File, place | Status |
| --- | --- | --- | --- |
| head | $D(f)=\mathrm{CC}(\mathrm{KW}_f)$: $D\le\mathrm{CC}$; $\mathrm{CC}\le D$ | K-12 Lemma 2.1, §2; K-14 Lemma 1.4, l. 104 to 119 | proved (`ledger/2026-12-13-K-12-chair-1.md`; `ledger/2026-12-14-K-14-chair-3.md`); the source of the Karchmer-Wigderson theorem is owed by K-01 |
| head | Khrapchenko's bound, measure and degree form | K-13 Lemma 3.1, Cor. 3.2, l. 188 to 229 | derived, audited once (`ledger/2026-12-14-K-13-auditor-1.md`), no ruling |
| 1 | $a(1)\le b+\lceil\log b\rceil$ (digit colourings) | K-13 Prop. 2.5, l. 163 to 176; K-12 §5.5, l. 459 to 469; K-14 §9 claim 2, l. 930 to 938 | derived, audited (K-12 §5.5: audited once, by the K-12 ruling) |
| 1 | $a(1)\ge b+\lceil\log b\rceil$, $n=2^b$ | K-13 Cor. 2.4, l. 152 to 161 | derived, audited once; rests on Fact 2.3 |
| 1 | Fact 2.3: $L(T_2^n)\ge n\log n$; printed proof via a lemma stated without proof; base 2 a reading | K-13 l. 138 to 150; K-11 §1.2; NRW 1990 Cor. 3.1, p. 96, doi:10.1109/SCT.1990.113958 | sourced (statement read on the page image; proof in print rests on an unproved lemma) |
| 1 | $a(k)\ge\lceil k\log2(n-1)\rceil$, all $n\ge2$, $k\ge0$ | K-13 Thm. 3.4, l. 286 to 301 | derived, audited once |
| 1 | Khrapchenko's measure of $T^{\diamond k}$ is at most $(2(n-1))^k$ for every choice of sets | K-13 Prop. 5.2, l. 390 to 412 | derived, audited once |
| 1 | One level exceeds the adversary bound by $\lceil\log b\rceil-1$ ($b\ge2$) | here; `checks/K-16_arith.log` part A | derived here (arithmetic), under Fact 2.3 |
| 1 | Exact $D(T_2^n)$, $n\le8$: 1, 3, 3, 4, 4, 5, 5 | K-15 table 3.2, l. 258 to 266 | computed, audited (`ledger/2026-12-13-K-15-auditor-1.md`) |
| 1 | Theorem 27; Theorem 6.1 (general $n$) | K-12 §5, l. 359 to 365; §6, l. 473 to 498 | proved (K-12 ruling) |
| 1 | The cost term by term: per level $r_j+b$, $\sum r_j\le5k$, once $k+1+\lceil\log b\rceil$ | K-12 §5.4, l. 442 to 445 | in the proof of Theorem 27 (ruled proved); not a statement the ruling lists |
| 1 | The protocol is a one-sided coin protocol in witness form; $c_0+\log\frac1p=kb+5k+1$; $\log\ln|\mathcal W|<k+1+\log b$ | K-14 §4, l. 334 to 373 | derived, audited (weaker-status item 2 of the K-14 ruling) |
| 1 | $|\mathcal W_k|=\binom n2^{2^k-1}$ | K-12 Lemma 4.1, §4 | proved |
| 1 | $\lambda_k=\log(2^k-1)+\lambda_1$; $\lambda_1<\log b+1+\log\ln2<\log b+0.4713$; $\lambda_k-\lambda_1<k$; $b\ge2$, $k\ge1$ | here (from $\binom n2<2^{2b-1}$); `checks/K-16_arith.log` parts C, F | derived here; tested for $2\le b\le2000$, $k\le200$ |
| 1 | $a(k)\ge kb+\max(\lceil\log b\rceil,\lceil k\log\frac{2(n-1)}n\rceil)$, $k\ge1$; the maximum, not the sum | K-13 Prop. 4.1, l. 318 to 330; Prop. 5.1, l. 359 to 388 | derived, audited once; the first term rests on Fact 2.3 |
| 1 | $\varepsilon(n)\ge1-\log\frac n{n-1}$, every $n\ge2$; attained at $n=2$ | K-13 Prop. 4.2, l. 334 to 345 | derived, audited once |
| 1 | $\varepsilon(n)\le6$ for $n=2^b$ | K-12 Thm. 27; K-12 ruling, "What is not ruled" | proved |
| 1 | $\varepsilon(n)<7$ for every $n\ge2$ | K-13 §4, remark, l. 351 to 355 | derived (arithmetic), audited once |
| 1 | Open: the constant per level; "$a(k)\ge kb+k+\log b-O(1)$?" not settled | K-13 §5, l. 373 to 388; verdict table l. 527 | open |
| 1 | 4 fails at $k=18$; $c^*=4.4035$; "about $5.40k$" | K-12 §7, l. 528 to 550 | computed (first two, K-12 ruling, "weaker status" item 1); the last a remark, derived |
| 1 | The $k$-level bound below level by level: in depth iff $(k-1)\lceil\log b\rceil>6k+1$, possible iff $\lceil\log b\rceil\ge7$ ($n>2^{64}$), least $k=9$ there; in size from $b=25$ ($k=49$), "none" for $b\le24$, $k\le2000$ | K-15 §2, l. 157 to 191 | computed, audited |
| 2 | The ceiling, $c_0+\log\frac1p>D-k\log m-0.472$, $m,k\ge1$, $h$ non-constant, either voucher; monotone game of a monotone $h$ likewise, with $D_m$ | K-14 Cor. 3.2, l. 293 to 306 | proved (K-14 ruling) |
| 2 | $\mathrm{CC}<c_0+\log\frac1p+\log\ln|X|+1$ for $|X|\ge2$, $X$ the voucher's side; witness form with $|\mathcal W|\ge2$ | K-14 Lemma 2.2, items 3 to 5, l. 166 to 207 | proved |
| 2 | "however organised"; "It says nothing about how small $D^1(\mathrm{KW}_f)$ itself is" | K-14 §3, l. 308 to 332 (l. 312 to 316; l. 326) | derived, audited (unnumbered text) |
| 2 | Product coins: $2\log m+\frac1k$ per level | K-14 Lemma 2.3, l. 238 to 247; §3, l. 317 to 321 | Lemma 2.3 proved; the per-level reading derived, audited |
| 2 | Joint goodness: no ceiling $\alpha k\log m+\beta$ at $k=1$; "For $k\ge2$ nothing is proved here" | K-14 Prop. 2.4, l. 249 to 271; §3, l. 322 to 325 | Prop. 2.4 proved; the reading derived, audited |
| 2 | The marked gap, in the setting of claim 4 of N34 ($h=\bigvee_\pi g_\pi$, dense witnesses): Prop. 9.3 gives the bound of Thm 6.5 with $c_0^m$ for monotone $h$, $g_\pi$; with $c_0$, or $h$ not monotone, open | K-14 §9, l. 977 to 1033; verdict table l. 1079 | Prop. 9.3 proved; the gap open (K-14 ruling, "weaker status" item 3) |
| 2 | Thm 7.1: non-monotone $h$ under $\mathrm H^\pm(c_0,p)$, two announcements; remark (1): $2\log\log M^\pm+O(1)$ once | K-14 §7, l. 851 to 877 | theorem proved; remark derived, audited |
| 3 | Floor: $D(h^{\diamond k})\ge k\log m$ if $h$ depends on all variables | K-06 §3.1, l. 74 to 75 (from M-10) | derived, audited |
| 3 | $H(t)$, $H'(t)$; threshold $t/\log m\to\infty$; ceiling of the route | K-06 §3.1, l. 53 to 58 (K-04 Thm. 4, Prop. 5) | proved |
| 3 | $D^1\le\mathrm{CC}$ | K-14 Lemma 2.2 item 3, left inequality | proved |
| 3 | For $m,k\ge1$, $h$ non-constant: $D(h^{\diamond k})\ge kt(m)\Rightarrow D^1>k(t(m)-\log m-1)$; the bridge hypothesis and its $H'$ form read the same with $D^1$ | here, §3; confirmed by the first audit | derived here, not ruled |
| 3 | $T$ per level in the limit between $\log2(n-1)$ and $\log n+6$, $n=2^b$ | K-13 Prop. 4.2; K-12 Thm 27 | derived, audited once; proved |
| 3 | Reading: the non-additivity is what naming one system once saves; coins take less than $\log m+\frac{0.472}k$ per level | here, from K-14 §4 and Cor. 3.2 | builder's reading |
| 3 | K-06 reason (3) | K-06 §6, l. 215 to 218 | derived, audited (builder's proposal in K-06) |
| 3 | Pudlák's example, printed without proof | K-06 §3.1, l. 92 to 94; K-11 §3; KRW 1995 p. 196, doi:10.1007/BF01206317 | sourced (no proof in print) |
| 3 | Non-additivity, $b,k\ge1$: $k(b+\lceil\log b\rceil)-(kb+6k+\lceil\log b\rceil+1)=(k-1)\lceil\log b\rceil-6k-1$; positive for some $k$ iff $b\ge65$ | K-15 §2, l. 157 to 159, with K-13 Cor. 2.4; `checks/K-16_arith.log` part G | computed, audited; the one-level value rests on Fact 2.3 |
| 4 | Atom$(t)$; Atom(0); open for $t\ge1$; relation to $H$, $H'$ not argued; why both levels random | K-05 §7, l. 874 to 892; K-06 §4, l. 144 to 166 | derived, audited |
| 4 | Tiny squares: values and open cells (De Morgan depth); lower bounds by LB1, LB2 and K-15 §4.3 derived, audited | K-15b table 8, l. 296 to 306; §§4 to 7; K-15 table 4.4, l. 337 to 340 | computed, audited (`ledger/2026-12-14-K-15-auditor-2.md`); those three lower bounds derived, audited |
| 4 | Excess $D(\beta\diamond\beta)-2D(\beta)$ per cell | `checks/K-16_arith.log` part E | arithmetic on audited values |
| 4 | Iterated majority of three: $4^k\le L\le5^k$ (De Morgan, leaves); the files do not give the base; Ueno p. 687 on the monotone case: "a very interesting research question" | K-11 §8, l. 900 to 903; K-18 row 6 | sourced (K-11 audited) |
| 4 | Uniform kernels on 3 and 4 bits; one-sided coins on such pairs | in none of K-04, K-05, K-06, K-11, K-12, K-13, K-14, K-15, K-15b, K-18 (the dispatch excludes K-30, not audited) | not known here |
| 4 | On at most 16 bits the term $\lceil\log b\rceil-1$ is at most 1 ($b\le4$) | here; `checks/K-16_arith.log` part A | derived here (arithmetic) |
| 5 | "Union-bound type" (the phrase) | K-14 §9, l. 1005 to 1006 | derived, audited |
| 5 | Coins of K-14 §8 at $t=2$: $c_0=b$, $p=\frac n{2(n-1)}$; cost $=\log2(n-1)$ | K-14 §8, l. 892 to 902; `checks/K-16_arith.log` part B | protocol derived, audited; the equality derived here (exact) |
| 5 | $D-A<\Delta+\log\ln|\mathcal W|+1$, $\Delta=c_0+\log\frac1p-A$, for one-sided coins in witness form, $|\mathcal W|\ge2$ | here, from K-14 Lemma 2.2 items 3, 5 | derived here (one line) |
| 5 | K1 one level, $b\ge2$: $\Delta=0$; excess $\lceil\log b\rceil-1+\log\frac n{n-1}<\lambda_1+1$ | K-14 §8, l. 892 to 911; `checks/K-16_arith.log` parts B, H | derived here; the excess value on Fact 2.3; tested $2\le b\le2000$ |
| 5 | K1 $k$ levels, $b\ge2$, $k\ge1$: $\Delta=4k+1+k\log\frac n{n-1}$ (cost $kb+5k+1$ of K-14 §4); $\lambda_k+1<k+2+\log b$ | K-14 §4, l. 356 to 361; `checks/K-16_arith.log` parts C, I | derived here; tested $2\le b\le2000$, $k\le200$ |
| 5 | $\Delta>(D-A)-k\log m-0.472$ for every one-sided protocol for $\mathrm{KW}_{h^{\diamond k}}$ | here, from K-14 Cor. 3.2 | derived here (one line) |
| 5 | One-level perfect-hashing bound is 1 or 2 above $b+\lceil\log b\rceil$, $2\le b\le64$ | `checks/K-16_arith.log` part B | computed here, not audited |
| 5 | Adversary measures sumPI, ADV certify at most $2\log m$ per level | K-05 Lemma A, l. 915 to 935 | derived, audited; one definition no sheet records |
| 5 | With $A=\log\mu^2\le2k\log m$ and $D(h^{\diamond k})\ge kt(m)$: $\Delta>k(t(m)-3\log m)-0.472$ | here, from the rows above and K-05 Lemma A (d) | derived here; confirmed as algebra by the first audit |
| 5 | FKNN §3 set beside (doi:10.1137/S0097539792235864; author copy, pp. 4, 5 on page images, p. 6 text layer); "scout's reading" | K-11 §0; §4.2, l. 401 to 427 | sourced at that depth; the reading is the scout's, unchecked |
| 5 | Theorem 6.5: under $\mathrm H(c_0,p)$, $D_m(h^{\diamond k})\le k(c_0+\lceil\log\frac1p\rceil+1)+s_k-1+\lceil\log(\lfloor e_k\log M\rfloor+1)\rceil$; reading: $\log\log M$ once, $O(\log C)$ per level ($M$ minterms of size $\le C$) | K-14 §6, l. 760 to 791 | theorem proved; the reading derived, audited |
| 5 | The test as a whole | here | builder's proposal |

## Annex B. Seeds N28 and N31, item by item, as the audited and ruled files left them

$\delta(T)=\lim_ka(k)/k$. SR: the search record of K-11 §4.1 (Q1 to Q9, R1 to R7, L1, A1 to A12).

| Item | What the files made of it |
| --- | --- |
| N28.1 two-sided bound | upper half proved (K-12 Thm. 27); lower half derived, audited once, for $k\ge1$ (K-13 Prop. 4.1; it fails at $k=0$, audit defect m8); no source found after a search under SR (K-11 §7) |
| N28.2 $\varepsilon(n)$ bounded | upper proved for $n=2^b$; lower derived, audited once, for all $n\ge2$; $\varepsilon(n)<7$ for all $n$; no source found after a search under SR |
| N28.3 $\lceil\log b\rceil$ paid once; $1-o(1)\le c\le6$ | upper side proved; one level pays it, on Fact 2.3 (K-13); the lower end tends to 1 (K-13 §4); no source found after a search under SR, FKNN set beside |
| N28.4 $n>2^{64}$; $b>24.5$ | confirmed, computed, audited (K-15 §2); the limiting size constant is 24.414 |
| N28.5 multiplicity | not treated in K-12, K-13, K-14, K-15, K-18 ("multiplicit": no hit); K-11 §7, l. 861: "no source found after a search under: SR" |
| N28.6 what the scheme cannot do | first sentence not treated (outside the first half of K-13, K-13 l. 5, 6); the heuristic: K-12 §7 corrects $5.41$ to about $5.40$, as a limit; K-15 §5 finds it not visible for $k\le16$ |
| N31.1 $T$ is no kernel for the bridge | holds, by these bounds: $\log2(n-1)\le\delta(T)\le\log n+6$ (K-13, K-12) against $t/\log m\to\infty$ (K-04) |
| N31.2 a cost paid once; KRW for two levels | the bound for $k$ levels proved (K-12); that one level pays the cost rests on Fact 2.3 (K-13, derived, audited once); the two-level example sourced without proof (K-06, K-11 §3) |
| N31.3 the mechanism saves at most about $\log m$ per level | proved, constant $0.472$ (K-14 Cor. 3.2); bounds the saving, not the cost |
| N31.4 the small case elsewhere | (a) the atom: derived, audited (K-05); (b) the random table and (c) coins on such pairs: not in the files this page builds on |
| N31.5 $n=3$ | $5^k$, $4^k$ and Ueno's monotone bounds confirmed by K-11 §8; "the exact base seems to be open": not found in these words; $D(\mathrm{maj}_3^{\diamond2})\in\{5,6\}$, $D_m=6$ (K-15b) |
| N31.6 Chukhin and others | abstract claims confirmed with hypotheses (K-11 §8, l. 904 to 908); of the three passages of the K-11 sheet (§4.3 to §4.5: FKNN; the proofs of Theorems 1.2 and 1.5 of Chukhin and others; BBKW) "None of the three passages states Lemma 29.1", a reading (K-14 ruling, weaker status item 1) |
| N31.7 spectral reading | "not treated" (K-12 l. 456) |

## Annex C. Not verified

- Every **[h]** item: argued or computed on this page; not audited. The script checks
  arithmetic only.
- Statements resting on Fact 2.3 (the exact one-level value, the excess
  $\lceil\log b\rceil-1$, the term $\lceil\log b\rceil$ from below, the count of non-additivity)
  inherit its caveats: the printed proof uses a lemma stated without proof; the base 2 is
  a reading.
- K-13 is audited once and not ruled; eleven minor defects are open.
- The readings tagged **[h]** in §3 and §5 are the builder's, not statements of a file.
- Section 5 is the builder's proposal. No search was made for the test; the search
  record SR of K-11 (§4.1) was made for N27 and N29.
