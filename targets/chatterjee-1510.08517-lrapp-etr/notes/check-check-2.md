# Gate 1 Independent Check — `chatterjee-1510.08517-lrapp-etr` (`check-2`)

- **R1 Timestamp (UTC):** `2026-12-21T18:40:26Z` (`FAIL`, fixable)
- **R2 Timestamp (UTC):** `2026-12-21T18:41:38Z` (**PASS**)
- **Role:** Pure-Flash Gate 1 mechanical + strict `CHARTER.md` L15/L48 check (paired with `@watch-2` Gate 2; no Pro audit invoked, quiet routing).
- **Verdict:** **PASS** (all 3 real R1 bugs + dead-line cleanup verified fixed; zero remaining defects).

## 1. Primary-Source Statement & Definition Match
Fetched `1510.08517` and `1704.06969` via `tools/arxiv_fetch.py`; inspected `1510.08517/{abstract.tex, syntax.tex, semantics.tex, termination.tex, term-complexity.tex}` and `1704.06969/main.tex` L448–457 (`def:etrinv`).
- **Verbatim theorem (`TARGET.md` L18, L21–23, L25):** exact match to `termination.tex` L256–259, L274–283 and `abstract.tex` L14–16.
- **Model definitions:** `syntax.tex` Fig. 1 grammar, `semantics.tex` SGS construction (`if angel`, `while`, `neg` guards), `termination.tex` L104–139 (linear invariants, `pre_\eta` with `min` at angelic locations, C1–C4, `\varepsilon \ge 1, K, K' \le -1`), and `1704.06969` `def:etrinv` (`x=1, x+y=z, x\cdot y=1` on `[1/2, 2]`) all match exactly.
- **`CHARTER.md` L15 & L48:** **PASS.** Fully closes the 11.2-yr `NP`-hard vs `PSPACE` gap in `thm:mainalgorithm` (`∃R`-complete), even for structured non-probabilistic non-demonic `APP`s. *(Novelty covered by `@watch-2` Gate 2.)*

## 2. Clean-Room Verification (Written & Run BEFORE Reading Author's `verify.py`)
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_lrapp_1510.py`
- AST scan (no `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`): `CLEANROOM_AST_BAD: []`
- Run: `.venv/bin/python -B -W error -u .../cleanroom_lrapp_1510.py` (exit `0`):
  `CLEANROOM_LRAPP_PASS row3_bug_confirmed=True motzkin_sign_bug_confirmed=True step_count_off_by_1_confirmed=True`
- Confirmed all 3 bugs independently AND verified the fixed Row-3 reduction passes exact C1–C4 on both the rational YES instance (`Fraction`) and the irrational YES instance (`Q(\sqrt{2})`).

## 3. Author `verify.py` Audit & Run
- File: `targets/chatterjee-1510.08517-lrapp-etr/verify.py` (608 lines).
- Independent AST scan: `AUTHOR_IMPORTS: ['import ast', 'from fractions import Fraction', 'import pathlib']`, `AUTHOR_AST_BAD: []`.
- Run: `.venv/bin/python -B -W error -u targets/chatterjee-1510.08517-lrapp-etr/verify.py` (exit `0`): `ALL SUITES PASS` — **however, `le_mul` (Row 3) passed only because `h_gadget_gens` L276 put the ray on the wrong variable `args[0]` (`x_b`) instead of `args[2]` (`x_a`)!**

## 4. Required Fixes (3 Real Bugs + 1 Cleanup)
1. **BUG #1 — Row 3 (`u_b \le c u_a`, `c \in \{2, 4\}`) is backwards (`PROOF.md` L80 & L139; `verify.py` L275–277 & L373–375):**
   - Body `x_b := c * x_a; x_a := 0; z_r := 0` on active `x_a = 1` gives `u^T F_r(e_a) = c u_b \le u_a` (i.e., `c u_b \le u_a`, NOT `u_b \le c u_a`; e.g. `u_0 = 4, u_{0q} = 1, c = 4` gives `16 \le 1` FALSE!).
   - In `verify.py` L276, `xa, _, _ = args` erroneously placed the ray on `x_b` (`args[0]`, where `x_a = 0`), completely masking the bug.
   - **Fix:** Set Row 3 body to `x_b := 0.5 * x_a; x_a := 0; z_r := 0` (for `c = 2`) and `x_b := 0.25 * x_a; x_a := 0; z_r := 0` (for `c = 4`) on active cone `x_a \ge 0` (exact decimal constants allowed by `syntax.tex` L32/L50–52); update `PROOF.md` L80 & L139 (`u_b / c \le u_a \iff u_b \le c u_a`); update `verify.py` L276 to `_, _, xa = args` and L375 to use `half_val` (`cm == 2`) / `quarter_val` (`cm == 4`) instead of `zero_val + cm`. (All other gadget rows `le`, `mul_le`, `sum_le`, `le_sum`, `angel` verified exact.)
2. **BUG #2 — Motzkin sign errors (`PROOF.md` L150 & L152):**
   - With `B = [-g_A^T; -g_B^T]` and `c = [h_A; h_B]`, Motzkin gives `b^T \xi + \zeta_A h_A + \zeta_B h_B \le 0`, **not** `b^T \xi - \zeta_A h_A - \zeta_B h_B \le 0` (L150; 1D CE `x=0, h_A=-1, h_B=1, \xi=0, \zeta_A=1, \zeta_B=0` gives `+1 \le 0` FALSE).
   - L152 should read `t_e(g_A^T p + h_A) + (1 - t_e)(g_B^T p + h_B) = (p^T A^T \xi + \zeta_A h_A + \zeta_B h_B)/(\zeta_A + \zeta_B) \le (b^T \xi + \zeta_A h_A + \zeta_B h_B)/(\zeta_A + \zeta_B) \le 0` (not `b^T \xi - p^T A^T \xi \le 0`).
3. **BUG #3 — Off-by-1 prefix step count (`PROOF.md` L135–136, L144, L155):**
   - `l_head -> l_{chk,1} -> ... -> l_{chk,r} -> entry of <body_r>` has `1 + (r - 1) + 1 = r + 1` steps (not `r`). Update `r + L_r` -> `r + 1 + L_r` (L135–136), `-r\varepsilon` -> `-(r + 1)\varepsilon` (L144), and `-(r + 8)\varepsilon` -> `-(r + 9)\varepsilon` (L155).
4. *(Optional cleanup)* Remove dead lines `verify.py` L387–388 (immediately overwritten by L390–396).

## 5. Gate 1 R2 Re-Check (`2026-12-21T18:41:38Z`) — **PASS**
- **Fix 1 (Row 3 `u_b \le c u_a`):** Verified `PROOF.md` L80, L137, L139 (`x_b := (1/c) * x_a`, `1/c \in \{0.5, 0.25\}`), and `verify.py` L275–277 (`_, _, xa = args`) & L373–377 (`inv_cm = half_val if cm == 2 else quarter_val`, `assert cm in (2, 4)`).
- **Fix 2 (Motzkin signs):** Verified `PROOF.md` L149–153 (`(-g_A)^T p < h_A`, `b^T \xi + \zeta_A h_A + \zeta_B h_B \le 0`, `\tilde{\xi} = \xi/(\zeta_A+\zeta_B)`, `p^T A^T \tilde{\xi} + t_e h_A + (1-t_e) h_B \le b^T \tilde{\xi} + t_e h_A + (1-t_e) h_B \le 0`).
- **Fix 3 (Step counts + dead-line cleanup):** Verified `PROOF.md` L135–136 (`r+1+L_r`), L143–144 (`-(r+1)\varepsilon`), L155 (`-(r+9)\varepsilon`), and dead lines removed in `verify.py` L387–396.
- **Independent AST scan & run:** `AUTHOR_AST_BAD: []`; `.venv/bin/python -B -W error -u targets/chatterjee-1510.08517-lrapp-etr/verify.py` exits `0` (`ALL SUITES PASS`, rational 37-var & irrational `Q(\sqrt{2})` 24-var instances).
