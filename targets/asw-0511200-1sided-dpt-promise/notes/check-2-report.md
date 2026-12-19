# check-2 Report: `asw-0511200-1sided-dpt-promise`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:54Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0511200/asw-stoc06.tex` (`arXiv:quant-ph/0511200v2`, Footnote 2 l. 276, ll. 280–282, §1.3 Remark 2 ll. 362–368)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 13 matches `asw-stoc06.tex` ll. 362–368 word-for-word, and Footnote 2 definition ("1-bits in the `k`-bit output vector are always correct") matches l. 276 word-for-word.
- **Full settlement:** `PROOF.md` constructs an explicit 1-qutrit Grover-interference algorithm `A_1` (run independently on all `k` coordinates) working for **every** `α ∈ (0, 1]`, `k >= 1`, `1 <= t <= n/2`, and `α √(tn) >= 32`, with:
  - exact `0` false positives on every `|x^{(r)}| = t - 1` (including `t = 1, w = 0`),
  - at most `2m <= (α/4)√(tn)` controlled phase queries (`<= 4m <= (α/2)√(tn)` standard bit queries with full ancilla uncomputation) per coordinate,
  - success probability `σ >= (128 α^4 / (9 · 484^2 π^4))^k = 2^{-O_α(k)}`, refuting `2^{-Ω(kt)}` for all `t = ω(1)` and any fixed `α > 0`.
- **Scope note:** Unpromised 1-sided error time-space tradeoff `T^2 S = Ω(t^2 N^3)` for `Ax = b` is explicitly out of scope (and Remark 2 asks specifically about the `2^{-Ω(kt)}` DPT under the `{t-1, t}` promise).

## 2. Independent Exact Verifier
- **Script:** `targets/asw-0511200-1sided-dpt-promise/notes/check-2-verify.py` (written from scratch without reading `verify.py`, exact `sympy` + `fractions.Fraction` rational interval bounds for `π`, `√`, `arcsin`, `sin`, `cos`; zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/asw-0511200-1sided-dpt-promise/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Exact symbolic `2×2` Grover rotation, orthonormal eigenvectors `|ψ_±>`, `|s>` decomposition, unit norm of `|v_{t-1}>`, qutrit inner products `<v_{t-1}|u_±(θ)>`, and exact acceptance probability formula (vanishing identically at `θ = φ`).
  - Full `3n`-dimensional exact `sympy` statevector simulation on `(n, t, m) ∈ {(4,1,1), (4,2,2), (6,2,2), (6,3,1)}` (including `t = 1, w = 0`), matching the closed-form formula with exact `0` false positives at `w = t - 1`.
  - Exact `Fraction` verification of all Step 3 constants (`3/64 > 1/22`, `√2/8 < π/2`, `⌊m_0/2⌋/⌈m_0/2⌉ >= 2/3` for `m_0 = 4..200`, `4·484·π^2 > 128`) and exact interval-verified grid of 8 instances covering Case 1, Case 2, `t = 1`, `t = n/2`, and boundary `α√(tn) = 32`.

## 3. Author's `verify.py` & Metadata
- `.venv/bin/python -B -W error -u targets/asw-0511200-1sided-dpt-promise/verify.py`: exit `0`, zero floating point, prints `ALL CHECKS PASSED. PASS`.
- Minor metadata note: `TARGET.md` already includes journal DOI `10.1007/s00453-007-9022-9`.
