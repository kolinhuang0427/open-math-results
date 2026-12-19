# Blind Audit Report (`audit-2`): `targets/ijr-2015-random-triangular-rank/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T01:18:46Z` (v2 re-audit; v1 FAIL was `2026-12-13T01:02:15Z`)
- **Verdict:** **`PASS`** (v2 re-audit — all 5 breaking gaps and all 5 polish items from v1 FAIL cleanly resolved!)
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained written proof of Theorem 1 [IJR15 Problem 3] and Theorem 2 [IJR15 Problem 4], citing only classical Vershik–Kerov 1977 / Logan–Shepp 1977 in Subcase B.1c and $p_1 = c_1/n^2$, with exact rational verification of all combinatorial/variational identities and exponent thresholds)
- **Blindness confirmation:** Audited strictly from primary source (`arXiv:1109.5503v1` / `main.tex`), `TARGET.md`, and `PROOF.md` (skipping `#213` and reading no author scratchpads/attempts/logs/triage-briefs; `verify.py` and `notes/check-check-2.md` were inspected only for mechanical verification after completing the full independent proof audit).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `tools/.arxiv_cache/eprint/1109.5503/main.tex` (`arXiv:1109.5503v1` / *Proc. AMS* 143(1):407–418, 2015, DOI `10.1090/s0002-9939-2014-12301-x`) verbatim:

1. **Problem 3 (`main.tex` L765–769):** Verbatim match — resolved completely and unconditionally in Theorem 1 (all four quantities $T_n, T_n^s, T_n^p, T_n^{ps}$ converge almost surely to $2 + \sqrt{2}$ upon dividing by $\log_Q n$, using IJR15 `eq. (b3)/(b3b)` + `eq. (zgood)` $O((\log n)^6 / n^2)$ + Lemma 1.2(2) disjoint-block exponential failure bound + first Borel–Cantelli).
2. **Problem 4 (`main.tex` L772–776):** Verbatim match — complete first-order phase diagram across all four quantities $T_n, T_n^s, T_n^p, T_n^{ps}$ in the interior regimes of $(p_0(n), p_1(n))$, with every unestablished narrow critical surface, $p = c/n$ leading constant, a.s.-in-Problem-4 upgrade, and Problems 1–2 explicitly disclosed in Section 5 ("What Is Not Established").

---

## 2. Verification of All v1 Audit Fixes (v1 `01:02:15Z` $\to$ v2 `01:18:46Z`)

All five breaking gaps and all five polish items identified in v1 `AUDIT.md` were independently re-verified line by line and confirmed **completely resolved**:

1. **v1 Gap 1 (Lemma 3.2 Case 3 false identity, L141–145):** Replaced with the exact identity $\frac{w_0^2}{2} - (2-\rho)w_0 + d^2 = 2d(d - R)$, exact $\varepsilon$-expansion $2d(d - R + \varepsilon) - \varepsilon R + \frac{\varepsilon^2}{2} + 2\delta w$, and exact lower bound $R - d = \frac{1 + 2\rho(1-\rho)}{\sqrt{2-\rho^2} + 1 - \rho} \ge \sqrt{2} - 1 > \frac{1}{4} > \varepsilon$, giving $f \le -\frac{5}{8}\varepsilon < 0$ for all $\rho \in [0, 1], \varepsilon \in (0, 1/4)$.
2. **v1 Gap 2 (Lemma 3.2 rounded continuous domain + clamping, L114–117, L147–149):**
   - Rounded non-strict statement (`i <= j + N_0`) now explicitly covers all $(a, b) \in [0, 1]^{2L}$.
   - Unified vertex-maximum reduction (L117) handles both $\sigma = 0$ ($i < j + N_0$) and $\sigma = 1$ ($i \le j + N_0$) via explicit convexity of $\phi(y, y) = \sigma y^2 + (\alpha + \beta + \gamma)y$ along the diagonal.
   - Non-integer domain padding replaced by exact continuous clamping $(\hat{r}_0, \hat{c}_0, \hat{z}, \hat{u}, \hat{v}) \mapsto (\tilde{r}_0, \tilde{c}_0, \tilde{z}, \tilde{u}, \tilde{v}) \in [0, d]^2 \times \{\tilde{M} \le w\}$, verified term-by-term: $f(\hat{x}) - f(\tilde{x}) + \frac{\hat{z}}{2\lambda} \le \frac{1}{\lambda}(3\hat{r}_0 + 3\hat{c}_0 + 3\hat{u} + 3\hat{v} + 4.5\hat{z}) \le \frac{3}{\lambda}\hat{S} < \frac{\delta}{2}\hat{S}$ for $\lambda \ge \lceil 200/\varepsilon \rceil$.
3. **v1 Gap 3 (Subcases B.1b L300–305 & B.2b L388–389 strict convexity of $h(d)$):** Replaced the invalid 3-point concavity/convexity argument on $g(d)$ with strict convexity of $h(d) := g(d)/d = -\log\frac{d}{e\mu_D} + \frac{d}{2}(-\log p_0)$ ($h''(d) = 1/d^2 > 0$ on $(0, \infty)$), directly establishing $h(d) \le -\frac{1}{2}$ on $[\max(2, 2e^2\mu_D), m']$ (for $\eta > 0$) and $h(d) \le -c\log n$ on $[2, m']$ (for $\eta = 0$), and identically in B.2b.
4. **v1 Gap 4 (Subcase B.2a exact conditional factorization + full $r d \log Q$, L344–358):**
   - Exact hypergeometric factorization (L345, eq. (5)) confirmed: $\frac{(q)_d}{(n_1)_d} \le (\frac{2q}{n_1})^d$ and $X_j, Y_j \sim \mathrm{Hyp}(n_1 - d, q - d, q - d)$ satisfy $\frac{(q-d)^2}{n_1-d} \le \frac{q^2}{n_1}$ so (2) applies with uniform mean $\mu_1$.
   - Moderate-overlap cutoff shrunk to $L_0/8$ so $(r + s + d)\log Q < \frac{1}{4}\log(np)$ while retaining the **entire** $r d \log Q$ cross-term in $\tau\log Q \le r s \log Q + d(r + s + d)\log Q$.
   - All three $d$-regimes ($d = 0$, $1 \le d \le d_1$, $d_1 < d < L_0/8$) verified: $d_1 \log Q = o(1)$, $\mu_1 d_1 \log Q = o(\mu_2)$, full $\frac{1}{4}\log(np)$ margin at $d > d_1$, and $e^{\mu_2 e^{d_1\log Q}} - 1 = O(\mu_2)$ for $1 \le d \le d_1$ in Case 1.
5. **v1 Gap 5 (Subcase B.2b isolated $X_1^*$ conditioned on full $X_1$, L381–383):** $X_1^*$ is now defined as the set of **isolated** $1$-entries (deleting *both* entries of every colliding pair, leaving $N_1^* \ge N_1 - 2C = (1-o(1))n^2 p_1$) and conditioned on the **entire set $X_1$**, guaranteeing that all $N_1^*(N_1^* - 1)$ off-diagonal entries lie strictly outside $X_1$ and are genuinely i.i.d. equal to $0$ with probability $p_0' = p_0/(1 - p_1) \ge p_0$.
6. **All 5 minor polish items verified fixed:** L95 (`m = \ell` allowed in Lemma 3.1(2)–(3)), L283 ($K \ge \max(\lceil 20s^2/\varepsilon\rceil, \lceil 4s/\varepsilon\rceil)$), L233 ($\lceil n/2 \rceil$ rows in Part A.3), L403 ($4(n-1) - 2$ exponent in Part B.3 item 3), and L264 ($e^{\mu_D e^{o(1)}} - 1 = O(\mu_D)$ in B.1a Region 1).

No logical gaps or edge-case failures remain.

---

## 3. Verifier Check (v2)

- Independent exact rational check of Fix 1 ($R^2 > (d + 1/4)^2$ across $\rho \in [0, 1]$) and Fix 2 ($4.5 \le 6$, $3/200 < 1/40$) -> `PASS`.
- Finder's `verify.py`: `.venv/bin/python -B -W error -u targets/ijr-2015-random-triangular-rank/verify.py` exited `0` with `ALL CHECKS PASSED`. *(Non-blocking hygiene note: `verify.py` uses `float(...)` inside a few assertion error-message formatters and `random` for the 300-matrix L-shape sanity test, while all exact identity and inequality assertions use exact `int`/`Fraction` arithmetic; also `verify.py` comment labels use pre-rewrite names `Lemma 0'`, `Lemma E`, `Lemma 2.1`, `Lemma 2.2` corresponding to `Lemma 1.1(2)`, `Lemma 1.2`, `Lemma 3.1`, `Lemma 3.2` in `PROOF.md`.)*
