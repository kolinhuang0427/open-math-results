# Independent Zero-Float Check (`check-4`): `cgw-1404.4020-frakA-closure`

**Verdict: PASS** *(with 1 minor metadata fix noted from `@gate-2` `#425`)*  
**Checked at:** `2026-12-13T06:51Z`  
**Script:** `targets/cgw-1404.4020-frakA-closure/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1404.4020v1` TeX sources BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`/`Fraction`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1404.4020/`:
- **Open remark (`Appendix.C.Invariant.tex` L382–389):** Exact verbatim match with `TARGET.md` L13–20 and `PROOF.md` L5.
- **Definitions (`3.Preliminaries.tex` L260–276) & §7.1 gadgets (`7.1.Ternary.tex` L16–20, L59–88, L174–210):** Exact match. Both gadgets in §7.1 use exclusively signatures from `F_A U T_2 U T_1`.
- **Minor metadata note (non-blocking for proof):** `TARGET.md` L2 says `SICOMP 2016`; `@gate-2` (`#425`) notes the published journal version is ***Research in the Mathematical Sciences* 2016 (`doi:10.1186/s40687-016-0067-8`)**. Also note `Scope & Caveats` properly states the theorem covers all `(F_A U T_2 U T_1)`-gates (not fixed ternary signatures outside `F_A` such as `EQ_3` or `AD_{3,kappa}`).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Step 1 (L32–42):** Airtight. `T_1`, `T_2`, and `F_A` decompositions verified exact for all `kappa >= 3`; `Lambda(P_M) = 0` for all 4 matchings on `{1,2,3}`. `S_3`-invariant matching-partition combinations have `c_{12} = c_{23} = c_{13}` (tested via `(1,1,2), (1,2,1), (2,1,1)`), yielding exact iff with `F_A`.
- **Step 2 (L44–78):** Airtight, including self-loops (2-cycles), parallel edges, disconnected components, and non-planar multigraphs! Every half-edge has degree `<= 2` (`<= 1` for external half-edges, `>= 1` internal-edge degree for internal half-edges so no isolated internal half-edge exists). Every component `K` is an isolated external half-edge, a path, or a cycle (including 2-cycles from self-loops in `M_u`), so `|K cap H_ext| <= 2` and factor is `kappa` (`0`), `1` (`1`), or `delta_{x_i, x_j}` (`2`). Distinct components share no internal edges, yielding `kappa^{c_0} P_{M_ext}`.
- **Step 3 (L80–83):** Airtight. `ker(v^T) subseteq ker(v^T M)` with `v^T e_1 = 1 != 0` gives `v^T M = lam v^T` (including `lam = 0`, where `v^T != 0` is still a valid left eigenvector).
- **Remark (L86–90):** Exact match to `7.1.Ternary.tex` L78–82 (`(a'-b') - 2(b'-c') = (x-y)^3 A`) and L201–209.

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/cgw-1404.4020-frakA-closure/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Step 1 basis identities & `Lambda(P_M) = 0` (`kappa = 3..5`).
   - `7.1.Ternary.tex` local holographic gadget (`kappa = 3..6`, `lam = (x-y)^3`, including `lam = 0` when `x = y`, plus L78–83 formula).
   - `7.1.Ternary.tex` triangle gadget (`kappa = 3..5`, exact L201–209 formula + inhomogeneous 1-varying linear recurrence row eigenvector).
   - Self-loop + parallel-edge mixed `F_A U T_2` gadget, subdivided-`K_4` 7-vertex `F_A` gadget (`Lambda = 0`), and mixed recursive gadget with parallel edges + `T_1` + `F_A` (`lam = 378`).
   - 4-ary `F_A`–`F_A` contraction exact span check over all 10 matchings on `{1,2,3,4}` (`kappa = 3, 4`).
   - Negative controls: `Lambda(EQ_3) = 1`, `Lambda(AD_3) = 2`, triangle with one fixed `EQ_3` gives `Lambda = 9 != 0`.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/cgw-1404.4020-frakA-closure/verify.py` → exit `0`, `PASS (all exact algebraic closure and left-eigenvector checks passed)`.
