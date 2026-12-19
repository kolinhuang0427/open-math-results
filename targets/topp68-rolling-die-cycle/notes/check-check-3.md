# Independent Zero-Float 24/48-Pose Die-Rolling & CP-SAT Verification (`check-3`)

**Target:** `targets/topp68-rolling-die-cycle/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`topp 68`, `rolling die`, `uljaj`, `plesnik`).
- **Scope disclosures (`TARGET.md` L24–29, `PROOF.md` L8, L27):** Cleanly credits L. Uljaj (`github.com/luljaj/rolling-die-np`, Dec. 2026, Apache-2.0, path-only) for the `13x3` rigid / `20x5` 4-core switch templates and planar-digraph-to-strip framework; proves every step from Plesník (1979) onward self-containedly; honestly excludes square boards (`W = H`), fixed aspect ratios, cycle uniqueness (disproved `30x9` by De Biasi 2012), and non-standard dice.
- **Note:** Confirm `edemaine/topp:Problems/P.000068` live text noted in `#1147`/`#1150` (`"The complexity of deciding whether a fully labeled rectangle admits a rollable Hamiltonian cycle remains open."`).

## 2. Independent Zero-Float 24/48-Pose Die-Rolling & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/topp68-rolling-die-cycle/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Section 1 (`SO(3, Z)` cube group):** `24` `RH` and `24` disjoint `LH` poses; unique `(top, dir, next_top)` determination; chirality lock `(0,0)=1, (1,0)=4, (0,1)=5` satisfied uniquely by `RH` pose `(1,2,3)` and `0` `LH` poses.
- **Section 4 (`q(x) = (4 - x) mod 10`):** Maps `[4,3,2,1,0,9,8,7,6,5] -> [0..9]`, swaps `M_L <-> M_R`, and maps physical gaps `4, {0,2}, {6,8}` to logical gaps `9, {1,3}, {5,7}`.
- **Lemma 6 (4-core `20x5` switch band, ALL 4 phases `a mod 4 in {0..3}`):** Columns `0, 4` match `bg(r, a)` and `bg(r, a+4)` on all `20` rows; all collar rows constant; each `2x5` core has exact unique covers `{L, R}` matching `switch_pose`; all `16` sequences in `{L, R}^4` tested -> ONLY `LRLR` (`M_L`) and `RLRL` (`M_R`) are cycle-free.
- **Literal 24-pose & 48-pose (`RH + LH`) `AddCircuit` CP-SAT (zero Lemma 4/5/6 shortcuts, full post-solve step-by-step roll + wrap-around check):**
  - `empty_5x6_RH`: `UNSAT`
  - `oneLoop_37x6_RH`: `SAT` (`p_0 = (1, 2, 3)`)
  - `oneLoop_37x6_LH`: `UNSAT`
  - `oneLoop_37x6_ANY48` (`RH + LH`!): `SAT` (`p_0 = (1, 2, 3)`)
  - `twoLoops_53x6_RH`: `UNSAT`
  - `switch0_oneLoop_57x6`: `SAT` (`p_0 = (1, 2, 3)`)
  - `switch0_alone_25x6`: `UNSAT`

## 3. Line-by-Line Audit of `PROOF.md`

- **L33–45 (Section 1 `NP` & die algebra):** Sound.
- **L50–63 (Section 2 Plesník 1979 & Lemma 1 tree criterion):** Sound (`|V(K)| = 2n - 1`, `sum deg_K(u') = n - 1` forces `in_H(u) = 1`, removing leaves leaves a spanning tree with `in <= 1, out <= 1`, i.e., a directed `s`-`t` path).
- **L69–82 (Section 3 planar wiring & Lemma 2):** Sound (`2 - b_i = V_i - E_i => sum b_i = 2c - (2n-1) + (2n-2) = 2c - 1`).
- **L88–119 (Section 4 strip compilation & Lemma 3):** Sound (`q(x) = (4-x) mod 10`, noncrossing minimum-span consecutive pair, `slide_left`, `slide_right`, `closed_cup`, `bottom_closure`).
- **L125–168 (Section 5 `R_cyc` & Lemmas 4–6):** Sound (`y = 1` constant `4` and `y = 3` constant `3` force unique top matching + `RH` `(1,2,3)` at `(0,0)` + `B(0,x)` into row `4`; `y_bot - 1` constant `3` forces unique bottom matching + `B(3,x) -> B(0,x)`; `rigid` `13x3` & `switch` `20x5` zero side crossings and exact seam poses).
- **L173–181 (Section 6 Theorem & all 4 start/pose/chirality variants):** Sound (`O(N^3)` board area, `O(1)` per cell).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/topp68-rolling-die-cycle/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (Section 1 `SO(3,Z)`, Section 2 `W in {6,8,10,12}`, Section 3 `24/24` rigid cases, Section 4 `4` phases & `16` core combos, Section 5 2-coloring identities, Section 6 `9/9` full 24-pose CP-SAT tests incl. right-wall mirror rigid).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [26]` (line 26 is `isinstance(node.value, (float, complex))` inside `check_no_float_or_div()` itself).
