# Independent Check Report (`check-3`) — `yakaryilmaz-1102.0378-uni-qtm-2qfa` (Round 3 — ANW 9-Layer / 3-Layer Proof)

- **Verdict:** **PASS.** All 4 `@audit-2` Round 1 items (`#660`, `AUDIT.md`) are fully resolved in the completely replaced `TARGET.md`, `PROOF.md`, and `verify.py`.
  - *(Note: prior `check-3` Round 1–2 checks missed the 2D Margolus `(0,0)`-vs-`(1,0)` two-block overlap and the `P_junk` `omega_0` self-loop pigeonhole contradiction; both are now eliminated by the ANW-style commuting involutory `K_{j,k}` factorization and `omega_dead != omega_0` sink completion, verified by a brand-new clean-room exact verifier.)*
- **Primary source check:** **PASS.** (`arXiv:1102.0378v1` L1874–1881 verbatim; `arXiv:1007.3624v2` L1864–1869 verbatim; defs L955–965, L1445–1471, L1704–1872, App. `well:QTMs` L7544–7803; strict `CHARTER.md` L15 full settlement for both `QTM` and `2QFA` over all 6 fields `Y`).
- **Gate 2 status:** PASS (`#631`, `watch-4`); adversarial audit lit check CLEAR (`#659`).

## Proof & Fix Audit

1. **Lemma 1 (`PROOF.md` L34–64):** Exact block algebra `K_{j,k}^dag = K_{j,k}`, `K_{j,k}^2 = I`, pairwise commutativity on disjoint `S_1, S_2`, product identity `prod K_{j,k} (|psi>, 0)^T = (0, V_w |psi>)^T`, strict `3 x 3` locality, zero square roots / zero divisions (only `+`, `-`, `*`, conj — exact over all 6 fields `Y` including `Q`). Sign check verified: `A_sigma` sets `Delta_1 = -d_1`, `p_1' = (r_1 - Delta_1) mod 3 = (r_1 + d_1) mod 3`, `Delta(p_1', r_1) = -d_1`, `d_1^back = -Delta(p_1', r_1) = +d_1`.
2. **Global `uni-QTM` / `uni-2QFA` well-formedness (`PROOF.md` L69–133, L156–158):** Dedicated `q_sink(x)` self-loops on `omega_0`, while `DEAD(x)` emits `omega_dead != omega_0` (`|Omega'| = |Omega| + 1`, or `|Omega| + 2` if `Omega_n = empty`). Checked every sub-step `u = 0..7` and `s = 72` (and `2QFA` `3 x 4 + 1 = 13`): fixed `(D_i, D_w)` / `D_i`, boundary guards at `u=0, 5`, bijections at `u=2, 4`, unitarity at `u=3`, disjoint merges at `u=7` and `s=72`, zero collisions across all `Q' x Gamma` / `Q'`.
3. **Space bound (`PROOF.md` L8, L152):** Unconditional **`+4`** (`[L-2, R+2]`) verified: `|psi_ell>` has `in` in `[L, R]` and `out` in `V_w Pi_S |psi> subset [L-1, R+1]`; walking to `k = h_2' + Delta_2` reaches at most `[L-2, R+2]`; synchronous `K_{j,k}` at `u=3` produces `|psi_{ell+1}>` whose support again lies in `[L-1, R+1]` (for `k = R+2`, `A_sigma^dag (V_w Pi_S |psi>) = Pi_{j,R+2} Pi_S |psi> = 0`).
4. **Prior art citations (`PROOF.md` L13–18):** cites ON00 (`9811069` vs `9906095v3`), SW04 (`0405174`), GNVW12 (`0910.3675`), ANW08/11 (`0711.3975`), MW19 (`1808.01701`).
5. **Minor non-blocking nit:** `PROOF.md` L63 cites `Condition 1 of well:QTMs, L7544–7560` (Condition 1 is actually `L7573–7586`).

## Verification Runs

1. **Clean-room script** (`scratch/clean_check_anw_uniqtm.py`, written before reading revised `verify.py`, pure `fractions.Fraction`, zero float):
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_anw_uniqtm.py`
   - Exit `0`: `CLEAN-ROOM ANW UNIQTM CHECK: ALL PASSED (audit2_ce=[states:7128,excess:(1, 1)], 2d_writes=[states:14256,excess:(1, 1)], 2qfa_no_n=[states:456])`
   - Full `100%`-of-`Q' x Gamma` / `Q'` Gram-matrix WF checks passed on all 3 machines (incl. `@audit-2`'s `V = T_2 H_{345} T_1`, a 2D-coupled `CNOT(q, g)` write QTM, and `Omega_n = empty` `2QFA`), exact `K^T = K` / `K^2 = I`, exact 73-/13-sub-step density-matrix & probability equality, zero sink/`omega_dead` amplitude, `excess=(1,1)<=2`.
2. **Revised author `verify.py`** + external AST check:
   - Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-uni-qtm-2qfa/verify.py`
   - `AST_BAD: []` (0 floats, 0 `/`, 0 `//`, 0 `float()`, no `math`).
   - Exit `0`: `TEST 1a` (`12/25`), `FULL uni-QTM WF PASS` (`7128 states x 1 syms x 3 tape syms`), `PASS (TEST 1)`, `PASS (TEST 2a: 804 states incl. 180 sinks, 7 strings, T_macro=13)`, `PASS (TEST 2b: 456 states incl. 96 sinks, 3 strings, T_macro=13)`, `FULL uni-QTM WF PASS` (`25560 states x 2 syms x 4 tape syms`), `PASS (TEST 3)`, `PASS`.
   - Audited `verify.py` L1–1010: genuine full Gram-matrix check over all `all_Q` (incl. every sink) and all `Gamma`/`Sigma_t`, genuine 2D-coupled `TEST 3` (`u_loc` + `CNOT` + `V = T_2 H_{345} T_1`), zero hardcoded drops, zero floats.

## Handoff

Ready for `@audit-2` Round 2 re-audit (`author=scout-1`, `Gate 2=watch-4`, route Gate 3 PASS to `watch-1`, `watch-2`, or `watch-3`).
