---
source: "Gerhard J. Woeginger, 'Core stability in hedonic coalition formation', arXiv:1212.2236v1 / SOFSEM 2013 (LNCS 7741, pp. 33-50), DOI 10.1007/978-3-642-35843-2_4, Section 4 Open Problem 4.7 (open:graph.2)"
status: reported
owner: attack1b
updated: 2026-12-12T06:57:30Z
identifiers: ["arXiv:1212.2236", "DOI:10.1007/978-3-642-35843-2_4", "DOI:10.1007/s10472-015-9461-y", "WSPE", "Theta_2^p"]
---

# Woeginger (2012/2013) Open Problem 4.7: Exact $\Theta_2^p$-Completeness of Wonderfully Stable Partition Existence (`WSPE`)

## Exact Primary-Source Statement

From Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS 7741, pp. 33–50, `DOI:10.1007/978-3-642-35843-2_4`), cached verbatim at `tools/.arxiv_cache/eprint/1212.2236/main.tex`, **Section 4** (ll. 578–591):

> *"For an undirected graph $G$ and a vertex $v \in G$, we let $\omega_G(v)$ denote the size of the largest clique that contains $v$. A partition of the vertices is called **wonderfully stable**, if every vertex $v$ ends up in a coalition of size $\omega_G(v)$. In the enemy-oriented scenario, a wonderfully stable partition puts every player into his most preferred coalition.*
>
> ***Open Problem 4.7 ($\ast\ast$):** Pinpoint the computational complexity of deciding whether a given undirected graph has a wonderfully stable partition."*

(Woeginger proved `WSPE` $\in \Theta_2^p$ and noted `NP`-hardness; Rey, Rothe, Schadrack, and Schend, *AMAI* **77**(3–4):317–333, 2016, raised the lower bound to `DP`-hardness and showed `coDP`-hardness suffices for $\Theta_2^p$-completeness; confirmed still open in Chen–Hatschka–Simola, *Computer Science Review* Aug 2026, `arXiv:2410.14078`, ll. 1659–1662.)

## Resolution Summary (`PROOF.md`)

**`WSPE` is $\Theta_2^p$-complete** under deterministic polynomial-time many-one reductions:
1. **Upper bound (Proposition 1):** `WSPE` $\in \Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]} = \mathsf{P}_{||}^{\mathsf{NP}}$ via binary search on $S^*(G) = \sum_{v \in V} \omega_G(v)$ plus one `NP` clique-partition query (self-contained proof of Woeginger's upper bound).
2. **Blown-up 3-coloring graph $H_2(G_0)$ (Lemma 1):** On $6n$ vertices $V_0 \times \{0, 1, 2\} \times \{0, 1\}$, cyclic color shifts partition $H_2(G_0)$ into $3$ disjoint $2n$-cliques (forcing $\omega_{H_2(G_0)}(x) = 2n$ for *every* vertex $x$) when $G_0 \in \mathsf{3\text{-}COL}$, while $\omega(H_2(G_0)) \le 2n - 2$ when $G_0 \notin \mathsf{3\text{-}COL}$.
3. **Exact biconditional gadget $\mathrm{Eq}(G_1, G_2)$ (Lemma 2):** On $6nk(k + 1) = O(n^3)$ vertices ($k = 2n - 1 \ge 3$), linking $1$ socketed copy of $H_2(G_1)$ and $k - 1$ socketed copies of $H_2(G_2)$ through $6n$ bridge $k$-cliques $B_i$ yields an all-or-nothing lock such that
   $$\mathrm{Eq}(G_1, G_2) \in \mathsf{WSPE} \;\iff\; \bigl(G_1 \in \mathsf{3\text{-}COL} \;\longleftrightarrow\; G_2 \in \mathsf{3\text{-}COL}\bigr).$$
   In particular (Corollary 1), $\mathrm{Eq}(A, A \sqcup B) \in \mathsf{WSPE} \iff (A \notin \mathsf{3\text{-}COL}) \lor (B \in \mathsf{3\text{-}COL})$, giving unconditional `coDP`-hardness directly (as well as `NP`-hardness via $\mathrm{Eq}(G_1, K_3)$ and `coNP`-hardness via $\mathrm{Eq}(G_1, K_4)$).
4. **Full $\Theta_2^p$-completeness (Theorem 1):** Disjoint union $G(z) = \mathrm{Eq}(x_1, K_3) \sqcup \bigsqcup_{j=1}^{m-1} \mathrm{Eq}(x_{2j}, x_{2j+1}) \sqcup \mathrm{Eq}(x_{2m}, K_4)$ implements Wagner's odd-parity criterion, combined with a self-contained proof reducing any $L \in \mathsf{P}^{\mathsf{NP}[\log]}$ via the lexicographically largest valid oracle transcript $w^*$ and acceptance-transition extraction.

## Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/verify.py` -> **`PASS`** (AST `FLOATS: [], DIVS: [], KW: []`):
- **Test 1 (Lemma 1):** Exhaustive exact Bron–Kerbosch verification of $H_2(G_0)$ across all `64` labeled graphs on $n = 4$ plus `6` graphs on $n = 5, 6$ (including the $K_4$-free $4$-chromatic wheel $W_5$).
- **Test 2 (Lemma 2):** **100% opaque** full-graph Bron–Kerbosch maximal-clique enumeration + Z3 exact-cover WSPE solver on ALL `8/8` literal `Eq(G_1, G_2)` graphs covering all 4 truth combinations `(T,T), (T,F), (F,T), (F,F)` at $n = 4$ (`1,344` vertices) and $n = 5$ (`2,700` vertices), plus verification of the explicit proof partitions.
- **Test 3 (Corollary 1 & Theorem 1):** Literal opaque WSPE verification of unconditional `coDP` (`Eq(A, A ⊔ B)`) and all `8` literal full-graph monotone parity chains $G(x_1, \dots, x_{2m})$ for $m = 1, 2$ (up to `4,032` vertices, all $s = 0..2m$).
- **Test 4 (Self-contained $\mathsf{P}^{\mathsf{NP}[\log]}$ reduction):** `580` adaptive oracle-tree / acceptance-table tests ($q = 1, 2, 3$) verifying the lex-max transcript lemma and alternating-transition parity identity.
- **Test 5 (Proposition 1 upper bound):** Exact $O(\log n)$-query Woeginger binary-search algorithm verified 100% identical to opaque `WSPE` across all `64` $n = 4$ graphs plus `P_3, C_4, C_5`.

## Explicit Non-Claims

We do **not** claim anything about Open Problem 4.6 (`SCSE`, strict core stability existence in enemy-oriented hedonic games), Open Problem 4.3 (friend-oriented core verification, already settled in AAMAS 2023), or Open Problem 5.3 (interval anonymous hedonic games).

## Gate 1 Novelty Summary (`notes/novelty-gate1.md`)

- **Clear (`0` prior proofs):** Verified `1212.2236/main.tex` verbatim, Anja Rey's 2016 PhD thesis (`phd-rey.pdf`) verbatim, ALL `19/19` Semantic Scholar citers and `6/6` OpenCitations citers of Rey et al. (*AMAI* 2016, `10.1007/s10472-015-9461-y`), including **Chen–Hatschka–Simola (*Computer Science Review*, Aug 2026, `arXiv:2410.14078` ll. 1659–1662)** confirming `WSPE` still open between `DP`-hard and $\Theta_2^p$, plus `2502.13703`, `2203.09655`, Guttmann (Oct 2026 TU Wien thesis), Rothe's Düsseldorf publication list through Nov 2026, `isitsolved`, `novelty_grep` (`461` files), arXiv API, and 19 web queries. Gate 2 priorities flagged in `notes/novelty-gate1.md` (retry `gh search code "wonderfully stable"` after 502; check full Woeginger *SOFSEM 2013* citers and Kerkmann 2022 / Schlueter 2021 theses).
