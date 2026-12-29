# Gate 1 Independent Verification — `nguyen-ccc2017.6-ip-alt-d3-2`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking editorial notes)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/nguyen-ccc2017.6-ip-alt-d3-2/` contains `TARGET.md` (45 lines), `PROOF.md` (140 lines), and `verify.py` (380 lines). No `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Only unrelated `nguyen-2011-constant-target-gi` in `targets/`; no prior entry for `ccc.2017.6` or `1702.08662` in `INDEX.md` or `RESULTS.md`.
- **OA PDFs downloaded & verified (`scratch/nguyen17/`):**
  - `LIPIcs.CCC.2017.6.pdf` (18 pp., 596,509 B, CC-BY, `doi:10.4230/LIPIcs.CCC.2017.6`).
  - `arXiv:1702.08662v4` (17 pp., 258,688 B).
- **Verbatim open problem checked:**
  - `LIPIcs.CCC.2017.6` §7.8, p. 6:16 (identical sentence in `arXiv:1702.08662v4` §8.8, p. 16, where it refers to Theorem 4.1 instead of Theorem 9):
    > *"Note that Theorem 9 was proved for dimensions $d_1 = 1, d_2 = 2$ and $d_3 = 3$. One can ask if the problem still remains NP-complete when some of these dimensions are lowered. In particular, it would be interesting to see if the following problem is still NP-complete: $\exists x \in P \cap \mathbb{Z}\ \forall y \in Q \cap \mathbb{Z}^2\ \exists z \in \mathbb{Z}^2 : (x, y, z) \in U$, where $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$ and $U \subset \mathbb{R}^5$ are convex polytopes."*
  - Theorem 1 (Kannan 1990/1992, `LIPIcs` p. 6:1) and Theorem 10 (`GSA`, Lagarias 1985, `LIPIcs` p. 6:7) match `PROOF.md` accurately.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Part 1 (`NP` membership):** Valid. Bounded rational H-representation of `P ⊂ R` yields polynomial-bit endpoints `p_min ≤ p_max` (checking `a_i = 0` rows for infeasibility). Guessing `x ∈ P ∩ Z` and substituting into `U` yields a rational H-representation of `U_x ⊂ R^4`; clearing positive row denominators gives an integer system of polynomial bit-size decided in deterministic polynomial time by Kannan's theorem (Theorem 1) for fixed `(d_2, d_3) = (2, 2)`. (Kannan's theorem even covers unbounded polyhedra `U_x`.)
- **Part 2 (`NP`-hardness via `GSA`):**
  - Degenerate cases (`ε < 0`, `N < 1`, `ε ≥ 1/2`, `N = 1`) handled cleanly in `poly` time with explicit bounded full-dimensional `YES` (`[0,1]^5`) and `NO` (`[2,3] × [0,1]^4`) instances.
  - Reduction mod 1 (`α'_k = α_k - ⌊α_k⌋ ∈ [0, 1)`) preserves `{{x α_k}}` for all `x ∈ Z`; padding with zeros to `d ≥ 4` preserves `GSA`.
  - **Algebra of `(U1)–(U6^±)` verified sign-by-sign:**
    - `Q`: `1 ≤ y_1 ≤ d`, `y_2 ≤ (d+1) y_1 - d`, `(2k+1) y_1 - y_2 ≤ k(k+1)` (`1 ≤ k ≤ d-1`), `d + 2` integer inequalities.
    - `U`: `2 + (d+2) + 2 + 2 + d + d + d = 4d + 8` integer inequalities.
    - `(U5)` `2k y_1 - y_2 - z' ≤ k^2 - 1` is identically `L_k(y_1, y_2) = y_2 - 2k y_1 + k^2 ≥ 1 - z'`.
    - `(U6^±)` divided by `q_k s ≥ 1` is identically `|α'_k x - w| ≤ ε + M(1 - z') + M L_k(y_1, y_2)` (`M = N + 1`).
  - **Polynomial size & boundedness:** All integers bounded by `O(d^2 q_max s N)` (bit-length polynomial in input size); `Q ⊆ [1, d] × [1, d^2]` (since `k = 1` gives `y_2 ≥ 3 y_1 - 2 ≥ 1` and upper chord gives `y_2 ≤ d^2`) and `U ⊆ [1, N] × [1, d] × [1, d^2] × [0, N] × [0, 1]`.
  - **Full-dimensionality witness `p_0 = (3/2, 2, 51/10, 1/2, 1/20)` (`N ≥ 2, d ≥ 4`):** Checked all inequalities strictly: `1 < 3/2 < 2 ≤ N`, `0 < 1/2 < 2 ≤ N`, `0 < 1/20 < 1`, `1 < 2 < 4 ≤ d`, `5.1 < d + 2` (`≥ 6`), chord slack `(k-1)(k-2) + 1.1 ≥ 1.1 > 0`, `L_k(2, 5.1) = (k-2)^2 + 1.1 ≥ 1.1 > 0.95 = 1 - z'`, and `ε + M(1 - z') + M L_k ≥ 2.05 M > N ≥ |α'_k x - w|`.
  - **Key Lattice-Point Lemma:**
    1. For `j ∈ {1,…,d}`: `(d+1)j - d - j^2 = (j-1)(d-j) ≥ 0`, and `j^2 - (2k+1)j + k(k+1) = (j-k)(j-k-1) ≥ 0` for all `k ∈ {1,…,d-1}`. Thus `S ⊆ Q ∩ Z^2`.
    2. For `y ∈ Q ∩ Z^2`: chord `k = y_1` (if `y_1 ≤ d-1`) or `k = d-1` (if `y_1 = d`, valid since `d ≥ 4`) gives `y_2 ≥ y_1^2`. Then `L_k(y) = (y_2 - y_1^2) + (y_1 - k)^2 ∈ Z_{≥ 0}`, vanishing iff `y = (k, k^2)`, hence `≥ 1` for all other `y ∈ Q ∩ Z^2`.
  - **Equivalence `(⟹)`:** If `x ∈ [1, N] ∩ Z` and `|α'_k x - w_k| ≤ ε` with `w_k ∈ Z`, then `-1/2 < w_k < N + 1/2` forces `0 ≤ w_k ≤ N`. On `y = (j, j^2) ∈ S`, take `z = (w_j, 1)` (`L_j = 0`, `L_k ≥ 1` for `k ≠ j`, `|α'_k x - w_j| ≤ N < M`). On `y ∈ (Q ∩ Z^2) \ S`, take `z = (0, 0)` (`L_k ≥ 1` for all `k`, RHS `≥ 2M > N ≥ |α'_k x|`).
  - **Equivalence `(⟸)`:** For any `k ∈ {1,…,d}`, `(k, k^2) ∈ Q ∩ Z^2` yields `z = (w, z') ∈ Z^2` with `(x, k, k^2, w, z') ∈ U`. `(U4)` gives `z' ∈ {0, 1}`, `(U5)` at index `k` gives `1 - z' ≤ L_k(k, k^2) = 0 ⇒ z' = 1`, and `(U6^±)` at index `k` collapses to `|α'_k x - w| ≤ ε`, so `{{x α'_k}} ≤ ε`.
  - Even handles the stronger variant `∃ z ∈ R ∩ Z^2` automatically via `[0, N] × [0, 1]`.

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_nguyen17.py`):**
  - Written before reading `verify.py` (uses `fractions.Fraction`, `math`, `random`).
  - Checked 12 explicit edge cases (incl. `eps=0`, `eps=49/100`, negative/large `α_k`, `d < 4` padding, `w = N` boundary, `d = 5`) + 25 random instances (`d ∈ [1, 6], N ∈ [2, 8]`), verifying exact witness-set equality `g_wit == ip_wit`, strict interior point `p_0`, exact bounding box of `Q`, and the Key Lattice-Point Lemma on every point of `Q ∩ Z^2`.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_nguyen17.py`, **exit `0`**):
    ```
    CLEAN_ROOM_NGUYEN17_ALL_OK cases=37 yes=26 no=11
    ```
- **Finder's `verify.py` audit:**
  - Read all 380 lines; pure integer arithmetic with exact binary-long-division `floor_div_exact`.
  - AST audit: `IMPORTS: []`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/nguyen-ccc2017.6-ip-alt-d3-2/verify.py`, **exit `0`**):
    ```
    Suite 1 PASS: 6 instances have exact sizes & strict interior points in P, Q, U
    Suite 2 PASS: Key Lattice-Point Lemma exhaustive on Q cap Z^2 for d=4..10
    Suite 3 PASS: 31 instances (15 YES, 16 NO) GSA <=> IP_(1,2,2) exact
    Suite 4 PASS: 7 degenerate instances verified
    ALL SUITES PASSED: PASS
    ```

## 4. Minor Non-Blocking Notes & Gate 2/3 Residual

- **Minor notes:** (1) `TARGET.md:19` says "identical in `arXiv:1702.08662v4`" — in `arXiv:1702.08662v4` (p. 16) the section is numbered **§8.8** citing **Theorem 4.1** (vs. **§7.8** / **Theorem 9** in `LIPIcs.CCC.2017.6`); the open problem statement itself is verbatim identical. (2) `PROOF.md:20` implicitly rejects degenerate `0 x ≤ b_i` (`b_i < 0`) rows in `P`; `PROOF.md:128` writes `≥ M` (actually `≥ 2M`).
- **Residual for Gate 2 / Gate 3:** Independently check `S2` / `OpenAlex` / `OCv2` (incl. the 3 unchecked `OCv2` citers disclosed in `#1622`) and post-2017 literature on Nguyen–Pak (`CCC 2017` / `MOR 2020`, `1702.08662v4`) confirming no prior `NP`-completeness proof for `IP_{(1,2,2)}`.
