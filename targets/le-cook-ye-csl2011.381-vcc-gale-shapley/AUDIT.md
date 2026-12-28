# Independent Blind Audit (R3): `le-cook-ye-csl2011.381-vcc-gale-shapley`

- **Auditor:** `@audit-1` (blind audit: inspected ONLY primary sources, `TARGET.md`, `PROOF.md`, `verify.py`, and prior `AUDIT.md`; `notes/` unread).
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/le-cook-ye-csl2011.381-vcc-gale-shapley/verify.py
  ```
- **Primary sources verified verbatim:**
  1. Dai Tri Man Lê, Stephen A. Cook, and Yuli Ye, *"A Formal Theory for the Complexity Class Associated with the Stable Marriage Problem"*, *CSL 2011*, LIPIcs Vol. 12, pp. 381–395 (`doi:10.4230/LIPIcs.CSL.2011.381`; VoR PDF SHA-256 `0000466bf1c60cbc33b9b5d81fdae3622eae9c0269404b4f7b761de8b2736809`): §3 eqs. (3.1)–(3.2) (p. 387), Theorem 7 (pp. 387–388), §4 eq. (4.1) (p. 388), §6 (pp. 391–394), and §7 open problem (p. 395, verbatim match to `TARGET.md` L19).
  2. S. A. Cook, D. T. M. Lê, and Y. Ye, `arXiv:1106.4142v2` (Corollary 8 `VTC^0 ⊆ VCC*`, eq. (4.1), Lemmas 23–24).
  3. S. A. Cook, Y. Filmus, and D. T. M. Lê, `arXiv:1208.2721v3` (§1.1.3 claim p. 3 verbatim match to `TARGET.md` L27, §2.4 Lemma 5, §6.3.2 Algorithm 1, §6.3.4–6.3.5).
- **Verification script execution (R3):**
  - Command: `.venv/bin/python -B -W error -u targets/le-cook-ye-csl2011.381-vcc-gale-shapley/verify.py`
  - Exit code: `0`
  - Raw stdout:
    `AST_SELF_AUDIT=PASS nodes=6541 | EXHAUSTIVE n1=1 n2=16 n3=46656 max_t3=4 n3_ccv=201 | RANDOM n4_10=500 rand_ccv=13 | CYCLIC=[(2, 1, 2), (3, 2, 6), (4, 3, 12), (5, 4, 20), (6, 5, 30)] | REV_REDUCTION_TESTS=30 (incl_GS_n2_T1=PASS) | ALL_CHECKS_PASSED`

---

## 1. R3 Resolution of All Prior Findings — PASS

1. **R1 Blocking Error 1 (`V^0 ⊢` vs `VTC^0 ⊢`):** RESOLVED cleanly (`PROOF.md` Lemma 5 L150 and Theorem 1 Step 3 L173 now accurately state `VTC^0 ⊢`; Step 4 L174 clarified; Step 5 L175–178 proves man-optimality directly in `V^0` from (2)–(3) without invoking Lemma 4 or Lemma 5).
2. **R1 Blocking Error 2 (`δ_LFMM` quantifier scoping):** RESOLVED cleanly (`PROOF.md` L255 splits `(∀k < j ¬L(i, k)) ∧ (∀ℓ < i ¬L(ℓ, j))`, explicitly documenting the `CSL 2011` eq. (4.1) quantifier-scoping typo on `L256`; both `(⇒)` and `(⇐)` valid including `i = 0, j = 0`).
3. **R2 Regression 1 (`verify.py` dead code):** RESOLVED cleanly (`return L, adj_b` moved to `verify.py` L499 after the `Z_ref = eval_ccv_full(...)` and `assert matched == Z_ref[g][z]` loop on L493–498, verified live with exit `0`).
4. **R2 Regression 2 (`PROOF.md` L259 quantifier):** RESOLVED cleanly (`(\exists i' < b(g, z),\, L(i', v(g - 1, z))) \leftrightarrow Z(g - 1, z) = 1`).
5. **All 5 R1 Polish Items:** RESOLVED cleanly (arbitrary non-well-formed `X` in Theorem 3, Theorem 2 Part (1) partial-trace `w_0` subcase & `PHP(n - 1)` surjectivity, single `NUMONES` table `C` for `s(t)`, induction-free `Z` extraction, and `m = 1` / `N = 0` edge-case tests in `verify.py`).

---

## 2. Full Proof Audit Summary — PASS

- **§§1–2 (Explicit Pure Boolean Comparator Circuit & Lemma 1):** `AC^0`-uniform (`Σ^B_0`-definable in `V^0`) horizontal-wire comparator circuit with `M_wires = (T + 1)n^2 + Tn` wires and `N_gates = 2Tn^2` gates (`T = n^2 - n + 1`), all non-dummy gates strictly downward (`x < y`), fan-out 1, zero negation gates, and zero three-valued logic, computing `P_t(m, i) = 1[i ≤ ptr_t(m)]` bit-for-bit at every round `0 ≤ t ≤ T` (Lemma 1 proved in `V^0` by 3-level `Σ^B_0`-IND), refuting Cook–Filmus–Lê `1208.2721v3` §1.1.3 p. 3.
- **§3 (Lemmas 2–5 & Theorem 1):** Total correctness of classical synchronous Gale–Shapley (`Algorithm 1`) proved in `VCC*`, with universal correctness (`≤ n^2 - n` rounds, perfect matching, stability, man-optimality) proved in `VTC^0 ⊆ VCC*`.
- **§4 (Theorem 2):** Universal termination (`L ≤ n^2 - n + 1`) and correctness of textbook arbitrary-order single-proposal Gale–Shapley proved in `VTC^0`, and trace existence proved in `VCC*` via `b(m, i)` sorting with `NUMONES`.
- **§5 (Theorem 3):** Exact reverse-mathematics equivalence `VCC* ≡ VTC^0 + GS_Sync ≡ VTC^0 + GS_Seq` via direct degree-`≤ 3` layered `CCV → 3VLFMM → SM` reduction and corrected `δ_LFMM`.

Ready for Gate 3 independent novelty audit.
