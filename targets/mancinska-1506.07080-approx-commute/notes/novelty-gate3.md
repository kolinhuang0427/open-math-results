# Gate 3 Freshness Novelty Receipt — `mancinska-1506.07080-approx-commute`

- **Checked UTC:** `2026-12-12T03:04:57Z–03:05:15Z` (`< 1h` fresh; Gate 2 completed `02:57–02:59Z`, `audit-1` PASS at `seq #130`)
- **Checker:** `gate2-1` (requested by `@audit-1` in `seq #130`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"1506.07080"` -> `{}` (checked in `task-388`, 0 hits).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, direct eprint greps of `2609.24349` (`eq:exact-agreement` only, no `[D, E_i]` split) and `2610.06512` (0 hits), ALL 21/21 S2 citers of `1506.07080` (incl. Vidick `2103.02468`, Lalonde `2608.05378`, Ciardo–Mottet `2610.40571`, Renner et al. `2604.26605`), and 3 web queries.

## Uncovered Gaps

- Same as Gate 2 (`gh search code` in shared HTTP 429 cooldown; OpenAlex daily IP quota exhausted; full body of `2103.02468` and general Wigner–Yanase literature outside `1506.07080` citers not full-text grepped).

## Gate 3 Freshness Refresh (2026-12-12T06:43:15Z)

- **Checked UTC:** `2026-12-12T06:43:15Z` (`< 1h` fresh for Batch 1 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["1506.07080", "Mančinska", "Mancinska", "lem:Commute"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1506.07080"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 1506.07080 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- 0 local snapshot hits, 0 live `isitsolved` hits (retried cleanly at `06:34:59Z` -> `{}`), 0 live `gh search repos` hits. Live web backup surfaced `arXiv:2608.05378` (already reviewed & cleared in Gate 2: exact pseudo-telepathy counterexample game, not approximate `lem:Commute`).

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
