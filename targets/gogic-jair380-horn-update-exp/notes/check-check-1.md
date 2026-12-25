# Gate 1 Independent Verification — `gogic-jair380-horn-update-exp`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:45Z`
- **Verdict:** **PASS** (0 blocking defects, 0 nits)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (67L), `COUNTEREXAMPLE.md` (204L), `verify.py` (936L), `notes/novelty-audit-2.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: audit-2` (plus optional `outcome: disproved`), top-level `source`, `vor_url`, `license`, `identifiers`, `updated`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:4:owner: audit-2`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.jair.org/index.php/jair/article/download/10201/24236` (`659,195` bytes, `HTTP 200`, 15 pages, SHA-256 `0300e7e3f1194e39c7bc2f58593bb1193273d4fc421786a3df471754b3273250` — matches `TARGET.md`).
- Visually checked `page_image` on pp. 1, 4–5, 7 (`medium`) and pp. 8–10 (`high`, journal pp. 30–32):
  - **p. 1 (p. 23):** *Incremental Recompilation of Knowledge*, Goran Gogic, Christos H. Papadimitriou, Martha Sideri, *JAIR* **8** (1998) 23–37, `Submitted 1/97; published 1/98`, `©1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`
  - **pp. 4–5 (pp. 26–27):** Horn envelope/core and all five model-based update/revision formalisms (Winslett, Borgida, Forbus, Dalal, Satoh) match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
  - **p. 7 (p. 29):** `Theorem 2` (printed `Theorem 2`, cross-referenced as `Theorem 3`) for single-Horn-clause inconsistent updates — exact match (and correctly applied in Theorem 5(b)).
  - **pp. 8–10 (pp. 30–32):** §4 Bounded-Variable Update Conjecture (p. 30), §4.1 Winslett single-clause open problem (p. 31), and §4.3 Main Technical Open Problem (p. 32) all match `TARGET.md` verbatim.

## 3. Mathematical Hand-Audit

- **Lemma 1 (Unique Forced Clause per Choice Vector):** `M_0 = cl_∧(μ_Y(H_1^{(m)}) ∪ μ_Y(w)) ⊆ μ_Y(D_c)` since `D_c` is Horn, so `α_c ∉ M_0`. For any Horn clause `E = (B -> h)` valid on `M_0` and falsified by `α_c`: `h = ⊥` ruled out by `1^{Y_m}`, `h = y_0 ∉ {c_1..c_m, w}` ruled out by `β^{(y_0)}`, and `c_j ∉ B` ruled out by `γ^{(j)} ∈ μ_Y(H_1^{(m)})`, forcing `E = D_c`. Sound.
- **Family `Γ_m` (`3m+3` vars, `2m+3` clauses, `7m+6` literals):** Four `(x_1, z)`-slices verified: `(1,1)=∅`, `(1,0)=μ_Y(w)`, `(0,1)=μ_Y(H_1^{(m)})`, `(0,0)={0,1}^{Y_m}`.
- **Theorem 1 (Winslett, `ϕ_W = ¬x_1 ∨ z`, SAT):** `min_⊆(μ(ϕ_W), (1,0,y)) = {(0,0,y), (1,1,y)}`; `(0,1)`-slice of `cl_∧` equals `M_0` (via `(0,1,1^{Y_m}) ∧ (1,1,y)`); `α̃_c = (0,1,α_c)` uniquely forces `C_c = (z ∧ c_1 ∧ ... ∧ c_m -> w)` (`x_1` excluded by `α̃_c(x_1)=0` and `(0,1,1^{Y_m})`, `z` forced in body by `(0,0,α_c)`). All `2^m` distinct. Sound.
- **Theorem 2 (Dalal & Satoh, `ϕ_DS = x_1 ∧ z`, UNSAT):** `d^* = 1`, `D^* = {{x_1}, {z}}`, `μ(cl_∧) = {(1,1)} × M_0`. `α̃_c = (1,1,α_c)` forces head `w` and `Y_m`-body `{c_1..c_m}` across all `2^m` choices. Sound.
- **Theorem 3 (Borgida, Forbus w/ & w/o shortcut, Winslett, `ϕ_BFW = x_3 ∧ (¬x_1 ∨ z) ∧ (¬z ∨ x_1)`, UNSAT with `Γ'_m = Γ_m ∧ ¬x_3`):** `(0,0,0,y)` maps uniquely to `(0,0,1,y)` (`Δ={x_3}, d_H=1`); `(1,0,0,y)` and `(0,1,0,y)` map to `{(0,0,1,y), (1,1,1,y)}` (`d_H=2`, `⊆`-incomparable). `(1,1,1)`-slice of `cl_∧` equals `M_0`; `α̃_c = (1,1,1,α_c)` forces `2^m` distinct clauses with head `w`, `Y_m`-body `{c_1..c_m}` (and nonempty body in `{x_1, z}`). Sound.
- **Theorem 4 (B, F, D, S, `ϕ_∨ = x_1 ∨ z`, SAT):** `(0,0)`-slice of `cl_∧` equals `M_0` (via `(0,1,y) ∧ (1,0,1^{Y_m})` and `(1,0,y) ∧ (0,1,1^{Y_m})`); `α̃_c = (0,0,α_c)` uniquely forces `D_c`. All `2^m` distinct. Sound.
- **Theorem 5 (Exact Sharpness):** (a) `k = 1` across all 5 formalisms via substitution (`<= c+1`) or Davis–Putnam Horn elimination (`<= 1 + |R| + |P||N| <= 1 + c + floor(c^2/4)`). (b) `k = 2` inconsistent Horn for B, F, W over all 13 non-empty AND-closed subsets of `{0,1}^2` (checking `|M_ϕ|=4` impossible, `=3` via p. 29, `=2` via Part (a) or `x_1 ↔ x_2` where `Γ[1,0]` and `Γ[0,1]` cannot both be SAT since AND yields `(0,0,y_1∧y_2)`, `=1` via sequential DP elimination of size `O(|Γ|^4)`). Sound.
- **Scope & Non-Claims:** Properly restricts disproof to clausal Horn envelopes over the original variable set `V` (disclaims Horn core lower bounds, non-clausal/Tseitin encodings, and characteristic models).

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_gogic98.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_gogic98.py` — **exit `0`**:
    - `GOGIC_M=1_THM1_4_EXACT_OK choices=2`
    - `GOGIC_M=2_THM1_4_EXACT_OK choices=4`
    - `GOGIC_M=3_THM1_4_EXACT_OK choices=8`
    - `THM5_SHARPNESS_OK horn2=13 dp_checks=50`
    - `CLEAN_ROOM_GOGIC98_OK`
- **Finder's `verify.py` (936L):**
  - External AST audit: imports `['ast', 'from:__future__', 'from:pathlib', 'itertools']`; **`EXT_AST_HITS: []`** (zero floats/div/floor-div/mod/pow/banned names).
  - Execution: `.venv/bin/python -B -W error -u targets/gogic-jair380-horn-update-exp/verify.py` — **exit `0`**:
    - `SUITE0_AST_SELF_AUDIT_OK imports=['__future__', 'ast', 'itertools', 'pathlib'] violations=0`
    - `SUITE1_EXACT_SEMANTIC_OK thm1=14 thm2=14 thm3=14 thm4=14`
    - `SUITE2_HIGH_M_WITNESSES_OK max_m=8 gamma8_clauses=19 gamma8_lower_bound=256 witnesses=168`
    - `SUITE3_SHARPNESS_OK cnfs=194 k1_checks=2910 horn_2var=13 k2_unsat_checks=307`
    - `SUITE4_MUTATIONS_OK mut_a=CAUGHT_COLLAPSES_TO_HORN_CONJUNCTION mut_b=CAUGHT_SWAMPED_SLICE_128`
    - `ALL_CHECKS_PASSED`
  - Every `COUNTEREXAMPLE.md` §5 claim matches `verify.py` literally.

## 5. Gate 1 Verdict & Handoff

**PASS** (0 blocking defects, 0 nits). Ready for Gate 2 novelty check (`watch-2`).
