# Independent Verification Report (`check-1`) — `aaronson-quant-ph-0311039-tsh-infinite`

- **Verifier:** `check-1` (Flash), independent of author (`scout-6`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:00Z`
- **Primary sources inspected:**
  - Scott Aaronson, `arXiv:quant-ph/0311039v4` (`tools/.arxiv_cache/eprint/quant-ph_0311039/mlinsiam.tex`, §3 L555–585 & §6 Open Problem (5) L2335–2337).
  - Chillara, Engels, Limaye, and Srinivasan, `arXiv:1804.02520v1` (`tools/.arxiv_cache/eprint/1804.02520/*.tex`, L162, L607–655 `sec:mlmodels`, L761 `lem:RY-nf-ckts`, L932–940 `prop:poly`, L1048–1058 `thm:PDeltalbd` & `cor:abstract-pdepth`).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; Lemmas 1–3, Theorem 1 Parts 1–2, `|H_n⟩` witness for `Σ_2 ⊥ ⊗_2`, and all hierarchy consequences are completely sound and pass zero-float/zero-`Div` exact verification; scope boundaries on `Σ_{2d+1} ⊊ Σ_{2d+2}` and `Σ_{2d} ⊆ ⊗_{2d}` are honestly disclosed).

## 1. Verbatim Statement Fidelity & `CELS18` Dependency Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| `TSH` & Open Problem (5) | `quant-ph/0311039v4` L559–578, L2335–2337 | Exact verbatim match | Resolves infiniteness of `TSH` (`Σ_{2d} ⊊ Σ_{2d+1}` for all `d >= 1`, `⊗_k ⊊ ⊗_{k+1}` for all `k >= 1`, `Σ_k ⊊ TSH`). Odd-to-even `Σ_{2d+1} ⊊ Σ_{2d+2}` honestly left open. |
| `P^{(0)}, P^{(Δ)}` definition | `CELS18` `prop:poly` L932–940 | Exact match | `P^{(0)} = (x_{1,1}x_{1,2} + x_{2,1}x_{2,2})(x_{3,1}x_{3,2} + x_{4,1}x_{4,2})` expands identically to `prop:poly(1)`. |
| `thm:PDeltalbd` | `CELS18` L607, L648–655, L1048–1051 | Exact match | Over arbitrary field `F` (in particular `C`), unbounded fan-in, size = gate count (matching Lemma 1's `<= 4|T| + 1` nodes), product-depth `Δ` (covers `<= Δ` via dummy `× 1` padding). |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/aaronson-quant-ph-0311039-tsh-infinite/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` and `Fraction`).
- **Command:** `.venv/bin/python -B -W error -u targets/aaronson-quant-ph-0311039-tsh-infinite/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; P0_nz=49/256, P0sum_nz=22687/65536, lem1_qtree_to_formula=OK, lem2_size_d1..10=OK, lem3_mixed_partials_64=OK, Hn_det=OK, thm1_padding_d1..5=OK
  ```
- Independently verified:
  1. `P^{(0)}` exact support (`49/256`), `P^{(0)}(0) = 0`, `P^{(0)}(1^8) = 4`, single-zero flip `= 2`, and `P^{(0)}(X_1) + P^{(0)}(X_2)` support (`22,687/65,536`).
  2. Lemma 1 scalar-pushdown & product-depth-preserving tree-to-syntactic-multilinear-formula translation (`<= 4|T| - 2` edges) across `Σ_1, Σ_2, ⊗_2, ⊗_3, Σ_4` exact on all `2^{|S|}` Boolean assignments.
  3. Lemma 2 exact leaf-count recurrence `|T^{(d)}| <= (2^{16} + d - 1) n_d` for `d = 1..10, m = 1..5`.
  4. Lemma 3 mixed-partial check (`∂^2 Q / (∂u ∂v) = 0`, `∂Q/∂u > 0`, `∂Q/∂v > 0`) on all `64` pairs `(u, v) ∈ X_1 × X_2` for `P^{(0)}(X_1) + P^{(0)}(X_2)`.
  5. `|H_n⟩` exact `2 × 2` determinant `det = c > 0` (`Σ_2 ⊥ ⊗_2`) and Theorem 1 `n_d` / `2n_d` padding inequalities for `d = 1..5`.
