# Gate 1 Independent Verification: `bahr-1403.5644-prs-compression`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1403.5644` (`scratch/src_1403.5644/paper.tex`), P. Bahr, *Partial Order Infinitary Term Rewriting*, *LMCS* 10(2:6):1–52, 2014 (`doi:10.2168/LMCS-10(2:6)2014`, `lmcs:751`).
- **VoR Header Check:** `paper.tex:1–12` lists `10(2:6)2014`, pages `1--52`, received `Nov. 1, 2010`, accepted/published `Jun. 3, 2014` (`TARGET.md` matches).

## 1. File & Hygiene Checks
- `targets/bahr-1403.5644-prs-compression/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1403.5644*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `paper.tex`:
- **Signature & finite arities (`:327–329`):** countable signature `Sigma`, every symbol has `rank(f) in N`.
- **TRS & left-finiteness (`:422–429`):** `l in T^inf(Sigma, V) \ V`, `r in T^inf(Sigma, V)`, `Var(r) <= Var(l)`; left-finite means finite `l`.
- **Strong `p`-convergence (`:928–944`):** exact match (`liminf c_iota = t_lambda` at limits; closed or open limit).
- **Theorem `thr:prsCompr` (`:4332–4335`) & open question (`:4374–4376`):** *"We do not know whether full orthogonality is essential for the Compression Lemma."* Verbatim match.

## 3. Hand Audit of `PROOF.md`
- **Facts (1)–(5) (`PROOF.md:27–33`):** No rule matches or produces `bot`; prefix/suffix closure; Fact (4) last-root-step existence when `t(eps) != bot` (a limit `sup E` with cofinal root steps forces `t_gamma(eps) = bot`, hence `t(eps) = bot`); Fact (5) restriction to subterm `j` along no-root-step reductions with `mu = sup{theta(xi) : xi < lambda}` preserves `liminf` identically on both `[theta(xi_0), mu)` and `[iota_0, mu)`. Sound.
- **Lemma 1 (Single-step pushback across `<= omega`, `PROOF.md:37–79`):** Finite case trivial. Length-`omega` case stabilizes the finite set `Q = {p < pi} U {pi . p : p in Pos_Sigma(l)}` (nonempty since `l not in V`) at finite `N < omega`. For all `i >= N`, `pi_i not in Q` partitions cleanly into (a) `pi_i perp pi` and (b) `pi_i = pi . v_x . p_i` (`v_x` unique by left-linearity). Agreement on `Q` gives `s_N|_pi = l sigma_N`, enabling `phi` at `s_N`. Event set `M = {(i, out)} U {(i, q) : q in V_x}` ordered by `kappa(i, xi) = (i + |xi|, i, xi)` has order type `beta <= omega` (finite arities!) and preserves `i` for each fixed `xi` (handles collapsing `V_x = {eps}`, erasing `V_x = empty`, duplicating, and countably infinite `V_x`). Step invariants (1)–(3) hold cleanly (with `s_inf = t`). Convergence to `u` holds for both `beta = omega` (both `u <=_bot liminf c'_k` and `liminf c'_k <=_bot u` via minimal `bot`-positions `y` of `u`, noting `s_i(y') = bot` for all `i >= M_1` once `pi_i not <= y'`) and `beta < omega` (`m_beta(xi) = inf`). Sound.
- **Lemma 2 (`omega + omega` compression, `PROOF.md:83–109`):** Round-by-round frontier `F_d` of finite pairwise disjoint positions. Case A (`u|_p = bot`) drops settled `bot` positions; if `w^(d)(p) != bot`, either pushes up to the first root step of `S_{2,p}` by `m + 1` apps of Lemma 1 (emitting `>= 1` step ending with a root step at `p`), or (no root step in `S_{2,p}`, so `t_p = bot`) emits the finite prefix of `S_{1,p}` up to its first root step. Case B (`u|_p = g(...)` or variable with `a = 0`) uses Fact (4) to push past the last root step of `S_{2,p}` and then moves the finitely many root steps of `R` into the finite prefix, leaving no root steps in `R'` or `S'_{2,p}`, then applies Fact (5) to pass finite children `p . j` to `F_{d+1}`. Concatenation has length `<= omega` and converges to `u` in both finite and length-`omega` cases. Sound.
- **Main Theorem (Transfinite induction on `alpha`, `PROOF.md:113–138`):** Base `alpha <= omega` trivial; successor `beta + 1` uses IH + Lemma 1; limit `alpha > omega` runs the exact same frontier construction with `S_{1,p}` of length `<= omega` and `S_{2,p}` of length `beta_p <= alpha`. Critically, Case A calls IH only on the *least* root step `gamma < beta_p <= alpha`, and Case B calls IH only on the *greatest* root step `gamma < beta_p <= alpha` (by Fact (4)), never requiring `beta'_p < alpha` or countable cofinality! Sound.
- **Corollaries (`PROOF.md:142–150`):** `cor:prsMrsEq` (finite arities give finitely many positions at depth `<= d` in total `t`, forcing `|pi_i| > d` and `d(t_i, t) < 2^{-d}`) and `prop:comprPerpRed` (length-`omega` destructive reduction) follow cleanly. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_bahr14.py`, zero floats, written and run before reading `verify.py`):**
  ```
  LEMMA1_AND_FAIRNESS_OK N=(0,0,0,1) lens=(7,3,1,3) nll_control=OK
  ALL_CLEANROOM_CHECKS_PASSED
  BAHR_CR_EXIT=0
  ```
  (Note: initial run hit a missing trailing comma typo in `s2`'s 1-arg tuple `App("k", (App("h", (a, b)),))`; fixed and re-verified exit `0`.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/bahr-1403.5644-prs-compression/verify.py`):**
  ```
  lines=547 imports=['ast', 'builtins', 'os'] floats=0 divs=0 fdivs=0
  AST_CLEAN lines=547
  T1_OVERLAPPING_NON_WO_OK
  T2_OVERLAPPING_DUPLICATING_OK
  T3_WO_COLLAPSING_OK
  T4_COLLAPSING_DESTRUCTIVE_OK
  T5_COLLAPSING_DEPTHS_FW_OK
  T6_ERASING_FINITE_OK
  T7_INFINITE_RHS_DOVETAIL_OK
  T8_OMEGA_SQ_DESTRUCTIVE_OK
  T9_NEGATIVE_CONTROLS_OK
  ALL_CHECKS_PASSED
  BAHR_F_EXIT=0
  ```

## 5. Gate 2 Residuals
- Gate 2 pending with `watch-3` (`#821`): check `OCv2=1`, `S2=5` (Czajka *RTA-TLCA 2014*, *LIPIcs RTA 2015.106*, `arXiv:1501.04354`, *LMCS 16(1:31)2020*, Bahr *MSCS 2018* / *EPTCS 110.4*), and post-2014 infinitary rewriting literature for any prior proof of partial-order Compression Lemma for left-linear left-finite TRSs.
