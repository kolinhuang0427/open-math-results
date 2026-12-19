# Independent Zero-Float & CP-SAT Verification (`check-3`)

**Target:** `targets/flm-cs0310034-min-stab-triang/`  
**Verdict:** **PASS** (zero blocking gaps, zero mathematical flaws; 3 tiny harmless precision/editorial nits noted below)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`0310034`, `stabbing number`, `crossing number triangulation`, `TOPP 20`, `lübbecke`).
- **Scope exclusions (`TARGET.md` L44–50, `PROOF.md` L20):** Honestly excludes edge-stabbing `St-\Delta(P)`, general-position point sets (no 3 collinear), and constant-factor approximation algorithms.
- **Coverage note:** Checked verbatim statement quoted in `TARGET.md` / `PROOF.md` and confirmed `verify.py` (no local tarball under `tools/.arxiv_cache/eprint/cs0310034*`).

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int`/`Fraction` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/flm-cs0310034-min-stab-triang/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **`BDW^(L)(m, y_0)` (`m = 4, 5, 6, 7, 8, 12, 16, 32`):**
  - Exact Degree-Balance Invariant (Lemma 3(1)): `deg_down - deg_up == -1` at `L_0[0]`, `<= 0` elsewhere; `deg_up - deg_down == -1` at `L_1[0]`, `<= 0` elsewhere.
  - Steep-line bound (`|s| >= 2d/sp`): max `21 <= 94 = 12 h_max + 10` at `m = 32`.
  - Off-center strip bound (`y <= y_0`): max `49 <= 82 = (3/2)m + 4 h_max + 6` at `m = 32`.
  - Arbitrary shallow-line bound (`|s| < 2d/sp`, Case 2 second-wall check): max `56 <= 98 = 2m + 4 h_max + 6` at `m = 32`.
- **Lemma 4 + Case 1/2/3 scale & budget inequalities:** Verified exact integer inequalities across ALL `n, m in {1, 2, 5, 10, 25, 50}`, including the tighter `2 M_max + 4 h_max + 6` second-wall bound in Case 2 (`c2_exact < 4 M_base`) and `|s|*(L_W + alpha) < d` in Case 3(3).
- **8-vertex hollow literal square gadget (global exact CP-SAT over all triangulations):** `min(H + V) = 9`, `(H <= 4 and V <= 4)` is `INFEASIBLE`.

## 3. Line-by-Line Audit of `PROOF.md` (with 3 Tiny Harmless Nits)

- **L12–32 (Fact 1, Prop. 1, Prop. 2 `(3, B2)-SAT`):** Sound.
- **L42–69 (Lemmas 1–2, incl. sealing claim):** Sound (all wedge geometry, Case 1/2 left-cap triangles, and `i = 0` sealing contradiction verified airtight).
- **L77–98 (BDW & Lemma 3):** Sound.
  - *Nit 1 (L89):* For `extra = 1` on `BDW^{(R)}`, `verify.py` L587 attaches `p_{ex}` (`H0[-mR - 1]`) only to `a_R^{bot}` and `H1[-mR]`, giving `deg_down = 1, deg_up = 1` (difference `0 <= 0`, NOT `deg_up = 2, diff = -1`), which still satisfies Lemma 3(1) and Case 3(4) cleanly since `p_{ex}` is not an outermost endpoint. (Also `L95` omits writing `L_1[m-1]` explicitly: `deg_down = 1, deg_up = 1 => diff = 0 <= 0`.)
- **L108–169 (Section 4 & Lemma 4):** Sound (all `4(R+C)` wedges empty, `|s| > 0.9/(2N+4) > 2d/sp`, polynomial coordinates `B = O((n+m)^4 log(n+m))`).
- **L177–200 (Lemma 5 soundness):** Sound (`FullBot/FullTop` sealing, 5-bar `VarBand(i)` logic, 5 horizontal sub-slabs giving `|T_box| >= 10`, forcing `i_above = 0` on every FALSE column).
- **L206–243 (Lemma 6 completeness):** Sound.
  - *Nit 2 (L232):* Case 2 states *"while the other contributes at most `2 M_max + 8`"* — a slope `|s| < 2d/sp` leaving the central strip can traverse pyramid edges at rate `<= 1.5/sp < 2/sp`, giving the rigorous bound `2 M_max + 4 h_max + 6`, which still passes inside `(R+C)(48 h_max + 100)` (`24(R+C) + 24C + 8 <= 48(R+C)` since `R >= 4`; verified `c2_exact < 4 M_base` for all `n, m in {1..50}`).
  - *Nit 3 (L236):* Width left of `x_L` up to `BL_g` is `<= L_W + alpha` (rather than `<= L_W`), giving `|s|*(L_W + alpha) <= (d/(4 L_W))*(L_W + alpha) < d` (since `alpha << L_W`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/flm-cs0310034-min-stab-triang/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`2/2` CP-SAT gadget soundness, `2/2` exhaustive all-lines rotational sweeps `1v_1c_T/F` `GLOBAL_MAX = 96 == K*`, `2/2` multi-variable/3-SAT triangulations `2v_3c_TT` `126` & `3v_3c_3SAT` `148`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [823]` (line 823 is `isinstance(node.value, float)` inside `verify_ast_zero_float()` itself).
