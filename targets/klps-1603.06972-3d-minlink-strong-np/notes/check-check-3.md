# Independent Zero-Float 3D Geometry & Cheat-Stress Verification (`check-3`)

**Target:** `targets/klps-1603.06972-3d-minlink-strong-np/`  
**Verdict:** **PASS** (zero blocking gaps, zero mathematical flaws; 4 tiny harmless precision/editorial nits noted below alongside `#1054`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1603.06972`, `minlink`, `minimum-link`, `kostitsyna`, `polishchuk`).
- **`tools/.arxiv_cache/eprint/1603.06972/spider.tex`:**
  - `L1263`: exact verbatim match (*"The biggest remaining open problem is whether pseudopolynomial-time algorithms are possible for the problems: our reductions are from 2-PARTITION, and hence do not show strong hardness."*).
  - `L632`: confirms `1603.06972` explicitly allows `$0$-width slits` in its hardness domain model.
- **Scope exclusions (`TARGET.md` L22–25, `PROOF.md` L14):** Honestly excludes 2D `MinLinkPath^{1,2}`, free-bend `MinLinkPath^{3,3}` (`TOPP #22`), edge-bend `MinLinkPath^{1,3}`, terrain-restricted `MinLinkPath^{2,3}`, and strictly positive-clearance non-touching obstacles; notes `O(n)`-bit rational witness bends match `1603.06972` §2.1.
- **Coverage note:** Verified locally against `arXiv:1603.06972` (`spider.tex`).

## 2. Independent Zero-Float 3D Geometry & Cheat-Stress Verification (`notes/check-check-3.py`)

Written strictly from `spider.tex` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int`/`Fraction` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/klps-1603.06972-3d-minlink-strong-np/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (Base-3 `{-1, +1}` uniqueness):** Exhaustive for all `n = 1..5` (correct `u_n == 0`, every wrong sequence `|u_n| >= 8`).
- **Cheat-path stress tests:**
  - Outer-wall bends & cross-lane jumps (`|v(zeta_q)| >= 193`, `zeta_q in {0..4}`, `zeta_v in {10, 20, 30}`, `p_v in {-1, 0, +1}`): **`|v(35)| >= 31 > 3`** in every case!
  - Max exit deviation at `z = z_j`: **`|u(40)|, |v(40)| <= 7`**!
  - `ID_CHECK_X` / `ID_CHECK_Y` collinearity check: blocks `u(0) = 10^{-6}` / `v(0) = 10^{-6}`!
  - Wrong-bit `POP_X_PUSH_Y` check: blocks `u_in = E(0, 1, 1)` with `p = +1`!
- **Full exact `Fraction` 3D segment-vs-wedge/pyramid verification:** Verified closed 3D segments clear ALL triangular wedge interiors (`|u|<=3, |v|<=3`, `zeta in [5, 35]`) AND ALL 4 square-base pinhole pyramids (`max(|u|,|v|) > (3/2)|dz|`) at `zeta = 20`, plus exact integer corner coordinates and non-crossing separation `>= 25` (`>= 19` solid rock) including the `0 -> 400` vs `0 -> 200` tautology-clause tube pair!

## 3. Line-by-Line Audit of `PROOF.md` (with 4 Tiny Harmless Nits)

- **L26–29 (Lemma 1):** Sound.
- **L42–53 (Lemma 2):** Sound (`dz/dx` sign alternation forces `ell >= K` and rules out bends inside `zeta in (5, 35)` on tube walls or knife-edge slits).
- **L55–97 (Tubes, slits & Lemma 3):** Sound.
  - *Nit 1 (`L84` vs `L145`):* Co-planar `\zeta = 20` pinholes (`ID`, `ID_CHECK_X`, `ID_CHECK_Y`) use 4 exact-integer 5-vertex square-base pyramids (base slope `3/2 = 1.5 >= 15 * 0.1`), not 6-vertex wedge prisms.
  - *Nit 2 (`L87`, Lemma 3(1)):* When `b = 0` satisfies `C_{c+1}` (`0 -> 400`) and `b = 1` does not (`0 -> 200`), label them `(T_1 = 0->200, T_2 = 0->400)` so `y_{in,1} <= y_{in,2}, y_{out,1} <= y_{out,2}` holds literally (same `>= 25` center gap, `>= 19` rock separation).
  - *Nit 3 (`L90` parenthetical):* Typo wrote `40 - \zeta_v` instead of `\zeta_v` and `(31.67, 147.75, 489.00)` instead of `(503.5, 151.75, 34.5)` — `L94`'s rigorous proof (`193/6 = 32.16... > 3`) is exact.
  - *Nit 4 (`L97`):* `v(0) = 193` with `v(30) = +1` gives `-31.0` (`|v(35)| >= 31 > 3`), while `v(30) = -1` gives `-100/3 = -33.33...` — both `>> 3`.
- **L103–147 (Assembly, Soundness, Completeness, Size):** Sound (`Writer` `2n` legs, `m` alternating `X->Y`/`Y->X` sweeps `m(2n+2)` legs, `Final` leg `1`, exact integer vertices in `[0, 160K] x [-200, 1300] x [0, 40]`, `O(nm)` time). Also note `L120` omits both `0` and `200` fan-in tubes on `r = n - 1` (leaving only `SAT` lanes `{400, 600, 800, 1000} -> 800`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/klps-1603.06972-3d-minlink-strong-np/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`Lemma 1` `n=1..5`, `Lemma 3` exact 3D integer geometry, `35/35` `3-SAT -> 3D MinLinkPath^{2,3}` raw 3D ray checks).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
