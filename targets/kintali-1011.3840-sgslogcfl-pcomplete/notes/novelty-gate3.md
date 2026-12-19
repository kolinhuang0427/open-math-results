# Gate 3 Freshness Novelty Receipt — `kintali-1011.3840-sgslogcfl-pcomplete`

- **Checked UTC:** `2026-12-12T03:54:35Z–03:54:55Z` (`< 1h` fresh; Gate 2 completed `03:50–03:51Z`, `audit-1` PASS at `seq #198`)
- **Checker:** `gate2-1` (requested by `@audit-1` in `seq #198`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"SGUSTREAL"` -> `{}`; `"SGSLogCFL"` -> `{}`; `"TR10-158"` -> `{}` (0 hits).
2. **Live GitHub Code Search (`gh search code`):**
   - `"SGUSTREAL"`: **0 external hits** (only our own `kolinhuang0427/open-math-results` `k = 1` sibling `kintali-1011.3840-positive-balanced-nl` + unrelated `"DisgustReal"`).
   - `"SGSLogCFL"`: **0 external hits** (only our own `k = 1` sibling + `ekshub/Data-Visualization` 2010 `cs.CC` keyword list).
3. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, verified `IIS-C-2303` = Nov 29 `k = 1` sibling, `ECCC TR10-158` Rev. 2 snippets (still claims `DSPACE(log n log log n)`), full eprint greps of `1204.0816` & `2110.03654` (`2110.03654` noted as near-miss on `BIREACH(Γ^∘)` / `F_2` w/o citing Kintali), and 4 web queries.

## Uncovered Gaps

- Same as Gate 2 (S2 returned `null` for `ARXIV:1011.3840` & `ARXIV:1204.0816`, `/paper/search` HTTP 429; OpenAlex daily IP quota exhausted; full PDF of `ECCC TR10-158` Rev. 2 not downloaded).

## Gate 3 Freshness Refresh (2026-12-12T06:43:22Z)

- **Checked UTC:** `2026-12-12T06:43:22Z` (`< 1h` fresh for Batch 2 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["1011.3840", "TR10-158", "SGUSTREAL", "SGSLogCFL", "Kintali"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1011.3840" "TR10-158" "SGUSTREAL" "SGSLogCFL"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 1011.3840 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 4 unrelated lines (Kintali 2026 papers: `TR26-242` Komlós, Bayesian security games, bounded-read PIT). Live `isitsolved` `1011.3840` returned only `IIS-C-2303` (verified in Gate 2: own-repo Nov 29 sibling `kintali-1011.3840-positive-balanced-nl` covering `k=1`/`≤n`-bounded §4.4 problems; `TR10-158`, `SGUSTREAL`, `SGSLogCFL` -> `{}`). 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); not re-run live in this delta pass.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
