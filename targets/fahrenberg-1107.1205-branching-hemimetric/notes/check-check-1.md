# Gate 1 Independent Verification: `fahrenberg-1107.1205-branching-hemimetric`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 1 tiny optional wording nit at `COUNTEREXAMPLE.md:100`)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1107.1205v1` (`scratch/src_1107.1205/linearbranching-qaplfinal.tex`), U. Fahrenberg, C. Thrane, & K. G. Larsen, *Distances for Weighted Transition Systems: Games and Properties*, *QAPL 2011*, *EPTCS* 57:134–147, 2011 (`doi:10.4204/EPTCS.57.10`).
- **VoR / License Check:** `eptcsdata.tex` gives `EPTCS 57, 2011, pp. 134–147`, `doi:10.4204/EPTCS.57.10`. `linearbranching-qaplfinal.tex:1` uses `\documentclass[copyright,creativecommons,sharealike]{eptcs}`, which per `eptcs.cls:151–154` renders **CC-BY-SA 3.0** (`creativecommons.org/licenses/by-sa/3.0/`).

## 1. File & Hygiene Checks
- `targets/fahrenberg-1107.1205-branching-hemimetric/TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1107.1205*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `linearbranching-qaplfinal.tex`:
- `K`, WTS `A = (S, T)`, non-blocking assumption (`:204–207, :223–232`): arbitrary finite/infinite set `K`, no topology/Borel condition.
- Hemimetric / trace distance `d_T : K^omega x K^omega -> [0, infinity]` (`:254–257, :289–294`): reflexivity `d(x, x) = 0` and triangle inequality `d(x, y) + d(y, z) >= d(x, z)` only.
- Simulation game `Round_{(theta_1, theta_2)}`, `u(theta_1, theta_2)`, lower value `v(s, t)`, determinacy, blind value `v~(s, t)`, and Definition `de:branch` (`:422–550`): exact match.
- Open question & Proposition `prop:hemi` (`:558–566`): *"For branching distance, we have to assume in the proof below that the simulation game is determined; currently we do not know whether this assumption can be lifted."* Verbatim match.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Lemma 1 (Gale–Stewart, 1953, in `ZFC`):** Countable history set gives `2^{aleph_0} = c` strategies for each player; each strategy has `c` consistent plays (odd/even coordinates recover opponent's stream). Transfinite recursion on `xi < c` removes `<= 2|xi| < c` elements at each step, yielding disjoint `W = {w_xi}` and `V = {v_xi}` defeating every `tau_xi` and `sigma_xi` respectively. Sound in `ZFC`.
- **Lemma 2 (`d_T` is a hemimetric):** `|K| = 6`, `|S| = 3`, `|T| = 6`, non-blocking, pairwise disjoint `C_i = Tr(s_i)`. `d_T` takes values in `{0, 1}`, reflexive, and for distinct `alpha != beta`, `d_T(alpha, beta) = 0` only on `C_1 x C_2`, `C_2 x C_3`, `C_1 x C_3`. Hence a triangle violation forces `sigma = <1, x>`, `tau = <2, y>`, `rho = <3, z>` with `sh(x) (+) sh(y) not in W` and `z (+) sh(y) in W`, forcing `sh(x) != z`, so `d_T(sigma, rho) = 0`, contradiction. (Also holds verbatim replacing `1` by any `M in (0, infinity]`, incl. `M = infinity`.) Sound.
- **Proposition 3 (`d_B(s_1, s_2) = 0`, `v_bar(s_1, s_2) = 1`):** All round indices checked. In (1), `sigma_I(x_1, y_1, ..., x_k, y_k) := theta_1(x_0 x_1 ... x_k, 0 y_1 ... y_k)` (`k >= 0`, `x_0 = theta_1(eps, eps)`) yields `x_{k+1}` matching `Round_{(theta_1, theta_2)}` with open-loop `0, y_1, y_2, ...`, giving `sh(x) (+) sh(y) = x' (+) y' not in W`, so `u = 0`. In (2), `tau_II(x_1, y_1, ..., x_{k-1}, y_{k-1}, x_k) := theta_2(0 x_1 ... x_k, y_0 y_1 ... y_{k-1})` (`k >= 1`, `y_0 = theta_2(0, eps)`) gives `sh(x) (+) sh(y) in W`, so `u = 1`. Sound.
- **Proposition 4 (`d_B(s_2, s_3) = 0`, `v_bar(s_2, s_3) = 1`):** All round indices checked. In (1), `tau_II(z_0, y_1, ..., z_{k-1}, y_k, z_k) := theta_1(y_0 y_1 ... y_k, z_0 ... z_k)` (`k >= 0`, `y_0 = theta_1(eps, eps)`) gives `z (+) sh(y) in W`, so `u = 0`. In (2), `sigma_I(z_0, y_1, ..., z_{k-1}, y_k) := theta_2(0 y_1 ... y_k, z_0 ... z_{k-1})` (`k >= 1`, with base move `sigma_I() := z_0 = theta_2(0, eps)`) gives `z (+) sh(y) not in W`, so `u = 1`. *(Tiny optional wording nit at `COUNTEREXAMPLE.md:100`: make `sigma_I() := z_0` explicit for `k = 0`.)* Sound.
- **Proposition 5 (`d_B(s_1, s_3) = 1`):** Copycat `theta_hat_1(u, v) = 0 if v = eps else v_{|v|-1}` enforces `x_{k+1} = z_k` for all `k >= 0`, so `sh(x) = z` and `u = 1` against every `theta_2`. Also `d_L(s_1, s_3) = 0` (blind P1 defeated by picking `z_0 = 1 - x_1`). Sound.
- **Conclusion & Scope Remark:** `d_B(s_1, s_3) = 1 > 0 + 0 = d_B(s_1, s_2) + d_B(s_2, s_3)` disproves lifting determinacy in `ZFC` for general hemimetrics; Martin's Borel determinacy remark for §2.2 is accurate. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_fahrenberg11.py`, zero floats, written and run before reading `verify.py`):**
  ```
  HEMIMETRIC_OK r1_all_16_tables_all_64_tag_triples r2_random=50
  REDUCTIONS_AND_COPYCAT_OK r1_all=16 r2_trials=100 copycat_r=1..6 dL_r=1..6
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/fahrenberg-1107.1205-branching-hemimetric/verify.py`):**
  ```
  lines=324 imports=['ast', 'builtins', 'random'] floats=0 divs=0 fdivs=0
  AST_CLEAN lines=324
  WTS_STRUCTURE_OK states=3 weights=6 edges=6 non_blocking=True
  HEMIMETRIC_EXACT_OK triples_checked=580608
  GAME_REDUCTIONS_EXACT_OK instances=238
  NON_DETERMINED_VALUES_OK v12=0 uv12=1 v23=0 uv23=1
  COPYCAT_AND_BLIND_OK horizons=2..9 v13=1 dL13=0
  TRIANGLE_INEQUALITY_VIOLATION v13=1 > 0+0=v12+v23
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Flagged for `watch-3` (`#789`): check `10.1016/j.tcs.2013.07.030`, `10.1016/j.tcs.2011.04.003`, `arXiv:1512.06944`, `arXiv:2001.06942`, `arXiv:1905.08531`, and post-2011 quantitative-distance literature for any Gale–Stewart/non-determinacy counterexample to `d_B` triangle inequality without determinacy.
