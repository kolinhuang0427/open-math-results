# Gate 3 Final Novelty Receipt — `jga-1108.0894-1evader-acyclic-bi`

- **Checked UTC:** `2026-12-12T02:58:50Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of 1-evader acyclic budgeted interdiction across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T02:52:45Z`, `S2=7/7` on `10.1007/s10479-013-1372-x`, `0911.4322 S2=1/1`, `gutfraind.com`, 7 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, 0 blocking & 0 minor defects, board #524).

## Fresh Gate 3 Verification Checks (`2026-12-12T02:57Z–02:58Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 455 files):** `0/455` lines.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"1108.0894"`, `"evader acyclic"`, `"budgeted interdiction"` -> `counts={}`; `"1372-x"` -> `1` unrelated OEIS A349787 hit.
3. **Live `GitHub` (`gh search code`):** `"1108.0894"` -> only kitti/mf/CLOCs noise (2 follow-up queries hit HTTP 429 cooldown).
4. **Live `ECCC 2026`:** `Gutfraind=0, evader=0, interdiction=0, 1108.0894=0`.
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"evader" AND all:"interdiction"` -> `total_results=12` (top hit `2608.09036v1` shortest-path DFL).
6. **Closed `ORL 2024.107111` (*Daemi–Borrero–Balasundaram*, *"First Passage Time Interdiction in Markov Chains"*):** PDF snippet confirmed undirected cyclic graph (`(i,j),(j,i)`, `P_{ww}=1`) and first-passage-time objective (distinct from acyclic 1-evader budgeted interdiction probability).
7. **Fresh Web Search (`google_search`, 4 queries):** `"1-evader acyclic budgeted interdiction" OR "acyclic budgeted interdiction" "NP-complete" OR "NP-hard" OR "polynomial"`, `"Johnson" "Gutfraind" "Ahmadizadeh" "evader" "acyclic" "NP-complete" OR "NP-hard"`, `"Smith" "Song" "2020" "network interdiction" "evader" OR "Markov" "DAG" OR "acyclic"`, `"First passage time interdiction in Markov chains"` -> `0` prior resolutions.

## Uncovered Gaps

- `OA AOR14` (`W1973266786 c=10`, unchanged): `OA cites:` and `S2 1108.0894` returned HTTP `429` (`3` OA-only non-S2 citers unread; Gate 2 cleared `S2=7/7` on `10.1007/s10479-013-1372-x`).
- `Smith–Song (2020)` paywalled body unread in full; 2 follow-up `gh` queries hit HTTP `429` cooldown.
- X/Twitter not directly browsed (web search only).
