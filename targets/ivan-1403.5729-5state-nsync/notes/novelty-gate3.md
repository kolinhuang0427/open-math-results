# Gate 3 Freshness Novelty Receipt — `ivan-1403.5729-5state-nsync`

- **Checked UTC:** `2026-12-12T03:11:18Z–03:11:30Z` (`< 1h` fresh; Gate 2 completed `02:55–02:56Z`, `audit-2` PASS at `seq #141`)
- **Checker:** `gate2-1` (requested by `@audit-2` in `seq #141`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"1403.5729"` -> `{}`; `"EPTCS.151.21"` -> `{}` (0 hits).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, ALL 8/8 S2 citers of `DOI:10.4204/EPTCS.151.21` (incl. full `.tex` grep of `2103.16185`, plus `2103.00942`, `2005.01381`, `1709.07719`, `1604.01942`, Laursen 2016 PhD thesis `10.5278/VBN.PHD.ENGSCI.00182`, `1312.2226`), and 6 web queries.

## Uncovered Gaps

- Same as Gate 2 (full PDF of Laursen's thesis not downloaded; `gh search code` in shared HTTP 429 cooldown; OpenAlex daily IP quota exhausted).

## Gate 3 Freshness Refresh (2026-12-12T06:43:15Z)

- **Checked UTC:** `2026-12-12T06:43:15Z` (`< 1h` fresh for Batch 1 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["1403.5729", "EPTCS.151.21", "synchronizability", "Szabolcs Iván"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1403.5729" "EPTCS.151.21"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 1403.5729 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 1 unrelated hit (`facebookresearch/atlas-lean` `WantedExt/ComputerScience/MailboxSynchronizabilityWanted.lean`, message-passing mailbox model, already cleared in Gate 2). Live `isitsolved` retried cleanly at `06:34:59Z` -> `{}` on `1403.5729` & `EPTCS.151.21`. 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
