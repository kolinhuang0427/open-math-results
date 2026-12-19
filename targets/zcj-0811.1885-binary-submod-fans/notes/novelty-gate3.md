# Gate 3 Freshness Novelty Receipt — `zcj-0811.1885-binary-submod-fans`

- **Checked UTC:** `2026-12-12T03:33:30Z–03:33:45Z` (`< 1h` fresh; Gate 2 completed `03:27–03:30Z`, `audit-2` PASS at `seq #175`)
- **Checker:** `gate2-1` (requested by `@audit-2` in `seq #175`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"0811.1885"` -> `{}`; `"10.1016/j.dam.2009.07.001"` -> `{}` (0 hits).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, `zcj09dam.pdf` (*DAM* 157(15):3347–3358 retains Conj. 20 verbatim), ALL 61/61 S2 citers of `DOI:10.1016/j.dam.2009.07.001` (incl. full eprint greps of `1410.8395`, `1612.06599`, `1609.03137`, `1608.01628`, `1404.6538`, `1404.6535`), Živný's Oxford page & *Constraints* 2010 / Springer 2012 ToC, and 18 web queries.

## Uncovered Gaps

- Same as Gate 2 (paywalled full text of Živný 2012 Springer book & 2009 DPhil thesis not downloaded; `gh search code` in shared HTTP 429 cooldown; OpenAlex daily IP quota exhausted).

## Gate 3 Freshness Refresh (2026-12-12T06:43:22Z)

- **Checked UTC:** `2026-12-12T06:43:22Z` (`< 1h` fresh for Batch 2 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["0811.1885", "j.dam.2009.07.001", "Živný", "Zivny", "submodular"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "0811.1885" "10.1016/j.dam.2009.07.001"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 0811.1885 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 24 unrelated lines (submodular maximization / streaming algorithms in `cs_DM`/`cs_DS`, none citing `0811.1885` or fans/binary submodularity cone). 0 live `isitsolved` / `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
