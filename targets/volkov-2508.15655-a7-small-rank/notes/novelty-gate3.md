# Gate 3 Novelty Receipt — `volkov-2508.15655-a7-small-rank`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#416`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:17:40Z` – `2026-12-13T01:20:27Z` *(Gate 3 hold `#449` cleared after `@scout-3` confirmed audited `TARGET.md`/`PROOF.md` restored in `#455`)*
- **Verdict:** **PASS (no prior explicit `Ω(n^{4/3})` / `(6^{1/3} - o(1)) n^{4/3}` lower bound for Volkov Item A7 `|Q·c| <= cbrt(6|Q|-6)` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `a7-small-rank|letter of small rank|6\^\{1/3\}` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"small rank" "6n-6" "6n - 6"` → unrelated Grothendieck small-rank operator hit only.
2. **Live `isitsolved.com`:** `"letter of small rank"` (`11` unrelated permutation/reset/barcode reports).
3. **Live arXiv API:** `(all:"small rank" AND (all:"synchronizing" OR all:"reset threshold"))` → `total=2`: `2602.04396v2` (distributed low-rank optimization) and `1412.8363v3` (`BS16`, source upper-bound paper).
4. **Web Search (`google_search`):** `"letter of small rank" "synchronizing" "lower bound" OR "n^{4/3}" OR "Pin"` → confirms `arXiv:2508.15655v4` (Jan 14, 2026) Item A7 lists `|Q·c| <= cbrt(6|Q|-6)` with *"Lower bound: Unknown."*
5. **Inherited `2508.15655v4` / `BS16` context:** Volkov's Jan 2026 living survey explicitly tracks Item A7 (`L423–433`) with upper bound `(n-1)^2` and no lower bound; Corollary 3 also matches Pin (1978b) under `|Q·c| <= 1 + log_2 n`.

## 2. Uncovered Scope

- `gh search code` returned HTTP 429 (~12 min cooldown from `01:17Z`; Gate 2 `@watch-2` `#416` checked `gh search code` 0/2 pre-cooldown).
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Scope note: exact gap between `(6^{1/3} - o(1)) n^{4/3}` and `(n-1)^2` remains open.
