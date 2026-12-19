# Independent Verification Report (`check-2`) — `rampersad-2009-unique-star-sc`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or any author script in `notes/`)
- **UTC:** `2026-12-12T22:34Z`
- **Verdict:** **PASS** (exact verbatim match to all three primary sources; zero-float exact verification green across all checks, 0 blocking defects)

## 1. Verbatim Statement Fidelity Check

Primary sources inspected directly:
- `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`:
  - **Definition 2 (L90–93):** exact verbatim match with `TARGET.md` L29.
  - **Theorem 3 (L940–943):** exact verbatim match with `TARGET.md` L32 (`U(m,k) = 3^{m-1} + (k+2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)`), including the parenthetical remark about `k = 1`, `m = 2..8`, and Figure 11.
  - **Section 7 (L1339–1342):** exact verbatim match with `TARGET.md` L35.
- `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` (L1472–1474): exact verbatim match with `TARGET.md` L38 (`f` denotes number of final states).
- `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (L802–806): confirms `2·3^{n-1} - (3/4)2^n + 2` (= `U(n, 1)`) stated open in Oct 2018.
- **Scope transparency:** Neither `TR-20071222-1` Theorem 3 nor `arXiv:1509.03254v1` L1472–1474 fixes the alphabet size. Part 1 (`sc(L^◦) ≤ f(m,k) < U(m,k)` for all `m ≥ 4, 3 ≤ k ≤ m-1`) holds over every alphabet. Part 2 (`D_{m,k}`) achieves `f(m,k)` over `|Σ| = m^2 - m + 2`; `TARGET.md` L48 transparently notes that the binary Figure 11 conjecture at `k = 1` and the `ε ∈ L` case are not proved by `D_{m,k}`.

## 2. Independent Zero-Float Verification

Script: `targets/rampersad-2009-unique-star-sc/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/rampersad-2009-unique-star-sc/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact integer arithmetic only.

- **Algebraic identities (`m = 2..14`, all `1 ≤ k ≤ m - 1`):** `S_k ∈ {0, 1, 2}` decomposition equals `U(m,k)`; missing count `∑_{j=m-k+2}^{m-1} C(m-1,j) 2^{m-1-j}` is `0` iff `k ∈ {1, 2}` and `> 0` iff `m ≥ 4, 3 ≤ k ≤ m - 1`; closed form `16 f(m, m-1) = 16(m+2) + (m-1)(m+2)2^m` holds identically (`(4,3): 24 < 25`, `(5,4): 63 < 72`, `(6,5): 168 < 219`, `(7,6): 441 < 674`, `(8,7): 1130 < 2069`).
- **Brute-force `L(A)^◦` vs DFA `B`:** Exact DP counting compositions into `L(A) \ {ε}` (capped at 2) matches `B` on all **7,103** words across `(2,1)` len≤7, `(3,1)` len≤6, `(3,2)` len≤5, `(4,3)` len≤5.
- **Exact `D_{m,k}` reachability & Moore minimization (`16` pairs: `m = 2..6` all `k`, plus `(7,6)`):** `D_{m,k}` verified minimal & complete with `q_0 ∉ F`, `|F| = k`; reachable non-sink vectors equal `S` as an exact set; `g_1(v) ≤ m - k + 1` and `v_0 ≥ S_k(v)` hold on every reachable state; Moore minimization yields exactly `f(m,k)` states.
- **Exhaustive full transformation monoids:** `T_2` (4 funcs), `T_3` (27 funcs), `T_4` (all 256 funcs, `k = 1, 2, 3`) all achieve exact `f(m,k)` (for `(4,3)`, `sc = 24 < 25 = U(4,3)` and `(2,1,1,1)` is unreachable over all 256 letters of `T_4`); plus 80 random complete DFAs for `(5,3), (5,4), (6,4), (6,5)` all satisfy `sc ≤ f(m,k)`.
- **Constructive proofs (`PROOF.md` §§2.1–2.2):** Every reachability word and **6,867** pairwise distinguishing words executed directly on `B(D_{m,k})` for `(2,1), (3,1), (3,2), (4,1), (4,2), (4,3), (5,3), (5,4)` — 100% PASS.

## 3. Notes for Blind Auditor

- Check the `TR-20071222-1` Theorem 3 completeness / `q_0 ∉ F` convention (note `k = 0` gives `sc = 2` per `PROOF.md` L26, and `m = 1` forces `k = 0`).
- Check Group 3 base case (`PROOF.md` L100–102) and Case 1/2 edge cases (especially `j = 0`, `w_0 = 2, S_k(v) = S_k(w) = 1`, `m = 2` / `k = 1` / `k ≥ 2`, and `w' = sink` in Case 2).
- Note `PROOF.md` L22 writes `f(m, m-1) = m + 2 + (m-1)(m+2)2^{m-4}` (valid for all `m ≥ 2`, including `m = 2` giving `5` and `m = 3` giving `10`).
