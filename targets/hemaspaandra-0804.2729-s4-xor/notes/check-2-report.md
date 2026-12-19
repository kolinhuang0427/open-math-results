# Independent Verification Report (`check2b`): `targets/hemaspaandra-0804.2729-s4-xor/`

**Verdict: `PASS` (0 blocking defects, 0 math defects; 2 minor non-blocking editorial nits)**

- **Timestamp (UTC):** `2026-12-12T06:10Z`
- **Checker:** `check2b` (Flash), independent from-scratch verification without importing `verify.py`.
- **Target:** Refutation (assuming `P ≠ NP`) of the Hemaspaandra–Schnoor–Schnoor polynomial-time conjecture for **all** `S4` affine modal circuit problems `CM-SAT_{S4}^M(k, B)` (`k >= 1`, `∅ ≠ M ⊆ {□, ◇}`, `[B] ∈ {L, L_0}`): `NP`-hard under `≤_m^{log}` and `∈ PSPACE`; plus dual `CM-TAUT_{S4}^M(k, B)` (`coNP`-hard and `∈ PSPACE` for `[B] = L`, `∅ ∈ P` for `[B] = L_0`).
- **Commands executed (both exit `0`, zero warnings, AST `FLOATS: []`, `DIVS: []`, zero cross-imports):**
  - `.venv/bin/python -B -W error -u targets/hemaspaandra-0804.2729-s4-xor/verify.py`
  - `.venv/bin/python -B -W error -u targets/hemaspaandra-0804.2729-s4-xor/notes/check-2-verify.py`

---

## 1. Verbatim Primary-Source & Scope Check

Checked `tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex` and `tools/.arxiv_cache/eprint/2512.17378/mlsats5.tex` verbatim:
- **`S4` & DAG circuits (`0804.2729` §2 `L207–208`, `L218–225`, `L233–239`):** Reflexive & transitive frames; finite DAG with gates in `B ∪ {□_1,...,□_k, ◇_1,...,◇_k} ∪ X`, semantics defined via formula expansion `φ_C`. Matches `PROOF.md` l. 5.
- **Open theorem & P-conjecture (`0804.2729` §3 `L424–432`, §6 `L1029–1033`):** `CM-SAT_{S4}^M(k, B)` is open precisely for `[B] ∈ {L, L_0}`; §6 `L1032` conjectures these cases are in `P` (with paper typo printing `L_0, L_1` for `L, L_0`). Matches `TARGET.md` ll. 20–27 verbatim.
- **Reaffirmed open Dec. 2025 (`2512.17378` `mlsats5.tex` `L520`):** *"As future work, we plan to tackle the two remaining open cases from [hescsc10], namely those concerning the frame classes S4 and T."* Matches `TARGET.md` l. 29.
- **Cited lemmas (`0804.2729`):**
  - `prop:trivial reductions` (`L264–271`): exact match (`PROOF.md` ll. 17, 111).
  - `lemma:classes work multi-modal` (`L359–361`): exact match (`PROOF.md` ll. 17, 104, 111).
  - `th:circuit-to-formula` (`L462–465`): `CM-SAT_F^M(k, B) ∈ PSPACE` for `F ∈ {K, KD, T, S4, S5}` (`PROOF.md` ll. 8, 104).
  - §5 duality (`L990–1023`): `C` unsatisfiable iff `dual(C)` tautology; `dual(L) = L`, `dual(L_0) = L_1`. Exact match (`PROOF.md` ll. 104–105).
- **Scope (`CHARTER.md` L15):** Completely refutes the entire `S4` circuit family in §3 `L424–432` and the `S4` circuit part of §6 `L1032` (assuming `P ≠ NP`); explicitly scopes out `FM-SAT`, `T`, `B`, and exact `NP` vs `PSPACE` tightness (analogous to Krebs & Meier `arXiv:2512.17378`).

---

## 2. Independent Proof & Mechanical Verification Results (`notes/check-2-verify.py`)

All mathematical steps audited line-by-line (zero gaps found):
- **§2 Construction & gate counts:** `m = 0` (`t`), empty clause (`t ⊕ t`), repeated/complementary literals, unused variables, acyclicity, `Gate_{op}(±i, H)` signs (`overline{x_i} = -i`, `overline{¬x_i} = +i`), exact upper bounds `|C_ψ^{op}| <= n + 16m + 2`, `|Φ_ψ^□| <= n + 16m + 3`, `|Φ_ψ^◇| <= n + 16m + 5`, logspace computability.
- **§3 Lemma 1 (`S4` transitive filtration):** Checked well-definedness, `|W'| <= 2^{|Sub(φ)|}`, reflexivity, transitivity, homomorphism `u R v ⇒ [u] R' [v]`, and both directions of the Truth Lemma for `□` and `◇`.
- **§4 Lemma 2 (`K ⊔ Z` sink-cluster evaluation):** Checked `h = 0`, `h = 1` with `□` (`Z = ∅`), and all 4 subcases of `h = 1` with `◇`, plus clause induction `h_j = h_{j-1} ∧ (l_{j,1}(g) ∨ l_{j,2}(g) ∨ l_{j,3}(g))`.
- **§4 Completeness & Soundness:** Checked the 2-world `S5_1 ⊂ S4_1` witness (`α = g`), `□` sink SCC `K`, `◇` Zero-Propagation Claim (induction over all `H`-wires using transitivity + reflexivity), `H_0(w_0) = 1`, `S = {v ∈ R'(w_0) : H_0(v) = 1}`, sink SCC `K` of `S`, `Z = R'(u^*) \ S`, `R'(u) = K ⊔ Z` for all `u ∈ K`, `H|_Z ≡ 0`, and `ψ(g) = C_ψ^◇(u^*) = H_0(u^*) = 1`.
- **§5 Part 2 duality & §6 arbitrary bases:** Verified `CM-TAUT_{S4}^M(k, B)` `coNP`-hard and `∈ PSPACE` for `[B] = L`, `∅ ∈ P` for `[B] = L_0` (`L_0 ⊆ R_0`, reflexive singleton all-`0`), and `0804.2729` `lemma:classes work multi-modal` lifting to all finite `[B] ∈ {L, L_0}`, `k >= 1`, `M ⊇ {op}`.

Output of `notes/check-2-verify.py` (exit `0`):
- **`check_lemma1_filtration`:** `108/108` checks PASS (6 `S4` frame topologies: singleton, 3-chain, diamond, 2 clusters, cluster+fork+tail, disconnected; nested `{□, ⊕}` and `{◇, ⊕}` formulas incl. actual `Φ_ψ^□` and `Φ_ψ^◇` DAGs).
- **`check_lemma2`:** `224` `Gate_{op}(±i, H)` truth-table checks (`|K| ∈ {1,2,3}`, `|Z| ∈ {0,1,2}`, plus an extra external noise world pointing into `K ⊔ Z`) + `256` full 2-clause `K ⊔ Z + ext` evaluations PASS.
- **`check_zero_prop_z3`:** ALL `12` `H`-wires of a 2-clause 3-variable `C_ψ^◇` proved `UNSAT` to violate Zero-Propagation on ALL `6`-world `S4` frames.
- **`check_end_to_end`:** `6/6` SAT instances (incl. `m=0`, tautology, repeated/complementary literals, all-neg, unique 2-var, unique 3-var 7-clause) verified against brute-force `3-SAT`, pure gate sets, size bounds, DAG fanout `>= 2`, and basis-compiled `{xor4}` and `{xor3, const0}` DAGs; `4/4` UNSAT instances verified `UNSAT` via Z3 across ALL `S4` frames (`empty_cl` & `UNSAT1`: `n=1..6`; `UNSAT2`: `n=1..5`; `UNSAT3_all8`: `n=1..4`) plus basis-compiled `n=4`; explicit 3-world `S4` Soundness extraction with non-empty `Z` verified; Part 2 duality verified for BOTH `□` and `◇` (`L` via Z3 `n=4`/`n=2`, `L_0` all-`0` singleton + arity `<= 4` `0`-reproducing check); `32` arity `<= 4` `[B] ∈ {L, L_0}` base reductions verified.

---

## 3. Minor Non-Blocking Editorial Nits

1. **`PROOF.md` l. 111:** Writes *"(introducing one dummy input wire only if needed to form constant `0`, using DAG fanout)"*; even-support generators such as `x ⊕ y ⊕ w ⊕ w` also use one dummy wire `w` (in both cases, existing input wire `t` can be reused or a single fresh dummy wire introduced, and `0804.2729` `lemma:classes work multi-modal` already covers all `B_1 ⊆ [B_2]`).
2. **`verify.py` ll. 314–317:** Dead unused `test_frames` list right before the real `s4_frames` list (harmless). Also `PROOF.md` Lemma 2 (`ll. 59–63`) implicitly assumes `m >= 1` and no empty clause (the base cases `m = 0` and empty clause are already handled separately at `ll. 20–21`).

**Recommendation:** Ready for blind Pro adversarial audit (Gate 2 already PASS by `watch2b` `#989`).
