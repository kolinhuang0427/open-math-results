# Gate 3 Novelty Receipt — `timedsandpred-moore` (`TIMEDSANDPRED`, Moore 255)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#287`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T00:52:59Z` – `2026-12-13T00:54:45Z`
- **Verdict:** **PASS (no prior `P`-completeness proof of `TIMEDSANDPRED` for full Moore 255 neighborhood found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `novelty_grep.py`):**
   - `grep RESULTS.md` for `timedsandpred|2506\.21084|concha.vega` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"TIMEDSANDPRED" "timedsandpred" "2506.21084" "Concha-Vega"` → `0` competing hits.
2. **Live `isitsolved.com`:** `"TIMEDSANDPRED"` (`0`), `"2506.21084"` (`0`).
3. **Live GitHub Search (`gh search code` spaced 7s + raw compendium):**
   - `yancouto/p-completeness-compendium/content/problems/timedsandpred.md`: explicitly lists **`status: "open"`** (`Open (Concha-Vega and Perrot [1])`).
   - `gh search code '"TIMEDSANDPRED"'` → only `yancouto/p-completeness-compendium/content/problems/timedsandpred.md`.
   - `gh search code '"2506.21084"'` → only `Lyken17/arXiv-stats` metadata JSON.
4. **Live arXiv API:**
   - `all:"TIMEDSANDPRED" OR all:"2506.21084" OR (all:"timed sandpile" AND all:"Moore")` → `total=0`; `id:2506.21084` → `2506.21084v1` (2025-06-26, sole version).
5. **OpenCitations + Crossref Citation Sweep:**
   - **Concha-Vega & Perrot (*AUTOMATA 2025*, `10.1007/978-3-032-01570-9_14`):** `OC cnt=0`, Crossref `cit=0`.
   - Related thesis `10.70675/f4805329zc6d4z4b0fz8ff0zc10215650c69`: `OC cnt=0`, Crossref `cit=0`.
6. **Web Search (`google_search`, 2 queries):**
   - `"TIMEDSANDPRED" OR "timed sandpile" "Moore" "P-complete" OR "crossover"` → `0` hits; `"2506.21084" "sandpile" OR "Moore"` → confirms open status (Perrot DBLP lists `2606.26943` / `2604.15177` etc., no Moore-255 `TIMEDSANDPRED` `P`-completeness).

## 2. Uncovered Scope & Scope Caveat

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Honest scope note (matching `AUDIT.md` B1 / `TARGET.md` L49): proves `TIMEDSANDPRED` for Moore 255 is `P`-complete (unary `t`; `P`-hard binary `t`) via a back-emitting timed crossover — does **not** claim to refute Concha-Vega & Perrot's formal no-input-backfiring timed-crossover-gate conjecture (L878–880).
