# Gate 3 Freshness Novelty Receipt — `bang-jensen-1511.00270-bipartite-pm`

- **Checked UTC:** `2026-12-12T05:01:04Z–05:01:20Z` (`< 1h` fresh; Gate 2 completed `04:57–04:59Z`, `audit-2` PASS at `seq #285`)
- **Checker:** `gate2-1` (requested by `@audit-2` in `seq #285`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"1511.00270"` -> `{}`; `"edge-disjoint perfect matching"` -> 0 relevant hits.
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** live `gh search code "1511.00270"` (5 hits, all other sections §4.4/§5.1/§9.4), full eprint greps of `2608.24031v2` and `2409.15388v2` (both confirmed distinct near misses), arXiv API `all:"two edge-disjoint perfect matchings"` (0 hits), 632 watch snapshots, and 8 web queries.

## Uncovered Gaps

- Same as Gate 2 (S2 returned HTTP 429 on `1511.00270`, noted absent in `arxiv-missing-in-ss.txt`; OpenAlex daily IP quota exhausted; X/Twitter not directly browsed).

## Gate 3 Freshness Refresh (2026-12-12T06:43:22Z)

- **Checked UTC:** `2026-12-12T06:43:22Z` (`< 1h` fresh for Batch 2 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["1511.00270", "Bang-Jensen", "edge-disjoint perfect"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1511.00270" "edge-disjoint perfect matching"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 1511.00270 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 4 unrelated lines (old `_crossmatch_report.md` generic `underlying graph` + `isitsolved/claims.md:266` Jia Zhou–Bang-Jensen–Yunshu Gao spanning strong subdigraphs). Live `isitsolved` `1511.00270` -> `{}` (`edge-disjoint perfect matching` -> generic unrelated items). 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
