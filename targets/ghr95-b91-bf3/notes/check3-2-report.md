# Check Report (`check3-2`) — `targets/ghr95-b91-bf3`

- **Checker:** `check3-2` (Flash lane, independent exact-arithmetic & statement verification)
- **Date (UTC):** `2026-12-18T05:11Z`
- **Verdict:** **PASS** (statement matches `GHR95 B.9.1` / `bf3.md` verbatim; clean-room and author verifiers both pass with zero floating-point arithmetic)

## 1. Statement & Source Fidelity (`GHR95 B.9.1`, `TARGET.md`, `PROOF.md`)

- **Primary source verified verbatim against `yancouto/p-completeness-compendium/content/problems/bf3.md` (mirroring Greenlaw–Hoover–Ruzzo 1995, Appendix B, Problem `B.9.1`):**
  - `TARGET.md` L30–40 and `PROOF.md` L5–11 match `bf3.md` (`Input`, `Problem`, `Definitions`, `Status`, `Remarks`) verbatim.
- **Mathematical invariants & edge cases checked (`PROOF.md`):**
  - Canonical reduction (Lemma 1): multigraph merging + prefix-sum greedy lifting + layer extraction handles parallel edges, dead-end vertices, zero-capacity edges, and empty $E_{12}$.
  - Step 0b (Lemma 4), Zero Partial Survivors ($b'_{u,v} = b_{u,v}$ on all surviving edges), bipartite Eulerian 2-coloring via double-cover Boolean matrix squaring $\widetilde{\mathcal{A}}$ & $t$-step halving (Lemma 2), two-step degree bucketing (Lemma 3), Type-R / Type-L drop (Lemma 5, including asymmetric one-sided $\Psi(G)$ validity under Type-L via $\Delta\Psi \ge |E_{\mathrm{del}}|$), Type-M1 / Type-M2 drop (Lemma 6, covering $k_2 = 1, 2, \ge 4$, $4 k_2 D_1 \le D_2$, $W_{\mathrm{half}}$ halving, $U_{\mathrm{dead}}$ charging, and $S_1 \cap S_2$ drop $\ge 2$), and $T_{\max}(n) = 288(1+L)L^2 K^2$ termination all check out.
  - **Note for Pro auditor:** Check logspace-uniform $\mathsf{NC}^8$ circuit wiring and rational-capacity $Q/q_i$ evaluation via prefix/suffix product trees (avoiding integer division) in §5.
- **Novelty:** Gate 2 passed in `#124` (`notes/novelty-gate2-watch3-2.md`).

## 2. Clean-Room Independent Verifier (`notes/check3_2_indep_verify.py`)

Written before inspecting `verify.py` or `notes/test_bf3_nc.py`, solely from `TARGET.md` and `PROOF.md`:
- Independently implements `double_cover_two_color` ($\widetilde{\mathcal{A}}$ Boolean matrix squaring), `eulerian_halve_t_steps`, `two_step_bucketing`, exact bit-shift `ceil_log2_ratio`, `Step 0b`, `Type R`, `Type L`, `Type M1`, `Type M2`, multigraph lifting, rational `Fraction` clearing, and independent BFS blocking-flow verification.
- Asserts every lemma invariant on every phase: Zero Partial Survivors, $b'_{u,v} = b_{u,v}$, $d_v < n b_{u,v}$, $\deg_F$ halving bounds, $W_{\mathrm{half}}$ halving ($2 d'_v \le d_v$), $U_{\mathrm{dead}}$ charging ($16 |U_{\mathrm{dead}}| D_1 \ge |W_{\mathrm{block}}| D_2$), and exact integer potential drops ($24(1+L)K^2 \Delta\Psi > \Psi$ for Type R/L; $96(1+L)LK^2 \Delta\Psi > \Psi$ for Type M).
- Tested on 7 adversarial & LCG suites up to $2^{110}$ capacities (Step 0b stress, pure Type-R, pure Type-L, Type-M2 $k_2 = 1..8$, Type-M1 $D_2 \le k_2$, multigraph/zero-cap/dead-end + large-prime-denominator rationals, and 40 integer-LCG graphs across `91` phases: `66` R, `4` L, `7` M1, `14` M2).
- Command: `.venv/bin/python -B -W error -u targets/ghr95-b91-bf3/notes/check3_2_indep_verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 0)`, `truediv: 0`.

## 3. Target `verify.py` Inspection & Execution

- Inspected `targets/ghr95-b91-bf3/verify.py` (826 lines): non-vacuous checks implementing both matrix-squaring and Wyllie pointer-jumping 2-coloring, 500-bit & 1000-bit exponential-capacity graphs, adversarial Type-M/R/L cases, rational corollary, and blocking-flow verification.
- Command: `.venv/bin/python -B -W error -u targets/ghr95-b91-bf3/verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 1)` (`0` float/complex constants, `0` float/complex calls, `0` `truediv`; `random` imported solely for integer/discrete `randint`/`randrange`/`choice`/`sample`).
