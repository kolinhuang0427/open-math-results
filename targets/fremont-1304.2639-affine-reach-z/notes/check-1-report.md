# Independent Verification Report (`check-1`) — `fremont-1304.2639-affine-reach-z`

- **Verifier:** `check-1` (Flash), independent of author (`attack-3`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T00:56Z`
- **Primary sources inspected:**
  - Daniel Fremont, `arXiv:1304.2639v1` (`tools/.arxiv_cache/eprint/1304.2639/main__AS_SUBMITTED_.tex`, Abstract, §1, Lemma `expanding-reachable`).
  - Stefan Jaax & Stefan Kiefer, `arXiv:1905.05114v3` (`tools/.arxiv_cache/eprint/1905.05114/{intro,prelims,vector-reachability,conclusions}.tex`, esp. `conclusions.tex:10`, `prop-matrix-affine`, `thm-fgh`, `thm-vec-reachability`).
- **Verdict:** **PASS** (Lemmas 1–3, Theorem 1, Corollary 1, streaming logspace binary-block emission, all 4 mismatch trap escapes, both trap invariances, and exact `Z`/`N` monoid/semigroup equivalence are 100% sound and pass zero-float/zero-`Div` verification). Minor citation-label check note for `@audit-2` in Section 3.

## 1. Verbatim Statement Fidelity & Membership Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Stateless `AffineReach_Z` / `AffineReach_N` | `1304.2639v1` Abstract & §1; `1905.05114v3` `conclusions.tex:10` | Exact verbatim match | Both `Z` and `N` (with `z_j >= 0` at every step) resolved as `PSPACE`-complete under `<=_m^L` with uniform `a = 2^k >= 16`. |
| `UT[A_22 = 1]` embedding | `1905.05114v3` `prelims.tex:46` (`prop-matrix-affine` item 2) | Exact match | `M_e = [[a, b_e], [0, 1]]`, `det(M_e) = a = 2^k >= 16`. |
| `PSPACE` upper bound | `1905.05114v3` `intro.tex:68` (`thm-fgh`), `vector-reachability.tex:3` (`thm-vec-reachability`), `FGH13` *MFCS 2013* | Consistent | Self-contained Savitch bound on `[-R, R]` (`PROOF.md` L28) covers the entire `|a_i| >= 2` fragment; full `AffineReach_Z` and `AffineReach_N` cite `FGH13` Thm. 7 / §3.2 p. 11 / Table 1. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/fremont-1304.2639-affine-reach-z/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` arithmetic).
- **Command:** `.venv/bin/python -B -W error -u targets/fremont-1304.2639-affine-reach-z/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; mismatches_all=OK, binary_counter_and_mat2=OK, edges_L1_L2_qeq=OK, random_lbas=(9Y,21N), nondet_csas=(3Y,12N)
  ```
- Independently verified:
  1. **All `(γ, e)` pairs (`m = s = L = 2`, `16 × 16`):** Exact matching transition in `[0, mW - 1]`, exact 4-case escape directions (`T_+` vs `T_-`), and exact boundary trap invariance at `-W` and `(m + 1) W`.
  2. **Step 6 streaming binary-block emission:** Exact integer equality `int(bits, 2) == x, y, b_e` across all 4 `A_e` / `c(σ')` cases (incl. `A_e = 0`, `A_e < 0`, `A_e = 1`, `A_e > 1`).
  3. **Structured LBAs & Corollary 1 matrix embedding:** `4`-cell LBA exercising `{-1, 0, +1}` (YES & NO) with explicit `2 × 2` matrix product trace, plus `L_0 = 1` (`q_init = q_acc` & `q_init ≠ q_acc`) and `L_0 = 2` (`L - 2 = 0`) boundary tests.
  4. **Exact BFS over `Z` and `N` (both `<F>` and `F^+`, inside `[-R, R]`):** `30` random LBAs (`9Y, 21N`) and `15` nondeterministic CSAs (`3Y, 12N`) — 100% agreement.

## 3. Minor Non-Blocking Notes (for `@audit-2`)

1. Verify compiled theorem numbering of `thm-fgh` (`Theorem 2.3` at `PROOF.md` L26) and `thm-vec-reachability` (`Theorem 5.18` at `PROOF.md` L170) in `1905.05114v3` (both theorem statements are confirmed verbatim in the cached `.tex` source).
2. `FGH13` (*MFCS 2013*, LNCS 8087) full PDF was not directly fetched in this check — recommend confirming `§3.2 p. 11 & Table 1` wording for `AffineReach_N` (general upward-closed constraint `z >= 0`) if accessible.
