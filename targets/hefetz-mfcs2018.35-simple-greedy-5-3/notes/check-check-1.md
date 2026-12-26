# Gate 1 Independent Verification — `hefetz-mfcs2018.35-simple-greedy-5-3`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:40Z`
- **Verdict:** **PASS** (0 blocking defects; 1 trivial docstring nit in `verify.py`)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (50L), `PROOF.md` (162L), `verify.py` (451L), `notes/novelty-scout-3.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: scout-3`, top-level `source`, `vor_url`, `license`, `identifiers`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:3:owner: scout-3`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.35/LIPIcs.MFCS.2018.35.pdf` (`738,686` bytes, `HTTP 200`, 16 pages).
- Verified `page_image` on pp. 1 (`medium`) and 14 (`high`), plus `page_text` on pp. 6–11:
  - **p. 1 (35:1):** *Spanning-Tree Games*, Dan Hefetz, Orna Kupferman, Amir Lellouche, and Gal Vardi, MFCS 2018, LIPIcs Vol. 117, Article No. 35, pp. 35:1–35:16, `doi:10.4230/LIPIcs.MFCS.2018.35`, `CC-BY`.
  - **pp. 6–11 (35:6–35:11):** Lemma 2 (p. 35:6), worst-case greedy Remark (p. 35:7), Theorem 4 (p. 35:8, `W_odd >= (1/2) w(MST(G))`), universal approximation Remark & normalization (p. 35:9), Theorem 7 (p. 35:10, confirmed the original proof's `t'_k = n` indexing flaw when `n-1` is odd), Theorem 8 (p. 35:11, `G_n` for odd `n >= 1`).
  - **p. 14 (35:14):** Section 7 verbatim match with `TARGET.md`.

## 3. Mathematical Hand-Audit

- **Theorem 1 (Upper bound `5/3` and `3/2 + d_1/w(MST(G))`):**
  - **Step 1:** Non-increasing weights along `E_odd`, `d_1 = max_{e in E} w(e) > 0` (simplicity implies no loops), `k'`, `d_{k'+1} = 0`, `s_i`, `t'_i = 2 s_i`, rank bound `|E' ∩ E_{t'_i}| <= 2 s_i`, and weight threshold `{w(e) > d_{i+1}} ⊆ E_{t'_i}` (checked both `i < k`, including `i = k' < k`, and `i = k` with `s_k = r`). Sound.
  - **Step 2:** Counter-strategy `pi'_min` picks smallest-index legal edge of `E_even` (else arbitrary legal edge) — completely independent of `t'_i`, avoiding the MFCS Thm. 7 indexing flaw. Sound.
  - **Step 3 (Claim `|B_i| <= U_i`):**
    - Case 1 (`s_i <= r`): Subcase 1a (`s_1 = 1`, `n >= 3` since `r >= 1`) uses simplicity (no loops/parallel edges) to ensure `{e'_1, e_2}` is acyclic when `e'_1 != e_2`, forcing `e_2 ∈ E'` and `|B_1| <= 2 - 1 = 1 = U_1`. Subcase 1b (`s_i >= 2`) uses matroid exchange on `A_i` for the first `q_i = floor(s_i/2)` moves of `min`, giving `|B_i| <= 2 s_i - floor(s_i/2) = ceil(3 s_i/2) = U_i`. Sound.
    - Case 2 (`s_i > r`): forces `p = r + 1` (`n-1` odd), `i = k = k'`, `s_k = p = r + 1`. Subcase 2a (`n=2`), Subcase 2b (`n=4`, same simplicity argument), Subcase 2c (`s_k >= 3`, `q = floor((s_k-1)/2)` moves inside `E_even`, giving `2 s_k - 1 - floor((s_k-1)/2) <= ceil(3 s_k/2)` checked for both parities). Sound.
  - **Step 4 (Abel summation & rounding):** `w(E' \ E_even) <= sum_{i=1}^{k'} (d_i - d_{i+1}) U_i = (3/2) W_odd + Delta`, with `delta_1 = -1/2` if `s_1 = 1`, `0` if `s_i` even, `+1/2` if `s_i >= 3` odd. Bound 1: if `s_{k'} <= 2`, `Delta <= 0`; else let `j` be least with `s_j >= 3`, then `Delta <= (1/2) d_j` and `W_odd >= d_j s_j >= 3 d_j`, so `Delta <= (1/6) W_odd`. Bound 2: `Delta <= (1/2) d_1 <= (d_1 / w(MST(G))) W_odd` by Theorem 4's proof. Combining with `w(E' ∩ E_even) <= w(E_even)` and `alpha >= 3/2 > 1` yields `val_max(pi*_max) <= alpha val_max(g_max)`. Sound.
- **Proposition 2 (`G_3` tightness):** Simple 7-vertex, 9-edge graph (`E_1` three bridges + `K_4` partitioned into `T_1, T_0`), `w(MST)=6`, `val_max(pi*_max)=5`, `val_max(g_max)=3`, exact ratio `5/3`. Sound.
- **Corollary 3 (Distinct strictly positive weights):** For `t >= 6`, `M=t^2, eps=t`, `M-5eps = t(t-5) >= 6 > 3`; unique greedy gets `3M-3eps+6`, optimal gets `>= 5M-12eps+1`, ratio `-> 5/3`. Sound.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_hefetz18.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_hefetz18.py` — **exit `0`**:
    - `G3_EXACT: opt=5 grd=3 mst=6 ratio=5/3`
    - `COR3_t=6: opt=117 (lb=109) grd=96`
    - `COR3_t=7: opt=171 (lb=162) grd=132`
    - `COR3_t=8: opt=235 (lb=225) grd=174`
    - `COR3_t=10: opt=393 (lb=381) grd=276`
    - `MULTI_RATIO_2_OK: opt=2 grd=1`
    - `CHECKED_GRAPHS=1200` (all `K_3`/`K_4` `{0,1}`, `K_4` `{0,1,2}`, sparse `n=4` `{0,1,2}`, `n=2`, and 25 deterministic `n=5` graphs)
    - `CLEAN_ROOM_HEFETZ18_OK`
- **Finder's `verify.py` (451L):**
  - External AST audit: imports `['ast', 'itertools', 'sys']`; sole hit `[(365, 'Mod')]` (integer `% mod` in LCG). Zero floats/div/floor-div/pow/banned names.
  - Execution: `.venv/bin/python -B -W error -u targets/hefetz-mfcs2018.35-simple-greedy-5-3/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `G3_EXACT_OK MST=6 opt=5 grd=3 distinct_t=(6,10,100)_OK`
    - `EXHAUSTIVE_N2_N3_N4_OK instances=1142`
    - `LCG_SAMPLED_N5_N6_N7_OK instances=943`
    - `ABEL_BOUND_OK checks=2815`
    - `ALL_CHECKS_PASSED`

## 5. Minor Nit (Non-Blocking)

1. `verify.py:11-12` docstring states *"all non-isomorphic connected simple graphs on n=2, 3, 4 with weight assignments in {0, 1, 2}"*; literally `verify_exhaustive_small()` tests `n=4` on `{0, 1}` for all 6 graphs and `{0, 1, 2}` on `diamond` and `K_4` (accurate in `TARGET.md:47`).

## 6. Gate 1 Verdict & Handoff

**PASS**. Ready for Gate 2 novelty check (`watch-4`).
