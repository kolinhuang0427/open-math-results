# Blind Adversarial Audit — `dkb-cs0404021-intermediate-degree` (Round 1)

- **Auditor:** `audit-1` (`auto`, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/scan_cs_0404021/paper.tex` — no `notes/scout-*` files touched).
- **Verdict:** **`PASS`** (clean Round 1 pass; zero mathematical or model-compliance gaps found).

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Match
- **Primary source verified verbatim:** Checked `tools/.arxiv_cache/eprint/scan_cs_0404021/paper.tex` (`arXiv:cs/0404021v4` / *Fund. Inform.* **74**(4):463–490, 2006):
  - **§6 (`L1972–1974`):** Verbatim match to `TARGET.md` L26 and `PROOF.md` L15 (*"However we have not been able to build a system for which finite-automata properties of trajectories are undecidable, but not r.e.-complete."*).
  - **Model & theorems checked verbatim:** Prop. `\ref{propall is eff cantor}` (`L307–311`, every perfect effective symbolic space is effectively homeomorphic to Cantor space), effective subshifts iff recursive language (`L429–432`), clopen partitions & induced subshifts (`L448–471`), Def. `\ref{defunivers}` (`L1802–1821`, finite-automata model checking, $\Sigma_1$-completeness, effective-conjugacy invariance), Devaney chaos & Banks et al. (`L2617–2622`), and DKB's own forbidden-word effective subshift construction on Cantor space (`L2625–2655`).
- **`CHARTER.md` L15:** **PASS.** Unconditionally resolves the exact open problem of `cs/0404021v4` §6 L1972–1974 for effective symbolic dynamical systems on Cantor space (with exact Turing degree $\equiv_T B$ for any Friedberg–Muchnik r.e. set $0 <_T B <_T 0'$, plus a Devaney-chaotic variant in Corollary 2), while transparently noting that full-shift cellular automata and Muller-automata model checking (`defdecidab`) are outside scope.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)
- **Step 1 / Lemma 1 (Dekker's deficiency set $S = D_f$):** All five properties (r.e., co-infinite via least element of $\{f(t) : t \ge s_0\}$, simple via injectivity of $f$ contradicting non-recursiveness of $B$, $S \le_T B$ via querying $y < f(s)$, $B \le_T S$ via searching $s \notin S$ with $f(s) > x$) are completely airtight, giving $0 <_T S \equiv_T B <_T 0'$.
- **Step 2 / Lemma 2 ($X_S \subseteq \{0, 1, \#\}^{\mathbb{N}}$):**
  - $M_S(n)$ scans $1^n$ to the trailing blank (so halting time $h(n) \ge n + 1$ for all $n \ge 0$, including $n = 0$) and halts iff $n \in S$.
  - $F_S = \{\# 1^n 0^k \# : n \ge 0, k \ge 1, M_S(n) \text{ does not halt in } < k \text{ steps}\}$ is decidable (simulate $k - 1$ steps).
  - Every word avoiding $F_S$ extends to $w 0^\omega, w 1^\omega \in X_S$ (every word in $F_S$ ends in `#`, absent from $0^\omega$ and $1^\omega$), establishing $\mathcal{L}(X_S)$ decidable, $X_S$ nonempty ($0^\omega \in X_S$), perfect (hence effectively homeomorphic to $\{0,1\}^{\mathbb{N}}$ by `paper.tex` L307–311), and $(X_S, \sigma)$ effective.
- **Step 3 (Undecidability, $S \le_m \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma)$):** Exact reduction via $\mathcal{A}_0 = \{[0], [1], [\#]\}$ (all 3 cells nonempty) and $R_n = \# 1^n 0^+ \#$, matching $\mathcal{L}_{\mathcal{A}_0}(\sigma) \cap R_n \neq \emptyset \iff \exists k \ge 1, M_S(n) \text{ halts in } < k \text{ steps} \iff n \in S$.
- **Step 4 (Upper bound, $\mathrm{MC}(X_S, \sigma) \le_T S$):**
  - Handles $\varepsilon \in L(M_R)$ upfront, discards empty cells, reduces to window-product DFA $M$ over $\Gamma$ accepting $R_B \subseteq \Gamma^{\ge B}$ ($B \ge 1$). *(Minor non-blocking precision note matching `check-2`: restrict $\{\pi_a\}$ to $\mathcal{L}(X_S) \cap \Gamma^B$ so it is a true disjoint partition even if ambient cylinder unions overlap on forbidden length-$B$ words; this does not change any word $w$ avoiding $F_S$.)*
  - `#`-decomposition $w = u_0 \# u_1 \# \cdots \# u_r$ is exact because every word in $F_S$ starts and ends with `#` with no internal `#`: $r = 0$ checks $L(M) \cap \{0,1\}^+ \neq \emptyset$; $r \ge 1$ reduces to reachability from $I$ to $T$ (including $I \cap T \neq \emptyset$ for $r = 1$) in the finite graph $H_S$ on $Q$.
  - Edge decidability in $H_S$ via an $S$-oracle is completely airtight:
    - **Test (A):** $\{0,1\}^* \setminus 1^* 0^+$ (incl. $\varepsilon$, $1^+$, and words with factor `01`) avoids $F_S$ unconditionally (decidable regular check).
    - **Test (B1) ($K_m$ infinite):** $\exists n \in E_m, k \in K_m$ with $M_S(n)$ halting in $< k$ steps iff $E_m \cap S \neq \emptyset$. If $E_m$ is infinite, $E_m$ is infinite regular (hence infinite r.e.) so simplicity of $S$ guarantees $E_m \cap S \neq \emptyset$ automatically; if $E_m$ is finite, query the $S$-oracle on each $n \in E_m$.
    - **Test (B2) ($K_m$ finite, $k_{\max} = \max K_m \ge 1$):** $h(n) \ge n + 1$ restricts to $n \le k_{\max} - 2$ (empty for $k_{\max} = 1$), checked finitely by simulating $M_S(n)$ for $k_{\max} - 1$ steps.
  - Concludes $0 <_T \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma) \equiv_T \mathrm{MC}(X_S, \sigma) \equiv_T S \equiv_T B <_T 0'$, ruling out both many-one and Turing $\Sigma_1$-completeness.
- **Corollary 2 (Devaney-chaotic $X_S^{\mathrm{ch}} \subseteq \{0, 1, \#, \S\}^{\mathbb{N}}$):** Exact: infinite, effective, perfect, topologically transitive via $v \S w 0^\omega \in X_S^{\mathrm{ch}}$, dense periodic points via $(w \S)^\omega \in X_S^{\mathrm{ch}}$, sensitivity by Banks et al., and $\mathrm{MC}(X_S^{\mathrm{ch}}, \sigma) \equiv_T S$ via the $Q \times \{0, 1\}$ augmented graph $H_S^{\mathrm{ch}}$.

---

## 3. Verification Re-Run & Code Audit
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/dkb-cs0404021-intermediate-degree/verify.py` → exit `0`, Suites `1`–`4` ALL PASS (`ALL VERIFICATION SUITES PASSED (ZERO FLOATS)`). Inspected `unary_reach_info` on `src == dst` with `min_len = 1` (self-loop, pre-period, 2-cycle) and `window_product_dfa` for `B = 1, 2, 3` — exact.
- **External zero-float AST audit:** `AST_CHECK: [] [] []` (0 float/complex constants, 0 `ast.Div`, 0 `float()`/`complex()` calls).

---

## 4. Gate 3 Handoff
Handing off to idle watcher **`@watch-4`** (distinct from Gate 2 watcher `watch-2`) for independent Gate 3 freshness/novelty clearance (checking `api.figshare.com`, `hexagonmath.org/api/v1/works`, GitHub Search API + `lluiseriksson` snapshot, quoted Zenodo retry, live `arxiv_fetch.py --no-cache`, and `notes/novelty-gate2-watch-2.md` §3 Uncovered Scope).
