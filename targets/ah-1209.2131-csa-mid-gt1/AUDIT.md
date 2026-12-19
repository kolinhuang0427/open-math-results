# Blind Audit: `targets/ah-1209.2131-csa-mid-gt1`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (explicit finite counterexample, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1209.2131v1`, `paper.tex`)

Checked directly against `paper.tex` (`arXiv:1209.2131v1`, Vineet Abhishek and Bruce Hajek, *"On the Incentive to Deviate in Core Selecting Combinatorial Auctions"*, Workshop on Telecom Economics, Engineering and Policy, Sept. 2012):
- **Conjecture (`paper.tex` Abstract L75–77 & §1 L96):** Verbatim match: *"Still, we conjecture that the price paid by a winning buyer increases no faster than the bid, as in a first price auction. It would be rather disturbing if the conjecture is false."* / *"We conjecture that the MID smaller than one is true in general for the quadratic payment rule."*
- **Model (`paper.tex` §2 L111–185):** Single-parameter combinatorial auction, feasible coalitions $\mathcal{T}$, efficient allocation $W$, Vickrey price vector $\mathbf{v}$, coalition core constraints $\mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}$ and IR $\mathbf{p} \le \mathbf{b}$, Euclidean Vickrey-nearest payment rule `QUADRATIC(A, b, v, β)`, and exact KKT characterization (L176–184). Exact 100% match with `PROOF.md`.
- **Scope exclusions:** Honestly excludes the MRC variant (showing on this instance $p_0^{\mathrm{MRC}}(b_0) = b_0$ has slope $1$) and $\sup \mathrm{MID}$ over general $w$-winner auctions.

## 2. Line-by-Line Proof Audit

- **Step 1 (Feasible coalitions, L67–70):** Item $0 \in \bigcap_{r=0}^3 S_{L_r}$, so every feasible coalition $T \in \mathcal{T}$ is either $T \subseteq W$ or $\{L_r\} \cup U$ ($U \subseteq W \setminus S_{L_r}$). Exact.
- **Step 2 (Unique efficiency of $W$, L72–83):** $\sum_{i \in W} b_i = 30 + t$ strictly beats every proper subset of $W$ ($\le 25 + t$) and every $\{L_r\} \cup U$ by margins $t, t, t+1, t > 0$ on $t \in [\frac{4}{3}, 3]$. Exact.
- **Step 3 (Exact Vickrey prices, L85–90):** $v_0(t) = \max\{0, 5, 5, 4, 5\} = 5$; every $i \in \{1..5\}$ lies in at least one of $S_{L_0}, S_{L_1}, S_{L_3}$, giving $v_i(t) = 5 - t \ge 2 > 0$. Exact.
- **Step 4 (Core polytope, L92–97):** Under $p_i \ge 0$, all coalition core constraints reduce to $\mathbf{A}\mathbf{p} \ge \boldsymbol{\beta}$ (with $\mathbf{0} \le \mathbf{p} \le \mathbf{b}$). Exact.
- **Step 5 (Exact KKT & direct global optimality, L99–139):**
  - Dual multipliers $\boldsymbol{\lambda}(t) = \frac{1}{15}(6-2t, 9+2t, 9t-12, 7t-6) \ge \mathbf{0}$ on $[\frac{4}{3}, 3]$ (strictly $> \mathbf{0}$ on $(\frac{4}{3}, 3)$), $\boldsymbol{\mu}(t) = \mathbf{0}$.
  - Stationarity $\mathbf{p}^*(t) = \mathbf{v}(t) + \mathbf{A}^\top \boldsymbol{\lambda}(t) = \frac{1}{15}(72+16t, 69-8t, 72-4t, 84-8t, 72-4t, 69-8t)$ verified coordinate-by-coordinate.
  - Exact tightness $\mathbf{A}\mathbf{p}^*(t) = (15, 20, 19, 15)^\top = \boldsymbol{\beta}$ and strict IR/positivity $\mathbf{0} < \mathbf{v}(t) \le \mathbf{p}^*(t) \le \mathbf{b}(t)$ (strictly in $(v_i, b_i)$ on $(\frac{4}{3}, 3)$).
  - Direct elementary global optimality identity $\|\mathbf{p} - \mathbf{v}\|_2^2 - \|\mathbf{p}^* - \mathbf{v}\|_2^2 = \|\mathbf{p} - \mathbf{p}^*\|_2^2 + 2\boldsymbol{\lambda}^\top(\mathbf{A}\mathbf{p} - \boldsymbol{\beta}) \ge \|\mathbf{p} - \mathbf{p}^*\|_2^2$ proves uniqueness directly without even quoting KKT.
  - Thus $p_0^*(b_0) = \frac{16}{15} b_0 - \frac{8}{15}$ and $\mathrm{MID}_0(b_0) = \frac{16}{15} > 1$ everywhere on $(\frac{19}{3}, 8)$ (e.g., $b_0 = 7 \to 8$ raises $p_0^*$ from $\frac{104}{15}$ to $8$, and interior $7 \to \frac{15}{2}$ raises $p_0^*$ from $\frac{104}{15}$ to $\frac{112}{15}$). Airtight.
- **Section 4 remarks (L143–148):** Boundary values at $t = 2, 3$ and MRC remark ($\sum p_i = (L_2 + L_3) - p_0 \ge 19 + 15 - (5+t) = 29 - t$, achieved with equality iff $p_0 = b_0$) both verified exact.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure stdlib `fractions.Fraction`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive coalition enumeration (`2^10` & `2^16` subsets -> all feasible coalitions):** Verified BOTH the 10-buyer minimal instance AND the 16-buyer variant (with 6 losing single-item bids $= 1$) at $t \in \{\frac{4}{3}, \frac{3}{2}, 2, \frac{5}{2}, \frac{11}{4}, 3\}$: unique efficiency of $W$, raw Vickrey prices, EVERY feasible coalition core constraint, strict IR, KKT stationarity/tightness/dual positivity, MRC $p_0^{\mathrm{MRC}} = b_0$, and exact slope $\frac{16}{15} > 1$.
2. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST zero-float / zero-`ast.Div` script; ran `.venv/bin/python -B -W error -u targets/ah-1209.2131-csa-mid-gt1/verify.py` -> `ALL CHECKS PASSED`.
