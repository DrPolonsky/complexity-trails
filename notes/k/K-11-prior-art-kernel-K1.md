# K-11. Prior art for kernel K1 (seeds N24 to N30)

Scout run 1 of 13 Dec 2026; revised in scout run 2 (13 Dec 2026) after the first audit
(`ledger/2026-12-13-K-11-auditor-1.md`), with the changes listed per defect in
`ledger/2026-12-13-K-11-scout-2.md`. Status claimed: see the hand-ins
`ledger/2026-12-13-K-11-scout-1.md` and `ledger/2026-12-13-K-11-scout-2.md`. Everything marked "scout's remark" or "scout's
reading" is mine and is unaudited. No proofs. The seeds N24 to N34 of `e2/STATE.md` are
claims of an analysis session; nothing below treats them as sources. `WP-K1.md` is cited
nowhere as a source.

**Notation.** $T_2^n$ is threshold 2 on $n$ bits. $L$ is De Morgan formula size (leaves;
$\wedge,\vee$ gates of fan-in 2, leaves labelled by literals); $L_m$ the same with no
negations. $D$, $D_m$ the corresponding depths. Where a source uses another convention,
the row says so. $f\diamond g$ has the outer function first. "Read on the page image"
means that I read the formula on a rendered image of the page, not only in the text
layer.

## 0. Identification and versions

Registries queried on 13 Dec 2026: Crossref (`api.crossref.org/works/<doi>` and its
bibliographic search) and the arXiv abstract pages. Title, first author and year compared
with the citation in each case.

| Source | Identifier | Registry record | Versions found | Version read; depth |
| --- | --- | --- | --- | --- |
| Wegener 1987, *The Complexity of Boolean Functions* (Wiley–Teubner) | no DOI; the ECCC online edition held in `sources/pdf/` | not queried (book) | one edition known to me | ECCC online copy; Ch. 8, pp. 235 to 239 (§8.1 and the first page of §8.2) and pp. 258 to 260 (§8.8, to Theorem 8.1) read on page images (run 1) |
| Newman, Ragde, Wigderson 1990, "Perfect hashing, graph entropy, and circuit complexity" | doi:10.1109/SCT.1990.113958 | Crossref: same title, Newman, Ragde, Wigderson, Proc. Fifth Annual Structure in Complexity Theory Conf., pp. 91 to 99; year empty in the record. Matches | proceedings version only ("preliminary version" on its title page). A journal version: none found; searched once, by the Crossref bibliographic query of run 1 (its top hits were this record and two other papers) | author copy, IAS: `https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NRW90/nrw90.pdf`, a scan without text layer, file ModDate 2002-08-14. Read on page images: pp. 91 to 96; the two items of p. 92 at 300 dpi (run 2). Pp. 97 to 99 (with the reference list) not read |
| Jukna 2012, *Boolean Function Complexity* (Springer), Chapter 1 | the book has a DOI that I did not resolve; chapter 1 is open on the author's page | not queried | book; the author's page holds chapter 1 only (the audit reports Sect. 6.12 not open) | `https://web.vu.lt/mif/s.jukna/boolean/chapter1.pdf` (52 pp., saved, run 2). Read on page images: pp. 6, 13, 20, 50, 52, 53, and in run 3 pp. 19 and 51; p. 5 (last lines) and p. 31 (definition of $L$) in the text layer. Rest of the chapter not read |
| Radhakrishnan 1997, "Better lower bounds for monotone threshold formulas", J. Comput. System Sci. 54 | doi:10.1006/jcss.1997.1287 | Crossref (bibliographic search, run 2): same title, Radhakrishnan, JCSS 54, 221 to 226, Apr 1997. Matches. A conference paper "Better bounds for threshold formulas", FOCS 1991, doi:10.1109/SFCS.1991.185384, is listed by the same search | journal; FOCS 1991 (not opened) | the author-page PDF (`https://www.tcs.tifr.res.in/~jaikumar/Publications/RadhakrishnanJCSS97.pdf`, now HTTP 404) through its Wayback Machine snapshot of 19 Aug 2024 (6 pp., saved). Pp. 1 to 2 read on page images. Whether it is the journal text: not determined |
| Beimel, Ben Daniel, Kushilevitz, Weinreb, "Choosing, Agreeing, and Eliminating in Communication Complexity" (credited by Chukhin and others for Theorem 1.5) | doi:10.1007/978-3-642-14165-2_39 (ICALP 2010); doi:10.1007/s00037-013-0075-7 (journal) | Crossref (run 3): ICALP 2010, LNCS, pp. 451 to 462; comput. complexity 23, pp. 1 to 42, online 29 Oct 2013. Match | ICALP 2010; ICALP author copy; journal author copy dated 25 Aug 2011; journal 2014 (OpenAlex: closed); a CiteSeerX submitted version (not opened) | run 3: the ICALP author copy from Beimel's page (p. 6 on the page image; pp. 4 to 5 in the text layer) and the journal author copy (Theorem 4.3, Definition 4.4, Propositions 4.5, 4.6 in the text layer); both saved. Publisher versions not opened |
| Gál, Tal, Trejo Nuñez 2019, ITCS, LIPIcs | as in `sources/pdf/` (held before this run) | not queried in this run | | §4.1 in the text layer only (run 2) |
| Krichevskii 1964, Soviet Physics Doklady 8, 770 to 772 (as cited by Wegener and by Churchill, Nagle) | no identifier found | Crossref bibliographic search: no record | | **not opened**: no open copy found |
| Hansel 1964, C. R. Acad. Sci. Paris 258, 6037 to 6040 (as cited by Wegener) | no identifier found | Crossref bibliographic search: no record | an open scan of the Comptes rendus may exist on Gallica; one search found none | **not opened** |
| Bollobás, Scott 2007, "On separating systems", European J. Combin. 28 | doi:10.1016/j.ejc.2006.04.003 | Crossref: same title, Bollobás, Scott, Eur. J. Combin. 28, 1068 to 1071, May 2007. Matches. Crossref records the Elsevier open-access user licence on the version of record from 2013-07-17 | journal only | **not opened** (run 2 tried): ScienceDirect answered the scripted request for the PDF with HTTP 403 (a bot check, not a paywall); the Wayback snapshot of the landing page (27 Apr 2024) holds the abstract only; the Memphis repository record (`digitalcommons.memphis.edu/facpubs/5309`) has no full text. Run 3: the Wayback availability API finds no archived copy of the article's PDF URLs (`.../pdf`, `.../pdfft`); copy read: none. Version read: none; the theorem only as cited by Churchill, Nagle. Abstract read (archived landing page): "We sharpen a result of Hansel on separating set systems." |
| Churchill, Nagle 2020, "Bipartite Hansel results for hypergraphs" | doi:10.1016/j.ejc.2020.103136 | Crossref: same title, Churchill, Nagle, Eur. J. Combin. 89, article 103136, Oct 2020. Matches. Crossref records the Elsevier open-access user licence on the version of record from 2024-10-01 | accepted manuscript on NSF PAR (`https://par.nsf.gov/servlets/purl/10204791`, file date 2020-12-07); journal version | sourced (version read: NSF PAR accepted manuscript); §1 (pp. 1 to 2) in the text layer; rest not read. Journal version not opened: ScienceDirect HTTP 403 to the scripted request; no Wayback snapshot of the article page. Run 3: the Wayback availability API finds no archived copy of the article's PDF URLs (`.../pdf`, `.../pdfft`); copy read: the NSF PAR manuscript (live). |
| Khrapchenko 1971, "Method of determining lower bounds for the complexity of P-schemes", Math. Notes 10 | doi:10.1007/BF01747074 | Crossref: same title, Khrapchenko, Math. Notes Acad. Sci. USSR 10(1), 474 to 479, Jul 1971. Matches | | **not opened**: paywalled; no open copy found |
| Karchmer, Raz, Wigderson 1995, comput. complexity 5 | doi:10.1007/BF01206317 | Crossref: same title, Karchmer, Raz, Wigderson, Computational Complexity 5(3-4), 191 to 204, Sep 1995. Matches | as in sheets K-02 and K-10 | owner's copy of the printed journal text, p. 196 read on the page image; the rest as in K-02 and K-10 |
| Laplante, Lee, Szegedy 2006, comput. complexity 15 | doi:10.1007/s00037-006-0212-7; arXiv quant-ph/0501057 | Crossref: "The quantum adversary method and classical formula size lower bounds", Laplante, Lee, Szegedy, Computational Complexity 15(2), 163 to 196, Jun 2006. Crossref records CC BY-NC 2.0 on the version of record. arXiv: same title and authors, v1 12 Jan 2005, v2 7 Jul 2005; comment "Appears in Conference on Computational Complexity 2005". Match | arXiv v1, v2; CCC 2005 (not opened); journal 2006 | run 1: arXiv v2, pp. 3, 6, 9, 12. **Run 2: the journal version**, from the Wayback snapshot (29 Nov 2025) of the open Springer PDF `https://link.springer.com/content/pdf/10.1007/s00037-006-0212-7.pdf` (the live URL answered a scripted request with a "Client Challenge" page, a bot check; 34 pp., saved). Read on page images: pp. 174, 178, 180, 189, 190; the definition of formula size (p. 167) in the text layer. Statements below are from the journal, with the arXiv v2 numbers in brackets |
| Ueno 2009 / 2012 | arXiv 0902.2146; doi:10.1016/j.tcs.2012.02.005 | arXiv: "A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints", Kenya Ueno, v1 12 Feb 2009, only v1 listed; the PDF carries STACS 2009 page numbers (pp. 685 to 696). Crossref: same title, Ueno, Theoret. Comput. Sci. 434, 87 to 97, May 2012; Crossref records the Elsevier open-access user licence on the version of record from 2016-05-25. Match | arXiv v1 (= STACS 2009 text); journal 2012 | sourced (version read: arXiv v1). Read on page images: pp. 687 (intro), 694 (Theorem 6.2). Theorem 6.1 (p. 692 to 693) in the text layer only. Journal version not opened (run 2 tried): ScienceDirect answered the scripted PDF request with HTTP 403 (bot check); the Elsevier API answered "rate limit exceeded"; the Wayback snapshot of the article page (15 Apr 2024) holds the abstract only. Run 3: the Wayback availability API finds no archived copy of the article's PDF URLs (`.../pdf`, `.../pdfft`); copy read: arXiv v1 (live arXiv). The journal abstract (read there) says the same as the arXiv abstract on the points used here: monotone bounds for the balanced recursion, "improved from the quantum adversary bound of Laplante, Lee and Szegedy" |
| Chukhin, Kulikov, Mihajlin, Smal 2026 | arXiv 2611.36230 | arXiv: "Solving One of Many Instances Is Almost as Hard as Solving One", Nikolai Chukhin, Alexander S. Kulikov, Ivan Mihajlin, Alexander V. Smal; submitted 26 Nov 2026; only v1 listed. Matches the dispatch | v1 only | v1 (28 pp., saved). **Read in full (run 2)**: every section of v1 (abstract, §1 to §7, the methodology statement on p. 24, the references pp. 25 to 27; the paper has no appendix). On page images: printed pp. 2 to 5 (§1), 11 to 13 (§5 from Corollary 1.3 to Corollary 1.4, with the proof of Theorem 1.2), 19 to 20 (Lemma 6.5 to Lemma 6.9); the statement line of Lemma 6.5 at 220 dpi. In the text layer only: pp. 1, 6 to 10, 14 to 18, 21 to 27 |
| Newman 1991, Inform. Process. Lett. 39 | doi:10.1016/0020-0190(91)90157-D | Crossref: "Private vs. common random bits in communication complexity", Newman, IPL 39(2), 67 to 71, Jul 1991. Matches | | see §4 |
| Feder, Kushilevitz, Naor, Nisan 1995, SIAM J. Comput. 24 | doi:10.1137/S0097539792235864 | Crossref: "Amortized Communication Complexity", Feder, Kushilevitz, Naor, Nisan, SICOMP 24(4), 736 to 750, Aug 1995. Matches | FOCS 1991 ("An early version of this paper appeared in Proc. of 32nd IEEE Conference on the Foundations of Computer Science, October 1991, pp. 239-248", p. 1 of the copy held; not opened); author copy dated 7 Sep 1995; journal (not opened) | author copy from Naor's page; p. 1 and §3 (pp. 4 to 6) as in §4; p. 14 (Newman's theorem as cited) in the text layer (run 2); the statements of §4 to §7 (Theorems 2 to 10, Corollaries 5 and 8, Claims 4 and 5, Lemma 2, the open problems) skimmed in the text layer (run 2); their proofs not read |
| Karchmer, Kushilevitz, Nisan 1995, SIAM J. Discrete Math. 8 | doi:10.1137/S0895480192238482 | Crossref: "Fractional Covers and Communication Complexity", Karchmer, Kushilevitz, Nisan, SIDMA 8(1), 76 to 92, Feb 1995. Matches | | see §4 |

A guessed identifier for Bollobás, Scott (doi:10.1016/j.ejc.2006.01.007) resolved to
another paper (Oxley, Semple, Whittle) and was discarded; the identifier above came from
the bibliographic search.

## 1. The one-level bound for threshold 2 (N24 claim 2, N25 (a))

### 1.1 Wegener 1987, Ch. 8, §8.1 (pp. 235 to 238; page images)

- Convention (p. 235). $L^*(f)$ is the least number of gates of a formula; Wegener
  defines $L(f)=L^*(f)+1$, the number of leaves. $L_m$ is the monotone version.
- **Theorem 1.1** (p. 235). $L_m(T_2^n)=O(n\log n)$. If $n=2^k$, then
  $L_m(T_2^n)\le n\log n$. Proof by the recursion (1.1) to (1.2) (p. 236); for $n$ not a
  power of two the proof adds 0-inputs.
- Attribution (p. 236), the source's words: "This simple approach is optimal if
  $n=2^k$. We prove this claim for the monotone basis (Hansel (64)). For the complete
  basis $\{\wedge,\vee,\neg\}$ we refer to Krichevskii (64)."
- **Definition 1.1** (p. 236). A monotone formula is *single-level* if no directed path
  combines $\wedge$-gates.
- **Lemma 1.1** (p. 236). There is an optimal monotone formula for $T_2^n$ that is
  single-level.
- **Theorem 1.2** (p. 237). $L_m(T_2^n)\ge n\log n$. Hypotheses: none beyond $n$; the
  statement has no restriction to powers of two. Model: monotone formulas over
  $\{\wedge,\vee\}$, size in leaves. Proof on pp. 237 to 238 (AM–GM over a partition of
  $\{1,2\}^p$).
- **Corollary 1.1** (p. 238). $L_m(T_k^n)=\Omega(n\log n)$ if $1<k<n$.
- Wegener states no bound with negations for $T_2^n$ in §8.1; he refers to Krichevskii.

### 1.2 Newman, Ragde, Wigderson 1990 (pp. 92, 94 to 96; page images of a scan)

- Formula model (§3, p. 94). Leaves labelled by variables or their negations, inner nodes
  AND, OR. Size is the number of leaves. $L(f)$ the least size; $L_M(f)$ the least size
  of a monotone formula, for monotone $f$.
- Intro (p. 92), the source's words: "The $n\log n$ lower bound of Krichevskii [21] for
  the size of any formula computing the function $Th_2^n$", set beside "the
  $\Omega(nk\log(n/k))$ lower bound of Snir [28] for the size of any monotone
  $\vee\wedge\vee$ formula computing $Th_k^n$" (read at 300 dpi in run 2: depth-3
  OR-AND-OR formulas, not all monotone formulas). Also p. 92: graph entropy "yields
  non-monotone lower bounds".
- **Theorem 3.1** (p. 95). If $g$ is monotone on $n$ variables, then
  $L_M(g)\ge n\,\mu(g)$, where $\mu(g)=H(G(g))+|(g)_1|/n$, $(g)_k$ the minterms of size
  $k$, $G(g)$ the graph of the minterms of size 2, $H$ the graph entropy (Körner) for the
  uniform distribution. The proof uses the properties E1 to E4 of graph entropy (p. 95),
  which NRW state "as shown in [18, 19, 20]" (Körner and others) and do not prove.
- **Lemma 3.1** (p. 96), attributed: "Krichevskii [21] proved the following lemma by
  induction on the number of variables." For every Boolean $f$ with $f(S)=0$ for all
  $|S|=1$ there is a monotone $\psi_f$ with (1) $\psi_f(S)=0$ for all $|S|=1$;
  (2) $\psi_f(S)\ge f(S)$ for all $|S|=2$; (3) $L_M(\psi_f)\le L(f)$. No proof is given
  in NRW.
- **Theorem 3.2** (p. 96). If $f(S)=0$ for every $|S|=1$, then $L(f)\ge n\,\mu(f)$.
  Proof from Lemma 3.1 and Theorem 3.1.
- **Corollary 3.1** (p. 96). $L(Th_2^n)\ge n\log n$. Introduced as "a simple proof of a
  theorem originally due to Krichevskii ([21], see also [15])". Hypotheses: none on $n$.
  Model: De Morgan formulas with negated leaves, size in leaves. The source adds: "it is
  simple to prove that there is a matching upper bound"; no exact value is stated.
- The reference [21] of NRW was not read in the reference list (p. 99 not read).
  Scout's remark: Wegener and Churchill, Nagle cite Krichevskii 1964 with the title
  "Complexity of contact circuits realizing a function of logical algebra", Sov. Phys.
  Dokl. 8, 770 to 772.

### 1.3 Hansel and the exact value: Churchill, Nagle 2020 (§1, text layer)

- Definition (p. 1). For disjoint $A,B\subseteq V$, $|V|=n$, the pair $\{A,B\}$ covers an
  edge $K$ if $K\subseteq A\cup B$ and $K$ meets both. $h(n,2)$ is the least value of
  $\sum_{\{A,B\}\in\mathcal C}(|A|+|B|)$ over all families $\mathcal C$ covering all pairs.
- **Theorem 1.1** (cited as Hansel (1964)). For all integers $n\ge2$:
  $\lceil n\log_2n\rceil\le h(n,2)\le n\lceil\log_2n\rceil$.
- The source's words: "Independently, Krichevskii [10] proved a result similar to
  Theorem 1.1".
- **Theorem 1.2** (cited as Bollobás and Scott (2007)). For an integer $n\ge2$, with
  $p=\lfloor\log_2n\rfloor$ and $R=n-2^p$: $h(n,2)=np+2R$. Read in the text layer only:
  the exponent of $2^p$ is lost there ("R = n−2p"); the reading $2^p$ is mine, and it is
  the only reading under which $R\ge0$ for all $n$. The same expression with $2^p$ is
  printed in Jukna's Table 1.4 (§1.5, page image), for a different measure.
- Churchill, Nagle say nothing about formulas (searched in the text layer for "formula",
  "circuit", "Boolean": only the title of Hansel's note).

### 1.4 (The answers of run 1 are now in §1.8.)

### 1.5 Jukna 2012, Chapter 1 (open on the author's page; run 2)

- Conventions. P. 13 (page image): "The *size* of a formula is also the number of gates,
  and the *leafsize* of a is the number of input gates". P. 31 (text layer): "Let $L(f)$
  denote the smallest number of gates in a formula over $\{\wedge,\vee,\neg\}$". P. 20
  (page image): $S(f)$ is "the minimum number of contacts in a switching network
  computing $f$", $S_+(f)$ "the monotone counterpart". **P. 51** (page image, run 3),
  which introduces Tables 1.1 to 1.4: "Let $C(f)$ and $L(f)$ denote, respectively, the
  minimum number of gates in a circuit and in a formula over $\{\wedge,\vee,\neg\}$
  computing $f$. Let also $S(f)$, $BP(f)$ and $NBP(f)$ denote, respectively, the minimum
  number of contacts (labeled edges) in a switching network, in a deterministic and in a
  nondeterministic branching program computing $f$. Subscript "+" denotes the *monotone*
  versions of these measures". So the tables count gates, $\neg$ gates included (run 2
  said the tables do not say this; corrected).
- **Proposition 1.10** (p. 19, page image, run 3): "Every DeMorgan formula can be
  simulated by a $\pi$-scheme of the same size, and vice versa", proved "by induction on
  the leafsize".
- **Table 1.3** (p. 52, "Bounds for threshold functions in *non-monotone* models"; page
  image):
  - $L(\mathrm{Th}^n_2)\ge\frac14n\log_2n$, credited to "Krichevskii (1964)$^a$".
  - $L(\mathrm{Th}^n_2)\ge n\lfloor\log_2n\rfloor$, credited to "Lozhkin (2005)" (not
    read; no identifier sought).
  - $L_+(\mathrm{Th}^n_2)\le n\log_2n$ "if $n$ is a power of 2; see Exercise 1.11".
  - $L(\mathrm{Th}^n_k)\ge k(n-k+1)$, credited to Khrapchenko (1971).
  - Footnote a, the source's words: "Krichevskii (1964) actually proved an intriguing
    *structural* result: among minimal formulas computing $\mathrm{Th}^n_2$ there is a
    monotone formula of the form $F(x)=\bigvee_{k=1}^t(\bigvee_{i\in S_k}x_i)\wedge
    (\bigvee_{i\in T_k}x_i)$, where $S_k\cap T_k=\emptyset$ for all $k=1,\dots,t$; see
    also Sect. 6.12". (Sect. 6.12 not open.)
- **Table 1.4** (p. 53, "Bounds for threshold functions in *monotone* models"; page
  image):
  - $S_+(\mathrm{Th}^n_2)=np+2(n-2^p)$, "where $p:=\lfloor\log_2n\rfloor$; Krichevskii
    (1965), Hansel (1966)". Model: monotone switching networks, contacts.
  - $L_+(\mathrm{Th}^n_k)\preceq k^{6.3}n\log n$, Friedman (1986);
    $L_+(\mathrm{Th}^n_k)\preceq k^{4.27}n\log n$, Boppana (1986). Monotone formulas.
- **Exercise 1.11** (p. 50, page image): for $n=2^m$, $\mathrm{Th}^n_2$ is computed by a
  monotone De Morgan formula with at most $n\log_2n$ leaves.
- **Exercise 1.12** (p. 50, page image), headed "(Hansel 1964)": show
  $S_+(\mathrm{Th}^n_2)\ge\frac12n\log_2n$; part (c) reduces a minimal canonical
  monotone network to an OR of ANDs $(\bigvee_{A_k}x_i)\wedge(\bigvee_{B_k}x_i)$ with
  $A_k\cap B_k=\emptyset$ and $w\le2m$; part (d) shows $w\ge n\log_2n$ for any such
  expression.

### 1.6 Radhakrishnan 1997 (author copy via the Wayback Machine; pp. 1 to 2, page images)

- Model (p. 1): size of a formula is the number of leaves; monotone formula: basis
  $\{\mathrm{AND},\mathrm{OR}\}$.
- Main result (p. 1, abstract and introduction): every monotone formula that computes
  $\mathrm{TH}_{k,n}$, $2\le k\le n/2$, has size at least $\lfloor k/2\rfloor
  n\log(\frac{n}{k-1})$; the same for monotone directed contact networks. Theorem
  number: not read.
- P. 2, over $\{\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$, the source's words: "Lower
  bounds on the size of such formulas were shown by Hansel [8], Krichevskii [13], and
  Khrapchenko [12]. Hansel and Krichevskii showed a lower bound of $\Omega(n\log n)$ for
  computing $\mathrm{TH}_{2,n}$." And: "Khrapchenko showed that any such formula computing
  $\mathrm{TH}_{k,n}$ has size at least $k(n-k+1)$."
- P. 2, as cited: Boppana, monotone formulas of size $O(k^{4.3}n\log n)$ for
  $\mathrm{TH}_{k,n}$; Snir's result "implies an $\Omega(kn\log(\frac{n}{k-1}))$ lower
  bound on the size of certain restricted depth three formulas computing
  $\mathrm{TH}_{k,n}$".

### 1.7 A conflict of attributions (recorded, not resolved)

| Source, place | Attribution |
| --- | --- |
| NRW p. 92; p. 96 | "The $n\log n$ lower bound of Krichevskii [21] for the size of any formula computing the function $Th_2^n$"; Corollary 3.1 "originally due to Krichevskii ([21], see also [15])"; [21] is Krichevskii 1964 by the audit's reading of p. 99 (not read by me) |
| Wegener p. 236 | monotone basis: Hansel (64); complete basis $\{\wedge,\vee,\neg\}$: "we refer to Krichevskii (64)" |
| Jukna p. 52, Table 1.3 | $L(\mathrm{Th}^n_2)\ge\frac14n\log_2n$: Krichevskii (1964); footnote a: Krichevskii's structural result on minimal formulas |
| Jukna p. 53, Table 1.4 | the exact $S_+(\mathrm{Th}^n_2)$: "Krichevskii (1965), Hansel (1966)" |
| Jukna p. 50, Exercise 1.12 | $S_+(\mathrm{Th}^n_2)\ge\frac12n\log_2n$: "(Hansel 1964)" |
| Radhakrishnan p. 2 | over $\{\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$: "Hansel and Krichevskii showed a lower bound of $\Omega(n\log n)$" |
| Churchill, Nagle p. 1 | $\lceil n\log_2n\rceil\le h(n,2)\le n\lceil\log_2n\rceil$: Hansel (1964); "Independently, Krichevskii [10] proved a result similar" |

The sources differ on the constant credited to Krichevskii for De Morgan formulas
($n\log n$ in NRW; $\frac14n\log_2n$ in Jukna; $\Omega(n\log n)$ in Radhakrishnan), on
who proved the bound with negations (Krichevskii in NRW and Wegener; "Hansel and
Krichevskii" in Radhakrishnan), and on the years (Krichevskii 1964 or 1965; Hansel 1964
or 1966; Wegener lists Hansel (64) and Hansel (66) as two different notes). The
originals are not read; the conflict is left open.

### 1.8 Answers for item 1 of the dispatch (§1.4 in run 1; revised in run 2)

- **For which formulas is $L(T_2^n)\ge n\log n$ proved?** In print, read: monotone
  formulas, all $n$ (Wegener, Theorem 1.2, p. 237, with proof). De Morgan formulas with
  negated leaves, all $n$ (NRW, Corollary 3.1, p. 96), with a proof that rests on
  Krichevskii's Lemma 3.1, which NRW state and attribute but do not prove, and on the
  graph-entropy properties E1 to E4, which NRW cite and do not prove. Jukna credits the
  bound $\frac14n\log_2n$ to Krichevskii and the bound $n\lfloor\log_2n\rfloor$ to
  Lozhkin 2005 (Table 1.3; gates over $\{\wedge,\vee,\neg\}$, p. 51); both are weaker
  than $n\log n$ and are in another measure. The originals of Krichevskii, Hansel and Lozhkin were not opened. The
  attributions conflict (§1.7).
- **Consequence for N24 claim 2 and N25 (a).** Scout's reading: the bound holds in print
  for De Morgan formulas (NRW, Corollary 3.1), so claim 2 is not restricted to $L_m$ for
  want of a source. (Run 2 also cited Lozhkin's $n\lfloor\log_2n\rfloor$ here; it is a
  weaker bound, in gates, and is no support for $n\log n$.)
- **The exact value for all $n$: which printed statements would have to be combined.**
  The combination is mine: derived, not sourced.
  1. *Reduction of $L$ to $L_m$ (leaves).* NRW Lemma 3.1 (p. 96; stated, attributed to
     Krichevskii, not proved; De Morgan formulas, leaves), applied to $f=T_2^n$: then
     $\psi_f$ is monotone, 0 on singletons and 1 on pairs, hence $\psi_f=T_2^n$ and
     $L_M(T_2^n)\le L(T_2^n)$ (this step is mine; the audit gives the same step). Only
     this route is kept (run 3). The route through Jukna's footnote a fails as written:
     Jukna's $L$ counts gates over $\{\wedge,\vee,\neg\}$ (p. 51), so "minimal
     formulas" there are minimal in gates with $\neg$ gates counted, and a formula of
     least gate count need not have the least leaf count; the footnote then says nothing
     about the least leaf count.
  2. *Reduction of $L_m$ to covers.* Either Wegener Lemma 1.1 (p. 236, monotone: an
     optimal monotone formula for $T_2^n$ is single-level) with the description in the
     proof of Theorem 1.2 (p. 237: the $\wedge$-gates compute $u_{i1}\wedge u_{i2}$ with
     disjoint Boolean sums) and the leaf count (1.5) (p. 238). (Jukna's footnote a gives
     the same form for gate-minimal formulas; for monotone formulas gates and leaves
     differ by exactly 1, so in the monotone case it gives the same statement; my
     remark.) The step "such a formula computes $T_2^n$ iff the
     pairs $\{S_k,T_k\}$ cover all pairs, and its leaf count is
     $\sum_k(|S_k|+|T_k|)$", hence $L_m(T_2^n)=h(n,2)$, is mine.
  3. *The value of $h(n,2)$.* Bollobás, Scott 2007: $h(n,2)=np+2(n-2^p)$,
     $p=\lfloor\log_2n\rfloor$, read only as cited by Churchill, Nagle (Theorem 1.2,
     text layer). Bollobás, Scott itself was not opened (§0).
  - *A second route for the lower bound*, also mine: Jukna Table 1.4,
    $S_+(\mathrm{Th}^n_2)=np+2(n-2^p)$ (monotone switching networks; Krichevskii 1965,
    Hansel 1966), with Jukna Proposition 1.10 (p. 19, page image: a DeMorgan formula is
    simulated by a $\pi$-scheme "of the same size", by induction on the leafsize), gives
    $L_m(T_2^n)\ge np+2(n-2^p)$, since the simulation of a monotone formula uses no
    negated contacts (my reading of the proof's base case).
  - **The missing link**: the value $np+2(n-2^p)$ for covers or for networks is read
    only as cited (Churchill, Nagle) or in a table (Jukna), not in the proofs of
    Bollobás, Scott, Krichevskii or Hansel. No source read states
    $L(T_2^n)=L_m(T_2^n)=n\lfloor\log_2n\rfloor+2(n-2^{\lfloor\log_2n\rfloor})$ for
    formulas. If Jukna's footnote and Bollobás, Scott are accepted, the formula
    statement follows by steps 1 to 3 (derived; for a builder to write out).
- **The depth consequence.** N24 claim 2 passes from $L(T)\ge n\log n$ to
  $a(1)\ge\lceil\log L(T)\rceil$. In print: LLS journal, p. 168 (text layer; the
  sentence follows the running head "168"): "It is clear that $L(f)\le2^{d(f)}$" (the
  exponent is flattened in the text layer; my reading of the exponent); arXiv v2 p. 3 has
  the same sentence.

## 2. Khrapchenko's bound in the degree form (N25 (b))

- **Wegener 1987, §8.8** (pp. 258 to 260; page images). Model (p. 259): the basis
  $U=B_2\setminus\{\oplus,\equiv\}$; leaves labelled by literals; by De Morgan's rules all
  inner nodes are $\wedge$ or $\vee$. $L_U$ counts leaves ($L_U(x_i)=1$, Lemma 8.1).
  **Definition 8.2** (p. 260): $H(A,B)$ is the set of neighbours $(a,b)\in A\times B$
  (Hamming distance 1); $K_{AB}=|H(A,B)|^2|A|^{-1}|B|^{-1}$; $K(f)=\max\{K_{AB}:
  A\subseteq f^{-1}(1),B\subseteq f^{-1}(0)\}$. **Theorem 8.1** (p. 260):
  $L_U(f)\ge K(f)$ for all Boolean $f$. Wegener presents a proof due to Paterson, not
  Khrapchenko's.
- **Laplante, Lee, Szegedy, journal Theorem 5.1** (p. 180; arXiv v2 Theorem 27, p. 9; page images of both). For
  $S\subseteq\{0,1\}^n$, $f\colon S\to\{0,1\}$, $A\subseteq f^{-1}(0)$,
  $B\subseteq f^{-1}(1)$, $C=\{(x,y)\in A\times B: d_H(x,y)=1\}$:
  $L(f)\ge\mathrm{sumPI}(f)^2\ge|C|^2/(|A||B|)$. Formulas: De Morgan, leaves are literals,
  size in leaves (p. 3, text layer). Partial functions allowed. The text before it says:
  "The bound given is the product of the average degree of the right and left hand
  sides." **Version read in run 2: the journal**, Theorem 5.1 (Khrapchenko), p. 180,
  page image: the same statement, and the same sentence before it.
- **Jukna 2012, ch. 1, pp. 5 to 6** (p. 6 on the page image; the end of p. 5 in the text
  layer). For $f$, $G_f$ is the bipartite subgraph of the $n$-cube that keeps the edges
  between the two colour classes $f^{-1}(0)$, $f^{-1}(1)$. "If, for example, $d_a$
  denotes the average degree in $G_f$ of vertices in the color-class $f^{-1}(a)$,
  $a=0,1$, then the product $d_0\cdot d_1$ is a lower bound on the length of any formula
  expressing $f$ using connectives $\wedge$, $\vee$ and $\neg$ (see Khrapchenko's theorem
  in Sect. 6.8)." Average degrees over the full colour classes, not minimum degrees over
  subsets $A$, $B$. Sect. 6.8 is not open.
- **The degree form** (every $a\in A$ has at least $d_A$ neighbours in $B$, every
  $b\in B$ at least $d_B$ in $A$; then $L(f)\ge d_Ad_B$): not found stated as such in the
  sources read. Printed passages set beside it: Jukna p. 6 (average degrees, full classes); the
  average-degree sentence of LLS; the use in LLS, proof of Lemma 7.1 [35] (journal
  p. 189): for $\mathrm{MAJ}_3$, "every vertex has degree 2. Thus
  Khrapchenko's method gives a bound of 4 for the base function." Scout's remark: the
  degree form follows from the printed form in one line, because $|C|\ge d_A|A|$ and
  $|C|\ge d_B|B|$; this is my inference, not a printed statement.
- Khrapchenko's original (doi:10.1007/BF01747074) was not opened.

## 3. The two-level examples in Karchmer, Raz, Wigderson 1995

Read on the page image of the owner's copy of the printed journal text, p. 196 (journal
pagination; p. 6 of the article). Context: Section 4, after Open Question 4.1 ("What is
the relation between $C(R_{f\circ g})$ and $C(R_f)+C(R_g)$?"). Here $R_f$ is the
Karchmer–Wigderson relation of $f$ with $x\in f^{-1}(1)$, $y\in f^{-1}(0)$ and answer
$i$ with $x_i\ne y_i$ (not the monotone one), and $C$ is deterministic communication
complexity (sheet K-02, §1.3); so the statements concern De Morgan depth $d(f)=C(R_f)$.

- Sipser, the source's words: "As pointed out by Sipser [20], we can have strict
  inequality if we let $f=g=x_1\oplus x_2\oplus x_3$." No value of the gap, no proof.
- Pudlák, the source's words: "Pudlák [17] gave an example with an additive gap that
  tends to infinity. He shows that taking $f=g=T_2^n$ (where $T_2^n$ is the threshold 2
  function) gives $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$. We know of no example
  that achieves a bigger gap."
- What is claimed: an upper bound on $C(R_{T\circ T})$, that is, a gap of at least
  $\log\log n$ (no "about", no $O(\cdot)$ in the printed inequality). No proof and no protocol in the
  paper. No range of $n$ and no rounding stated. Not stated in the source whether $n$ is
  a power of two. Model: general (non-monotone) KW relation. Reference [17] is a personal
  communication of 1992 (sheet K-10, p. 204 of the print).
- Scout's remark (revised in run 2): N24 claim 4 says "below $2a(1)$ by about
  $\log\log n$". There $a(1)=D(T)$ is De Morgan depth, which is $C(R_T)$, the model of
  the print. The print bounds $C(R_{T\circ T})$ from above, so it gives a gap of at least
  $\log\log n$; with "We know of no example that achieves a bigger gap" it does not
  contradict "about $\log\log n$". The print gives no exact value of the gap and no
  proof. N27 with $k=2$ is a monotone statement; it is a different claim.

## 4. N27 and N29 in print?

### 4.1 The searches

Web queries (13 Dec 2026; a general web search engine; "ext." marks the extended mode):

- Q1: `Karchmer-Wigderson game threshold-2 function composition depth "log log n" Pudlák protocol iterated`
- Q2: `"recursive threshold" OR "iterated threshold" OR "composed threshold" "threshold-2" formula size depth lower bound monotone tree`
- Q3: `"separating system" OR "perfect hashing" Karchmer-Wigderson game threshold function composition formula depth "log n + O(1)" per level`
- Q4: `"Krichevskii" OR "Hansel" lower bound iterated composition threshold-2 "T_2^n" Karchmer-Wigderson monotone depth "witness tree"`
- Q5 (ext.): `monotone formula depth composition of threshold functions "k log n" "log log n" Karchmer-Wigderson protocol hash colouring announced once iterated threshold tree`
- Q6: `communication protocol randomness known to one player "Karchmer-Wigderson" derandomization union bound over inputs "log log" additive cost relation`
- Q7: `communication complexity protocol "random string" "good for" Alice's input only, family of strings covering all inputs, index costs "log log" "number of inputs" deterministic simulation`
- Q8: `Krichevskii theorem formula size threshold 2 "n log n" De Morgan formula graph entropy proof`
- Q9: `exact formula size threshold-2 function "n \lfloor \log n \rfloor" OR "n⌊log n⌋" "2(n-2" Krichevskii Hansel bipartite covering`

Local full-text search (text layers) for "Pudl", for "threshold 2", "threshold-2", "T_2",
"Th_2", "TH2", "threshold two", and for "Krichev", "Hansel", in 14 composition papers
held in `sources/pdf/`: Dinur, Meir (ECCC TR16-035 rev. 2); Gavinsky, Meir, Weinstein,
Wigderson (ECCC TR13-190 rev. 11); de Rezende and others (journal, NSF PAR); Meir (ECCC
TR23-078 rev. 5); Mihajlin, Smal (ECCC TR20-116 rev. 2); Koroth, Meir (LIPIcs); Filmus,
Meir, Tal (ToC); Edmonds, Impagliazzo, Rudich, Sgall (York copy); Chukhin, Kulikov,
Mihajlin (arXiv 2410.10189v3); Ignatiev, Mihajlin, Smal (ECCC TR22-016 rev. 1); Meir
(ECCC TR19-120 rev. 2); Gál, Tal, Trejo Nuñez (LIPIcs); Håstad 1998 (KTH copy); Wigderson,
*Mathematics and Computation* (2019 online copy). Hits for "Pudl": reference lists only
(other papers of Pudlák), and one personal communication in Gál, Tal, Trejo Nuñez on
monotone functions, not on threshold 2. No hit for threshold 2, Krichevskii or Hansel.
The same search in the text layer of Chukhin and others 2026 (§5): no hit.

**The search record (run 3).** All searches of both scout runs and of both audits.
"No source found after a search under: the search record" in §4 and §7 means all of the
following, with the reading of the sources of §0 at the depth given there.

- Scout, run 1, web: Q1 to Q9 above.
- Scout, runs 1 to 3, web searches for copies of sources (they also returned other
  hits, which were looked at):
  - R1: `Newman Ragde Wigderson "Perfect hashing, graph entropy, and circuit complexity" pdf`
  - R2: `Feder Kushilevitz Naor Nisan "Amortized communication complexity" pdf`
  - R3: `Karchmer Kushilevitz Nisan "Fractional covers and communication complexity" pdf`
  - R4: `Newman "Private vs. common random bits in communication complexity" 1991 pdf`
  - R5: `Hansel 1964 "Nombre minimal de contacts de fermeture" Comptes rendus 258 gallica`
  - R6 (run 2): `Bollobás Scott "On separating systems" European Journal of Combinatorics 2007 pdf Hansel`
  - R7 (run 3): `Beimel Ben Daniel Kushilevitz Weinreb "Choosing, Agreeing, and Eliminating in Communication Complexity" pdf`
- Scout, run 1: the local full-text search L1 described above.
- First audit (`ledger/2026-12-13-K-11-auditor-1.md`, its words), A1 to A12:
  - A1: `"Pudlák" threshold function composition Karchmer-Wigderson "log log n" depth T_2 example KRW conjecture fails additive`
  - A2: `formula depth of iterated threshold-2 function "threshold 2" composed k times monotone depth "k log n" exact`
  - A3: `Karchmer-Wigderson game "threshold-2" OR "threshold two" protocol "log n + log log n" monotone depth Krichevskii Hansel communication`
  - A4: `composition of threshold functions communication protocol "hash function" announced once all levels "log log" saving depth Karchmer-Wigderson iterated` (extended)
  - A5: `"separating systems" iterated OR hierarchical OR "nested" tree ... threshold composition "log log n" once`
  - A6: `"recursive threshold" OR "iterated threshold" "threshold-2" formula size lower bound Krichevskii composition`
  - A7: `Orlitsky interactive communication "log log" amortized many instances hash function named once ...`
  - A8: `Newman theorem one-sided randomness depends only on Alice's input deterministic simulation "log log" ...`
  - A9: `deterministic protocol from randomized protocol where random string good for Alice's input for all Bob inputs ...`
  - A10: `"zero-error" Newman private coins "log log |X" ...`
  - A11: `Raz Wigderson "probabilistic communication complexity of Boolean relations" ...`
  - A12: `Jukna "Boolean Function Complexity" Krichevskii theorem threshold-2 formula ...`
  The "..." are in the audit's record. The first audit reports one hit by search
  extract only (Davis, Hatami, Pires, Tao, Usmani, ECCC TR21-123, a zero-error form of
  Newman's lemma with an additive $\log\log|X\times Y|$); not read here.
- Second audit (`ledger/2026-12-13-K-11-auditor-2.md`): no search ("no search, per this
  dispatch").

Run 2: the local search missed the notation $\mathrm{Th}_{m,k}$ of Gál, Tal, Trejo Nuñez
(found by the audit); their §4.1 is now set beside N25 (a) (§7).

### 4.2 N27: the $k$-level protocol and the $\log\log n$ term paid once

**Verdict (run 3 wording).** No source found after a search under: the search record
(Q1 to Q9, R1 to R7, L1, A1 to A12; §4.1), for: a protocol or formula for $(T_2^n)^{\diamond k}$ of depth
$k\log n+O(k)+\log\log n$; any bound on $D$ or $D_m$ of $(T_2^n)^{\diamond k}$ for
$k\ge3$; any statement that the $\log\log n$ term of threshold 2 is paid once under
iteration.

Passages set beside N27, each with how it differs:

- **Karchmer, Raz, Wigderson 1995, p. 196** (§3 above). Two levels only; the general
  (non-monotone) relation; an upper bound with gap $\log\log n$ reported from a personal
  communication, without proof. N27 is monotone, for all $k$, with a proof.
- **Feder, Kushilevitz, Naor, Nisan, author copy dated 7 Sep 1995, §3, pp. 4 to 6** (pp. 4
  and 5 on page images; p. 6 in the text layer). The function (p. 4): $t\ge2$ a parameter;
  $P_1$ holds $S\subseteq M=\{0,1,\dots,m-1\}$ with $|S|=t$ ($n=t\log m$ bits), $P_2$
  holds $x\in S$; output the rank of $x$ in $S$; if $x\notin S$ any output in
  $\{0,\dots,t-1\}$ is allowed. The source's words: "Orlitsky [16] showed that the
  communication complexity of this function is $C(f)=\Theta(\log t+\log\log m)$." The
  single-instance protocol (credited to Orlitsky):
  $P_1$ names a hash function $h\in H$ (the family of Fredman, Komlós, Szemerédi,
  $h(x)=(ax\bmod p)\bmod2t^2$, $p\simeq t^2\log m$) that is one-to-one on $S$, at a cost of
  $O(\log t+\log\log m)$ bits; $P_2$ sends $h(x)$. **Lemma 1** (p. 5): for every $S$ of
  size $t$, at least $\frac12$ of the functions in $H$ are good for $S$. **Claim 1**
  (p. 5): for any $\ell$ sets $S_1,\dots,S_\ell$ there are $\log\ell+1$ functions
  $h_1,\dots$ in $H$ such that $h_j$ is good for at least $\frac12$ of the $S_i$ for which
  $h_1,\dots,h_{j-1}$ are all bad (proof by averaging, greedy). **Claim 2** (p. 6, text
  layer): $\ell$ instances cost $O(\ell\log t+\log\ell\,(\log t+\log\log m))$ bits.
  **Theorem 1** (p. 6, text layer): a partial function with $C(f)=\Theta(\log n)$ and
  amortized complexity $O(1)$. How it differs from N27: a direct sum of independent
  instances, not a composition; the good hash function depends on one player's input
  only, as in N27 and N29, but the instances are not nested; bounds in $O(\cdot)$ only;
  deterministic. Scout's reading: a printed case of "a naming cost of order $\log\log$
  that is shared among many instances". Scout's reading, unchecked, for
  K-12 and K-13: for $t=2$ this function looks like the monotone KW game of $T_2^m$ with
  the output reduced to one bit (Alice's pair $S$; Bob's 1, if any, at $x$; when
  $x\in S$, knowing the rank of $x$ is knowing which element of $S$ to output). If that
  reading holds, Orlitsky's $\Theta(\log\log m)$ for $t=2$ is the one-instance cost of
  the $\lceil\log b\rceil$ part of N24 claim 1, and FKNN Theorem 1 says that this part is
  amortized away in a direct sum. Not a statement about composition.
- **Wegener 1987, p. 239** (page image): Khasin's non-constructive bound
  $L_m(T_k^n)=O(n\log n)$ by a mean count over $O(\log n)$ random permutations, and
  Friedman's constructive $O(n\log n)$ for constant $k$. One level, size; not iterated.
- **Laplante, Lee, Szegedy, journal Proposition 7.3** (p. 189; arXiv Proposition 37): $L(f)\le s\Rightarrow L(f^d)\le
  s^d$. Level by level, in size; no saving.

### 4.3 N29: Lemma 29.1 and Corollary 29.2

**Verdict (run 3 wording).** No source found after a search under: the search record
(Q1 to Q9, R1 to R7, L1, A1 to A12; §4.1), and the reading of FKNN §3 and p. 14 and of the statements of its §4 to §7 (one-way protocols;
nondeterministic and general lower bounds; randomized amortized protocols with public
coins, Theorems 9 and 10; none has the form of Lemma 29.1), of NRW pp. 91 to 96, and of
Chukhin and others in full,
for: the definition of a protocol with one-sided coins as in N29; the bound
$D(R)\le D^1(R)+\log\ln|X|+2$ with these constants; the ceiling of Corollary 29.2 for
$h^{\diamond k}$. Searched also under the names "advice", "private coins of one player",
"one-sided randomness", "derandomization by a union bound over one player's inputs" (in
Q6, Q7 and in the reading). Passages set beside N29: §4.3 below, the proof of Theorem
1.2 of Chukhin and others (§4.4), the proof of their Theorem 1.5 and the theorem it
credits (§4.5). The sheet does not rank them; whether any is "the same device" as
Lemma 29.1 is left to issue K-14.

Further passages set beside N29, each with how it differs:

- **FKNN, Claim 1** (p. 5, page image). A covering of $\ell$ given inputs of one player
  by $\log\ell+1$ hash functions, each good with probability at least $\frac12$, by
  averaging. Scout's reading: the same counting as Lemma 29.1 with $p=\frac12$, applied
  to $\ell$ given inputs rather than to all of $X$, and in the direct-sum setting. Not
  stated for general relations, and no statement of the form of Lemma 29.1.
- **Chukhin and others 2026, Lemma 3.7** (text layer; attributed to Valiant 1984). A
  distribution over depth-$d$ formulas, correct with probability $\ge\frac12+\varepsilon$
  at every point of $Z$, gives one formula of depth
  $d+O(\log(1/\varepsilon)+\log\log|Z|)$. A union bound over all of $Z$ with two-sided
  correctness and majority amplification, not a selection by one player. The additive
  term $\log\log|Z|$ has the same shape as $\log\ln|X|$ in Lemma 29.1 (scout's remark).
- **Newman 1991** (doi:10.1016/0020-0190(91)90157-D). Not opened (§10). As cited by
  FKNN, p. 14 (text layer, run 2): "Newman [14] has considered the public-coins model vs.
  the private coins model. He showed that $C_R(f)=O(C_{pub}(f)+\log n)$"; FKNN add
  that "Newman's method is non-constructive". Scout's remark: a statement on two-sided
  error over input pairs, not over one player's inputs with zero error.
- **Karchmer, Kushilevitz, Nisan 1995** (doi:10.1137/S0895480192238482). Not opened: no
  open copy on an author page or repository was found (§10).
- **N29 Remark (shared coins).** By a search extract only, not read: Jowhari, Săglam,
  Tardos 2011 give a randomized three-round protocol with $O(\log n)$ bits for every KW
  relation (reported in the extract of an ECCC report found under Q6). Not sourced.
  Set beside it: Chukhin and others, Lemma 6.9 (§5 below), a printed case in which a
  distribution over formulas is shallower than every formula.

### 4.4 The proof of Theorem 1.2 of Chukhin and others, set beside N29 and N30 (run 2)

**The passage** (arXiv 2611.36230v1, §5, printed pp. 11 to 13, page images).

- Setting. $\mathcal R\subseteq A\times B\times O$ total; $1\le|A|,|B|\le2^n$;
  $1\le k\le\min\{|A|,|B|\}$. $D^\ast:=\max\{\mathrm{CC}(\mathrm{choose}^k_{\mathcal R}),
  \lceil\log_2|O|\rceil\}$. A rectangle $A'\times B'$ ($A'\subseteq A$, $B'\subseteq B$)
  is *solvable* if some protocol of depth at most $D^\ast$ solves $\mathcal R$ on it
  (p. 11). $A\times\emptyset$ and $\emptyset\times B$ count as solvable rectangles.
- **Lemma 5.1** (p. 11, credited to Zermelo 1913). For every set $L$ of leaves of $\Pi$
  (an optimal protocol for $\mathrm{choose}^k_{\mathcal R}$), either Alice can force $L$ or
  Bob can force the complement of $L$, but not both.
- **Lemma 5.2** (p. 11). For every distribution $\mu$ on $A$ and $\nu$ on $B$, some
  solvable rectangle $A'\times B'$ satisfies $\mu(A')+\nu(B')\ge1+k^{-2}$.
- **Proof of Theorem 1.2** (pp. 12 to 13). Put $\delta=\frac12+k^{-2}/4$ and let
  $\mathcal H$ be the set of solvable rectangles. A rectangle *covers* $x\in A$ if
  $x\in A'$ and covers $y\in B$ if $y\in B'$.
  1. Lemma 3.6 (minimax), applied to $\mathcal H$, to $Z=A\sqcup B$ and to the relation
     "$H$ covers $z$", with Lemma 5.2 for the case $|\lambda-\frac12|<k^{-2}/4$ and the
     trivial rectangles otherwise, gives a distribution $\Lambda$ on $\mathcal H$ with
     $\Pr[x\in A']\ge\delta$ for every $x\in A$ and $\Pr[y\in B']\ge\delta$ for every
     $y\in B$ (p. 13, display).
  2. Each solvable rectangle is read as the function on $A\sqcup B$ that is
     $\mathbf 1[x\notin A']$ at $x\in A$ and $\mathbf 1[y\in B']$ at $y\in B$; $\Lambda$ is
     then a distribution over depth-0 formulas, correct with probability at least $\delta$
     at every point. "Since $|A\sqcup B|\le2^{n+1}$, Lemma 3.7 with $Z=A\sqcup B$ and
     $\varepsilon=k^{-2}/4$ gives a formula $\Psi$ of depth $O(\log k+\log n)$ with
     leaves from $\mathcal F$ that is zero at every $x\in A$ and one at every $y\in B$"
     (p. 13).
  3. The players walk down $\Psi$ as in the Karchmer–Wigderson correspondence (Alice
     names a child at AND gates, Bob at OR gates) to a leaf $A'\times B'$ with $x\in A'$
     and $y\in B'$, and run the protocol of depth at most $D^\ast$ for it. Total depth
     $D^\ast+O(\log k+\log n)$.
- **Lemma 3.7** (§3.3, text layer; credited to Valiant 1984). $Z$ finite,
  $f\colon Z\to\{0,1\}$, $\mathcal F$ a set of functions $Z\to\{0,1\}$,
  $0<\varepsilon\le\frac12$. If a distribution $\Lambda$ over formulas of depth at most
  $d$ with AND and OR gates and leaves from $\mathcal F$ satisfies
  $\Pr_{H\sim\Lambda}[H(z)=f(z)]\ge\frac12+\varepsilon$ for every $z\in Z$, then some
  formula $H^\ast$ of depth $d+O(\log(1/\varepsilon)+\log\log|Z|)$ with leaves from
  $\mathcal F$ satisfies $H^\ast(z)=f(z)$ for every $z\in Z$. Constants: not stated in
  the source.
- **The cost of the step from the random object to a deterministic protocol**: the depth
  of $\Psi$, $O(\log(1/\varepsilon)+\log\log|Z|)$ with $\varepsilon=k^{-2}/4$ and
  $|Z|\le2^{n+1}$, which the paper writes as $O(\log k+\log n)$. The constants are hidden
  in $O(\cdot)$.

**Term by term** (what is the same and what differs; no ranking; the readings are mine):

| Item | Lemma 29.1 and Corollary 29.2 (N29) | N30, "general case" | Chukhin and others, proof of Thm 1.2 |
| --- | --- | --- | --- |
| Object solved | a relation $R\subseteq X\times Y\times Z$ with an answer for every pair of its domain | the KW game of a kernel $h$ that is not monotone, under composition $h^{\diamond k}$ | a total relation $\mathcal R\subseteq A\times B\times O$; also functions and $KW_f$ through Thm 1.1 and Cor. 1.3 |
| Random object | a coin string $\rho$ with a deterministic protocol $\Pi_\rho$ | coin strings per node of the tree | a solvable rectangle $A'\times B'$, with a protocol of depth $D^\ast$ |
| Good for whom | for one player: $G(x,\rho)$ depends on Alice's $x$; if good, $\Pi_\rho$ is correct for every $y$. The seed adds: "The same definition with the players exchanged" | "the player who holds value 1 at a node vouches there": one player per node, possibly a different one at each node | for each player separately: $x\in A'$ depends on $x$ only, $y\in B'$ on $y$ only; the rectangle is usable at $(x,y)$ iff both hold |
| Probability | at least $p$, any $p>0$ | not stated in the seed | at least $\frac12+k^{-2}/4$ on each side |
| Union taken over | Alice's inputs $X$ (or her witnesses $\mathcal W$) | not stated in the seed | $Z=A\sqcup B$, the inputs of both players (a disjoint union, not pairs) |
| Derandomization | $t=\lceil\ln|X|/p\rceil$ independent strings; a union bound gives a family good for every $x$ | "Two announcements" | majority amplification (Lemma 3.7, Valiant) into a formula $\Psi$ |
| Selection | Alice names the index of a good string: one message | announcements by the vouching player(s) | the players walk down $\Psi$, each speaking at his own gates |
| Additive term | $\log\frac1p+\log\ln|X|+2$, constants explicit | not stated in the seed | $O(\log(1/\varepsilon)+\log\log|Z|)=O(\log k+\log n)$, constants hidden |
| Direction of use | upper bound on $D(R)$ from $D^1(R)$; Cor. 29.2 reads it as a ceiling on the saving of one-sided coins for $h^{\diamond k}$ | an upper bound on $D_m$ or $D$ of $h^{\diamond k}$ (conjectured) | upper bound on $\mathrm{CC}(\mathcal R)$ from $\mathrm{CC}(\mathrm{choose}^k_{\mathcal R})$; read by the paper as a lower bound on $\mathrm{CC}(\mathrm{choose}^k)$ |
| Composition | Cor. 29.2: $h^{\diamond k}$, with $\log\ln|X|<k\log m$ | yes, the iterated tree | none; one level. Question 7.4 asks how such bounds could give bounds for $f\diamond g$ |

Same (my reading): in both, the goodness of the random object for a player depends on
that player's input only, and the cost of turning the random object into a
deterministic protocol has two terms: one in the probability ($\log\frac1p$ in
Lemma 29.1; $\log(1/\varepsilon)$ in Lemma 3.7, with $\log(1/\varepsilon)=2\log k+2$
here, the larger term when $k$ is large) and one of order $\log\log$ of the size of
the set over which the union is taken. In the paper, both players vouch, as in the "general case" of
N30, but at one level and with a selection by a formula walk rather than by
announcements.

Differs (my reading): the union is over $A\sqcup B$, not over one player's inputs; the
probability must exceed $\frac12$ on each side, so a single side with small $p$ is not
covered; the constants are hidden; there is no composition; and the paper states no
analogue of the ceiling of Corollary 29.2.

### 4.5 The proof of Theorem 1.5 of Chukhin and others, and the theorem it credits (run 3)

**Attribution in the paper.** P. 9 (page image): "In this section, we give a simple proof
of Theorem 1.5, which takes its main idea from the proof of [BBKW10, Theorem 4]." P. 5,
§2.1 (text layer): "For $k=2$, we adapt the covering argument of Beimel, Ben Daniel,
Kushilevitz, and Weinreb [BBKW10]." [BBKW10] is the ICALP 2010 paper (reference list,
p. 25).

**The passage** (arXiv 2611.36230v1, §4, printed pp. 9 to 10, page images).

- **Theorem 1.5** (p. 9). For every partial $f\colon\{0,1\}^n\to\{0,1,*\}$ with
  $|f^{-1}(0)|,|f^{-1}(1)|\ge2$: $D(f)\le D(\mathrm{agree}^2_f)+\lceil\log_2n\rceil+1$
  and $L(f)\le2n\cdot L(\mathrm{agree}^2_f)$. ($D$, $L$: depth and leaves of fan-in-2 De
  Morgan formulas; partial functions on the promise.)
- **Proof** (pp. 9 to 10). $H$ is any formula for $\mathrm{agree}^2_f$ with depth $d$ and
  $\ell$ leaves; the claim is $D(f)\le d+\lceil\log_2n\rceil+1$ and
  $L(f)\le\min\{n,\ell\}(\ell+n)$.
  1. $n_u$, $n_v$: the numbers of distinct variables of $u$ and of $v$ read by $H$;
     $n_u+n_v\le\ell$. If $n_u=0$ or $n_v=0$, $H$ already computes $f$ on one string;
     otherwise $n_u,n_v\ge1$.
  2. The matrix of $H$ on $F_0\times F_1$ ($F_b=f^{-1}(b)$), with repeated rows and columns
     removed, is $r\times s$ with $r\le\min\{2^{n_u},2^n-1\}$ and
     $s\le\min\{2^{n_v},2^n-1\}$.
  3. Claim: for some $t\le\min\{n,\ell\}$, either there are $v^{(1)},\dots,v^{(t)}\in F_1$
     such that every $x\in F_0$ has some $j$ with $H(x,v^{(j)})=0$; or there are
     $u^{(1)},\dots,u^{(t)}\in F_0$ such that every $x\in F_1$ has some $j$ with
     $H(u^{(j)},x)=1$.
  4. Proof of the claim, greedy halving: keep the uncovered rows $R$ and columns $C$. If
     at least half of the entries of $R\times C$ are zeros, pick a column with zeros in at
     least half of the rows of $R$ and remove those rows; otherwise pick a row with ones in
     more than half of the columns of $C$ and remove those columns. At most
     $\lceil\log_2(r+1)\rceil$ columns and $\lceil\log_2(s+1)\rceil$ rows are picked before
     $R$ or $C$ is empty; and $\lceil\log_2(r+1)\rceil\le\min\{n_u+1,n\}\le\min\{n,\ell\}$,
     likewise for $s$.
  5. First case: $G(x)=\bigwedge_{j=1}^t\bigl(H(x,v^{(j)})\vee\mathrm{EQ}_{v^{(j)}}(x)\bigr)$
     computes $f$ on the promise. Second case symmetric.
  6. Cost: each term has depth at most $\max\{d,\lceil\log_2n\rceil\}+1$ and at most
     $\ell+n$ leaves; "a balanced tree over the $t$ terms adds depth
     $\lceil\log_2t\rceil\le\min\{d,\lceil\log_2n\rceil\}$, since $t\le\min\{n,\ell\}$ and
     $\ell\le2^d$". Total: depth $\le d+\lceil\log_2n\rceil+1$, leaves
     $\le t(\ell+n)\le2n\ell$. ($\mathrm{EQ}_z$: depth $\lceil\log_2n\rceil$, $n$ leaves,
     §3.1, text layer.)
- What the print does not say: the proof states no protocol and no player. Scout's
  reading (the second audit gives the same reading), through $D(f)=\mathrm{CC}(KW_f)$
  (Theorem 3.2, credited to [KW90]; Alice holds $x\in f^{-1}(0)$): at the balanced AND of
  the first case, the player who holds $x\in F_0$ can name a term that is 0 at $x$, an
  index $j$, with $\lceil\log_2t\rceil$ bits; whether $j$ is good depends on $x$ only; in
  the second case the other player names it; which case holds is fixed by the halving,
  for the given $H$.

**The credited source.** Beimel, Ben Daniel, Kushilevitz, Weinreb, "Choosing, Agreeing,
and Eliminating in Communication Complexity".

- Registry (Crossref, run 3): ICALP 2010, LNCS (Automata, Languages and Programming),
  pp. 451 to 462, doi:10.1007/978-3-642-14165-2_39; journal: computational complexity
  23, pp. 1 to 42, online 29 Oct 2013, doi:10.1007/s00037-013-0075-7. Title, first
  author (Beimel) and years match the citation [BBKW10] and [BBKW14] of the paper.
- Versions: (a) ICALP 2010 (publisher's text not opened; OpenAlex: closed); (b) an
  author copy of the ICALP version on Beimel's page,
  `https://www.cs.bgu.ac.il/~beimel/Papers/BBKW.pdf` (12 pp., saved; linked from
  `https://www.cs.bgu.ac.il/~beimel/pub.html` under "ICALP 2010"); (c) an author copy of
  the journal version, `https://www.cs.bgu.ac.il/~beimel/Papers/BBKWJournal.pdf`, title
  page dated "August 25, 2011" (saved); (d) the journal 2014 (not opened; OpenAlex:
  closed); OpenAlex also lists a CiteSeerX record of a submitted version (not opened).
- **Theorem 4** (ICALP author copy, p. 6 of the copy, page image). For every two
  functions $f_1,f_2\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$:
  $D(\mathrm{agree}_{f_1,f_2})\ge\max\bigl\{\min\{N^1(f_1),N^0(f_2)\},
  \min\{N^0(f_1),N^1(f_2)\}\bigr\}-\log(2n)$. Here $D$ is deterministic and $N^0$, $N^1$
  are one-sided nondeterministic communication complexities (p. 4 of the copy, text
  layer); in $\mathrm{agree}_{f_1,f_2}$ Alice and Bob hold $(x_1,x_2)$, $(y_1,y_2)$ and
  must output $f_i(x_i,y_i)$ for some $i$ (Definition 1, text layer; "In agree$_{f_1,\dots,f_k}$, an output is
  $f_i(x_i,y_i)$ where $i\in\{1,\dots,k\}$").
- Its proof (same page): from a deterministic protocol $P$ for
  $\mathrm{agree}_{f_1,f_2}$ a nondeterministic protocol of cost
  $D(\mathrm{agree}_{f_1,f_2})+\log(2n)$ is built. Proposition 2: either there is a
  sequence of $2n$ pairs $(x^1,y^1),\dots,(x^{2n},y^{2n})\in f_2^{-1}(1)$ such that every
  $(x,y)\in f_1^{-1}(0)$ has some $i$ with $P(x,x^i,y,y^i)=0$, or the symmetric sequence
  in $f_1^{-1}(0)$. Then "Alice can guess an index $i$ such that $P(x,x^i,y,y^i)=0$, send
  it to Bob", and they run $P$. Propositions 1 and 2 are stated without proof in the
  ICALP copy.
- Journal author copy (text layer): Theorem 4.3 has the same statement; Definition 4.4
  ($f_1$-loser); Proposition 4.5 with proof (a halving on the matrix of $P$ with rows in
  $S_1\subseteq f_1^{-1}(0)$ and columns in $S_2\subseteq f_2^{-1}(1)$, pairs of inputs as
  labels); Proposition 4.6 with proof ("apply Proposition 4.5 recursively ... the process
  terminates after at most $4n$ steps (since $|S_1|,|S_2|\le2^{2n}$)", giving at most $2n$
  pairs).

**Term by term** (what is the same and what differs; no ranking; the readings are mine).
The columns for N29 and N30 are those of §4.4.

| Item | Lemma 29.1, Cor. 29.2 (N29) | N30, "general case" | Chukhin and others, proof of Thm 1.5 (pp. 9 to 10) | BBKW, Thm 4 (ICALP copy p. 6) [journal copy Thm 4.3, Props 4.5, 4.6] |
| --- | --- | --- | --- | --- |
| Object | a relation $R$ | the KW game of a non-monotone kernel under $h^{\diamond k}$ | a partial function $f$ on $n$ bits; formula depth and size, against $\mathrm{agree}^2_f$ | two-party functions $f_1,f_2$ on $\{0,1\}^n\times\{0,1\}^n$; communication, against $\mathrm{agree}_{f_1,f_2}$ |
| What is chosen from | random coin strings $\rho$ | coin strings per node | a deterministic family $v^{(1)},\dots,v^{(t)}\in F_1$ (or $u^{(j)}\in F_0$), built from a fixed formula $H$ | a deterministic sequence of $2n$ input pairs in $f_2^{-1}(1)$ (or $f_1^{-1}(0)$), built from a fixed protocol $P$ |
| Who names what | Alice names the index of a good string | the player who holds value 1 at a node vouches there | in print: nobody; a balanced AND (or OR) over $t$ terms. In my reading through KW: the player holding the input of the covered side names $j$ | Alice "guesses" an index $i$ and sends it (a nondeterministic protocol) |
| Good for whom; depends on | Alice's input only (the seed adds the exchanged definition) | the vouching player's side | first case: $x\in F_0$ has some good $j$; depends on $x$ only. Second case: $x\in F_1$ | a pair $(x,y)\in f_1^{-1}(0)$ has some good $i$; depends on both players' inputs |
| Union or covering over | Alice's inputs $X$ (or witnesses $\mathcal W$) | not stated in the seed | $F_0$ (first case) or $F_1$ (second case): one side of $f$'s inputs, $|F_b|<2^n$ | $f_1^{-1}(0)$ (or $f_2^{-1}(1)$): pairs $(x,y)$, at most $2^{2n}$ |
| How the family is found | random choice and a union bound | not stated in the seed | greedy halving; deterministic; no probability | recursive halving (Props 4.5, 4.6); deterministic |
| Size of the family | $t=\lceil\ln|X|/p\rceil$ | not stated in the seed | $t\le\min\{n,\ell\}$, from $t\le\lceil\log_2(r+1)\rceil$, $r\le2^n-1$ | at most $2n$ |
| Additive cost | $\log\frac1p+\log\ln|X|+2$ | not stated in the seed | depth $\lceil\log_2t\rceil\le\min\{d,\lceil\log_2n\rceil\}$, plus 1 for the $\vee$ with $\mathrm{EQ}$ | $\log(2n)$ bits |
| Constants | explicit | not stated | explicit | explicit |
| Kind of result | upper bound on $D(R)$; Cor. 29.2 a ceiling for $h^{\diamond k}$ | upper bound for $h^{\diamond k}$ (conjectured) | upper bound on $D(f)$, $L(f)$ from $\mathrm{agree}^2_f$ | lower bound on $D(\mathrm{agree})$ by one-sided nondeterministic complexity |
| Composition | Cor. 29.2: yes | yes | none; one level, two instances | none; two instances |

Same (my reading): in the proof of Theorem 1.5 the covering is over the inputs of one side
of $f$, the good member depends on that input only, the family has about $\log$ of that
side's size members, and selecting one costs $\lceil\log_2t\rceil$, about $\log\log$ of
the size of that side, with explicit constants; in BBKW an index into a covering family
of size $2n$ is sent by one player, at $\log(2n)$.

Differs (my reading): the proof of Theorem 1.5 has no randomness and no protocol in
print; its family comes from a fixed formula $H$ for $\mathrm{agree}^2_f$; which side is
covered is decided by the halving; it is one level with two instances. BBKW cover pairs
of inputs of both players, and their protocol is nondeterministic. Neither states an
analogue of Corollary 29.2.

The sheet lists §4.3, §4.4 and §4.5 as the passages set beside N29 and N30 and does not
rank them. Whether any of them is "the same device" as Lemma 29.1 or N30 is left to
issue K-14 (chair's ruling 1, item 2).

## 5. Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv 2611.36230v1)

Conventions (p. 2, page image). $\mathrm{CC}$ is deterministic communication complexity.
For a partial $f\colon\{0,1\}^n\to\{0,1,*\}$, $D(f)$ and $L(f)$ are the least depth and
the least leaf count of a fan-in-two De Morgan formula for $f$; $D(f)=\mathrm{CC}(KW_f)$
[KW90]. $\mathrm{KW}_f$ gives Alice $f^{-1}(0)$, Bob $f^{-1}(1)$ (§3.1, text layer).
$\mathrm{choose}^k_F$: Alice gets pairwise distinct $x_1,\dots,x_k\in A$, Bob pairwise
distinct $y_1,\dots,y_k\in B$; output $i\in[k]$ and $F(x_i,y_i)$. For a total relation
$\mathcal R\subseteq A\times B\times O$, $\mathrm{choose}^k_{\mathcal R}$ asks for
$(i,o)$ with $(x_i,y_i,o)\in\mathcal R$. $\mathrm{agree}^k_f$: $k$ distinct inputs
promised to lie all in $f^{-1}(0)$ or all in $f^{-1}(1)$; output the common value
(Definition 3.3). Remark 3.5: $D(\mathrm{agree}^k_f)=\mathrm{CC}(\mathrm{choose}^k_{KW_f})$.

Main statements (§1, printed pp. 2 to 5, page images):

- **Theorem 1.1** (p. 2). For every total $F\colon A\times B\to\{0,1\}$ with
  $|A|,|B|\le2^n$ and every $1\le k\le\min\{|A|,|B|\}$:
  $\mathrm{CC}(F)\le\mathrm{CC}(\mathrm{choose}^k_F)+O(\log k+\log n)$.
- **Theorem 1.2** (p. 2). Let $\mathcal R\subseteq A\times B\times O$ be total, with
  $1\le|A|,|B|\le2^n$. For every $1\le k\le\min\{|A|,|B|\}$:
  $\mathrm{CC}(\mathcal R)\le\max\{\mathrm{CC}(\mathrm{choose}^k_{\mathcal R}),
  \lceil\log_2|O|\rceil\}+O(\log k+\log n)$.
- **Corollary 1.3** (p. 3). For every $k\ge1$ and every partial $f$ with
  $|f^{-1}(0)|,|f^{-1}(1)|\ge k$: $D(f)\le D(\mathrm{agree}^k_f)+O(\log k+\log n)$.
- **Corollary 1.4** (p. 3). For $F,k$ as in Theorem 1.1 and $f,k$ as in Corollary 1.3:
  $\mathrm{CC}(\mathrm{choose}^k_F)\ge\Omega(\mathrm{CC}(F))-O(\log n)$ and
  $D(\mathrm{agree}^k_f)\ge\Omega(D(f))-O(\log n)$.
- **Theorem 1.5** (p. 3). For every partial $f$ with $|f^{-1}(0)|,|f^{-1}(1)|\ge2$:
  $D(f)\le D(\mathrm{agree}^2_f)+\lceil\log_2n\rceil+1$ and
  $L(f)\le2n\cdot L(\mathrm{agree}^2_f)$. The text adds that both losses are attained up
  to constants, by $f_n(x)=\neg x_1\wedge(x_2\vee\dots\vee x_n)$, $n\ge3$.
- **Theorem 1.6** (p. 4). With probability $1-o(1)$ as $n\to\infty$, a uniformly random
  $g\colon\{0,1\}^n\to\{0,1\}$ satisfies, for all $m\le n^2$:
  $\mathrm{CC}(U_m\diamond KW_g)\ge m+n-O(\log n)\ge m+D(g)-O(\log n)$.
- **Theorem 1.7** (p. 5). For every nonconstant $g$ there is a nonempty
  $S\subseteq\{0,1\}^n$ such that for every $m\ge2$ and every $\mathcal X\subseteq S^m$ of
  relative density at least $(1+2^{1-m})/3$:
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge D(g)-O(\log n)$.
  The text says the $O(\log n)$ loss is tight up to a constant factor; §6.5, "Tightness
  of Theorem 1.7" (p. 22, text layer), shows a loss of at least
  $\log_2n-m-O(\log\log n+\log m)$ at density 1/2 for a function from Lemma 6.9 (run 2
  said "§6.5, not read", against its full read).
- **Theorem 1.8** (p. 5). For every sufficiently large even $m$ there is a balanced $g_m$
  on $n=2^{\Theta(m)}$ bits such that for every nonempty core
  $\mathcal X_0\subseteq\{0,1\}^{m\times n}$ and every integer $0\le\sigma\le m-1$, some
  $\mathcal X\subseteq\mathcal X_0$ with $|\mathcal X|\ge2^{-m+\sigma}|\mathcal X_0|$ has
  $\mathrm{CC}((U_m\diamond KW_{g_m})|_{\mathcal X\times\mathcal X})\le
  D(g_m)-m/2+\sigma+O(\log m)$. The text says this refutes the uniform formulation of
  [DM16, Conjecture 9.4].
- **Lemma 3.7** (§3.3, text layer; attributed to Valiant 1984). $Z$ finite,
  $f\colon Z\to\{0,1\}$, $\mathcal F$ a set of functions on $Z$, $0<\varepsilon\le1/2$.
  If a distribution over formulas of depth at most $d$ with AND and OR gates and leaves
  from $\mathcal F$ is correct with probability at least $1/2+\varepsilon$ at every
  $z\in Z$, then some formula of depth $d+O(\log(1/\varepsilon)+\log\log|Z|)$ with
  leaves from $\mathcal F$ is correct on all of $Z$.
- **Open problems** (§7, text layer): Question 7.1 (direct sum $\mathrm{CC}(F^k)\ge
  c\,k\,\mathrm{CC}(F)$), Question 7.2 (exponentially many instances; Conjectures 9.7 and
  9.6 of [DM16]), Question 7.3 (a corrected dense-core conjecture), and **Question 7.4** (p. 23, text
  layer): "How can lower bounds for the 1-out-of-$k$ KW game or for dense restrictions be
  used to prove lower bounds for ordinary composition $f\diamond g$?" The paper adds that
  in $\mathrm{KW}_{f\diamond g}$ the players may answer in a row where the two inner
  values are equal, while in the 1-out-of-$k$ game every pair of rows has opposite
  $g$-values; and that the proof of Theorem 1.6 tracks diagonal pairs $(X,X)$, which do
  not occur in $\mathrm{KW}_{f\diamond g}$. (Run 1 omitted Question 7.4.)

**Row for the composition table** (format of K-03b; "outer" first). Uniformity (rule 4):
all statements are about non-uniform objects (protocols, formulas); the paper states no
uniformity. $U_m\diamond\mathrm{KW}_g$ is a relation; its rows concern communication
complexity only, with no formula-depth reading (run 2 corrects run 1 on this point).

| Row | Outer | Inner | Model | Bound | Range | Source; read depth |
| --- | --- | --- | --- | --- | --- | --- |
| CKMS-1 | $U_m$ | $KW_g$, $g$ uniformly random on $n$ bits | deterministic communication of a relation; non-uniform | $\mathrm{CC}(U_m\diamond KW_g)\ge m+n-O(\log n)\ge m+D(g)-O(\log n)$ with probability $1-o(1)$ | all $m\le n^2$; $n\to\infty$ | Theorem 1.6, p. 4, statement on the page image; its proof (p. 20, from Theorem 6.6 and Lemma 6.7) read on the page image |
| CKMS-2 | $U_m$ restricted to a core | $KW_g$, every nonconstant $g$ | the same | $\mathrm{CC}((U_m\diamond KW_g)\lvert_{\mathcal X\times\mathcal X})\ge D(g)-O(\log n)$ for every $\mathcal X\subseteq S^m$ of relative density $\ge(1+2^{1-m})/3$ | every $m\ge2$ | Theorem 1.7, p. 5; proof read in the text layer (p. 17) |
| CKMS-3 | the same | a constructed balanced $g_m$, $n=2^{\Theta(m)}$ | the same | upper bound $D(g_m)-m/2+\sigma+O(\log m)$ on some subset of relative density $2^{-m+\sigma}$ of every core | $m$ large and even, $0\le\sigma\le m-1$ | Theorem 1.8, p. 5; proof read in the text layer (pp. 21 to 22) |
| CKMS-5 | $U_m$ | $KW_g$, $g$ uniformly random on $n$ bits | the same | for fixed $0<\varepsilon<1/3$, with probability $1-o(1)$: $\mathrm{CC}(U_m\diamond KW_g)\ge m+(1-3\varepsilon)n-O(\log\log n)$ | simultaneously for every $1\le m\le2^{\varepsilon n}$ | Corollary 6.8, printed p. 20; statement read on the page image; proof read (it applies Lemmas 6.5 and 6.7) |
| CKMS-4 | 1-out-of-$k$ (not a composition) | any total relation | deterministic communication; De Morgan depth for $\mathrm{agree}^k_f$ (through Remark 3.5); non-uniform | loss at most $O(\log k+\log n)$ against one instance | $1\le k\le\min(|A|,|B|)$, $|A|,|B|\le2^n$ | Theorems 1.1, 1.2, Corollary 1.3, p. 2 to 3; proofs read (pp. 10 to 13; §4.4 above) |

Further statements of §6, read on page images (printed pp. 19, 20):

- **Lemma 6.5** (p. 19). Let $n\ge4$ and $1\le M\le\sqrt{2^n}/2$. With probability at
  least $1-M2^{-\Omega(2^n/M^2)}$ (exponent checked at 220 dpi in run 2; run 1 had $M^4$) a uniformly random $g$ satisfies
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge n-3\log_2m-O(\log\log n)$
  simultaneously for every $1\le m\le M$ and every $\mathcal X\subseteq\{0,1\}^{m\times n}$
  of relative density at least $2^{1-m}$.
- **Theorem 6.6** (p. 19). With probability $1-o(1)$, a uniformly random $g$ satisfies,
  for every $1\le m\le n^2$ and every $\mathcal X$ of relative density at least
  $2^{1-m}$: $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge n-O(\log n)$.
- **Lemma 6.7** (p. 19). For nonconstant $g$, $m\ge1$, $d>0$: if every
  $\mathcal X\subseteq\{0,1\}^{m\times n}$ of density at least $2^{1-m}$ has
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\ge d$, then
  $\mathrm{CC}(U_m\diamond KW_g)\ge m-1+d$.
- After Theorem 1.6 (p. 20), the source's words: "The bound of Theorem 1.6 is tight up to
  the logarithmic term, since for every $g$ there is a natural protocol solving
  $U_m\diamond\mathrm{KW}_g$ using $m+\lceil\log_2(m+1)\rceil+\mathrm D(g)$ bits."
- **Lemma 6.10** (pp. 20 to 21, text layer). If some distribution over formulas of depth at
  most $d$ errs at each $x$ with probability at most $1/(2m)$, then every core
  $\mathcal X_0$ and every integer $0\le\sigma\le m-1$ admit a nonempty
  $\mathcal X\subseteq\mathcal X_0$ of relative density at least $2^{-m+\sigma}$ with
  $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal X})\le d+\sigma+O(\log(m+1))$.
  In the protocol Alice first sends $g^m(X)$ with $\sigma+1$ bits.
- **Lemma 6.9** (p. 20). For every integer $r\ge2$ there is a balanced total $g$ on
  $n=2^r+2r+1$ bits with $D(g)\ge3r-O(\log r)$; and for every integer $q\ge1$ there is a
  distribution over formulas $h$ of depth $2r+O(\log r+\log q)$ with
  $\Pr_h[h(x)\ne g(x)]\le2^{-q}$ for every $x$. Scout's remark: a printed case in which
  randomized formulas (two-sided, shared coins in the formula sense) are shallower than
  every deterministic formula by about $r\approx\log n$; compare the remark on shared
  coins in N29. Not a statement about one-sided coins. Its proof (p. 21, text layer)
  uses random parity tests $\mathbf 1[v_j\cdot y=v_j\cdot T(u)]$, $v_j$ uniform: the
  same device as the linear colourings of N26, claim 4, in another use (scout's
  remark).

Scout's remark: none of the main statements concerns $T_2^n$, threshold functions or
self-composition $h^{\diamond k}$. The text layer has no occurrence of "threshold" in
that sense (the one hit, p. 18 printed, is "the trivial threshold" of a density), nor of
"Pudlák".

## 6. The recursive majority of three

| Statement | Model | Source, place | Read |
| --- | --- | --- | --- |
| $L^\varepsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\varepsilon)4^h$; $Q_\varepsilon\ge(1-2\sqrt{\varepsilon(1-\varepsilon)})2^h$ | De Morgan formulas, leaves are literals, size in leaves; $L^\varepsilon$ is the size of probabilistic formulas with error $\varepsilon$ (§4.3, not read); $\varepsilon=0$ gives $L$ | LLS journal, Theorem 7.2, p. 189 [arXiv v2 Theorem 36, p. 12]; the same statement in both | page images (both versions) |
| $\mathrm{sumPI}(\mathrm{R\text{-}MAJ}_3^h)=\mathrm{maxPI}(\mathrm{R\text{-}MAJ}_3^h)=2^h$ | adversary measure | LLS journal, Lemma 7.1, p. 189 [arXiv Lemma 35]; the proof uses Khrapchenko's degree count for $\mathrm{MAJ}_3$ and Lemma 3.5 [16] | page images (both versions) |
| $\mathrm{sumPI}(f^d)\ge\mathrm{sumPI}(f)^d$ (journal Lemma 3.5, attributed to Ambainis); $\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$ (journal Corollary 3.6) | adversary measure, any Boolean $f$ | LLS journal, Lemma 3.5 and Corollary 3.6, p. 174 [arXiv Lemma 16, Corollary 17, p. 6] | page images (both versions) |
| If $L(f)\le s$ then $L(f^d)\le s^d$ (journal Proposition 7.3 [37]); $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$ (journal Proposition 7.4 [38]), from the formula $(x_1\wedge x_2)\vee((x_1\vee x_2)\wedge x_3)$ with 5 leaves | De Morgan (the formula is monotone) | LLS journal, pp. 189 to 190 [arXiv p. 12] | page images (both versions) |
| $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$ | both | Ueno, Theorem 3.1 | text layer only |
| $L_m(\mathrm{BRecMAJ}_3^2)\ge20$ | monotone only | Ueno, Theorem 6.1, pp. 692 to 694 | text layer only |
| $L_m(\mathrm{BRecMAJ}_3^h)\ge4^h+\frac{13}{36}\left(\frac83\right)^h$ for $h\ge2$ | monotone only | Ueno, Theorem 6.2, p. 694 | page image |
| $L_m(\mathrm{BRecMAJ}_3^h)\le5^h$, "as noted in [15]"; $4^h\le L(\mathrm{BRecMAJ}_3^h)$ from the adversary bound | as stated | Ueno, p. 687 | page image |
| The source's words after Theorem 6.1: "we need a much more complicated argument to look at the non-monotone case, which we do not investigate in this paper" | | Ueno, p. 694 | page image |
| $L(\mathrm{URecMAJ}_3^h)=L_m(\mathrm{URecMAJ}_3^h)=4h+1$ (unbalanced recursion) | both | Ueno, Theorem 5.1 | text layer only |

Scout's remarks. (1) Depth bounds for the $k$-fold composition (the "depth between $2k$
and $3k$" of N33 row 6) are not stated in either source read; they are not checked here.
(2) LLS: the journal version (2006) was read in run 2 for every statement of this table;
the statements agree with arXiv v2 and only the numbering differs (journal Lemma 3.5,
Corollary 3.6, Theorem 4.5, Theorem 5.1, Lemma 7.1, Theorem 7.2, Propositions 7.3, 7.4 =
arXiv Lemma 16, Corollary 17, Theorem 24, Theorem 27, Lemma 35, Theorem 36, Propositions
37, 38). The main theorem, journal Theorem 4.5 (p. 178, page image):
$\mathrm{sumPI}^2(f)\le\mathrm{maxPI}^2(f)\le C^D(R_f)\le L(f)$. (3) Ueno: the journal
version (2012) was not opened (§0); the rows are sourced with version read arXiv v1
(= STACS 2009); whether the journal's numbering or constants differ is not determined.

## 7. One row per sub-claim of N24 to N30 (rebuilt in run 2; revised in run 3)

"SR" is the search record of §4.1: Q1 to Q9, R1 to R7, L1 and A1 to A12, all queries
of both scout runs and of both audits, with the reading of the sources of §0 at the
depth given there. Every row has exactly one verdict: **found** (the claim is printed, in
the model stated), **found, as cited** (printed in a source read, credited there to a
source not read), or **no source found after a search under: SR**, or **not searched**
(with the reason). "Passages set beside it" lists printed passages without ranking them;
how each differs is in the cited section. Model: M = monotone, DM = De Morgan (negated
leaves). Uniformity: every printed statement below is about non-uniform objects, and
none states uniformity.

| Seed, sub-claim | Verdict | Source, place, statement, model; passages set beside it | Read depth |
| --- | --- | --- | --- |
| N24 def.: $a(j+k)\le a(j)+a(k)$ | found | KRW p. 196: "Clearly, $C(R_{f\circ g})\le C(R_f)+C(R_g)$"; DM, general form | page image |
| N24 def.: $\delta(T)=\lim a(k)/k=\inf a(k)/k$ exists | not searched (a standard consequence of subadditivity) | | |
| N24.1 $a_m(1)\le b+\lceil\log b\rceil$, with the protocol $P_1$ | no source found after a search under: SR | set beside it: the covering of $K_n$ by $\lceil\log_2n\rceil$ bipartite cliques by binary digits (Churchill, Nagle p. 1, credited to Rényi); Jukna Exercise 1.11 (p. 50, M, leaves, $n=2^m$) | text layer; page image |
| N24.2 $L(T)\ge n\log n$ | found | DM: NRW Corollary 3.1, p. 96, all $n$ (via Lemma 3.1 and E1 to E4, not proved there). M: Wegener Theorem 1.2, p. 237, all $n$ | page images |
| N24.2 $a(1)\ge\lceil\log L(T)\rceil$ | found | LLS journal p. 168: "It is clear that $L(f)\le2^{d(f)}$"; DM, general form | text layer |
| N24.2 $a(1)\ge b+\lceil\log b\rceil$ | no source found after a search under: SR | | |
| N24.2 $a(1)=a_m(1)=b+\lceil\log b\rceil$ | no source found after a search under: SR | | |
| N24.2 "The bound on $L$ is Krichevskii's" | found, as cited (with conflicting attributions, §1.7) | NRW pp. 92, 96; Wegener p. 236; Jukna pp. 52, 53; Radhakrishnan p. 2 | page images |
| N24.3 $a_m(k)\le k(b+\lceil\log b\rceil)$, level by level | no source found after a search under: SR | set beside it: the general subadditivity of row 1 (KRW p. 196, DM) | page image |
| N24.4 KRW's two-level example for $T_2^n$, credited to Pudlák | found | KRW p. 196: $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$, $f=g=T_2^n$; DM; no proof (§3) | page image |
| N24.4 $a_m(2)\le2b+\lceil\log b\rceil+13$ | no source found after a search under: SR | | |
| N25 (a) $L(T^{\diamond k})\ge n\,L(T^{\diamond(k-1)})$ | no source found after a search under: SR | set beside it: Gál, Tal, Trejo Nuñez §4.1 (pdf p. 9), from their Theorem 3.1 ("Let $b,m\in\mathbb N$ and $h\in B_b$ be non-constant"): $L(h\circ\mathrm{Th}_{m,k})\ge L(h)\cdot m\cdot k/\mathrm{polylog}(k,b)$ for non-constant $h$ on $b$ bits; DM; the definition of $\mathrm{Th}_{m,k}$ not read | text layer |
| N25 (a) $L(T^{\diamond k})\ge n^{k-1}L(T)\ge n^kb$ | no source found after a search under: SR | | |
| N25 (a) $a(k)\ge kb+\lceil\log b\rceil$ | no source found after a search under: SR | | |
| N25 (a) "the same holds for $L_m$" | no source found after a search under: SR | | |
| N25 (b) Khrapchenko in the degree form | no source found after a search under: SR | set beside it (§2): $|C|^2/(|A||B|)$ (Wegener Thm 8.1, p. 260, basis $U$; LLS journal Thm 5.1, p. 180, DM, partial $f$); average degrees over the full classes (Jukna p. 6, $\{\wedge,\vee,\neg\}$). The degree form follows in one line (my remark) | page images |
| N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ for $n=3$ | found | LLS journal Thm 7.2, p. 189: $L^\varepsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\varepsilon)4^h$; $\varepsilon=0$ and $2(3-1)=4$; DM | page image |
| N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ for general $n$ | no source found after a search under: SR | set beside it: LLS journal Thm 5.1 (p. 180), Lemma 3.5 (p. 174), Thm 4.5 (p. 178); their combination gives the claim (my combination, not printed) | page images |
| N25 (b) $a(k)\ge\lceil k\log(2(n-1))\rceil$, $=kb+k$ for $k\le(n-1)/2$ | no source found after a search under: SR | | |
| N25 open question | no source found after a search under: SR | | |
| N26 definitions (colourings, witness trees, systems, cost) | not searched (definitions of the seed) | | |
| N26.1 number of witness trees | not searched (elementary count) | | |
| N26.2 Lemma 26.1 | no source found after a search under: SR | set beside it: FKNN Lemma 1 (p. 5: for a fixed $S$, half of $H$ is good) | page image |
| N26.3 Lemma 26.2 | no source found after a search under: SR | set beside it: FKNN Claim 1 (p. 5); Khasin's random permutations (Wegener p. 239); the halvings of Chukhin and others Theorem 1.5 (§4.5) and of BBKW Propositions 4.5, 4.6 (§4.5); Chukhin and others Lemma 6.3 | page images; text layer |
| N26.4 linear colourings | no source found after a search under: SR | set beside it: the coordinate colourings of the separating system (Churchill, Nagle p. 1); the FKS family (NRW Lemma 2.1, p. 93; FKNN p. 5); random parity tests $v_j\cdot y$ in the proof of Lemma 6.9 of Chukhin and others (p. 21) | text layer; page images |
| N27 Theorem 27 and the protocol | no source found after a search under: SR | set beside it: §4.2 (KRW p. 196; FKNN §3; Wegener p. 239; LLS Prop. 7.3) | |
| N27 remark 1 (size $2b(24.5n)^k$; level by level $(nb)^k$) | no source found after a search under: SR | | |
| N27 remark 2 ($n$ not a power of two) | not searched (internal to the seed) | | |
| N27 remark 3 (the constant 5; $c^\ast=4.4035$) | not searched (internal to the seed) | | |
| N28.1 the two-sided bound on $a(k)$ | no source found after a search under: SR | | |
| N28.2 $\varepsilon(n)$ bounded | no source found after a search under: SR | | |
| N28.3 $\lceil\log\log n\rceil$ paid once under iteration | no source found after a search under: SR | set beside it: FKNN §3, Claim 2 and Thm 1 (p. 6), a direct sum, not a composition | page image; text layer |
| N28.4 the threshold $n>2^{64}$ in depth; $b>24.5$ in size | no source found after a search under: SR | | |
| N28.5 multiplicity | no source found after a search under: SR | | |
| N28.6 what the scheme cannot do | no source found after a search under: SR | | |
| N29 definition (one-sided coins) | no source found after a search under: SR | passages set beside it: §4.3 (FKNN Claim 1; Lemma 3.7 of Chukhin and others; Newman as cited by FKNN p. 14); §4.4 (proof of Thm 1.2 of Chukhin and others); §4.5 (proof of Thm 1.5 of Chukhin and others; BBKW Thm 4) | page images; text layer |
| N29 Lemma 29.1, left inequality $D^1\le D$ | not searched (immediate from the definition) | | |
| N29 Lemma 29.1, right inequality $D\le D^1+\log\ln|X|+2$ | no source found after a search under: SR | passages set beside it: §4.3, §4.4, §4.5, each with its table | page images; text layer |
| N29 "$|X|$ may be replaced by $|\mathcal W|$" | no source found after a search under: SR | passages set beside it: §4.3, §4.4, §4.5 | |
| N29 Corollary 29.2 (the ceiling for $h^{\diamond k}$) | no source found after a search under: SR | passages set beside it: §4.3, §4.4, §4.5; none states an analogue | |
| N29 "saves at most $\log m+2/k$ bits per level" | no source found after a search under: SR | | |
| N29 Reading (N27 as the case $h=T$) | no source found after a search under: SR | | |
| N29 Remark: shared coins, $O(\log N\log\log N)$; refinement $O(\log N)$ | no source found after a search under: SR | a search extract (Jowhari, Săglam, Tardos 2011), not read; set beside it: Chukhin and others Lemma 6.9 (random formulas, p. 20) | page image |
| N30 claim | no source found after a search under: SR | | |
| N30 one level costs $c_0+\log\frac1p+\log\ln M+2$ | no source found after a search under: SR | an instance of Lemma 29.1; passages as for N29 | |
| N30 sketch (Golomb code; union over $C^{k-1}$ paths; count of witness trees) | no source found after a search under: SR | | |
| N30 test case: the protocol with $t$-colourings, $p\ge t!/t^t$ | no source found after a search under: SR | set beside it: the partition formulas $f_\pi$ and Khasin's $O(\log n)$ random permutations, $L_m(T_k^n)=O(n\log n)$ (Wegener p. 239, M, one level, size) | page image |
| N30 test case: expected $D_m((T_t^n)^{\diamond k})\le k(\log n+O(t))+\log\log n+O(\log t)$ | no source found after a search under: SR | | |
| N30 test case: one level, $L(T_t^n)\ge t(n-t+1)$ | found, as cited | Khrapchenko 1971, as cited by Jukna Table 1.3 (p. 52, gates, $\{\wedge,\vee,\neg\}$) and Radhakrishnan p. 2 (formulas over $\{\mathrm{AND},\mathrm{OR},\mathrm{NOT}\}$) | page images |
| N30 test case: the same lower bound per level under iteration, $\log(t(n-t+1))$ | no source found after a search under: SR | | |
| N30 "one-level bounds in print (Friedman 1986; Boppana 1985; Radhakrishnan 1997) suggest $O(\log t)$" | found, as cited | the "suggest" is the seed's reading, not printed. Upper: $L_+(\mathrm{Th}^n_k)\preceq k^{6.3}n\log n$ (Friedman 1986), $\preceq k^{4.27}n\log n$ (Boppana 1986) (Jukna Table 1.4, p. 53, M, gates); $O(k^{4.3}n\log n)$ (Boppana, as cited by Radhakrishnan p. 2, M). Lower, found in print: $\lfloor k/2\rfloor n\log(\frac n{k-1})$, $2\le k\le n/2$ (Radhakrishnan p. 1, M, leaves) | page images |
| N30 general case (non-monotone kernel; the player holding value 1 vouches) | no source found after a search under: SR | passages set beside it: §4.4 (each player vouches on his own side, one level) and §4.5 (the side that vouches is fixed by a halving, one level) | page images |

## 8. Seed check

The mathematical claims of N24 to N30 have their verdict per row in §7. Here: every
sentence of N24 to N30, and of N31 items 5 and 6 and N33 rows 5 and 6 (named by items 5
and 6 of the dispatch), that says something about print or about a source.

| Seed sentence | Verdict | Where |
| --- | --- | --- |
| N24 status: claim 2 "rests on a bound stated from memory (Krichevskii 1964; not read)" | corrected: the bound is in print for De Morgan formulas, NRW Corollary 3.1 (p. 96), attributed to Krichevskii, proof via Krichevskii's Lemma 3.1 stated without proof; monotone: Wegener Theorem 1.2 (p. 237). Jukna's Table 1.3 credits only $\frac14n\log_2n$ to Krichevskii (1964) (§1.7). The original is still not read | §1 |
| N24.2 "$L(T)\ge n\log n$" | confirmed, for $L$ (DM) and for $L_m$ | NRW Cor. 3.1, p. 96; Wegener Thm 1.2, p. 237 |
| N24.2 "The bound on $L$ is Krichevskii's" | confirmed as an attribution in NRW (p. 92, p. 96) and Wegener (p. 236); the sources conflict: Jukna credits only $\frac14n\log_2n$ to Krichevskii (Table 1.3) and $n\lfloor\log_2n\rfloor$ to Lozhkin 2005; Radhakrishnan (p. 2) credits the bound with negations to "Hansel and Krichevskii". Recorded, not resolved | §1.7 |
| N24.2 "If monotone only, claim 2 and N25 (a) hold for $L_m$ and $a_m$ only" | the condition fails in print: the bound is printed for DM formulas (NRW). The restriction is not needed for want of a source | §1.8 |
| N24.4 "Karchmer, Raz and Wigderson 1995 give $T\diamond T$ as an example, credited to Pudlák" | confirmed | KRW p. 196 (journal), p. 6 of the article |
| N24.4 "in which the cost is below $2a(1)$ by about $\log\log n$" | confirmed, with qualifications (run 2; run 1 had "corrected"): $a(1)$ is De Morgan depth, the model of $R_f$; the print states $C(R_{f\circ g})\le C(R_f)+C(R_g)-\log\log n$, a gap of at least $\log\log n$, with "no example that achieves a bigger gap"; no proof, no range of $n$ | §3 |
| N25 status: "(a) uses Krichevskii's bound, (b) uses Khrapchenko's bound; both from memory" | corrected: both bounds are in print in sources read here (NRW, Wegener, Jukna for (a); Wegener Thm 8.1, LLS journal Thm 5.1 [arXiv 27] and Jukna p. 6 for (b)); the originals are not read | §1, §2 |
| N25 (b) "Khrapchenko's bound in degree form: ... then $L(f)\ge d_Ad_B$" | not found in that form; the printed form is $|C|^2/(|A||B|)$ | Wegener p. 260; LLS journal p. 180 |
| N27 status: "In print: two queries, nothing found" | not found: no source found after a search under: the search record of §4.1 (Q1 to Q9, R1 to R7, L1, A1 to A12) | §4.2 |
| N29 status: "First places to look: Newman 1991; Feder, Kushilevitz, Naor, Nisan 1995 (both memory)" | not found: FKNN's Section 3, p. 14 and the statements of its §4 to §7 contain no Lemma 29.1; Newman 1991 not opened (FKNN p. 14 cites it as $C_R(f)=O(C_{pub}(f)+\log n)$). Passages set beside N29: FKNN Claim 1 (§4.3), Chukhin and others, proofs of Theorems 1.2 and 1.5, and BBKW Theorem 4 (§4.4, §4.5); no ranking | §4.3 to §4.5 |
| N30: "The one-level bounds in print (Friedman 1986; Boppana 1985; Radhakrishnan 1997: memory) suggest $O(\log t)$ in place of $O(t)$" | the bounds are found (run 2): Jukna Table 1.4 (Friedman 1986, $k^{6.3}n\log n$; Boppana 1986, $k^{4.27}n\log n$; monotone), Radhakrishnan p. 1 ($\lfloor k/2\rfloor n\log\frac n{k-1}$, monotone) and p. 2 (Boppana, $O(k^{4.3}n\log n)$, as cited). The year of Boppana is 1986 in Jukna, 1985 in the seed. That they "suggest $O(\log t)$" is not printed; it is the seed's reading | §1.5, §1.6, §7 |
| N31.5 "size at most $5^k$" | confirmed | LLS journal Prop. 7.4, p. 190 [arXiv Prop. 38, p. 12]; Ueno p. 687 ($L_m\le5^h$, "as noted in [15]") |
| N31.5 "at least $4^k$ by the adversary bound, which is multiplicative under composition (Laplante, Lee, Szegedy 2006)" | confirmed in the journal version (run 2) and in arXiv v2: journal Thm 7.2 [36] ($L^\varepsilon\ge(1-2\varepsilon)4^h$, DM), Lemma 3.5 and Cor. 3.6 [16, 17] ($\mathrm{sumPI}(f^d)=\mathrm{sumPI}(f)^d$) | LLS journal pp. 174, 189 |
| N31.5 "a monotone lower bound slightly above $4^k$, with $20\le L_m$ for $k=2$, by a linear-programming method (Ueno 2009; journal version 2012)" | confirmed in arXiv v1 (= STACS 2009); sourced with that version read; journal not opened (§0): Thm 6.1 $L_m(\mathrm{BRecMAJ}_3^2)\ge20$ (text layer), Thm 6.2 $L_m(\mathrm{BRecMAJ}_3^h)\ge4^h+\frac{13}{36}(\frac83)^h$, $h\ge2$; monotone only | Ueno pp. 692 to 694 |
| N31.5 "The exact base seems to be open" | not found stated in these words; Ueno p. 687 calls "seeking the true bound of the monotone formula size of $\mathrm{BRecMAJ}_3^h$" "a very interesting research question" | Ueno p. 687 |
| N31.6 CKMS "choosing one of $k$ instances to solve saves at most $O(\log k+\log n)$ bits, for communication and for formula depth" | confirmed, with hypotheses: $F$ total, $|A|,|B|\le2^n$, $1\le k\le\min(|A|,|B|)$; for depth, partial $f$ with $|f^{-1}(0)|,|f^{-1}(1)|\ge k$ | Thm 1.1, Cor. 1.3, pp. 2 to 3 |
| N31.6 "this proves conjectures of Dinur and Meir (2016)" | confirmed as the paper's claim, with a range: for $k\le2^{\mathrm{polylog}(n)}$ (p. 2, p. 3, §7: Conjectures 9.7 and 9.6 of [DM16]) | pp. 2, 3, §7 |
| N31.6 "and improves a square-root bound of Feder and others (1995)" | confirmed: p. 2, "$\mathrm{CC}(F)\le O((\mathrm{CC}(\mathrm{choose}^k_F)+\log n)^2)$ [FKNN95]" | p. 2 |
| N31.6 "and there are bounds for $U_m\diamond\mathrm{KW}_g$ that improve Wu (2023)" | confirmed: Thm 1.6, random $g$, all $m\le n^2$, probability $1-o(1)$ | p. 4 |
| N31.6 "It is not in the composition table (K-03a, K-03b)" | confirmed: a search of both sheets for "Chukhin", "2611" and "one of many" finds one line (K-03b, line 884), and it concerns another paper, arXiv 2410.10189. Rows CKMS-1 to CKMS-4 are given in §5 | |
| N33 row 5, "two levels: Karchmer, Raz, Wigderson 1995, p. 6, credited to Pudlák" | confirmed | KRW p. 196 |
| N33 row 6, "size 5" (one level) | confirmed: Ueno Thm 3.1 $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$ (text layer); the 5-leaf formula in LLS journal p. 190 | |
| N33 row 6, "size between $4^k$ and $5^k$" | confirmed (rows above) | |
| N33 row 6, "3" (one level, depth) and "depth between $2k$ and $3k$" | not found in the sources read | |
| N33, mixed compositions: "$m+n-O(\log n)$ by the abstract of Chukhin and others 2026" | confirmed in the full text, with hypotheses: Thm 1.6 | p. 4 |

## 9. Abstract against full text

- **Chukhin and others 2026.** The abstract says "for every Boolean function $F$ on
  $n$-bit inputs and every $k\le2^n$". Theorem 1.1 needs $F$ total,
  $|A|,|B|\le2^n$ and $1\le k\le\min\{|A|,|B|\}$. The abstract says the core bound holds
  for "any half of $S^m$"; Theorem 1.7 has relative density at least
  $(1+2^{1-m})/3$, $m\ge2$, which is at most $\frac12$ (scout's arithmetic), so the full
  text is the stronger statement. The abstract's "$m+n-O(\log n)$" holds in Theorem 1.6
  for a uniformly random $g$, with probability $1-o(1)$ as $n\to\infty$, for all
  $m\le n^2$. The abstract's "any $2^{1-m}$ fraction ... when $m\le n^2$" is Theorem 6.6
  (p. 19, page image; run 1 said "not read" here although §5 listed it as read): with
  probability $1-o(1)$, for every $1\le m\le n^2$ and every $\mathcal X$ of relative
  density at least $2^{1-m}$, $\mathrm{CC}((U_m\diamond KW_g)|_{\mathcal X\times\mathcal
  X})\ge n-O(\log n)$. The abstract says "this holds even for $S=\{0,1\}^n$"; the
  theorem's bound is $n-O(\log n)$, and $D(g)\le n+O(\log n)$ (p. 20) links the two.
- **Ueno.** The abstract (text layer) speaks of "monotone formula size lower bounds of
  balanced recursive ternary majority functions"; the full text states them for $L_m$
  only and says the non-monotone case is not investigated (p. 694).
- **NRW.** The abstract claims "superlinear lower bounds on the formula size of threshold
  and other simple Boolean functions". The full text states Corollary 3.1 for DM formulas
  with a proof that uses Lemma 3.1, attributed to Krichevskii and not proved there.
- **FKNN.** The abstract's partial function with $\Theta(\log n)$ and amortized $O(1)$ is
  Theorem 1 (p. 6, text layer). The abstract's general lower bound
  $\Omega(\sqrt{C(f)}-\log n)$ (Corollary 8) was not read.
- **LLS.** The abstract was not compared (runs 1 and 2).

## 10. Not verified

- Krichevskii 1964 and Hansel 1964 were not opened. The De Morgan bound is sourced only
  through NRW, whose proof rests on Lemma 3.1 (stated and attributed, not proved) and on
  the graph-entropy properties E1 to E4 (cited to Körner and others, not proved), and
  through Jukna's tables (Lozhkin 2005, not read). Wherever §1 and §7 say "DM", this
  applies. The attributions conflict (§1.7).
- NRW is a scan without a text layer; pp. 91 to 96 were read on page images at 90 to 300
  dpi; pp. 97 to 99, including the reference list, were not read by me. The identity of
  NRW's [21] with Krichevskii 1964 rests on the audit's reading of p. 99.
- Bollobás, Scott (the exact $h(n,2)$): not opened; read only as cited by Churchill,
  Nagle in a text layer that drops the exponent of $2^p$; the expression with $2^p$ is
  printed in Jukna's Table 1.4 for $S_+$, a different measure.
- Churchill, Nagle: §1 in the text layer only; the journal version not opened.
- Jukna: Tables 1.3 and 1.4, Exercises 1.11, 1.12, pp. 6, 13, 19, 20, 51 on page
  images; p. 31 and the end of p. 5 in the text layer. The tables count gates over
  $\{\wedge,\vee,\neg\}$ (p. 51; run 2 said this was not stated). Sect. 6.8 and Sect. 6.12
  are not open. Lozhkin 2005 not read.
- Radhakrishnan 1997: pp. 1 to 2 of an author copy (Wayback); whether it equals the
  journal text is not determined; the rest not read.
- LLS: the definition of formula size (journal p. 167; arXiv p. 3) in the text layer
  only. The CCC 2005 version not opened.
- Ueno: Theorems 3.1, 5.1, 6.1 in the text layer only; the journal version not opened.
- Chukhin and others: read in full, partly on page images and partly in the text layer
  (§0). Their proofs were read, not checked. Constants hidden in $O(\cdot)$ are not
  stated in the source.
- FKNN: pp. 4 and 5 on page images; p. 6 (Claim 2, Theorem 1) and p. 14 in the text
  layer; the statements of §4 to §7 skimmed in the text layer; their proofs not read. The FOCS 1991 and SICOMP versions not opened.
- Gál, Tal, Trejo Nuñez §4.1: text layer only; the definition of $\mathrm{Th}_{m,k}$ not
  read.
- KRW: p. 196 on the page image; the reference [17] taken from sheet K-10.
- Wegener: pp. 235 to 239 and 258 to 260 on page images. Corollary 1.1's proof and §8.8
  beyond p. 260 not read.
- Search extracts, not sourced: Jowhari, Săglam, Tardos.
- Every "scout's remark" and "scout's reading" above is mine and unaudited, in
  particular: the degree form as a one-line consequence (§2); the reading of FKNN's
  function for $t=2$ as the threshold-2 game (§4.2); the term-by-term comparison of
  §4.4; the combination of LLS statements for N25 (b) (§7); the combination for the exact
  value of $L(T_2^n)$ and $L_m(T_2^n)$ (§1.8).
- Run 3: Chukhin and others §4 (pp. 9 to 10) on page images. BBKW: Theorem 4 of the
  ICALP author copy on the page image; its definitions (p. 4) and the journal author copy
  (Theorem 4.3, Propositions 4.5, 4.6 with proofs) in the text layer only; whether the
  ICALP author copy equals the LNCS text, and the journal author copy the journal, is not
  determined; the publisher versions are not opened (OpenAlex: closed). Jukna pp. 19 and
  51 on page images (run 3).
- The reading of the proof of Theorem 1.5 through the KW game (§4.5) is mine (the second
  audit gives the same reading); the proof in print names no player.
- A guessed DOI for Bollobás, Scott resolved to another paper and was discarded (§0).
