# Gate 1 Independent Verification — `axenovich-ejc736-arrow-lambda-orders`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:42Z`
- **Verdict:** **PASS** (0 blocking defects, 0 nits)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (59L), `PROOF.md` (301L), `verify.py` (672L), `notes/novelty-audit-3.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: audit-3` (plus optional `outcome: proved`), top-level `source`, `doi`, `vor_url`, `license`, `identifiers`, `updated`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:5:owner: audit-3`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Verified against cached VoR PDF `v15i1r12.pdf` (`207K`, 23 pages), checking `page_image` on pp. 1 (`medium`) and 22 (`high`), plus `page_text` on pp. 2–4:
  - **p. 1:** *Avoiding rainbow induced subgraphs in vertex-colorings*, Maria Axenovich and Ryan Martin, *E-JC* **15** (2008), `#R12`, pp. 1–23, `Submitted: Jun 25, 2007; Accepted: Jan 4, 2008; Published: Jan 14, 2008`.
  - **pp. 2–4:** Definition 1 (`G -> H`), `Λ = P_3 + K_1`, complementation invariance, `G(m)` definition (`v(i,j)v(i+1,k)` for `j≠k`, `v(i,j)v(i+3,j)` mod 7), `Arrow(H)` — exact match.
  - **p. 22:** Section 6 *Open question: H ≈ Λ, H ≈ Λ̄* quoted verbatim in `TARGET.md`.

## 3. Mathematical Hand-Audit

- **Small orders (`n <= 6`):** `n <= 3` impossible; `n = 4` (`Λ`); `n = 5` (`C_4 + K_1`).
  - **Theorem 1 (`n = 6`):** Case 1 (triangle -> 3+1 coloring). Case 2 (triangle-free non-bipartite -> induced `C_5` + `x`, `N(x) ∈ {∅, {v_1}, {v_0,v_2}}`, unified coloring `(1,2,3,4,4; x->2)` yields only `P_4` and `K_2+2K_1`). Case 3 (bipartite): 3a complete bipartite has no induced `Λ`; 3b non-edge `xy` with nonempty `C_1, C_2` partitions `V` into 4 nonempty classes yielding only `P_4, 2K_2, K_2+2K_1, E_4`; 3c forces every non-edge to have an isolated endpoint, reducing to `K_{a,b} + t K_1` (`a+b+t=6, t>=1`), all cases (`a=0/b<=1`, `b>=3`, `(1,2,3)`, `(2,2,2)`) explicitly colored. Sound.
- **Theorem 2 (Twin-Doubling):** Auxiliary bipartite graph `B` on `(L={1,2,3,4}, V(G))`. Case 1 (matching saturates `L`): transversal `≅ G` applies `(H0)`. Case 2 (Hall deficit `|N_B(A)| < |A|`): `|A|=1, 4` impossible (surjectivity and `n_0 >= 4`); `|A|=2` lifts connected `B_G(v_0)` (by `(H1)`) to connected `B̂(v_0)` carrying both colors `3, 4`, giving a bichromatic edge `ûŵ` and rainbow `Λ = {x_1, û, x_2, ŵ}`; `|A|=3` has `|N_B(A)| = 2` (since `|I_v| <= 2`), using `(H2)` if `v_1 ~ v_2` and `(H3)` if `v_1 ≁ v_2`. Sound.
- **Proposition 3 (`G(m)` triangle-free & `G(m) -> Λ`):**
  - Triangle-freeness: only `(±1, ±3, ±3)` from `{±1, ±3}` sums to `0 (mod 7)`, forcing `j_1=j_2=j_3` and `j_1 ≠ j_3`, contradiction.
  - Claim 1 (`G(1) ≅ C_7`): Steps 1a–1b airtight.
  - Claim 2 (`G(2)`): circulant bijection `C_{14}({±1, ±4})`, induced `C_7`'s and `C_4 + K_1`'s, Case 2A (`2A.1`, `2A.2`), Case 2B (transitional-run length `2` or `3` proof verified for `|T|=0,1,2,3` and `d=1,2,3`), Subcases `2B.1` and `2B.2` all airtight.
  - Claim 3 (`G(3)`): `G(3) - L_j ≅ G(2)` forces `c(L_j) ⊆ {j, 4}`; Subcases 3.1, 3.2, and 3.3 (all 4 `D_7`-orbits of `3`-subsets of `Z_7`: `7 + 14 + 7 + 7 = 35`) all airtight.
  - Induction (`m >= 4`): `G(m) - L_j ≅ G(m-1)`; `m >= 5` pigeonhole contradiction; `m = 4` monochromatic-layer witness `{v(0,1), v(1,2), v(0,3), v(3,4)}`. Sound.
- **Lemma 4 (`G(m)` satisfies (H1)–(H3)):** `2m`-regularity & triangle-freeness give `|N[u] ∪ N[v]| = 4m < 7m` (H2); `N(v(3,1)) ∩ N(v(4,1)) = {v(0,1)}` gives (H3) and ensures every `w ∈ M` meets `N` in `B`; `m=1` bridges `v(3,1)-v(2,1)-v(4,1)`; `m>=2` bridges `v(1,1)` and `v(6,1)` through `v(1,2)`. Sound.
- **Main Theorem:** `n = 7m + r` (`m>=1, 0<=r<=6<7m`) + Theorem 2 + complementation invariance. Sound.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_axenovich08.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_axenovich08.py` — **exit `0`**:
    - `EXHAUSTIVE_N4_N5_OK lam4=12 lam5=15`
    - `N6_ALL_32768_CONSTRUCTIVE_OK cases=[26979, 612, 5177]`
    - `G2_ALL_WITNESSES_OK`
    - `G3_G4_ALL_WITNESSES_OK`
    - `H1_H2_H3_G1_TO_G8_OK`
    - `BLOWUP_N8_TO_N10_AND_COMP_OK`
    - `CLEAN_ROOM_AXENOVICH08_OK`
- **Finder's `verify.py` (672L):**
  - External AST audit: imports `['ast', 'from:pathlib', 'itertools']`; `EXT_AST_HITS` = 14 integer `Mod` operators only. Zero floats/div/floor-div/pow/banned names.
  - Execution: `.venv/bin/python -B -W error -u targets/axenovich-ejc736-arrow-lambda-orders/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `SUITE1_OK n4_labeled=64 arrow4=12 n5_labeled=1024 arrow5=15 n6_labeled=32768 arrow6=0 (tri=26979,nonbip_tf=612,bip=5177)`
    - `SUITE2_OK c7_partitions=350 g2_c7s=14 g2_c4k1s=14 g2_witnesses=20 g3_witnesses=10 g4_witness=1`
    - `SUITE3_OK gm_hypotheses=1..10 max_gm_n=70 exact_backtrack_orders=7..15 comp_checks=4 decomp_range=7..200(194)`
    - `ALL_CHECKS_PASSED`
  - Every `PROOF.md` §6 summary claim matches `verify.py` literally.

## 5. Gate 1 Verdict & Handoff

**PASS** (0 blocking defects, 0 nits). Ready for Gate 2 novelty check (`watch-1`).
