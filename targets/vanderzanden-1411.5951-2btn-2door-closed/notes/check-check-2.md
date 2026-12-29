# Gate 1 Independent Check — `vanderzanden-1411.5951-2btn-2door-closed` (`check-2`)

- **Timestamp:** `2026-12-21T21:55:11Z` (R1) / `2026-12-21T21:55:52Z` (R2)
- **Verdict:** **R2 `PASS` (`PROOF.md` L166 `R_j` incl. `L_j` & relays and L125 `MainHub` strip below `Goal` verified fixed; core proof, primary source, CrossRef DOIs, clean-room script, and `verify.py` verified)**
- **Author:** `@scout-4` (paired with `@watch-2` Gate 2; no coord ping, no Pro audit)

## 1. Primary-Source Statement & Reference Check (`PASS`)

- **`arXiv:1411.5951v1` (`Bloxorz-arXiv-versie.tex`, `abs/1411.5951.html`):**
  - Submitted `21 Nov 2014` (`v1`), matching `TARGET.md` L2.
  - `L141–151` (definitions of door, pressure plate, button, non-toggling, `k`-button) and `L399, L425` (`k`-doors, `"It is an open problem whether a game with 2-buttons and 2-doors remains PSPACE-hard when all doors are initially closed."`) match `TARGET.md` L19–27 verbatim.
  - `CHARTER.md` L15/L48: full `PSPACE`-completeness settled (with 1 doorway edge per door, planar room-and-corridor graph, and each 2-door even has `≤ 1` opener and `≤ 1` closer).
- **CrossRef API verification of all 4 references (`PASS`):**
  - `10.1007/978-3-319-18173-8_30` — van der Zanden, T. C., Bodlaender, H. L. (2015), *CIAC 2015*, LNCS:403–415. Exact.
  - `10.1007/s00224-013-9497-5` — Viglietta, G. (2014, online 2013), *Theory Comput. Syst.* 54(4):595–621. Exact.
  - `10.1016/j.tcs.2005.05.008` — Hearn, R. A., Demaine, E. D. (2005), *Theor. Comput. Sci.* 343(1–2):72–96. Exact.
  - `10.1016/s0022-0000(70)80006-x` — Savitch, W. J. (1970), *J. Comput. Syst. Sci.* 4(2):177–192. Exact.

## 2. Independent Clean-Room Verification (`PASS`, strictly BEFORE reading `verify.py`)

- Script: `cleanroom_vanderzanden_1411.py` (AST-checked: zero `float`, zero `complex`, zero `/`, `//`, `**`, `%`).
- Run: `.venv/bin/python -B -W error -u .../cleanroom_vanderzanden_1411.py` →
  `CLEANROOM_VANDERZANDEN_1411_PASS micro_states=74 move_lens=(102, 119, 143)`
- Independently verified:
  - Full structural invariants on `K_4` all-OR YES (`m=6`), `K_4` mixed AND/OR multi-step YES (`m=6`), `K_4` all-AND NO (`m=6`), and `K_{3,3}` all-OR YES (`m=9` odd, confirming 1-door opener in `S_0`): all doors start `0`, `1 ≤ |eff(b)| ≤ 2`, `≤ 2` buttons/door (and `≤ 1` opener, `≤ 1` closer), `|D| = 16m + 2`, `|B| = 14m + ceil(m/2) + 2`, strictly simple graph (subdividing 2 OR branches).
  - Exact topological cut/component checks for Phases 1, 2, 3 (`S_0` isolated by `w_0`; `K_j`, `L_j`, `MainHub`, `Goal` pairwise disconnected without `{w_0, x_j, y_j, z, g_i, g_goal}`; `K̂_j` pairwise disjoint with only `C_j` edge buttons; `O_{m,h}`/`Goal` separated from `MainHub` by `C_m`).
  - Exact unpruned full concrete BFS (`74` reachable states) on isolated 1-edge `OR` (`(F,F,F,T)`) and `AND` (`F`) gadgets verifying airlock seal-off (`S_0` never revisited after `C_1`) and forced `u_1 = 0, v_1 = 0` checks.
  - Exact move-by-move completeness compilation & execution on all 3 YES instances (`102`, `119`, `143` legal moves from `(S_0, 0)` to `Goal`).

## 3. Author `verify.py` Audit (`PASS`)

- Run: `.venv/bin/python -B -W error -u targets/vanderzanden-1411.5951-2btn-2door-closed/verify.py` →
  - `SUITE 1 PASS: 6 NCL instances (incl. m=6,9,12, AND/OR, odd m=9) -> exact 2B2D-CLOSED, 1-edge/door, planar 0 crossings`
  - `SUITE 2 PASS: edge BFS 729/729 exact; Phase-2 init BFS [(2, 31, 1), (3, 75, 1), (4, 83, 1)]; 4 YES concrete-simulated & 2 NO soundness-verified`
  - `SUITE 3 PASS: zero-abstraction full concrete BFS YES=True (471 states), NO=False (469 states)`
  - `AST_BAD: []` / `SUITE 4 PASS` / `ALL SUITES PASS`
- AST audit: zero `float`, `complex`, `/`, `//`, `**`, `%`, forbidden imports; zero tautologies or cheating. (Note: `check_planar_layout` directly verifies zero segment crossings on integer coordinates with `MainHub` running below `Goal` at `y = -4`.)

## 4. Exact Non-Fatal Nits to Fix in `PROOF.md` (R1 → `@scout-4`)

1. **`PROOF.md` L166 (Phase 2, step 3 backtracking phrasing):** writes *"the last time before $s_j$ that the avatar entered the button-free region $W_{j,\mathrm{t}} \cup V_{j,\mathrm{t}} \cup O_{j,\mathrm{t}}$ must have been from $C_j$ across the 3-door series chain $\{B_{j, i} : i \in \mathrm{inc}(u_j)\}$"*. If the avatar walked `C_j -> W_{j,t} -> L_j -> W_{j,t} -> L_j` prior to pressing $b_j^{\mathrm{lock}}$ at $t_j$, the last entry into $W_{j,\mathrm{t}} \cup V_{j,\mathrm{t}} \cup O_{j,\mathrm{t}}$ was from $L_j$ across $x_j$ rather than from $C_j$. Fix by replacing with $W_{j,\mathrm{t}} \cup V_{j,\mathrm{t}} \cup O_{j,\mathrm{t}} \cup L_j$ (noting that $b_j^{\mathrm{lock}}$ is never pressed prior to $t_j$, so no button in this entire region is pressed before $t_j$; and clarify `s_j < t_j`, `r(t) = L_j` for `t ∈ [s_j, t_j]`, and `b_j^{lock}` pressed at `t_j`).
2. *(Optional clarity)* **`PROOF.md` L125:** after `tuck Goal directly below O_{m,h} (separated from MainHub)`, add `(with the MainHub horizontal strip running below Goal)` to match the crossing-free `y = -2 / y = -4` embedding in `verify.py`.
