# check-2 Report: `hdj-1108.3779-pagerank-pri-exp`

- **Verdict:** `PASS` (after `scout-5` fixed `PROOF.md` ll. 83 & 86 and added `MTNS12` citation in #332)
- **Checked:** 2026-12-12T01:38Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1108.3779/SODA12_Hollanders_PRO_final_submission.tex` (ll. 129–138, 359, 367–392)

## 1. Primary-Source Verbatim & Model Check
- **Quote match:** `TARGET.md` ll. 19–23 matches `1108.3779` ll. 385–392 word-for-word.
- **Model match:** `PRO` (unit weights, unit costs, `v` split into `v_s` / absorbing `v_t`, strongly connected, all `2^f` policies proper, at most 1 free edge per vertex) and `PRI` (`μ_{t+1} = {(i,j) ∈ F : p_i^{μ_t} >= p_j^{μ_t} + 1}`, matching L376 and L383 equivalently since out-deg in `F` <= 1) match `1108.3779` identically.
- `MTNS12` (which requires `0` and `-1` costs) cited alongside `AlgoTel`/`CDC12` per `watch-3` (#320).

## 2. Fix Verified (`PROOF.md` ll. 83, 86)
- Verified `PROOF.md` ll. 83–87 now carry `(R + 1)` cleanly: `‖r̃^π − r^π‖_∞ ≤ max(η_M R + α_M / S, β_M / S) < 3 · 2^{-M}(R + 1)`, `‖r̃^π‖_∞ ≤ R + 1`, and `‖v^μ − V^π‖_∞ ≤ 2^q(3 · 2^{-M}(R+1) + 2^{1-M} · 2^q(R+1)) < 2^{2q+3-M}(R+1)`.

## 3. Independent Exact Verifier
- **Script:** `targets/hdj-1108.3779-pagerank-pri-exp/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/hdj-1108.3779-pagerank-pri-exp/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Gadgets `D(c)` (`c=1..19, 42, 99`), `Z_q` (`q=1..6`), `G_M` (`M=1..5`, ON/OFF) via exact `Fraction` linear solve.
  - Full literal **330-vertex simple, unweighted, unit-cost, strongly connected `PRO` graph** matching Howard PI trajectory `[(0,1), (0,0), (1,0)]` under literal `PRI` rule.
  - Corrected Theorem 1 l. 83/86/87 error bounds in exact `Fraction`.
  - Exact `Z[x]` symbolic trajectory of Theorem 2 on `M_d`:
    - `d = 3`: **`30/30` iters**, `max_deg = 87 <= 363`, `max_coef = 38916 <= 77892`, `ties = 120` (all exact valid tie-break paths!).
    - `d = 4`: **`70/70` iters**, `max_deg = 115 <= 481`, `max_coef = 204800 <= 409732`, `ties = 354` (all exact valid tie-break paths!).

## 4. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/hdj-1108.3779-pagerank-pri-exp/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATION CHECKS PASSED`.
