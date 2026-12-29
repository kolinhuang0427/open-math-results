# Independent Audit Report (Round 1) — `dey-1504.08248-maximin-frugal-bribery`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `1` cosmetic nit `N1`)
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/dey-1504.08248-maximin-frugal-bribery/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS nodes=4992`, `SPLIT_EQUIV_OK cases=5`, `FORWARD_AND_SHARPNESS_OK tests=15`, `BACKWARD_AND_ADVERSARIAL_OK c3_multisets=462 adv_trials=126`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `2732bfada9c49fc7da8928cd55b94a2973feddf97032887d215c749f990013c9` |
| `PROOF.md` | `b0ad86a5413cb947beca1e172e69b2ffc48b0576cdd120ecbb950ba6b429a31b` |
| `verify.py` | `c9d00d63ed4bf228058f8ffc2d386a8d6f128f7f2faf1d486414544548da2618` |
| Primary source `1504.08248.pdf` (`arXiv:1504.08248v3`, 32 pp.) | `3de740c928734db0feff5bf97b115441de67f41e02c74b1bb5f6d8b071a585c0` |

---

## 2. Primary Source Fidelity (`arXiv:1504.08248v3`)

Verified directly against `1504.08248.pdf` (Palash Dey, Neeldhara Misra, Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3 [cs.AI] 28 Feb 2017`):

- **Table 1 (p. 6):** Row `Maximin`, column `Unweighted / FRUGAL-BRIBERY` is **`?`** ("The problem is open."); column `Unweighted / FRUGAL-$BRIBERY` is `NP-complete [Observation 3]`; weighted `FRUGAL-BRIBERY` is `NP-complete [Theorem 9]` (4 candidates).
- **Section 5 Conclusion (p. 29):** Verbatim *"An immediate future work is to resolve the open cases in Table 1."*
- **Section 2 Definitions (pp. 7–9):**
  - Pairwise margin $D_E(x, y) = N_E(x, y) - N_E(y, x)$ and Maximin score $\min_{y \ne x} D_E(x, y)$ (p. 8).
  - Voting rule $r = t \circ r_c$ with lexicographic tie-breaking $\succ_t \in \mathcal{L}(\mathcal{C})$ (p. 7, plus Remark extending to unique-winner / co-winner variants).
  - Definition 1 & `r-FRUGAL-BRIBERY` (p. 9 & p. 3): a vote $\succ_i$ is $p$-vulnerable iff $p \succ_i r(\succ)$; unweighted `FRUGAL-BRIBERY` has no prices/budget and asks whether $p$ can win by replacing only $p$-vulnerable votes.
- **Prior-art citation (Crossref verified):** `doi:10.1016/0020-0190(79)90023-1`, J. Plesník, *"The NP-completeness of the Hamiltonian cycle problem in planar digraphs with degree bound two"*, *Information Processing Letters* **8**(4):199–201, Apr. 1979 (establishes `NP`-completeness of `DHC` for planar simple digraphs with $\deg^-(v), \deg^+(v) \le 2$).

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

1. **`NP` membership (`PROOF.md:26`):** Clear; replacing only $p$-vulnerable votes and evaluating Maximin scores/winners takes polynomial time.
2. **Step 1 — Vertex splitting (`PROOF.md:33–45`):**
   - Small instances ($|V| < 7$) are decided in $O(1)$ time and mapped to fixed YES/NO instances ($\mathcal{C} = \{p, a\}$, single vote $p \succ a$ or $a \succ p$). In both, the initial winner has Maximin score $+1 > -1$ (strict unique winner independent of $\succ_t$); in the NO-instance, $0$ votes are $p$-vulnerable, so both instances are valid across unique-winner, co-winner, and every $\succ_t$.
   - For $|V| \ge 7$, removing self-loops and splitting each $v \mapsto (v_{\mathrm{in}}, v_{\mathrm{out}})$ yields $D' = (V', A')$ with $n = 2|V| \ge 14$ even, no self-loops, no $2$-cycles (bipartite `in`/`out`, and a $2$-cycle would require a self-loop in $D$), total degree $\le 3$, and exact DHC equivalence (every $v_{\mathrm{in}}$ has unique out-neighbor $v_{\mathrm{out}}$). Rejecting vertices with $\deg_{D'}^-(v) = 0$ or $\deg_{D'}^+(v) = 0$ is sound.
3. **Step 2 — Greedy $5$-edge-coloring (`PROOF.md:47–49`):** Underlying undirected graph $G(D')$ is simple with $\Delta(G(D')) \le 3$, so each edge touches at most $2 + 2 = 4$ colored edges; greedy $5$-coloring partitions $A'$ into $s \le 5$ vertex-disjoint directed matchings in $O(|A'|)$ time.
4. **Step 3 — Profile construction (`PROOF.md:51–89`):**
   - Matching-pair gadget $(\sigma_1(B), \sigma_2(B))$ gives exact delta $+2$ on every $(u_t, v_t) \in B$, $0$ on all other pairs in $V' \times V'$, and $+2$ on $(v, w)$, $(v, p)$, $(w, p)$ for all $v \in V'$.
   - $A_j^+ := \{(u, v) \in A_j : \alpha_v = 6\} \subseteq A_j$ is also a directed matching. Total votes before padding: $t_{\mathrm{used}} \le 6s \le 30 \le 2n + 2 = n_0$ (as $n \ge 14$), even, so padding by $(n_0 - t_{\mathrm{used}})/2$ pairs $(\sigma_1(\emptyset), \sigma_2(\emptyset))$ yields $|T_0| = 2n + 2$.
   - Moving $w$ to top in the first $n - 1$ votes (leaving $n + 3$ votes unchanged) preserves all $V' \times V'$ and $x \succ p$ relations and sets $D_T(w, v) = (n - 1) - (n + 3) = -4$, $D_T(v, w) = +4$, $D_T(w, p) = D_T(v, p) = 2n + 2$, $D_T(u, v) = +\alpha_v$ for $(u, v) \in A'$ (no $2$-cycle interference), and $D_T(u, v) = 0$ for non-adjacent pairs.
   - $M$ ($n/2$ copies each of $p \succ w \succ \pi$ and $p \succ w \succ \pi^{\mathrm{rev}}$, valid since $n$ is even) gives $D_M(p, x) = +n$, $D_M(w, v) = +n$, $D_M(u, v) = 0$.
5. **Step 4 — Initial winner & vulnerability (`PROOF.md:93–104`):** In $E = T \cup M$, $S_E(w) = \min(n - 4, n + 2) = n - 4 \ge 10$, $S_E(p) = -n - 2 \le -16$, and every $v \in V'$ has an in-neighbor $u$ with $D_E(v, u) = -\alpha_v \le -4$, so $S_E(v) \le -4 < S_E(w)$. Hence $w$ is the strict unique Maximin winner of $E$ under every convention, and the $p$-vulnerable votes are precisely $M$ (every vote in $T$ ranks $w \succ p$, every vote in $M$ ranks $p \succ w$).
6. **Step 5 ($\Longrightarrow$) (`PROOF.md:108–125`):** Cyclic shifts $m'_r = (p \succ v_r \succ \cdots \succ v_{r-1} \succ w)$ give $S_{E'}(p) = -n - 2$, $S_{E'}(w) \le D_{E'}(w, v_1) = -n - 4 < S_{E'}(p)$, and $N_{M'}(v_i, v_{i-1}) = 1 \implies D_{E'}(v_i, v_{i-1}) = -\alpha_{v_i} + 2 - n \in \{-n - 2, -n - 4\}$. Matches co-winner ($\alpha_v = 4$), unique-winner ($\alpha_v = 6$), and arbitrary fixed $\succ_t$ ($\alpha_v = 4$ iff $p \succ_t v$; note $S_{E'}(w) < S_{E'}(p)$ holds regardless of whether $w \succ_t p$ or $p \succ_t w$).
7. **Step 5 ($\Longleftarrow$) (`PROOF.md:127–148`):**
   - $S_{E'}(p) \le D_{E'}(p, w) \le -(2n + 2) + n = -n - 2$.
   - For each $v \in V'$, winning of $p$ requires $u_v \in \mathcal{C} \setminus \{v\}$ with $D_{E'}(v, u_v) \le -n - 2$ (if $\alpha_v = 4$) or $< -n - 2$ (if $\alpha_v = 6$).
   - Candidates $w$ ($\ge 4 - n$), $p$ ($\ge n + 2$), and non-in-neighbors in $V'$ ($\ge 0 - n = -n$) all exceed $-n - 2$, forcing $(u_v, v) \in A'$.
   - Substituting $D_{M'}(v, u_v) = 2 N_{M'}(v, u_v) - n$ gives $2 N_{M'}(v, u_v) \le 2$ (if $\alpha_v = 4$) or $< 4$ (if $\alpha_v = 6$); integrality forces $N_{M'}(v, u_v) \le 1$ in both cases.
   - Backward-walk cycle extraction $y_{t+1} := u_{y_t}$, $x_j := y_{b - j}$ ($j = 1, \dots, q = b - a$) verified index-by-index: $u_{x_j} = y_{b - j + 1} = x_{j - 1}$ for $j = 2, \dots, q$ and $u_{x_1} = y_b = y_a = x_q = x_0$, with $3 \le q \le n$.
   - Transitivity of strict linear orders forces every $m' \in M'$ to reverse at least one cycle arc $(x_{j-1}, x_j)$; double-counting gives $n \le \sum_{j=1}^q N_{M'}(x_j, u_{x_j}) \le q \le n$, hence $q = n$ and $K$ is a DHC of $D'$ (and hence $D$).
8. **Step 6 — Polynomial time (`PROOF.md:151–153`):** $n + 2 = O(|V|)$ candidates, $3n + 2 = O(|V|)$ votes, $O(|V|^2)$ construction time.

---

## 4. Non-Blocking Notes

- **`N1` (Minor bibliographic date):** `TARGET.md:15` and `PROOF.md:5` write `arXiv:1504.08248v3 (Apr. 2015; ...)`; v1 was submitted Apr. 2015, whereas v3 is stamped `28 Feb 2017` on page 1 of `1504.08248.pdf`.

---

## 5. Verification Log

1. **Author's `verify.py`:** `.venv/bin/python -B -W error -u targets/dey-1504.08248-maximin-frugal-bribery/verify.py` exited `0`:
   ```text
   AST_SELF_AUDIT=PASS nodes=4992
   SPLIT_EQUIV_OK cases=5
   FORWARD_AND_SHARPNESS_OK tests=15
   BACKWARD_AND_ADVERSARIAL_OK c3_multisets=462 adv_trials=126
   ALL_CHECKS_PASSED
   ```
2. **Independent clean-room implementation:** Re-implemented Steps 1–5 from `PROOF.md` from scratch (independent of `verify.py`) and verified exact $D_T$, strict unique initial winner $w$, and forward correctness across $|V| \in \{7, 8, 9\}$ (with self-loops, $2$-cycles, chords, and non-Hamiltonian $C_4 \sqcup C_3$ bridge) under `unique`, `co`, and randomized `lex` orders explicitly covering both $w \succ_t p$ and $p \succ_t w$ (`CLEAN_ROOM_MAXIMIN_OK`).
