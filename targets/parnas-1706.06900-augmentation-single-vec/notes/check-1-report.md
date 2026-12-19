# Independent Mechanical & Statement Check — `parnas-1706.06900-augmentation-single-vec`

**Verdict: `PASS`** (independent zero-float exact verification + primary-source statement check + author `verify.py` AST & execution check).

## 1. Primary-Source & `CHARTER.md` L15 Statement Check

Checked directly against cached arXiv source `tools/.arxiv_cache/eprint/1706.06900.src` (`augmentjournalfinal.tex`, `v1`, 21 Jun 2017):

- **Section 6, Open Problem 1 (`augmentjournalfinal.tex` L2257–2267):** Verbatim match to `TARGET.md` L32–34 and `PROOF.md` L21–23.
- **Base graph, transitivity, acyclicity, Theorem 1 (`augmentjournalfinal.tex` L740–923):** Verbatim match; Theorem 1 proof L917–921 picks two sources `U, V` and augments with all vectors of `U \cup V`.
- **Rank-2 single-source lemma (`augmentjournalfinal.tex` L1875):** Matches `PROOF.md` L141.
- **`CHARTER.md` L15 completeness & transparency:** Cleanly disambiguates all three source-quantifier readings across both binary and Boolean rank:
  - Exact-2-source (`|sources| = 2`): **TRUE** for both ranks (Theorem 1).
  - Universal source pair (`∀ U_1 ≠ U_2`, matching Theorem 1's proof L917–921): **FALSE** for both binary (`A_bin`, `5×4`, plus infinite families) and Boolean (`A_bool`, `4×3`, unique at `n=4`, plus `A_bool ⊕ I_{d-3}` and simultaneous `5×4` witness `A_both`).
  - Existential source pair (`∃ U_1 ≠ U_2`): **FALSE** for binary rank (`A_bin`, exact 3 sources, 0 conflicting pairs, plus `I_t ⊗ A_bin` with `3^t` sources); Boolean existential reading is **transparently left open** beyond `n ≤ 4` exhaustive + Proposition 4c ruling out `A_bin`-type 3-source patterns in all dimensions (and `PROOF.md` §6 explicitly distinguishes non-basis augmentation vectors on `A_bin`).

### Minor non-blocking prose notes
1. `PROOF.md` L138 / `TARGET.md` L40 assert `"(and R_binary = 4) is strictly minimal"` for refuting binary Open Problem 1, while `PROOF.md` L143 proves `n = 5` is minimal (via `n ≤ 4`) and `R_binary ≤ 2` has 1 source without explicitly proving `R_binary = 3` at `n ≥ 5` cannot have `≥ 3` sources. Independent exhaustive check of all `3,173` canonical `n = 5, R_binary = 3` matrices (from all `792` row multisets of `{0..7}` with repetition) confirmed `max_src = 2` (so both `n = 5` and `R_binary = 4` are indeed minimal for `n ≤ 5`; whether `R_binary = 3` can have `≥ 3` sources at `n ≥ 6` was not checked in `PROOF.md`).
2. `PROOF.md` L150 (Lemma 2.1): uses that every base vector `u ∈ U` is used in representing at least one column `c` of `M`, forcing `u ≤ c` coordinatewise (sound by minimality of `|U|` and no all-zero columns).
3. `verify.py` L32 reports `2` AST `Name` hits for `float`/`complex` inside its own self-audit set literal `{"float", "complex"}`; actual float/complex literals, calls, and `ast.Div` counts are all `0`.

## 2. Independent Exact-Arithmetic Verification (`check1_parnas.py`)

Script saved at `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_parnas.py` (written from first principles before reading author's `verify.py`). Executed with `.venv/bin/python -B -W error -u`: **exit `0`**, all checks passed:

0. **Self-AST purity:** zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`, zero `math`/`cmath`.
1. **Theorem 2 (`A_bin`, `5×4`):** exact Leibniz `det(M) = -1`, exact 11 nonzero vectors in hyperplane `v_1 + v_2 = v_3 + v_5`, unrestricted base enumeration gives `R_binary = 4`, exact `13` bases (all inside `W`), exact `3` sources `S_0, S_1, S_2`, span sizes `9, 9, 6`, `0/36` failing pairs in `V × V`, `T = {00010, 01100, 10100} → R_binary = 5`, exact `3` non-basis conflicting pairs `{01100, 10110}`, `{01110, 10100}`, `{01110, 10110}`. (Boolean rank sanity check on `A_bin`: `R_bool = 3, 4 bases, 3 sources`.)
2. **Theorem 3 (`A_bool`, `4×3`):** `R_bool = 3`, `32` bases, `13` sources, exact `8/78` failing unordered source pairs, `U_1/U_2` verified sources with all `9` pairs keeping `R_bool = 3`, `T = {0101, 1000, 1100} → R_bool = 4`, plus `3×2` remark `[011, 111]` (`R_bool = 2, 3 sources`, every pair conflicts).
3. **Proposition 3b (`A_both`, `5×4`):** binary (`R = 4, 14 bases, 4 sources, 2/6 fail`, `S_0, S_1, S_2` verified); Boolean (`R = 4, 128 bases, 39 sources, 38/741 fail`, `B_0, B_1, B_13` verified).
4. **Block-diagonal lifting (`A_bool ⊕ I_1`):** `R_bool = 4, 32 bases, 13 sources, 8/78 fail`.
5. **Exhaustive minimality `n = 3` (`127` subsets) & `n = 4` (`1,991` `S_4`-orbits = `32,767` matrices):**
   - Binary: only `1` multi-source orbit `('0011', '0101', '1111')` (`R = 3, 3 bases, 2 sources`).
   - Boolean: unique universal-fail orbit `('0011', '0111', '1111')` (`R = 3, 32 bases, 13 sources`), `0` existential-fail orbits.
6. **Supplemental check (`n = 5, R_binary = 3`):** all `3,173` canonical matrices yielded `max_src = 2` (0 with `≥ 3` sources).

All pure proof steps (Theorem 1, Prop. 2a, Lemma 2.1, Theorem 2b, Prop. 4a Sperner, Prop. 4b Exact 3-Source Structure, Prop. 4c Boolean Intersection-Shrink) were read line-by-line and confirmed sound.

## 3. Author `verify.py` Audit & Run

- AST audit: `lines=628, floats=0, divs=0, float_names=2 (['float', 'complex'])` (both inside self-audit set literal).
- Execution: `.venv/bin/python -B -W error -u targets/parnas-1706.06900-augmentation-single-vec/verify.py` → **exit `0`**, `ALL VERIFICATION SUITES PASSED (ZERO FLOATS)` (Suites 0–6).
