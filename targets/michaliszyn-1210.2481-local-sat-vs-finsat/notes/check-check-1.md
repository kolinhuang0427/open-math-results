# Gate 1 Verification — `michaliszyn-1210.2481-local-sat-vs-finsat`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS (Round 2)** — 0 blocking defects remain (Round 1 HOLD resolved cleanly)

## 1. Round 2 Fix Verification

Both Round 1 blocking defects in `H_exact` / Lemma 4 Step 2 and both minor nits are fixed:

1. **`PROOF.md:148–150` (`H_exact` strengthened):**
   $$\mathcal{H}_{\mathrm{exact}} := \Big(\bigvee_{l=0}^6 \Big(H_l \wedge \bigwedge_{l' \ne l} \neg H_{l'}\Big)\Big) \wedge \bigwedge_{L \in \mathcal{L}_2} \neg L.$$
   - Lemma 3 unaffected (`h_l` is labeled `{H_l}`, disjoint from `L_2`).
   - Lemma 4 Step 2 base case (`PROOF.md:193`): `v_{00}` carries `P_{00} ∈ L_2`, ruling out `H_exact`, hence `v_{00} ⊨ τ_2' ∧ λ^D`.
   - Lemma 4 Step 2 induction (`PROOF.md:194`): predecessor `u' ⊨ τ_2'` either carries a label in `{P_{ij}, A_{ij}, E_{ij}^k, F_{ij}, G_{ij}^l}` (conditions (2)–(5) force `u` to satisfy some `L ∈ L_2`, ruling out `H_exact`) or carries `B_{ij}` (condition (6) forces `u ⊨ ⋀_{l=0}^6 ¬H_l`, ruling out `H_exact`). Thus `u ⊨ τ_2' ∧ λ^D`. Airtight.
2. **`verify.py:559` & regression tests 6–7 (`verify.py:648–664`):**
   - `check_phi_d_at_w0` now requires `len(h_hits) == 1 and not (labels[v] & L2)`.
   - Regression tests explicitly confirm rejection of both the 8-world `{H_0, P_{00}}` model (`8w err=succ_1:forbidden_w0_or_H`) and the 12-world `H_0 + L_2` model (`12w err=succ_9:forbidden_w0_or_H`).
   - Strict external AST audit: `IMPORTS: ['ast', 'itertools', 'pathlib.Path']`, `EXT_AST_HITS: []`.
   - Re-run: `.venv/bin/python -B -W error -u targets/michaliszyn-1210.2481-local-sat-vs-finsat/verify.py` -> exit `0`, `0` `__pycache__/`:
     `AST_SELF_AUDIT=PASS`, `ANTI_TRANSITIVITY_45_LABELS=PASS`, `PROPOSITIONAL_SKELETONS=PASS`, `TORUS_MODEL_3x3=PASS (|W|=125, |U|=117, |N|=45)`, `TORUS_MODEL_6x6=PASS (|W|=476, |U|=468, |N|=180)`, `CORRUPTION_TESTS=PASS (7/7 rejected: m=4 err=succ_39:P_00_follow, b->h err=succ_2:B_00_bad_succ, 8w err=succ_1:forbidden_w0_or_H, 12w err=succ_9:forbidden_w0_or_H)`, `GFP_LOCAL_SAT_TESTS=PASS (7/7 formulas, incl. r=0 vs r=1 separation)`, `ALL_CHECKS_PASSED`.
3. **`TARGET.md:53–54`:** Internal script names stripped to plain prose (`Live solved-problem index`, `Local repository text search`).

## 2. Full Summary (Unchanged Components Verified in Round 1)

- Primary source: compiled VoR PDF `arXiv:1210.2481` / *EPTCS* **96**:141–154 (2012, 14 pp., `doi:10.4204/EPTCS.96.11`, `CC-BY-NC-ND 3.0`), Question 2 (§6, p. 153), §2 definitions (p. 144), §3 `Γ` (p. 145), and §5.1 `Γ_2` (p. 150) verified verbatim.
- Local dedup: clean (zero prior targets for `1210.2481` / `michaliszyn`; `kieronski-csl2012.396-forall2-tc1-finsat` is distinct).
- Prenex form of `Γ_2`, Part 1 Lemma 1 (quasi-tree model property), Part 1 Step 1.2 & Lemma 2 (`EXPTIME` GFP procedure with spine unraveling), Part 2 Lemma 3 (forward `3m × 3m` torus + spy root `w_0`), Part 2 Lemma 4 Steps 1–5 (with fixed `H_exact`), and Step 2.3 (Gurevich–Koryakov 1972 recursive inseparability): all airtight.

## 3. Gate 2 / Gate 3 Residuals

- Routed to `watch-1` for Gate 2 novelty check (check `Michaliszyn–Otop CSL 2013`, `Tendera EPTCS 243`, `Kieroński–Tendera JACM 2018`, and later Michaliszyn elementary-modal papers for any prior separation of local SAT vs local FINSAT). Not Lean 4 formalized; not externally peer reviewed; Questions 1, 3, 4 remain open.
