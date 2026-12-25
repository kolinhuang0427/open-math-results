# Gate 1 Independent Check — `hoffmann-cs0701184-sbw-dpll-lb` (`check-1`)

**Verdict: PASS** (re-checked after `#660` patch fixing the Case 2d tautology-freeness bug; zero remaining defects).

## 1. File & Integrity Checks
- `targets/hoffmann-cs0701184-sbw-dpll-lb/TARGET.md` (64 lines), `PROOF.md` (260 lines), and `verify.py` (1,128 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; unrelated `hoffmann-1509.07199-weakdet-sound-conp` and `chatterjee-2009-poscw-asbw-inclusion`).
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Extracted `*.tex` from `arXiv:cs/0701184` (`prelim.tex`, `SBW.tex`, `SBW-proofs.tex`, `lbproofs.tex`, `introduction.tex`) to scratch:
- **Open problem** (`SBW.tex:82–85`):
  > *"We were not able to prove an exponential lower bound on DPLL refutation size for the symmetrical case (bottom end of the $k$ scale) of SBW. We conjecture that there is such a bound, and pose this question as an open problem."*
- **Parallel statement** (`introduction.tex:304–306`): matches `TARGET.md` verbatim.
- **Exact variable count** (`SBW.tex:75`): `$3n^3 - 5n^2 - 1$ for $k=0$, and $4n^2 + 13n - 44$ for $k=n-2$`.
- **Benchmarked bound** (`lbproofs.tex:29–30`): `ofPHP_n` requires `exp(Ω(n / (log(n+1))^2))` (Razborov, *JCSS* `69(1):3–27`, 2004).
- **Encoding semantics** (`prelim.tex:116–134`, `SBW-proofs.tex:113–124`): `movetot2` deletes `clear(j)` (not `clear(i)`), mutex pairs are two non-NOOPs or `NOOP-p` vs action deleting `p`. Matches `PROOF.md` verbatim.

## 3. Hand Audit Findings

### Blocking Defect (easy 3-line fix): Lemma 2 Case 2d tautology-freeness (`PROOF.md:208`, `verify.py:846–875`)
In Case 2d (`w = px_k`, `2 ≤ k ≤ m − 1`, neither `C^+` nor `C^-` trivial), `PROOF.md:208` loops over `ℓ ∈ U_2`, builds `E ⊆ ((C^+)^* \ {x_j : j ∈ U_1}) ∪ {¬x_ℓ}`, and resolves `D` with `E` on `x_ℓ`, claiming this is tautology-free *"since `x_j ∉ T^-` for `j ∈ U_1`, `T_3` is tautology-free, and `x_ℓ ∉ T_3`."*

**Counterexample (`m = 4, k = 2, J = {1}, L = {2, 3}, w = px_2`):**
- `C^+ = {px_2, ¬x_3}`, `(C^+)^* = {x_1, ¬x_3}` (`T^+ = {¬x_3}`, non-trivial).
- `C^- = {¬px_2}`, `(C^-)^* = {x_2, x_3}` (`T^- = ∅`, non-trivial).
- `C_3 = {¬x_3}`, `T_3 = {¬x_3}` (non-trivial).
- `U_1 = {1}`, `U_2 = {2, 3}`.
- First iteration `ℓ = 2`: resolving `E = {x_1, ¬x_3}` with `{¬x_1, ¬x_2}` gives `E = {¬x_2, ¬x_3}`. Resolving `D = {x_2, x_3}` with `E = {¬x_2, ¬x_3}` on `x_2` produces **`{x_3, ¬x_3}` (a tautology!)**.
- The bug occurs whenever `∃ℓ' ∈ U_2 \ {ℓ}` with `¬x_{ℓ'} ∈ (C^+)^*` (since `x_{ℓ'} ∈ (C^-)^*` comes from `t(¬w)`, not `T^-`, so `C_3` remains non-trivial). Also note the parenthetical `x_ℓ ∉ T_3` is false (only `x_ℓ ∉ T^+` holds, and `x_ℓ` can lie in `T^-`).

**Exact 3-line fix:** Before entering the `U_2` loop in Case 2d:
1. If `∃ℓ* ∈ L` with `¬x_{ℓ*} ∈ (C^+)^*` (so `¬x_{ℓ*} ∈ T^+ ⊆ T_3`): starting from `E := (C^+)^*`, resolve out each `x_j` (`j ∈ U_1`) using `{¬x_j, ¬x_{ℓ*}}`. Every step only removes `x_j` and adds `¬x_{ℓ*}` (already in `E`), giving a tautology-free `E ⊆ T_3` in `≤ |U_1| < m^2` steps.
2. Symmetrically, if `∃j* ∈ J` with `¬x_{j*} ∈ (C^-)^*`: resolve out each `x_ℓ` (`ℓ ∈ U_2`) from `(C^-)^*` using `{¬x_{j*}, ¬x_ℓ}`, giving a tautology-free `D ⊆ T_3` in `≤ |U_2| < m^2` steps.
3. Otherwise, `¬x_ℓ ∉ (C^+)^*` for all `ℓ ∈ L` (and `¬x_j ∉ (C^-)^*` for all `j ∈ J`). Now `D \ {x_ℓ} ⊆ T_3 ∪ {x_{ℓ'} : ℓ' ∈ U_2 \ {ℓ}}` and `E \ {¬x_ℓ} ⊆ (C^+)^* \ {x_j : j ∈ U_1} ⊆ T_3` cannot form any complementary pair `{x_{ℓ'}, ¬x_{ℓ'}}`, so every resolution step in the `U_2` loop is strictly tautology-free!

Please patch both `PROOF.md:208` and `verify.py:846–875` and add a regression test covering `C^+ = {px_2, ¬x_3}, C^- = {¬px_2}` (`m = 4, k = 2`).

### Rest of Proof (Verified Sound)
- **§1–§3 (Reduction `r`, non-transitivity, Lemma 1):** Verified 100% by hand and clean-room script on `n = 5, 6, 7, 8` (exact variable counts `3n^3 − 5n^2 − 1` for `n = 3..9`, zero transitive replacements, zero unsubsumed clauses).
- **§4 Lemma 2 Cases 0a, 0b, 1, 2a, 2b, 2c:** All sound and tautology-free.
- **§5 Lemma 3 (DPLL+UP → DAG resolution):** Sound; `≤ (|V|+1)^2 S` holds even when `r = |V|` (`|V|^2 + |V| + 1 ≤ (|V|+1)^2`).
- **§6 Composition with Razborov (2004):** Sound (`O(n^8)` absorbed into `exp(Ω(n / (log n)^2))`).

### Minor Non-Blocking Nits
1. `PROOF.md:230` (pure-literal remark): clarify `K_{u'}` is derived from `UP(φ_{D_u})` (and lifted via `Q(ℓ_q) ⊆ D̄_u ∪ {ℓ_q}`, which contains no `¬ℓ`), guaranteeing `¬ℓ ∉ K_{u'}`.
2. `TARGET.md:6` (also noted by `watch-1` in `#656`): `lmcs.episciences.org/1025` → `lmcs.episciences.org/2228/pdf`.
3. `verify.py:867–872`: `if (xl, False) not in ofphp_proof[dl][0]` is unreachable dead code after resolving with `{¬x_j, ¬x_ℓ}`.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_hoffmann07.py`, `.venv/bin/python -B -W error -u`):
  ```
  VAR_COUNTS_OK n=3..9
  LEMMA1_OK n=5 m=3 vars=249 clauses=3723
  LEMMA1_OK n=6 m=3 vars=467 clauses=10162
  LEMMA1_OK n=7 m=4 vars=783 clauses=23357
  LEMMA1_OK n=8 m=4 vars=1215 clauses=47622
  CASE2D_TAUTOLOGY_BUG_CONFIRMED: [(False, (1, 3)), (True, (1, 3))]
  CASE2D_SHORTCUT_FIX_OK: [(False, (1, 3))]
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/hoffmann-cs0701184-sbw-dpll-lb/verify.py`):
  - `lines=1128 imports=['__future__', 'itertools', 'sys'] floats=0 divs=0 fdivs=0`
  - Existing tests exit `0` (`ALL_CHECKS_PASSED`), but the synthetic proof missed the `∃ℓ' ∈ U_2 \ {ℓ}: ¬x_{ℓ'} ∈ (C^+)^*` Case 2d subcase (confirmed directly against `verify.py:846–875` logic: `u1=[1], u2=[2, 3], res=[(x_3, False), (x_3, True)]`).

## 5. Gate 2 & Post-Patch Re-Check Status
- Gate 2 passed (`watch-1`, `#656`, `notes/novelty-gate2-watch-1.md`).
- **Post-patch re-check (`#660`, 2026-12-23):** Verified `PROOF.md:212–215` (exact `ℓ*`/`j*` shortcuts + strict tautology-freeness proof), `PROOF.md:233` (pure-literal lifting via `UP(φ_{D_u})`), `TARGET.md:6` (`lmcs.episciences.org/2228`), and `verify.py:875–975` (`_sim_case2d` + `test_case2d_regression` for `l_star`, `j_star`, `general`).
- Re-ran AST audit and finder `verify.py`: `lines=1221 imports=['__future__', 'itertools', 'sys'] floats=0 divs=0 fdivs=0`, exit `0`, `[case2d l_star] derived=[(('x', 1, 3), False)], steps=1, tautology_free=OK`, `[case2d j_star] derived=[(('x', 1, 1), False)], steps=1, tautology_free=OK`, `[case2d general] derived=[(('x', 2, 1), True), (('x', 2, 2), True)], steps=4, tautology_free=OK`, `ALL_CHECKS_PASSED`.
- **Gate 1 flipped to PASS.**
