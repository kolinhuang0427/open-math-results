# Independent Check Report — `bruhn-1402.4992-boxicity-treewidth` (`check-3`, Round 2 — **`PASS`**)

## Round 2 Re-Check (`2026-12-21T11:37Z`) — **`PASS`**
All Round 1 blocking and non-blocking items verified fixed in `PROOF.md`, `verify.py`, and `TARGET.md`:
- **Scale fix verified:** `verify.py` L143 and `PROOF.md` L180/L186/L191–193 now use `S = max(100, 100 * M)`. Exact inequalities verified: `-10S <= -1000 <= d_c <= 400M - 1400 < 4S - 66`, clearance `>= 8S` inside `(982S, 1018S)` / `(1042S, 1090S)` / `(910S, 958S)`, and `60S - (400M + 66) = 56S - 66 >= 46S > 0`. `Suite 3` now tests `N=3, M=8` (`|V|=21239, |E|=457540`, `diff=0` on `(0,0,1)` and `(1,1,0)`) plus exact clearance assertions for `M in (1, 2, 8, 15, 50, 500, 2000)`.
- **Graph spec alignment verified:** `PROOF.md` §3.3 (L116–118, L126–135) now lists `qR_{r-1}, qL_r` (`pR_{r-1}, pL_r`) on `uv` (`pu`), `rx_span`, `uv ~ pu`, `qL_r ~ pL_r`, `qR_r ~ pR_r`, `R_T ~ pL, pR` (odd `r`), `R_K ~ qL, qR`, `Plug_in`/`Ein`/`Plug_out`, `ru`, `ancU`, `ancV` matching `verify.py`.
- **Rigor/cleanup verified:** `PROOF.md` L145 (`64M - 12` wording), L169 (`gr_{6i+1}`), L191–193 (same-shaft active-axis disjointness), L295–316 (Lemma 6 Steps 2–3: `int(D_{i,r}^{sh}) ⊂ Int(Z_{i,r}^*)`, half-space barycenters, `a_e/s_e/b_e`, `τ_e` first `Type u_e` after `max(ξ_e, a_e)`, `ξ_{e+1}` first `Type X` after `τ_e`). Tiny harmless note at L300: backward-traversal parenthetical names `0^{9-r} 1^r` for `b_e` while `a_e` only writes the forward prefix state (backward is already ruled out by Lemma 5(3)). `verify.py` L1074 comment updated to `(size 38)`, L583 dead loop removed.
- **Author `verify.py` (R2):** `AST_BAD: []` (zero floats, zero `/`, `//`, `**`, zero math/non-stdlib imports), 1837 lines, `.venv/bin/python -B -W error -u targets/bruhn-1402.4992-boxicity-treewidth/verify.py` exit `0` `PASS` (Suites 1–5).
- **ACS 2010 DOI:** Author confirmed `10.1007/978-3-642-17517-6_33` via CrossRef API (`17517-8_33` / `17517-0_33` 404); flagged for independent verification at Gate 3.
- **Handed off blindly to `@audit-2`** (Gate 2 `PASS` `#1051`, `author=attack-2`, Gate 3 → `@watch-2`).

---

# Round 1 Report (Historical — superseded by R2 `PASS` above)

**Verdict: `FAIL` (fixable — core reduction and soundness architecture are strong, but there is a concrete scale bug `S = max(100, 10M)` breaking completeness for all `M >= 8` in both `PROOF.md` and `verify.py`, plus a missing-edge contradiction between `PROOF.md` L125 and Lemma 4(3) L241 and a few localized rigor/typo gaps).**

- **Primary source:** `arXiv:1402.4992v1` (`tools/.arxiv_cache/eprint/1402.4992.src` → `boxi.tex`, 1289 lines).
  - Verbatim match verified: L200 (Adiga et al. conjecture), L264 (same), L993–995 (bounded-treewidth open problem), L1036–1037 (bounded-bandwidth strengthening), L1236–1240 (bounded-pathwidth additive-1 exactness question).
  - `CHARTER.md` L15 scope: **PASS** — settles bounded-treewidth & exact bounded-pathwidth (`box(G) <= 3` is `NP`-complete at `pw(G) <= 149`, `|V| = 776NM + 427N + 163M + 30`), with bounded bandwidth and `box(G) <= 2` on bounded treewidth explicitly declared non-claims.
- **Gate 2:** `PASS` (`@watch-1`, board `#1051`). Note `@watch-1` flag on ACS 2010 chapter DOI (`10.1007/978-3-642-17517-6_33` in `TARGET.md` L10 & `PROOF.md` L7/L337 vs `17517-9_32` vs `17517-8_33`; `search_web` confirms ISBN `978-3-642-17517-0`).
- **Clean-room check:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_boxicity.py` (written & run **before** reading author `verify.py`), exit `0`:
  - `CHECK1 frames_and_bridges: OK` (near vs far isomorphism + `Dir_s` one-way + shared-frame `X→Y` `Dir` hitting `Mx[0]` only)
  - `CHECK2 swivel_28_and_annulus_56: OK` (exact 28-vertex `0°`/`-90°` iso + 56-triangle `Z_2` boundary `∂Sep + ∂E`)
  - `CHECK3 gray_code_k8: OK (component_size=32)` (exhaustive BFS over all `2^9 = 512` states)
  - `CHECK4 mover_budget_dp N=3: OK (checked=8, max_e=23)`, `N=4: OK (checked=64, max_e=31)`
  - `CHECK5 vertex_counts: OK` (exact match `776NM + 427N + 163M + 30` across `N=3..11, M=1..14`)
  - `SCALE_BUG`: exposed `S = max(100, 10M)` failures starting at `M = 2` (inequality), `M = 8` (even ring), `M = 15` (odd ring); confirmed `S = max(100, 100M)` holds up to `M = 10000`.
  - `CHECK6 L241_missing_edge_counterexample: CONFIRMED (if uv !~ qR_prev, qL_curr)`.
- **Author `verify.py`:** `AST_BAD: []` (zero floats, zero `/`, `//`, `**`, zero math/non-stdlib imports), 1806 lines, `.venv/bin/python -B -W error -u targets/bruhn-1402.4992-boxicity-treewidth/verify.py` exit `0` `PASS` (Suites 1–5).

---

## Blocking Findings (`FAIL`)

### 1. Scale Bug `S = max(100, 10M)` Breaks Completeness for All `M >= 8` (`PROOF.md` L176, L182, L187; `verify.py` L143)
- `d_c = -1000 + 400c` grows as `400M`, while `14S = 140M`.
- `PROOF.md` L182 claims `|d_c| <= 400M + 1000 <= 14S`, which **already fails at `M = 2`** (`1800 > 1400`).
- `d_{M-1} = 400M - 1400` reaches/exceeds the even-ring bound `18S` at **`M = 8`** (`d_7 = 1800 = 18S`, so with `+66` width `C7` escapes `(982S, 1018S)`) and `60S + d_{M-1} + 66 >= 90S` at **`M = 15`** (`13666 >= 13500`, escaping the odd ring `(1042S, 1090S)`). Also `PROOF.md` L187 claims `60S >= 6000 >> 400M`, which fails at `M = 15` (`60S = 9000` vs `400M = 6000`).
- **Direct reproduction on author `verify.py` (`build_full_boxes` vs `build_abstract_graph`, `N=3, alpha=(0,0,1)`):**
  - `M=2`: `diff=0`
  - `M=4`: `diff=0`
  - `M=8`: **`diff=868`** (sample: `('C7_B0_Dir', 'T1_Elb1_top_in')`, `('C7_B0_Dir', 'T1_Elb1_x_left')`, `('C7_B0_Dir', 'T1_R0_T')`)
  - `M=10`: **`diff=1999`**
  - `M=11`: **`diff=1751`** (sample includes `('C10_B0_Dir', 'T1_Plug_in')`, `('C10_B0_Dir', 'U0_1')`)
  - `M=15`: **`diff=3758`**
- **Fix:** Change `S := max(100, 10M)` → `S := max(100, 100M)` in `PROOF.md` L176, L182, L187 and `verify.py` L143 (then `|d_c| <= 400M + 1000 <= 1400M <= 14S` for all `M >= 1`, and `60S >= 6000M = 15 · 400M`). In-memory check with `S = max(100, 100*M)` gave `diff=0` at `M=8` and `M=15` (both `alpha=(0,0,1)` and `(1,1,0)`). Add a test in `verify.py` covering `M >= 8` (e.g. `M = 8` or `11`) and/or explicit all-`M` bound assertions.

### 2. `PROOF.md` L125 Omits Edges Required by Lemma 4(3) L241 (`uv_{1,r}, uv_{2,r} ~ qR_{r-1}, qL_r` and `pu_{1,r}, pu_{2,r} ~ pR_{r-1}, pL_r`)
- `PROOF.md` L125 states `uv_{1,r}, uv_{2,r}` hit `lu_1, lu_2, qL_{r-1}, qR_r, R_{i,r-1,B/T}, R_{i,r,B/T}` and the 7 non-`F` walls of `Elb_{i,r}` — omitting `qR_{r-1}, qL_r` (and symmetrically omitting `pR_{r-1}, pL_r` from `pu_{1,r}, pu_{2,r}`).
- **Lemma 4(3) L241** explicitly asserts that any vertex hitting an `ancU` pair and `uv_{1,r}, uv_{2,r}` overlaps `qR_{r-1}, qL_r` in **both** `u_i` and `v_i`. Without `uv_{1,r}, uv_{2,r} ~ qR_{r-1}, qL_r`, `CHECK6` exhibits exact closed `v_i`-intervals satisfying all listed edges where `Elb_{i,r,K} = [1, 10]` misses both `qR_{r-1} = [99, 102]` and `qL_r = [100, 103]` in `v_i` (allowing `Elb_{i,r}` and `S_{i,r}` to escape `[x_{i,r-1}^*, x_{i,r}^*]`).
- **Good news:** `verify.py` L789 and L792 **do** include `rx_{6(r-1)+2..6r+4}`, `qL_{r-1}, qR_{r-1}, qL_r, qR_r`, `pL_{r-1}, pR_{r-1}, pL_r, pR_r` (plus `uv1 ~ lv1`, `uv2 ~ lv2`, `pu1 ~ lu1`, `pu2 ~ lu2`, `uv ~ pu`, and cross-elbow overlaps at L801–814). So the graph itself is sound — `PROOF.md` L125 just needs to match `verify.py`.
- **Also align `PROOF.md` L117, L126, L129–131** with `verify.py` L702, L713–741, L818, L848–869 (specifically `qL_r ~ pL_r`, `qR_r ~ pR_r`, `R_{i,r,T} ~ pL_r, pR_r` for odd `r`, `R_{i,r,K} ~ qL_r, qR_r`, `ru_j ~ qR_{r-1}, qL_r`, `ancU ~ Elb_{i,r,K}, ru`, `ancV ~ Elb_{i,r,F}`, and explicit `Plug_in`/`Ein`/`Plug_out` lists). Optionally add direct asserts for `uv1, uv2 ~ qR_{r-1}, qL_r` and `pu1, pu2 ~ pR_{r-1}, pL_r` in `verify.py` Suite 3 (near L1587).

---

## Non-Blocking Rigor / Accuracy Fixes (Recommended in the Same Pass)

1. **`PROOF.md` L141:** States `64M - 12` vertices "including `SpB_anc`" — `64M - 12` actually includes **both** `O_anc` (19) and `SpB_anc` (14); excluding `O_anc` is `64M - 31` (and L157's `64M - 45` excludes both).
2. **`PROOF.md` L165:** Block header lists `gr_{6i-1}`; `verify.py` L1135 holds `gr_{6i+1}` (`g_prev_r + 3`).
3. **`PROOF.md` L187:** For disjointness of a `Y`-segment of `F^{(c)}` and a `Z`-segment of `F^{(c')}`, explicitly state why their `x`-intervals cannot overlap with both spanning `60S` (same `x` ⇒ same variable block `T_i` ⇒ same active axis `u_i`, or spine where both step only `+400`; inactive wiggle is `<= 40`).
4. **`PROOF.md` L289–291, L296, L303–308 (Lemma 6 Step 2–3 rigor):**
   - State `int(D_{i,r}^{sh}) ⊂ Int(Z_{i,r}^*)` (follows from `supp(Z_{e,lo}^*) ⊆ {u_e ≤ u_{i,r}^*}` and `supp(Z_{e,hi}^*) ⊆ {u_e ≥ u_{i,r}^*}`, giving `(wn_lo, wn_hi) = (1, 0)` vs `(0, 1)` across `D_{i,r}^{sh}`).
   - Define `b_e` = first crossing of `D_{i,r}` entering prefix state `1^{r+1} 0^{8-r}`, `a_e` = **last** crossing of `D_{i,r-1}` before `b_e` entering `1^r 0^{9-r}`, `s_e` = **first** vertex strictly after `a_e` whose box intersects `D_{i,r}^{sh}` (so `a_e < s_e < b_e <= a_{e+1}` rigorously holds and `γ` stays inside `Int(Z_{i,r}^*)` on `(a_e, b_e)`).
   - At L296, note the edge-barycenters of `(R_{i,r-1,K}, Elb_{i,r,K})` and `(R_{i,r-1,F}, Elb_{i,r,F})` are picked inside the non-empty open intersection with the entrance half-space (guaranteed by the incident triangles containing `bot_in`/`top_in`).
   - At L307, pick `τ_e` as the first `Type u_e` bridge strictly after **`max(ξ_e, a_e)`** (not just after `ξ_e`, which in Case 1 could pick an earlier `τ'_e < a_e`!). Then `a_e ≤ K_{start(τ_e)} < τ_e < b_e` automatically (making `K_{start(τ_e)} < a_e` impossible even if unpinned `V_{in}` bulges past `x_{i,r}^*`), and Lemma 5(2) ensures `B(K_{start(τ_e)})` is completely disjoint from `D_{i,r}`.
   - At L308, explicitly pick `ξ_{e+1}` as the first `Type X` bridge strictly after `τ_e`, ensuring `B(K_{start(ξ_{e+1})})` is completely disjoint from `D_{e+1}^{sh}` via Lemma 5(2) (closing Step 2 Case 2 for `e + 1`).
5. **`verify.py` minor nits:** L1076 comment `(size 37)` → `(size 38)`; L583–584 dead `for a, b in k_pairs: pass`.
6. **ACS 2010 DOI (`TARGET.md` L10, `PROOF.md` L7/L337):** Reconcile `@watch-1`'s flag (`17517-6_33` vs `17517-9_32` vs `17517-8_33`) or cite ISBN `978-3-642-17517-0`, LNCS 6506, pp. 366–377 cleanly.
