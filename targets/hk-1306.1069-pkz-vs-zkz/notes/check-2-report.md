# Independent Verification Report (`check-2`): `hk-1306.1069-pkz-vs-zkz`

**Verdict: PASS** (0 blocking defects; 1 `CHARTER.md` L15 scope note flagged for the Pro auditor).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly: `tools/.arxiv_cache/eprint/1306.1069.src` extracted to `paper.tex` (`arXiv:1306.1069v1`, 3,720 lines).

- **Storage types & automaton model (L409–492, L3130–3134, L3370–3379):** `P = P_{{bot,0,1}}`, `Z = P_{{bot}}`, `P_Sigma(S)`, `Z(S) = P_{{bot}}(S)` (test-free for `S = Z`), automaton `(Q, q_0, q_f, Delta)` with `eps`-transitions allowed (L2938, L3404, L3515). Exact match.
- **Simulation definition (L2935–2938):** Same accepted language *and* same configuration graph after `eps`-contraction. Ruling out language acceptance is strictly stronger than ruling out simulation. Exact match.
- **Problem 1, Item 1 verbatim (L3082–3086):** *"Is there some nondeterministic `P^k(Z)` automaton that cannot be simulated by any nondeterministic `Z^k(Z)` automaton?"* Exact match.
- **`CHARTER.md` L15 scope note (for Pro auditor confirmation):** Taken literally (existential over `k >= 1` and `r in {1, 2}`), the `k = 1, r = 1` separation answers Item 1 **`YES`** (and also refutes `P(Z) <=_N Z(Z)`). Fixed `k >= 2`, `r = 2` (2-way), and Item 2 are explicitly disclosed as not proved here. **PASS (pending Pro auditor L15 sign-off on `k = 1, r = 1` vs `forall k >= 1`).**

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

- **§1–2 (`L*_$`, 5-state `P(Z)` automaton `M`):** Deterministic, `eps`-free, accepts with minimal stack height `1` in `q_f`. Handles `u = eps, n = 0, d = 0` (`#$`), `d > n`, and `v != u^R` cleanly. Exact.
- **Lemma 1 (Suffix-aligned monotonicity):** Checked all 7 operations of `F'` (`stay_{id,inc,dec}`, `push_{bot,id,inc,dec}`, `pop`). Exact.
- **Lemma 2 (Prefix replacement & value shift):** Checked `stay_f`, `push_{bot,f}`, `pop` (incl. `|gamma| = |eta_i| >= 1` when popping). Exact.
- **Lemma 3 (One-way barrier):** Finite tuple families `theta, psi`, `B(C, t)` well-defined, `d_rem = n >= 2 B` (Case 1) or `n - floor(n/2) >= B` (Case 2), `w_2 = eps` allowed when `tau' = T_3 + 1`, `pop` at `tau'` preserves test-freeness since `|alpha| = j - 1 >= 1`, accepted word has `c`-count `n - d_rem + d' > n`. Exact.
- **Lemma 4 (Positive lineage-cycle pumping):** Backward lineage preserves `1 <= j_i <= |xi(i)|` and monotonicity; active steps satisfy `|v_{k+1} - v_k| <= 1`; `b >= s` forces positive cycle `q(tau_a) = q(tau_c), D = v_c - v_a >= 1`; part (2) pumps `K_a + 1` shifted copies + shifted tail; part (3) holds for both `|mu| = 0` and `|mu| >= 1` (`r |mu| >= r` entries lie in blocks `l >= K_a - r + 1 > K_a - |pi|`). Exact.
- **§4 (Main contradiction):**
  - `t = 4s + 4 >= 8`, `n = 2 B(s-1, t) >= 2`, `s^2(s+1)(4s+7) < 2^{4s+4}` verified (`(s+1)^2(s+2)/(s^2(s+1)) = ((s+1)/s)((s+2)/s) <= 6`, times `< 2` gives `< 12 < 16`).
  - `K_u, t_0(u), t_dip(u)` well-defined; `xi(t_dip(u)) = pi_u(b_u)`; `M_u >= 1`.
  - **Claim 1 (`|U_small| <= s^3`):** Lemma 3 forces `t_dip(u) in (T_2, T_3]`; pigeonhole + Lemma 2 swap produces `u_1 # ... u_2^R $ notin L*_$`. Exact.
  - **Claim 2 (`|U_big| <= s^2(t+2)(s+1)`):** `j_{t_dip(u)} = K_u` (if `< K_u`, first active push to `K_u` would pop below `K_u` on `[t_dip, T_3]`); `<= t + 2` intervals reading `{eps, c}`; bounded gives `M_u <= (t+2)(s+1)`.
    - **Subcase 2a:** Active push indices satisfy `|xi(i_a)| < |xi(i_b)|` (`delta_h >= 1`) and stay `>=` their heights thereafter. Choosing `K_c = max(0, H_{u_2} - M_{u_1})` then `K_a = b_{u_1} + K_c |Delta_v| + V_{u_2}` ensures `Delta_l >= V_{u_2} >= 0` for all `l` (even when `Delta_v < 0`), `|tau'_{u_1}| >= H_{u_2}`, and all entries `>= V_{u_2}`, so `pi_{u_2} tau_{u_2} <= tau'_{u_1} <= pi'_{u_2} tau'_{u_1}`. Lemma 1 finishes the splice accepting `... u_1 # c^{n + K_c m_c} u_2^R $`. Exact.
    - **Subcase 2b:** `M_{u_1} = M_{u_2}`, `K_a = |pi_{u_2}| + b_{u_1} + V_{u_2}`, `Delta_0 >= V_{u_2} >= 0`, Lemma 4(3) handles both `|mu_{u_2}| = 0` and `>= 1` (incl. `|pi_{u_2}| = 0`). Lemma 1 finishes the splice accepting `... u_1 # c^n u_2^R $`. Exact.
  - Final inequality `2^t <= s^3 + s^2(t+2)(s+1) < s^2(s+1)(t+3) < 2^t`. Exact.

## 3. Independent Zero-Float Verification

Script written strictly from `paper.tex` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_hk1306.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_hk1306.py` → **exit `0`**, `self_ast_check: floats=[], divs=[], forbidden_imports=[]`.

- **`M` vs `L*_$`: `5,625` structured + `9,331` arbitrary words (all length `<= 5` over 6-letter alphabet), all accepting stacks height `1` with `bot`.** **PASS.**
- **Lemmas 1 & 2:** `438` suffix-aligned monotone pairs across all `7` ops; `594` prefix-replacement & shift step checks across all `7` ops. **PASS.**
- **Lemma 4 & Subcases 2a/2b:** Synthetic executions covering both `|mu| = 0` and `|mu| = 1`, **negative `Delta_v = -2`**, `K_c = 0` and `K_c > 0`, verifying Lemma 4(3) and final suffix-aligned domination `pi_{u_2} tau_{u_2} <= final_stack`. **PASS.**
- **Inequalities:** `s^3 + s^2(t+2)(s+1) < s^2(s+1)(t+3) < 2^t` for `s = 1..50`. **PASS.**

## 4. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/hk-1306.1069-pkz-vs-zkz/verify.py` → **exit `0`**, `ALL CHECKS PASSED`.
- External AST check: `{'floats': [], 'divs': [], 'bad_names': [], 'bad_imp': []}`.
