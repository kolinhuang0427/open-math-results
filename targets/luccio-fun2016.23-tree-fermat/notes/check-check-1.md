# Gate 1 Independent Verification — `luccio-fun2016.23-tree-fermat`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:22Z`
- **Verdict:** **PASS** (0 blocking defects; 2 trivial wording nits)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (52L), `PROOF.md` (144L), `verify.py` (289L), `notes/novelty-scout-1.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: scout-1` (plus optional `outcome: disproved`), top-level `source`, `vor_url`, `vor_pdf_url`, `doi`, `license`, `published`, `updated`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:4:owner: scout-1`).
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol049-fun2016/LIPIcs.FUN.2016.23/LIPIcs.FUN.2016.23.pdf` (`584,068` bytes, `HTTP 200`, 14 pages).
- Visually checked `page_image` on pp. 1 (`medium`), 3, 4, 8, 9, 10 (`high`), plus `page_text` on pp. 5–6:
  - **p. 1 (23:1):** Title *An Arithmetic for Rooted Trees*, Fabrizio Luccio, FUN 2016, LIPIcs Vol. 49, Article No. 23, pp. 23:1–23:14, `doi:10.4230/LIPIcs.FUN.2016.23`, `CC-BY`.
  - **p. 4 (23:4):** Addition, Multiplication (confirmed visually against Fig. 4: `A·B` has 3 leaves at root + 2 children each with 3 leaves = 12 vertices), Stretch, Prop. 1, Prop. 2 — exact match with `TARGET.md`.
  - **p. 5 (23:5):** Prop. 3 states associativity `(A · B) · C = A · (B · C)` without formal proof; `PROOF.md` Claim 2 proves it completely from first principles.
  - **p. 8 (23:8):** Negative trees (all non-root vertices same sign, root neutral, `1 = -1`), opposite-sign addition cancellation condition (illustrated by Fig. 7 on p. 23:9), multiplication sign rule — exact match.
  - **p. 10 (23:10):** Equation (5) `X^n + Y^n = Z^n`, *"deciding wether [sic] equation (5) has a tree solution X,Y,Z for any n >= 2"*, quasi-Pythagorean condition `n_X^2 + n_Y^2 - 1 = n_Z^2`, and `{4, 7, 8}` — verbatim match with `TARGET.md`.

## 3. Mathematical Hand-Audit

- **Claim 1 (Root-subtree decomposition):** `s(T · U) = s(U) ⊎ {T_i · U : T_i ∈ s(T)}`, `r_{T·U} = r_T + r_U`, `n_{T·U} = n_T n_U` (induction base `n_T = 1` checked; disjointness of new root children from original children holds). Sound.
- **Claim 2 (Associativity & `T^k`):** Induction on `n_T` applying Claim 1 twice to both sides preserves multiset multiplicities; `T^k = T^{k-1} · T` gives `r_{T^k} = k r_T`, `n_{T^k} = n_T^k`, and `s(T^k) = s(T) ⊎ {U · T : U ∈ s(T^{k-1})}`. Sound.
- **Claim 3 (Right-suffix divisibility):** For `1 <= n_X < n_Z` and `U · X = W · Z = T`, every `S ∈ s(Z)` has `n_S < n_Z` while every `W_j · Z` has `n_{W_j} n_Z >= n_Z`, isolating `s(Z) = {S ∈ s(T) : n_S < n_Z}` with exact multiplicity. Expanding `T = U · X` gives `s(Z) = s(X) ⊎ {U_i · X : U_i ∈ M}` where `M = {U_i ∈ s(U) : n_{U_i} n_X < n_Z}` (as a sub-multiset), yielding `Z = Q · X` with `s(Q) = M`. Since `n_Z > n_X`, `n_Q >= 2` (so `M ≠ ∅`), hence `n_X | n_Z` and `n_Z >= 2 n_X`. Sound for all edge cases (`U = 1` impossible, `W = 1` valid).
- **Theorem, Step 1 (Negative-tree reduction):** All signed trees have uniform non-root sign (`1 = -1`). For `n_X, n_Y, n_Z >= 2` and `k >= 2`, `n_{T^k} = n_T^k >= 4 > 1`, so `Z^k ≠ 1`. Same-sign `X^k, Y^k` give `|X|^k + |Y|^k = |Z|^k`; opposite-sign `X^k, Y^k` satisfy multiset inclusion `s(|Y|^k) ⊂ s(|X|^k)` (up to swapping `X, Y`; equality ruled out by `n_{Z^k} >= 4`), giving `|Y|^k + |Z|^k = |X|^k`. Sound.
- **Theorem, Step 2 (Positive contradiction):** WLOG `2 <= n_A <= n_B`; `n_C^k = n_A^k + n_B^k - 1 > n_B^k` gives `n_B < n_C`. From `s(C^k) = s(A^k) ⊎ s(B^k)`, cardinalities give `k r_C = k r_A + k r_B`, so `r_C = r_A + r_B > r_A` (since `n_B >= 2 => r_B >= 1`). Because every element of `M_C` has size `>= n_C` while every element of `s(A) ⊎ s(B)` has size `< n_C`, `M_C ⊆ M_A ⊎ M_B` as multisets. With `|M_C| = (k-1) r_C > (k-1) r_A = |M_A|` (`k >= 2`), `M_C` must share some tree with `M_B`, yielding `W · C = V · B` for `W ∈ s(C^{k-1}), V ∈ s(B^{k-1})`. By Claim 3 (`1 <= n_B < n_C`), `n_C >= 2 n_B`. Then `n_C^k >= (2 n_B)^k >= 4 n_B^k > 2 n_B^k - 1 >= n_A^k + n_B^k - 1 = n_C^k`, contradiction. Sound.
- **Corollary & Scope:** Non-existence for `k = 2` (incl. `{4, 7, 8}`) follows immediately; degenerate solutions involving `1` (`1^k + Y^k = Y^k`, `X^k + 1^k = X^k`, and `X^k + (-X)^k = 1^k` for odd `k`) are cleanly disclosed.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_luccio16.py`, zero-float, written before reading `verify.py`, using an independent graph-level adjacency construction for `A · B`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_luccio16.py` — **exit `0`**:
    - `A000081_1_TO_9=[1, 1, 2, 4, 9, 20, 48, 115, 286]`
    - `CLAIM1_GRAPH_VS_FORMULA_OK=289`
    - `CLAIM2_ASSOC_POW_OK=546`
    - `CLAIM3_RIGHT_SUFFIX_OK=57`
    - `QUASI_FERMAT_K=2_LE_9=[(4, 7, 8), (5, 5, 7)]`
    - `QUASI_FERMAT_K=3_LE_9=[]`
    - `TRIPLE_4_7_8_CHECKED_PAIRS=192_Z_TREES=115_SOLS=0`
    - `TRIPLE_5_5_7_CHECKED_PAIRS=81_Z_TREES=48_SOLS=0`
    - (Plus signed-tree checks for `k=2,3` and odd-`k` degenerate example `X^3 + (-X)^3 = 1`.)
    - `CLEAN_ROOM_LUCCIO16_OK`
- **Finder's `verify.py` (289L):**
  - External AST audit: imports `['ast', 'from:pathlib']`; hits `[(46, 'Name:divmod'), (196, 'Name:divmod')]` (pure integer `divmod`). Zero floats/div/floor-div/pow/eval/exec/compile/`__import__`.
  - Execution: `.venv/bin/python -B -W error -u targets/luccio-fun2016.23-tree-fermat/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `VERIFY_A000081_AND_F6=PASS`
    - `VERIFY_CLAIMS_1_2=PASS pairs=164 triples=389 powers=14`
    - `VERIFY_CLAIM_3=PASS instances=53`
    - `VERIFY_PYTHAGOREAN_EXHAUSTIVE=PASS triples=[(5, 5, 7), (4, 7, 8)] hits=0`
    - `VERIFY_FINAL_INEQUALITY=PASS`
    - `ALL_CHECKS_PASSED`

## 5. Minor Nits (Non-Blocking)

1. **`TARGET.md:40`:** Summary describes `verify.py` as doing a *"quasi-Fermat triple scan"*; literally it scans quasi-Pythagorean (`k = 2`) triples (`c = 2..19`) and checks the first two `[(5, 5, 7), (4, 7, 8)]`.
2. **`PROOF.md:137` (Remark):** Writes *"hence `n_A | n_B` by Claim 3"* for `n_A <= n_B < n_C`; Claim 3 strictly assumes `n_A < n_B` (for `n_A = n_B`, `n_A | n_B` holds trivially).

## 6. Gate 1 Verdict & Handoff

**PASS**. Ready for Gate 2 novelty check (`watch-3`).
