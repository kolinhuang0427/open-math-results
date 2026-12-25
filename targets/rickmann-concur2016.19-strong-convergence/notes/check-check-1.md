# Gate 1 Independent Verification — `rickmann-concur2016.19-strong-convergence`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking notes on `verify.py` coverage/style)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/rickmann-concur2016.19-strong-convergence/` contains `TARGET.md` (49 lines), `PROOF.md` (141 lines), `verify.py` (558 lines), and `notes/novelty-gate2-watch-3.md`. No `CONTESTED.md`, no `__pycache__/`.
- **OA VoR downloaded & checked:** `LIPIcs.CONCUR.2016.19.pdf` (15 pp., 618 KB, CC-BY, `doi:10.4230/LIPIcs.CONCUR.2016.19`, cached under `check-1` scratch `scratch/rickmann16/paper.pdf`).
- **Verbatim statement verified (p. 19:14, Section 5, *Future Work*):**
  > *"As we strongly conjecture strong convergence to hold in general, the primary goal is a convergence proof for the general case that works without any oracle at all."*
- **Definitions & semantics verified against pp. 19:6–19:12:**
  - *Assumption (No Message Loss)* and *Assumption (Fairness)* (p. 19:6) match `PROOF.md` verbatim.
  - `findLin(p, y)` and `Def. 9` (`Alg`, `Alg'`, `Alg_rec`, `Alg_add`, `Alg_match`) (p. 19:7) match `PROOF.md` (`j < k` with both `j, k ∈ LeftN(p, y)` or both `j, k ∈ RightN(p, y)`). Note `Cor. 14` (p. 19:9) uses `∀p ∈ P.` to quantify per-process enabledness (confirmed by `Def. 9` parallel composition).
  - `Def. 10` (p. 19:8) defines `Msgs ∈ N^{P×P}` as a finite multiset and loop-free initial neighborhoods `init(p) ⊆ P \ {p}`; `Cor. 14` (p. 19:9) gives exact transitions `(S1)–(S6)` with multiset union `Msgs_A ∪ {(j, p) | j ∈ nb_A(p)}` in `(S1)` and single-instance decrement `Msgs_A \ {(p, q)}` in `(S5)`.
  - `Def. 15–16` (`T(A)`, `T_M(A)`, `U(A)`, `U_M(A)`), `Lemma 17` (connectivity of `U_M(A)`), `Def. 18` (correct configuration `T_M(A) = T(A) = G_LIN`), `Lemma 19` (uniqueness up to state and message counts), and `Theorem 26` (closure) match `PROOF.md` accurately.
  - Minor note on `Def. 10`: p. 19:8 explicitly requires `init(p)` loop-free; `PROOF.md` also explicitly requires `(p, p) ∉ Msgs_0` and `add_0(p) ≠ p` (necessary for `T(A_T) = G_LIN`, while part (1) still holds without loop-freeness because `findLin` and `(S2)`/`(S3)` ignore/never create self-loops and `u ≠ v` in Proposition 1).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Fact 0 (Delivery to neighborhood):** Valid. `Alg_add(p, q)` stays continuously enabled until `(S6)` fires (since `Alg_match(p)` reads and atomically re-emits `nb_p` in a single step by `Def. 8`/`Cor. 14`). By Fairness, `add_t(p) = q` yields `q ∈ nb_{t_1+1}(p)`; by No Message Loss, `Msgs_t(p, q) > 0` reaches `add_{t_0+1}(p) = q` via `(S5)` and then `nb_{t'}(p)` via `(S6)`.
- **Fact 1 (Loop-freeness invariant):** Valid induction over `(S1)–(S6)`.
- **Lemma 1 (Monotonicity of `ℓ_t(p), r_t(p)`):** Checked all 6 transition types, including multiset `Msgs_t(p, q) ≥ 2` and `add_t(x) = j` cases. `(S2)` at `x` on `(j, k)` with `j < k < x` keeps `k ∈ nb_{t+1}(x)` so `ℓ_{t+1}(x) ≥ max(ℓ_t(x), k) ≥ ℓ_t(x)` and adds `(j, k)` with `k > j` so `r_{t+1}(j) ≤ r_t(j)`. `(S3)` is symmetric; `(S1)` only adds to `E_{T_M}`; `(S4)–(S6)` preserve `E_{T_M}`. Finiteness gives stabilization to `ℓ^*(p), r^*(p)` for all `t ≥ T_0`.
- **Lemma 2 (Permanence of nearest neighbors):** Valid. `r^*(p) ≤ n` implies `(p, r^*(p)) ∈ E_{T_M}(A_{T_0})`, so Fact 0 places `r^*(p) ∈ nb_{t_p^R}(p)`. Only `(S3)` at `p` on `(j, r^*(p))` with `p < j < r^*(p)` can remove `r^*(p)`, contradicting `r_t(p) = r^*(p)` for `t ≥ T_0`. Symmetric for `ℓ^*(p) ≥ 1`.
- **Proposition 1 (Finitely many `(S2)`/`(S3)` steps):** Valid, airtight contradiction.
  - Choosing `(u, v)` maximizing `|u - v|` among pairs where `u` executes infinitely many linearizations removing `v` (note `u ≠ v`).
  - Case 1 (`v < u`): a step `t_1 ≥ T_0` emits `(v, k)` with `v < k < u`, forcing `r^*(v) ≤ k < u ≤ n`. After `t_2 ≥ T_0`, `r^*(v) ∈ nb_t(v)` permanently, so `(S1)` at `v` can never emit `(u, v)` (since `u ∈ nb_t(v)` forces `(r^*(v), u) ∈ findLin(v, nb_t(v)) ≠ ∅`).
  - Checking `Φ(t) := Msgs_t(u, v) + 1[add_t(u) = v] + 1[v ∈ nb_t(u)] ≥ 0` across all interleavings of `(S1)–(S6)` for `t ≥ t_2`: `(S5)` on `(u, v)` has `u ∈ P_t` so `ΔΦ = 0`; `(S6)` adding `v` to `nb(u)` has `ΔΦ ∈ {-1, 0}`; `(S2)` at `u` removing `v` has `ΔΦ = -1` (emits `(v, k) ≠ (u, v)`, even if `add_t(u) = v` or `Msgs_t(u, v) > 0`); `(S1)` cannot emit `(u, v)`; `(S2)` cannot emit `(u, v)` since `u > v`; `(S3)` emits `(u, v)` only at some `z < v < u` removing `u` from `nb(z)` (`ΔΦ = +1`).
  - Since `Φ(t_2) < ∞`, `Φ(t) ≥ 0`, and `ΔΦ = -1` infinitely often, `ΔΦ = +1` must occur infinitely often; pigeonhole yields a fixed `z < v < u` with `|z - u| > |u - v|`, contradiction.
  - Case 2 (`u < v`) is completely symmetric (`(S2)` at `z > v > u` removes `u` from `nb(z)`, `|z - u| > |u - v|`).
- **Step 3 (Stabilization to `G_LIN`):** Valid.
  1. No `(S2)`/`(S3)` for `t ≥ T_fin` implies monotone `nb_t(p) ↑ nb^*(p)` stabilizing at some finite `T ≥ T_fin`.
  2. Fact 0 gives `E_{T_M}(A_T) ⊆ E_T(A_T)`, so `T(A_T) = T_M(A_T)` and `U(A_T) = U_M(A_T)` is connected by `Lemma 17`. (Duplicate in-transit messages between consecutive neighbors are permitted by `Def. 18` / `Lemma 19`.)
  3. Fairness fires `Alg_match(p)` at some `t_p ≥ T` as `(S1)`, yielding `|LeftN(p)| ≤ 1`, `|RightN(p)| ≤ 1`, and `q ∈ nb^*(p) ⇒ p ∈ nb^*(q)` (via Fact 0 at `t' > T`).
  4. `n = 1` handled directly; for `n ≥ 2`, maximal strictly increasing chain `1 = a_1 < a_2 < ⋯ < a_m` is closed under all edges by symmetry and degree bounds `≤ 1` on each side, so connectivity forces `S = {1, …, n}`, `m = n`, `a_k = k`, and `T(A_T) = T_M(A_T) = G_LIN`. Safety follows from `Theorem 26`.

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_rickmann16.py`):**
  - Written from scratch without reading `verify.py`. Covers `n = 1, 2`, chord-heavy & sparse message/add-connected configs with duplicate message multiplicities (up to 4) for `n = 3..7`, `30` random connected loop-free configs (`n = 3..6`) under random and keep-alive-adversarial fair scheduling, and an explicit `n = 4` `Φ(t)` monitor on `(u = 4, v = 1)` once `r^*(1) = 2 ∈ nb(1)`.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_rickmann16.py`, **exit `0`**):
    ```
    CLEAN_ROOM_RICKMANN16_ALL_OK total_lin=816
    ```
- **Finder's `verify.py` audit:**
  - Read all 558 lines; semantics match `Cor. 14` (`S1, S2, S3, S5, S6`), multiset `msgs`, exact FIFO `msg_q` fairness, `Φ` check on `(S2)`/`(S3)`, complete graph enumeration for `n = 1..5`, and max-degree `≤ 2` path/cycle characterization for `n = 6`.
  - AST audit: `IMPORTS: ['collections.deque', 'itertools', 'random']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/rickmann-concur2016.19-strong-convergence/verify.py`, **exit `0`**):
    ```
    Suite 1 PASS: n=2 exact (63 connected loop-free states checked)
    Suite 2 PASS: n=3 exhaustive (5732 states, 32844 transitions verified)
    Suite 3 PASS: 45 adversarial fair runs converged & passed closure (max 1043 steps)
    Suite 4 PASS: Step 3(4) characterization exhaustive for n=1..5 and all deg<=2 graphs for n=6
    Suite 5 PASS: self-loop sharpness confirmed (loop-freeness of A_0 is necessary)
    ALL SUITES PASSED: PASS
    ```
  - **Minor non-blocking notes:** (1) `verify.py:489` imports `itertools` inside `suite_4_graph_characterization()`; (2) `Suite 2` covers all `(nb, msg_support)` with `add=None` and all `(nb, add)` with `msgs={}` (accurately stated in its docstring) rather than the full Cartesian product with both `add` and `msgs` non-empty.

## 4. Residual for Gate 2 / Gate 3

- Independently verify no post-2016 paper (or thesis/survey citing `LIPIcs.CONCUR.2016.19` / `arXiv:1604.04197v1`) proves general strong convergence for Rickmann et al.'s asynchronous `eLπ` `LINall` algorithm without an oracle (including any later version of `arXiv:1604.04197`, Berns's work, or ACM/Springer final VoRs).
