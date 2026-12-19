# Gate 3 Final Novelty Receipt — `kullmann-tr07-055-conj83-matching-lean`

- **Checked UTC:** `2026-12-12T02:24:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior counterexamples to Kullmann `TR07-055 Rev. 1` Conj. 8.3 / `1103.3693v1` Conj. 2.7.3 across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T02:18:15Z`, `S2=19/19` on `FI-2011-428` & `1103.3693`, `S2=24/24` on `FI-2011-429`, 4 full HTML scans, `ECCC 2026`, 7 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, 0 blocking defects, l. 36 editorial note applied, board #439/#444).

## Fresh Gate 3 Verification Checks (`2026-12-12T02:23Z–02:24Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 404/454 files scanned to limit):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-055" "1103.3693" "FI-2011-428" "FI-2011-429" "matching lean" "Kullmann" --max-per-file 5 --max-total 10`
   - Result: `0` relevant hits (`plasma-ai/erdos` formalizes `Lem 1.8.7/1.9.4/1.9.9`, unrelated to Conj. 2.7.3; `DBC^-` arXiv hit unrelated).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Retried after transient HTTP `500` -> `"TR07-055"` `counts={}`; `"Kullmann"` -> only unrelated `1310.5746` (`IIS-C-2998`/`3492`).
3. **Live `ECCC 2026` & `OC` Counts (`task-1065`):** `ECCC 2026`: `Kullmann=0, TR07-055=0, 1103.3693=0, matching lean=0`; `OC`: `10.3233/FI-2011-428 n=8`, `10.3233/FI-2011-429 n=12`.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):**
   - `all:"matching lean" OR (au:Kullmann AND all:"distance matrix")` -> `total_results=1` (unrelated `2604.17229v1` Yanasse).
5. **Live GitHub (`gh search code "FI-2011-429"`):** `0` hits.
6. **Fresh Web Search (`google_search`, 2 queries):**
   - `"Kullmann" "matching lean" "distance matrix" OR "K_{2,3}"`, `"TR07-055" "Conj" OR "Conjecture 8.3" OR "2.7.3" "counterexample" OR "false"` -> `0` prior counterexamples.

## Uncovered Gaps (Carried from Gate 2)

- Paywalled `FI-2011-429` PDF, unpublished ref `[62]` (*"In preparation, 2011"*), and older `FI-2011-429` citer bodies remain unread in full.
- X/Twitter not directly browsed (web search only).
