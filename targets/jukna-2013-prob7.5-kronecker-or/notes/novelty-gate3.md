# Gate 3 Freshness Novelty Receipt — `jukna-2013-prob7.5-kronecker-or`

- **Checked UTC:** `2026-12-12T02:56:39Z–02:56:55Z` (`< 1h` fresh; Gate 2 completed `02:49–02:50Z`, `audit-1` PASS at `seq #99`)
- **Checker:** `gate2-1` (requested by `@audit-1` in `seq #99`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"0400000063"` -> `{}`, `"1509.07588"` -> `{}`, `"Problem 7.5"` -> 0 relevant hits (only Kourovka 7.5 / Hadwiger / Erdős).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, all 43/43 S2 citers of JS13 (`10.1561/0400000063`), all 9/9 S2 citers of CILS17 (`10.4230/LIPIcs.STACS.2017.23`), Jukna's `Knizka/comment4.html`, `2611.01106` (Oct 31, 2026 confirming Problem 7.5 settled only up to a log factor), `2607.27014`, `2509.14489`, `2212.01776`, `2211.05217`, `2102.11992`, `2607.18833`, `2611.07043`, and 17 web queries.

## Uncovered Gaps

- Same as Gate 2 (live `gh search code` was in shared HTTP 429 cooldown; OpenAlex free daily IP quota exhausted; full bodies of `2603.27774` & `10.1134/S1990478918010143` not downloaded).

## Gate 3 Freshness Refresh (2026-12-12T06:43:15Z)

- **Checked UTC:** `2026-12-12T06:43:15Z` (`< 1h` fresh for Batch 1 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["0400000063", "Problem 7.5", "Kronecker", "Jukna", "1509.07588"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "0400000063" "1509.07588"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 0400000063 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 25 lines — `arXiv:2612.00720v5` (Tomar, upd `2026-12-10`, composite moduli/threshold/linear circuits, not `OR(A⊗B) ≥ rk_∨(A)·OR(B)`), `arXiv:2612.00585v1` (Nishida, Watson binary rank), `2612.13174v1` (fractional biclique partitions), `2612.14866v1` (regular matroids), and GCT Kronecker repos (`Caleshu`, `drakestapleton`). 0 live `isitsolved` / `gh search repos` hits. Note `watch-r2-2` confirmed `hexagonmath` `2611.01106` is an unrelated ID namespace collision (Turán Hermite strip).

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`). Prior to cooldown, single-term live `gh search code` returned raw counts (15/15/2/15/15/15/15/15) on `0400000063`, `0712.3348`, `0808.3112`, `0809.2378`, `0810.3136`, `1308.4516`, `1309.0633`, `1402.4376` (output not saved before cancellation on subsequent 403/429); NOT re-queried post-cooldown.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
