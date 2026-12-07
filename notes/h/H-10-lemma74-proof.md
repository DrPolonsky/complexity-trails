# H-10. Lemma 74 of Pago 2023: one complete proof

Builder run of 7 Dec 2026. Status claimed: **derived** (a complete proof written here, not
yet audited). It consolidates the H-05 step table, the H-09 replacements (Sections 4 to 6)
and the H-09 audit, and corrects the defects D1 to D5 of that audit (Section 10).

Markers: [background] (named standard result, by the chair's ruling); [DM, p. ...]
(statement of Dixon and Mortimer, read and audited in H-08 or H-09); [computed]
(`checks/H-10_thresholds.py`, log `checks/H-10_thresholds.log`); [not verified].

Sources. Pago23 = arXiv 2302.05426 v1 (TeX `fullVersion.tex` from the source archive,
3138 lines; Lemma 74 at lines 2319 to 2324; appendix 10.4 at lines 2931 to 3137, read in
full in this run). DM96 = J. D. Dixon, B. Mortimer, *Permutation Groups*, GTM 163,
Springer 1996, doi 10.1007/978-1-4612-0731-3 (scan `sources/pdf/Dixon-Mortimer-1996-
Permutation-Groups-GTM163-book-scan.pdf`).

## 0. Statements

**Lemma 74 (Pago23, p. 51, TeX 2319 to 2324; restated p. 71), in content.** Let
$(G_n)_{n\in\mathbb N}$ be a family with $G_n\le\mathrm{Sym}_n$ for all $n$. Assume there is
a constant $k\in\mathbb N$ such that asymptotically $[\mathrm{Sym}_n:G_n]\le2^{nk}$. Then
there is a constant $0<c\le1$ such that for all large enough $n$, $G_n$ has a subgroup
$H_n$ with $\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}$ for some $H_n$-orbit $A$ of size
$|A|\ge cn$. (Here $H^{(\Delta)}$ is the pointwise stabiliser of $\Delta$ in $H$, TeX 2318.)

**The form that Lemma 80 needs (H-05, Section 4, "(L74-U)").** For every $k$ there are
$c_k>0$ and $m_k$ such that every $G\le\mathrm{Sym}_m$ with $[\mathrm{Sym}_m:G]\le2^{mk}$
and $m\ge m_k$ contains $\mathrm{Alt}(A)$, acting on $A$ and fixing $[m]\setminus A$
pointwise, for some $A\subseteq[m]$ with $|A|\ge c_km$. (H-05 derives Theorem U, the form
Lemma 80 uses, from (L74-U); that step passed the H-05 audit.)

**Theorem 74-U (proved in Section 7).** Let $k\ge1$ be an integer, $c=c_k:=1/(e2^k)$, and
$n\ge n_0(k)$, with $n_0(k)$ defined in Section 8 ($n_0(1)=443102$, $n_0(2)=282630568$,
$n_0(3)\approx7.0\cdot10^{21}$). Then every $G\le\mathrm{Sym}_n$ with
$[\mathrm{Sym}_n:G]\le2^{nk}$ contains $\mathrm{Alt}(A)^{[n]}$ for some $A\subseteq[n]$ with
$|A|\ge cn$.

Theorem 74-U gives (L74-U) with $c_k$ as stated and $m_k=n_0(k)$ (for $k=0$ take
$c_1,n_0(1)$). It gives Lemma 74 in Section 7.

**Notation.** $D$ is a finite set, $d=|D|$. $\mathrm{Sym}(D)$, $\mathrm{Alt}(D)$ as usual.
For $G\le\mathrm{Sym}(D)$ and $U\subseteq D$: $G_{(U)}$ is the pointwise stabiliser of $U$
in $G$ (the paper's $G^{(U)}$); if $U$ is $G$-invariant, $G^U\le\mathrm{Sym}(U)$ is the
group of restrictions. For $A\subseteq D$, $\mathrm{Alt}(A)^D\le\mathrm{Sym}(D)$ is the
group of even permutations of $A$, each extended by the identity on $D\setminus A$.
$o(G)$ is the largest orbit length of $G$. $\mathrm{alt}(X)$ is the largest $m\ge5$ such
that $\mathrm{Alt}_m$ is a composition factor of the finite group $X$, and $0$ if there is
none. $\ln$ is the natural logarithm, and so is DM's $\log$ (DM p. 166: "$\log n\ge\log6>
1.79$"). "Primitive" means transitive with no block other than singletons and the whole set
[DM, p. 12].

**Background used** [background, chair's ruling]: the Jordan–Hölder theorem; the
correspondence theorem and the isomorphism theorems; Lagrange's theorem and the
orbit–stabiliser theorem. Elementary bounds, proved here: $x!\le x^x$; $x!\ge(x/e)^x$ for
integers $x\ge1$ (since $e^x=\sum_jx^j/j!\ge x^x/x!$). Stirling's formula itself is not used.

## 1. Composition factors (the paper's Lemma 86)

**Lemma 86 (form used).** Let $X$ be a finite group and $N\lhd X$. The composition factors
of $X$, with multiplicity, are those of $N$ together with those of $X/N$.

*Proof.* (The paper's argument, TeX 2960 to 2965, written with the correspondence theorem.)
Take a composition series $1=N_0\lhd\dots\lhd N_s=N$ of $N$ and a composition series of
$X/N$. By the correspondence theorem the latter is $M_0/N\lhd\dots\lhd M_t/N$ with
$N=M_0\lhd\dots\lhd M_t=X$, and by the third isomorphism theorem
$M_j/M_{j-1}\cong(M_j/N)/(M_{j-1}/N)$ is simple. So
$1=N_0\lhd\dots\lhd N_s=M_0\lhd\dots\lhd M_t=X$ is a composition series of $X$ with the
stated factors. By Jordan–Hölder every composition series of $X$ has these factors. $\square$

Consequences used below.
- (F1) $\mathrm{alt}(N)\le\mathrm{alt}(X)$ and $\mathrm{alt}(X/N)\le\mathrm{alt}(X)$; if
  $N\lhd X$ and $\mathrm{Alt}_m$ is a composition factor of $X$, it is one of $N$ or of $X/N$.
  Isomorphic groups have the same composition factors; a simple group is its own only one.
- (F2) A composition factor of $X$ is a quotient of a subgroup of $X$, so its order is at
  most $|X|$.
- (F3) *Orbit claim.* If $X\le\mathrm{Sym}(D)$ has a composition factor
  $\mathrm{Alt}_m$, $m\ge5$, then some $X$-orbit has at least $m$ points. In particular
  $m\le d$.

*Proof of F3* (the paper's argument, TeX 2990). Let $\Omega_1,\dots,\Omega_s$ be the
orbits and $K_i=X_{(\Omega_1\cup\dots\cup\Omega_i)}$, so $K_0=X$, $K_s=1$. Each $K_i$ is
normal in $X$ (for $g\in X$, $gK_ig^{-1}$ fixes $g(\Omega_1\cup\dots\cup\Omega_i)$, the
same set, pointwise), so $K_i\lhd K_{i-1}$. Restriction to $\Omega_i$ maps $K_{i-1}$ onto
$K_{i-1}^{\Omega_i}\le\mathrm{Sym}(\Omega_i)$ with kernel $K_i$. By Lemma 86, applied along
the series, $\mathrm{Alt}_m$ is a composition factor of some
$K_{i-1}/K_i\cong K_{i-1}^{\Omega_i}$. By F2, $m!/2\le|\Omega_i|!$. If $|\Omega_i|\le m-1$
then $|\Omega_i|!\le(m-1)!<m!/2$. So $|\Omega_i|\ge m$. $\square$

## 2. Alternating constituents (the paper's Lemma 87)

**Normal subgroups.** Let $|A|\ge5$. The normal subgroups of $\mathrm{Alt}(A)$ are $1$ and
$\mathrm{Alt}(A)$; those of $\mathrm{Sym}(A)$ are $1,\mathrm{Alt}(A),\mathrm{Sym}(A)$.
*Proof.* $\mathrm{Alt}(A)$ is simple [DM, Cor 3.3A, p. 79]. Let $M\lhd\mathrm{Sym}(A)$.
Then $M\cap\mathrm{Alt}(A)\lhd\mathrm{Alt}(A)$. If it is $\mathrm{Alt}(A)$, then $M$ is
$\mathrm{Alt}(A)$ or $\mathrm{Sym}(A)$ (index 2). If it is $1$, then $M$ embeds in
$\mathrm{Sym}(A)/\mathrm{Alt}(A)$, so $|M|\le2$; a normal subgroup $\{1,\tau\}$ is central;
but for $\tau\ne1$ pick $x$ with $\tau(x)=y\ne x$ and $z\notin\{x,y\}$, and put
$\sigma=(y\,z)$: then $\sigma\tau\sigma^{-1}(x)=z\ne\tau(x)$. So $M=1$. $\square$ (The list
fails for $|A|=4$, by the Klein group; H-05 audit D4.)

**Lemma 87.** Let $H\le\mathrm{Sym}(D)$ and let $A$ be an $H$-orbit with $|A|\ge5$ and
$\mathrm{Alt}(A)\le H^A$. Then either $\mathrm{Alt}(A)^D\le H$, or $H_{(D\setminus A)}=1$.

*Proof* (the paper's, TeX 2972 to 2974). $D\setminus A$ is $H$-invariant, so
$K:=H_{(D\setminus A)}\lhd H$, and its image $K^A$ under the surjection $H\to H^A$ is
normal in $H^A\in\{\mathrm{Alt}(A),\mathrm{Sym}(A)\}$. By the list above, $K^A=1$ or
$K^A\ge\mathrm{Alt}(A)$. If $K^A\ge\mathrm{Alt}(A)$: for each even $\sigma$ on $A$ some
$h\in K$ restricts to $\sigma$ and fixes $D\setminus A$, so $h$ is $\sigma$ extended by the
identity; hence $\mathrm{Alt}(A)^D\le H$. If $K^A=1$: every $h\in K$ fixes $A$ and
$D\setminus A$ pointwise, so $K=1$. $\square$

The paper states Lemma 87 with "some $H_n$ with an orbit $A$" in the conclusion; for us
case (i) is always "$\mathrm{Alt}(A)^D\le G$". The two are equivalent for $|A|\ge3$: given
$\mathrm{Alt}(A)^D\le G$ take $H=\mathrm{Alt}(A)^D$, which has $A$ as an orbit and equals
$H_{(D\setminus A)}$; conversely $\mathrm{Alt}(A)\le H^{(D\setminus A)}\le G$ means exactly
$\mathrm{Alt}(A)^D\le G$.

**Lemma L (lifting).** Let $G\le\mathrm{Sym}(D)$, $\Omega$ a $G$-orbit, $A\subseteq\Omega$
with $|A|\ge5$, and $\mathrm{Alt}(A)^\Omega\le G^\Omega$. Then either
$\mathrm{Alt}(A)^D\le G$, or $|G|\le d!/|A|!$, that is $[\mathrm{Sym}(D):G]\ge|A|!$.

*Proof.* Let $H:=G_{(\Omega\setminus A)}$ ($H=G$ if $A=\Omega$). Each $h\in H$ maps
$\Omega$ onto $\Omega$ and fixes $\Omega\setminus A$ pointwise, so $h(A)=A$. For even
$\sigma$ on $A$, some $g\in G$ has $g|_\Omega=\sigma$ extended by the identity on
$\Omega\setminus A$; then $g\in H$ and $g|_A=\sigma$. So $\mathrm{Alt}(A)\le H^A$, and $A$
is an $H$-orbit ($\mathrm{Alt}(A)$ is transitive on $A$). By Lemma 87, either
$\mathrm{Alt}(A)^D\le H\le G$, or $1=H_{(D\setminus A)}=G_{(D\setminus A)}$ (because
$\Omega\setminus A\subseteq D\setminus A$). In the second case, if $g,g'\in G$ agree on
$D\setminus A$ then $g^{-1}g'\in G_{(D\setminus A)}=1$. So $g\mapsto g|_{D\setminus A}$ is
injective from $G$ into the set of injective maps $D\setminus A\to D$, which has
$d!/|A|!$ elements. $\square$

This is the paper's step in Case 1 (TeX 3016 and 3023 to 3026) and the H-05 repair of row
L88-1c(i), with one change: the paper and H-05 conclude $|G|\le(d-|A|)!$. That bound uses a
homomorphism $G\to\mathrm{Sym}(D\setminus A)$, which exists only if $D\setminus A$ is
$G$-invariant, i.e. only for $A=\Omega$. For $A\subsetneq\Omega$ the text does not justify
it, and I do not know whether it holds. The bound proved here, $|G|\le d!/|A|!$, gives the
index bound $|A|!$, which is all that is used.

## 3. The fact used without statement (Case 1b of Lemma 88)

**Lemma F.** Let $m\ge9$ and let $K\cong\mathrm{Alt}_m$ act faithfully and transitively on
a set $\Omega$ with $|\Omega|<\binom m2$. Then $|\Omega|=m$ and $K=\mathrm{Alt}(\Omega)$.

*Proof.* Fix an isomorphism $\varphi:\mathrm{Alt}([m])\to K$, a point $\omega\in\Omega$, and
$L:=\varphi^{-1}(K_\omega)$. By orbit–stabiliser $|\mathrm{Alt}([m]):L|=|\Omega|<\binom m2$.
DM Thm 5.2A [DM, p. 147] applies with $n:=m\ge5$ and $r:=2\le m/2$. Its three cases:
- (i) $\mathrm{Alt}([m])_{(\Delta)}\le L\le\mathrm{Alt}([m])_{\{\Delta\}}$ with
  $|\Delta|<2$. If $\Delta=\emptyset$ then $L=\mathrm{Alt}([m])$, so $K$ fixes $\omega$; by
  transitivity $\Omega=\{\omega\}$, and faithfulness gives $K=1$, false. So
  $\Delta=\{\alpha\}$ and $L$ is the stabiliser of $\alpha$, of index $m$. So $|\Omega|=m$.
- (ii) $m=2h$ and the index is $\frac12\binom{2h}h$. Here $h\ge5$ since $m\ge9$. Claim:
  $\frac12\binom{2h}h\ge\binom{2h}2$ for $h\ge4$. For $h=4$: $35\ge28$. For $h\ge5$:
  $\binom{2h}h$ is the largest of the $2h+1$ binomial coefficients, which sum to $4^h$, so
  $\binom{2h}h\ge4^h/(2h+1)$; and $4^h\ge8h^3>(2h+1)(2h)(2h-1)$, where $4^5=1024\ge1000$
  and the induction step needs $(1+1/h)^3\le4$, true for $h\ge2$. Hence
  $\frac12\binom{2h}h\ge4^h/(2(2h+1))>h(2h-1)=\binom{2h}2$. This contradicts the
  hypothesis. (This is the tail asked for by H-09 audit D2; [computed] T2 confirms the claim
  exactly for $4\le h\le3000$ and that it fails only at $h=2,3$.)
- (iii) One of six listed exceptions. Their degrees are $5,6,7,8,9$, so only
  $(n,r,|A:G|)=(9,4,120)$ has degree $\ge9$, and its index $120\ge\binom92=36$ contradicts
  the hypothesis. (DM's remark that exceptions are listed at their least $r$ is not needed.)

So $|\Omega|=m$, and $K\le\mathrm{Sym}(\Omega)$ has order $m!/2$. Then
$|K\cap\mathrm{Alt}(\Omega)|\ge|K|\,|\mathrm{Alt}(\Omega)|/|\mathrm{Sym}(\Omega)|=
|\mathrm{Alt}(\Omega)|/2$, so $K\cap\mathrm{Alt}(\Omega)$ has index at most 2 in
$\mathrm{Alt}(\Omega)$, hence is normal in it, hence equals $\mathrm{Alt}(\Omega)$
(simplicity, DM Cor 3.3A). So $K=\mathrm{Alt}(\Omega)$. $\square$

**Range.** $m\ge9$ is sharp. For $m=5,6,7,8$ the conclusion fails: by DM 5.2A(iii)(b) with
$r=2$, $\mathrm{Alt}_m$ has a subgroup of index $6,6,15,15$, below $\binom m2=10,15,21,28$
(for $m=6$ also case (ii), index $10$). The coset action is faithful (the group is simple)
and transitive on $6,6,15,15$ points. ($\mathrm{Alt}_5$ on 6 and $\mathrm{Alt}_6$ on 10
points were checked by brute force in the H-09 audit, U7; $m=7,8$ are taken from DM's list.)

**What the proof does for smaller $m$.** It never meets them. Lemma F is used only in Case
1b below, where $m\ge cn\ge9$ by (H1) and $|\Omega|\le n<cn(cn-1)/2\le\binom m2$ by (H2).
These hypotheses hold for all $n\ge n_0(k)$ (Section 8).

**On DM's proof of Thm 5.2A** (corrects H-09 audit D1). Lemma F rests on the *statement*
of Thm 5.2A. DM's proof (pp. 148 to 149) was read in H-08 and H-09 but is not verified: it
treats the intransitive case by induction on the degree, so every degree depends on the
cases left to the reader: primitive degrees $\le12$ and $14$ (Exercises 5.2.3 to 5.2.6),
imprimitive $n\le6$ (Table 2.1), and intransitive $n\le6$, which the book refers to
"Exercise 5.2.5", while 5.2.5 is the degree-10 exercise (a cross-reference slip in DM).

**Remark (not used).** Case 1b can be removed, and with it Lemma F and Thm 5.2A: if
$G^\Omega\cong\mathrm{Alt}_m$, then $\mathrm{Alt}_m$ is a composition factor of $G^\Omega$,
and the argument of Case 1c below applies verbatim (it never uses that $G^\Omega$ is not
simple). I keep the paper's route because the dispatch asks for it.

## 4. Lemma 88 (the paper's key lemma), in the form proved here

**Parameters.** Fix a real $c$ with $0<c\le\frac12$ and an integer $n\ge1$ such that
- (H1) $cn\ge9$;
- (H2) $n<cn(cn-1)/2$;
- (H3) $h(n)>\max(f_1(n),f_2(n))$, where $h(x)=cx\ln(cx/e)-\ln2$,
  $f_1(x)=4\sqrt x(\ln x)^2$, $f_2(x)=72(\ln x)^3$.

Put $Q:=(cn/e^2)^{cn}$, $\alpha:=1/\lfloor1/c\rfloor!$, $L:=\lfloor\log_2(1/c)\rfloor$, and
for real $x>0$ let $\lambda(x)$ be the number of integers $j\ge1$ with $2^jcn\le x$. Then
$\lambda$ is nondecreasing; $\lambda(x/2)=\lambda(x)-1$ for $x\ge2cn$; and
$\lambda(x)\le L$ for $x\le n$ (as $2^jcn\le n$ gives $j\le\log_2(1/c)$).

**Lemma 88\*.** Let $G\le\mathrm{Sym}(D)$ with $d\le n$, and suppose $G$ has a
composition factor $\mathrm{Alt}_m$ with $m\ge cn$. Then
- (i) $\mathrm{Alt}(A)^D\le G$ for some $A\subseteq D$ with $|A|\ge cn$; or
- (ii) $[\mathrm{Sym}(D):G]\ge Q\,\alpha^{\lambda(o(G))}$.

Comparison with the paper's Lemma 88 (TeX 2976 to 2984). The paper states it for a family
and "every large enough $n$"; here $n$ is fixed and the conditions on $n$ are (H1) to
(H3). Case (i) is the paper's (i) by the equivalence after Lemma 87. In (ii) the paper has
$\frac1n(2d\alpha/e)^{cn/2}\alpha^\ell$, with $\ell$ the number of transitive imprimitive
steps of the recursion; here $\lambda(o(G))$ plays the role of $\ell$, and the bound $Q$
does not depend on $d$. This changes only the bookkeeping. It removes the paper's chains with
"$\approx$" (TeX 2999 to 3013, 3017 to 3020, 3033 to 3043, 3048 to 3052), which H-05 had
replaced by the inequalities B1 and B2.

*Proof.* Induction on the pair $(d,|G|)$, ordered lexicographically. The hypotheses on
$c,n$ do not change. By F3, $m\le d$, and some $G$-orbit has at least $m\ge cn$ points.
Three facts are used repeatedly:
- (Q1) $|A|!\ge Q$ whenever $|A|\ge cn$: $|A|!\ge(|A|/e)^{|A|}\ge(cn/e)^{cn}\ge Q$, as
  $x\mapsto x\ln(x/e)$ is increasing for $x\ge1$.
- (Q2) $\alpha\le1$, so $Q\alpha^j$ decreases in $j$; and $Q\ge Q\alpha^j$.
- (Q3) $m\ge cn\ge9\ge5$ by (H1).

There is no separate base case. The paper's base case "if $G=\mathrm{Alt}_m$, then (i)"
(TeX 2986) is false if read up to isomorphism (H-05, row L88-base); here a group isomorphic
to $\mathrm{Alt}_m$ simply goes through the cases below, and $G=\mathrm{Alt}(D)$ falls in
Case 3.

**Case 1: $G$ intransitive** (paper TeX 2989 to 3044). Let $\Omega$ be an orbit with
$|\Omega|\ge m$ (F3), $\Delta:=D\setminus\Omega\ne\emptyset$, $d':=|\Delta|$, and
$N:=G_{(\Omega)}$. Then $N\lhd G$ (pointwise stabiliser of an invariant set), restriction
to $\Omega$ maps $G$ onto $G^\Omega$ with kernel $N$, so $G/N\cong G^\Omega$; and $N$ acts
faithfully on $\Delta$ (it fixes $\Omega$), so $N\cong N^\Delta\le\mathrm{Sym}(\Delta)$ and
$|N|\le d'!$. By Lemma 86 (F1), $\mathrm{Alt}_m$ is a composition factor of $N$ or of
$G^\Omega$.

*1a. $\mathrm{Alt}_m$ is a composition factor of $N$.* Apply the induction hypothesis to
$N^\Delta$ (degree $d'<d$). If (i): $\mathrm{Alt}(A)^\Delta\le N^\Delta$ with
$A\subseteq\Delta$, $|A|\ge cn$; elements of $N$ are the identity on $\Omega$, so
$\mathrm{Alt}(A)^D\le N\le G$: (i) for $G$. If (ii):
$|N|\le d'!/(Q\alpha^{\lambda'})$ with $\lambda'=\lambda(o(N^\Delta))$, and
$|G|=|N|\,|G^\Omega|\le d'!\,(d-d')!/(Q\alpha^{\lambda'})$, so
$[\mathrm{Sym}(D):G]\ge\binom d{d'}Q\alpha^{\lambda'}\ge Q\alpha^{\lambda(o(G))}$, because
$N$-orbits lie inside $G$-orbits, so $o(N^\Delta)\le o(G)$, and Q2. (ii) for $G$. This is
the paper's argument; the needed inequality is just $\binom d{d'}\ge1$.

*1b. $G^\Omega\cong\mathrm{Alt}_m$* (the paper's "$H\cong G/N$", TeX 3016). $G^\Omega$ is
transitive and faithful on $\Omega$, $m\ge9$ (Q3), and
$|\Omega|\le n<cn(cn-1)/2\le\binom m2$ by (H2) and $m\ge cn$. By Lemma F,
$G^\Omega=\mathrm{Alt}(\Omega)$. Lemma L with $A=\Omega$ ($|\Omega|\ge m\ge5$): either
$\mathrm{Alt}(\Omega)^D\le G$, which is (i) as $|\Omega|\ge cn$; or
$[\mathrm{Sym}(D):G]\ge|\Omega|!\ge Q$ by Q1, which gives (ii) by Q2.

*1c. Otherwise $\mathrm{Alt}_m$ is a composition factor of $G^\Omega$.* Apply the induction
hypothesis to $X:=G^\Omega$ (degree $|\Omega|<d$). If (i): $\mathrm{Alt}(A)^\Omega\le X$
with $A\subseteq\Omega$, $|A|\ge cn\ge5$. Lemma L: (i) for $G$, or
$[\mathrm{Sym}(D):G]\ge|A|!\ge Q$, which is (ii). If (ii):
$|X|\le|\Omega|!/(Q\alpha^{\lambda''})$ with $\lambda''=\lambda(|\Omega|)\le\lambda(o(G))$,
and $|G|=|N||X|\le d'!\,|\Omega|!/(Q\alpha^{\lambda''})$, so
$[\mathrm{Sym}(D):G]\ge\binom d{d'}Q\alpha^{\lambda''}\ge Q\alpha^{\lambda(o(G))}$: (ii).
The paper's case split "$d'\ge cn$ or $d'<cn$" (TeX 3039) is not needed. The paper's
claim in this case (TeX 3024) is replaced by Lemma L (Section 2).

**Case 2: $G$ transitive, not primitive** (paper TeX 3046 to 3064). Fix a block system
with $b$ blocks of size $a$, $1<a<d$, $ab=d$. Let $N$ be the kernel of the action on blocks;
$N\lhd G$ and $G/N$ is isomorphic to the group induced on the $b$ blocks. By F1,
$\mathrm{Alt}_m$ is a composition factor of $G/N$ or of $N$.

*2ab. $\mathrm{Alt}_m$ is a composition factor of $G/N$* (this includes the paper's
"$G/N\cong\mathrm{Alt}_m$"). By F2, $m!/2\le|G/N|\le b!$, so $b\ge m\ge cn\ge9>e^2$. $G$
permutes the blocks and each block, so $|G|\le(a!)^bb!$. Then
$$[\mathrm{Sym}(D):G]\ge\frac{d!}{(a!)^bb!}\ge\frac{(d/e)^d}{a^d\,b^b}=\frac{b^{d-b}}{e^d}
\ge\Big(\frac{\sqrt b}e\Big)^d\ge\Big(\frac{\sqrt b}e\Big)^{2b}=\Big(\frac b{e^2}\Big)^b\ge
Q,$$
using $d!\ge(d/e)^d$, $a!\le a^a$, $b!\le b^b$, $d/a=b$; then $d-b\ge d/2$ (as $a\ge2$);
then $\sqrt b/e\ge1$ and $d\ge2b$; and finally that $x\mapsto x\ln(x/e^2)$ is increasing for
$x\ge e$ and $b\ge cn$. So (ii) holds by Q2. [computed] T3 checks the inequality exactly
for $8\le b\le60$, $2\le a\le12$. (The paper uses $(2d\alpha/e)^{d/2}$ here; its $a\le
\lfloor1/c\rfloor$ is not needed.)

*2c. $\mathrm{Alt}_m$ is a composition factor of $N$.* $N$ maps each block to itself, so
its orbits lie in blocks. By F3 some $N$-orbit has at least $m\ge cn$ points, so $a\ge cn$
and $b=d/a\le d/(cn)\le1/c$; hence $[G:N]\le b!\le\lfloor1/c\rfloor!=1/\alpha$. Also
$d=ab\ge2cn$ and $o(N)\le a\le d/2$. $N\ne G$, since $N$ is intransitive ($b\ge2$). Apply
the induction hypothesis to $N$ (same degree, smaller order). If (i) for $N$, then (i) for
$G$, since $N\le G$ on the same set. If (ii): since $\lambda$ is nondecreasing and $d\ge2cn$,
$\lambda(o(N))\le\lambda(d/2)=\lambda(d)-1$, so
$$[\mathrm{Sym}(D):G]=\frac{[\mathrm{Sym}(D):N]}{[G:N]}\ge Q\alpha^{\lambda(d)-1}\cdot\alpha
=Q\alpha^{\lambda(d)}=Q\alpha^{\lambda(o(G))}.$$
This is the paper's argument with $\ell$ replaced by $\lambda$. The paper's "the blocks are
the orbits of $N$" (TeX 3058) is loose: $N$-orbits lie inside blocks (H-05). Only that is
used.

**Case 3: $G$ primitive** (replaces the paper's TeX 3066 to 3073, which uses Theorem 85).
- If $\mathrm{Alt}(D)\le G$: take $A=D$. Then $|A|=d\ge m\ge cn$ (F3), so (i).
- Otherwise $G$ is a proper primitive group: primitive and different from
  $\mathrm{Alt}(D),\mathrm{Sym}(D)$ [DM, p. 77, definition; DM p. 143 uses "proper" in
  this sense for Thms 5.3A and 5.6A]. If $G$ is not 2-transitive, $|G|<\exp(f_1(d))$
  [DM, Thm 5.3A(iii), p. 154]. If $G$ is 2-transitive, it is a proper 2-transitive group
  and $|G|\le\exp(f_2(d))$ [DM, Thm 5.6A, p. 166]. Both $f_1,f_2$ are increasing on
  $[1,\infty)$ and $d\le n$, so $\ln|G|\le\max(f_1(n),f_2(n))$. On the other hand, by F2,
  $|G|\ge m!/2\ge\lceil cn\rceil!/2$, and
  $\ln(\lceil cn\rceil!)\ge\lceil cn\rceil\ln(\lceil cn\rceil/e)\ge cn\ln(cn/e)$, so
  $\ln|G|\ge h(n)$. (H3) makes these two bounds contradict each other. So this sub-case does
  not occur.

So Case 3 always ends in (i), contributes nothing to $\lambda$, and Theorem 85 (Babai's
Thm 3.2.1, resting on Cameron 1981 and Maróti 2002) is not used. This is H-09 Section 6.

Every case recurses to a smaller pair $(d,|G|)$ (1a and 1c lower $d$; 2c keeps $d$ and
lowers $|G|$) or ends. This completes the induction. $\square$

## 5. The replacement for Lemma 89

The paper's Lemma 89 (TeX 3077 to 3080; "Lemma 2.2 in" Babai, Cameron, Pálfy 1982, doi
10.1016/0021-8693(82)90323-4, not read): a permutation group of degree $n$ with no
composition factor isomorphic to an alternating group of degree $>C$ has order
$\le C^{n-1}$ ($C\ge6$). It is not used. In its place (H-09 Section 4):

**Lemma P.** Let $C\ge6$ be real, and suppose every proper primitive group of every degree
$r$ has order at most $C^{r-1}$. Then every $G\le\mathrm{Sym}(D)$ with
$\mathrm{alt}(G)\le C$ has $|G|\le C^{d-1}$.

*Proof.* Induction on $d$; for $d=1$, $|G|=1$.
(a) $G$ intransitive. Let $\Delta$ be an orbit and $\Gamma=D\setminus\Delta\ne\emptyset$,
both $G$-invariant. $g\mapsto(g^\Delta,g^\Gamma)$ is an injective homomorphism
$G\to G^\Delta\times G^\Gamma$. $G^\Delta\cong G/G_{(\Delta)}$ and $G^\Gamma$ are quotients
of $G$, so their $\mathrm{alt}$ is $\le C$ (F1). By induction
$|G|\le C^{|\Delta|-1}C^{|\Gamma|-1}\le C^{d-1}$.
(b) $G$ transitive with $b$ blocks $B_1,\dots,B_b$ of size $a$, $1<a<d$. Let $N$ be the
kernel on blocks. $G/N$ is a quotient of $G$ acting faithfully on $b<d$ blocks, so
$|G/N|\le C^{b-1}$. $N$ embeds in $\prod_iN^{B_i}$; each $N^{B_i}$ is a quotient of
$N\lhd G$, so $\mathrm{alt}(N^{B_i})\le\mathrm{alt}(N)\le C$ (F1), and
$|N^{B_i}|\le C^{a-1}$. So $|G|\le C^{b(a-1)}C^{b-1}=C^{d-1}$. Only normal subgroups and
quotients of $G$ are used; this is why the hypothesis may be on composition factors
(DM's proof of their Thm 5.8A, p. 173, uses a non-normal subgroup).
(c) $G$ primitive. If $\mathrm{Alt}(D)\le G$ and $d\ge5$: $\mathrm{Alt}(D)\lhd G$ is simple
(DM Cor 3.3A), so it is a composition factor of $G$ (F1), $d\le C$, and
$|G|\le d!\le d^{d-1}\le C^{d-1}$ ($d!=d\cdot(d-1)!\le d\cdot d^{d-2}$). If
$\mathrm{Alt}(D)\le G$ and $d\le4$: $|G|\le d!\le6^{d-1}\le C^{d-1}$ ($1,2,6,24$ against
$1,6,36,216$). Otherwise $G$ is proper primitive: the hypothesis. $\square$

**Lemma 89′.** Let $C_0:=81504$. For every real $C\ge C_0$, every $G\le\mathrm{Sym}(D)$
with $\mathrm{alt}(G)\le C$ has $|G|\le C^{d-1}$.

*Proof.* We check the hypothesis of Lemma P. Let $G$ be proper primitive of degree $r$. If
$r<C_0$: $|G|\le r!\le r^{r-1}\le C^{r-1}$, as $r<C$. If $r\ge C_0$: by DM Thms 5.3A(iii)
and 5.6A as in Case 3, $\ln|G|\le\max(f_1(r),f_2(r))\le(r-1)\ln6$, so
$|G|\le6^{r-1}\le C^{r-1}$. The middle inequality holds for all real $r\ge C_0$: the
functions $g_i(r)=(r-1)\ln6-f_i(r)$ are positive at $C_0$ and $g_i'=\ln6-f_i'$ is positive
at $C_0$ and increasing on $[17,\infty)$ (Section 8, item M), so $g_i>0$ on
$[C_0,\infty)$. [computed] T1: $g_1(C_0)=0.3227$, $g_2(C_0)=41913$, $g_1'(C_0)=0.579$,
$g_2'(C_0)=1.453$; for information $g_1(C_0-1)=-0.256$. $\square$

(Lemma 89 in the paper's form, $C\ge6$, would follow from Lemma P and the Praeger–Saxl bound
$4^n$ for proper primitive groups, doi 10.1112/blms/12.4.303, not held, known only from DM
pp. 167 and 176, where it is stated as an upper bound "$4^n$". It is not used. This corrects
H-09 audit D3: the strict "$<4^n$" of the H-09 note is not in the text read.)

## 6. Corollary 90, uniform form

**Corollary 90-U.** Let $k\ge1$, $c=1/(e2^k)$, and $n\ge C_0e2^k$ (that is $cn\ge C_0$).
Every $G\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:G]\le2^{nk}$ has a composition factor
$\mathrm{Alt}_a$ with $a>cn$.

*Proof* (H-05 repair of the paper's TeX 3089 to 3099, with Lemma 89′ for Lemma 89). Let
$a=\mathrm{alt}(G)$ and $C=\max(C_0,a)$. By Lemma 89′, $|G|\le C^{n-1}$. Then
$(n/e)^n\le n!\le2^{nk}|G|\le2^{nk}C^{n-1}<(2^kC)^n$, so $C>n/(e2^k)=cn\ge C_0$. Hence
$C\ne C_0$, so $C=a$ and $a>cn$. $\square$

The paper's proof argues by "suppose $f(n)\in o(n)$", which is not the negation of
$f\in\Theta(n)$ (H-05, row C90). The form above holds pointwise in $n$ and needs no family.

## 7. Proof of Lemma 74

**Proof of Theorem 74-U.** Let $k\ge1$, $c=1/(e2^k)$, $n\ge n_0(k)$, and
$G\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:G]\le2^{nk}$. Note $c\le1/(2e)<\frac12$. By
Corollary 90-U ($n\ge C_0e2^k$), $G$ has a composition factor $\mathrm{Alt}_a$, $a>cn$. The
conditions (H1) to (H3) hold (Section 8). By Lemma 88\* with $D=[n]$, either (i) gives the
claim, or $[\mathrm{Sym}_n:G]\ge Q\alpha^{\lambda(o(G))}\ge Q\alpha^L$, since $o(G)\le n$
and $\lambda(x)\le L$ for $x\le n$. Here $\lfloor1/c\rfloor=\lfloor e2^k\rfloor$ and
$L=\lfloor\log_2(e2^k)\rfloor=k+\lfloor\log_2e\rfloor=k+1$. By condition (Fin) of Section 8,
$$\ln(Q\alpha^L)=cn\ln\frac{cn}{e^2}-(k+1)\ln\big(\lfloor e2^k\rfloor!\big)>nk\ln2,$$
so $[\mathrm{Sym}_n:G]>2^{nk}$, a contradiction. So (i) holds. $\square$

This replaces the paper's final step (TeX 3105 to 3118). There, the bound
$\ell\le\log n$ and the display at TeX 3109 to 3110 fail for $\alpha=1$ (H-05, row L74
proof); here $\alpha=1/\lfloor e2^k\rfloor!<1$ and $L=k+1$ is a constant, matching H-05's
remark $\ell\le\log_2(1/c)$.

**Proof of Lemma 74 as stated.** Let $(G_n)$ and $k$ be as in Lemma 74, with
$[\mathrm{Sym}_n:G_n]\le2^{nk}$ for $n\ge N$. If $k=0$, the bound also holds with $k=1$;
so assume $k\ge1$. Put $c=1/(e2^k)\in(0,1]$. For $n\ge\max(N,n_0(k))$, Theorem 74-U gives
$A\subseteq[n]$, $|A|\ge cn$, with $\mathrm{Alt}(A)^{[n]}\le G_n$. Let
$H_n:=\mathrm{Alt}(A)^{[n]}$. Then $A$ is an $H_n$-orbit ($|A|\ge cn\ge9$, and
$\mathrm{Alt}(A)$ is transitive on $A$), and $H_n^{([n]\setminus A)}=H_n$, which is
$\mathrm{Alt}(A)$ acting on $A$. $\square$

**(L74-U)** is Theorem 74-U with $c_k=1/(e2^k)$, $m_k=n_0(k)$ (and $c_0=c_1$,
$m_0=n_0(1)$). With H-05 Section 4 (audited) it gives Theorem U, the form Lemma 80 uses.

## 8. Constants and thresholds

All from `checks/H-10_thresholds.py`, log `checks/H-10_thresholds.log` [computed; 60-digit
arithmetic, 300 digits for (Fin)].

**Item M (monotone derivatives).** $f_1'(x)=u(\ln x)$ with $u(t)=(2t^2+8t)e^{-t/2}$,
$u'(t)=(8-t^2)e^{-t/2}<0$ for $t>\sqrt8$; $f_2'(x)=v(\ln x)$ with $v(t)=216t^2e^{-t}$,
$v'(t)=216(2t-t^2)e^{-t}<0$ for $t>2$. Since $e^{\sqrt8}<17$, both $f_i'$ decrease on
$[17,\infty)$. And $h'(x)=c\ln(cx)$ increases. So each difference $h-f_i$ (or
$(r-1)\ln6-f_i$) has an increasing derivative on $[17,\infty)$: once it and its derivative
are positive at a point $N\ge17$, it is positive on $[N,\infty)$.

**Definition of $n_0(k)$.** With $c=1/(e2^k)$, $n_0(k)$ is the largest of:
- $n_3(k)$: the least integer $N\ge17$ with $h-f_i>0$ and $(h-f_i)'>0$ at $N$ for
  $i=1,2$. By item M, (H3) holds for all $n\ge n_3(k)$.
- $\lceil9/c\rceil$, for (H1).
- $\lfloor(1+2/c)/c\rfloor+1$, for (H2): $n<cn(cn-1)/2\iff c(cn-1)>2$, monotone in $n$.
- $\lceil C_0/c\rceil=\lceil C_0e2^k\rceil$, for Corollary 90-U. It implies (H1).
- $n_{\mathrm{fin}}(k)=\lfloor x^*/c\rfloor+1$, for (Fin), where $x^*$ is the root of
  $\varphi(x)=x\ln(x/e^2)-K_1-K_2x$, $K_1=(k+1)\ln(\lfloor e2^k\rfloor!)$,
  $K_2=k\ln2/c$. Here $\varphi'(x)=\ln x-1-K_2$, and $\varphi<0$ on
  $(0,e^{1+K_2}]$ (there $x(\ln x-2-K_2)\le-x$), so $\varphi$ has one root $x^*$ and is
  positive beyond it. (Fin) is $\varphi(cn)>0$.

Existence for every $k$: $h(x)$ grows like $cx\ln x$ while $f_i(x)=o(x)$ and $f_i'\to0$, and
$\varphi(x)\to\infty$; so each threshold is finite.

| $k$ | $c$ | $\lfloor1/c\rfloor$ | $L$ | $n_3$ | (H1) | (H2) | Cor 90-U | $n_{\mathrm{fin}}$ | $n_0(k)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.18394 | 5 | 2 | 107776 | 49 | 65 | 443102 | 1792 | **443102** |
| 2 | 0.09197 | 10 | 3 | 602790 | 98 | 248 | 886204 | 282630568 | **282630568** |
| 3 | 0.04598 | 21 | 4 | 3206765 | 196 | 968 | 1772407 | $6.995\cdot10^{21}$ | $6.995\cdot10^{21}$ |
| 4 | 0.02299 | 43 | 5 | 16447158 | 392 | 3827 | 3544814 | $7.537\cdot10^{54}$ | $7.537\cdot10^{54}$ |
| 5 | 0.01150 | 86 | 6 | 82027911 | 783 | 15220 | 7089627 | $5.414\cdot10^{133}$ | $5.414\cdot10^{133}$ |

The log prints the exact integers for $k=3,4,5$, and (T9) rechecks every condition at
$n=n_0(k)$. For information: $n_3(k)-1$ fails (H3) for $k\le5$; with the exact
$\ln(\lceil cn\rceil!/2)$ in place of $h$ the H-09 audit found $107763$, $602762$,
$3206724$ (U4), slightly smaller, as expected. Only the existence and the validity of the
thresholds are used, not their minimality. The thresholds are very large; Lemma 74 is an
asymptotic statement and they play no other role.

Other constants: $C_0=81504$ (Section 5; T1). $Q=(cn/e^2)^{cn}$,
$\alpha=1/\lfloor1/c\rfloor!$, $L=\lfloor\log_2(1/c)\rfloor$ (Section 4). The bound
$m\ge9$ in Lemma F (Section 3; T2).

## 9. Where each step stands

| Step | Where here | Paper (TeX) | Rests on |
| --- | --- | --- | --- |
| Lemma 86, F1 to F3 | §1 | 2955 to 2965, 2990 | Jordan–Hölder, correspondence and third isomorphism theorems [background] |
| Normal subgroups of $\mathrm{Alt}(A),\mathrm{Sym}(A)$, $|A|\ge5$ | §2 | 2973 (used) | DM Cor 3.3A, p. 79 |
| Lemma 87 | §2 | 2968 to 2974 | the above |
| Lemma L | §2 | 3016, 3023 to 3026 | Lemma 87; counting injections |
| Lemma F | §3 | 3016 (unstated) | DM Thm 5.2A, p. 147 |
| Lemma 88\*, Cases 1, 2 | §4 | 2976 to 3064 | F1 to F3, Lemmas 87, L, F; $x!\ge(x/e)^x$ |
| Lemma 88\*, Case 3 | §4 | 3066 to 3073 (Thm 85 there) | DM Thm 5.3A(iii), p. 154; Thm 5.6A, p. 166; (H3) |
| Lemma P, Lemma 89′ | §5 | 3077 to 3080 (BCP82 there) | DM Thms 5.3A(iii), 5.6A, Cor 3.3A; T1 |
| Cor 90-U | §6 | 3084 to 3099 | Lemma 89′ |
| Lemma 74, Theorem 74-U | §7 | 3104 to 3118 | all of the above; T4 to T9 |

## 10. Corrections of the H-09 audit defects

- **D1** (account of DM's proof of 5.2A): corrected in Section 3, "On DM's proof of Thm
  5.2A". Lemma F rests on the statement of 5.2A; its proof in DM is not verified here, and
  depends on exercises and a table not checked. Remark in Section 3: Lemma F can be avoided.
- **D2** (tail of case (ii) of 5.2A at $r=2$): proved for every $h\ge4$ in Section 3, with
  the argument of the audit log (U3) written out; T2.
- **D3** (strict $<4^n$ for Praeger–Saxl): Section 5, last paragraph. Praeger–Saxl is not
  used.
- **D4** (Jordan–Hölder not read; Stirling and the third isomorphism theorem unlisted):
  every background result is named in Section 0 and Section 9. Stirling's formula is not
  used; only $x!\ge(x/e)^x$ and $x!\le x^x$, proved in Section 0. No sentence here claims
  that Lemma 74 rests only on statements read in a held source.
- **D5** (line range): appendix 10.4 is TeX lines 2931 to 3137 of a 3138-line file
  (header of this note).

## 11. Outside inputs

| Input | Used in | Where read | Read depth |
| --- | --- | --- | --- |
| Pago23, Lemma 74 and appendix 10.4 | §0, structure of §§1 to 7 | arXiv 2302.05426 v1, TeX 2316 to 2335, 2925 to 3138 | Full text of these lines, this run |
| DM96 p. 12: primitive, imprimitive | §0, Cases 2, 3 | H-08 (p. 12, text layer) | Definition read (H-08) |
| DM96 p. 77: "properly primitive" | Case 3, Lemma P | H-09 audit (page image) | Definition read (H-09 audit); text layer of p. 143 read this run for "proper" in 5.3A, 5.6A |
| DM96 Cor 3.3A, p. 79: $\mathrm{Alt}(\Omega)$ simple for $|\Omega|\ge5$ | §2, §3, Lemma P | H-09 audit (pp. 78 to 79, page image); label confirmed in the text layer this run | Statement and proof read (H-09 audit) |
| DM96 Thm 5.2A, p. 147 | Lemma F | H-08, H-09 and H-09 audit (page images, 400 dpi) | Statement read in full; proof read, not verified (D1) |
| DM96 Thm 5.3A(iii), p. 154 | Case 3, Lemma 89′ | H-09 and its audit (page image beyond the crop box; the default render cuts this line) | Statement read; proof not read |
| DM96 Thm 5.6A, p. 166 | Case 3, Lemma 89′ | H-09 and its audit (page image) | Statement read; proof not read |
| Jordan–Hölder; correspondence and isomorphism theorems; Lagrange; orbit–stabiliser | §§1 to 7 | — | Background by the chair's ruling; not sourced |

Not used: Theorem 85 (Babai, arXiv 1512.03547, Thm 3.2.1), Cameron 1981, Maróti 2002, BCP82
Lemma 2.2, Praeger–Saxl 1980, Stirling's formula, DM Thm 5.2B, Bochert's theorem.

## 12. Not verified

1. The proofs of DM Thms 5.3A and 5.6A (and of the lemmas behind them: 5.3A, 5.3B, 5.5A to
   5.5D, 5.6A to 5.6C, Thms 5.4A, 5.5B, 5.7A). Only their statements are used. DM do not
   mark them as depending on the classification of finite simple groups (H-09 audit).
2. The proof of DM Thm 5.2A (D1). Only its statement is used, in Lemma F, and Lemma F can be
   avoided (Remark, Section 3).
3. The meaning of "proper" in Thms 5.3A and 5.6A: taken from the definition on p. 77 and the
   chapter introduction on p. 143, read in the text layer in this run (the introduction
   says that a proper primitive group that is not 2-transitive obeys 5.3A, and a proper
   2-transitive group obeys 5.6A). Not re-read in the page image in this run.
4. Jordan–Hölder and the other background results: not sourced (chair's ruling).
5. The thresholds are floating-point computations at 60 (or 300) digits, with margins
   printed in the log; the analytic tail arguments are in Section 8, item M, and are part of
   the proof, not of the script.
6. The whole note is my argument and is unaudited. In particular Lemma L departs from the
   paper and from the audited H-05 repair (the bound $d!/|A|!$ in place of $(d-|A|)!$), and
   Lemma 88\* uses a different bound in (ii) from the paper's.
