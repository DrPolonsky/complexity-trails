# H-05. The strong form of Theorem 75 of Pago 2023

Builder run of 7 Dec 2026. Status claimed: **sourced** for Section 1 (read depth per
item), **derived** for Sections 2 to 5. Nothing here is audited. Markers used below:
[sourced], [proved here] (a complete argument written here, unaudited), [derived]
(gaps named), [computed] (script and log in `checks/`), [not verified].

**Answer in one paragraph.** The form that Lemma 80 needs follows. It follows from
Lemma 74 *as stated* by a short argument (Section 4) that differs from the paper's proof
of Theorem 75. Padding with $\mathrm{Sym}_n$ works at the level of Lemma 74, whose
conclusion is already "for all large $n$". It does not work at the level of Theorem 75:
padding a subsequence with $\mathrm{Sym}_n$ gives indices with no singletons, so the
stated Theorem 75 is not contradicted. The proof of Lemma 74 (appendix 10.4) was read in
full. Its case analysis holds, after repairs of exposition, except for three inputs that
were not verified here: Lemma 2.2 of Babai, Cameron and Pálfy (not read), the theorem of
Cameron and Maróti behind Babai's Theorem 3.2.1 (not read), and an unstated standard
fact on small transitive actions of $\mathrm{Alt}_m$ (Section 2, step L88-1b).

## 0. Sources and read depth

| Key | Identifier | Read depth in this run |
| --- | --- | --- |
| Pago23 | arXiv 2302.05426 v1 (only version, per the audit of H-01) | TeX source `fullVersion.tex`, unpacked in the session scratchpad. Read in full: Section 8.1 (lines 2265 to 2355: Def 70, Lemmas 71 to 73 with proofs, Lemma 74, Thm 75, its proof sketch and the commented draft proof); Lemma 80 with its full proof and Cor 81 (lines 2463 to 2557); appendix Section 10.4 in full (lines 2931 to 3137: Thm 85, Lemmas 86, 87, 88, 89, Cor 90, the proofs of Lemma 74 and Thm 75). Pages are the v1 PDF page numbers, which equal the headers; located by text extraction |
| PagoDiss | No DOI found. Open copy: `https://logic.rwth-aachen.de/pub/pago/diss.pdf` | Identity: title page reads "Limitations of Choiceless Computation", dissertation of Benedikt Pago, RWTH Aachen, referees Erich Grädel and Anuj Dawar, oral examination 12 July 2023. The URL returns HTTP 200, `application/pdf`, 1,617,596 bytes. A fresh download and the shared-folder file `Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf` have the same SHA-256 (prefix `52a82475bc2d519f1fcc`). Read in extracted text: Section 4.3 opening, Thm 4.3.1, Lemma 4.3.8, Lemma 4.3.6, Cor 4.3.7 (statements), the remark after Thm 4.3.1, the Chapter 7 remark (text p. 126), the Chapter 9 passages that use Thm 4.3.1 (text pp. 201 and 205), and Section 9.3. Not read in full |
| Babai15 | arXiv 1512.03547 v2 | pp. 30 and 31 of the PDF read in the rendered page: Thm 3.2.1, Def 3.2.2, Thm 3.2.3 (Cameron; Maróti), Props 3.2.4 and 3.2.5 with proofs; Section 1.2.1 (Johnson groups) in extracted text |
| BCP82 | doi 10.1016/0021-8693(82)90323-4 (as listed in H-02; not resolved again here) | **Not read.** Known only as Pago23 quotes it (Lemma 89) |
| DM96 | Dixon and Mortimer, *Permutation Groups*, GTM 163 | **Not read.** No open copy (H-02). Thm 5.2A/5.2B known only as quoted in H-02 |
| MFCS | doi 10.4230/LIPIcs.MFCS.2023.73 | Section 6 (p. 73:13) only: the hypercube proof is outlined there; Thm 75 is not stated |

## 1. The statements, from the source [sourced]

Notation of the source. $G^{(\Delta)}$ is the pointwise stabiliser of $\Delta$ in $G$;
$G^{\Delta}$ the action on an invariant set $\Delta$. Def 70 (p. 49): a partition
$\mathcal P$ of $A$ is an *alternating supporting partition* of $G\le\mathrm{Sym}(A)$ if
$\prod_{|P|<5}\mathrm{Sym}(P)\times\prod_{|P|\ge5}\mathrm{Alt}(P)\le G$. Lemma 71: there
is a unique coarsest one, $\mathrm{SP}_A(G)$; its proof shows that the finest common
coarsening of two alternating supporting partitions is again one. Lemma 73:
$G\le\mathrm{Stab}(\mathrm{SP}_A(G))$ (setwise).

**Lemma 74 (p. 51; restated p. 71).** Let $(G_n)_{n\in\mathbb N}$ with
$G_n\le\mathrm{Sym}_n$ for all $n$. Assume there is a constant $k\in\mathbb N$ with
$[\mathrm{Sym}_n:G_n]\le2^{nk}$ "asymptotically". Then there is a constant $0<c\le1$
such that for all large enough $n$, $G_n$ has a subgroup $H_n$ with
$\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}$ for some $H_n$-orbit $A$ with $|A|\ge cn$.
Quantifiers: $\forall(G_n)\ [\exists k\ \forall^\infty n\ \mathrm{index}\le2^{nk}]
\Rightarrow\exists c>0\ \forall^\infty n\ \exists H_n,A\ (\dots)$.

**Theorem 75 (p. 51; restated and proved pp. 78 to 79).** Let $k\in\mathbb N$ be
constant, $G_n\le\mathrm{Sym}_n$, and $[\mathrm{Sym}_n:G_n]\le2^{nk}$ for all large
enough $n$. "Then the number of singleton parts in $\mathrm{SP}_A(G_n)$ grows at most
sublinearly. In other words: There is no constant $0<c\le n$ such that for all large
enough $n$, there exists a $\Delta_n\subseteq[n]$ of size $|\Delta_n|\ge cn$ on which
$\mathrm{SP}_A(G_n)$ contains only singleton parts." (The "$\le n$" is a typo for
"$\le1$"; the proof writes $0<c\le1$.) Writing $s(G)$ for the number of singleton parts
of $\mathrm{SP}_A(G)$, the precise ("in other words") form is
$\neg\exists c>0\ \forall^\infty n\ s(G_n)\ge cn$, that is,
$\liminf_n s(G_n)/n=0$.

**Appendix results (Section 10.4, pp. 71 to 79).**

- **Thm 85 (p. 72; "Theorem 3.2.1 in" Babai15).** $G\le\mathrm{Sym}_n$ primitive,
  $|G|\ge n^{1+\log n}$, $n$ larger than an absolute constant. Then $G$ has a normal
  subgroup $N$ of index $\le n$ with a system of imprimitivity on which $N$ acts as a
  Johnson group $\mathrm{Alt}_k^{(t)}$, $k\ge\log n$. The source says Babai's statement
  has a typo in the order and corrects it. Checked: Babai15 p. 30 prints
  $|G|\ge2^{1+\log_2n}$ in Thm 3.2.1, while Thm 3.2.3 and Prop 3.2.5, from which it is
  derived, use $n^{1+\log_2n}$. The correction is consistent with Babai's proof. Babai
  writes the domain of $\mathrm{Alt}^{(t)}_k$ as $\binom{\Gamma}{t}$ (calling its elements
  "$t$-tuples"), assumes $1\le t\le k/2$, and has degree $\binom kt$ (Def 3.2.2: $n=\binom kt^s$);
  the source says "$t$-tuples" and counts $k^t$ blocks.
- **Lemma 86 (p. 72).** $H$ a composition factor of $G$, $N\lhd G$: then $H\cong G/N$,
  or $H$ is a composition factor of $N$ or of $G/N$.
- **Lemma 87 (p. 72; "proof idea" credited to Daniel Wiebking).** $H\le G\le\mathrm{Sym}_n$,
  $A$ an $H$-orbit with $\mathrm{Alt}(A)\le H^A$. Then either
  $\mathrm{Alt}(A)\le(H^{([n]\setminus A)})^A$, or the action of each $h\in H$ on
  $[n]\setminus A$ determines its action on $A$.
- **Lemma 88 (p. 73).** $0<c\le1$ constant; $G_n\le\mathrm{Sym}_d$ with $cn\le d\le n$
  ($d$ may depend on $n$); for all large $n$, $G_n$ has a composition factor
  $\cong\mathrm{Alt}_m$ with $m\ge cn$. Then for every large $n$: (i) some
  $H_n\le G_n$ has an orbit $A$, $|A|\ge cn$, with
  $\mathrm{Alt}(A)\le H_n^{([d]\setminus A)}$; or (ii)
  $[\mathrm{Sym}_d:G_n]\ge\frac1n\big(\frac{2d\alpha}{e}\big)^{cn/2}\alpha^\ell$, where
  $\alpha=1/\lfloor c^{-1}\rfloor!$ and $\ell$ is the number of transitive imprimitive
  steps in the recursion of the proof.
- **Lemma 89 (p. 77; "Lemma 2.2 in" BCP82).** A permutation group of degree $n$ with no
  composition factor isomorphic to an alternating group of degree $>C$ has order
  $\le C^{n-1}$ ($C\ge6$).
- **Cor 90 (p. 77).** Same hypothesis as Lemma 74. Then there is $f(n)\in\Theta(n)$ such
  that for all large $n$, $G_n$ has a composition factor $\cong\mathrm{Alt}_m$ with
  $m\ge f(n)$.

**Lemma 80 (statement p. 54).** $0<\epsilon<1$ constant; $g$ a gate of $C_n$, $h$ a
parent; $|\mathrm{Orbit}_{(g)}(h)|,|\mathrm{Orbit}_{(h)}(g)|\in O(n)$. With
$\Delta(s)=\zeta[h](s)-\zeta[g](s)$ for $s\ge\epsilon n$: for all large $n$ and every
$s\ge\epsilon n$, the five bullet points on $|\Delta(s)|\le2$ and the parity cases. The
circuits are those of Thm 68 (p. 48): $|V_{C_n}|$ polynomial in $2^n$; every
$\pi\in\mathrm{Sym}_n$ extends to a circuit automorphism; one $f(n)\in O(n)$ bounds both
orbit-wise degrees for all large $n$.

**Where Thm 75 is used in the proof of Lemma 80** (pp. 55 to 56; TeX lines 2509, 2511,
2514 to 2515). $\mathrm{SP}^*_A(g)$ are the parts of size $\ge\epsilon n$,
$\mathrm{SP}^*_A(h)$ those of size $\ge\epsilon n-1$.

- (u1) Claim, well-definedness of $\gamma$: for $Q\in\mathrm{SP}^*_A(g)$, the restriction
  $\mathrm{SP}_A(h)|_Q$ is not all singletons "because $Q$ has linear size and by
  Theorem 75, $\mathrm{SP}_A(h)$ has at most $o(n)$ many singletons".
- (u2) Statement (b): the same for $\mathrm{SP}_A(g)|_{\gamma(Q)}$, "again by combining
  Theorem 75 and Lemma 79".
- (u3) Surjectivity of $\gamma$: "the number of singleton parts in $\mathrm{SP}_A(g)$ is
  sublinear and hence less than $|P|$ by Theorem 75", for a part $P$ of
  $\mathrm{SP}_A(h)$ of size $\ge\epsilon n-1$ (the source writes "$g(n)-1$", a typo).

Theorem 75 is applied to the groups $\mathrm{Stab}_n(x)$, $x$ a gate. Their index is at
most $|V_{C_n}|\le2^{nk}$ for one $k$ and all large $n$ (H-01 sheet, Section 11, A4).

## 2. The proofs of Lemma 74 and of the appendix results, step by step

Verdicts: **C** confirmed; **C+r** confirmed after the repair stated; **T** taken on
trust (not verified, reason given). The first step that I cannot confirm from the
paper's text together with sources read in this run is **L88-1b**.

| Step | Source | Content | Verdict |
| --- | --- | --- | --- |
| L86 | p. 72 | Composition factors of $G$ are those of $N$ together with those of $G/N$ | C. Jordan–Hölder and the correspondence theorem; standard |
| L87 | pp. 72 to 73 | $N:=(H^{([n]\setminus A)})^A\lhd H^A$; $H^A\in\{\mathrm{Alt}(A),\mathrm{Sym}(A)\}$; normal subgroups of these are $1,\mathrm{Alt}(A),\mathrm{Sym}(A)$; if $N=1$ the outside determines the inside | C+r. The normal-subgroup list needs $\lvert A\rvert\ge5$, not stated in the lemma (for $\lvert A\rvert=4$, $\mathrm{Sym}_4$ has the Klein group). Every use has $\lvert A\rvert\ge cn$, large |
| L88-base | p. 73 | "If $G=\mathrm{Alt}_m$, then we are in case (i)" | C+r. False if read as abstract isomorphism: $\mathrm{Alt}_m$ acting diagonally on two copies of $[m]$ ($d=2m$, $c=\tfrac12$) is simple and $\cong\mathrm{Alt}_m$, but no subgroup has an orbit $A$, $\lvert A\rvert\ge m$, with $\mathrm{Alt}(A)$ fixing the rest pointwise. Repair: read the base case as $G=\mathrm{Alt}([d])$; Cases 1 to 3 never use that $G$ is not simple, so a simple $G$ in another action goes through them (the diagonal example falls in Case 1b and gets (ii)). Induction on $(d,\lvert G\rvert)$ lexicographically: Case 1 lowers $d$, Case 2 keeps $d$ and passes to a proper subgroup |
| L88-1 orbit | p. 73 | An intransitive $G$ with factor $\mathrm{Alt}_m$, $m\ge cn$, has an orbit $\Omega$, $\lvert\Omega\rvert\ge cn$ | C. Composition factors live in the restrictions to orbits; a factor of a subgroup of $\mathrm{Sym}_r$ has order $\le r!<m!/2$ when $r<m$ |
| L88-1a (i) | p. 74 | Factor in $N=G^{(\Omega)}$; induction on $N^\Delta$; (i) lifts since $N$ fixes $\Omega$ | C. $d'=\lvert\Delta\rvert\ge cn$ holds because $N$ needs an orbit of size $\ge cn$ |
| L88-1a (ii) | p. 74 | $[\mathrm{Sym}_d:G]\ge\binom d{d'}[\mathrm{Sym}(\Delta):N]$; then a chain with "$\approx$" | C+r. The "$\approx$" chain was not checked as a chain of inequalities. What is needed is $\binom d{d'}\ge(d/d')^{cn/2}$. It holds: $\binom d{d'}\ge(d/d')^{d'}$ and $d'\ge cn$. [computed, B1] |
| **L88-1b** | p. 75 | $G/N\cong\mathrm{Alt}_m$: "Then $G$ acts on $\Omega$ as $\mathrm{Alt}_m$, for $m=\lvert\Omega\rvert$" | **T.** Not justified in the text. $G^\Omega\cong\mathrm{Alt}_m$ is transitive of degree $\lvert\Omega\rvert\le n\le m/c$. It equals $\mathrm{Alt}(\Omega)$ iff $\lvert\Omega\rvert=m$. That needs: for $m$ large, $\mathrm{Alt}_m$ has no subgroup of index strictly between $m$ and $\binom m2$ (point stabilisers only). This follows from DM96 Thm 5.2B as quoted in H-02 (index $<\binom m2$ gives $\mathrm{Alt}_{(T)}\le K$ with $\lvert T\rvert\le1$). DM96 not read. Small exceptions exist ($\mathrm{Alt}_6$ on 10 points), harmless since $m\ge cn$. Without this fact the case is open: if $G^{(\Delta)}$ acts on $\Omega$ as a non-natural $\mathrm{Alt}_m$, neither (i) nor the stated bound (ii) follows from the counting in the text |
| L88-1b (ii) | p. 75 | If not (i), Lemma 87 gives $\lvert G\rvert\le d'!$ and $[\mathrm{Sym}_d:G]\ge d!/d'!\ge(2d\alpha/e)^{cn/2}$ | C+r. With $w=d-d'\ge cn$: $d!/d'!\ge w!\ge(w/e)^w\ge(cn/e)^{cn}\ge(2d\alpha/e)^{cn/2}$ once $c^2n\ge2e\alpha$. The source's Stirling line is not needed |
| L88-1c (i) | p. 75 | Factor in $G^\Omega$; induction; lift $H$ to $H'\le G$; if not (i), Lemma 87 and a claim that $G^{([d]\setminus A)}$ acts trivially on $A$ | C+r. The claim's proof ("we can always assume $H$ contains $(G^{([d]\setminus A)})^\Omega$") is right in substance. Clean form: $K=G^{([d]\setminus A)}$ is normalised by $H'$ (which preserves $A$), so $H''=H'K\le G$ has $A$ as an orbit and $\mathrm{Alt}(A)\le H''^A$. Lemma 87 for $H''$: either (i) for $G$, or $H''^{([d]\setminus A)}=1$, hence $K=1$ and $\lvert G\rvert\le(d-\lvert A\rvert)!$, which gives (ii) as in 1b(ii) |
| L88-1c (ii) | pp. 75 to 76 | $\lvert N\rvert\le d'!$; chain with ($\star$) and a case split $d'\ge cn$ or $d'<cn$ | C+r. Needed: $\binom d{\lvert\Omega\rvert}\ge(d/\lvert\Omega\rvert)^{cn/2}$, true since $\lvert\Omega\rvert\ge cn$ (B1). The case split is not needed |
| L88-2 (factor $\cong G/N$ or in $G/N$) | p. 76 | Blocks of size $t\le\lfloor c^{-1}\rfloor$, at most $d/2$ blocks, $\lvert G\rvert\le(t!)^b b!$, index $\ge(2d\alpha/e)^{d/2}$ | C. Number of blocks $b\ge m$ because $m!/2\le b!$. Inequality: $d!/\lfloor d/2\rfloor!\ge(2d/e)^{d/2}$ [computed, B2] and $(t!)^b\le\alpha^{-d/2}$ |
| L88-2 (factor in $N$) | pp. 76 to 77 | Induction on $N$ (same degree); (i) lifts; (ii) loses a factor $[G:N]\le\lfloor c^{-1}\rfloor!$ | C. "The blocks are the orbits of $N$" is loose: $N$-orbits lie inside blocks. One $N$-orbit of size $\ge cn$ forces block size $\ge cn$, so $b\le\lfloor c^{-1}\rfloor$ |
| L88-3 | p. 77 | Primitive: $\lvert G\rvert\ge(cn)!/2\ge d^{1+\log d}$; Thm 85 gives $N$, index $\le d$; factor not in the block kernel (blocks $<cn$), so in the Johnson action; block size $\ge2$ gives (ii) as in Case 2; singleton blocks force $t=1$, $N=\mathrm{Alt}([d])$, (i) | C, given Thm 85 (T: Cameron and Maróti not read). The block count is $\binom kt\ge k\ge\log d$, not $k^t$; only "$\ge\log d$ blocks" is used, so the slip is harmless. For $t\ge2$ and singleton blocks, $d\ge\binom k2$ gives $k<cn$ for large $n$ |
| L89 | p. 77 | BCP82 Lemma 2.2 | **T.** Not read; no open copy found in this run (not searched beyond H-02's record) |
| C90 | pp. 77 to 78 | Proof by contradiction: "Suppose $f(n)\in o(n)$" | C+r. Same quantifier slip as in Thm 75: the negation of $f\in\Theta(n)$ is "$f(n)<cn$ infinitely often for every $c$", not $f\in o(n)$. Repair, pointwise in $n$: let $a$ be the largest $m\ge5$ with an $\mathrm{Alt}_m$ factor ($a=0$ if none), $C=\max(6,a)$. Lemma 89: $\lvert G\rvert\le C^{n-1}$. With index $\le2^{nk}$: $(n/e)^n\le n!\le2^{nk}C^{n-1}<(2^kC)^n$, so $C>n/(e2^k)$. For $n>6e2^k$ this forces $C=a$. So **every** $G\le\mathrm{Sym}_n$ of index $\le2^{nk}$, $n>6e2^k$, has an alternating factor of degree $>n/(e2^k)$ [proved here, given Lemma 89] |
| L74 proof | p. 78 | Cor 90 gives $c$; Lemma 88 with $d=n$; $\ell\le\log n$; case (ii) exceeds $2^{kn}$ | C+r. The displayed step $\frac1n(\frac{2n\alpha}e)^{cn/2}\alpha^{\log n}\ge(\frac{2n\alpha^2}e)^{cn/2}$ fails when $\alpha=1$, i.e. $c>\tfrac12$ [computed, B3]; with $c=1/(e2^k)<\tfrac12$ it holds for large $n$, and in any case the (ii) bound itself exceeds $2^{nk}$ for large $n$ [computed, B4, $k=1,2$]. The bound $\ell\le\log n$ is right; in fact $\ell\le\log_2(1/c)$, since after a transitive imprimitive step all later orbits lie in blocks of at most half the degree and Case 2c needs degree $\ge2cn$ |
| uniformity | pp. 73 to 78 | — | C. Every "large enough $n$" in Lemma 88 and in the proof of Lemma 74 depends only on $c$ and $k$ (and Babai's absolute constant), not on the group. The recursion keeps $n$ fixed. So the proof gives Lemma 74 in the uniform form (L74-U) of Section 4 directly, with $c=1/(e2^k)$ |

**From the literature on permutation groups, as the paper cites it:** Babai, "Graph
isomorphism in quasipolynomial time", 2015, Theorem 3.2.1 (Thm 85; statement read,
rests on Cameron and on Maróti, not read); Babai, Cameron, Pálfy, "On the orders of
primitive groups with restricted nonabelian composition factors", Lemma 2.2 (Lemma 89;
not read); Dixon and Mortimer, *Permutation Groups* (definitions; Thm 5.2B named only as
a comparison on p. 51; not read); Rose 2009 for Jordan–Hölder (not opened; standard).
Not cited by the paper but needed at L88-1b: subgroups of index $<\binom m2$ in
$\mathrm{Alt}_m$ (DM96 Thm 5.2A/5.2B as quoted in H-02; not read).

**The proof of Theorem 75 in the source (pp. 78 to 79), read in full.** Steps:
(a) assume $s(G_n)\ge cn$ for all large $n$ and, first, $s(G_n)\le dn$ with $d<1$;
(b) $H_n=(G_n^{([n]\setminus\Delta)})^\Delta$; "if there were a $k$ with
$[\mathrm{Sym}(\Delta):H_n]\le2^{nk}$ for all large $n$", Lemma 74 gives an
$\mathrm{Alt}(A)$ inside $\Delta$ that merges in $\mathrm{SP}_A(G_n)$; "therefore
$[\mathrm{Sym}(\Delta_n):H_n]>2^{nk}$ for every $k$"; (c) $|G_n|\le|H_n|(n-|\Delta_n|)!$
because $\Delta_n$ is $G_n$-invariant (Lemma 73); (d) a Stirling estimate; (e) the case
$s(G_n)>dn$ for all $d<1$ is excluded by Lemma 74 applied to $G_n$.
Defects: in (b) the negation of "$\exists k\,\forall^\infty n$" is
"$\forall k\,\exists^\infty n$", so the inequality holds only infinitely often for each
$k$; and Lemma 74 is applied to $(H_n)$, a family of degree $|\Delta_n|$ indexed by $n$,
not a family with $H_m\le\mathrm{Sym}_m$. Step (d) is wrong as an estimate (H-01, A5),
and not needed. The argument is valid for the stated form once these are repaired, but
it never gives more than the stated form, because it starts from "for all large $n$".

## 3. The mismatch, exactly [proved here]

Let $\mathcal G_k(n)=\{G\le\mathrm{Sym}_n:[\mathrm{Sym}_n:G]\le2^{nk}\}$ and
$s(G)$ the number of singleton parts of $\mathrm{SP}_A(G)$.

- **(W) stated.** For every $k$ and every family with $G_n\in\mathcal G_k(n)$ for all
  large $n$: $\liminf_n s(G_n)/n=0$.
- **(S) sequential.** For every such family: $\lim_n s(G_n)/n=0$.
- **(U) uniform.** For every $k$ and $\epsilon>0$ there is $n_1$ such that
  $s(G)<\epsilon n$ for all $n\ge n_1$ and all $G\in\mathcal G_k(n)$.

Relations. (U)$\Leftrightarrow$(S): (U)$\Rightarrow$(S) is immediate. If (U) fails for
$k,\epsilon$, there are infinitely many $n$ with some $G_n\in\mathcal G_k(n)$,
$s(G_n)\ge\epsilon n$; put $G_n=\mathrm{Sym}_n$ at the other $n$; this family violates
(S). (S)$\Rightarrow$(W) is immediate. The audit's suggestion, padding a subsequence and
applying (W), does not give (S): in the padded family $s(\mathrm{Sym}_n)=0$ for $n\ge2$
($\mathrm{SP}_A(\mathrm{Sym}_n)=\{[n]\}$), so $\liminf s/n=0$ and (W) is not
contradicted. I found no other way to derive (S) from the text of (W) alone; to build a
counterexample family to (W) one would need groups with many singletons at *all* large
$n$, which is what (U) denies. So the statement of Theorem 75 is too weak for its use,
and the repair has to go through Lemma 74.

**What Lemma 80 uses.** In (u1) to (u3) the groups are $\mathrm{Stab}_n(x)$ for all gates
$x$ of $C_n$, at every large $n$, all in $\mathcal G_k(n)$ for one $k$ (A4). The proof
needs $s(\mathrm{Stab}_n(x))<\epsilon n-1$ for all gates at all large $n$. That is (U)
with $\epsilon/2$ in place of $\epsilon$ (for $n\ge2/\epsilon$). Under (W) alone, (u1)
could fail at infinitely many $n$, and Lemma 80's "for all large enough $n$" would not
follow.

## 4. Does the needed form follow? Yes [proved here, given Lemma 74, Def 70, Lemma 71]

**(L74-U), uniform Lemma 74.** For every $k$ there are $c_k>0$ and $m_k$ such that
every $G\in\mathcal G_k(m)$ with $m\ge m_k$ contains $\mathrm{Alt}(A)$, acting on $A$
and fixing $[m]\setminus A$ pointwise, for some $A\subseteq[m]$ with $|A|\ge c_km$.

*Proof from Lemma 74 as stated (padding at the right level).* The conclusion of Lemma 74
gives $\mathrm{Alt}(A)\le H_n^{([n]\setminus A)}\le G_n$. Suppose (L74-U) fails for
some $k$. Then for each $j\ge1$ and each bound $M$ there are $m\ge M$ and
$G\in\mathcal G_k(m)$ containing no $\mathrm{Alt}(A)$ with $|A|\ge m/j$. Choose
$m_1<m_2<\dots$ and such groups $G_{m_j}$ for $j=1,2,\dots$. Put $F_m=G_{m_j}$ if
$m=m_j$ and $F_m=\mathrm{Sym}_m$ otherwise. Then $F_m\in\mathcal G_k(m)$ for every $m$,
so Lemma 74 gives $c>0$ and $M$ such that every $F_m$, $m\ge M$, contains some
$\mathrm{Alt}(A)$ with $|A|\ge cm$. Take $j$ with $1/j\le c$ and $m_j\ge M$: then
$G_{m_j}$ contains $\mathrm{Alt}(A)$ with $|A|\ge m_j/j$, a contradiction. $\square$

(The appendix proof also gives (L74-U) directly, with $c_k=1/(e2^k)$; see the last row
of the table in Section 2.)

**Theorem U.** For every $k\in\mathbb N$ and $\epsilon>0$ there is $n_1$ such that for
all $n\ge n_1$ and every $G\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:G]\le2^{nk}$, fewer
than $\epsilon n$ points of $[n]$ lie in singleton parts of $\mathrm{SP}_A(G)$.

*Proof.* Let $k'=\lceil k/\epsilon\rceil$ and take $c'=c_{k'}$, $m'=m_{k'}$ from
(L74-U). Let $n_1\ge\max(m'/\epsilon,\ 5/(c'\epsilon))$. Let $n\ge n_1$, $G$ as stated,
$\Delta$ the set of points in singleton parts of $\mathrm{SP}_A(G)$, and suppose
$|\Delta|\ge\epsilon n$. Put $B=[n]\setminus\Delta$, $K=G^{(B)}$, and let $H\le
\mathrm{Sym}(\Delta)$ be $K$ restricted to $\Delta$. Restriction is injective on $K$, so
$|H|=|K|$.

S1. $[\mathrm{Sym}(\Delta):H]\le[\mathrm{Sym}_n:G]$. Let $G$ act on the injective maps
$B\to[n]$ by composition. The stabiliser of the inclusion is $K$, and there are
$n!/|\Delta|!$ such maps. So $|G|\le|K|\cdot n!/|\Delta|!$, which rearranges to the
claim. (No invariance of $\Delta$ is used. If $\Delta$ is $G$-invariant, as Lemma 73
gives, the sharper $\binom n{|\Delta|}[\mathrm{Sym}(\Delta):H]\le[\mathrm{Sym}_n:G]$
holds.) [computed, A1, A2, small cases]

S2. Hence $[\mathrm{Sym}(\Delta):H]\le2^{nk}\le2^{|\Delta|k/\epsilon}\le2^{|\Delta|k'}$.
Identify $\Delta$ with $[|\Delta|]$ by any bijection; index and containment of
alternating groups are invariant under relabelling. Since $|\Delta|\ge\epsilon n\ge m'$,
(L74-U) gives $A\subseteq\Delta$ with $|A|\ge c'|\Delta|\ge c'\epsilon n\ge5$ and
$\mathrm{Alt}(A)\le H$, acting on $A$ and fixing $\Delta\setminus A$.

S3. Lift. Each element of this $\mathrm{Alt}(A)$ is the restriction of an element of
$K$, which fixes $B$ pointwise. So the permutation of $[n]$ that is even on $A$ and
fixes $[n]\setminus A$ lies in $K\le G$: $\mathrm{Alt}(A)\le G$. [computed, A3, small
cases]

S4. Then $\{A\}\cup\{\{x\}:x\notin A\}$ is an alternating supporting partition of $G$
(Def 70; $|A|\ge5$). By Lemma 71 the finest common coarsening of it and
$\mathrm{SP}_A(G)$ is again one; it is at least as coarse as $\mathrm{SP}_A(G)$, so it
equals $\mathrm{SP}_A(G)$, and $A$ lies inside one part of $\mathrm{SP}_A(G)$ of size
$\ge5$. So no point of $A$ is in a singleton part, against $\emptyset\ne A\subseteq
\Delta$. Hence $|\Delta|<\epsilon n$. $\square$

Theorem U is (U). By Section 3 it is exactly what (u1) to (u3) need, with $\epsilon/2$.

**What this proof rests on.** Lemma 74 as stated [sourced; its proof: Section 2, with
L88-1b, Lemma 89 and Thm 85 taken on trust]; Def 70 and Lemma 71 [sourced; Lemma 71's
proof read in this run, case analysis not re-derived]; counting (S1) and lifting (S3)
[proved here]. Lemma 73 is not used. No Stirling estimate is used.

**Computation.** `checks/H-05_index_inequalities.py`, log
`checks/H-05_index_inequalities.log` [computed]. Part A: 240 sampled groups
$G\le\mathrm{Sym}_n$, $4\le n\le7$ (random generators, block products, diagonal
$\mathrm{Sym}_m$ on two copies, cyclic and dihedral, twisted alternating groups); for
each, $\mathrm{SP}_A(G)$ by brute force, then S1, the sharper invariant form, and S3
(the restricted group has only singleton parts on $\Delta$): 0 failures, 191 groups with
$|\Delta|\ge2$. This checks the finite steps only; it says nothing asymptotic. Part B:
the inequalities B1 to B4 used in Section 2.

## 5. Consequences

**If Theorem U stands (this note).**
- Lemma 80: the three uses of Thm 75 are covered, at every large $n$ and uniformly over
  gates. The mismatch recorded in H-01 (sheet Section 11, A3; audit Evidence 7, point 3)
  is closed, conditionally on Lemma 74. Lemma 80 still depends on Lemma 79 (only a proof
  sketch in the source), on its own $O(n)$ and $\Omega(n^2)$ quantifiers being uniform
  (not examined here), and on the steps of its proof that the H-01 audit did not re-read.
- Thm 68, Cor 69, Thm 2: no longer blocked by Thm 75. They rest on Lemma 74 (with the
  three inputs taken on trust), Lemma 79, and Lemmas 80 to 84 and Thm 78 (statements
  audited in H-01; proofs not re-read step by step).
- Thm 1, Thm 31, Thm 67 do not use Thm 75; unaffected.
- A correct statement to record in place of Thm 75 is Theorem U, or its sequential
  form (S).

**If Lemma 74 failed** (not expected; it would need one of the three trusted inputs to
fail, or an error not found here): Theorem U, and also the stated Thm 75, would lose
their proofs; Lemma 80, Thm 68, Cor 69 and Thm 2 would be unproved. Lemma 74 is the
single group-theoretic dependency of the hypercube lower bound.

**If only the stated Thm 75 were available:** Lemma 80 would hold only at those $n$
where every gate has few singletons, and Thm 68 would be proved only along a sequence of
$n$ that might be sparse. Theorem U removes this case.

## 6. Is it known or already repaired?

- **The thesis (PagoDiss, identity established in Section 0).** Thm 4.3.1 (text p. 72)
  is word for word the stated form, including "$0<c\le n$". Lemma 4.3.8 is Lemma 74,
  Lemma 4.3.6 is Lemma 89, Cor 4.3.7 is Cor 90. The proof of Thm 4.3.1 has the same
  steps as the arXiv proof (extracted text, lines checked at "$[\mathrm{Sym}:G_n]>2^{nk}$,
  for every $k$" and the final case). Chapter 9 uses Thm 4.3.1 exactly as Lemma 80 does
  ("by Theorem 4.3.1, $\mathrm{SP}_A(h)$ has at most $o(n)$ many singletons"; and before
  Lemma 9.2.4: "the supporting partitions $\mathrm{SP}_A(g_n)$, for every gate $g_n$ in
  $C_n$, have at most $o(n)$ many singleton parts"). So the thesis carries the same
  mismatch; it does not repair it. Section 9.3 says Thm 4.3.1 might be improved and that
  Lemma 4.3.8 "says that every alternating supporting partition has a part of linear
  size". The thesis also says (after Thm 4.3.1) that Chapter 7 does not use the theorem.
- **Later versions.** arXiv 2302.05426 has only v1 (H-01 audit, resolved there; not
  re-resolved here). The MFCS version does not state Thm 75. Dawar, Dwivedi, Pago,
  Seppelt 2026 (arXiv 2611.23541, shared folder) and Pago's 2025 ESSLLI slides: no
  occurrence of alternating supporting partitions or singleton parts (text search).
- **Web searches (7 Dec 2026).** (1) "alternating supporting partition" singleton parts
  permutation group index: only Pago23, Pago21 (arXiv 2401.07147) and Anderson–Dawar
  (arXiv 1401.1125). (2) Pago "symmetric XOR-circuits" hypercubes erratum OR corrigendum
  OR "new version": no erratum or new version found. (3) subgroup of symmetric group
  index at most $2^{kn}$ contains alternating group on linear number of points: no
  source with this statement; the nearest hit is a lemma for index $\le c\cdot2^k$ in
  arXiv 1008.2911 (search summary only, not opened).
- No source found after a search under: "alternating supporting partition" with
  singleton parts; Pago XOR-circuits erratum, corrigendum, new version; small index
  $2^{kn}$ subgroups of the symmetric group containing a linear alternating group. The
  owner decides on any further step.

## 7. Not verified, and points for the auditor

1. Lemma 89 (BCP82 Lemma 2.2): not read. Needed for Cor 90 and hence Lemma 74.
2. Thm 85: Babai's statement read; Cameron's and Maróti's theorem (Babai's Thm 3.2.3)
   not read; Babai's short derivation of Thm 3.2.1 (Props 3.2.4, 3.2.5) read, the
   identification of the normal subgroup $N$ is not spelled out there.
3. L88-1b: the unstated fact that a transitive $\mathrm{Alt}_m$ of degree $<\binom m2$
   acts naturally (for $m$ large). From DM96 as quoted in H-02; not read.
4. The "$\approx$" chains in Lemma 88 were not checked as inequalities; I replaced each
   by the inequality the step needs and checked those (B1, B2, and the bounds in the
   table).
5. Lemma 71's proof: read, not re-derived. The script computes $\mathrm{SP}_A$ as the
   join of one-part alternating supporting partitions, which presumes Lemma 71.
6. The thesis was read in extracted text at the places named, not in full.
7. Lemma 80's other uniformity questions (its $O(n)$ hypothesis, Lemma 79's
   $\Omega(n^2)$ applied to $Q$ with $|Q|\in\Theta(n)$) were not examined.
