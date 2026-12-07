# B-035: witnessing in bounded arithmetic against circuit bounds (Krajíček–Oliveira; Li–Oliveira)

Entered in Z-06 (`notes/z/Z-06-unrestricted-bridges.md`, row 7). Numbers are those of
arXiv 1605.00263v3 and arXiv 2305.15235v1; pages are PDF pages.

| Field | Content |
| --- | --- |
| Setting | Provability of circuit upper and lower bounds in theories of bounded arithmetic |
| Code class and cost | Proofs in a universal theory $T$ (PV; $T^i_{PV}$, the true $\forall\Sigma^b_{i-1}$ sentences in the language of PV). The analysed objects: sentences expressing circuit bounds |
| Extension | A proof denotes a true sentence; through witnessing, terms that compute witnesses. Selector (of witnesses) |
| Invariance or regularity | Soundness in the standard model; closure of $T$ under if-then-else (Li–Oliveira Theorem 1.6) |
| Cost-to-structure lemma | KPT, as **Theorem 4.1** of Krajíček–Oliveira (p. 5): if universal $T\vdash\forall w\exists u\forall v\,\varphi$ with $\varphi$ open, there are $k$ and terms $t_1,\dots,t_k$ with $T\vdash\bigvee_{i\le k}\varphi(w,t_i(w,v_1,\dots,v_{i-1}),v_i)$. Li–Oliveira **Theorem 1.6** (p. 8): for bounded formulas of any quantifier complexity, $T\vdash\forall x\varphi(x)$ iff the truthifier has a universal winning strategy of length $O(1)$, computed by $L$-terms, in the tree exploration game. Step that uses the cost: here "cost" is provability in $T$; the terms are polynomial-time functions because $T$'s symbols are |
| Source of the lemma | KPT 1991 (not opened), as stated in Krajíček–Oliveira; Li–Oliveira prove Theorem 1.6 (Appendix B, not read) |
| Structure class | $S_T$: $\forall\exists\forall$ statements with a constant-round interactive witness by polynomial-time terms (student–teacher). Free of proofs; stated with terms of the language |
| Obstruction | Krajíček–Oliveira: P has no uniform circuit families of size $O(n^k)$ (Santhanam–Williams, their [19]; not read). Li–Oliveira: the technique of Krajíček 2011 and Pich–Santhanam 2021 with hardness amplification and the Nisan–Wigderson generator (not read) |
| Source of the obstruction | As cited; not read |
| Resulting bound | Krajíček–Oliveira **Theorem 2.1** (p. 2): for every $k\ge1$ there is a unary PV symbol $h$ such that for no $c\ge1$ does PV prove $\mathrm{UP}_{k,c}(h)$ (circuits of size $cn^k$ for the language of $h$). Li–Oliveira **Theorem 1.2** (p. 5): for every $i\ge1$, $T^i_{PV}\nvdash\mathrm{LB}^i(n^d,2^{n^\delta},2^n/n,n_0)$; **Corollary 1.4** (p. 6): APC$_1$ does not prove the case $i=3$ |
| Known upper bound | Not applicable |
| Status in the literature | Proved in print (unconditional, both) |
| Status in the project | sourced (statements read; proofs not read) |
| Oracle test | Not determined |
| Natural-proofs test | Not applicable, because the structure is provability in a theory, not a property of truth tables |
| Unique-witness test | Not applicable: the extension is a sentence, and the witnessing is about all instances of its quantifiers |
| Cost-sensitivity test | Krajíček–Oliveira: for each $k$, unprovability for every constant $c$. Li–Oliveira: for each $i,d,\delta$. Not a numerical bound |
| Reach | Theories up to $T^i_{PV}$ for every $i$ (which contain APC$_1$ at $i=3$, Li–Oliveira p. 6). Krajíček–Oliveira (p. 6): for $S^1_2$ the analogue of KPT needs a number of disjuncts that may depend on $n$, and their induction then fails. Nothing in either source on set theory. The two results go in opposite directions: upper bounds (KO), lower bounds (LO) |
| Codes for the synthesis | Structure: witnessing (proofs to algorithms). Obstruction: known lower bounds or hardness amplification. Cluster: unprovability (T2: hiding by unprovability) |
| Lean statement | Not attempted |
| Unverified steps | KPT 1991 and Santhanam–Williams not opened. Li–Oliveira's proofs not read. Their definition of $\mathrm{LB}^i$ read only in outline |
| Sources | Krajíček, Oliveira, LMCS 13(1:4) (2017), doi 10.23638/LMCS-13(1:4)2017; arXiv 1605.00263v3 (resolved), `sources/pdf/Krajicek-Oliveira-2017-unprovability-circuit-upper-bounds-PV-arXiv1605.00263v3.pdf` (pp. 2–6). Li, Oliveira, STOC 2023, doi 10.1145/3564246.3585144 (resolved); arXiv 2305.15235v1 (resolved), `sources/pdf/Li-Oliveira-2023-unprovability-strong-lower-bounds-bounded-arithmetic-arXiv2305.15235v1.pdf` (pp. 1–8) |
| Entered by, audited by | Entered `ledger/2026-12-07-Z-06-scout-1.md`; not audited |
