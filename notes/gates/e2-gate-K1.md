# Gate E2-K1: kernel K1, the threshold-2 function under iteration

Written by the chair on 14 Dec 2026, as section 6 of `WP-K1.md` and the row E2-K1 of
`ops/PROTOCOL.md` ask. The gate opens when K-11 is audited and K-12 and K-14 are ruled.
All three hold since the ruling `ledger/2026-12-14-K-14-chair-3.md`.

**The owner decides:** whether K-13 and K-17 run.

## The evidence

| Issue | File | Status |
| --- | --- | --- |
| K-11 | `notes/k/K-11-prior-art-kernel-K1.md` | audited-pass on its third audit; its rows "no source found" are a search record, open at the end |
| K-12 | `notes/k/K-12-k-level-protocol.md`, ruling `ledger/2026-12-13-K-12-chair-1.md` | proved for the statements the ruling lists, after an audit and a blind referee |
| K-14 | `notes/k/K-14-one-sided-coins.md`, ruling `ledger/2026-12-14-K-14-chair-3.md` | proved for the statements the ruling lists, after four audits and a blind referee |

Notation: $T=T_2^n$ is threshold 2 on $n$ bits, $T^{\diamond k}$ its $k$-fold
composition, $D$ formula depth, $D_m$ monotone depth,
$\delta(T)=\lim_kD(T^{\diamond k})/k$ and $\varepsilon(n)=\delta(T_2^n)-\log n$.

## 1. Is $\varepsilon(n)$ bounded?

**Bounded above: proved.** Theorem 27 of the note K-12: for $n=2^b$ and every $k\ge1$,
$D(T^{\diamond k})\le D_m(T^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$. So
$\delta(T_2^n)\le\log n+6$ and $\varepsilon(n)\le6$ for $n$ a power of two, as the
ruling on K-12 records. The term $\lceil\log\log n\rceil$ of one level is paid once for
any number of levels. Theorem 6.1 gives the same bound with $\lceil\log n\rceil$ in
place of $b$ for every $n\ge2$.

**Not proved here:** the lower half of seed N28, item 2
($1-\log\frac n{n-1}\le\varepsilon(n)$), and the lower bounds of N25. They are issue
K-13, which has not run. Which constant between the two ends is right is open.

**A caution from seed N28, item 4:** the bound is asymptotic in $n$; in depth it is
below the level-by-level protocol only for $n>2^{64}$. This is a claim of the analysis
session. The chair has not checked whether an audited note states it.

## 2. Found in print or not

By the audited sheet of K-11, section 7, with its search record SR (section 4.1: the
queries of three scout runs and of the audits):

- Theorem 27 and its protocol: **no source found after a search under: SR**. Set
  beside it, without ranking: Karchmer, Raz, Wigderson 1995, p. 196; Feder,
  Kushilevitz, Naor, Nisan 1995, section 3; Wegener 1987, p. 239; Laplante, Lee,
  Szegedy 2006, Proposition 7.3.
- "$\varepsilon(n)$ bounded" and "$\lceil\log\log n\rceil$ paid once under iteration":
  **no source found after a search under: SR**. Set beside the second: Feder and
  others, Claim 2 and Theorem 1 (p. 6), which is a direct sum, not a composition.
- The lemma on one-sided coins (Lemma 29.1 of the seed): the sheet sets three printed
  passages beside it. The note K-14, section 5 (audited-pass; each answer the builder's
  reading), finds that none of the three states the lemma, and lists element by
  element what each shares with it.

These are search records. They are open at the end. Nothing here is called new.

## 3. The ceiling of N29

**Ruled: proved.** Corollary 3.2 of the note K-14: for every non-constant $h$ on $m$
bits and every $k\ge1$, a protocol with one-sided coins for the game of $h^{\diamond k}$
has $c_0+\log\frac1p>\mathrm{CC}-k\log m-0.472$. Coins that one player announces, with
goodness read from one player's input, save less than $\log m+\frac{0.472}k$ bits per
level against the best deterministic protocol, for any kernel. The corollary bounds
the saving. It says nothing on how small the cost with such coins can be.

## 4. The chair's proposal for the small case of the bridge

What the ruled statements say together: threshold 2 is a worked case of a cost that
one level pays and iteration does not. The device behind it is capped at about
$\log m$ per level for every kernel. The bridge of N7 needs a gain of $\omega(\log m)$
per level. So K1 is not the small case of the bridge, and no kernel can become one by
this device.

The chair proposes, as seed N31, item 4, does, to look where no player can vouch:

1. **The atom of the note K-05:** two independent random levels on the same number of
   bits. It is the weakest open case that a ruled note names.
2. **Small cases by computation,** with the adversary bound beside each: the table of
   $D(f\diamond g)-D(f)-D(g)$ for kernels on 3 and 4 bits (issue K-08). Part of it is
   handed in and not audited: the second run of K-15. Issue K-30 continues it.
3. **K-13 and K-17 are not on the path to the bridge.** K-13 would give the lower half
   of item 1 and narrow the constant per level between about 1 and 6. K-17 would do
   the same for threshold $t$. Both are finite and well posed. The chair proposes to
   run the first half of K-13 once (the lower bounds of N25, with proofs), so that the
   statement "$\varepsilon(n)$ is bounded" is whole, and to leave the rest of K-13 and
   all of K-17 until the owner wants kernel K1 written up for readers outside.

Work package K2, which waits for the owner's word, proposes a way to organise the
search of item 1 and 2. It is not taken in, and nothing above rests on it.

## What stops and what goes on

K-13 and K-17 stay stopped until the owner decides. K-16 (one page on what kernel K1
says about the bridge) has its inputs now and can run. The other lines go on.
