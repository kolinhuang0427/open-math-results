# Blind Pro R1 Line-by-Line Audit — `bodirsky-1506.04184-maxclosed-semilinear-csp`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Date:** `2026-12-29`  
**Audited Files (verified SHA-256):**
- [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/TARGET.md): `a0e825e6994b413f28b6aa7cb6bc042301af27d54d4d0c136d1dfad857db330c`
- [`notes/attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-proof.md): `43289138a9f775ba6b5d2045d1b99d5e60df0d8699eadb1d8a68b476d87e367e`
- [`notes/attack-3-verify.py`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-verify.py): `275a712548165f6274914cdddd6bf2e7116194762dae7710151d405de16a9154`
- **Primary Source Inspected Verbatim:** Manuel Bodirsky and Marcello Mamino, *"Tropically convex constraint satisfaction"*, `arXiv:1506.04184v2` (`intro.tex`, `results.tex`, `syntax.tex`, `duality.tex`, `ms.tex`, `local-defs.tex`; CSR 2016 / *TOCS* 2018).

## Verdict: **R1 PASS** — `written proof, internally audited` (`0` blocking defects, `4` minor non-blocking nits `N1–N4`)

**Summary Assessment:** The proof completely, unconditionally, and with remarkable elegance resolves the Bodirsky–Mamino open problem (`intro.tex` L158–163, `ms.tex` L58–61): **$\operatorname{CSP}(\Gamma_0)$ is $\mathbf{NP}$-complete**, so $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP}$ if and only if $\mathbf{NP} = \mathbf{coNP}$. Every definition, identity, recurrence, bound, sign, and edge case was audited line-by-line against `arXiv:1506.04184v2` and independently stress-tested; no mathematical flaws were found.

---

## 1. Primary-Source Fidelity Check (`arXiv:1506.04184v2`)

1. **Open problem statement:** Matches `intro.tex` L158–163 and `ms.tex` L58–61 verbatim (complexity of CSP for max-closed semilinear constraints, specifically whether it lies in $\mathbf{coNP}$).
2. **Exact finite template $\Gamma_0$ and closed reduct $\Gamma_0^{\mathrm{cl}}$:** Matches `results.tex` L108–115 and `syntax.tex` L34–48 (`th-normal-form` (3)–(4)) verbatim:
   $$\Gamma_0 = (\mathbb{Q}; <, 1, -1, S_1, S_2, M_0), \qquad \Gamma_0^{\mathrm{cl}} = \Gamma_0' = (\mathbb{Q}; 1, -1, S_1, S_2, M_0),$$
   where $1 = \{1\}$, $-1 = \{-1\}$, $S_1 = \{2x \le y\}$, $S_2 = \{x \le y + z\}$, and $M_0 = \{x \le y \lor x \le z\}$.
3. **Encoding / semilinear Horn equivalence:** Verified against `intro.tex` L19–45 (`\Csp(\Gamma)` definition allowing variable repetition in atomic constraints), `results.tex` L43–62 & L118–122, and `syntax.tex` L113–120 (`Observation th-concise`): binary-encoded semilinear Horn formulas reduce in polynomial time to $\operatorname{CSP}(\Gamma_0)$, and conversely Theorem 1 / Theorem 2(a) construct $\Phi^{\mathrm{cl}}(\varphi)$ directly in the fixed finite signature $\{1, -1, S_1, S_2, M_0\}$ without relying on binary input weights.
4. **Max-closure & semilinear Horn representability of all fragments:** Verified directly for every relation in $\Gamma_0$, $\Gamma_0^{\mathrm{cl}}$ (including weakened $U_1, U_{-1}$), $\Gamma_0^{\mathrm{open}}$ ($U_1^<, U_{-1}^<, S_1^<, S_2^<, M_0^<$), and `Max-2VPI` ($x_i \le \max_\ell (\gamma_{i,\ell} x_{j(\ell)} + c_\ell)$ with $\gamma_{i,\ell} \ge 0$, including self-reference $j(\ell) = i$).

---

## 2. Line-by-Line Mathematical Audit

1. **Section 3 — Proposition 1 ($\mathbf{NP}$ membership over $\mathbb{Q}$): PASS.**
   - Every atomic relation of $\Gamma_0$, $\Gamma_0^{\mathrm{cl}}$, $\Gamma_0^{\mathrm{open}}$, and `Max-2VPI` translates to a constant-size semilinear Horn clause.
   - Disjunct guessing reduces to $A_1 x \le b_1 \land A_2 x < b_2$. When $m_2 = 0$, Khachiyan's ellipsoid method decides rational feasibility in $\mathbf{P}$. When $m_2 \ge 1$, `(LP-slack)` ($\max s$ s.t. $A_1 x \le b_1, A_2 x + s \mathbf{1} \le b_2, s \le 1$) is a rational LP bounded above by $1$ of bit-size $O(L)$; hence whenever feasible it attains its rational optimum $(x^*, s^*)$, which has $s^* > 0$ iff $A_1 x \le b_1 \land A_2 x < b_2$ is feasible over $\mathbb{Q}^n$.
2. **Section 4 — Lemma 1 & Lemma 2 (Monotone Triangle-Wave & Gray-Code Inversion): PASS.**
   - Verified by hand for all $n \ge 1$ (including $n = 1$ empty recursion range) and all $t \in \mathbb{Q}$ (negative, fractional, arbitrary magnitude):
     - $w_0(t) = 2t - 2^{n+1}$, $w_{k+1}(t) = |w_k(t)| - 2^{n-k}$ ($0 \le k \le n-2$).
     - $A_k^*(t) + B_k^*(t) = 4t + 2^{n+2} - 2^{n+1-k}$ (by induction using $\max(u,v) + \min(u,v) = u + v$).
     - $\widehat{A}_k^*(t) = 2t + 2^{n+1} + \frac{1}{2} w_k(t)$, $\widehat{B}_k^*(t) = 2t + 2^{n+1} - \frac{1}{2} w_k(t)$, so $\widehat{A}_k^*(t) + \widehat{B}_k^*(t) = 2(2t + 2^{n+1})$ unconditionally for all $t \in \mathbb{Q}$ and all $0 \le k \le n - 1$.
   - Verified Lemma 2: $|W_k(s)| \le 2^{n+1-k} - 2$, $W_k(s) = s_k(2^{n-k} + W_{k+1}(s))$ with $2^{n-k} + W_{k+1}(s) \ge 2 > 0$, base $w_0(t^*(s)) = W_0(s)$, forward induction $w_k(t^*(s)) = W_k(s)$, parity ($t^*(s)$ odd integer in $\{1, 3, \dots, 2^{n+1}-1\}$), bijectivity on $\{-1, +1\}^n$, and margin $\ge 1$ above $2t + 2^{n+1}$ on the matching shifted literal.
3. **Section 5 — Theorem 1 & Theorem 2(a) ($\Phi^{\mathrm{cl}}(\varphi)$ in $\Gamma_0^{\mathrm{cl}}$): PASS.**
   - Exact counts verified: $7n + m + 8$ variables, $8n + 2m + 6$ atomic constraints in $\{1, -1, S_1, S_2, M_0\}$ (incl. $n = 1$ and $m = 0$).
   - **Lemma 3 (Soundness):** Checked every inequality direction: $p_i \le 2^i$, $m_i \le -2^i$ (doubling preserves negative upper bounds!), $a_0 \le 3t$, $b_0 \le t + 2^{n+1}$, monotone upper-bound propagation through both $\max$ (`M0(a_{k+1}, a_k, b_k)`) and $\min$ (`M0(y_k, a_k, a_k)`, `M0(y_k, b_k, b_k)`), $2t \le v_2 \le Z - 1 - 2^{n+1} \implies Z \ge 2t + 2^{n+1} + 1$, giving $\rho(\hat a_k) + \rho(\hat b_k) \le 2\rho(Z) - 2 < 2\rho(Z)$ for **every** $t \in \mathbb{Q}$ and every slackened assignment (even under weakened $p_0 \le 1, m_0 \le -1$). Mutual exclusion and Boolean clause decoding follow unconditionally.
   - **Lemma 4 (Completeness):** Exact integer witness $\rho: V \to \mathbb{Z}$ satisfies Groups 1–5 with equality and Group 6 via Lemma 2.
4. **Section 6.1 — Theorem 2(b) (Purely Open Fragment $\Gamma_0^{\mathrm{open}}$): PASS.**
   - Exact counts verified: $7n + m + 7$ variables, $8n + 2m + 5$ strict atomic constraints.
   - Soundness: strict inequality propagation yields $\rho(\hat a_k) + \rho(\hat b_k) < 2(2t + 2^{n+1}) < 2\rho(Z)$ without needing $v_1$ or $m_0$ in Group 5.
   - Completeness: every dyadic step ($\delta = 2^{-(2n+6)}, \eta = 2^{n+2}\delta = 2^{-(n+4)}, d_k = (3k+1)\eta$) verified algebraically by hand for all $n \ge 1$ ($2\rho(p_i) - \rho(p_{i+1}) = \delta > 0$, $2\eta - (2^{n-k+1}-1)\delta > \eta > 0$, $\frac{1}{4} - (2^{n+2}-1)\delta > \frac{7}{32} > 0$, and $d_{n-1} + 2\eta = 3n \cdot 2^{-(n+4)} < \frac{1}{4}$ via $3n < 2^{n+2}$).
5. **Section 6.2 — Theorem 2(c) (`Max-2VPI`): PASS.**
   - $2n + 2$ variables, $3n + m$ constraints, binary constants of bit-size $O(n)$, exactly 2 non-unit slopes ($\gamma = 3$ and $\gamma = \frac{1}{2}$). Soundness and completeness match Lemmas 3–4 identically.
6. **Section 7 — Universal-Algebraic and Geometric Remarks: PASS.**
   - Verified max-closure of monotone graphs $\{(t, f(t)) : t \in S\}$, verified $2^n$ disconnected components on $\bigwedge_{k=0}^{n-1} (X_k \lor \neg X_k)$ (zeros of $w_k$ occur at all even integers in $(0, 2^{n+1})$), and verified sub-stochastic reduction ($\sum_j a_{i,\ell,j} \le 1$) to Bodirsky–Mamino's $\Gamma_t + \{x_0 = 0\} \in \mathbf{NP} \cap \mathbf{coNP}$.

---

## 3. Minor Non-Blocking Nits (`N1–N4`)

- **`N1` (Theorem 2(1) $\mathbb{Z}$-domain $\mathbf{NP}$-membership note, [`attack-3-proof.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-proof.md#L31), [#L41-L57](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-proof.md#L41-L57), [#L193](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-proof.md#L193)):** Theorem 2(1) asserts $\mathbf{NP}$-completeness of $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ *"even if the domain is restricted to $\mathbb{Z}$"*. Lemmas 3–4 prove $\mathbf{NP}$-hardness over $\mathbb{Z}$, while Proposition 1 proves $\mathbf{NP}$-membership only over $\mathbb{Q}$ (ellipsoid method decides rational, not integer, feasibility). Worth adding 1 standard sentence noting that $\operatorname{CSP}(\mathbb{Z}; 1, -1, S_1, S_2, M_0) \in \mathbf{NP}$ by guessing both disjuncts and an integer solution of polynomial bit-size (ILP $\in \mathbf{NP}$, Borosh–Treybig 1976 / Papadimitriou 1981).
- **`N2` (Proposition 1, l. 44):** Trivial degenerate-input convention: clauses are assumed nonempty ($d_r \ge 1$; an empty clause is immediately UNSAT, and $m = 0$ is immediately SAT).
- **`N3` (Section 1 citation precision, l. 19):** Polynomial-time computability of the pp-definition from binary-encoded semilinear Horn formulas is `Observation th-concise` (`syntax.tex` L113–120), while `th-normal-form` (3)–(4) (`syntax.tex` L25–48) proves pp-definability and `results.tex` L118–122 states linear size.
- **`N4` (Verifier `SUITE 6` vs Proposition 1):** `attack-3-verify.py` implements mixed strict/non-strict feasibility via the mathematically equivalent projective homogenization $(t \ge 1, A_1 x' - b_1 t \le 0, A_2 x' - b_2 t \le -1)$ ($s = 1/t$) rather than the literal `(LP-slack)` objective $\max s$. Both are exact, and every primal solution and Motzkin dual certificate is independently verified.

---

## 4. Verification Execution & Independent Adversarial Checks

1. **Author verifier executed verbatim:**
   ```text
   .venv/bin/python -B -W error -u targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-verify.py
   ```
   Exit code `0` (36s), verbatim stdout:
   ```text
   SUITE 1 [AST_SELF_AUDIT]: PASS (imports=['ast', 'fractions', 'itertools', 'random', 'sys'], floats=0, ast.Div=0)
   SUITE 2 [GRAY_CODE_TRIANGLE_WAVE_EXACT]: PASS (n=1..8 exhaustive_patterns=510, bijections=8/8, noncanonical_t=48/48)
   SUITE 3 [GAMMA0_CLOSED_EXACT]: PASS (sat_int_witnesses=80, unsat_farkas_proved=4, farkas_leaves=626, max_closure_pairs=28)
   SUITE 4 [GAMMA0_OPEN_EXACT]: PASS (sat_strict_witnesses=39, unsat_motzkin_proved=3, motzkin_leaves=362)
   SUITE 5 [MAX_2VPI_EXACT]: PASS (sat_witnesses=19, unsat_farkas_proved=3, farkas_leaves=127, non_unit_slopes=2)
   SUITE 6 [NP_SLACK_LP_EXACT]: PASS (mixed_cases=4/4, motzkin_unsat=2/2)
   ALL VERIFICATION SUITES PASSED
   ```
   Audited `_simplex_phase1`, `solve_mixed_linear_exact`, and `prove_disjunctive_unsat_exact`: every SAT leaf independently checks primal feasibility and every UNSAT leaf independently checks exact rational Farkas ($y \ge 0, y^\top A = 0, y^\top b < 0$) or Motzkin ($y_{\mathrm{le}}, y_{\mathrm{lt}} \ge 0, y_{\mathrm{le}}^\top A_1 + y_{\mathrm{lt}}^\top A_2 = 0$, $y_{\mathrm{le}}^\top b_1 + y_{\mathrm{lt}}^\top b_2 < 0$ or $= 0$ with $\sum y_{\mathrm{lt}} > 0$) dual certificates.
2. **Independent adversarial checks by `audit-1`:**
   - Verified exact Farkas UNSAT refutation on a 4-variable 8-clause UNSAT 3-CNF instance in **both** weakened $\Gamma_0^{\mathrm{cl}}$ (`238` certified Farkas leaves) and `Max-2VPI` (`122` certified Farkas leaves).
   - Verified exact zero-locus of $w_k(t)$ on all even integers in $(0, 2^{n+1})$ vs $|w_k(t)| \ge 2$ on all odd integers in $(0, 2^{n+1})$ for $n = 1..5$ ($2^n$ disconnected components).
   - Ran 2,000 random rational pair checks confirming max-closure of all closed and open relations ($S_1, S_2, M_0, S_1^<, S_2^<, M_0^<$) — 0 failures.

**Final Label:** `written proof, internally audited` (not external peer review / not Lean 4).
