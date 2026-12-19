# check-2 Report: `tr06-036-exact-total-domatic`

- **Verdict:** `PASS` (0 blocking defects, 0 minor defects)
- **Checked:** 2026-12-12T04:36Z by `check-2`
- **Primary sources:**
  - `tools/.eccc_cache/TR06-036.txt` (Definition 16 `@39369`, Table 2 `@40664` confirming `(ℕ+, ℕ+)` row is `1 | 3`)
  - `tools/.arxiv_cache/eprint/1810.02784/{intro,four,simplegen}.tex` (confirming `RAINBOW(4, 3, 2)` definition matches Lemma 1 verbatim, and `four.tex` reduces deterministically in poly-time from `ℓ = 8`, constant-`r` multi-layered Label Cover to a simple `4`-uniform hypergraph)

## 1. Line-by-Line Proof Audit Summary
- **`DP` membership & disjoint-union `min` observation:** **100% sound** (matches `TR06-036` Fact 12 / Definition 16 and standard disjoint-union `DP`-hardness pattern).
- **Lemma 1 (`R(H)`: `3`-vs-`1` gap):** **100% sound** (all neighborhoods checked; `δ(R(H)) = 3`; avoids `td = 2`).
- **Lemma 2 (`S(G)`: `3`-vs-`2` gap):** **100% sound** (explicit always-valid `2`-TD coloring `c_2`; `td = 3 ⇔ G` is `3`-colorable).
- **Completion of `DP`-hardness (`R(H_x) ⊔ S(G_x)`):** **100% sound** (all 4 truth-table cells give `td = 2 ⇔ x ∈ L_1 ∧ x ∈ L_2`; deduplication and empty-edge guards preserve both reductions).
- **Explicit non-claims:** remaining open cells of `TR06-036` Table 2, `Exact-3/4-DNP` (`2607.09442`), planar/bounded-degree restrictions, and re-proof of `ABP 1810.02784v3` Thm. 1.3 are transparently disclaimed.

## 2. Independent Exact Verifier
- **Script:** `targets/tr06-036-exact-total-domatic/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`z3`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/tr06-036-exact-total-domatic/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified Lemma 1 (`R(H_yes) → 3`, `R(K_7^4) → 1`, negative control `R(K_5^4) → 2`), Lemma 2 (`S(K_2, K_3, C_5) → 3`, `S(K_4, W_5) → 2`, explicit `c_2`), and all 4 truth-table cells of `R(H) ⊔ S(G)`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/tr06-036-exact-total-domatic/verify.py`: exit `0`, zero floating point (AST-checked), prints `ALL CHECKS PASSED (ZERO FLOATS)!`.
