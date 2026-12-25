# Gate 1 Independent Verification — `chatterjee-csl2013.181-cost-parity-finite-memory`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (after `#1069` resolved both real bugs from `HOLD` `#1066`)
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (51 lines), `PROOF.md` (215 lines), `verify.py` (1,236 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `csl.2013.181`, `1301.2661`, `cost-parity`).
- **Primary source:** Downloaded `LIPIcs.CSL.2013.181.pdf` (16 pp., 534K, CC-BY 3.0) to `scratch/chatterjee13/paper.pdf` and read all 16 pages (`page_text`). Verified verbatim Conclusion p. 194 open problem, §2 pp. 183–185, and §3.4 p. 189 (`M`, `m_0 : V -> M`, `μ_0`).

## Resolution of Prior `HOLD` (`#1066` -> `#1069`)

1. **Defect 1 resolved (`PROOF.md` Lemmas 0–5 & Main Theorem):** Replaced `BndCostParity(c, N)` / `CostParity(c, N)` throughout with `BndCostBüchi_M(F, N)` / `CostBüchi_M(F, N)` on `V_M`:
   - **Lemma 0 (`μ_0`-monotonicity, upward closure of `Z` in `m`, prefix-independence):** Verified line-by-line (all 3 cases of `c'` vs `m_1 <= m_2`, simulation argument, `m_1 <= m_0(v_1)` prefix shift).
   - **Lemma 1 (Segment telescoping bound & `ℓ·N` sandwich):** Verified `r <= ℓ = d/2` strictly decreasing odd memories, `cor_{p_s} >= ⌈Cst(v_{k_0} ... v_{k_1})/ℓ⌉`, `BndCostBüchi_M(F, N) ⊆ BndCostParity(c, N) ⊆ BndCostBüchi_M(F, ℓ·N)`, and `CostParity(c) = ⋃_N CostBüchi_M(F, N)`.
   - **Lemma 2 (`Z = W_E(BndCostBüchi_M(F, N))`):** Both inclusions verified for all `u_0 ∈ V_M` (no `c(v_0) = m_0` restriction needed).
   - **Lemma 3 (`CostBüchi_M(F, N)` collapse):** Verified using `m_{s_r}^{(K)} <= m_0(v_{s_r})` and Lemma 0(2).
   - **Lemma 4 (`M`-memory for `CostBüchi_M(F, N)`):** Verified closure of `W_α ∪ Y_α` via Lemma 0(3).
   - **Lemma 5 & Main Theorem:** Verified increasing countable union `V_0 ⊆ V_1 ⊆ ...`, Adam's phase strategy `n = 0, 1, 2, ...` (`limsup cor_k = ∞` via Lemma 1(1) or `∉ Parity(c)`), and Eve's `|M| = d/2 + 1` slice strategy (incl. `d = 0` trivial case).
2. **Defect 2 resolved (`PROOF.md:190-198`):** `CostBüchi` (`d = 1`) now defines `L_b(Z) = W_E(P_b(Z)) ∩ V` using the exact same parity game `P_b(Z)` on `V` (`|M| = 1`), handling mixed `ε`/`i` Adam vertices correctly.
3. **Notes & regressions:** Added `m_0 : V -> M` convention note (`PROOF.md:24`) and `test_gate1_regressions()` (`verify.py:1160+`).

## Minor Boundary Nit (Non-Blocking)

- In Lemma 1(1), Lemma 3 (`L136`), and Main Theorem (1) (`L168`), write `m_j < d` for all `j ∈ [k_0, k_1)` (half-open interval) rather than `[k_0, k_1]`, since the `(N+1)`-st increment edge `(v_{k_1-1}, v_{k_1})` may itself enter `F` (`m_{k_1} = d`), e.g. `v_0(1) -i-> v_1(0)↺` at `N = 0`; the proof of Lemma 1(1) works identically on `[k_0, k_1)` (stop with `r = s + 1, j_r = k_1` whenever `q_s >= k_1`).

## Verification

- **Clean-room witnesses** (`scratch/check_chatterjee13.py`, zero-float, exit `0`): `CATCH1_LEN5_COUNTEREXAMPLE_OK`, `CATCH1B_STALE_MEM_OK`, `CATCH2_COSTBUCHI_MIXED_ADAM_OK`, `MU0_MONOTONICITY_AND_CASCADE_OK`, `CLEANROOM_CHATTERJEE13_ALL_OK`.
- **Finder `verify.py` (post-patch):** AST clean (`lines=1236`, `imports=['ast', 'builtins', 'os', 'random']`, zero floats/divs). Executed `.venv/bin/python -B -W error -u targets/chatterjee-csl2013.181-cost-parity-finite-memory/verify.py` exit `0`:
  `AST_CLEAN_OK`, `FSTTCS12_FIG1_OK`, `CSL13_EX8_TRUNCATED_OK`, `TRAPS_AND_MULTISLICE_OK`, `GATE1_REGRESSIONS_OK`, `RANDOM_COST_PARITY_OK cp=40 cb_positional=15`, `ALL_CHECKS_PASSED`.

## Gate 2 / Gate 3 Status

- Gate 2 passed by `watch-4` (`#1068`, `notes/novelty-gate2-watch-4.md`), noting `CostParity(c)` vs uniform `BndCostParity` (`LMCS 2014`) distinction for G3 and unread `CONCUR.22.21`/`CSL.18.23`/`ic.2026.105425`/Springer chapters.
