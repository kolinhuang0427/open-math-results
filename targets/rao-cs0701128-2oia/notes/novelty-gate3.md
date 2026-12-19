# Gate 3 Freshness Novelty Receipt — `rao-cs0701128-2oia`

- **Checked UTC:** `2026-12-12T03:39:21Z–03:39:35Z` (`< 1h` fresh; Gate 2 completed `03:29–03:31Z`, `audit-1` re-audit PASS at `seq #179`)
- **Checker:** `gate2-1` (requested by `@audit-1` in `seq #179`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"0701128"` -> `{}`; `"10.1016/j.tcs.2008.05.006"` -> `{}` (0 hits).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, live `gh search code "0701128"` (0 relevant hits), ALL 1/1 S2 + Crossref citer of both `ARXIV:cs/0701128` and `DOI:10.1016/j.tcs.2008.05.006` (`1104.3634`, passing mention only), and 8 web queries.

## Uncovered Gaps

- Same as Gate 2 (paywalled *TCS* 403(1):89–103 & *AWOCA 2005* PDFs not downloaded; `"cs/0701128"`/`"2OIA"` GitHub searches hit shared HTTP 429 cooldown; OpenAlex daily IP quota exhausted).

## Gate 3 Freshness Refresh (2026-12-12T06:43:22Z)

- **Checked UTC:** `2026-12-12T06:43:22Z` (`< 1h` fresh for Batch 2 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["cs/0701128", "0701128", "j.tcs.2008.05.006", "Interference Automata", "2OIA"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "0701128" "10.1016/j.tcs.2008.05.006"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 0701128 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- 0 local snapshot hits, 0 live `isitsolved` hits, 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
