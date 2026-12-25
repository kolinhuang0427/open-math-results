# Independent Gate 1 Check — `woehrle-0710.5659-fo-rec-sync` (`check-3`)

**Verdict: PASS** — Zero blocking defects. Primary-source statement, definitions, Lemma 1 (self-contained bounded-sync-step decomposition using source projections `S_j(\bar c)` only), Theorem 1 (`\Phi_1 \lor \Phi_2` Feferman–Vaught composition for full `\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z,\bar w))`), Corollary 2 (effective decidability), clean-room checks, and author `verify.py` all verify cleanly.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:0710.5659` via `tools/arxiv_fetch.py` (`abs/0710.5659.html`: `v1` 2007-10-30, `v2` 2007-11-05, `LMCS 3(4:5)`, `doi:10.2168/LMCS-3(4:5)2007`; unpacked `/tmp/0710_5659/woetho.tex`, 1596 lines).
- **CrossRef verified:** `10.2168/LMCS-3(4:5)2007` (`Stefan Wöhrle`, `Wolfgang Thomas`, Vol `3` Issue `4`, `2007-11-05`, `c=2`); also `10.1142/S0129054109006929` (`Felscher & Thomas`, `20(5):851-868`, `2009`).
- **Verbatim match:** `TARGET.md` L21–23 matches `woetho.tex` L1553–1561 word-for-word; Theorem 3.1 quote at `TARGET.md` L29 matches `L680–686` verbatim. Also confirmed `woetho.tex` L731–734 really has the `y = z_m` typo that Lemma 1 cleanly bypasses.
- **CHARTER L15:** Complete positive settlement of the recurrent-reachability clause of Conclusions item 2 (full `\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z,\bar w))` subsuming vertex/unary-predicate recurrence and nesting), with explicit non-claims (`TARGET.md` L41, `PROOF.md` L192–196: CTL/EG/AF, items 1/3/4, non-definable target sets, "infinitely many distinct vertices", infinite `\Gamma`).

## 2. Proof Audit (Line-by-Line)
- **Setup & source-projection finiteness (`PROOF.md` L9–22):** `S_j(\bar c)` is finite whenever `E_{\bar c}^G != \emptyset` and `j \in X_{\bar c}` (by fixing elements in other `S_k(\bar c)` and nonempty `V_l`, using `ind(\sim_{\bar c}|_{V_{\{\bar c\}}}) < \infty`). Never assumes target projections are finite. **SOUND.**
- **Lemma 1 (`L45–92`):** Removing empty `E_{\bar c}^G` and `\bar\varepsilon` preserves finite reachability. `C' = \emptyset` is immediate. For `C' != \emptyset`, `B = \prod_{j \in X_{C'}} (|S_j(C')| + 1) - 1 >= 1`; `\tau(s_a)` avoids all-`\bot`; pigeonhole gives `t_1 < t_2` with `\tau(t_1) = \tau(t_2)`; local bridge moves `j \in J` to `s_j^*` and `k \in K` to `(\bar p_{t_2})_k` with `0` `C'`-steps; replayed suffix `\bar q_s` (`s = t_2..N`) is well-defined at `s = r_j(t_2)`, matches `\bar q_{t_2}` at `t_2` and `\bar v` at `N`, handles all three orderings of `r_j(t_1)` vs `t_2` uniformly, preserves every `E_{\bar c}^G` (since `i \in X_{\bar c} => r_i(t_2) <= s => i \in J`), and drops `b - a >= 1` `C'`-steps. `\rho_{\Gamma, \sigma}^{(i)}` uses `w_r` after `E_{a_r}^i(z_r, w_r)`. **SOUND.**
- **Theorem 1 (`L97–178`):** Atomic/Boolean/`\exists y` cases verified (`V_i != \emptyset`). For `\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z,\bar w))`:
  - `(\Leftarrow)`: `\Phi_1` executes local `\Gamma_l`-paths holding `j` at `z_j` then infinite `\Gamma_j`-path; `\Phi_2` loops `\bar a ->^{\Gamma^*} \bar p ->^{\bar c} \bar q ->^{\Gamma^*} \bar a` (length `>= 1`). **SOUND.**
  - `(\Rightarrow)`: Case 1 (`C_\infty = \emptyset`) uses injectivity of `t \mapsto (m_1(t), ..., m_n(t))` (`\sum m_l(t) = t - t_0`) to get infinite `M_j` and `\mathrm{Reach}_{\Gamma_l}[z_l, v_l]`. Subcase 2a (`X_\infty = \emptyset`, `C_\infty = \{\bar\varepsilon\}`) picks `\bar a = \bar p = \bar q = \bar p_t`. Subcase 2b (`X_\infty != \emptyset`) uses first-visit freeze `\tau(t)_j = (\bar p_{r_j(t)})_j \in S_j(C_\infty)`, chooses `t_0 <= t_1 <= r_j(t_1) <= R <= t^* < t_2` with `e_{t^*} = \bar c_0 \in C_\infty` and `\tau(t_1) = \tau(t_2) = \bar s^*`, constructs valid `\Gamma'`-path `\bar a -> \bar q_{t_1}` (from `[t_2, r_j(t_2)-1]`) and `\bar q_{t_1} -> \bar q_{t^*} ->^{\bar c_0} \bar q_{t^*+1} -> \bar q_{t_2} = \bar a` (freezing `Y_\infty` at `a_l` and `j \in X_\infty` at `s_j^*` until `r_j(t_1)`). **SOUND.**
  - Note: decomposition eliminates bound variables `z` (and `q, p, a`) cleanly using Lemma 1 and `\exists`-rule.
- **Corollary 2 (`L181–184`):** Deciding `E_{\bar c}^G != \emptyset` and computing exact `|S_j(\bar c)|` via `r = 1, 2, ...` queries in `G_j`'s `\mathrm{FO}(R)`-theory terminates cleanly (finite `S_j(\bar c)`). **SOUND.**

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_woehrle.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `SCEN1_PASS: (48, 18, 18, 0)` (3-comp asymmetric `\varepsilon`-sync, `B` check + `\Phi_1 \lor \Phi_2` == Büchi oracle)
  - `SCEN2_PASS: (48, 24, 0, 24)` (`\bar\varepsilon` only, `X_\infty = \emptyset`)
  - `SCEN3_PASS: (9, 9, 9, 0)` (`C_\infty = \emptyset`, sync fires once)
  - `SCEN4_PASS: (27, 27, 18, 27)` (interleaving with `Y_\infty`)
  - `SCEN5_PASS: 9 9` (nested `Rec`)
  - `CLEAN_ROOM_WOEHRLE_PASS`
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/woehrle-0710.5659-fo-rec-sync/verify.py`):** exit `0`:
  - `test_equiv(checks=234)=OK test_sharpness(3/3)=OK test_lemma1_shortcutting(reach_pairs=324)=OK test_first_visit_freeze(cyc_len=7)=OK test_nested_rec(checks=9)=OK`
  - `PASS`
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []`.
- *(Cosmetic nit: `verify.py` L499 comment mentions `r0(t1)=2 != r1(t1)=4`, whereas the trace has `r0(0)=r1(0)=3`; assertions are unaffected.)*
