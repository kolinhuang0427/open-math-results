# Foucaud & Klasing (2017) — Single-Exponential FPT Algorithm for Detection Pair on Trees

- **Status:** reported
- **Reported (UTC):** 2026-12-29T03:56:23Z
- **Outcome:** proved
- **Age:** `9.24y` (VoR published Oct. 2017 / OJS `2017-10-01`; submitted Jan. 2016, `10.99y`; `arXiv:1601.05003v2`)
- **Source:** Florent Foucaud and Ralf Klasing, *"Parameterized and approximation complexity of the detection pair problem in graphs"*, *Journal of Graph Algorithms and Applications* (*JGAA*) **21**(6):1039–1056 (Regular paper; communicated by G. J. Woeginger; submitted Jan. 2016; reviewed Mar. 2017; revised May 2017; accepted/final Sep. 2017; published Oct. 2017; OJS landing `DC.Date.modified` 2024-03-16), §6 (*Conclusion*), p. 1054 (PDF p. 16).
- **Owner:** scout-1
- **Updated:** 2026-12-27T19:53:51Z
- **Identifiers:** `doi:10.7155/jgaa.00449`, `jgaa:paper449`, `arXiv:1601.05003v2`, `ISSN 1526-1719`

> **Disclaimer:** The proof in `PROOF.md` is **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying pure-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal theorem.

## Source Verification & Metadata

- **VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper449/2508` (`18` pp. == printed pp. `1039–1056`, `504,571` B, SHA-256 `1f24e8bf176f7edd3bc03017464cb8a015aca189fb6ee732827114b7b7f266e4`; text extraction `49,082` UTF-8 B / `48,354` chars).
- **Preprint PDF:** `arXiv:1601.05003v2` (`13` pp., `274,843` B, SHA-256 `f993ec1dc18dd8ec651325f2ea9bdc42f37e19e381e2bb5b6a00a4c58f2d838d`; `[v1, v2]` only, labels the bottleneck `Lemma 13` vs VoR `Lemma 6`).
- **Date & license metadata:** PDF p. 1 lists Submitted: January 2016, Reviewed: March 2017, Revised: May 2017, Accepted: September 2017, Final: September 2017, Published: October 2017, with no copyright or Creative Commons footer on PDF p. 1. The OJS landing page (`https://jgaa.info/index.php/jgaa/article/view/paper449`, `30,579` B) lists `DC.Date.dateSubmitted = 2016-01-01`, `DC.Date.created = DC.Date.issued = 2017-10-01`, `DC.Date.modified = 2024-03-16`, `Copyright (c) 2017 Florent Foucaud, Ralf Klasing`, and Creative Commons Attribution 4.0 International (`CC BY 4.0`).
- **Errata:** `0` errata, corrigenda, retractions, or withdrawal notices on the OJS landing page.
- **Referenced paper `[12]`:** Finbow, Hartnell, and Young, *"The complexity of monitoring a network with both watchers and listeners"*, later published in *J. Combin. Math. Combin. Comput.* (*JCMCC*) **116**:233–244 (2020).

## Verbatim Open Problem

From §6 (*Conclusion*), p. 1054 (PDF p. 16):

> As a second question, can the factor $2^{O(k \log k)}$ in our FPT algorithm for Detection Pair be improved to single-exponential FPT time $2^{O(k)}$ (or even sub-exponential time $2^{o(k)}$)? For this, the bottleneck is our use of Lemma 6 in the preliminary phase and in Phase 3 of the algorithm, during which we search through all possible subsets of size $k$ of some sets of size $O(k^2)$ and $O(k^3)$, respectively. Moreover, it is perhaps possible to obtain a linear running-time (in terms of $n$) by reducing the running-time of the preliminary phase.

*(Problem definition from §1, pp. 1040–1041: a detection pair of a graph $G$ is a pair $(W, L)$ with $W, L \subseteq V(G)$ — watchers and listeners, not required to be disjoint — of size $\|(W, L)\| = |W| + |L|$, such that every pair of distinct vertices outside $N_G[W]$ is separated by some $l \in L$, i.e., $d_G(u, l) \neq d_G(v, l)$. `Detection Pair` asks whether there exists a detection pair of size at most $k$.)*

## Summary of Complete Proof (`PROOF.md`)

**Answer: YES for single-exponential FPT time $2^{O(k)}$.** There is an exact algorithm solving `Detection Pair` on any tree $T$ of order $n$ with parameter $k$ in time $O(27^k n^2 + 110592^k n) = 2^{O(k)} n^2$ in the standard word-RAM model (with at most an extra $O(k)$ factor for bitmask word operations and random-access addressing of the $3 \cdot 2^m$-entry array on an $\Omega(\log n)$-bit word RAM, still $2^{O(k)} n^2$, returning `YES` immediately when $k \ge n$), improving the $2^{O(k \log k)} n^2$ bound of Foucaud–Klasing (2017, Theorem 5).

1. **Lemma 1 (Depth-Bitmask Tree DP):** Given any rooted tree $(H, r)$, pre-selected watchers $W_0$, pre-dominated set $D_0 \supseteq N_H[W_0]$, and budget $b \ge 0$, let $S_{2+}$ be the set of depths $i \ge 1$ containing at least $2$ vertices of $V(H) \setminus (\{r\} \cup D_0)$, with $m := |S_{2+}|$. Because each watcher covers at most $3$ consecutive depths, feasibility forces $m \le 3b$. A flat-array bottom-up tree DP indexed by vertex state $s \in \{0, 1, 2\}$ and bitmask $M \subseteq S_{2+}$ (tracking layers with exactly $1$ undominated vertex in $H_u \setminus \{u\}$) using disjoint-submask merging computes the exact minimum $|W_{\mathrm{new}} \subseteq V(H) \setminus W_0|$ (capped at $b + 1$) in time $O(3^m |V(H)|) \le O(27^b |V(H)|)$, eliminating **both** Lemma 6 subset-enumeration bottlenecks without needing the $63k^2 / 63k^3$ candidate sets.
2. **Case 0 ($|L| = 0$):** Exact $O(n)$ tree DP for leaving at most $1$ vertex of $T$ undominated.
3. **Case 1 ($|L| = 1$):** Try each listener $v \in V(T)$ and call Lemma 1 on $(T, v)$ with $b = k - 1$: total time $O(27^k n^2)$.
4. **Case 2 ($|L| \ge 2$):** Uses Phase 1 (Foucaud–Klasing Lemma 3 on $B_{2+}$, $\le 4^k$ branches) and Phase 2 (with inner-vertex $V^*(L)$ definition, $|L_i| \le 1$, `v ∉ L_i` in step (ii), preprocessing of step-(ii) leaves and endpoint single legs, and retaining every tree root $x \in X(L_i)$ in `key_vs` so $x$ is never internal to a thread — giving $|L(\tilde{\mathcal{F}})| \le 2k$ and $< 5k$ marked threads, hence $\le 4^{5k} = 1024^k$ listener sets $L_j$ per branch). In Phase 3, deleting $T^*(L_i \cup L_j)$ yields independent rooted subtrees $\{T'_x : x \in X(L)\}$ with $\sum_x |V(T'_x)| \le n$ and $\sum_x \lceil m_x / 3 \rceil \le k_W \implies \sum_x m_x \le 3 k_W$; sequential calls to Lemma 1 run in $\sum_x O(3^{m_x} |V(T'_x)|) \le O(27^{k_W} n)$. Total Case 2 time: $O(4^k \cdot 1024^k \cdot 27^k \cdot n) = O(110592^k n)$.

**Explicit non-claims:** We do **not** settle whether sub-exponential FPT time $2^{o(k)} n^{O(1)}$ is possible, do **not** reduce the $n^2$ factor in the $|L| = 1$ preliminary phase to $O(n)$, and do **not** address the separate PTAS / outerplanar / series-parallel / planar questions in §6.

## Prior-Art Search & Dedup Summary

- **Local dedup:** `0` sibling targets across `targets/*/TARGET.md` (`3,676` files) and `RESULTS.md` for `1601.05003`, `jgaa.00449`, `paper449`, `detection pair`, and `Foucaud.*Klasing`.
- **Keyword hits (`KW_HITS`):** `0` lines across `0/968` files (`detection pair = 0`).
- **Citation & registry coverage:** `OCv2 = 0`, `S2 = 1` (D. Kelley 2016 *SIGACT News* TR column `doi:10.1145/2902945.2902954`, closed summary only), `HAL = 1` (self `5352301`), `DataCite = 2` (self plus unrelated `2406.09410`), `GitHub = 3` (unrelated), `isitsolved = 0` relevant, `lefttosolve = 0` relevant, `hexagonmath = 0` relevant, `0` OA non-self citers exist, and `11` cross-terminology web queries (`0` prior single-exponential FPT algorithms). Unretrieved residuals: `10.1145/2902945.2902954` and *JCMCC* **116**:233–244 (2020) `[12]`.

## Finite Sanity Verification (`verify.py`)

- **File:** `verify.py` (`847` L, `30,054` B, SHA-256 `f547723a03d0d66887059759cfbdef56afd25664cea96dda82cdc108f7a8893d`).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/foucaud-klasing-jgaa449-detpair-single-exp/verify.py` (exit `0`, pure-integer finite sanity check only):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=7471
JGAA449_PUSH_OK dp_checked=80 trees_ok=200 tight_ok=4 reg_ok=5 phase3_hits=1 max_leaves=5 max_threads=6 const_base=110592 ALL_CHECKS_PASSED
real 0.08
user 0.07
sys 0.00
```
