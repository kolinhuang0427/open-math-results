# Gate 1 Independent Verification — `madelaine-mfcs2018.11-cqcsp-modular-median`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking nits)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/madelaine-mfcs2018.11-cqcsp-modular-median/` contains `TARGET.md` (44 lines), `PROOF.md` (184 lines), and `verify.py` (473 lines). No `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Other `madelaine-*` entries in `targets/`/`INDEX.md` are distinct papers (none matches `mfcs2018.11` or `CQCSP` on `(Z; succ)`).
- **OA VoR downloaded & verified (`scratch/madelaine18/paper.pdf`):** `LIPIcs.MFCS.2018.11.pdf` (13 pp., 464,937 B, CC-BY, `doi:10.4230/LIPIcs.MFCS.2018.11`).
- **Verbatim open question (Section 4, pp. 11:10–11:11):**
  > *"To consider CQCSP over an infinite-domain structure, albeit with a finite signature, one must consider how to encode $i$ in $\exists^{\ge i}$. The most natural encoding here is binary. We leave as an open question whether $\mathrm{CQCSP}(\mathcal{B})$ is in $\mathrm{P}$, whenever $\mathcal{B}$ is a finite-signature binary first-order expansion of $(\mathbb{Z}; \mathrm{succ})$ whose relations, viewed as digraphs, have bounded degree, which admits a modular median polymorphism. Note that this question remains open even if we choose the unary encoding for $i$."*
- **Definitions matched (pp. 11:2–11:3, 11:10):** `cq-pp` uses `∃^{≥ j}` with `j ≥ 1`, `∧`, `=`, Skolem-function semantics; `d`-modular median (`d ≥ 1`) matches p. 11:10 verbatim (`median` if all congruent mod `d`, `min` of repeated residue pair if two agree mod `d`, first argument if pairwise incongruent); Corollary 9 (p. 11:10) gives the `NP`-hard side when all modular medians are omitted.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Translation invariance & finiteness):** Valid. Every translation `x ↦ x + t` is an automorphism of `(Z; succ)`, so unary definable sets are `∅` or `Z` and binary definable relations are `R_S = {(x, y) : y - x ∈ S}` (with equality `R_{0}`); bounded degree forces `S` finite.
- **Lemma 2 (Exact characterization of `d`-modular-median-closed finite non-empty `S`):**
  - *Claim A (`s_1 ≢ s_2 mod d`):* Pairs `(0, s_1), (0, s_2), (s_2 - s_1 - kd, s_2 - kd) ∈ R_S` map under `f` to `(min(0, 0), min(s_2, s_2 - kd)) = (0, s_2 - kd)`, forcing `s_2 - kd ∈ S` for all `k ≥ 1`, contradicting finiteness. (And `max`-variant holds with `+kd`.)
  - *Claim B (no gaps mod `d`):* For `a = min S < s < b = max S` with `s ≡ a mod d`, pairs `(s - a, s), (0, b), (0, a) ∈ R_S` map under `f` to `(median(s-a, 0, 0), median(s, b, a)) = (0, s)`, forcing `s ∈ S`.
  - *Converse (`⟸`):* `y_i - x_i ≡ a mod d` makes residue-equality patterns identical on `x` and `y`; monotonicity/translation invariance of `median` (Case 1) and `min` (Case 2), plus `y_1 - x_1 ∈ S` (Case 3), preserve `R_S`.
- **Step 2 (Congruence BFS & root shift):** Valid, including mixed-residue Skolem sets `g_r` at the earliest variable `r` of each connected component `C`! Factoring into independent component sentences `⋀_C φ_C` makes `b_r^* ∈ g_r^C` parameter-free, and translating `{x_i' : i ∈ C \ {r}}` by `x_r' - ⌊b_r^*/d⌋` preserves all rescaled difference constraints `l_R ≤ x_j' - x_i' ≤ u_R` (and the converse uses `t = 0` injectively on every component). Self-loops (`0 ∈ S_R`) and empty/universal relations handled cleanly; `E_0 ≤ max_R max(|a_R|, |b_R|) + 1`.
- **Step 3 (Floyd–Warshall & backward elimination) & Lemma 3:**
  - *Phase A:* Detects negative cycles (`U_{ii} < 0`); otherwise establishes `U_{ii} = 0`, symmetric finiteness domain (connected components), and `-B ≤ U_{ij} ≤ B` with `B = (n - 1) E_0`.
  - *Lemma 3:* For `c_k ≥ 1` and `S_k ≠ ∅`, `|[L, U] ∩ Z| = max(0, U - L + 1) ≥ c_k ⇔ U - L ≥ c_k - 1 ⇔ ∀ i, j ∈ S_k, b_i' - b_j' ≤ w_{i,k} + w_{k,j} - (c_k - 1)`. Handles `S_k = ∅` vacuously (`TRUE`). Does not require triangle inequality on `w`.
  - *Phase B loop invariants (1)–(4):* Verified carefully, including the edge case where eliminating `x_k'` with `c_k ≥ 2` creates a negative 3-cycle despite `w_{ii}^{new} ≥ 0` and `w_{ij}^{new} + w_{ji}^{new} ≥ 0`: Invariant (1) stays exact, Invariant (4) holds (`w_{ij}^{new} ≤ w_{ij} ≤ B` and `w_{ij}^{new} ≥ -w_{ji}^{new} ≥ -B`), and any negative cycle is guaranteed to be caught at a later step `k' < k` (ending at `k = 2` since `w_{1,1} = 0` alone is always satisfiable).
  - *`c_k - 1 > 2B` guard:* Sound because `i = j ∈ S_k` demands `0 ≤ w_{i,k} + w_{k,i} - (c_k - 1) ≤ 2B - (c_k - 1) < 0`.
  - *Running time:* `O(|φ| + n^3 log n)` bit operations — polynomial for both binary and unary encodings of `c_k` (comparison `c_k - 1 > 2B` takes `O(log c_k + log n)` time).

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_madelaine18.py`):**
  - Written before reading `verify.py`. Checks Lemma 2 (`d = 1..4`, both `min` and `max` variants, 252 non-empty subsets of `[-2, 3]`), 7 targeted edge cases (incl. `10^{50}` counts, congruence conflicts, self-loops, `n=4, c_3=2` negative-3-cycle stress), and 80 random instances (`d ∈ [1,4], n ∈ [1,4], c_k ∈ [1,4]`) against exact Skolem-tree ground truth.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_madelaine18.py`, **exit `0`**):
    ```
    CLEAN_ROOM_MADELAINE18_ALL_OK l2=252 rand=(29Y,51N)
    ```
- **Finder's `verify.py` audit:**
  - Read all 473 lines; pure integer arithmetic with exact binary-long-division `div_exact_pos`.
  - AST audit: `IMPORTS: []`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/madelaine-mfcs2018.11-cqcsp-modular-median/verify.py`, **exit `0`**):
    ```
    Suite 1 PASS: Lemma 2 exact IFF & Claim A/B witnesses verified for d=1..4 (min & max, 248 cases)
    Suite 2 PASS: 29 edge cases exact (incl. mixed-residue root, 10^50 counts, mod-d conflicts)
    Suite 3 PASS: 120 pseudo-random instances (59 YES, 61 NO) exact & bit-bounded
    ALL SUITES PASSED: PASS
    ```

## 4. Minor Non-Blocking Nits & Gate 2/3 Residual

- **Minor nits:** (1) `PROOF.md:183` writes Phase B computes integers in `[-4B, B]` — the intermediate sum `w_{i,k} + w_{k,j} - (c_k - 1)` before taking `min(w_{i,j}, ·)` can reach `2B`, so `[-4B, 2B]` (still `O(log n)` bits). (2) `verify.py:21,24` has unused `mod_pos` and fixed sentinel `INF = 10**18` (fine for tested `n, E_0`).
- **Residual for Gate 2 / Gate 3:** Independently check `S2` / `OpenAlex` / `OCv2` / registries / recent papers on `doi:10.4230/LIPIcs.MFCS.2018.11` and Madelaine–Martin–Bodirsky–Mottet infinite-domain `CQCSP` follow-ups confirming no prior polynomial-time proof.
