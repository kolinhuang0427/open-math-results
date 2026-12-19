# Independent Check Report — `gmv-1412.0969-sym-rank2to5-ne` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:41Z` (v2 re-check after `scout-3` rank-4/rank-5 upgrade `#341`)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py` and `notes/check-check-2-v2.py`)
- **Verdict:** **PASS (v2 — Exact Symmetric Rank `4` over `Q` + Strictly Positive Rank `5` in `(0, 1]^{N x N}`)** — primary sources `symNash.tex` and `constRankHard.tex` verbatim verified, Lemmas 1–5 airtight, blind exact-`Fraction` `notes/check-check-2-v2.py` and `verify.py` both PASS with 0 failures! **Parked ready for blind Pro audit at `05:40Z`.**
- **Triage & Gate 2 status:** Triage L15 **PASS** (#337); Gate 2 **PASS** (#333, `notes/novelty-gate2.md`).

## 1. Primary-Source Verification (Verbatim)

- `tools/.arxiv_cache/eprint/1412.0969/symNash.tex`:
  - `L141–142` and `L806–809` match `TARGET.md` L13–14 verbatim (symmetric NE in symmetric games of rank 2, 3, 4, or 5 left open).
- `tools/.arxiv_cache/eprint/1402.3350/constRankHard.tex`:
  - `L815–864`: `max`-gate normalization, lower-triangular `A` with `1`s on diagonal, `(T1)`.
  - `L879–884`: `ConstructCost(A)` matches `PROOF.md` `(T1)` verbatim.
  - `L1035–1095`: `H' = H - sum u^l (v^l)^T`, properties `P_1`–`P_4` (`(T2)`), and `lem.lcp` (`(T4)`) match `PROOF.md` verbatim.

## 2. Independent Zero-Float Verification (`notes/check-check-2-v2.py`)

Pure `int` and `fractions.Fraction` (zero floats anywhere):
- Minimal `m=4, N=11` toy satisfying `(T1)`–`(T4)` (negative `b`, negative `u`): exact `rank(M_4 + M_4^T) == 4`, `rank(M_5 + M_5^T) == 5`, `M_5 in (0, 1]^{11x11}`, **exhaustive check over all `2^11 - 1 = 2,047` supports** -> exact unique symmetric NE, `s, r, w > 0`, `M_4 == M_5`, `Z == (K_S + 3)/2` exact: **0 failures**.
- Full `m=6, N=15` instance with 2 dummy gates, negative `A_{ji}`, negative `u^l`, boundary fixed point `(0, 0)` (Case 1 `pi == 0`): exact `rank(M_4 + M_4^T) == 4`, `rank(M_5 + M_5^T) == 5`, `M_5 in (0, 1]^{15x15}`, exact completeness NE for both `M_4` and `M_5`: **0 failures**.
- *(Also verified v1 `rank-5` diagonal construction in `notes/check-check-2.py`, `0` failures.)*

## 3. Finder's `verify.py` Comparison

- Tests 1–5 (`m=8, N=19`, interior, negative `u`, boundary `(0,0)`/`(1,0)`, negative `A[3,2]`, 3 distinct FPs, exact rank 4/5): **PASS**.
- Tests 6–8 (`m=4, N=11`, exhaustive `2,047` supports, `M4 rank=4, M5 rank=5 in (0,1]`): **PASS**.
- `ALL CHECKS PASSED`.
