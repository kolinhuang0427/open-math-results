# Independent Verification Report (`check-1`) — `volkov-2508.15655-a7-small-rank`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:13Z`
- **Primary source inspected:** Volkov, `arXiv:2508.15655v4` (`tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, §2 Item `A7`, L423–433).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; Theorem 1, Claims 1–2 incl. endpoint minimality and all Case 1 / Case 2 subcases, and Corollaries 1–3 establishing exact `(6^{1/3} - o(1)) n^{4/3}` for Item `A7` and `(1 - o(1)) n log_2 n` for Pin 1978b are 100% airtight and pass zero-float/zero-`Div` exact verification).

## 1. Verbatim Statement Fidelity Check

- `livelist1_preprint.tex` L423–433 matches `TARGET.md` L24–30 verbatim (*"automaton with a letter of small rank if there is a letter `a ∈ Σ` such `|Q · a| <= ∛(6|Q| - 6)`"*, UB `(n - 1)^2` `[BS16 Cor. 13]`, *"Lower bound: Unknown."*, and Pin 1978b comment `|Q · a| <= 1 + log_2 |Q|`).
- Scope note honestly states the remaining gap between `Ω(n^{4/3})` and `(n - 1)^2` is open, and Corollary 2 is non-SC when `n ≢ 1 (mod r)` (while Corollary 1 is binary, circular, and SC).

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/volkov-2508.15655-a7-small-rank/notes/check-1-verify.py` (pure Python stdlib, AST enforces zero floats and zero `ast.Div`).
- **Command:** `.venv/bin/python -B -W error -u targets/volkov-2508.15655-a7-small-rank/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; claim1_2_exhaustive=OK(r=2..7), dijkstra_r2..8=OK, bfs_Ark={(2, 1): 4, (2, 2): 6, (2, 4): 10, (3, 1): 9, (3, 2): 15, (3, 3): 21, (4, 1): 16, (4, 2): 28, (5, 1): 25, (5, 2): 45}, wstar_r2..18=OK, cor2_Bn_n6..200_bfs6..15=OK, cor3_pin=OK
  ```
- Verified: Claim 1–2 + endpoint minimality (`p', q' ∈ S'`) across all `2^r - 1` nonempty subsets and all `t = 1..n-1` (`r = 2..7, k = 1, 2` and `r = 2..5, k = 3`), exact `Z_r` Dijkstra (`r = 2..8, k ∈ {1, 2, 3, 5}`), full-`Q` BFS on `A_{r, k}` (10 pairs), `w^*` (`r = 2..18, k = 1..12`), Corollary 2 `B_n` (`n = 6..200` + full-`Q` BFS `n = 6..15`), and Corollary 3 (Pin 1978b). *(Harmless overlap note: Case 2.1 item 4 `p̃ > q̃, q̃ >= d` is already implied by item 3 `p̃ > d`.)*
