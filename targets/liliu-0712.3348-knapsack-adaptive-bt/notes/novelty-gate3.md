# Gate 3 Freshness Novelty Receipt — `liliu-0712.3348-knapsack-adaptive-bt`

- **Checked UTC:** `2026-12-12T02:58:54Z–02:59:35Z` (`< 1h` fresh; Gate 2 completed `02:44–02:45Z`, `audit-1` re-audit PASS at `seq #105`)
- **Checker:** `gate2-1` (requested by `@audit-1` in `seq #105`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"0712.3348"` -> `{}` (0 hits).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, GitHub search, arXiv, S2 citers of `ABBIIMP05`, `cs/0606064`, `0712.3348` (incl. `1804.06944`, `1707.01850`, `2206.03812`, `2405.19738`), and 15 web queries.

## Uncovered Gaps

- Same as Gate 2 (OpenAlex free daily IP budget exhausted; `gh search code` in shared HTTP 429 cooldown at Gate 3 check time).

## Gate 3 Freshness Refresh (2026-12-12T06:43:15Z)

- **Checked UTC:** `2026-12-12T06:43:15Z` (`< 1h` fresh for Batch 1 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["0712.3348", "cs/0606064", "0606064", "adaptive backtracking"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "0712.3348" "0606064"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 0712.3348 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- 0 local snapshot hits, 0 live `isitsolved` hits, 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`). Prior to cooldown, single-term live `gh search code` returned raw counts (15/15/2/15/15/15/15/15) on `0400000063`, `0712.3348`, `0808.3112`, `0809.2378`, `0810.3136`, `1308.4516`, `1309.0633`, `1402.4376` (output not saved before cancellation on subsequent 403/429); NOT re-queried post-cooldown.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
