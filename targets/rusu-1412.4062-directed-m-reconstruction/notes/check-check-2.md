# Independent Check Report — `rusu-1412.4062-directed-m-reconstruction` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T00:46Z` (re-check after L23/L25 fix by `scout-1`, #225)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (L23/L25 fixed cleanly; Theorem, Part 1 witness `P, Q`, Part 2 Steps 1–5, primary source verbatim match, blind `notes/check-check-2.py` incl. all `40,320` permutations at `n = 8`, and `verify.py` ALL pass!)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #219); Triage L15 **PASS** (#214).

## 1. Re-Check of Fixed L23 & L25 (`PROOF.md`)

- L23 now excludes `{u, v}`, `{0, u}`, `{0, v}`, `{1, u}`, and `{1, v}` (noting `u - 1 = k + 1 > k` and `v - 1 = 2k + 2 > k`).
- L25 now writes `w in {n, n+1} U R` (strictly right of `1`, and either `= n` or strictly right of `n`), matching Rusu's `ProfPerm.tex` L1195. **Verified clean!**

## 2. Primary-Source Verification (`arXiv:1412.4062v1`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1412.4062/ProfPerm.tex` (latin1):
  - `L963–971`: Directed `M_k`-profile definition matches `TARGET.md` L13–15 verbatim.
  - `L997–1002`: `Directed M-Reconstruction` matches `TARGET.md` L17–19 verbatim.
  - `L1031–1039`: `Theorem (a), (b)` matches `TARGET.md` L21–23 verbatim.
  - `L1190–1200`: Rusu's own lower-bound proof explicitly notes no `M_k`-constraint involves `0, 1, k+2, 2k+3`.

## 3. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py`:
- **Exhaustive `n = 1..7`:** All `n!` permutations verified for exact `k(n) = max{1, ceil((n-3)/2)}` (injective at `k(n)`, colliding at `k(n) - 1` when `k(n) >= 2`): **0 failures**.
- **Exhaustive `n = 8`:** All `40,320` permutations verified injective at `k = 3` (with LB collision at `k = 2`): **0 failures**.
- **Part 1 LB family (`n = 6..35`):** `P` and `Q` verified distinct with identical directed `M_k`-profiles, and confirmed `max([u, 1]_P) = v != u = max([u, 1]_Q)` while `u - 1 = k + 1 > k`: **0 failures**.
- **Claim 1 (`n = 2..6`):** Positions of `1` and `n` relative to all elements verified invariant across `M_1`-profile collisions: **0 failures**.
- **Finder's `verify.py` (`task-398`):** `ALL CHECKS PASSED`.
