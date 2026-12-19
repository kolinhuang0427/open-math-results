# Independent Zero-Float + Raw PySAT Check (`check-4`): `lyons2011-split-star-coloring` (Antipodal-Double `PROOF.md` v2)

**Verdict: PASS** *(0 blocking flaws, 0 gaps, 0 typos — ready for Gate 3 & Report `#382`!)*  
**Checked at:** `2026-12-13T15:13Z`  
**Script:** `targets/lyons2011-split-star-coloring/notes/check-check-4.py` (written strictly from `PROOF.md` v2 BEFORE reading `verify.py`; pure `int` + `pysat` `Cadical195`, AST zero float / zero `ast.Div`).

## 1. Line-by-Line Audit (`PROOF.md` v2)
- **Bibliographic fix verified (`L5/L18`, `TARGET.md` L10/L29):** All 6 coauthors of `arXiv:2008.09415v6` (incl. Siani Smith) present.
- **Lemma 1 (Exact Tournament Characterization, L30–38):** 100% airtight.
- **Layer 1 `T_gad` & Lemma 2 (`P1, P2, P3`, L48–104):** 100% airtight (exact tournament rules 1–7, `N_{T_gad}^-(b_P) = P U {b_L, a_4}`, `N_{T_gad}^-(b_L) = L U {a_3}`, all `P1` witnesses incl. `q_l`, `P2`, and all 4 cases of `P3`).
- **Layer 3 `T_0` & Lemma 3 (Antipodal Rigidity, L106–170):** 100% airtight (`2M_0`-regular, eq. (1) `N_{T_0}^+(x) u N_{T_0}^+(x') = K \ {x'}`, Claims 3.1–3.4 locking `pi(a) = a` and all non-free arcs).
- **Lemma 4 (Completeness & Soundness, L176–205):** 100% airtight — **v1 L191 fix verified:** `b_P` gives `c_i in P U {b_L, a_4}` and `t_i in B_{var,i}` with `t_i ->_T b_L` eliminates `b_L`, leaving `c_i in P U {a_4}` and then `c_i in {p(t_i), p(f_i)}`. Exact counts `M_0 = 5n+m+7`, `N = 20n+4m+29`, `|V| = 41n+9m+58`.

## 2. Verification Runs
1. **Independent raw no-Lemma-1 `P4`-forbidding `Star N-Coloring` SAT (`check-check-4.py`, `task-1492`):** Verified Lemma 2 (`P1, P2, P3`), `T_0` `2M_0`-regularity & eq. (1), exact counts, explicit Lemma 4 witnesses, and raw `P4`-forbidding `Cadical195` on `UNSAT_1v` (`N=57`), `SAT_1v` (`N=53`), `SAT_2v_xor` (`N=77`), and `UNSAT_2v` (`N=85, |V|=176`) — `4/4` exact before cancelling slow `O(N^3)` `SAT_3v` tail.
2. **Independent raw Tournament SAT + Lemmas 2–4 + raw witnesses (`task-1514`):** Exit `0`, **`6/6` PASS** (`UNSAT_1v`, `SAT_1v`, `SAT_2v_xor`, `UNSAT_2v`, `SAT_3v`, `UNSAT_3v` up to `N=121, |V|=253`, `0` mismatches).
3. **Finder's verifier (`verify.py -B -W error -u`, `task-1493`):** Exit `0`, **`ALL CHECKS PASSED`** (AST zero float/complex/div; Stage 2 `60/60`; Stage 3/4 `12/12` up to `4-var` `N=133, |V|=276`; Stage 5 raw no-tournament SAT `3/3`).
