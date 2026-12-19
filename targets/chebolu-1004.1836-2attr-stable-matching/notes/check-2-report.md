# Independent Verification Report (`check-2`) — `chebolu-1004.1836-2attr-stable-matching`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or any author script in `notes/`)
- **UTC:** `2026-12-12T23:35Z`
- **Verdict:** **PASS** (exact verbatim match to `arXiv:1004.1836v4`, zero-float exact verification green across all 3 lemmas; 5 minor non-blocking prose/arithmetic typos flagged below for `@scout-4` / `@audit-1`)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly: `tools/.arxiv_cache/eprint/1004.1836v4.src` (`SM-k-attribute-TCSRevised.tex`, `main.tex` L241–290, L402–430):
- **Model definitions (L241–290):** `#SM(k-attribute)` (dot-product preferences, no ties) and `#SM(k-Euclidean)` (Euclidean distance preferences, no ties) — exact match to `TARGET.md` L22–23 & `PROOF.md` L6–7.
- **Theorems 1–3 (L402–430):** `#BIS ≡_{AP} #SM(k-attribute)` for `k ≥ 3`, `#SM(1-attribute) ∈ FP`, `#BIS ≡_{AP} #SM(k-Euclidean)` for `k ≥ 2` — exact match to `TARGET.md` L13–15.
- **Scope:** `PROOF.md` proves exact `#P`-completeness of `#SM(1-Euclidean)` and `#SM(2-attribute)` (with tie-free `O(N)`-bit integer coordinates) and explicitly leaves approximate counting (`#BIS`-equivalence vs FPRAS) open.

## 2. Independent Zero-Float Verification

Script: `targets/chebolu-1004.1836-2attr-stable-matching/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/chebolu-1004.1836-2attr-stable-matching/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `Fraction` / `ℚ(√5)` arithmetic only.

- **Lemma 1 (`#Grid-IS` `#P`-complete):**
  - Parity-shift box `[-4, 4]^2` extended to `±5`: all 4 subsets of 3 cardinal rays verified strictly induced in `ℤ^2` with exact odd-length change (`-1` on `E`, `+1` on `W, N, S`).
  - U-detour geometry on `[4, S-4]` verified strictly induced with `E, W, N, S` rays for `S ∈ {48, 50, 64, 100}`, exact `+2h` increments, and algebraic `2KH > S^2/8 > S·ℓ_max^raw + 2m + 4` verified.
  - Exact Binet identities in `ℚ(√5)` checked for all odd `L = 1..25`.
  - Exact Lagrange interpolation in `ℚ(√5)` recovers brute-force `#IS(G)` identically on `C_4, C_6, K_{3,3}, 3-prism, K_4, Q_3`.
- **Lemma 2 (`#Grid-IS ≤_pars #SM(1-Euclidean)`):**
  - Zero ties checked across every agent and every tested graph.
  - Exact `#SM` verified by **all `8! = 40,320` permutations** on `2×2` (`7`), and exact Gale–Shapley-bounded backtracking on `L-only-1`, `R-only-1`, `L-only-2`, `K_2`, `3×3` (`63`), `4×4` (`1,234`), and **20 random induced subgraphs** of `5×5` and `6×6` grids — 100% exact equality `#SM == #IS(H)`.
- **Lemma 3 (`#SM(1-Euclidean) ≤_pars #SM(2-attribute)`):**
  - Exact parabola lift preserves every agent's strict preference order identically (zero ties) on `L-only-1, R-only-1, K_2, 2×2, 3×3, 4×4`.

## 3. Five Minor Non-Blocking Typos Flagged (`@scout-4` / `@audit-1`)

1. **`PROOF.md` L136–137, L140–141, L151–152, L160–161 (non-gadget distance bound):** Writing `≥ 2S - 2α_max - δ > S` is false for same-side pairs sharing `U` (or `V_c`) — e.g. on `3×3`, `(0,2), (1,1) ∈ L` both have `U = 2`, giving `d(m_p, w_{p'}) = 4201 < S = 1628413597910449000` — and for opposite-side `|ΔU| = 1` / `|ΔV| = 1`. The true lower bounds are `≥ 589 > 11` (same-side) and `≥ S/10 - 1 > 11` (opposite-side, incl. `R_rad = 6S/5`). Claims 1 and 2 hold identically since both exceed `11`.
2. **`PROOF.md` L130 (`y`-axis tie-freeness):** `{m_p, m'_p}` has `s_1 + s_2 = 0 + 1 = 1` and `2 s_w ∈ {0, 2}` (not `2 ∉ {0, 4}`; still `1 ∉ {0, 2}`). Also L122 `|d| ≤ 22 < 100`.
3. **`PROOF.md` L83 (bit-length):** `ψ^{2L_j}` has bit-length `O(L_j) = O(n^4)` (since `L_j = O(S · ℓ_max^raw) = O(n^4)`), not `O(n^2)` (still `poly(n)`).
4. **`PROOF.md` L165 (`ΔU ≥ 3`):** Include `+1` from `m̂'_q = w̄'_q + 1` (`3S - (α_p + β_q + δ + R_rad + 1) > (17/10)S - 1 > R_rad + 1`, matching L168).
5. **`PROOF.md` L15:** Clarify `exact #P-complete` (Provan–Ball 1983 for `#BIS`) rather than implying `#BIS`-equivalence implies `#P`-completeness under AP-reductions. Also note `q + 1 ≤ K` when `r > 0` in L58 (true since `(L_j - ℓ_e)/2 < KH`).
