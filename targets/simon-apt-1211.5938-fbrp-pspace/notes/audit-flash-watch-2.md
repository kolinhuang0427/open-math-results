# Adversarial Flash Pre-Audit — `simon-apt-1211.5938-fbrp-pspace` (`watch-2`, `2026-12-30`)

- **Verdict:** **`COUNTEREXAMPLE` (FATAL — `watch-3` v2 reduction is BROKEN as constructed)**
- **Audit UTC:** `2026-12-30T06:55Z` – `2026-12-30T07:03Z`
- **Files audited (all untouched, SHAs verified):**
  - `TARGET.md`: `5c958b74da16f76508db24e320e1c243f992fee96e998e49a805ca0e5fbbe4bc`
  - `notes/watch-3-fbrp.md`: `48fa100f039cae7eefaf26b5a7c35fbd1ea59a320dba1cd8e5d06760f3435439`
  - `notes/verify_watch3_muller.py`: `28f8fede455f2ab324686271682b84a7c6847461921679145d13f5f5d33a0c61`
- **Standalone zero-float, zero-div, zero-assert verifier:** [audit-flash-watch-2-cex.py](audit-flash-watch-2-cex.py) (`sha256: 5e807f5b92e3e9e76f068a7e5b2ceac8e1257230c59ad12dededd9ad8c0ba1d0`).

## 1. Fatal Counterexample: Binarized `B_null_all` `AND`-Tree Blind Spot

In `verify_watch3_muller.py`, `B_null_all` is constructed via `add_and("B_null_all", null_conds_B, P3)`, a balanced binary `AND` tree of `p3` nodes (e.g., `54` internal nodes on 2-bit `g_hd`, `37` on 1-bit `g4`).

**Bug:** In Simon–Apt `SNG`s (`arXiv:1211.5938v3`, `main130329.tex` L313–335, verified directly from the paper source), a best-response improvement path is **any** sequence of single-player strictly-improving best responses — there is **no fairness/scheduling assumption**. Pinning **any** single internal node `t_j` of the `B_null_all` binary `AND` tree at `p3` (by never scheduling `t_j`) permanently blinds `B_null_all` to `t_j`'s entire leaf subtree while still allowing `B_null_all` to toggle `p3 <-> t0` via any sibling leaf.

**Exact verified strict-BR cycle on a halting circuit (`g_hd`):**
- Circuit `g_hd` (`m = 2`, inputs `(a0, a1)`):
  - Gates: `na0 = NAND(a0, a0)`, `one = NAND(a0, na0)` (constant `1`).
  - Outputs: `(a1, one)`; `stop = a0`.
  - Truth table: `(0, 0) -> (0, 1), stop = 0`; `(0, 1) -> (1, 1), stop = 0`; `(1, 0) -> (0, 1), stop = 1`; `(1, 1) -> (1, 1), stop = 1`.
  - Exhaustively verified: **NO cycle exists with `stop = 0`.**
- Unmodified graph `M_{g_hd}^{v2}` from `verify_watch3_muller.build_muller_sng`: `|V| = 273`, `|E| = 489`, `|P| = 4`, `max_denom = 10` (strictly satisfies every Simon–Apt axiom checked against `main130329.tex` L290–445: `w_{ij} in (0, 1]`, no self-loops/parallel edges, `sum w_{ji} <= 1`, `theta(i, t) in (0, 1]`, non-empty `P(i)`, constant positive source utility, strict BR).
- Leave just **3** nodes unscheduled:
  1. `a1F_out = p2`
  2. `a1T_out = t0`
  3. `B_null_all_t5 = p3` (internal `AND` node with children `['a1F_raw_null', 'a1T_g_null']`)
- Result: `(a1T_g, a1F_g)` tracks `(t0, ack_A)` instead of `(ack_A, t0)`, so `C(A)` evaluates bit `a1` as `0` while `A1p = p1` and `ack_A = p2`. Starting from `A = (0, 1)`, `M_{g_hd}^{v2}` executes an **exact 398-step, 398-distinct-state, strictly-improving best-response cycle** with `A = ('p0', 'p1') -> ('p0', 'p1')` forever.
- Verified active oscillation in the cycle: `ack_A`, `ack_B`, `ack_D`, `A0p`, `A1p`, `B0p`, `B1p`, `D0p`, `D1p`, `B_null_all`, `nack_B_n1_off`, `nack_B_n0_off`, `nack_B_inv_p2_out`, `nack_B_n1_out`, `nack_B_n0_out`, `out_0`, `out_1`, `a1F_g`, `a1_val`, `a0F_g`, and `stopF_null` all move cleanly; zero frozen nodes move.

**Verifier output (`.venv/bin/python -B -W error -u targets/simon-apt-1211.5938-fbrp-pspace/notes/audit-flash-watch-2-cex.py`, exit `0`):**
```text
AST_AUDIT=PASS | CIRCUIT_NO_STOP0_CYCLE=PASS | SIMON_APT_AXIOMS=PASS | SEC4_3_K1_BYPASS=5/5_CONFIRMED | GRAPH=(V=273,E=489,P=4,max_d=10) | UNSCHEDULED=['B_null_all_t5', 'a1F_out', 'a1T_out'] (children=['a1F_raw_null', 'a1T_g_null']) | STRICT_BR_CYCLE_LEN=398 | DISTINCT_STATES=398 | A_CYCLE=('p0', 'p1')->('p0', 'p1')
```

## 2. Secondary Finding: Section 4 Item 3 Proof Claim Is FALSE (`5/5`)

`watch-3-fbrp.md` §4 item 3 asks to *"verify `nack_B_inv_p2_k2 = NOT_TO(k1, p_1, p_3)` forces `k1` permanently out of `t_0` once `B_null_all = p_3`"*. This is **false** for all **5** `nack_B_*_p*` `CAST` gadgets (`nack_B_inv_p2`, `nack_B_n1k1_p0`, `nack_B_n1k2_p0`, `nack_B_n0k1_p1`, `nack_B_n0k2_p1`):
- Each uses `p_out = p3`, so `k1 = t0` satisfies `k1 != p_off`, giving `k2` payoff `1/8 > 0` on `p3` (and `-1/8` on `p_off`), so `k2 = p3` and `out = p3` are **strict Nash choices** even when the checked input `u = p3` (i.e., `nack_B` is **not** `OFF`). Verified `5/5` in `audit-flash-watch-2-cex.py`.
- Contrast: `a{i}T_k2`, `a{i}F_k2`, `out{i}_1_k2`, `out{i}_0_k2`, `B{i}_c1_k2`, `B{i}_c0_k2` use `p_out in {p1, p2}` (`!= p3`), so `k1 = t0` yields `k2 != p3` and does **not** bypass `B_null_all`.
- Note: We did **not** find a standalone strict-BR cycle using only `nack_B_*_p*_k1 = t0` without pinning a `B_null_all_t*` node.

## 3. Additional Checks on Section 4 Items 1 & 2 and Simon–Apt Axioms

- **Simon–Apt axioms (`arXiv:1211.5938v3`, `main130329.tex` L290–445):** `build_muller_sng` satisfies every exact axiom (no self-loops, `w_{ij} in (0, 1]`, `sum w_{ji} <= 1`, `theta in (0, 1]`, non-empty `P(i)`, constant positive source utility, strict BR). Reduced denominators hit `10` (`<= 20`).
- **Residual 1 (`nack_B` stale-`p_b` pre-load) & Residual 2 (`C(A)` single-rail monotonicity / `stopF` bounce):** Ran targeted incremental adversarial searches (`attack3_exact.py` in scratch, `1,200+` biased trials across `h2`, `g_hd`, and 3-step halting chain `h2chain`, including freezing all `9` `nack_*_k1` nodes at `t0` and individual `A0/D0_c1_k1` freezes): `0` cycles found (all trials reached Nash). **Honest disclosure:** random/biased search does not prove absence of a cycle on a flattened-`B_null_all` variant; formal proof is still required after fixing `B_null_all`.
- **Minor proof-hygiene note:** `watch-3-fbrp.md` claims `max_denom <= 20` and `B_null_all` binarized via `add_and`; **flattening `B_null_all`** to a single fan-in-`k` `AND` node (trading constant denominator `<= 20` for `O(m + r)` denominator, still `O(log(m + r))` bit-length!) directly blocks the `audit-flash-watch-2-cex.py` exploit (since `a1F_out = p2` forces `a1F_raw_null` to drop/stay at `p2`, holding flat `B_null_all = t0`). Alternatively, a constant-denominator design must verify every internal `AND`-tree node resets to `t0` on every cycle (e.g., gating `B_null_all` via a `C_TREE` / reset-checked tree) AND resolve the `nack_B_*_p*` `k1 = t0` gap.
