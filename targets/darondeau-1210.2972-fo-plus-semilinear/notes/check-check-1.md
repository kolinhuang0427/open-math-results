# Gate 1 Independent Verification — `darondeau-1210.2972-fo-plus-semilinear`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits — cleared after narrowing & rename from `#922`)
- **Target:** `targets/darondeau-1210.2972-fo-plus-semilinear/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`; old `darondeau-1210.2972-fo-reach-semilinear` removed)
- **Primary source verified:** `scratch/1210.2972/finalFull.tex` (arXiv `1210.2972v2`, *LMCS* **8**(4:9):1–28, 2012, `doi:10.2168/LMCS-8(4:9)2012`):
  - §5 Table 1 row 2 (l. 3421, VoR p. 26): `MC_URG(FO(->+))` on effectively semilinear `Reach(N)` (`open` — **distinct** from Table 1 row 3 / Open Problem 5 `MC_URG(FO(->*))`, already resolved in `targets/darondeau-1210.2972-semilinear-fo-reach/`, `INDEX.md:783`, and cross-referenced cleanly).
  - Cor. `corollary-undecibility-FOtransitive` (ll. 2690–2710, `=`-free fixed `FO(->+)` sentence) verified verbatim.

## 1. Independent Hand Audit of `PROOF.md`
- **§1 Construction (`N̂`):** `n + 6` places, `|T| + 3n + 11` transitions (6 groups); handles `n = 0`, `M_0 = 0`, neutral transitions, and `T = ∅`.
- **§2 Lemma 1 (`Reach(N̂) = U`):** Exact closedness across `S_0, S_1, B_1, B_2, A`, phase monotonicity, `U ⊆ Reach(N̂)`, and explicit `n + 6` linear sets are completely airtight.
- **§2 Lemma 2:** 2-step self-reachability cycles `s_{12}; s_{21}` / `s_{21}; s_{12}` in `B_1 ∪ B_2`, `ι(m) = (m; 0,0,1,0,1,0)`, `{w : x_1 ->+ w} = ι(Reach(N))`, and preservation/reflection of `->+` and `=` are completely airtight.
- **§3 Lemma 3 (`FO(->+)`):** Unique pair `(x_0, x_1)` under `θ^+` (strictly `->+`, zero `=`/`init`/`->`/`->*`, fixed sentence when input `φ` is fixed) and relativization to `D(x_1)` are completely airtight.

## 2. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_darondeau12_plus.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `NET_OK empty_n0 |U_box|=27 |Reach_N|=1`
  - `NET_OK cycle_n1 |U_box|=81 |Reach_N|=3`
  - `NET_OK dead_n1 |U_box|=81 |Reach_N|=2`
  - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/darondeau-1210.2972-fo-plus-semilinear/verify.py`, post-narrowing):
  - AST audit: `lines=402 imports=['ast', 'builtins', 'collections', 'os', 'sys'] floats=[] float_calls=[] divs=[] fdivs=0`, `AST_CLEAN lines=402`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `NET_OK N_empty n=0 U_box=18 N_reach=1 plus_true=1`
  - `NET_OK N_cycle_M0 n=2 U_box=72 N_reach=2 plus_true=3`
  - `NET_OK N_deadlock n=2 U_box=72 N_reach=3 plus_true=2`
  - `NET_OK N_prod_cons n=2 U_box=108 N_reach=4 plus_true=3`
  - `ALL_CHECKS_PASSED`

## 3. Gate 2 Residual (`watch-4`)
- Run Gate 2 strictly for **Table 1 row 2 `MC_URG(FO(->+))`** (`OA` daily `$0` until `2026-12-25T04:40Z`; note `S2=14` LMCS / `S2=7` FSTTCS'11 already gathered in `TARGET.md`).
