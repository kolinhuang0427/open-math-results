# Blind Adversarial Audit (`neon-solve-1`) — `nguyen-pak-1710.04171-existential-vc`

- **Auditor:** `neon-solve-1` (Neon Next XHigh, 2026-12-30), strictly blind (`notes/` was **not** opened or listed; board message `#382` was not read).
- **Files inspected:** Primary arXiv source `tools/.arxiv_cache/eprint/1710.04171v1.src` (single gzipped TeX file `VCdim1.tex`, 1027 lines, decompressed to scratch), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md) (`L1–147`), [`verify.py`](verify.py) (`L1–188`).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/nguyen-pak-1710.04171-existential-vc/verify.py` → **exit code `0`**:
  `ALL_CHECKS_PASSED (lemma1_ids=1770, bit_bounds_d=1..40, brute_force_shatter_d=1..6_checks=642, neg_ctrls=ok)`.
  Independent AST audit confirms zero `float`/`complex` constants or names and zero `/` (`ast.Div`) operators (`AST_CLEAN`). Additional independent Python cross-check verified the strict-`<` formulation, Corollary 1's $F'_d(x_1, x_2; y)$ across all $(d, S, i)$ for $d = 1, \dots, 5$, and $(F_d \land v \ge 0) \subseteq \mathbb{Z}_{\ge 0}^5$ over $x \in [-5, 13], y \in [-24, 13]$ at $d = 1$.
- **Verdict:** **`PASS`** (**0 blocking defects**, **0 mathematical errors** in Lemma 1, Theorem 1, or Corollaries 1–3; 5 minor non-blocking citation/wording notes below).

---

## 1. Verbatim Statement & Primary Source Fidelity

- **Open problem (§3.2, `VCdim1.tex:865–879`):** Matches `TARGET.md` verbatim (including original phrasing). Asks whether polynomial lower bounds on $\mathrm{VC}(F)$ (in $\phi(F)$) are obtainable for purely existential short Presburger formulas $F(\mathbf{x}; \mathbf{y}) = \exists \mathbf{z}\, \Phi(\mathbf{x}, \mathbf{y}, \mathbf{z})$ (distinct from §3.3's separate general-PA conjecture).
- **Exact definitions verified against `VCdim1.tex`:**
  - `PA` $= (\mathbb{Z}, <, +)$ (`L590–591`); partitioned formula $F(\mathbf{x}; \mathbf{y})$ and $\mathcal{S}_F = \{S_{\mathbf{b}} : \mathbf{b} \in \mathbb{Z}^n\}$ (`L581–587`); shattering and $\mathrm{VC}(\mathcal{S})$ (`L549–556`).
  - Atoms are linear inequalities with integer coefficients and constants in binary; $\phi(F)$ is the total bit length of all symbols, operations, integer coefficients, and constants (`L617–621`); both $\le$ and $<$ are permitted (`L769–770`), and `PROOF.md:39` notes replacing $L \le R$ with $L < R + 1$ preserves 6 inequalities and $\phi(F_d) = O(d)$.
  - $\mathrm{Short\text{-}PA}_{k, t}$ is the class of PA-formulas with at most $k$ variables (free and quantified combined) and at most $t$ inequalities (`L628–631`).
  - Theorem numbering matches: Thm 1 (`th:A+`, `L596`, $\mathrm{vc}(\mathcal{S}_F) \le n$), Thm 2 (`th:lower-nd`, `L633`, $\mathrm{Short\text{-}PA}_{10, 18}$, $\phi = O(d^2)$, probabilistic), Thm 3 (`th:lower`, `L662`, $\mathrm{Short\text{-}PA}_{10, 18}$, $\phi = O(d^3)$, deterministic), Thm 4 (`th:upper`, `L676`, $\mathrm{VC}(F) = O(\phi(F)^c)$).

---

## 2. Line-by-Line Mathematical Verification

1. **Formula $F_d(x; y)$ and equivalence with (1) (`PROOF.md:18–27`):**
   - Variables: $x$ (object), $y$ (parameter), $u, v, v_0$ (existential) → 5 variables total.
   - All 6 inequalities verified literally against (1):
     1. $x - u \le 0 \iff x \le u$;
     2. $-3x + 2u \le 0 \iff u \le \frac{3}{2} x$;
     3. $px - q v_0 \le 0 \iff 0 \le q v_0 - px$;
     4. $-px + q v_0 \le q - 1 \iff q v_0 - px \le q - 1$;
     5. $py - pu - qv \le 0 \iff 0 \le qv - p(y - u)$;
     6. $px - 2py + 2pu + 2qv - q v_0 \le 0 \iff 2(qv - p(y - u)) \le q v_0 - px \iff qv - p(y - u) \le \frac{1}{2}(q v_0 - px)$.
   - Conjunction only (no disjunctions/negations) → $F_d \in \mathrm{Short\text{-}PA}_{5, 6}$, defining a single polyhedron $K_d \subseteq \mathbb{R}^5$ with $\le 6$ facets.
   - Bit length: $p = P_{2d+1} < q = P_{2d+2} < 3^{2d+2}$, largest coefficient $|2q| < 2 \cdot 3^{2d+2}$ → $\phi(F_d) = O(d)$; $2d + 1$ recurrence steps on $O(d)$-bit integers take $O(d^2)$ deterministic bit operations.

2. **Lemma 1 (Pell identities, `PROOF.md:45–70`):**
   - (1) Strict monotonicity $0 = P_0 < 1 = P_1 < P_2 < \dots$, $P_{n+1} \ge 2 P_n$ ($n \ge 0$), $P_{n+1} > 2 P_n$ ($n \ge 2$): verified directly.
   - (2) $P_{n+2} = 2 P_{n+1} + P_n \ge 5 P_n$ and $P_n < 3^n$ ($n \ge 0$, since $2 \cdot 3^n + 3^{n-1} = \frac{7}{3} 3^n < 3^{n+1}$): verified.
   - (3) $\sum_{j=1}^{s-1} P_{2j} < \frac{1}{4} P_{2s}$ ($s \ge 1$): base $s = 1$ gives $0 < \frac{1}{2}$; induction adds $P_{2s}$ to get $< \frac{5}{4} P_{2s} \le \frac{1}{4} P_{2s+2}$: verified.
   - (4) $M = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$ gives $M^n = \begin{pmatrix} P_{n+1} & P_n \\ P_n & P_{n-1} \end{pmatrix}$ ($n \ge 1$) and $P_{n+1} P_{n-1} - P_n^2 = \det(M)^n = (-1)^n$: verified.
   - (5) D'Ocagne's identity $P_m P_{k-1} - P_{m-1} P_k = (-1)^k P_{m-k}$ ($1 \le k \le m - 1$): follows from $(M^k)^{-1} = (-1)^k \begin{pmatrix} P_{k-1} & -P_k \\ -P_k & P_{k+1} \end{pmatrix}$ and comparing $(1,1)$-entries of $M^{m-1}(M^k)^{-1} = M^{m-1-k}$, including boundary $k = m - 1$ ($M^0_{1,1} = 1 = P_1$): verified.

3. **Shattering $A_d$ (`PROOF.md:79–129`):**
   - $|A_d| = d$ by strict monotonicity of $P_{2i} > 0$.
   - $\mathbb{Z}$-basis $\{\mathbf{e}_i, \mathbf{f}_i\} = \{(P_{2i}, P_{2i-1}), (P_{2i-1}, P_{2i-2})\}$: determinant $P_{2i} P_{2i-2} - P_{2i-1}^2 = (-1)^{2i-1} = -1$ for all $1 \le i \le d$ (including $i = 1$: $\det \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix} = -1$).
   - $L(a, b) = qb - pa$ gives $r_i = L(\mathbf{e}_i) = P_{2(d+1-i)}$ and $s_i = -L(\mathbf{f}_i) = P_{2(d+1-i)+1}$ via Lemma 1(5) with $m = 2d + 2$, $k = 2i, 2i - 1 \in \{1, \dots, 2d\}$. Since $2 \le 2(d + 1 - i) \le 2d < 2d + 2$, $0 < r_i \le q - 1$ and $s_i > 2 r_i$ hold for all $d \ge 1, 1 \le i \le d$ (including $d = 1$: $p = 5, q = 12, r_1 = 2, s_1 = 5 > 4$).
   - **Step 1 (uniqueness of $v_0$):** Since $q \ge 12 > 0$, $v_0 = P_{2i-1}$ is the unique integer with $0 \le q v_0 - p x_i \le q - 1$, yielding (6). Verified.
   - **Step 2 (membership $i \in S$):** Explicit $u = \sum_{j \in S, j \le i} P_{2j}, v = \sum_{j \in S, j > i} P_{2j-1}, v_0 = P_{2i-1} \in \mathbb{Z}_{\ge 0}$ satisfy $P_{2i} \le u < \frac{5}{4} P_{2i} < \frac{3}{2} P_{2i}$ and $0 \le L(y_S - u, v) \le \sum_{t=1}^{d-i} P_{2t} < \frac{1}{4} r_i < \frac{1}{2} r_i$, including boundaries $i = 1$, $i = d$, $d = 1, 2$, and $S = [d]$ (empty sums $= 0$, $r_i > 0$). Verified.
   - **Step 3 (non-membership $i \notin S$):** For $\mathbf{w} = (\delta, w_2) = (u - y_{\mathrm{lo}}, v_{\mathrm{hi}} - v) = (y_{\mathrm{hi}}, v_{\mathrm{hi}}) - (y_S - u, v)$, verified $\frac{3}{4} P_{2i} < \delta \le \frac{3}{2} P_{2i}$ and $-\frac{1}{2} r_i \le L(\mathbf{w}) < \frac{1}{4} r_i$ (including $S = \emptyset$). Expanding $\mathbf{w} = k \mathbf{e}_i + \ell \mathbf{f}_i$ ($k, \ell \in \mathbb{Z}$):
     - $\ell \ge 1$: $k r_i = L(\mathbf{w}) + \ell s_i > -\frac{1}{2} r_i + 2 \ell r_i \ge \frac{3}{2} r_i \implies k \ge 2 \implies \delta > 2 P_{2i}$, contradicting (7).
     - $\ell \le -1$: $k r_i = L(\mathbf{w}) + \ell s_i < \frac{1}{4} r_i + 2 \ell r_i \le -\frac{7}{4} r_i \implies k \le -2 \implies \delta < -2 P_{2i} < 0$, contradicting (7).
     - $\ell = 0$: $-\frac{1}{2} \le k < \frac{1}{4} \implies k = 0 \implies \delta = 0$, contradicting (7).
     All sign directions and strict/non-strict inequalities verified.
   - Hence $\mathrm{VC}(F_d) \ge d = \Omega(\phi(F_d))$, and $\mathrm{vc}(F_d) \le 1$ by Theorem 1 of Nguyen–Pak ($y \in \mathbb{Z}^1$).

4. **Corollaries 1–3 (`PROOF.md:135–145`):**
   - **Corollary 1 ($F'_d \in \mathrm{Short\text{-}PA}_{5, 4}$):** 5 variables ($x_1, x_2, y, u, v$), 4 inequalities, directly matching (6) at $(P_{2i}, r_i)$ and $y_S$; all $d$ pairs distinct; $\phi(F'_d) = O(d)$. Verified.
   - **Corollary 2 ($F_d^{\mathrm{bdd}} \in \mathrm{Short\text{-}PA}_{5, 9}$ and $\mathbb{Z}_{\ge 0}$):** Adding $x \le q, 0 \le y, y \le q$ yields 9 inequalities; real box bounds $x, y \in [0, q]$, $u \in [0, \frac{3}{2} q]$, $v_0 \in [0, p + 1)$, and $v \in [-\frac{3}{2} p, p + \frac{1}{2})$ (since $qv \ge p(0 - \frac{3}{2} q)$ and $qv \le pq + \frac{q-1}{2}$) are all exact, so the feasible region is a compact polytope and $0 < P_{2i} < q$, $0 \le y_S < \frac{1}{4} q < q$. Over $(\mathbb{N}, <, +)$, the nonnegative witnesses of Step 2 preserve shattering, and adding $v \ge 0$ restricts all integer solutions to $\mathbb{Z}_{\ge 0}^5$. Verified.
   - **Corollary 3 ($G_d(x + b) \in \mathrm{Short\text{-}PA}_{6, 8}$ / $\mathrm{Short\text{-}PA}_{6, 10}$):** 6 variables ($x, b, w, u, v, v_0$), 8 inequalities without $0 \le w \le q$ (10 with it, giving finite $T_d \subseteq [0, q^2 + q - 1] \cap \mathbb{Z}_{\ge 0}$). Expanded inequalities match `verify.py:67–76`; largest coefficient is $pq + 2p < q^2 + 2q = O(9^{2d})$ ($O(d)$ bits). For $t = P_{2i} + q y_S$, since $0 < P_{2i} \le q - 1$, $w = y_S \in [0, q)$ is uniquely forced by $0 \le t - qw \le q - 1$, recovering $F_d(P_{2i}; y_S) \iff i \in S$. Verified.

---

## 3. Non-Blocking Citation / Wording Notes (Optional Polish)

1. **`VCdim1.tex` filename & line range (`PROOF.md:3, 11`; `TARGET.md:6, 8`):** Inside `1710.04171v1.src`, the gzipped source filename is `VCdim1.tex` (not `main.tex`), and §1.2–1.3 spans `VCdim1.tex:578–689` (`Short-PA_{k,t}` and $\phi(F)$ are at `L615–631`, rather than `L550–615`).
2. **VoR pagination (`PROOF.md:3`):** `*Combinatorica* 39 (2019), 923–932` is not present inside `1710.04171v1.src`; verify pagination/statement against the published VoR during Gate 3.
3. **Corollary 2 wording (`PROOF.md:141`):** Writing "$x \ge 0$ forces $u \ge x \ge 0$ and $v_0 \ge 0$" (rather than "$x > 0$ ... $v_0 \ge 1$") also covers $x = 0$ in $F_d^{\mathrm{bdd}}$, and specifying "$v \ge 0$ added to $F_d^{\mathrm{bdd}}$" makes $y \ge 0$ immediate (note $y \ge 0$ also holds automatically for $F_d \land (v \ge 0)$ alone on $\mathbb{Z}^5$, since $x = 0 \implies u = 0, qv_0 - px = 0 \implies y \ge 0$ and $x \ge 1, y \le -1 \implies qv + p(u-y) \ge 2p > (q-1)/2$).
4. **Remark 3–4 wording (`PROOF.md:145, 147`):** `VCdim1.tex:709` writes $G_T(x + dy)$ (specialized to $M = d$), and `VCdim1.tex:730` describes $J_i$ as a *Minkowski sum* (with unique representations, hence Cartesian-product bijection) of two APs rather than a "product"; the conclusion that $T$ has an $O(d)$-term short rational generating function is correct.
5. **`verify.py` minor coverage note:** `verify_corollary1_and_bit_bounds` verifies `r_i, s_i` and bit bounds for $d = 1..40$ without calling an evaluator for $F'_d$ directly (independently verified above for $d = 1..5$).
