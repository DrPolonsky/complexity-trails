# T-08. Lemma 4.2 of Gurevich and Shelah, in the form Proposition U uses, with proof

Builder run 1 of 7 Dec 2026 (about 16:58 to 17:20). Audited:
`ledger/2026-12-07-T-08-auditor-1.md` (run 122, pass, five minor defects of wording).
The chair ruled Lemma A, item 6.1 of T-02, proved (`ledger/2026-12-07-T-02-chair-1.md`).
Builder run 2 of 7 Dec 2026 corrected the wording after the audit. It changed no proof
step and no statement. Its changes are listed in §12 and are not audited. T-09
builder run 2 updated one status row after the T-09 audit (§13).

**Marks.** As in `notes/t/T-02-proposition-U.md`.
- [proved here]: a complete proof is in this note.
- [sourced: page, read depth]: a statement of the paper, read in the full text.
- [computed]: `checks/T-08_lemma42_check.py`, log beside it.
- [not verified]: taken on trust; the reason is given.

**Source.** Y. Gurevich, S. Shelah, *On finite rigid structures*, J. Symbolic Logic 61
(1996) 549–562, doi 10.2307/2275675 (identifier resolved by the second T-01 audit; not
resolved again here). Copy: `sources/pdf/Gurevich-Shelah-1996-finite-rigid-structures-JSL-published-ShelahArchive.pdf`,
sha256 prefix 04ddbc76, the same file as in the T-01 audits. Read in this run on page
images rendered by Ghostscript at 200 dpi, in full: pp. 550, 551, 555, 556, 558, 559,
560. (P. 551 also has Lemma 2.1.1: in a 2-meager hypergraph two hyperedges share at
most one vertex; used only in the remark of §7.)
The text layer of pp. 555–556 is too poor to use. The arXiv version (math/9411236)
states a different lemma under the same number and was not used.

**Result of this run.** The journal proof of Lemma 4.2 (pp. 559–560) goes through, for
the form below. Every auxiliary statement it uses is proved here. The paper is used
only for its definitions, which are restated. Neither Theorem 1.1 nor Theorem 3.1 nor
Lemma 4.1 is used. The printed proof has eight small slips or omissions (§8). None is a
gap: each closes in a few lines, written out below. Its appeal to Theorem 1.1 is a
citation of Immerman and Lander with a hint of proof, not a slip; Proposition 6.1
replaces it (§§6, 8).

## 1. The statement

**Lemma A (journal Lemma 4.2, as used by T-02 6.1).** Let $k\ge1$. Let $M=(U,E,T)$ be
a 2-multipede whose segment hypergraph $H_M$ is $k$-meager. Let $x$ be a segment of $M$
with feet $a,b$. Then for every formula $\varphi(v)$ of $C^k_{\infty\omega}$ over
$\{E,T\}$ whose free variables are among $\{v\}$:
$$M\models\varphi[a]\iff M\models\varphi[b].$$

| Parameter | Value in Lemma A |
| --- | --- |
| structure | any 2-multipede (Defs 4.1–4.3, pp. 558–559) in the vocabulary $\{E,T\}$, with the convention of T-02 1.4 for $T$ |
| oddness, standard form | not assumed |
| meagerness | $H_M=(R(E),T\cap\binom{R(E)}{3})$ is $k$-meager: no nonempty set of at most $2k$ segments is dense |
| logic | $C^k_{\infty\omega}$ (T-02 1.9): atoms with $=,E,T$; $\neg$; $\bigwedge,\bigvee$ over arbitrary sets; $\exists^{\ge m}$ for all $m\ge0$ |
| variables | at most $k$ distinct variables, free or bound; the free variable $v$ is one of the $k$ |
| constants | none |

**Relation to the journal statement** [sourced: p. 559, full text]. The journal Lemma
4.2 reads: "Let $M$ be a $k$-meager 2-multipede and $\Upsilon$ be the extension of the
vocabulary of $M$ by means of individual constants for every segment of $M$. No
$\Upsilon$-formula $\varphi(v)$ in $L^k_{\infty,\omega}+C$ distinguishes between the two
feet of any segment of $M$." Lemma A differs in two ways.
- "$k$-meager 2-multipede" is not defined in the paper. Lemma A reads it on the segment
  hypergraph. This is reading 1.5 of T-02 [convention], with the reasons given there and
  in the T-01 sheet §4.
- Lemma A has no constants. It is the special case of formulas that do not use them.

So Lemma A is not a statement of the paper. It is proved here, along the lines of the
paper's proof.

## 2. Definitions

All in [sourced: pp. 551, 555, 558, 559, full text], restated in the repository's
notation.

**2.1 Hypergraphs** (Sect. 2.1, Defs 2.1.1, 2.4.1). A hypergraph is $H=(U,T)$, $U$
nonempty (and finite throughout this note), $T$ a
set of 3-element subsets of $U$. For nonempty $X\subseteq U$, $[X]$ is the number of
$h\in T$ with $h\subseteq X$. $X$ is *dense* if $|X|\le2[X]$. $H$ is *$l$-meager* if no
nonempty $X$ with $|X|\le2l$ is dense. $X$ *attracts* $y$ if $\{x_1,x_2,y\}\in T$ for
some $x_1,x_2\in X$; then $x_1,x_2,y$ are distinct. $X$ is *closed* if it contains every
vertex it attracts. $\mathrm{cl}(X)$ is the least closed set containing $X$.

**2.2 Multipedes** (Defs 4.1–4.3). As in T-02 1.3. $R(E)$ is the set of segments and
$D(E)$ the set of feet. $S(a)$ is the segment of a foot $a$, $S(s)=s$ for a segment
$s$, and $S(X)=\{S(x):x\in X\}$. $\mathrm{Ft}(Y)$ is the set of feet of the segments in
$Y$. For a segment hyperedge $h$, $P_h$ is the set of its positive slaves.

**2.3 Repletion and closure** (p. 559). A set $X$ of elements is *replete* if, for
every foot $a$, $a\in X\iff S(a)\in X$. The *repletion* of $X$ is the least replete
set containing $X$. $X$ is *closed* if it is replete and its set of segments is closed
(Def 2.4.1). The *closure* $\bar X$ is the least closed set containing $X$.

A set of segments attracts the same vertices in $(U,T)$ and in $H_M$, since every
hyperedge consists of segments only or of feet only. So "closed" may be read in either.

**2.4 Maps** (p. 559). A *partial automorphism* is a partial isomorphism from $M$ to
$M$: an injective map $\eta$ with domain $D(\eta)\subseteq U$ such that, for all
$u,w,z\in D(\eta)$, $E(u,w)\iff E(\eta u,\eta w)$ and $T(u,w,z)\iff T(\eta u,\eta
w,\eta z)$. It is *regular* if it fixes every segment in its domain and maps every foot
in its domain to a foot of the same segment. A *regular extension* of $\eta$ to a set
$Z\supseteq D(\eta)$ is a regular partial automorphism with domain $Z$ that extends
$\eta$. $\eta$ is *safe* if it has a regular extension to $\overline{D(\eta)}$.

**2.5 Flips** [convention]. For a set $D$ of elements and a set $F$ of segments,
$\rho^D_F$ is the map on $D$ that fixes segments, fixes the feet of segments outside
$F$, and sends each foot of a segment in $F$ to the other foot of that segment. Every
regular partial automorphism $\alpha$ is $\rho^{D(\alpha)}_F$ for a set $F$ that is
unique on the segments of the feet in $D(\alpha)$. Indeed, if both feet of $s$ lie in
$D(\alpha)$, injectivity forces $\alpha$ to fix both or swap both.

## 3. Hypergraph lemmas

**Lemma 3.0 (attraction chains)** [proved here; no source]. Let $H$ be a finite
hypergraph and $Y\subseteq U$.
1. Closed sets are closed under intersection, so $\mathrm{cl}(Y)$ exists. Closure is
   monotone, and $\mathrm{cl}(Y\cup W)=\mathrm{cl}(\mathrm{cl}(Y)\cup W)$.
2. Put $Z_0=Y$. While $Z_{j-1}$ is not closed, pick a vertex $z_j\notin Z_{j-1}$
   attracted by $Z_{j-1}$, and put $Z_j=Z_{j-1}\cup\{z_j\}$. The process stops at some
   $Z_p$, and $Z_p=\mathrm{cl}(Y)$. So $z_1,\dots,z_p$ lists $\mathrm{cl}(Y)-Y$, each
   $z_j$ attracted by $Y\cup\{z_i:i<j\}$.

*Proof.* (1) If every $C_i$ is closed and $x_1,x_2\in\bigcap C_i$ with
$\{x_1,x_2,y\}\in T$, then $y\in C_i$ for all $i$. Monotonicity follows from
leastness. For the last identity, each side is closed and contains the other side's
generating set. (2) $U$ is finite, so the process stops. By induction
$Z_j\subseteq\mathrm{cl}(Y)$, because $\mathrm{cl}(Y)$ is closed and contains
$Z_{j-1}$. So $Z_p\subseteq\mathrm{cl}(Y)$. $Z_p$ is closed and contains $Y$, so
$\mathrm{cl}(Y)\subseteq Z_p$. $\square$

In any such chain the witnessing hyperedges $h_1,\dots,h_j$ are distinct: $z_i\in h_i$,
while $h_{i'}\subseteq Z_{i'}\not\ni z_i$ for $i'<i$. Hence
$$[Z_j]\ge j.\tag{3.0.1}$$

**Lemma 2.4.1** [sourced: p. 555, statement and proof read in full; proved here]. *In
an $l$-meager hypergraph, if $|X|=m$ with $1\le m\le l$, then $|\mathrm{cl}(X)|<2m$.*

*Proof.* Take the chain of Lemma 3.0 from $Z_0=X$ to $Z_p=\mathrm{cl}(X)$. Then
$|Z_j|=m+j$. Suppose $p\ge m$. Then $|Z_m|=2m$ and $[Z_m]\ge m$ by (3.0.1). So $Z_m$ is
nonempty and dense, with $|Z_m|=2m\le2l$. This contradicts $l$-meagerness. Hence
$p\le m-1$ and $|\mathrm{cl}(X)|=m+p<2m$. $\square$

The paper writes $k$ for $m$ and does not exclude $m=0$. For $X=\emptyset$ the
conclusion $|\bar X|<0$ is false. Every use below has $m\ge1$.

**Lemma 2.4.2** [sourced: p. 555, statement and proof read in full; proved here]. *Let
$H$ be $k$-meager, $k\ge1$, $|Y|\le k$, and $p=|\mathrm{cl}(Y)-Y|$. Then $p<k$, and
there is an ordering $z_1,\dots,z_p$ of $\mathrm{cl}(Y)-Y$ such that each $z_j$ is
attracted by $Y\cup\{z_i:i<j\}$.*

*Proof.* If $Y=\emptyset$, then $\mathrm{cl}(Y)=\emptyset$ and $p=0<k$. Otherwise Lemma
2.4.1 with $l=k$, $m=|Y|$ gives $|\mathrm{cl}(Y)|<2|Y|$, so $p<|Y|\le k$. The ordering
is the chain of Lemma 3.0. $\square$

The ordering needs no meagerness (Lemma 3.0).

**Theorem 2.4.1** [sourced: p. 556, statement and proof read in full; proved here].
*Let $H$ be $k$-meager, $X\subseteq U$ with $|X|<k$, $z_0\notin\mathrm{cl}(X)$,
$Y=\mathrm{cl}(X)\cup\{z_0\}$, $Z=\mathrm{cl}(Y)$, $p=|Z-Y|$. Then $p<k$, and there is
an ordering $z_1,\dots,z_p$ of $Z-Y$ such that, for every $j\ge1$, $z_j$ is attracted by
$Z_{j-1}:=Y\cup\{z_i:1\le i<j\}$, and exactly one hyperedge $h_j$ witnesses it: $h_j$ is
the only hyperedge $\{u,w,z_j\}$ with $u,w\in Z_{j-1}$.*

*Proof.*
1. *Size.* $X\cup\{z_0\}\subseteq Y\subseteq\mathrm{cl}(X\cup\{z_0\})$, so
   $Z=\mathrm{cl}(X\cup\{z_0\})$ by Lemma 3.0(1). $X\cup\{z_0\}$ is nonempty with at most
   $k$ elements. Lemma 2.4.2 gives $|Z-(X\cup\{z_0\})|<k$. As $X\cup\{z_0\}\subseteq Y$,
   $p\le|Z-(X\cup\{z_0\})|<k$.
2. *Ordering.* Take the chain of Lemma 3.0 from $Y$, with witnesses $h_j$.
3. *Uniqueness.* Suppose that for some $j\le p$ a hyperedge $h'_j\ne h_j$ also has the
   form $\{u',w',z_j\}$ with $u',w'\in Z_{j-1}$. Let $S=\{h_1,\dots,h_j,h'_j\}$ and
   $V=\bigcup S$.
   - $S$ has $j+1$ distinct members. The $h_i$ are distinct by (3.0.1). $h'_j$ contains
     $z_j$, so it differs from $h_i$ for $i<j$, and $h'_j\ne h_j$ by assumption. All lie
     inside $V$, so $[V]\ge j+1$.
   - $V\subseteq Z_j=\mathrm{cl}(X)\cup\{z_0,z_1,\dots,z_j\}$.
   - Each $h\in S$ meets $\mathrm{cl}(X)$ in at most one vertex. Indeed $h$ contains some
     $z_i$ with $i\ge1$, and $z_i\notin\mathrm{cl}(X)$. If the other two vertices of $h$
     lay in $\mathrm{cl}(X)$, the closed set $\mathrm{cl}(X)$ would attract $z_i$ and
     contain it. So $|V\cap\mathrm{cl}(X)|\le j+1$.
   - Hence $|V|\le(j+1)+|\{z_0,\dots,z_j\}|=2(j+1)\le2[V]$.
   - So $V$ is nonempty and dense, and $|V|\le2(j+1)\le2(p+1)\le2k$, because $p\le k-1$.
     This contradicts $k$-meagerness. $\square$

## 4. Multipede lemmas

**Lemma 4.0 (closures in a multipede)** [proved here]. A set $X$ is replete iff
$X=Y\cup\mathrm{Ft}(Y)$ for a set $Y$ of segments, and then $Y=S(X)$. For any set $D$:
- the repletion of $D$ is $S(D)\cup\mathrm{Ft}(S(D))$;
- $\bar D=Z\cup\mathrm{Ft}(Z)$ with $Z=\mathrm{cl}_{H_M}(S(D))$.

*Proof.* Repleteness says: a segment lies in $X$ iff its feet do, and a foot lies in $X$
only with its segment. This gives the first sentence. A replete set containing $D$
contains $S(D)$ and hence $\mathrm{Ft}(S(D))$; and $S(D)\cup\mathrm{Ft}(S(D))$ is
replete and contains $D$. A closed set containing $D$ has a closed segment set that
contains $S(D)$, hence contains $Z$, and with it $\mathrm{Ft}(Z)$; and
$Z\cup\mathrm{Ft}(Z)$ is closed and contains $D$. $\square$

So $\bar D$ is monotone in $D$, and $\overline{D'}=\bar D$ whenever
$D\subseteq D'\subseteq\bar D$ (Lemma 3.0(1)).

**Fact 4.1 (slave classes)** [sourced: p. 558–559, the paragraph after Def 4.2 and Def
4.3, full text; the reformulation proved here]. Let $h$ be a segment hyperedge. Label
the two feet of each $s\in h$ by $0$ and $1$. A slave $A$ of $h$ then has a bit vector
$\lambda(A)\in\mathbb F_2^h$. Two slaves are equivalent in the paper's sense (identical,
or one obtained from the other by swapping the feet of two segments) iff
$\lambda(A)+\lambda(A')$ has weight 0 or 2. So the two classes are the two parity
classes, and by Def 4.3 there is $c_h\in\mathbb F_2$ with
$P_h=\{A:\sum\lambda(A)=c_h\}$.

**Fact 4.2 (flips and slaves)** [proved here]. Let $F$ be a set of segments and $A$ a
slave of $h$. Then $\sum\lambda(\rho_F(A))=\sum\lambda(A)+|F\cap h|$ in $\mathbb F_2$.
Hence:
1. $\rho_F$ maps $P_h$ onto $P_h$, and the negative slaves onto the negative ones, iff
   $|F\cap h|$ is even. If $|F\cap h|$ is odd, it exchanges the two classes.
2. (Unique completion.) If $h=\{s_1,s_2,s_3\}$ and $b,c$ are feet of $s_1,s_2$, exactly
   one foot $d$ of $s_3$ has $\{b,c,d\}\in P_h$.

*Proof.* $\rho_F$ changes the bit of each segment of $F\cap h$ and no other. Part 2: the
bit of $d$ is fixed by the parity $c_h$. $\square$

**Lemma 4.3 (regular maps that are partial automorphisms)** [proved here]. Let $D$ be a
set of elements and $F$ a set of segments. Then $\rho^D_F$ is a partial automorphism
iff $|F\cap h|$ is even for every segment hyperedge $h$ such that $D$ contains a slave
of $h$. If $D$ is replete, the condition reads: $|F\cap h|$ is even for every segment
hyperedge $h\subseteq S(D)$.

*Proof.* Write $\rho=\rho^D_F$.
- $\rho$ is injective. It fixes segments, maps feet to feet of the same segment, and
  maps the two feet of one segment to distinct feet.
- $E$. $E(u,w)$ holds iff $u$ is a foot and $w=S(u)$. $\rho$ preserves the kind of
  each element and the segment of each foot, and fixes segments. So
  $E(u,w)\iff E(\rho u,\rho w)$.
- $T$, mixed or segment triples. A triple of distinct elements that mixes feet and
  segments is never in $T$ (Def 4.2), and $\rho$ keeps it mixed. A triple of segments
  is fixed.
- $T$, foot triples. Let $A\subseteq D$ be three feet. By Def 4.2 a foot hyperedge
  has three feet over a segment hyperedge, so $A\in T$ iff $S(A)$ is a segment
  hyperedge $h$ and $A\in P_h$. Since $S(\rho(A))=S(A)$, the same holds for $\rho(A)$.
  By Fact 4.2(1), $A\in P_h\iff\rho(A)\in P_h$ for every slave $A\subseteq D$ of $h$
  iff $|F\cap h|$ is even, provided $D$ contains at least one slave of $h$.
- If $D$ is replete, $D$ contains a slave of $h$ iff $h\subseteq S(D)$, and then all
  eight. $\square$

**Lemma 4.4 (restriction)** [proved here; used without proof on p. 560].
1. If $\eta$ is safe and $\eta'\subseteq\eta$, then $\eta'$ is safe.
2. If $\eta$ is safe with regular extension $\gamma$ to $\overline{D(\eta)}$, and
   $D(\eta)\subseteq X\subseteq\overline{D(\eta)}$, then $\gamma|_X$ is a safe
   extension of $\eta$ to $X$.

*Proof.* (1) $\eta'$ is a partial automorphism as a restriction of one.
$\overline{D(\eta')}\subseteq\overline{D(\eta)}$ by monotonicity, and
$\gamma|_{\overline{D(\eta')}}$ is a regular extension of $\eta'$. (2)
$\overline X=\overline{D(\eta)}$ (Lemma 4.0), so $\gamma$ is a regular extension of
$\gamma|_X$ to $\overline X$. $\square$

**Claim 4.1 (uniqueness)** [sourced: p. 559, statement and proof read in full; proved
here in a stronger form]. *Let $\eta$ be a partial automorphism whose domain $D$ is
replete. Then $\eta$ has at most one regular extension to $\bar D$.* No size bound and
no meagerness is needed.

*Proof.* Let $Y=S(D)$ and $Z=\mathrm{cl}_{H_M}(Y)$, so $\bar D=Z\cup\mathrm{Ft}(Z)$.
Two regular extensions are $\rho_F$ and $\rho_{F'}$ on $\bar D$ (2.5). They agree with
$\eta$ on $\mathrm{Ft}(Y)\subseteq D$, so $F\cap Y=F'\cap Y$. Take the chain
$z_1,\dots,z_p$ of $Z-Y$ of Lemma 3.0, with $h_j=\{u_j,w_j,z_j\}$,
$u_j,w_j\in Z_{j-1}$. Suppose $F,F'$ agree on $Z_{j-1}$. Both $|F\cap h_j|$ and
$|F'\cap h_j|$ are even (Lemma 4.3, since $h_j\subseteq Z$). So
$[z_j\in F]=[u_j\in F]+[w_j\in F]=[u_j\in F']+[w_j\in F']=[z_j\in F']$ in
$\mathbb F_2$. By induction $F\cap Z=F'\cap Z$. $\square$

The journal assumes $\|S(X)\|\le k$ and cites Lemma 2.4.2 for the ordering. Its
argument is the same: the third foot is fixed by the other two (Fact 4.2(2)). For a
safe $\alpha$ with replete domain, $\bar\alpha$ denotes the unique regular extension to
$\overline{D(\alpha)}$.

**Claim 4.2 (extension)** [sourced: p. 560, statement and proof read in full; proved
here]. *Let $H_M$ be $k$-meager. Let $\alpha$ be safe, $X=D(\alpha)$ replete and
$|S(X)|<k$. Then for every element $a\notin\bar X$ there is a safe extension $\alpha'$
of $\alpha$ to the repletion of $X\cup\{a\}$ with $\alpha'(a)=a$.*

*Proof.* Put $X_0=S(X)$, so $|X_0|\le k-1$, and $W=\mathrm{cl}_{H_M}(X_0)=S(\bar X)$.
Let $z_0=S(a)$.
1. $z_0\notin W$. If $a$ is a segment, $a\notin\bar X$ gives $a\notin W$. If $a$ is a
   foot, $\bar X$ is replete and $a\notin\bar X$, so $S(a)\notin\bar X$.
2. Put $Y=W\cup\{z_0\}$ and $Z=\mathrm{cl}_{H_M}(Y)$. Theorem 2.4.1, applied in $H_M$
   to $X_0$ and $z_0$, gives $z_1,\dots,z_p$ and unique witnesses
   $h_j=\{u_j,w_j,z_j\}$, $u_j,w_j\in Z_{j-1}$.
3. Write $\bar\alpha=\rho_{F_0}$ on $\bar X$ with $F_0\subseteq W$. Define
   $F\subseteq Z$: $F\cap W=F_0$; $z_0\notin F$; and, for $j=1,\dots,p$ in order,
   $z_j\in F$ iff exactly one of $u_j,w_j$ lies in $F$.
4. Let $\beta=\rho_F$ on $Z\cup\mathrm{Ft}(Z)$. By step 1 of the proof of Theorem 2.4.1,
   $Z=\mathrm{cl}_{H_M}(X_0\cup\{z_0\})$, so this domain is
   $\overline{X\cup\{a\}}$ (Lemma 4.0).
5. $\beta$ is a partial automorphism. By Lemma 4.3 it suffices that $|F\cap h|$ is even
   for each segment hyperedge $h\subseteq Z$.
   - If $h\subseteq W$: $F\cap h=F_0\cap h$, which is even because $\bar\alpha$ is a
     partial automorphism (Lemma 4.3, the converse direction).
   - Otherwise let $j$ be least with $h\subseteq W\cup\{z_0,\dots,z_j\}$. If $j=0$, then
     $z_0\in h$ and the other two vertices of $h$ lie in $W$; the closed set $W$ would
     attract $z_0$ and contain it, against step 1. So $j\ge1$, $z_j\in h$, and the other
     two vertices lie in $Z_{j-1}$. So $h$ witnesses that $Z_{j-1}$ attracts $z_j$. By
     the uniqueness clause of Theorem 2.4.1, $h=h_j$, and $|F\cap h_j|$ is even by step
     3.
6. $\beta$ is regular, extends $\bar\alpha\supseteq\alpha$, and $\beta(a)=a$ ($a$ is a
   segment, or a foot of $z_0\notin F$).
7. Let $R=X\cup\{z_0\}\cup\mathrm{Ft}(z_0)$, the repletion of $X\cup\{a\}$. Put
   $\alpha'=\beta|_R$. Then $\bar R=\overline{X\cup\{a\}}$, and $\beta$ is a regular
   extension of $\alpha'$ to it. So $\alpha'$ is safe. $\square$

The journal defines $\beta$ on a foot $d$ of $z_j$ by choosing a positive slave
$\{b,c,d\}$ of $h_j$ and requiring $\{\beta b,\beta c,\beta d\}$ to be positive. By Fact
4.2 that is the rule of step 3, and it does not depend on the choice of the slave.

## 5. One round of the game

**Key Lemma 5.1** [proved here; the strategy is the journal's, p. 560]. Let $H_M$ be
$k$-meager. Let $\eta$ be a safe partial automorphism with $|S(D(\eta))|\le k-1$. Let
$X$ be the repletion of $D(\eta)$, $\gamma$ a regular extension of $\eta$ to
$\overline{D(\eta)}=\bar X$, and $\alpha=\gamma|_X$. Define $f\colon U\to U$ by
$f=\bar\alpha$ on $\bar X$ and $f(y)=y$ off $\bar X$. Then:
1. $f$ is a bijection of $U$;
2. for every $y\in U$, $\eta_y:=\eta\cup\{(y,f(y))\}$ is a safe partial automorphism.
   In particular it is a function: $f(y)=\eta(y)$ for $y\in D(\eta)$.

*Proof.* $\alpha$ is safe and $\bar\alpha=\gamma$ (Lemma 4.4(2), Claim 4.1).
1. $\bar\alpha=\rho_F$ on the replete set $\bar X$, so it permutes $\bar X$: it fixes
   segments and swaps the two feet of each segment of $F$. Off $\bar X$, $f$ is the
   identity.
2. Let $y\in\bar X$. Then $\eta_y\subseteq\bar\alpha$. The domain $\bar X$ of
   $\bar\alpha$ is closed, so $\bar\alpha$ is its own regular extension and is safe.
   Lemma 4.4(1) applies.
3. Let $y\notin\bar X$. Then $y\notin D(\eta)$. $|S(X)|=|S(D(\eta))|\le k-1<k$, so
   Claim 4.2 gives a safe $\alpha'\supseteq\alpha$ with $\alpha'(y)=y=f(y)$. So
   $\eta_y\subseteq\alpha'$, and Lemma 4.4(1) applies. $\square$

## 6. From the round to the logic

This section replaces the journal's appeal to its Theorem 1.1 (p. 550). The paper
cites Theorem 1.1 from its reference [3], Immerman and Lander, *Describing graphs*
(1990; reference list, p. 562). It adds one sentence: "It is not hard to prove the
theorem by induction on $\varphi$" (p. 550). [sourced: pp. 550 and 562, read in full on
page images in builder run 2.] The game is not needed. The bijection $f$ of Lemma 5.1
is used directly.

**Setting.** Fix variables $x_1,\dots,x_k$. For assignments $\beta,\beta'\colon V\to U$
with the same domain $V\subseteq\{x_1,\dots,x_k\}$, put
$\eta(\beta,\beta')=\{(\beta(x),\beta'(x)):x\in V\}$. Call the pair *good* if
$\eta(\beta,\beta')$ is a safe partial automorphism. In particular it is then a
function and injective, and its domain has at most $|V|\le k$ elements.

**Proposition 6.1** [proved here]. Let $H_M$ be $k$-meager. If $(\beta,\beta')$ is good
on $V$, then for every formula $\varphi$ of $C_{\infty\omega}[E,T]$ in the variables
$x_1,\dots,x_k$ with free variables in $V$: $M\models\varphi[\beta]\iff
M\models\varphi[\beta']$.

*Proof.* By induction on $\varphi$; formulas of $C_{\infty\omega}$ are well-founded.
The claim is proved for all good pairs at once.
- $x_i=x_j$. If $\beta(x_i)=\beta(x_j)=c$, then $(c,\beta'(x_i))$ and
  $(c,\beta'(x_j))$ lie in the function $\eta(\beta,\beta')$, so
  $\beta'(x_i)=\beta'(x_j)$. The converse holds by injectivity.
- $E(x_i,x_j)$ and $T(x_i,x_j,x_l)$, repeated variables allowed: $\eta(\beta,\beta')$
  is a partial automorphism and the arguments lie in its domain.
- $\neg$, $\bigwedge\Phi$, $\bigvee\Phi$: each member has its free variables in $V$;
  apply the hypothesis to each.
- $\varphi=\exists^{\ge m}x_i\,\psi$. Put $V_0=V-\{x_i\}$, $\beta_0=\beta|_{V_0}$,
  $\beta'_0=\beta'|_{V_0}$, $\eta_0=\eta(\beta_0,\beta'_0)$.
  - $\eta_0\subseteq\eta(\beta,\beta')$, so $\eta_0$ is safe (Lemma 4.4(1)).
  - $|S(D(\eta_0))|\le|D(\eta_0)|\le|V_0|\le k-1$. **This is the point where the
    number of variables meets the meagerness parameter.**
  - Lemma 5.1 gives a bijection $f$ such that $\eta_0\cup\{(c,f(c))\}$ is safe for every
    $c$. So the pair $(\beta_0[x_i\mapsto c],\beta'_0[x_i\mapsto f(c)])$ is good on
    $V_0\cup\{x_i\}$, which contains the free variables of $\psi$.
  - By the hypothesis for $\psi$, $f$ maps
    $A=\{c:M\models\psi[\beta_0[x_i\mapsto c]]\}$ into
    $A'=\{c':M\models\psi[\beta'_0[x_i\mapsto c']]\}$, and $f^{-1}$ maps $A'$ into $A$.
    So $|A|=|A'|$.
  - $x_i$ is not free in $\varphi$, so $M\models\varphi[\beta]$ iff $|A|\ge m$ iff
    $|A'|\ge m$ iff $M\models\varphi[\beta']$. $\square$

**Proof of Lemma A.** Rename the variables of $\varphi$ bijectively into
$x_1,\dots,x_k$ with $v\mapsto x_1$; truth is unchanged. Put $\beta=\{x_1\mapsto a\}$ and
$\beta'=\{x_1\mapsto b\}$. The pair is good:
- $\eta=\{(a,b)\}$ is a partial automorphism: one element, $E(a,a)$ and $E(b,b)$ fail,
  and $T$ needs three distinct elements.
- $\overline{\{a\}}=\{x,a,b\}$: a single segment attracts nothing (2.1).
- $\rho_{\{x\}}$ on $\{x,a,b\}$ is regular, extends $\eta$, and is a partial
  automorphism by Lemma 4.3, since no hyperedge lies inside $\{x\}$.

Proposition 6.1 gives $M\models\varphi[a]\iff M\models\varphi[b]$. $\square$

**Remark 6.2 (the journal's game)** [proved here]. In the set game of p. 550, Spoiler
lifts pebble pair $i$, leaving $\eta_0$, and chooses a set $V$ on one side. Duplicator
answers $f(V)$ or $f^{-1}(V)$. This is legal because $f$ is a bijection, so the sizes
agree. Whatever pair $(y,f(y))$ is then pebbled, the new position is
$\eta_0\cup\{(y,f(y))\}$, which is safe by Lemma 5.1. This is the journal's strategy
(p. 560). The journal does not say that $f$ is a bijection. Proposition 6.1 is the
direction of its Theorem 1.1 that is used, proved for this strategy only.

## 7. Where meagerness is used, and with which bounds

- **Only in Claim 4.2**, through the uniqueness clause of Theorem 2.4.1.
  - Claim 4.1 and Lemma 4.4 hold in every 2-multipede.
  - Lemma 5.1 assumes that $H_M$ is $k$-meager. Its proof uses this only in its call of
    Claim 4.2.
  - Proposition 6.1 assumes that $H_M$ is $k$-meager. Its proof uses this only in its
    call of Lemma 5.1. Without the hypothesis the proposition does not hold as stated:
    in $K_4^{(3)}$ with $k=4$ the starting pair of the proof of Lemma A is good, and
    the two feet are separated [computed: §10 and the T-08 audit's script; the link
    between the refinement and $C^k$ is sketched only, §10].
- **Size of the sets.** Claim 4.2 is applied to the segments of the pebbled elements
  other than the requantified one: $|X_0|\le k-1$ (Proposition 6.1). Theorem 2.4.1 then
  works with at most $k$ segments, $X_0\cup\{z_0\}$.
- **Closures.** By Lemma 2.4.1 with $l=k$:
  - $|\mathrm{cl}(X_0\cup\{z_0\})|<2(|X_0|+1)\le2k$, so the closure has at most
    $2k-1$ segments;
  - the new part $Z-Y$ has $p\le k-1$ segments (Theorem 2.4.1, step 1);
  - the closure of the pebbled segments has $|\mathrm{cl}(X_0)|\le2|X_0|-1\le2k-3$
    segments when $X_0\neq\emptyset$. This last bound is not used.
- **Dense sets refuted.** Every contradiction comes from a nonempty dense set of at most
  $2k$ segments:
  - in Lemma 2.4.1, $Z_m$ with $|Z_m|=2m\le2k$;
  - in Theorem 2.4.1, $V$ with $|V|\le2(p+1)\le2k$.

  So the proof uses exactly that no nonempty set of at most $2k$ segments is dense,
  that is, $k$-meagerness of $H_M$ in the sense of Def 2.1.1. It uses nothing about
  the feet.
- **Small $k$.** Every hypergraph is 1-meager. A hypergraph is 2-meager iff two
  hyperedges never share two vertices. For $k\le2$ Lemma A also follows without
  meagerness: with two variables an atom $T(x_i,x_j,x_l)$ repeats a variable and is
  false, so a formula sees only $E$ and $=$, and the map swapping $a$ and $b$ (fixing
  everything else) preserves those [proved here; not needed].

## 8. The printed proof, step by step: slips and omissions

Eight items, in the terms of the T-08 audit (§3). A *slip* is a misprint or an omitted
routine step (an *omission*). A *gap* would be a step that needs a new idea. All eight
are slips; none is a gap. Each is closed above, at the place named. The column "Kind"
uses the audit's labels. [sourced: pp. 555, 556, 559, 560,
read in full by builder run 1 and by the T-08 audit; the rows are restated from those
readings and were not re-read in builder run 2.]

| # | Place (journal) | As printed | What the step needs | Kind | Closed in |
| --- | --- | --- | --- | --- | --- |
| 1 | Lemma 2.4.1, p. 555 | $\|X\|=k\le l$, with no lower bound on $k$ | $k\ge1$. For $X=\emptyset$ the bound $\|\bar X\|<0$ is not true. Every use has $k\ge1$ | slip | §3, Lemma 2.4.1 |
| 2 | Lemma 2.4.2, proof, p. 555 | "Let $z_j$ be any element in $\bar Y-Y$ attracted by $Z_{j-1}$" | $z_j$ outside $Z_{j-1}$, i.e. in $\bar Y-Z_{j-1}$. Such an element exists, since $Z_{j-1}$ is not closed and $\bar Y$ is | slip | Lemma 3.0 |
| 3 | Lemma 2.4.2, proof, p. 555 | $p<\|Y\|\le k$ | for $Y=\emptyset$: $p=0<k$ directly. For nonempty $Y$ the printed bound holds | slip | Lemma 2.4.2 |
| 4 | Theorem 2.4.1, proof, p. 556 | "attracts $y_j$" | $z_j$ | misprint | Theorem 2.4.1 |
| 5 | Theorem 2.4.1, proof, p. 556 | $[V]\ge j+1$ | the $j+1$ hyperedges $h_1,\dots,h_j,h'_j$ are distinct. This takes two lines | omission | Theorem 2.4.1, step 3 |
| 6 | Claim 4.2, proof, p. 560 | $\beta(d)$ is fixed by one chosen positive slave; the proof ends "by the construction of $\beta$" | the value does not depend on the slave chosen. This follows from the parity description of the classes (p. 559) | omission | Fact 4.2, Claim 4.2 |
| 7 | main argument, p. 560 | "the remaining pebbles define a safe partial automorphism"; "there is a safe extension $\alpha$ of $\eta$ to $X$" | a restriction of a safe map is safe, and a safe map has a safe extension to the repletion of its domain. One line each | omission | Lemma 4.4 |
| 8 | main argument, p. 560 | Duplicator answers $\{f(y):y\in V\}$ | $\|f(V)\|=\|V\|$, that is $f$ injective. It holds because $\bar\alpha$ permutes $\bar X$ | omission | Lemma 5.1(1) |

**Not counted among them: the appeal to Theorem 1.1.** The main argument (p. 560)
concludes "By Theorem 1.1". Theorem 1.1 (p. 550) is cited from [3], Immerman and Lander
(p. 562). The paper adds: "It is not hard to prove the theorem by induction on
$\varphi$" (p. 550). So this is a citation with a hint of proof, not a slip of print.
The T-08 audit (§3, item 9) records that it is not a gap in the journal's proof, since
the direction used is standard. The note does not rely on it: Proposition 6.1 proves
the direction needed, for this strategy (§6). [sourced: pp. 550 and 562, read in full
on page images in builder run 2; p. 560 as read by builder run 1 and the T-08 audit.]

Two further points were reported earlier and are not slips in the proof of the form
used here. The constants of $\Upsilon$ are not treated in the proof (T-01 sheet §4; the
second T-01 audit, defect 1, gives a translation that removes them). "$k$-meager
2-multipede" is undefined (reading 1.5).

## 9. What is taken from the paper without proof

| Item of the paper | Page | Use here | Status here |
| --- | --- | --- | --- |
| Defs 2.1.1, 2.4.1, 4.1, 4.2, 4.3; slaves and their classes; replete, closed, closure, partial automorphism, regular, safe | 551, 555, 558, 559 | definitions, restated in §2 and Fact 4.1 | sourced, full text |
| Lemma 2.4.1, Lemma 2.4.2, Theorem 2.4.1 | 555, 556 | §3 | proved here |
| Claim 4.1, Claim 4.2 | 559, 560 | §4 | proved here (4.1 in a stronger form) |
| Theorem 1.1 | 550 | replaced by Proposition 6.1 | not used |
| Lemma 4.1 (rigidity) | 559 | not used; Fact 4.2 is its core step | not used |
| Theorem 3.1 (existence of odd $l$-meager hypergraphs) | 556 | not used by Lemma A; used by Proposition U (T-02 6.2) | statement sourced, read in full; proved in `notes/t/T-09-existence-of-meager-hypergraphs.md`, §§3–5, audited (run 138). So Proposition U is proved with no condition (chair's second ruling, `ledger/2026-12-07-T-02-chair-2.md`) [updated in T-09 run 2] |

So the proof of Lemma A takes nothing from the paper but definitions.

## 10. Computation

`checks/T-08_lemma42_check.py`, log `checks/T-08_lemma42_check.log`. Standard library,
seed 20261207. Run with `python3 -I checks/T-08_lemma42_check.py`. Results are in the
log and summarized in the hand-in.

**What it computes.**
- **R (logic).** The stable colouring of $U^k$ under: atomic type of the $k$-tuple
  ($=$, $E$, $T$ among its entries), then, for each position $i$, the multiset of
  colours of the tuples obtained by changing entry $i$. The feet $a,b$ are compared by
  the colours of $(a,\dots,a)$ and $(b,\dots,b)$. Equal stable colours mean
  $C^k_{\infty\omega}$-equivalence of $a$ and $b$, and different colours mean some
  $C^k$ formula $\varphi(v)$ separates them. Both directions are standard; a sketch:
  equal colours give a bijection for each counting step, as in Proposition 6.1, and
  conversely each colour class of each round is defined by a $C^k$ formula, by induction
  on rounds. [derived; the correspondence is not proved in this note.]
- **S (the strategy).** For every regular map $\eta$ with at most $k-1$ elements in its
  domain (all for $k=3$, a sample of 400 for $k=4$): whether $\eta$ is safe; whether,
  for each regular extension $\gamma$, the restriction of $\gamma$ to the repletion has a
  unique regular extension (Claim 4.1); and, for safe $\eta$, whether $f$ is a bijection
  and $\eta\cup\{(y,f(y))\}$ is safe for every $y$ (Lemma 5.1). Safety is decided by
  brute force over the flips of the closure, filtered by the parity criterion of Lemma
  4.3; each accepted map is checked literally as a partial automorphism.
- **M (teeth).** The same on hypergraphs that are not $k$-meager.

**Which cases are informative.** In the standard multipede $M(H)$ of T-02 1.7, the two
feet of $s$ lie in one orbit of $\mathrm{Aut}(M(H))$ iff $s$ lies in the support of a
vector of $\ker A_H$ [proved here: an automorphism $\theta$ induces $\pi\in
\mathrm{Aut}(H)$; the lift $(t,c)\mapsto(\pi t,c)$ is an automorphism; $\theta$ composed
with its inverse fixes segments, so it is $\rho_X$ with $X\in\ker A_H$ by Lemma 4.3; so
$\theta((s,0))=(\pi s,[s\in X])$]. For such $s$ the lemma is trivial. The script
therefore reports the *rigid* segments, those with $e_s$ in the row space of $A_H$, and
counts how many of them it tested. Odd $l$-meager hypergraphs with $l\ge3$ need many
segments (T-02 6.6), so the positive cases use non-odd hypergraphs with rigid segments,
built from graphs (each graph vertex a hyperedge, each graph edge a segment, one
dangling segment) of girth at least 4.

**Results** (log of 7 Dec 2026, about 4 minutes; script sha256 prefix
cdccd5745c7c6ca7) [computed].

| Case | Segments, hyperedges | Meagerness | R: feet separated | S: maps, safe, Claim 4.1 non-unique, invariant failures |
| --- | --- | --- | --- | --- |
| graph-built, 7 nodes (two draws) | 11, 7 | 3 | $k=3$: 0 of 11; $k=4$: 0 of 11 | $k=3$: 1496, 1496, 0, 0; $k=4$ (400 sampled): 0 failures |
| graph-built, 9 nodes (two draws) | 14, 9 | 3 | $k=3$: 0 of 14 | $k=3$: 2429, 2429, 0, 0 |
| graph-built, 11 nodes, girth $\ge5$ | 17, 11 | 4 | $k=3$: 0 of 17; $k=4$ not run (51 elements) | $k=3$: 3587, 3587, 0, 0; $k=4$ (400 sampled): 398 safe, 0, 0 |
| the same, random twist of the positive classes | as above | as above | $k=3$: 0 separated | $k=3$ (11-segment case only): 0 failures |
| $K_4^{(3)}$ | 4, 4 | 1 | $k=3$: 0 of 4; $k=4$: **4 of 4** | $k=3$: 98 safe, **20 failures** |
| four random odd hypergraphs | 5–7, 6–8 | 1 | $k=3$: 0; $k=4$: **all feet separated** | $k=3$: **41 to 115 failures** each |

- Each positive case has one rigid segment, the dangling one. So each run of R tests
  one pair of feet that no automorphism exchanges. The two draws at 7 nodes, and the two
  at 9 nodes, give identical counts and are probably isomorphic.
- The Lemma 4.3 filter of part S was cross-checked literally on 2000 rejected flip sets:
  0 mismatches.
- **Teeth.** On non-meager hypergraphs the refinement separates the feet at $k=4$, and
  the strategy of Lemma 5.1 breaks at $k=3$. So both tests can fail.
- **What the teeth do not show.** On the 3-meager cases that are not 4-meager, $C^4$
  still does not separate the rigid feet, and 400 sampled maps showed no failure of the
  strategy at $k=4$. And $C^3$ separates nothing even on the 1-meager cases. So the
  computation does not show that $k$-meagerness is needed at level $k$. Lemma A claims
  only that it suffices.

**Small cases decide nothing in general.** The cases have at most 17 segments, $k\le4$,
and meagerness at most 4. Lemma A is needed for $k=3k_0+2\ge5$ on large odd
hypergraphs, which no computation here reaches.

## 11. Not verified

- The identifier 10.2307/2275675 was not resolved again in this run (resolved by the
  second T-01 audit).
- The journal pages were read on 200 dpi images. pp. 552–554 and 557 were not read;
  nothing on them is used.
- Reading 1.5 is a convention of the repository. It is consistent with the proof, which
  uses only the segment hypergraph (§7).
- The correspondence between the refinement of §10 and $C^k$-equivalence is standard
  and only sketched here. It is used only to interpret the computation, not in the
  proof. The counterexample to Proposition 6.1 without its hypothesis (§7) rests on it.
- The note of run 1 was audited (run 122, pass). The wording corrections of builder
  run 2 (§12) are not audited.
- Builder run 2 read pp. 549, 550 and 562 on page images (150 to 170 dpi; copy with
  sha256 prefix 04ddbc76). It did not re-read pp. 555–560. The rows of §8 are restated
  from builder run 1 and from the T-08 audit, §3.

## 12. Changes in builder run 2 (7 Dec 2026)

Wording only, after the T-08 audit (`ledger/2026-12-07-T-08-auditor-1.md`). No proof
step and no statement was changed. Not audited.

| # | Location | Change | Basis |
| --- | --- | --- | --- |
| 1 | header | records the audit (run 122, pass) and the chair's ruling; points here | audit; chair's ruling |
| 2 | "Result of this run", end | "nine small slips" becomes eight; the appeal to Theorem 1.1 is named as a citation | audit, defect 2 |
| 3 | §6, first paragraph | "the paper gives no proof" replaced: Theorem 1.1 is cited from [3], Immerman and Lander (p. 562), with the sentence "It is not hard to prove the theorem by induction on $\varphi$" (p. 550); both pages read in this run | audit, defect 2 |
| 4 | §7, first bullet | "Proposition 6.1 holds in every 2-multipede" removed. Lemma 5.1 and Proposition 6.1 now carry their hypothesis ($H_M$ $k$-meager) and the call through which it is used; the counterexample $K_4^{(3)}$, $k=4$, is named | audit, defect 1 |
| 5 | §8, introduction and table | eight rows, not nine; each stated neutrally (as printed, what the step needs, kind in the audit's labels: slip, misprint, omission) | audit, defect 2 and §3 |
| 6 | §8, new paragraph after the table | the appeal to Theorem 1.1 set apart: a citation with a hint of proof, not a slip | audit, defect 2 and §3, item 9 |
| 7 | §11, bullets 4 to 6 | the counterexample of §7 marked as resting on the sketched link; audit status; pages read in this run | this run |
| 8 | §12 | this list | |

Defect 5 of the audit concerns the run-1 hand-in, `ledger/2026-12-07-T-08-builder-1.md`.
A hand-in is not edited after the fact. The count "eight" is recorded here and in
`ledger/2026-12-07-T-08-builder-2.md`.

## 13. Changes in T-09 builder run 2 (7 Dec 2026)

After the T-09 audit (`ledger/2026-12-07-T-09-auditor-1.md`, run 138, pass) and the
chair's second ruling (`ledger/2026-12-07-T-02-chair-2.md`). Not audited.

| # | Location | Change | Basis |
| --- | --- | --- | --- |
| 1 | §9, row "Theorem 3.1" | "proof not checked by any run" replaced: proved in the T-09 note, §§3–5, audited (run 138); so Proposition U is proved with no condition | T-09 audit, follow-ups; second ruling |
| 2 | §13 | this list | |

No other sentence of this note made Proposition U conditional (searched for
"conditional", "not checked" and "unchecked"). No proof step was changed.
