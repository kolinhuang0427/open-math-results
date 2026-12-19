# Blind Audit: `targets/hs-1604.05264-fmanip-counterex`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof + explicit unconditional counterexample generator, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1604.05264v1`, `2016-04-15-corr.tex`)

Checked directly against `2016-04-15-corr.tex` (`arXiv:1604.05264v1`, Edith Hemaspaandra and Henning Schnoor, *"Complexity Dichotomies for Unweighted Scoring Rules"*, Apr. 2016):
- **Definitions (L176–206):** Scoring vector $(\alpha_1, \dots, \alpha_m)$ with $\alpha_1 \ge \dots \ge \alpha_m$ (no nonnegativity restriction; L215 itself uses $(0, \dots, 0, -\beta, -\alpha)$), pure generator (obtaining $f(m)$ from $f(m+1)$ by deleting one coefficient), polynomial-time uniformity in unary $m$, ultimate equivalence ($\beta_i = \gamma_m \alpha_i + \delta_m, \gamma_m > 0$), and `f-manipulation`. Exact match with `PROOF.md`.
- **Theorem `man-p` (L212) & `§Open Questions` (L815–822):** Verbatim match. Also verified L307–315 explaining why Hemaspaandra–Schnoor's own $O(m k^{r(m)})$ DP yields only quasipolynomial time when $r(m)$ is unbounded and $k = \Theta(m)$, confirming that decoupling $k$ into $\mathrm{poly}(\log k)$ via $n$-fold IP is a genuine algorithmic breakthrough rather than a trivial padding trick.
- **Scope exclusions:** Honestly restricts claim to the explicit "first step" counterexample question (L819–822), explicitly excluding a full characterization of all generators $f$, the non-dichotomy conjecture (L818), and polynomial growth $r(m) = \Theta(m^\varepsilon)$, and openly cites the published $n$-fold IP theorems (`HOR13`, `KLO18`, `EHKLO19/22`).

## 2. Line-by-Line Proof Audit

- **Generator properties (§2, L19–46):**
  - Identity $\lfloor \log_2 \log_2 m \rfloor = \lfloor \log_2 \lfloor \log_2 m \rfloor \rfloor$ verified exact for all integers $m \ge 4$ (if $2^k \le \lfloor \log_2 m \rfloor \le 2^{k+1} - 1$, then $2^{2^k} \le m < 2^{2^{k+1}}$).
  - $r(m) \le m - 1$ (indeed $m - r(m) \ge 3 \ge 2$ for all $m \ge 4$), weakly decreasing integer entries, $r(m+1) - r(m) \in \{0, 1\}$ (purity via deleting leading $0$ or trailing $-r(m+1)$), $O(m)$-time uniformity from unary $1^m$, and $r(m) + 1 \to \infty$ distinct coefficients (invariant under positive affine maps, ruling out ultimate equivalence to any Theorem `man-p` generator). Airtight.
- **Lemma 1 (Exact Matrix Characterization via König's Theorem, L51–71):**
  - Edge case $m \le 3$ ($r = 0$) trivial and exact.
  - For $m \ge 4$: ($\Rightarrow$) monotonicity lets all manipulators rank $p$ first (scoring $0$, since $m - r \ge 2$), giving (1)–(3) for both co-winner and unique-winner. ($\Leftarrow$) bipartite multigraph $G = (U, W, E)$ has $\deg(j) = k$ ($\forall j \in W$) and $\deg(c_i) \le k$ ($\forall c_i \in U$), so $\Delta(G) = k$; self-contained alternating-path proof of König's Line Coloring Theorem (1916) decomposes $E(G)$ into $k$ matchings saturating $W$, each yielding a valid manipulator ballot scoring $p$ at $0$ and penalizing $c_i$ by $\sum_j j x^{(i)}_j \ge d_i$. Works for both unary and binary $k$. Airtight.
- **$n$-Fold IP Formulation & Polynomial Time (§4, L75–99):**
  - Uniform blocks $A_1 = [I_r \mid \mathbf{0} \mid \mathbf{0}] \in \mathbb{Z}^{r \times (r+2)}$ (full row rank $r$) and $A_2 = \begin{bmatrix} 1 & \cdots & 1 & 1 & 0 \\ 1 & \cdots & r & 0 & -1 \end{bmatrix} \in \mathbb{Z}^{2 \times (r+2)}$ (full row rank $2$), $n_{\mathrm{br}} = m - 1$, exact lossless slack upper bounds $0 \le s^{(i)} \le k$ and $0 \le t^{(i)} = \sum_j j x^{(i)}_j - d_i \le rk$, encoding length $L = O(\log(2 + r|V| + rk)) = O(\log N)$.
  - Verified exact published $n$-fold IP bounds (`Hemmecke–Onn–Romanchuk`, *Math. Program.* **137**:325–341, 2013, Thm. 6.2 as restated in `arXiv:1802.09007` Prop. 1: $\Delta^{O(t r_1 r_2 + t^2 r_2)} (n_{\mathrm{br}} t)^3 L$ with $\Delta = 1 + \max\{\|A_1\|_\infty, \|A_2\|_\infty\} = r + 1$; and `EHKLO` `arXiv:1904.01361` / `1802.09007` Thm. 2: $\Delta^{O(r_1^2 r_2 + r_1 r_2^2)} (n_{\mathrm{br}} t)^2 \log(n_{\mathrm{br}} t) L$). Since $r_1 = r, r_2 = 2, t = r + 2$, the parameter factor is $(r + 1)^{O(r^2)} \le (r + 1)^{O(r^3)} = 2^{O((\log\log m)^3 \log\log\log m)} = m^{o(1)} = O(m)$ for $r(m) = \lfloor \log_2 \log_2 m \rfloor$, giving deterministic $\mathrm{poly}(N)$ time! Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + OR-Tools CP-SAT, BEFORE inspecting `verify.py`):
1. **Generator $f(m)$ ($1 \le m \le 5{,}000$ + boundary $65{,}535 \to 65{,}536$):** Verified exact $2^{2^r} \le m < 2^{2^{r+1}}$, purity, weak monotonicity, integer entries, and $r(m) + 1$ distinct coefficients.
2. **Lemma 1 & König equivalence (80 random elections, 52 YES / 28 NO, both co-winner and unique-winner):** Verified exact feasibility match between the uniform $n$-fold IP (with slack bounds $0 \le s^{(i)} \le k, 0 \le t^{(i)} \le rk$) + independent König alternating-path ballot reconstruction against an unrestricted ballot-level CP-SAT solver (not assuming $p$ is ranked first) — `0` mismatches.
3. **Target `verify.py` (inspected post-audit):** Pure `int` + OR-Tools CP-SAT, AST zero-float / zero-`ast.Div`; ran `.venv/bin/python -B -W error -u targets/hs-1604.05264-fmanip-counterex/verify.py` -> `ALL CHECKS PASSED`.
