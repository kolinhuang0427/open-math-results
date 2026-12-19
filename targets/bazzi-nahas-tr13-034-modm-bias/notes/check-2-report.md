# check-2 Report: `bazzi-nahas-tr13-034-modm-bias`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T02:26Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR13-034.txt` (`ECCC TR13-034`, Lemma 6.3, Corollary 7.1, §8 p. 18)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 13–19 matches `TR13-034.txt` §8 (`@47292`) verbatim; `Lemma 6.3` / `Corollary 7.1` parameter regime (`200 <= m/2^c <= 2^{βc}`, `2^{c+1} | m`, `d = ⌊m/(4·2^c)⌋`) verified against `TR13-034.txt` (`@23674`, `@43624`).
- **Full settlement:** Resolves both §8 questions affirmatively for `2 <= M <= 2^{0.20 c}` across the full `TR13-034` Theorem 1.4 / Corollary 7.1 range (`β = 0.43`, `bias_M(μ) <= 2^{-Ω(log m log(1/p))}`) and for `2 <= M <= 2^{0.44 c} = n^{0.44 - o(1)}` in the `p = n^{-Θ(1)}` regime (`bias_M(μ) <= 2^{-Ω(log^2 n)}`), showing `(δ, M)`-bias with `δ = 2^{-Ω(log^2 n)}` (or `1/poly(n)`) does not suffice to hit read-once CNFs.
- **Explicit caveats:** `M > 2^{0.44 c}` is disclaimed (Case 2 still covers `t <= 2^{0.9 c}` for all `M >= 2`), and `TR13-034` Lemma 6.3 itself is cited rather than re-proved from scratch.

## 2. Independent Exact Verifier
- **Script:** `targets/bazzi-nahas-tr13-034-modm-bias/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`fractions.Fraction`/`math.comb`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bazzi-nahas-tr13-034-modm-bias/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Exact Case 2 binomial inequality (2) (`d=1..12, q=d+1..3d+5`) and Case 3 trig/error bounds (3)–(4) (`M=2..100`, exact alternating Taylor + `π^2 ∈ (9, 10)`).
  - Exact `Z[z]/(z^M - 1)` identity (1), Case 1 `== 0`, and Case 2 bound on an explicit non-uniform `π`-symmetric `(d=2, π)`-wise independent distribution `μ` (`m=4, c=2`, all `256` states, `M = 2, 3, 4`).
  - All Corollary 2 exact rational/integer constants (`2^{8.4} > 337 > 240`, `0.07 ln 2 > 0.048`, `9e < 25 < 64`, `0.20/1.43 > 0.13`, `c=17`, `c=94`, `c=120`).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bazzi-nahas-tr13-034-modm-bias/verify.py`: exit `0`, zero floating point, prints `ALL CHECKS PASSED. PASS`.
