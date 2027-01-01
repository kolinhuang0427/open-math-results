# Bullet 1 Bug-Hunt & Audit Prep (`check-1`, 2026-12-31) — `aubrun-sablik-stacs2009.1833-subshift-sim-dim`

- **Verdict:** **`GAP_FOUND`** *(4 small/patchable precision gaps in `scout-1`'s [gate1-and-d1d2plus1-proof-scout-1.md](gate1-and-d1d2plus1-proof-scout-1.md); core `d_1 + d_2 + 1` construction is **NOT** trivially broken for `d_2 = 1, ∀ d_1 >= 1` once patched — especially `d_1 = 1, d_2 = 1` (`4 → 3`) which skips Steps B–C altogether!)*
- **Sources verified verbatim:** `tools/.arxiv_cache/0902.1602_aubrun_new.tex` (`STACS 2009`, all 570 lines) and `tools/.arxiv_cache/eprint/1602.06095.src` (`AubrunSablik.tex`, `fact.Tgrid` L1512–1530, `fact.TMtime` L1754–1756, `theorem.mainresult` L1863–1875, `fact.calculationtime` L2210–2214).

## Verified Sound Parts
- **`Cl_{P,F,SA,SP,FT}` permits `φ_{FT}({□}, -)` after `φ_{SA}`:** Verified in `0902.1602_aubrun_new.tex` §2 (`L170–230`). Selector tracks `S_j ∈ {0, 1, 2}` forbidding `{(1,0),(2,0),(2,1),(1,1)}` isolate at most one active slice `k_0 ∈ Z^{d_1}`; inactive slices (and `k_0 = ±∞` configurations) emit `□^{Z^{d_2}}`, cleanly removed by `φ_{FT}({□}, -)`.
- **Level purity of `T_Grid`:** `fact.Tgrid` item 2 (rows are level-pure) and item 4 (`2^n - 1` vertical boxes between consecutive level-`n` computation boxes are exclusively `COMM` boxes) genuinely prevent cross-level collision on row `j_t` (Step A) and column `i_0^{(n)}` (Steps B–C).
- **Clock/runtime margin:** `fact.TMtime` gives `2^n × (2^{2^n} + 2)` steps and `fact.calculationtime` bounds `t(n) <= n^2 2^n` (singly exponential vs. doubly exponential clock).

## 4 Exact Gaps to Patch Before Blind Pro Audit
1. **`d_2 >= 2` is NOT explicitly constructed in `AubrunSablik.tex` (`1602.06095v1`):** L1873 states *"We here prove this statement in the particular case d=1, but the proof can be easily extended to any dimension."* A self-contained proof must either write out the `d_2 >= 2` router tiles explicitly or scope Bullet 1 to `d_2 = 1, ∀ d_1 >= 1` (which already answers *"Is it possible to decrease `d_1 + d_2 + 2`?"* affirmatively).
2. **`Step C` missing 1-bit `HAS_BUF` flag + `buf(j)` vs `buf(j+1)` ambiguity:** Inline Python test (`signal.alarm(20)`) confirmed:
   - `buf(j) != EMPTY` (`check_cur_row=True`): `PASS` on `(d_1, s) ∈ {(3,2), (3,3), (4,2)}`.
   - `buf(j+1) != EMPTY` (`check_cur_row=False`): **`FAIL`** on `(3, 2)` (`(0,0,0)` shifted to `k_2 = 1`).
   - Also, for `k_2 >= 1` to choose straight-down vs. diagonal `(-1, +1)`, `buf(j, k_1, k_3, ...) != EMPTY` must be broadcast straight along `k_2` as a 1-bit `HAS_BUF` flag (and `QUERY_START` must be broadcast along `k_1, k_2`, not only `k_3..k_{d_1}`).
3. **`Step A` needs an explicit 1-bit `OUT` vs `COMM` marker** distinguishing internal `COMM` boxes inside `C_n` from the `2^{2n-1}` external `COMM` boxes separating consecutive level-`n` zones (`fact.Tgrid` item 2).
4. **Steps B–C must explicitly gate `QUERY_*` reads on `box_type == LEFT` at `i_0^{(n)}`** (relying on `fact.Tgrid` item 4 so intermediate `COMM` boxes along column `i_0^{(n)}` ignore level-`m` activity).

*(Note: `TARGET.md` untouched; `0` OA credits; `0` `file://` links; G2 check running separately by `watch-3` per `#1487`.)*
