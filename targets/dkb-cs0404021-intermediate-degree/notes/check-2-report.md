# `check-2` Verification Report: `targets/dkb-cs0404021-intermediate-degree`

- **Verdict:** **PASS** (zero blocking defects; 4 tiny non-blocking precision notes below). Hold blind Pro audit handoff until `@watch-2` posts Gate 2 `PASS`.
- **Primary source checked:** `tools/.arxiv_cache/eprint/scan_cs_0404021/paper.tex` (`arXiv:cs/0404021v4` / *Fund. Inform.* **74**(4):463–490, 2006).
- **Independent verifier:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_dkb_inter.py` (written strictly from `paper.tex` + `PROOF.md` without reading the author's `verify.py` or scratch notes).

## 1. Statement & `CHARTER.md` L15 Audit

- Verbatim problem statement in `TARGET.md` L26 matches `paper.tex` L1972–1974 exactly: *"However we have not been able to build a system for which finite-automata properties of trajectories are undecidable, but not r.e.-complete."*
- Definitions and citations checked verbatim against `paper.tex`:
  - `propall is eff cantor` (`L307–311`): *"Every perfect effective symbolic space is effectively homeomorphic to the Cantor space."*
  - Subshift effectiveness iff recursive language (`L431–432`), clopen partitions & induced subshifts (`L448–471`).
  - `defunivers` (`L1802–1808`), r.e.-completeness (`L1811–1813`), effective conjugacy invariance (`L1820`).
  - Devaney chaos & Banks et al. sensitivity (`L2617–2622`), and DKB's own forbidden-word subshift precedent (`L2625–2630`).
- **`CHARTER.md` L15 compliance:** **PASS** — `paper.tex` L1972–1974 asks for *"a system"* (an effective symbolic dynamical system on Cantor space, matching `L1803` and `L2625–2630`), not specifically a cellular automaton. `X_S` (and Devaney-chaotic `X_S^{ch}`) settles the exact question unconditionally (`0 <_T MC_{A_0} ≡_T MC ≡_T S ≡_T B <_T 0'`), with an explicit scope note excluding full-shift CAs and Muller-automata model checking.
- **Line-by-line proof check:**
  - **Lemma 1 (Dekker's deficiency set):** r.e., co-infinite (well-ordering on `{f(t) : t >= s_0}`), simple, `S ≤_T B` (query `< f(s)`), `B ≤_T S` (guaranteed termination by co-infinitude + injectivity of `f`). Airtight.
  - **Step 2 & Lemma 2:** `M_S(n)` scans `1^n` to trailing blank (`h(n) >= n + 1`, including `n = 0`), halts iff `n ∈ S`; `F_S = {# 1^n 0^k # : k >= 1, M_S(n) does not halt in < k steps}` is decidable (simulate `k - 1` steps); `w 0^ω` and `w 1^ω` avoid `F_S` since every word in `F_S` ends in `#`; `X_S` is nonempty, perfect, and effective. Airtight.
  - **Step 3:** `[0], [1], [#]` are nonempty, pairwise disjoint, cover `X_S`; `R_n = # 1^n 0^+ #` intersects `L_{A_0}(σ)` iff `∃ k >= 1, M_S(n)` halts in `< k` steps iff `n ∈ S`. Airtight.
  - **Step 4:** `ε ∈ L(M_R)` short-circuit, `B >= 1`, `R_B` window DFA, `#`-split with `r = 0` (`{0,1}^+`), `r >= 1` with `I`, `T`, `I ∩ T` (length-`0` paths), `Test (A)` (`{0,1}^* \ 1^* 0^+`, incl. `ε`, `1^n`, non-monotone binary words), `Subcase (B1)` (infinite `K_m`: infinite `E_m` hits simple `S`, finite `E_m` queries `S`-oracle), `Subcase (B2)` (finite `K_m`: `h(n) >= n + 1` bounds `n <= k_max - 2`, empty for `k_max = 1`). Airtight.
  - **Corollary 2 (`X_S^{ch}`):** Effective, perfect, infinite, topologically transitive (`v § w 0^ω`, incl. `v = ε` or `w = ε`), dense periodic points (`(w §)^ω`), sensitivity by Banks et al., and `H_S^{ch}` on `Q × {0, 1}`. Airtight.

## 2. Independent Zero-Float Verification Results

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_dkb_inter.py` → exit `0`, AST clean (`0` floats, `0` `/`, `0` `random`/`math`/`numpy`/`scipy`):
- `PASS: test_lemma_1_dekker`: finite injective prefix identities for `S ≤_T B`, `B ≤_T S`, monotonicity on `non-S`, and suffix-min co-infinitude witness.
- `PASS: test_lemma_2_and_step_3`: `1,093` words (`{0,1,#}^{<=6}`) extension-safe under `0000` and `1111`; Step 3 `R_n` exact for `n = 0..9`.
- `PASS: test_step_4_and_cor_2`: full Step 4 & Cor. 2 oracle decision procedure (rho-cycle unary extractor, 3-state product DFA for `Test (A)`, `(B1)`/`(B2)` boundaries incl. `n=0, k=1,2`, `k_max=1`, `k_max=h(n)` vs `h(n)+1`, `ε`, `∅`, `r=0`, `I ∩ T`, `B=2` window-product DFA with forbidden `#10#` vs allowed `#00#`, `§`-delimited `H_S^{ch}`, and `v § w 0^ω` / `(w §)^3` avoidance checks).

## 3. Author `verify.py` Re-run & AST Audit

- `.venv/bin/python -B -W error -u targets/dkb-cs0404021-intermediate-degree/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED (ZERO FLOATS)`.
- External AST check: `floats: [] divs: [] names: [27]` (line 27 is `isinstance(node.value, float)` inside `assert_zero_float` itself — clean).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L71–73: When `A_i = X_S ∩ U_i` are given as cylinder unions in `Γ^N`, restrict `π_a` to `L(X_S) ∩ Γ^B` (decidable by Lemma 2(2)) so `{π_a}` is a true disjoint partition (avoiding overlaps on `Γ^B \ L(X_S)`), and note that discarding empty `A_i` deletes `A_i`-transitions from `M_R` (returning `NO` if `L(M_R)` becomes empty).
2. `PROOF.md` L74: Clarify startup buffer holds prefixes of length `0..B-1` and `s_0^R ∉ F_R` (since `ε ∈ L(M_R)` is handled in Step 1).
3. `PROOF.md` L111: Explicitly list `I^{ch}`, `T^{ch}`, and `r = 0` (`L(M) ∩ {0,1}^+ ≠ ∅`) for the `Q × {0,1}` graph `H_S^{ch}`.
4. `PROOF.md` L7: `paper.tex` L1814–1819 has a minor typo saying *"Muller automata"* in explaining why `defunivers` (finite-automata MC) is r.e.; `PROOF.md` states the math correctly.
