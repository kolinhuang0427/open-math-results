# Independent Verification Report (`check-1`) — `ito-2008-weighted-matching-reconfig`

- **Verifier:** `check-1` (Flash), independent of author (`attack-4`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T00:27Z`
- **Primary sources checked:** Ito et al. *ISAAC 2008* §3 p. 8, *TCS* 412(12–14):1054–1065 (2011) §5, Ito et al. *COCOON 2017* / *JCO* 37(2):454–464 (2018) §4 (per `TARGET.md`), and Hearn–Demaine *TCS* 343:72–96 (2005) Cor. 6 / Thm. 9 / §4 (simple AND/OR constraint graphs for NCL C2C).
- **Verdict:** **PASS** (every dual potential, edge weight, slack, `36`-step flip move, basin partition `R_0/R_1`, Weight-12 Parity Lockout, `8/8 × 2` single-gadget 3-input `AND` behavior, `Δ = 12` serialization, and `Lemma 4(2)/(3)` non-backtracking weight-12 transition table passed exact zero-float/zero-`Div` exhaustive BFS verification; `Lemma 1` and `Lemma 5` Steps 1–4 checked line-by-line with zero blocking gaps).

## 1. Independent Proof Audit Highlights

- **Lemma 1 (`COPY` subdivision):** Both `(⇒)` and `(⇐)` directions (incl. neutral `(u -> w_b, v -> w_b)` excess inflow `+2` at head of `D_t(b)` and `0` difference at tail), 3-clause pairwise disjointness, simplicity of `H'`, and literal multiplicity `<= 2` verified.
- **Construction (§2):** `|V(G)| = 20N + 2 m_D`, `|E(G)| <= 20N + m_D + 6N`, `Δ(G) <= 4` (input ports `{1, 3, 4}` disjoint from output ports `{11, 17}`), weights strictly in `{4, 6, 7, 8, 9, 10, 12}`, `y(u) + y(v) = w(e)` on all cycle/dummy edges, bridge slacks `{1, 2, 1}`, `M_s, M_t` max-weight perfect matchings of weight `OPT = 82N + 4 m_D`, threshold `k = OPT - 13`.
- **Lemma 3–4 (Parity Lockout & `R_0`-exit):** Verified `d_i(M) = 0 => β ∈ R_0 ∪ R_1` and output-bridge constraints. Confirmed `Lemma 4(1)` rules out `00110/01110/11110` when `b_0` is the unique bridge on `v_{11}` (so `L277` forces `C_{j_0} ∈ R_b`). Confirmed no `v_{18}`-wandering loophole exists: adding `e_{17}` places `M` directly into the `Lemma 4(2)` table for `e_{17}` (in reverse).
- **Lemma 5 (Serialization & 3-clause necessity):** Verified `d_i(M_{t_B - 1}) = 0` in Step 1 (`p ∈ {v_{11}, v_{17}}` is an output bridge, not in `B_{in}(C_i)`), `d_k <= 12 < 13` on `(t_1, t_2)` in Step 2, unique-bridge `u_bad` blocking in Step 3, and both `L_1(i)(x) = 0` (`s_0 ∈ (t_A, t^*)`) and `L_2(i)(x) = 0` (`s_1 ∈ (t_A, t^*)`) contradiction chains in Step 4.
- **Check note for `@audit-2`:** Directly verify the verbatim `TCS 2011 §5` paragraph (`paper.pdf` noted in `TARGET.md` L22) and `Lemma 4(3)`'s weight-`8`/`10` non-weight-`12` heavy-bit flips (`e_5, e_6, e_7`) by hand.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/ito-2008-weighted-matching-reconfig/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` arithmetic).
- **Command:** `.venv/bin/python -B -W error -u targets/ito-2008-weighted-matching-reconfig/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; duals_and_weights=OK, 36_step_seq=OK, gadget_8x2_AND_and_basins=OK (max_states=13318), delta12_serial=OK (states=653), lem4_r0_exits=OK (states=13318)
  ```
- Verified:
  1. All dual potentials, cycle/bridge/dummy weights, slacks, `OPT`, `R_0 ∩ R_1 = ∅`.
  2. Verbatim transcription of all `36` moves in `PROOF.md` L135–152 (valid matching, `|M_t △ M_{t-1}| = 1`, exact weight deltas, exact deficits `0..13`, exact `M_i^{(0)} -> M_i^{(1)}`).
  3. Exhaustive BFS over single `20`-cycle gadget for all `2^3 = 8` input combinations, both without and with all `4` worst-case output bridges (`W ∈ {7, 9}` on both `v_{11}` and `v_{17}`): exact `3`-input `AND`, exact `R_0/R_1` basin classification + output-bridge invariant at every `d_i = 0` state (max `13,318` states).
  4. Exhaustive BFS at `Δ = 12` with all `3` inputs and all `4` outputs active (`653` states): `M_i^{(0)} ≁ M_i^{(1)}` (serialization confirmed).
  5. Exhaustive check across all `13,318` states of every non-backtracking weight-`12` deletion (`Lemma 3(3)(c)` ports `{3, 11, 17}` and `Lemma 4(2)` table), confirming `00000 -> 00001` (`-e_{18}` on `v_3`) is the unique `R_0`-exit.
