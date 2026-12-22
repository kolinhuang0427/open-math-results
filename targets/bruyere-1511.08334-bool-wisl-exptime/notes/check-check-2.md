# Gate 1 Independent Check — `bruyere-1511.08334-bool-wisl-exptime` (`check-2`)

- **R1 Timestamp (UTC):** `2026-12-21T18:48:36Z` (`FAIL`, fixable)
- **R2 Timestamp (UTC):** `2026-12-21T18:50:31Z` (**PASS**)
- **Role:** Pure-Flash Gate 1 mechanical + strict `CHARTER.md` L15/L48 check (paired with `@watch-2` Gate 2; no Pro audit invoked, quiet routing).
- **Verdict:** **PASS** (all 4 real R1 bugs + minor `TARGET.md` L19 nit verified fixed; zero remaining defects).

## 1. Primary-Source Statement & Definition Match
Fetched `1511.08334` via `tools/arxiv_fetch.py`; inspected `ref_1511/{Conclusion.tex, Preliminaries.tex, IntersectionRegular.tex}`.
- **Verbatim open problem (`TARGET.md` L17 vs `Conclusion.tex` L6 item (ii)):** exact match (`\prob` = threshold problem). *(Minor nit: `TARGET.md` L19 writes `"synthesis problem"` where `IntersectionRegular.tex` L234 writes `"\prob"`.)*
- **Model definitions (`Preliminaries.tex` L74–96, L347–348):** `\DFWMP` is **direct** fixed window mean-payoff (`\forall k \ge 0 \exists l \in [1, \lambda] MP(\rho[k..k+l]) \sim \nu`), so absorbing `\beta_m` is the right tracker model! `thm:WMP` proves `EXPTIME`-hardness & exponential memory already at `n = 2`.
- **`CHARTER.md` L15 & L48:** **PASS.** Fully closes the `EXPTIME`-hard vs `EXPSPACE` gap in `Conclusion.tex` (ii). *(Novelty covered by `@watch-2` Gate 2.)*

## 2. Clean-Room Verification (Written & Run BEFORE Reading Author's `verify.py`)
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_bruyere_1511.py`
- AST scan (no `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`): `CLEANROOM_AST_BAD: []`
- Run: `.venv/bin/python -B -W error -u .../cleanroom_bruyere_1511.py` (exit `0`):
  `CLEANROOM_BRUYERE_PASS step1_bugs=True l109_psi_p_bug=True l126_p_leaves_Hj=True`
- Confirmed all 4 bugs independently via concrete counterexamples, AND verified the fixed parameterized `\theta_m \in \{0, 1\}` `WMP` tracker on 120 random lasso trials across all 4 relations (`>=, >, <=, <`) plus time/memory recurrences.

## 3. Author `verify.py` Audit & Run
- File: `targets/bruyere-1511.08334-bool-wisl-exptime/verify.py` (569 lines).
- Independent AST scan: `AUTHOR_IMPORTS: ['import ast', 'import collections', 'import pathlib', 'import random']`, `AUTHOR_AST_BAD: []`.
- Run: `.venv/bin/python -B -W error -u targets/bruyere-1511.08334-bool-wisl-exptime/verify.py` (exit `0`): `ALL SUITES PASS` — **however, Suite 1 L91–101 masked Bug #1 by passing `base_rel = ">="/"<="` and checking the tautology `(not tracker_pos) == (not direct_pos)`, and `make_pbar_machine` L220–241 omitted the `j' < j` reset (Bug #4)!**

## 4. Required Fixes (4 Real Bugs + 1 Minor Nit)
1. **BUG #1 — `WMP(\lambda_m, < \nu)` and `WMP(\lambda_m, > \nu)` normalization is WRONG (`PROOF.md` L32, L34; `verify.py` L32–44, L91–101):**
   - `DFWMP(\lambda, < \nu)` is `\forall k \exists l \in [1, \lambda]: MP < \nu`, **NOT** `\neg DFWMP(\lambda, \ge \nu)` (`\exists k \forall l: MP < \nu`).
   - Counterexample: `WMP(1, < 0)` on `[1, -1^\omega]` is **FALSE**, whereas `\neg WMP(1, \ge 0)` is **TRUE**!
   - *(Note: naive per-edge `a - bw - 1 \ge 0` also fails for `l > 1`: `WMP(3, < 1/2)` on `[1, 0, 0]^\omega` has avg `1/3 < 1/2` TRUE, but `sum(-2w) = -2 < 0`!)*
   - **Fix:** Parameterize the `WMP` tracker in Step 2 with `\theta_m \in \{0, 1\}` (`\theta_m = 0` for `\ge, \le`; `\theta_m = 1` for `>, <`), with `w'_m = b_m w - a_m` for `\ge, >` and `a_m - b_m w` for `\le, <`, setting `L_m := p_m` (no negation!). Transition resets to `(0, 0)` iff `s + w'_m(e) \ge \theta_m`; else advances if `l < \lambda_m - 1`, else `\beta_m`. Update `PROOF.md` L62–64 (`\sum \ge \theta_m`, `\sum \le \theta_m - 1`, difference `\ge 1 \ge \theta_m`) and update `verify.py` `tracker_wmp_step` + Suite 1 to compare directly against `direct_wmp_holds(seq, lam, a, b, rel)` for all 4 `rel`s!
2. **BUG #2 — `Inf, Sup, LimInf, LimSup` under `\le, <` swap quantifiers (`PROOF.md` L39–42):**
   - L39–42 hold only for `{\ge, >}`. For `{\le, <}`:
     - `Inf(\le/<)`: `\exists k: \pi_m(e_k) = 1` (`Sup` tracker; CE `[-1, 1^\omega]` for `Inf(\le 0)`).
     - `Sup(\le/<)`: `\forall k: \pi_m(e_k) = 1` (`Inf` tracker; CE `[-1, 1^\omega]` for `Sup(\le 0)`).
     - `LimInf(\le/<)`: `\exists^\infty k: \pi_m(e_k) = 1` (`LimSup` tracker; CE `(-1, 1)^\omega` for `LimInf(\le 0)`).
     - `LimSup(\le/<)`: `\forall^\infty k: \pi_m(e_k) = 1` (`LimInf` tracker; CE `(-1, 1)^\omega` for `LimSup(\le 0)`).
   - **Fix:** Split Step 1's table by `{\ge, >}` vs `{\le, <}` (matching `Preliminaries.tex` L112 `Remark~\ref{rem:threshold0}(iii)`) and update Step 2 L81 accordingly (and add a quick check in `verify.py` Suite 1).
3. **BUG #3 — `PROOF.md` L109 recursive call passes `\Psi_p` without swapping `V_1, V_2`:**
   - When `p = 2`, passing `\Psi_p = \neg \Psi_1` while keeping `V_1, V_2` unswapped reverses Player 1/2's roles (concrete 3-vertex 2-color CE found in clean-room script). *(Note `verify.py` L186–193 swapped `t_owner`, so `verify.py` is fine!)*
   - **Fix:** Either swap `(V_1, V_2)` in `H'[T_c]` (matching `verify.py` L186), or pass `\Psi_1` unchanged and unpack `(R_1^{(c)}, R_2^{(c)}, \sigma_1^{(c)}, \sigma_2^{(c)})`!
4. **BUG #4 — `PROOF.md` L116, L126 & `verify.py` L220–241 (`\sigma_{\bar{p}}` omits reset when Player `p` exits `A_j` to `A_{j'}` with `j' < j`):**
   - `V(H'_j)` is `\bar{p}`-closed (so `\bar{p}` can't leave `H'_j`), **NOT** `p`-closed: Player `p` *can* move from `A_j` strictly into an earlier peeled region `A_{j'}` (`j' < j`; never into `W_p` or `j' > j`!).
   - **Fix:** In `PROOF.md` L116 & `verify.py` `make_pbar_machine` L220–241, whenever `v \in A_{j'}` with `j' < j` (in `att_j` or `sub_j`), reset into `A_{j'}`'s mode (`\sigma_{\bar{p}}^{(c_{j'})}` if `v \in R_{\bar{p}}^{(c_{j'})}`, else `att_{j'}`). In `PROOF.md` L126, replace the erroneous `"Player p can never force the play out of H'_j"` sentence with the exact proof that `A_j` has no `p`-edges into `V(H'_j) \setminus A_j` (so any exit strictly decreases `j`, forcing play to settle inside some `A_{j^*}` and win by prefix-independence). Also add a unit test in `verify.py` exercising a `p`-jump from `A_2` to `A_1`!
5. *(Minor nit)* `TARGET.md` L19 writes `"synthesis problem"` where `IntersectionRegular.tex` L234 says `"\prob"` (threshold problem).

## 5. Gate 1 R2 Re-Check (`2026-12-21T18:50:31Z`) — **PASS**
- **Fix 1 (`WMP` `\theta_m \in \{0, 1\}`):** Verified `PROOF.md` L30–37, L59–71 (`L_m := p_m`, `\theta_m = 1` for `>, <`, `\theta_m - (\theta_m - 1) = 1 \ge \theta_m`), and `verify.py` L32–45, L105–153 (direct comparison against `direct_wmp_holds(..., rel)` for all 4 `rel`s plus strict CEs).
- **Fix 2 (`Inf/Sup/LimInf/LimSup` 8-case swap):** Verified `PROOF.md` L39–49, L73–79, L87 and `verify.py` L48–77, L155–175 (`320` lasso tests).
- **Fix 3 (`H'_p[T_c]` role swap):** Verified `PROOF.md` L115 swaps `(V_p, V_{\bar{p}})` when `p = 2` (matching `verify.py` L275–282).
- **Fix 4 (`\sigma_{\bar{p}}` `j' < j` reset & finite descent):** Verified `PROOF.md` L122–124, L134 and `verify.py` L298–351 (asserts `j_cur <= j` and `j_cur < j` on exit from `R_{\bar{p}}^{(c_j)}`), plus 2 peel-reset regression tests (L572–590) and 5-dim heterogeneous e2e game (`WMP(2,<1/2), Inf(<=0), Sup(>=1), LimInf(<0), LimSup(>=1)`).
- **Nit (`TARGET.md` L19):** Clarifies `\prob` = threshold problem vs `CONCUR 2016` `"synthesis problem"`.
- **Independent AST scan & run:** `AUTHOR_AST_BAD: []`; `.venv/bin/python -B -W error -u targets/bruyere-1511.08334-bool-wisl-exptime/verify.py` exits `0` (`ALL SUITES PASS`).
