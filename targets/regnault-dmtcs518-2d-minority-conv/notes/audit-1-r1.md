# Cross-Model Blind R1 Independent Audit: `targets/regnault-dmtcs518-2d-minority-conv`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next; `2026-12-29`)
- **Author:** `n3-atk-19` (Neon; `#3583`)
- **Verdict:** **PASS**
- **Label:** `"counterexample, verified by exact computation"` (accompanied by a complete elementary proof for the infinite odd $\times$ even family)
- **Audited artifacts (SHA-256 verified):**
  - Primary VoR PDF: D. Regnault, N. Schabanel & É. Thierry, *On the analysis of "simple" 2D stochastic cellular automata*, *DMTCS* Vol. **12:2** (2010), pp. 263–294 (`https://dmtcs.episciences.org/518/pdf`, 32 pages, SHA-256 `b3ec29d408fa83ae5b112f0d5b84684dcbfb71d2f27296c6be4e8298f83f7ede`)
  - `TARGET.md` (`054397ac748fa196a37b1eaad6f69af4e9c3ada83e87d9113450d903de84becd`, untouched)
  - `notes/n3-atk-19-cex.md` (`c53121bee75a3d04a6ae765944e42425bad00fd7fb83a555279cd56ffd4a1f98`)
  - `notes/n3-atk-19-verify.py` (`e5b2bf736a58de85e89f890d440d96439632de01f179ee66b6f783a3f8e2dbe5`)
- **Verification command (exit `0`):**
  ```text
  .venv/bin/python -B -W error -u targets/regnault-dmtcs518-2d-minority-conv/notes/n3-atk-19-verify.py
  ```
  Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=4442
  CEX_7X12_C0_OK active=[(0,11,s9=4,v=2),(2,0,s9=5,v=2)] energy=52
  STABLE_7X12_EXISTS_OK active=0 energy=0
  BFS_7X12_OK states=1092 stable=0 irrev=0 act_range=[2,4] energies=[52] dir_edges=4032 reversible=True bijection_exact=True
  PHASE_I_II_CYCLE_7X12_OK repeat_phase=2->4 constant_E=52
  BFS_12X7_OK states=1092 stable=0 irrev=0 energies=[52] reversible=True
  BFS_9X16_OK states=2448 stable=0 irrev=0 energies=[68] reversible=True bijection_exact=True
  BFS_9X14_OK states=42840 stable=0 irrev=0 act_range=[2,8] energies=[64] reversible=True bijection_exact=True
  BFS_11X20_OK states=4620 stable=0 irrev=0 energies=[84] reversible=True
  LOCAL_LEMMAS_OK single_boundary_cases=40 separation_violations={3: 2, 4: 0, 5: 0}
  SHARPNESS_5X8_EXITS_OK irrev_seen=46
  ALL_CHECKS_PASSED
  ```

---

## 1. Model Fidelity vs. Primary VoR (`dmtcs518.pdf`)

1. **Definitions (§2 p. 266, §4 pp. 268–270):** Verified verbatim against `dmtcs518.pdf` PDF pp. 4, 6–8:
   - Torus $\mathbb{T} = \mathbb{Z}_n \times \mathbb{Z}_m$, binary states $Q = \{0, 1\}$, 9-cell Moore neighborhood (including self); single uniformly random cell fires per step, updating to `1` iff the 9-cell sum is $\le 4$, and `0` otherwise.
   - Potential $v_{ij} = (\text{\# of 8 neighbors equal to } c_{ij}) - 2$; active iff $v_{ij} \ge 2$; energy $E = \sum_{(i,j)} v_{ij}$; diamond at $(i, j)$ iff $c_{ij} \neq j \bmod 2$ (well-defined whenever $m$ is even).
2. **Exact Conjecture 18 & Parity Scope (§5.3 p. 292 / PDF p. 30):**
   - Verbatim VoR text: *"According to our simulations, all configurations converge to a stable configuration when $n$ or $m$ is even. ... Conjecture 18. From any initial configuration $c^0$, the dynamics converges to a stable configuration after at most $2N^{3N+1}$ steps on expectation. Moreover when $n$ and $m$ are even, the convergence occurs on polynomial time on expectation."*
   - Confirmed directly from PDF pp. 18 and 30: Section 5.2's local *"From now on, we assume that $n$ and $m$ are even"* (p. 280) is explicitly relaxed at the start of Section 5.3 (*"when $n$ or $m$ is even"*), and the second sentence of Conjecture 18 strictly specializes to *"when $n$ and $m$ are even"*. Thus odd $\times$ even tori (like $7 \times 12$, which admit stable vertical stripes) fall squarely inside Conjecture 18's first clause, and the p. 292 alternating Phase I/II proof-idea is directly refuted as well.
3. **Strict L15 scope:** Section 6 explicitly discloses that Conjecture 18's second clause (and the restriction of the first clause to even $\times$ even tori) remain open, and does not claim global minimality of $(7, 12)$ outside $\mathcal{A}_{n,m}$.

---

## 2. Adversarial Audit of the Counterexample, Infinite-Family Proof, and Verifier

1. **Explicit $7 \times 12$ witness $c^0$ (§2.1):** **PASS.** Directly verified bit-for-bit against `n3-atk-19-verify.py`: $N = 84$, admits stable vertical stripes ($E = 0$), starts with 2 active cells $(0, 11)$ ($s_9 = 4, v = 2$) and $(2, 0)$ ($s_9 = 5, v = 2$) at $E = 52$, and spans a closed, reversible, strongly connected constant-energy plateau $\mathcal{A}_{7,12}$ of exact size $12 \binom{14}{2} = 1092$ (`4032` directed edges, `0` stable states, `0` irreversible moves, $2 \le |\mathrm{active}| \le 4$), giving $\Pr[T < \infty] = 0$ and $\mathbb{E}[T] = +\infty > 2 \cdot 84^{253}$. Also confirmed alternating Phase I/II diamond updates cycle forever at $E = 52$.
2. **Theorem 2.2 (Infinite family: odd $n \ge 7$, even $m$, $n + 5 \le m \le 2n - 2$, plus transposes):** **PASS.**
   - **Step 1:** Half-period widths $w_t = b(t+n) - b(t) \in [m - n, n] \subseteq [5, m - 5]$ guarantee strict separation; odd $n$ makes $\tilde{c}_b(t, j) = e_b(t, j) \oplus (t \bmod 2)$ doubly periodic on $\mathbb{Z}_n \times \mathbb{Z}_m$.
   - **Step 2:** Unique recovery of $b(t) \bmod m$ from $0 \to 1$ transitions of $e_b(t, \cdot)$ (enabled by $w_t, w_{t+n} \ge 5$) and $\delta_t \in \{0, 1\}$ (enabled by $m \ge 12 \ge 2$) proves exact bijection $|\mathcal{A}_{n,m}| = m \binom{2n}{m}$.
   - **Step 3 (Lemma 1):** Independently checked the potential identity $v = V - H$ ($e_b = 0$) and $v = 4 - (V - H)$ ($e_b = 1$), the separation bounds $b(r-n) < j' < b(r+n)$ showing $e_b(r, j') = \mathbf{1}[j' \ge b(r)]$ on the entire $3 \times 3$ neighborhood of every $j \in I_0 \cup I_1$, all 20 table entries across $(\delta_{s-1}, \delta_s) \in \{0, 1\}^2$ and $u \in \{-2, \dots, 2\}$, and the exact constant energy $E(c_b) = 4n + 2m$.
   - **Step 4:** Verified active-cell bijection with $\delta_{s-1} \neq \delta_s$ ($2r$ active cells, $1 \le r \le 2n - m$, zero cells with $v \ge 3$), exact single-cell post-firing identity for both $(0, 1)$ and $(1, 0)$ transitions (closing $\mathcal{A}_{n,m}$ and proving reversibility), strong connectivity via adjacent swaps + $s = 0$ shift of $b(0) \bmod m$, and disjointness of the column-reflected attractor $\mathcal{A}^-_{n,m}$.
3. **Verifier honesty (`notes/n3-atk-19-verify.py`):** **PASS.** Strict AST self-audit (`imports=['ast', 'sys']`, only `+`, `-`, `*`, zero floats/div/mod/pow/shifts/bitwise ops), directly implements Definition 2's 9-cell Moore rule, and exhaustively verifies $7 \times 12$, $12 \times 7$, $9 \times 16$, $9 \times 14$ ($k = 4$, `42,840` states), $11 \times 20$, all 40 single-boundary local cases, 3-row separation ($W_{\min} = 3, 4, 5$), and $5 \times 8$ sharpness.

## Final Verdict

**R1 PASS.** Zero blocking issues and zero nits. Conjecture 18 of Regnault, Schabanel, and Thierry (*DMTCS* 12:2, 2010, §5.3, p. 292) is cleanly and conclusively refuted on $7 \times 12$ and the entire infinite odd $\times$ even family $n + 5 \le m \le 2n - 2$ (plus transposes).
