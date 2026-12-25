# Independent Gate 1 Check — `larsen-1510.05774-recharge-existcap-exp` (`check-3`)

**Verdict: PASS (R2)** — All 3 R1 blocking fixes are applied and re-verified (`TARGET.md` L2/L14/L38, `PROOF.md` L3/L82; `verify.py` unchanged, exit `0`, `ALL SUITES PASS`, `AST_BAD: []`). Core theorems, Lemmas 1–3, TM tableau reduction, `M_cnt` counter construction, and clean-room checks all pass cleanly.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:1510.05774` via `tools/arxiv_fetch.py` (`abs/1510.05774.html`: `v1` 2015-10-20, `v2` 2016-10-26, `EPTCS 227, 2016, pp. 1-14`; unpacked `/tmp/1510_05774/{definitions,rechargegames,conc}.tex`).
- **CrossRef `10.4204/EPTCS.227.1`:** verified (`Larsen`, `Laursen`, `Zimmermann`, vol `227`, pages **`1-14`**, issued `2016-10-25`, `is-referenced-by-count: 5`).
- **Verbatim match:** `TARGET.md` L18–20 matches `rechargegames.tex` L46–52 (`prob_solving_recharge_existscap`), and `TARGET.md` L26–28 matches `rechargegames.tex` L224–228 verbatim; `0 \in \mathbb{N}` matches `rechargegames.tex` L70/L169/L174.
- **Blocking defect #1 (`TARGET.md` L2, L14; `PROOF.md` L3):** `EPTCS 227:1-16` is wrong — both CrossRef and arXiv `abs` give **`EPTCS 227:1-14`**; also specify version **`arXiv:1510.05774v2`** (`2016-10-26`).
- **CHARTER L15:** Full complexity classification of Problem 2 (`EXPSPACE`-complete, hence NO to `EXPTIME` unless `EXPTIME = EXPSPACE`, with explicit double-exponential capacity bounds).

## 2. Proof Audit (Line-by-Line)
- **Theorem 1 (`PROOF.md` L18–119):**
  - Case 0 (`W = 0` -> `C = 0` wins since `0 <= t`): **SOUND**.
  - Lemma 1 (No-Large-`res`-Cycle Lemma, `C_cycle = t + W(nt(t+1) + 1)`): **SOUND** (checked `t = 0` and `t >= 1` edge cases; arc containing `L_low` has `>= k = floor((C-t)/W)` high states contributing `>= W k(k+1)/2 >= k >= nt(t+1) + 1 > nt(t+1)`).
  - Case 1 (`0 <= C <= C_cycle`, `Zwick96` pseudo-poly MPG solver -> `EXPTIME \subseteq EXPSPACE`): **SOUND**.
  - **Blocking defect #3 (`PROOF.md` L82 pigeonhole off-by-one in Lemma 2 `=>`):** L82 argues *"if a path traversed `n + 1` `res`-edges entering `(u'_0, C), ..., (u'_n, C)`, then `u'_a = u'_b`"* — that only proves `rk(u) <= n`, not `rk(u) <= n - 1`! Fix: suppose a path from `u \in U` traverses **`n`** `res`-edges entering `(u'_0, C), ..., (u'_{n-1}, C)`. Because `u` is reachable from `(v_init, C)` in `H_sigma`, either some `u'_j = v_init` (giving a cycle through `(v_init, C)` containing a `res`-edge) or all `n` lie in `V \setminus \{v_{\mathrm{init}}\}` (size `n - 1`), so `u'_a = u'_b` for some `a < b` (giving a cycle containing a `res`-edge) — either way contradicting Lemma 1. Hence `rk(u) <= n - 1`. (Everything else in Lemma 2 `<=` and `=>` is **SOUND**, including `n = 1`.)
  - Lemma 3 (safety base `0..t` + `(n+2)`-vertex `Attr_0` step `e > t`, handling `0`-weight cycles via trap at energy `e > t`): **SOUND**.
  - `EXPSPACE` algorithm & capacity upper bound `C <= C_cycle + 2^{n^2 W}` (chain bijection `r: V -> {0..n}` with `r(v_init) <= n-1`, `n^2 W`-bit sliding window `S(e)`, pigeonhole over `C_cycle+1 .. C_cycle+2^{n^2 W}+1`): **SOUND**.
- **Theorem 2 & Corollary (`PROOF.md` L123–198):**
  - Local TM rule `T(c_L, c_M, c_R)`, unique `0`-weight cycle `(v_bot, v_bot)`, all gadgets (`v_bot`, `v_false`, `true_all`, `ge_S`, `ge_n`, `lt_{2^j}`, `range_j`, `bit_{j,b}`, `eq_r`, `mod_0`, `mod_last`, `range_{1..S-1}`, `not_eq_{S-1}`, `lt_{S-1}`, `mod_{\neq 0}`, `mod_{\neq last}`, `mod_mid`, `blank_init`, `init_c`, `cell_c`, `chk`, `v_accept`, `v_init`), tableau invariant, `t = 0`, single `res`-edge, log-space size `O(n + |Lambda|^3)` and weights `>= -(2^n + 1)`: **SOUND**.
  - **Blocking defect #2 (`TARGET.md` L38):** Claims `C_{\min} \ge 2^n \cdot 2^{2^n}`, which is **FALSE at `n = 2`** (`M_cnt` has `C_min = 50 < 64`!) and disagrees with `PROOF.md` L198 (`C \ge S \cdot 2^{S-2} = 2^n \cdot 2^{2^n - 2}`, giving `16 <= 50` at `n = 2`). Fix `TARGET.md` L38 to `2^n \cdot 2^{2^n - 2}`.

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_larsen.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `THM1_LEMMA123_PASS: 390 (arena, C, v_init) checks matched exact MPG solver`
  - `THM2_MCNT_PASS: n=2 S=4 |V|=4667 C_min=50 PROOF_lb=16 TARGET_L38_lb=64`
  - `CLEAN_ROOM_LARSEN_PASS`
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/larsen-1510.05774-recharge-existcap-exp/verify.py`):** exit `0`:
  - `SUITE 1 PASS: 115 exact (cap,game) checks, 101 high-cap (C>C_cycle) checks, 26 chain-enum checks, 15 direct W_R(e) checks`
  - `SUITE 2 PASS: accepting arena |V|=2068 (first accept C=13), rejecting arena |V|=684 (all C<=27 lose, row repeats), all helpers & tableau exact`
  - `SUITE 3 PASS: M_cnt (n=2, S=4, |V|=4669) first accepts at step k=12, i=2, C_min=50 >= S*2^(S-2)=16`
  - `ALL SUITES PASS`
- **External AST audit:** `IMPORTS: [('collections', 25), ('random', 23), ('sys', 24)]`, `AST_BAD: []`.
- **Optional nit #4:** `verify.py` L20 docstring says Suite 3 confirms the Theorem 1 winning set matches on `M_cnt`, whereas Suite 3 runs `compute_W_wellfounded` (Theorem 1 `check_chain_char` is cross-checked in Suite 2).

## R2 Verification (`PASS`)
1. `TARGET.md` L2/L14 & `PROOF.md` L3 verified: `arXiv:1510.05774v2`, `EPTCS 227:1-14`.
2. `TARGET.md` L38 verified: `(2^n-2)`-bit binary counter, `C_{\min} \ge 2^n \cdot 2^{2^n - 2}` (consistent with `PROOF.md` L198 and `M_cnt` `n=2: 50 >= 16`).
3. `PROOF.md` L82 verified: `n` `res`-edges, ruling out `u'_j = v_{\mathrm{init}}` via reachability from `(v_{\mathrm{init}}, C)` + Lemma 1, then pigeonhole on `V \setminus \{v_{\mathrm{init}}\}` (size `n - 1`) proving `rk(u) \le n - 1` (including `n = 1`).
4. `verify.py` unchanged (exit `0`, `ALL SUITES PASS`, `AST_BAD: []`; optional nit #4 docstring wording remains non-blocking).
- **Gate 1 Verdict: `PASS`.**
