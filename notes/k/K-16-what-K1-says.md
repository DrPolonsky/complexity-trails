# K-16. What kernel K1 says about the bridge

For the owner, 14 Dec 2026. **[p]** proved by a ruling; **[da]** derived in an audited
note, not ruled; **[ca]** computed, audited; **[s]** sourced; **[h]** derived here, not
audited (`checks/K-16_arith.py`). Places: Annex A; seeds N28, N31: Annex B. De Morgan
formulas, fan-in 2, depth in gates, no uniformity (K-12 §1); $D(f)=\mathrm{CC}(\mathrm{KW}_f)$
**[p]**. $T=T_2^n$, $n=2^b$, $a(k)=D(T^{\diamond k})$, $\varepsilon(n)=\lim_k\frac{a(k)}k-\log n$.
Adversary bound: Khrapchenko's (K-13).

## 1. What is charged once, and what per level

*One level.* $a(1)=b+\lceil\log b\rceil$ **[da]**. Above: a formula that, read as a
protocol, names one of $b$ digit colourings. Below: one printed bound, $L(T)\ge n\log n$
**[s]**, whose printed proof uses a lemma stated without proof. The adversary bound
gives $\lceil\log2(n-1)\rceil=b+1$ ($b\ge2$) and, for any sets, no more **[da]**; so one
level exceeds it by $\lceil\log b\rceil-1$ **[h]**. Exact values for $n\le8$ agree **[ca]**.
*$k$ levels.* $a(k)\le kb+6k+\lceil\log b\rceil+1$, $k\ge1$ **[p]** (any $n\ge2$ with
$\lceil\log n\rceil$ for $b$). Per level: $b$ (Bob's bit and
Alice's rank), $5$ (a unary index), $1$ (a bit of the system's index); once:
$\lceil\log b\rceil+1$. *Why once:* the protocol is one coin, a whole system, named once
and good for Alice's witness tree with probability $\ge\frac12$ **[da]**. Naming it is a
union bound over her witness trees: $\log\ln|\mathcal W_k|$ with
$|\mathcal W_k|=\binom n2^{2^k-1}$ **[p]**, i.e. $\log(2^k-1)+\log\ln\binom n2$. The
one-level part, below $\log b+0.47$, is paid once; each level adds about one bit **[h]**.
*From below* **[da]** (audited once): $a(k)\ge kb+\max(\lceil\log b\rceil,\lceil k\log
\frac{2(n-1)}n\rceil)$, the first term on the printed bound; $\varepsilon(n)\ge1-\log\frac
n{n-1}$, against $\varepsilon(n)\le6$ **[p]**. *Open:* the constant in that range; whether
the two lower terms add. The 5 belongs to the analysis (4 fails at $k=18$; computed in
K-12). *When the saving shows* **[ca]**: in depth only for $n>2^{64}$; in size from $b=25$.

## 2. The ceiling

**[p]** For every non-constant $h$ on $m$ bits, every $k\ge1$ and every protocol with
one-sided coins (goodness a predicate of one player's input) for
$\mathrm{KW}_{h^{\diamond k}}$: $c_0+\log\frac1p>D(h^{\diamond k})-k\log m-0.472$. *Why:*
naming a good coin is a union bound over one player's inputs, $\log\ln|X|+1$, and
$|X|<2^{m^k}$. *It says:* such coins save less than $\log m+\frac{0.472}k$ per level,
however organised. *It does not say* how small the cost with coins is, nor anything when
goodness reads both inputs (product coins: $2\log m+\frac1k$ per level **[da]**; joint
goodness: no ceiling $ak\log m+b$ at $k=1$ **[da]**). *Marked gap:* "paid once" is proved
for monotone kernels with the monotone cost $c_0^m$; with the general cost, and for
kernels that are not monotone, it is open.

## 3. What this means for the bridge (terms of K-06)

*$H(t)$, $t/\log m\to\infty$.* $T$ sits at the floor $k\log m$ **[da]** plus $O(k)$: no
candidate. Since $D^1\le D$ **[p]**, the ceiling gives: if $D(h^{\diamond k})\ge kt(m)$, then
$D^1(\mathrm{KW}_{h^{\diamond k}})>k(t(m)-\log m-1)$. So the bridge hypothesis reads the
same with $D^1$ for $D$; the same for $H'(t)$ **[h]**. The device of K1 can neither make
nor break it: the hardness must lie in the cost when one player may vouch.
*Reason (3), "composition is not additive".* K-06 left open whether one level pays
$\lceil\log b\rceil$. On the printed bound it does **[da]**. So $k$ levels of $T$ cost at
least $(k-1)\lceil\log b\rceil-6k-1$ less than $k$ single levels: positive only for
$n>2^{64}$ **[ca]**. The loss comes from naming one coin for all levels. No use of
one-sided coins takes more than $\log m+o(1)$ per level from $D$, for any kernel: lower
order against $t(m)$. For losses of other kinds nothing is proved; there reason (3) stands.
Pudlák's two-level example ($-\log\log n$) stays printed without proof **[s]**.

## 4. What replaces K1 as the small case

*The atom* **[da]**: for all large $m$, independent uniform $h,g$ on $m$ bits have
$D(h\diamond g)\ge D(g)+t(m)$ with probability $\ge\frac12$. Atom(0) holds; Atom$(t)$,
$t\ge1$, is open; its relation to $H$, $H'$ is not argued. (Reading: a random kernel
offers no small witness for one player to vouch for.) *Tiny cases* **[ca]**: in the
cells K-15b settles, $D(\beta\diamond\beta)=2D(\beta)$; $T_2^4\diamond T_2^4$ meets the
adversary bound, 6. Open: $D(\oplus_3\diamond\oplus_3)\in\{7,8\}$,
$D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\in\{5,6\}$ (monotone: 6). *Not known:* Atom$(t)$,
$t\ge1$; the table $D(f\diamond g)-D(f)-D(g)$ for random kernels on 3 and 4 bits, with the
adversary bound beside, and whether one-sided coins save on such pairs (not in the files
of this page); the exact base for iterated $\mathrm{maj}_3$. On at most 16 bits a term
of K1's kind, $\lceil\log b\rceil-1$, is at most 1 **[h]**.

## 5. For the catalogue: "is the excess of union-bound type?" (builder's proposal)

Given a kernel, an adversary-type bound $A$ and the excess $D-A$, the test asks for a
protocol with one-sided coins (goodness read from one player's input or witness) of cost
$A+O(1)$ per level. If there is one, the excess is at most the union-bound term
$\log\ln|\mathcal W|+1$ (K-14 L. 2.2 **[p]**); for a monotone kernel in witness form,
iteration pays $\log\log M$ of it once and $O(\log C)$ per level (K-14 Thm 6.5 **[p]**).
K1 passes: the coins of K-14 §8 at $t=2$ cost exactly $\log2(n-1)$, the adversary bound
before rounding **[h]**; the excess $\lceil\log b\rceil-1$ lies under the term; iterated, the
term is $<k+1+\log b$. A kernel fails when no such protocol exists: its excess lies in
the cost with coins, and coins remove less than $\log m+\frac{0.472}k$ per level of it.
Since sumPI and ADV certify at most $2\log m$ per level **[da]**, a kernel with
$D(h^{\diamond k})\ge kt(m)$ fails by more than $k(t(m)-3\log m)-0.472$ **[h]**. Set
beside, not ranked: Feder, Kushilevitz, Naor, Nisan 1995, §3
(doi:10.1137/S0097539792235864), by K-11's reading a $\log\log$ naming cost shared by many
instances, a direct sum. No search was made for the test itself.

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
| 1 | The cost term by term: per level $r_j+b$, once $k+1+\lceil\log b\rceil$ | K-12 §5.4, l. 442 to 445 | proved (part of the proof of Theorem 27) |
| 1 | The protocol is a one-sided coin protocol in witness form; $c_0+\log\frac1p=kb+5k+1$; $\log\ln|\mathcal W|<k+1+\log b$ | K-14 §4, l. 334 to 373 | derived, audited (weaker-status item 2 of the K-14 ruling) |
| 1 | $|\mathcal W_k|=\binom n2^{2^k-1}$ | K-12 Lemma 4.1, §4 | proved |
| 1 | $\log\ln|\mathcal W_k|=\log(2^k-1)+\log\ln\binom n2$; total growth $<k$; each step slightly above 1, tending to 1 | here; `checks/K-16_arith.log` part C | derived here (arithmetic) |
| 1 | $a(k)\ge kb+\max(\lceil\log b\rceil,\lceil k\log\frac{2(n-1)}n\rceil)$, $k\ge1$; the maximum, not the sum | K-13 Prop. 4.1, l. 318 to 330; Prop. 5.1, l. 359 to 388 | derived, audited once; the first term rests on Fact 2.3 |
| 1 | $\varepsilon(n)\ge1-\log\frac n{n-1}$, every $n\ge2$; attained at $n=2$ | K-13 Prop. 4.2, l. 334 to 345 | derived, audited once |
| 1 | $\varepsilon(n)\le6$ for $n=2^b$ | K-12 Thm. 27; K-12 ruling, "What is not ruled" | proved |
| 1 | $\varepsilon(n)<7$ for every $n\ge2$ | K-13 §4, remark, l. 351 to 355 | derived (arithmetic), audited once |
| 1 | Open: the constant per level; "$a(k)\ge kb+k+\log b-O(1)$?" not settled | K-13 §5, l. 373 to 388; verdict table l. 527 | open |
| 1 | 4 fails at $k=18$; $c^*=4.4035$; "about $5.40k$" | K-12 §7, l. 528 to 550 | computed (first two, K-12 ruling, "weaker status" item 1); the last a remark, derived |
| 1 | Depth win only for $\lceil\log b\rceil\ge7$, least $k=9$ there; size from $b=25$ ($k=49$) | K-15 §2, l. 152 to 198 | computed, audited |
| 2 | The ceiling, $c_0+\log\frac1p>D-k\log m-0.472$, either player; monotone game likewise | K-14 Cor. 3.2, l. 293 to 306 | proved (K-14 ruling) |
| 2 | Lemma 29.1 corrected: $\mathrm{CC}<c_0+\log\frac1p+\log\ln|X|+1$; witness form | K-14 Lemma 2.2, items 3, 5, l. 166 to 207 | proved |
| 2 | What the ceiling says and does not say; "however organised" | K-14 §3, l. 308 to 332 | derived, audited (unnumbered text) |
| 2 | Product coins: $2\log m+\frac1k$ per level | K-14 Lemma 2.3, l. 238 to 247; §3, l. 317 to 321 | Lemma 2.3 proved; the per-level reading derived, audited |
| 2 | Joint goodness: no ceiling $ak\log m+b$ at $k=1$; $k\ge2$ nothing | K-14 Prop. 2.4, l. 249 to 271; §3, l. 322 to 325 | Prop. 2.4 proved; the reading derived, audited |
| 2 | The marked gap: "paid once" with the general cost $c_0$, and kernels not monotone | K-14 §9, l. 1028 to 1033; Prop. 9.3, l. 1008 to 1026; verdict table l. 1079 | Prop. 9.3 proved; the gap open (K-14 ruling, "weaker status" item 3) |
| 3 | Floor: $D(h^{\diamond k})\ge k\log m$ if $h$ depends on all variables | K-06 §3.1, l. 74 to 75 (from M-10) | derived, audited |
| 3 | $H(t)$, $H'(t)$; threshold $t/\log m\to\infty$; ceiling of the route | K-06 §3.1, l. 53 to 58 (K-04 Thm. 4, Prop. 5) | proved |
| 3 | $D^1\le\mathrm{CC}$ | K-14 Lemma 2.2 item 3, left inequality | proved |
| 3 | "$\exists t$, $t/\log m\to\infty$, $H(t)$" is the same with $D^1$ for $D$; the same for $H'$ | here, §3 | derived here, not audited |
| 3 | K-06 reason (3) | K-06 §6, l. 215 to 218 | derived, audited (builder's proposal in K-06) |
| 3 | Pudlák's example, printed without proof | K-06 §3.1, l. 92 to 94; K-11 §3; KRW 1995 p. 196, doi:10.1007/BF01206317 | sourced (no proof in print) |
| 3 | Non-additivity of $k$ levels against $k$ single levels: $(k-1)\lceil\log b\rceil-6k-1$ | K-15 §2, l. 157 to 159, with K-13 Cor. 2.4 | computed, audited; the one-level value rests on Fact 2.3 |
| 4 | Atom$(t)$; Atom(0); open for $t\ge1$; relation to $H$, $H'$ not argued; why both levels random | K-05 §7, l. 874 to 892; K-06 §4, l. 144 to 166 | derived, audited |
| 4 | "A random kernel offers no small witness for one player to vouch for" | here (a reading of N31 item 4; not a statement of any file) | builder's reading, not proved |
| 4 | Tiny squares: values and open cells | K-15b table 8, l. 296 to 306; §§4 to 7; K-15 table 4.4, l. 337 to 340 | computed, audited (`ledger/2026-12-14-K-15-auditor-2.md`); $D\ge6$ for $T_2^4\diamond T_2^4$ derived, audited |
| 4 | Excess $D(\beta\diamond\beta)-2D(\beta)$ per cell | `checks/K-16_arith.log` part E | arithmetic on audited values |
| 4 | Iterated majority of three: $4^k\le L\le5^k$; exact base: Ueno p. 687 calls the monotone case "a very interesting research question" | K-11 §8, l. 900 to 903; K-18 row 6 | sourced (K-11 audited) |
| 4 | Random kernels on 3 and 4 bits; one-sided coins on such pairs | not in the files this page builds on (the dispatch excludes K-30, not audited) | not known here |
| 4 | On at most 16 bits the term $\lceil\log b\rceil-1$ is at most 1 ($b\le4$) | here; `checks/K-16_arith.log` part A | derived here (arithmetic) |
| 5 | "Union-bound type" (the phrase) | K-14 §9, l. 1005 to 1006 | derived, audited |
| 5 | Coins of K-14 §8 at $t=2$: $c_0=b$, $p=\frac n{2(n-1)}$; cost $=\log2(n-1)$ | K-14 §8, l. 892 to 902; `checks/K-16_arith.log` part B | protocol derived, audited; the equality derived here (exact) |
| 5 | The excess $\lceil\log b\rceil-1$ lies under the union-bound term: $D_m(T)\le b+\lceil\log(\ln\binom n2/p)\rceil$, so $D-\log2(n-1)<\log\ln\binom n2+1$ | K-14 §8, l. 903 to 911 (one level, perfect hashing); K-14 Lemma 2.2 items 2, 5 | the bound derived, audited; the inequality derived here |
| 5 | One-level perfect-hashing bound is 1 or 2 above $b+\lceil\log b\rceil$, $2\le b\le64$ | `checks/K-16_arith.log` part B | computed here, not audited |
| 5 | Adversary measures sumPI, ADV certify at most $2\log m$ per level | K-05 Lemma A, l. 915 to 935 | derived, audited; one definition no sheet records |
| 5 | A kernel for $H(t)$ fails the test by $t(m)-3\log m$ per level | here, from the two rows above and §3 | derived here, not audited |
| 5 | FKNN §3 set beside (doi:10.1137/S0097539792235864; author copy, pp. 4, 5 on page images, p. 6 text layer); "scout's reading" | K-11 §0; §4.2, l. 401 to 427 | sourced at that depth; the reading is the scout's, unchecked |
| 5 | Theorem 6.5: under $\mathrm H(c_0,p)$, $D_m(h^{\diamond k})\le k(c_0+\lceil\log\frac1p\rceil+1)+s_k-1+\lceil\log(\lfloor e_k\log M\rfloor+1)\rceil$; reading: $\log\log M$ once, $O(\log C)$ per level | K-14 §6, l. 760 to 791 | theorem proved; the reading derived, audited |
| 5 | The test as a whole | here | builder's proposal |

## Annex B. Seeds N28 and N31, item by item, as the audited and ruled files left them

| Item | What the files made of it |
| --- | --- |
| N28.1 two-sided bound | upper half proved (K-12 Thm. 27); lower half derived, audited once, for $k\ge1$ (K-13 Prop. 4.1; it fails at $k=0$, audit defect m8); no source found after a search under SR (K-11 §7) |
| N28.2 $\varepsilon(n)$ bounded | upper proved for $n=2^b$; lower derived, audited once, for all $n\ge2$; $\varepsilon(n)<7$ for all $n$; no source found after a search under SR |
| N28.3 $\lceil\log b\rceil$ paid once; $1-o(1)\le c\le6$ | upper side proved; one level pays it, on Fact 2.3 (K-13); the lower end tends to 1 (K-13 §4); no source found after a search under SR, FKNN set beside |
| N28.4 $n>2^{64}$; $b>24.5$ | confirmed, computed, audited (K-15 §2); the limiting size constant is 24.414 |
| N28.5 multiplicity | not treated in the files this page builds on ("multiplicit" has no hit in K-12, K-13, K-14, K-15, K-18) |
| N28.6 what the scheme cannot do | first sentence not treated (outside the first half of K-13, K-13 l. 5, 6); the heuristic: K-12 §7 corrects $5.41$ to about $5.40$, as a limit; K-15 §5 finds it not visible for $k\le16$ |
| N31.1 $T$ is no kernel for the bridge | holds, by these bounds: $\log2(n-1)\le\delta(T)\le\log n+6$ (K-13, K-12) against $t/\log m\to\infty$ (K-04) |
| N31.2 a cost paid once; KRW for two levels | proved for $k$ levels (K-12); the two-level example sourced without proof (K-06, K-11 §3) |
| N31.3 the mechanism saves at most about $\log m$ per level | proved, constant $0.472$ (K-14 Cor. 3.2); bounds the saving, not the cost |
| N31.4 the small case elsewhere | (a) the atom: derived, audited (K-05); (b) the random table and (c) coins on such pairs: not in the files this page builds on |
| N31.5 $n=3$ | $5^k$, $4^k$ and Ueno's monotone bounds confirmed by K-11 §8; "the exact base seems to be open": not found in these words; $D(\mathrm{maj}_3^{\diamond2})\in\{5,6\}$, $D_m=6$ (K-15b) |
| N31.6 Chukhin and others | abstract claims confirmed with hypotheses (K-11 §8); none of its passages states Lemma 29.1, by the builder's reading in K-14 §5 (audited) |
| N31.7 spectral reading | "not treated" (K-12 l. 456) |

## Annex C. Not verified

- Every **[h]** item: argued or computed on this page; not audited. The script checks
  arithmetic only.
- Statements resting on Fact 2.3 (the exact one-level value, the excess
  $\lceil\log b\rceil-1$, the term $\lceil\log b\rceil$ from below, the count of non-additivity)
  inherit its caveats: the printed proof uses a lemma stated without proof; the base 2 is
  a reading.
- K-13 is audited once and not ruled; eleven minor defects are open.
- "A random kernel offers no small witness for one player to vouch for" (§4) is a
  reading of N31 item 4, not a statement of any file.
- Section 5 is the builder's proposal. No search was made for the test; the search
  record SR of K-11 (§4.1) was made for N27 and N29.
