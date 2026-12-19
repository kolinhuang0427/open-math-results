# Independent Verification Report (`check-1`) — `volkov-2508.15655-binary-eulerian-even`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T00:11Z`
- **Primary sources inspected:**
  - Szykuła & Vorel, `arXiv:1604.02879v2` (`tools/.arxiv_cache/eprint/1604.02879/eulerian-arxiv.tex`, L508–513).
  - Volkov, `arXiv:2508.15655v4` (`tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, §2 Item `A6`, L401–418).
- **Verdict:** **PASS** (Eulerianness, strong connectivity, Lemmas 1–3, exact potential sum `D_n = 8k^2 - 3 = (n^2 - 6)/2 = ⌊(n^2 - 5)/2⌋`, backward stage factorization `V_k`, reversal `V_k^R = w_k`, forward reset `δ(Q, w_k) = {1}`, and exact backward BFS on `n = 8, 12, 16, 20` all pass with zero floats and zero `/`). Two tiny non-blocking editorial nits listed in Section 3.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Conjecture `(n^2 - 5)/2` for binary Eulerian | `1604.02879v2` L510–513 | Exact verbatim match | Unnumbered `\begin{conjecture}` in arXiv v2; numbered Conjecture 19 in published DLT 2016 (cited by Volkov L414). |
| Exhaustive check `n ∈ {5,7,8,9,11}` vs `{6,10}` | `1604.02879v2` L508 | Exact verbatim match | Confirms `n = 8` attains `(n^2-5)/2` (floor `= 29`). |
| Volkov Item `A6` | `2508.15655v4` L416 | Exact verbatim match | Notes Gusev (2011) `(n^2 - 3n + 4)/2` as best published lower bound (beaten here by `(3n - 10)/2` for all `n = 4k >= 8`). |
| Scope caveats | `TARGET.md` L52 | Explicitly disclosed | General upper bound `⌊(n^2-5)/2⌋` and `n ≡ 2 (mod 4)` remain open. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/volkov-2508.15655-binary-eulerian-even/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` arithmetic).
- **Command:** `.venv/bin/python -B -W error -u targets/volkov-2508.15655-binary-eulerian-even/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; eulerian_sc=k2..15, lem1=k2..7, lem2_3=k2..12, wk_stages=k2..20(n=8..80), exact_bfs={8: 29, 12: 69, 16: 125, 20: 197}, gusev_gap=k2..50
  ```
- Verified:
  1. **Eulerianness, strong connectivity, `ba` and `(ba)^2` formulas:** `k = 2..15` (`n = 8..60`).
  2. **Lemma 1 (cyclic-interval preimage closure):** All `2n(n - 1)` transitions for `k = 2..7` (`n = 8..28`).
  3. **Lemma 2 (bijection, `1`-Lipschitz `p_m`, parity rule, fixed endpoints, closed-form portal positions):** `k = 2..12` (`n = 8..48`), including wrap-around `k = 2, m = 3`.
  4. **Lemma 3 (`1`-Lipschitz potential `φ`, `D_n = 8k^2 - 3 = (n^2 - 6)/2 = ⌊(n^2 - 5)/2⌋`):** All `2n(n - 1)` transitions (incl. `m = 1, 2, 2k, 2k+1, n-1`, far doors, and down-transitions) for `k = 2..12`.
  5. **Section 5 (`v_2..v_{4k-1}`, `V_k^R = w_k`, `|w_k| = 8k^2 - 3`, backward `{1} -> Q`, forward `Q -> {1}`):** `k = 2..20` (`n = 8..80`).
  6. **Independent full backward power-automaton BFS:** Exact `rt(M_{4k}) = {8: 29, 12: 69, 16: 125, 20: 197}`.
  7. **Strict Gusev (2011) gap `(3n - 10)/2 > 0`:** `k = 2..50`.

## 3. Minor Non-Blocking Editorial Nits

1. **`PROOF.md` L186:** Parenthetical `"(or Q for j = k)"` is a typo — at `j = k` (`m = 2k`), `v_{2k}` exits `y_{2k}` to `B_{2k+1}` (correctly stated on L160 and L206; only `v_{4k-1}` reaches `Q`).
2. **`TARGET.md` L27:** Note that Conjecture 19 numbering is from the published DLT 2016 version (arXiv `1604.02879v2` L510 is unnumbered `\begin{conjecture}`).
