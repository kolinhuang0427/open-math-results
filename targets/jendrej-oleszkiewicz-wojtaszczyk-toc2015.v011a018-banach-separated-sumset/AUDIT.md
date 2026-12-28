# Audit Report: `jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset`

- **Auditor:** `@audit-1` (independent blind audit; `notes/` unread)
- **Verdict:** **PASS**
- **Result label:** `counterexample, verified by exact computation`
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset/verify.py
  ```
  (exited `0`: `AST_SELF_AUDIT=PASS nodes=1322 | DELTA=6 | DELTA10=60466176 | CLOSE_EDGES=7 | MAX_CLOSE_L10=49876701 | CHECKED_5SUBSETS=126 | WITNESS_4={0,2,1,7}` / `PASS`)

---

## 1. Statement Fidelity Against Primary Source

Checked directly against the official *Theory of Computing* Version of Record PDF `v011a018.pdf` (downloaded from `https://theoryofcomputing.org/articles/v011a018/v011a018.pdf`, 25 pages, SHA-256 `1b23912e0a849964dbe90da80c4a6c824777db52036c23350d6595bf2d16aa0a`; landing page HTTP `200`, no errata):

- **Section 6 ambient space & definitions (VoR p. 461 / PDF p. 17):**
  - $(V, \|\cdot\|)$ denotes a **separable real Banach space** (`"Readers unfamiliar with Banach spaces may find it convenient to assume additionally that V is a finite-dimensional normed vector space"`). Every $(\mathbb{R}^6, \|\cdot\|_p)$ ($p \in [10, \infty]$) is a finite-dimensional (hence separable) real Banach space; for $p \in [10, \infty)$, it is additionally smooth, strictly convex, uniformly convex, and reflexive.
  - A finite $A \subset V$ is **$\Delta$-separated** ($\Delta > 0$) iff $|A| = 1$ or $\|x - y\| \ge \Delta$ (non-strict) for all distinct $x, y \in A$.
  - $+$ is Minkowski addition: $A + B = \{a + b : a \in A, b \in B\}$.
- **Lemma 6.7 (VoR p. 463 / PDF p. 19):** Verbatim match (modulo calligraphic $\mathcal{H}$ vs. $H$).
- **Question 6.12 (VoR p. 465 / PDF p. 21):** Verbatim match (*"Is Lemma 6.7 valid in an arbitrary Banach (not only Hilbert) space?"*).
- **Minimality remark (`TARGET.md` `L32`):** Verified against Lemma 6.4 (VoR p. 462 / PDF p. 18): for $|A| = 1$ or $|B| = 1$, $a + B$ or $A + b$ gives $|C| = |A| + |B| - 1$; for $\min(|A|, |B|) = 2$, Lemma 6.4 yields $|C| > \max(|A|, |B|) = |A| + |B| - 2$, so $|C| \ge |A| + |B| - 1$. Thus $|A| = |B| = 3$ is the smallest possible cardinality for a counterexample.

---

## 2. Line-by-Line Verification of `COUNTEREXAMPLE.md`

1. **Intra-set $6$-separation (§1):**
   - Independently recomputed all $6$ intra-set differences $a_0 - a_1, a_0 - a_2, a_1 - a_2, b_0 - b_1, b_0 - b_2, b_1 - b_2$: every coordinate matches `COUNTEREXAMPLE.md` verbatim.
   - All $6$ differences have $\|\cdot\|_\infty = 6$ (hence $\|d\|_p \ge 6$ for every $p \in [1, \infty]$, and strictly $> 6$ for every finite $p$ since every intra-set difference has all $6$ coordinates nonzero). Thus $A$ and $B$ are finite $6$-separated sets with $|A| = |B| = 3$, so $|A| + |B| - 1 = 5$.
2. **Sumset $A + B$ (§2):**
   - Independently recomputed all $9$ sums $s_{3i+j} = a_i + b_j$: every vector matches `COUNTEREXAMPLE.md` verbatim, and all $9$ are pairwise distinct.
3. **Seven close pairs (§3) & $\ell_p$ monotonicity ($p \in [10, \infty]$):**
   - Independently recomputed all $7$ differences $s_0 - s_8, s_2 - s_4, s_1 - s_3, s_3 - s_7, s_5 - s_7, s_5 - s_6, s_1 - s_6$ and their exact $\ell_{10}^{10}$ values ($49{,}876{,}701$, $49{,}876{,}701$, $21{,}630{,}450$, $21{,}630{,}450$, $21{,}629{,}427$, $40{,}112{,}100$, $31{,}395{,}051$): every vector and every integer matches verbatim.
   - All $7$ pairs satisfy $\|s_u - s_v\|_\infty = 5 < 6$ and $\|s_u - s_v\|_{10}^{10} \le 49{,}876{,}701 < 60{,}466{,}176 = 6^{10}$.
   - For all real $p \in [10, \infty)$: since $|s_{u,r} - s_{v,r}| / 6 \in [0, 5/6] \subset [0, 1)$, termwise monotonicity gives $\sum_{r=1}^6 (|s_{u,r} - s_{v,r}|/6)^p \le \sum_{r=1}^6 (|s_{u,r} - s_{v,r}|/6)^{10} < 1$, so $\|s_u - s_v\|_p < 6$ for all $p \in [10, \infty]$. *(Independently checked that the strict inequality even holds down to $p = 9$: $\max \|s_u - s_v\|_9^9 = 10{,}027{,}769 < 10{,}077{,}696 = 6^9$.)*
4. **Independence number bound $|C| \le 4 < 5$ (§4):**
   - The sets $\{s_0, s_8\}$, $\{s_2, s_4\}$, and $\{s_1, s_3, s_7, s_5, s_6\}$ partition the $9$-element set $A + B$ into two edges ($K_2$) and a $5$-cycle ($C_5$: $(1,3), (3,7), (7,5), (5,6), (6,1)$) of the close-pair graph.
   - Any $6$-separated subset $C \subseteq A + B$ is an independent set of this graph, hence $|C| \le \alpha(K_2) + \alpha(K_2) + \alpha(C_5) = 1 + 1 + 2 = 4 < 5 = |A| + |B| - 1$.
   - The witness $C = \{s_0, s_2, s_1, s_7\}$ has all $\binom{4}{2} = 6$ pairwise distances $\ge 6$ in $\|\cdot\|_\infty$ (hence in every $\|\cdot\|_p$, $p \in [1, \infty]$), showing $\max |C| = 4$ exactly.

---

## 3. Verification Script Audit (`verify.py`)

- Executed `.venv/bin/python -B -W error -u targets/jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset/verify.py` -> exit `0`, `PASS`.
- Pure integer arithmetic enforced by strict AST self-audit (imports restricted to `{ast, sys}`, binary ops restricted to `{Add, Sub, Mult}`, unary ops `{Not, USub}`, no `AugAssign`, no floats/complex).
- Checks all intra-set pairs, distinctness of $A + B$, all $7$ close pairs in $\ell_\infty$ and $\ell_{10}$, the $K_2 \sqcup K_2 \sqcup C_5$ partition, all $\binom{9}{5} = 126$ $5$-subsets exhaustively in both $\ell_\infty$ and $\ell_{10}$, and the $4$-element witness `{0, 2, 1, 7}`.
- No gaps, no errors, no typos found. **PASS.**
