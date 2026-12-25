# Gate 1 Independent Verification: `turrini-1410.8314-branching-minor-cost`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1410.8314v1` (`scratch/src_1410.8314/1410.8314v1.tex`), A. Turrini & H. Hermanns, *Cost Preserving Bisimulations for Probabilistic Automata*, *LMCS* 10(4:11):1–58, 2014 (`doi:10.2168/LMCS-10(4:11)2014`).
- **VoR Header Check:** `1410.8314v1.tex:1–12` lists `10(4:11)2014`, pages `1--58`, received `Mar. 10, 2014`, accepted/heading date `Dec. 17, 2014` (`TARGET.md` matches).

## 1. File & Hygiene Checks
- `targets/turrini-1410.8314-branching-minor-cost/TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1410.8314*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `1410.8314v1.tex`:
- **PA finiteness & reachability (`:465–466`):** finite `S, D`, every state reachable from start state — satisfied by `A_1` (6 states), `A_2` (6 states), `A_3` (3 states).
- **CPA cost function (`:969–971`):** arbitrary total function `c : D -> R^{\ge 0}` (no per-action uniformity constraint). All costs in `A_1, A_2, A_3` are strictly positive integers `>= 1`.
- **Border states, Definition 6.5 (`:1412–1416`):** exact match.
- **Minor cost weak probabilistic bisimulation, Definition 6.6 (`:1418–1439`):** exact match. Notably, every minimizing `rho_2` / `rho_3` in our counterexample is *unique*, so the counterexample holds under both the literal existential reading of `(1)(d)` and the stronger universal-over-minimizers reading.
- **Proposition 6.9 (`:1470–1474`) & Result A.11 (`:2735–2737`):** exact invalid step verified verbatim (`"Note that Supp(gamma_2) <= B(W_{32}) cap S_2. This implies that there exists gamma_1 ... c_1(s_1 ==>^tau gamma_1) <= c_2(s_2 ==>^tau gamma_2)."`).
- **Section 8 conjecture (`:2112–2113`):** verbatim match (`"We conjecture that requiring the underlying weak bisimulations to be branching is enough to achieve the corresponding transitivity and compositional properties, as well as polynomial decision algorithms."`).

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **`A_1, A_2, A_3`:** finite acyclic DAGs, fully reachable from `r_1, s_2, s_3`, shared alphabet `H = {tau}`, `E = {a, b}`, Dirac distributions only, integer costs `>= 1`.
- **`(A_1, c_1) <=_p (A_2, c_2)`:** `W_{21}` (`K_S, K_X, K_Y`) is a branching probabilistic bisimulation (all `tau`-transitions stay inside `K_S`). `C_{21}` covers `s_2 C r_1` and all 6 states of `S_2`. Border sets are `B(W_{21}) cap S_1 = {s_1, p_1, x_1}` and `B(W_{21}) cap S_2 = {q_2, b_2, x_2}`. All 6 active transitions checked:
  - `(s_2, r_1), s_2 -tau(1)-> t_2`: `lambda delta_{q_2} + (1-lambda) delta_{b_2}` has cost `2 - lambda`, uniquely minimized at `lambda = 1` (`rho_2 = delta_{q_2}`, total `1 + 1 = 2`); matched by `r_1 -tau(1)-> s_1` (`s_1 in B`, `(q_2, s_1) in C_{21}`, cost `1 <= 2`, branching).
  - Remaining 5 transitions (`t_2->q_2`, `t_2->b_2`, `q_2->x_2`, `b_2->x_2`, `x_2->y_2`) match with exact costs `1<=1, 2<=2, 10<=10, 1<=1, 1<=1` (clause 2 for `y_2`, which deadlocks). Sound.
- **`(A_2, c_2) <=_p (A_3, c_3)`:** `W_{32}` (`L_S, L_X, L_Y`) is a branching probabilistic bisimulation; `C_{32} = {(s_3,s_2),(x_3,x_2),(y_3,y_2)}`. `B(W_{32}) cap S_2 = {q_2,b_2,x_2}`, `B(W_{32}) cap S_3 = {s_3,x_3}`.
  - `(s_3, s_2), s_3 -a(4)-> x_3`: unique `rho_3 = delta_{x_3}`, cost `4`; matched by branching `s_2 -tau(1)-> t_2 -tau(2)-> b_2 -a(1)-> x_2` (`x_2 in B`, `(x_3,x_2) in C_{32}`, cost `4 <= 4`).
  - `(x_3, x_2), x_3 -b(1)-> y_3`: clause 2, matched by `x_2 -b(1)-> y_2` (cost `1 <= 1`). Sound.
- **`(A_1, c_1) </=_p (A_3, c_3)` (across ALL weak or branching `W`):** `x_3 in B(W) cap S_3` has no `tau`-transitions, so `rho_3 = delta_{x_3}` (total cost `4`). Any `u in Supp(rho_1)` satisfies `x_3 W u`, hence must enable a weak `b`-transition; `x_1` is the unique such state in `S_1`, so `rho_1 = delta_{x_1}`. All 3 finite `a`-trace fragments from `r_1` to `x_1` in `A_1` have costs `{11, 13, 21}`, so every scheduler inducing `r_1 ==>^a delta_{x_1}` has cost `>= 11 > 4`. Sound.
- **Invalid step in Result A.11 (`:2735–2737`):** `s_2 -tau(1)-> t_2 -tau(2)-> b_2` gives `gamma_2 = delta_{b_2}` of cost `3`; its unique `C_{21}`-partner is `p_1`, and the unique `tau`-fragment `r_1 -tau(10)-> m_1 -tau(2)-> p_1` has cost `12 > 3`. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_turrini14.py`, zero floats, written and run before reading `verify.py`):**
  ```
  ALL_CLEANROOM_CHECKS_PASSED A1<=A2_OK A2<=A3_OK min_cost_A1_r1_a_x1=11>4 A11_tau_p1=12>3
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/turrini-1410.8314-branching-minor-cost/verify.py`):**
  ```
  lines=369 imports=['collections', 'fractions'] floats=0 divs=0 fdivs=0
  PASS A1<=A2(bisim=92,steps=6,b1=['p1', 's1', 'x1'],b2=['b2', 'q2', 'x2']) A2<=A3(bisim=34,steps=2,b3=['s3', 'x3']) t2_outs=[('q2', 1), ('b2', 2)] A1_a_costs=[11, 13, 21] A3_a_cost=4 A11_gap=(r1->p1:12>s2->b2:3)
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Already with `watch-1` (`#798`): double-check post-2014 literature (incl. `Turrini–Hermanns 2015`, `Hashemi–Hermanns–Turrini 2016`, `He–Hermanns–Chen 2017/2019`, and branching probabilistic bisimulation with costs / rewards) for any prior refutation of Prop. 6.9 / Result A.11 or §8 branching minor-cost transitivity.
