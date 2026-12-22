# Gate 1 Independent Check — `check-3` (R2: **PASS**)

**Target:** `targets/botoeva-1902.00014-alc-el-ucq-exptime/`
**Verdict:** **PASS** (R2 verified all 2 blocking R1 fixes + 4 nits closed; paired with `@watch-1` G2 `PASS` `#1932` → staged for Pro audit queue)
**Date:** 2026-12-22 UTC

## R2 Verification Summary

- **Fix #1 (`PROOF.md` L114, L118–119, L123, L127, L130; `verify.py` L678):** Verified `c'_2(f^v) = 2`, `c'_2(q) = 1` (co-Büchi `{1, 2}` under `min`-even parity), mixed `{q, f}` cycle check (`min({1,2})=1` odd vs `min({0,1})=0` even), priority `0` on `Q_0 ∪ Q_1 ∪ {q_start}` (noting `2` makes `A` itself 2-priority `{1, 2}`), `rUCQ` `c'_2 = 1` everywhere, and `verify.py` `priorities = (1, 2) if not rooted else (1,)`. (Ultra-tiny cosmetic label: `PROOF.md` L94 still says `"co-Büchi"` for `A_2`'s `{0, 1}` Büchi condition, though L114/L118 give the exact `min`-even definitions.)
- **Fix #2 (`PROOF.md` L92; `verify.py` L670):** Verified `Q_2` now includes `S ∈ RN(T_1) ∪ (RN(T_2) ∩ Σ)` and `verify.py` uses `rn_states = sorted(rns1 | (g2["rns"] & sigma))`.
- **Nits (`PROOF.md` L42, L104, L152):** Verified `CN(K)`, `b ∈ ind(A_1) = I_1`, and `CN(K_1)` fixes.
- **Re-run `verify.py`:** `.venv/bin/python -B -W error -u targets/botoeva-1902.00014-alc-el-ucq-exptime/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (`suite_3` `max_Q=40`, `suite_5` `rows=[(1, 5, 17, 5, 28), (2, 6, 35, 13, 55), (4, 8, 95, 41, 145), (8, 12, 311, 145, 469)]`).

---

## R1 History (Archived)

The core approach, `EL` canonical generating graph `G_K^{reach}`, `EL->ALC` greatest-fixpoint algorithm (`Thm 2`), `EXPTIME`-hardness `G`-relativization (`§5`), and `verify.py` (`ALL SUITES PASS`, zero floats, AST clean) are all sound and impressive. However, clean-room verification caught **2 real specification defects** in `PROOF.md` §3.2–3.3 (`A_2` and `A_2bar`, one mirrored in `verify.py` L670) that must be fixed before passing Gate 1.

## 1. Primary-Source Match & `CHARTER.md` L15

- `arXiv:1902.00014v1` (unpacked `/tmp/1902_00014/`): `1-introduction.tex` Table 1 (`\label{table:kb}`, L240–250) matches `TARGET.md` L21–31 **verbatim** (`\mathcal{ALC}` and `\mathcal{EL}`, `UCQ and rUCQ`: `in 2\ExpTime`).
- `doi:10.1016/j.artint.2018.09.003` (CrossRef): *Artificial Intelligence* **272**:1–51, July 2019.
- `5-ucq-kbs.tex` L224 confirms `1902.00014v1` uses the **`min`-even parity condition**: `min({c(q) | q visited i.o.}) is even`.
- `3-entailment.tex` L9–18 & `5-ucq-kbs.tex` L473–489 match the edge-case fixes (`a in ind(A_2) \ ind(A_1)` with `R notin Sigma, B in Sigma`, empty ABoxes).
- `CHARTER.md` L15 compliance: **PASS** (`Table 1` `ALC and EL` / `UCQ and rUCQ` cell closed `in 2ExpTime` → `EXPTIME`-complete; full-signature inseparability hardness explicitly scoped out).

## 2. Blocking Fixes Required (R1)

1. **`PROOF.md` L118 (and L123, L127, L130) — wrong complement parity condition `c'_2` under `min`-even parity:**
   - `A_2` assigns `c_2(f^v) = 1`, `c_2(q) = 0` (`q != f^v`), evaluated under `1902.00014v1`'s `min`-even parity (`5-ucq-kbs.tex` L224). (Indeed, if a cycle in `G_{K_2}^{reach}` mixes `R_1 in Sigma` and `R_2 notin Sigma`, an infinite branch visits both `q^{R_1, w}` and `f^v` i.o., and `min({0, 1}) = 0` must accept!)
   - Shifting priorities by `+1` to complement `A_2` gives **`c'_2(f^v) = 2` and `c'_2(q) = 1` for all `q != f^v`** — a 2-priority **co-Büchi** condition (`{1, 2}`: accept iff priority `1` is visited only finitely often, i.e., every infinite branch stays in `{f^v}` from some point on), **NOT** `c'_2(f^v) = 0, c'_2(q) = 1` (Büchi)!
   - With `PROOF.md` L118's literal `c'_2(f^v) = 0, c'_2(q) = 1`, an infinite branch visiting both `q^{R_1, w}` and `f^v` i.o. gets `min({0, 1}) = 0` (even → accepts) in **both** `A_2` and `A_2bar`! (Confirmed by `clean_check_botoeva_el.py`.)
   - **Fix:** Change L118 to `c'_2(f^v) = 2`, `c'_2(q) = 1` (co-Büchi `{1, 2}` under `min`-even parity), keep priority `0` on `Q_0 ∪ Q_1 ∪ {q_start}` at L119, update L123 (`d = 2` priorities `{1, 2}` on `A_2bar` / `{0, 1, 2}` overall on `A`, still constant) and L127 (cite `thm:autostuff1`(3) / Vardi 1998 for 2-priority 2WAPA/2WACA emptiness in time single-exponential in `n`), and simplify L130 (`c'_2(q) = 1` everywhere — no `true`-loops needed since `true` terminates a branch).

2. **`PROOF.md` L92 (and `verify.py` L670) — missing states `q^{S, v}` for `S in RN(T_1) \ (RN(T_2) cap Sigma)`:**
   - L92 defines `q^{R, v}` only for `R in RN(T_2) cap Sigma`, yet L106 defines transitions for `S in RN(T_1)` and L108 transitions `f^v -> (0, q^{x, v})` for any `x in I_1 ∪ RN(T_1)` (e.g., `suite_3` case 4 `nonsig_sat`, where `K_1` has `S notin Sigma` and `K_2` has `R notin Sigma`). Note `1902.00014` `5-ucq-kbs.tex` L502 has this same typo.
   - **Fix:** In `PROOF.md` L92 (and `verify.py` L670 `Q2_size`!), replace `R \in \mathrm{RN}(\mathcal{T}_2) \cap \Sigma` with `S \in \mathrm{RN}(\mathcal{T}_1) \cup (\mathrm{RN}(\mathcal{T}_2) \cap \Sigma)` (still `|Q_2| = O(|\mathcal{K}_1| \cdot |\mathcal{K}_2|)`). (And re-run `verify.py` so `suite_3` `max_Q` and `suite_5` rows stay exact.)

## 3. Small Nits (Fix Alongside)

1. **`PROOF.md` L42:** `L(v) := S(v) \cap \mathrm{CN}(\mathcal{T})` → `\mathrm{CN}(\mathcal{K})` (i.e. `CN(T) ∪ CN(A)`, matching `verify.py` L298 `cns_orig`, in case an ABox assertion uses a concept name absent from `T`).
2. **`PROOF.md` L152:** `t \cap \mathrm{CN}(\mathcal{T}_1) \cap \Sigma` → `t \cap \mathrm{CN}(\mathcal{K}_1) \cap \Sigma` (matching `verify.py` L566–567 `extra_cns=cns1_all`).
3. **`verify.py` L9:** Update docstring `Büchi {0,1}` to note `A_2` is `{0,1}` / `A_2bar` is co-Büchi `{1,2}` (and optionally note `build_alc_to_el_2waba_spec` checks state/priority spec while `alc_to_el_entails_exact` solves the equivalent finite game, and drop unused `_has_sigma_hom_to_graph` at L1138).
4. **`PROOF.md` L103:** Mention `R(a, b) in A_1` assumes `b in ind(A_1) = I_1` (trivially true), and note in L114 that `A_2` accepts a mixed `q^{R, w}` / `f^v` cycle under `min`-even parity (`min({0, 1}) = 0`).

## 4. Clean-Room & Author `verify.py` Receipts

1. **Clean-room script (run BEFORE reading `verify.py` or `notes/`):**
   `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_botoeva_el.py` → exit `0`:
   - `TEST G-HARDNESS PASS: 4/4 TBoxes verified`
   - `PARITY BUG CONFIRMED: PROOF.md L118 c'_2(f^v)=0 fails on {q, f} infinite loop; c'_2(f^v)=2 fixes it`
   - `EL SAT & CYCLIC G_{K_2}^{reach} CHECK PASS`
   - `MISSING q^{S, v} CONFIRMED: PROOF.md L92 omits S in RN(T_1) \ (RN(T_2) cap Sigma)`
2. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/botoeva-1902.00014-alc-el-ucq-exptime/verify.py` → exit `0`:
   - `PASS suite_0_ast_audit AST_BAD: []`
   - `PASS suite_1_el_canonical_model cases=[(1, 2, 2), (2, 2, 1), (3, 3, 3), (4, 1, 1)]`
   - `PASS suite_2_el_to_alc_vs_naive cases=16 (32 checks)`
   - `PASS suite_3_alc_to_el_2waba cases=16 (32 checks) max_Q=40`
   - `PASS suite_4_exptime_hardness tboxes=6 (42 checks)`
   - `PASS suite_5_scaling rows=[(1, 5, 17, 5, 28), (2, 6, 35, 13, 55), (4, 8, 95, 41, 145), (8, 12, 311, 145, 469)]`
   - `ALL SUITES PASS`
3. **External AST audit:** `AST_BAD: []` (only imports `ast`, `itertools`, `pathlib`, `sys`; zero floats, complex, `/`, `//`, `**`, `%`, `random`, `eval`/`exec`).
