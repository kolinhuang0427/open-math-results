# Independent Zero-Float Check (`check-4`): `kss-1611.05656-tree-se`

**Verdict: PASS** *(with 4 tiny non-blocking editorial tweaks noted below for optional pre-audit polish)*  
**Checked at:** `2026-12-13T06:42Z`  
**Script:** `targets/kss-1611.05656-tree-se/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1611.05656v1` `swap-article.tex` definitions BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int` arithmetic with exact cross-multiplication).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1611.05656/swap-article.tex`:
- **Conjecture (ii) (L200–207):** Character-for-character verbatim match with `TARGET.md` L17–24.
- **Model definitions (L233–242, L281–298):** Exact match (`rel_G(v, v) = n - 1` per L283, `rel_T(u, a) = n - |K_{u, a}|` for `u != a`, `sep(u) = n^2 - 1 - sum |C|^2`, uniform distribution over `V_max(T)`, disconnected graphs / edge deletions have cost `infinity`).
- **Source paper `m = 1, k >= 3` gap (L878–890):** Confirmed genuine gap in `swap-article.tex` (it only checks `sep'(w) <= sep'(u)` and fails to exclude `z in K_1` from `V'_max`), and independently confirmed the `n = 37` witness (`K_1 = K_{1,11}, K_2 = P_{12}, K_3 = P_{12}` gives `V'_max = {r_1}`, `cost(r_1): 25 -> 36`).

## 2. Line-by-Line Proof Check (`PROOF.md`)
Verified every single lemma, case split, and inequality across L11–203:
- **Lemma 0 (Path Swap Formula, L27–36):** Airtight for all 3 cases (`i = 0`, `0 < i < r`, `i = r`) and `z notin Q`.
- **Lemma 1 (Centroid Bound, L40–42):** Airtight for both odd and even `n >= 3`.
- **Lemma 2(1) (`m >= 2` for `n >= 8`, L50–76):** Mathematically sound in all subcases (`k = 2`; `k >= 3, n_1 = 1`; `k >= 3, n_1 >= 2` via `T''` and rescue swap `T'`).
- **Lemma 2(2) (Collinearity, L78–80):** Airtight.
- **Step 1 (`d_1 = 1`, L95–106):** Airtight.
- **Step 2 (`d_1 >= 2`, L108–188):** Equation `(1)`, common elimination criterion, Subcases 2a, 2b, 2c, 2d(i), 2d(ii) (`L <= alpha_1 - 2`), and 2d(iii) (sym-2a/2b/2c + Swap 1 + Swap 2) all verified airtight.
- **Section 4 (`n = 3..7`, L194–203):** Matches exact exhaustive enumeration (`P_3, P_4, P_5` unique SEs; `0` SEs for `n = 6, 7, 8`).

### 4 Tiny Non-Blocking Editorial Remarks (all claims mathematically true)
1. **`PROOF.md` L73 (`Lemma 2(1), k >= 3, n_1 >= 2`):** Writes `s'(w) - s''(u) = (n_2^2 + (n - n_2 - 1)^2) - s''(u)`. In fact `T' - w` has components `K_1` (`n_1`) and `V \ (K_1 cup {w})` (`n - n_1 - 1`), so `s'(w) = n_1^2 + (n - n_1 - 1)^2`. Because `n_1 <= n_2` and `n_1 + n_2 < n - 1`, `n_1^2 + (n - n_1 - 1)^2 - (n_2^2 + (n - n_2 - 1)^2) = 2(n_2 - n_1)(n - 1 - n_1 - n_2) >= 0`, so changing the first `=` on L73 to `\ge` makes the line exact (the rest of the line is exact as written).
2. **`PROOF.md` L62 (`Lemma 2(1), k >= 3, n_1 = 1`):** `s'(z) = s_T(z) > s_T(u)` for `z notin Q` is unused (since `s'(u) > s_T(u)`); `K_1 cup {w} = {r_1, w}` is excluded simply because `s'(r_1) > s'(u) >= s'_min` and `s'(w) > s'(u) >= s'_min`.
3. **`PROOF.md` L117 (common elimination criterion):** Uses `rel'(u_j, a) = rel_T(u_j, a)` for `u_j in V_max \ {u_1} subseteq K_0`; holds whenever `c in A_1` (so `Q subseteq A_1` avoids `K_0`), which is true in all three applications (Subcases 2a, 2b, 2c). Worth noting `c in A_1`.
4. **`PROOF.md` L160 (`Subcase 2d(i)`):** Writes `rel_T(u_m, w_0) = alpha_m >= alpha_1 (since K_{u_m, w_0} = V \ A_m)`. When `w_0 = u_m` (possible in Case (i) with `m = 2, L = 0, alpha_m > alpha_1`), `rel_T(u_m, w_0) = n - 1 > alpha_m > alpha_1`; change `=` to `\ge` (noting `w_0 = u_m`).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/kss-1611.05656-tree-se/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Exhaustive `n = 3..8` (`46` non-isomorphic trees, literal ordered-pair `sep(u)` check vs `eq:sep-beta`, `1,466` Lemma 0 swaps checked exhaustively, Lemma 1 checked, unique SEs `P_3, P_4, P_5` only; `0` SEs for `n = 6, 7, 8`).
   - `PROOF.md` witness swap verified on all `962` non-isomorphic trees for `n = 8..12` (including `4` hits of `L2(1)-k>=3-n1>=2-T'`).
   - Verified KSS L878–890 gap witness (`n = 37`, `cost: 25 -> 36`), plus targeted adversarial trees hitting `L2(1)-k>=3-n1>=2-T'` (`n = 11`), `2b` (`n = 14`), `2d(i)` with `w_0 = u_m` (`n = 18`), `2d(ii)` (`n = 17`), `2d(iii)-swap2` (`n = 16`), and `2d(iii)-swap1` (`n = 76`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/kss-1611.05656-tree-se/verify.py` → exit `0`, `ALL CHECKS PASSED` (`n = 3..7` exhaustive, `n = 8..13` all `2,263` trees, Lemma 0 `n = 6..8`, KSS gap witness, 13 adversarial branches up to `n = 403`).
