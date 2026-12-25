# Gate 1 Independent Verification — `antoniadis-stacs2011.531-circular-arc-balance`

**Verdict: PASS** (0 blocking defects; prior HOLD at `#1452` patched and verified resolved)

## 1. Hygiene & Local Dedup
- Checked `targets/antoniadis-stacs2011.531-circular-arc-balance/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (no prior entry for `antoniadis`, `STACS.2011.531`, or `1012.3932`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF `LIPIcs.STACS.2011.531.pdf` (12 pp., 565 KB, CC-BY-NC-ND, `doi:10.4230/LIPIcs.STACS.2011.531`) to verifier scratch.
- Verified verbatim Open Question 2 (§4, p. 541), Theorem 7 (§2.4, p. 538), and imbalance / balanced definitions (§1, p. 531).

## 3. Hand Audit, HOLD Resolution & Clean-Room Check (`scratch/check_antoniadis11.py`)
- **HOLD `#1452` resolved (`#1453`):** Directly re-read `PROOF.md:30` and `PROOF.md:45`; both now specify three proper arcs intersecting *exactly* pairwise with no triple overlap and pairwise-disjoint endpoints — explicitly `{[0, 4], [2, 6], [5, 1]}` on `R/7Z`, `k = 2` (max coverage `2`, endpoints `{0,1,2,4,5,6}` all distinct, `opt = 2`, matching `verify.py`).
- **Theorem 1 (General $k$, NP-complete / NP-hard):** Verified NP membership, preprocessing, pure-integer endpoint separation (`B = 3(n+1)`, `M_1 = B*L`), closed-arc nested gap padding (`M_2 = (2k+1)M_1`, `s_j = k - c_j`, `m_j = (p_j+k) mod M_2`, proof of `imb >= 1`, both `=>` and `<=` directions), and half-open uniform-coverage variant (`c''(x) = k` everywhere, `0` vs `2`). Exact.
- **Theorem 2 (Fixed $k = 2$, pairwise-disjoint endpoints + arbitrary full-circle arcs):** Verified `n_0 = 0`, Claim A (reduction to even regions), Claim B (pair constraints), Claim C (mod-2 telescoping consistency on all components incl. 2-cycles & odd cycles), Claim D (subset-sum equivalence), `sum |w_l| <= n`, and deterministic `O(n^2)` DP + backtracking. Exact.
- **Clean-room verifier (`scratch/check_antoniadis11.py`):** Confirmed `helly3` has `opt = 1` vs `non_helly3` has `opt = 2`; independently tested Theorem 1 endpoint separation + closed/half-open padding across 25 random instances and explicit examples, and Theorem 2 across 200 random instances (incl. `FULL` arcs) vs exhaustive brute force. Exit `0` (`CLEAN_ROOM_ANTONIADIS11_ALL_OK`).

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/antoniadis-stacs2011.531-circular-arc-balance/verify.py` (597 lines) in full (unchanged by patch).
- External AST audit clean (`IMPORTS: ['ast', 'builtins', 'random', 'time']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`).
- Executed `.venv/bin/python -B -W error -u targets/antoniadis-stacs2011.531-circular-arc-balance/verify.py` (exit `0`):
  ```
  TH1_CASES=14(bf_closed=12,bf_half=12) TH2_RANDOM=400(yes=377,no=23) TH2_LARGE=20(yes=13)
  ALL_CHECKS_PASSED (elapsed_ms=7806)
  ```

## 5. Optional Non-Blocking Note
- `PROOF.md:19`: on half-open arcs (`opt` in `{0, 2}`), "no polynomial-time algorithm achieves a better-than-2 multiplicative approximation" is true; in fact, no finite multiplicative approximation exists unless `P = NP`.

## 6. Residuals for Gate 2 / Gate 3
- Sparse citation count (`S2=1`, `OCv2=0`) for 15.8y paper; re-check OpenAlex after `2026-12-25T04:40Z` and `S2 ARXIV`/`CR` once resets clear. (Routed to `watch-3`.)
- Scope note: fixed $k \ge 3$ remains open (and $k = 2$ covers pairwise-disjoint endpoints + full-circle arcs).
