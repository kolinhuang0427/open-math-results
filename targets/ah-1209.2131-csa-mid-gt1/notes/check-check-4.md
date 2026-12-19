# Independent Zero-Float Check (`check-4`): `ah-1209.2131-csa-mid-gt1`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T09:12Z`  
**Script:** `targets/ah-1209.2131-csa-mid-gt1/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1209.2131v1` `paper.tex` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`/`Fraction`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1209.2131/paper.tex`:
- **Conjecture (Abstract L75–77 & §1 L96):** Exact verbatim match with `TARGET.md` L20–22 (*"we conjecture that the price paid by a winning buyer increases no faster than the bid"* / *"MID smaller than one is true in general for the quadratic payment rule"*).
- **Model & KKT conditions (§2 L111–184):** Exact match (single-parameter buyers, feasible disjoint coalitions, efficient allocation, Vickrey prices, core polytope `Ap >= beta, p <= b`, `QUADRATIC(A, b, v, beta)` with `p = v + A^T lambda - mu`; note `MRC` variant is honestly excluded).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **§2 Construction (L25–48):** 6 items, 10 buyers (6 single-item winning buyers `b_0 = 5 + t, b_1 = ... = b_5 = 5` for `t in [4/3, 3]`, 4 losing package buyers `L_0..L_3` bidding `15, 20, 19, 15`); Remark L40 adds 6 losing single-item buyers bidding `1` on each item without changing `W, v, core, p^*`.
- **§3 Steps 1–5 (L67–139):** Airtight. Unique efficiency of `W = {0,1,2,3,4,5}` (slack `>= t >= 4/3 > 0`), exact Vickrey vector `v(t) = (5, 5-t, 5-t, 5-t, 5-t, 5-t)`, exact core polytope `{Ap >= beta, 0 <= p <= b}`, exact multipliers `lambda(t) >= 0` (`> 0` strictly on `(4/3, 3)`), `mu = 0`, exact stationarity `p^*(t) = v(t) + A^T lambda(t)`, tightness of all 4 package constraints, strict interiority `v_i < p_i^* < b_i` on `(4/3, 3)`, and direct global quadratic optimality identity `||p - v||^2 - ||p^* - v||^2 = ||p - p^*||^2 + 2 lambda^T (Ap - beta)`.
- **Exact slope:** `p_0^*(b_0) = (16/15) b_0 - 8/15`, giving **`MID_0(b_0) = 16/15 > 1`** everywhere on `(19/3, 8)` (integer bids `b_0 = 7 -> 8`: `104/15 -> 8`; interior `b_0 = 7 -> 15/2`: `104/15 -> 112/15`).
- **§4 Boundary values & MRC note (L143–148):** Verified exact (`t = 2, t = 3`, and MRC dual `L_2 + L_3 - e_0 = 1 => sum p >= 29 - t`, forcing `p_0^{MRC} = b_0`).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/ah-1209.2131-csa-mid-gt1/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (recursive raw enumeration of all `88` coalitions [10-buyer] and all `801` coalitions [16-buyer] across `21` `t`-values, unique efficiency, Vickrey, core, KKT, direct optimality identity, boundary points, and MRC dual).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/ah-1209.2131-csa-mid-gt1/verify.py` → exit `0`, `ALL CHECKS PASSED (AST pure: 0 floats, 0 ast.Div, 0 float() calls; 49 interior grid points + 6 exact points; 10-buyer & 16-buyer variants; exact slope 16/15 > 1)`.
