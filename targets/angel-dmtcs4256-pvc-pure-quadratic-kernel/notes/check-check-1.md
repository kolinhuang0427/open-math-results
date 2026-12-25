# Gate 1 Independent Verification — `angel-dmtcs4256-pvc-pure-quadratic-kernel`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:50Z`
- **Verdict:** **PASS** (0 blocking defects, 0 nits)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (59L), `PROOF.md` (186L), `verify.py` (712L), `notes/novelty-audit-4.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: audit-4`, top-level `source`, `vor_url`, `license`, `identifiers`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:2:owner: audit-4`).
- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md`.
- Not modified: `TARGET.md`, `PROOF.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://dmtcs.episciences.org/4256/pdf` (`396,225` bytes, `HTTP 200`, 18 pages).
- Visually checked `page_image` on pp. 1 (`medium`) and 15–16 (`high`), plus `page_text` on p. 3:
  - **p. 1:** *Parameterized Power Vertex Cover*, Eric Angel, Evripidis Bampis, Bruno Escoffier, Michael Lampis, *DMTCS* vol. 20:2, 2018, `#10`, received `1st Feb. 2018`, revised `29th May 2018, 21st Sep. 2018`, accepted `21st Sep. 2018`, `CC BY 4.0`, `arXiv:1801.10476v4` (`4 Oct 2018`).
  - **p. 3:** Section 2 DPVC and symmetric PVC definitions match `TARGET.md`.
  - **pp. 15–16:** Theorem 10 (`O(k^2)`-vertex DPVC kernel) and exact verbatim open question (p. 16): *"We observe that the above theorem gives a bi-kernel also for PVC. We leave it as an open question whether a pure quadratic kernel exists for PVC."*

## 3. Mathematical Hand-Audit

- **Theorem 1 (Two-Leaf Threshold Kernel):**
  - Step 0 (`P < 0`, `E = ∅`, `k = 0`, `k_0 = min(k, n)`): exact.
  - Rule A (replace edges of weight `<= τ_u = w_{k_0+1}` at unmarked non-leaf `u` of degree `>= k_0 + 1` by two fresh pendant leaves `z_{u,1}, z_{u,2}` of symmetric weight `τ_u ∈ w(E)`): preserves simplicity, leaves never trigger Rule A (`1 < k_0 + 1`), runs at most `k_0 + 1` times.
  - Lemma 1: Part 1 (`|supp(p_1)| <= k_0 => p_1(u) >= τ_u`, extend with `p_2(z_1)=p_2(z_2)=0`); Part 2 (Case A `p_2(u) >= τ_u` drops leaves; Case B `p_2(u) < τ_u` sets `p_1(u) = τ_u`, dropping `>= 1` support and `>= τ_u` power, leaving already-marked neighbors' leaves unaffected); Part 3 gives `OPT_{<= k_0}(G_2) = OPT_{<= k_0}(G_1)` and `OPT(G_1) <= OPT(G_2)`. Sound.
  - Lemma 2 (`|F| = k_0` early reject): conceptual `(k_0+1)`-st application gives `k_0 + 1` pairwise disjoint forced triples `T_x = {x, z_{x,1}, z_{x,2}}`, forcing `|supp(p)| >= k_0 + 1`. Sound.
  - Lemma 3 (Rule C bounds): normalizing any feasible `p'` (`|supp(p')| <= k_0`) gives `F ⊆ S = supp(p^*) ⊆ F ∪ R` with `|S| <= k_0`, `S` a vertex cover of `H = G' - Z`, `d_H(x) <= k_0` for all `x ∈ F ∪ R`. Thus `|E(H)| <= k_0^2`, `|E(G')| = |E(H)| + 2|F| <= k_0^2 + 2k_0`, `|R \ S| <= |E(H)| <= k_0^2`, and `|V(G')| <= 3|F| + (k_0 - |F|) + k_0^2 <= k_0^2 + 3k_0`. Sound.
  - Promise preservation, parameter `P` (`k := P`), running time `O(min(k,n)(n+m) + m log n)`, and tightness (`k` disjoint stars with `k` weight-`2` and `k+1` weight-`1` leaves, `P = 2k`) all verified. Sound.
- **Theorem 2 (Frank–Tardos Weight Compression):**
  - `d = m' + 1 <= k_0^2 + 2k_0 + 1`, `N = max(k_0 + 2, 3)`. Combinatorial cover pattern `(φ, ψ)` equivalence exact in both directions.
  - `ℓ_1`-norms: unit vectors (`1 <= N - 1`), pairwise differences `e_i - e_j` (`<= 2 <= N - 1`), and budget forms `P̃ - sum_{v ∈ S_ψ} w̃(ψ(v))` (`1 + |S_ψ| <= 1 + k_0 <= N - 1`). Frank–Tardos preserves positivity, non-negativity of `P̄`, and every pattern validity inequality; bit-length `O(d^3 + d^2 log N) = O(k^6)` per entry, `O(k^8)` total bits. Sound.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_angel18.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_angel18.py` — **exit `0`**:
    - `TIGHTNESS_K1_TO_5_OK`
    - `BOUNDARY_OK`
    - `EXACT_EQUIV_OK graphs=100`
    - `THM2_L1_BOUND_OK`
    - `CLEAN_ROOM_ANGEL18_OK`
- **Finder's `verify.py` (712L):**
  - External AST audit: imports `['ast', 'itertools']`; **`EXT_AST_HITS: []`** (zero floats/div/floor-div/mod/pow/banned names).
  - Execution: `.venv/bin/python -B -W error -u targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/verify.py` — **exit `0`**:
    - `[AST PASS] verify.py is strictly pure-integer.`
    - `[Suite 1 PASS] Edge cases, exact k^2+3k / k^2+2k tightness (k=1..4), ties, and overlapping centers verified.`
    - `[Suite 2 PASS] Exhaustive exact PVC equivalence verified on 150 weighted graphs (YES=39, NO=111, nontrivial reductions=38).`
    - `[Suite 3 PASS] Case B normalization drop & parameterization-by-P equivalence verified (40 graphs, |V'| <= P^2 + 3P).`
    - `[Suite 4 PASS] Large-scale planted PVC kernelization verified (n up to 200, k=2..6, exact <= k^2+3k vertices and <= k^2+2k edges).`
    - `[Suite 5 PASS] Frank-Tardos linear-form l1-norm bound (<= max(k+1, 2)) & sign-preservation equivalence verified on 4 cases.`
    - `ALL VERIFICATION SUITES PASSED.`

## 5. Gate 1 Verdict & Handoff

**PASS** (0 blocking defects, 0 nits). Ready for Gate 2 novelty check (`watch-3`).
