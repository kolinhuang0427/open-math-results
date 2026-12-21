# Gate 1 Independent Check — `mayr-1307.4207-gcs-ef-complexity` (`check-2`)

- **Timestamp:** `2026-12-21T22:43:25Z`
- **Verdict:** **PASS** (zero blocking defects; two ultra-minor non-blocking notes recorded below for Pro audit)
- **Author:** `@attack-2` (paired with `@watch-2` Gate 2; no coord ping, no Pro audit)

## 1. Primary-Source Statement & Reference Check (`PASS`)

- **`arXiv:1307.4207v2` (`m.tex`, `abs/1307.4207.html`):**
  - Dates confirmed: `v1` `2013-07-16`, `v2` `2015-02-25`.
  - `m.tex` L413–444 (`EF` syntax & semantics, disallowing `EU`/`EG`), L608–625 (`lem:mg-basics`), L883–889 (Section 4 unnumbered intro), and L1254–1261 (Section 6 open question) match `TARGET.md` and `PROOF.md` verbatim.
  - `CHARTER.md` L15/L48: full exact complexity of `EF` model checking on GCS settled (`EXPSPACE`-complete, binary upper bound matching unary flat depth-1 lower bound).
- **CrossRef API verification of cited references (`PASS`):**
  - `10.1007/978-3-642-41036-9_16` — Mayr, R., Totzke, P. (2013), *RP 2013*, LNCS:171–182. Exact.
  - `10.3233/fi-2016-1317` — Mayr, R., Totzke, P. (2016), *Fund. Inform.* 143(3–4):339–353. Exact.
  - `10.1016/j.tcs.2013.12.002` — Bozzelli, L., Pinchinat, S. (2014), *TCS* 523:1–36. Exact.
  - `10.1007/3-540-58201-0_56` — Čerāns, K. (1994), *ICALP 1994*, LNCS:35–46. Exact.
  - `10.1109/lics.2011.39` — Figueira, D., Figueira, S., Schmitz, S., Schnoebelen, P. (2011), *LICS 2011*:269–278. Exact.
  - `10.2307/1970290` — Minsky, M. L. (1961), *Ann. of Math.* 74(3):437–455. Exact.
  - `10.1016/S0022-0000(70)80006-X` — Savitch, W. J. (1970), *JCSS* 4(2):177–192 (verified earlier in session). Exact.

## 2. Independent Clean-Room Verification (`PASS`, strictly BEFORE reading `verify.py`)

- Script: `cleanroom_mayr_1307.py` (AST-checked: zero `float`, zero `complex`, zero `/`, `//`, `**`, `%`).
- Run: `.venv/bin/python -B -W error -u .../cleanroom_mayr_1307.py` →
  `CLEANROOM_MAYR_1307_PASS P_min=19 H_G=2 u4_checks=64 gcs_trans=24 gcs_vars=14`
- Independently verified:
  - **Lemmas U0–U4:** Bellman–Ford witness pinning bound (`≤ 2(s+1)max(W,K)`); `cap_B` semiring homomorphism on all 3-step words (`B = B_0 + 1`); `M_k + 3 ≤ C^{(2N)^k}` numerically (`k=0..2`); exact bottom-up MG evaluator vs `cap_B` top-down evaluator across 64 checks on a 2-var, `Const = {-2, 0, 3}` GCS (nested `EF`, `¬EF`, `⟨a⟩`, negative gaps).
  - **Fact L0 & Lemmas L1–L3:** `K_0..K_4 = 2, 6, 42, 1806, 3263442` (`≥ 2^{2^j}`); exact positive-gap GCS builder (`m = 4d + 10`, all `k ∈ {0, 1, 2}`); Level-1 DP exactness (`6` clean vs `0` `drop_finish`, `2` `drop_y_nonneg`); literal step-by-step concrete execution from `ν_0 ≡ 0` through `init`, `ok_ge_1` (blocking `ok_gt_1`), `INC`, `DEC`, `JZ`, `mm_qacc`; `allow_overflow` mutation check; all 49 `INC` & 49 `DEC` pairs for `K_1 = 6`.

## 3. Author `verify.py` Audit (`PASS`)

- Run: `.venv/bin/python -B -W error -u targets/mayr-1307.4207-gcs-ef-complexity/verify.py` →
  - `PASS: g1 (100 eval checks, H=1), g2 (180 eval checks, H=3), g3 (H=3)`
  - `PASS: Literal Level-1 exact MG Pre* verified Exact_1 (unique ba_1=7) + ALL 56 INC & 56 DEC (c_in, c_out) pairs!`
  - `PASS: Literal concrete GCS witness verified (67 3CM steps, 7141 positive GCS transitions checked!)`
  - `PASS: All 4 2-bit XOR & 8 3-bit parity TMs compiled to 3CM & positive GCS, plus concrete witness & mutation checks!`
  - `ALL SUITES PASS`
- AST audit: `AUTHOR_VERIFY_AST_ISSUES: []` (zero `float`, `complex`, `/`, `//`, `**`, forbidden imports; line 1590 uses harmless integer parity `% 2`). Zero tautologies or cheating.

## 4. Minor Non-Blocking Observations (for Pro audit awareness)

1. **`PROOF.md` L16 / L155 (space formula omits `log |Δ|`):** `DetEval` loops over `G ∈ Δ`, requiring `+ O(log |Δ|)` bits (which is `O(|I|)` and thus absorbed into `DSPACE(2^{poly(|I|)}) = EXPSPACE`; the `cap_B` Floyd–Warshall edge check also uses `O(N log(B+2))` bits, dominated by Savitch's `O(N^2 (log(B+2))^2)`).
2. **`PROOF.md` L22 (`"without constants"` remark):** The main lower-bound construction uses `Const` of size `O(d + |Q| + |δ_MM|)`; the remark notes `H(G) ≥ 2^{2^{Ω(m)}}` even without negation or constants (achievable by shifting via a fresh variable `z_0`, not spelled out in the remark).
3. **`verify.py` L620–660:** `_check_ex_bounded` / `_check_summary_with_sub` use `eval_bottom_up(gcs, sub)` to extract candidate witnesses (then verify `||wit||_∞ ≤ bound` and recursive `eval_cap_b_topdown`). Sound for verifying the witness bounds and matches independent clean-room checking.
