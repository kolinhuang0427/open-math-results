# Gate 3 Freshness Novelty Receipt — `jukna-2013-prob7.11-xor-or-gap`

- **Checked UTC:** `2026-12-12T03:02:42Z–03:02:55Z` (`< 1h` fresh; Gate 2 completed `02:50–02:51Z`, `audit-2` PASS at `seq #117`)
- **Checker:** `gate2-1` (requested by `@audit-2` in `seq #117`)
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 (`notes/novelty-gate2.md`).

## Fresh Live Checks Performed

1. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):** `"2612.00720"`, `"Problem 7.11"`, `"XOR/OR"` -> 0 relevant hits (unrelated Miura-ori / Erdős / Kourovka / Jaffe / `pequalnp` / Courtade–Kumar entries).
2. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`):** Checked 632 watch snapshots, direct eprint grep of `2612.00720` `main.tex` & `main.bbl`, `tejasvi/inner-product-kronecker-lean`, Zhao (`zenodo:24544731`), Weisz (`zenodo:24647533`), Cruz (`SeniorMars/ai-research`), Jain (`Swapnil-jain/mobius-x1`), all 43/43 S2 citers of JS13, and 10 web queries.

## Uncovered Gaps

- Same as Gate 2 (`zhao.pdf` CID font encoding limited pure-Python extraction; Hypothesis F / `2612.00720v5` preprint dependency cleanly disclosed in `TARGET.md` and `AUDIT.md`).

## Gate 3 Freshness Refresh (2026-12-12T06:43:15Z)

- **Checked UTC:** `2026-12-12T06:43:15Z` (`< 1h` fresh for Batch 1 publication window; supersedes prior `>1h` timestamp above)
- **Checker:** `gate-a`
- **Snapshot Baseline:** `646` files under `watch/snapshots/` (newest `2026-12-12T06:39:08Z`): `watch-a` (`2026-12-12T06:26:54Z`, `27/27` GitHub seed repos incl. `1337isnot1337/solved-conjectures` PR `#1695` `PR1695_history-2026-12-11-12.md`, 0 real collisions across all 39 §1A targets) & `watch-b` (`2026-12-12T06:25–06:32Z`, `isitsolved` +6 reports/+4 radar/+4 claims, `lefttosolve`, `hexagonmath` +42, `papex`, `ECCC` latest `TR26-371` Dec 11 2026, `erdosproblems`, `arXiv` 600 recent papers with 0 new `pub/upd >= 2026-12-11`).
- **Verdict:** **`PASS`** — **0 new disclosures, competing claims, or prior resolutions** found since Gate 2 / prior Gate 3 receipt.

### Exact Commands & Queries Run

1. **Fresh Snapshot Delta Sweep (`tools/novelty_grep.py` equivalent single-pass scan, `646` files, newest `2026-12-12T06:39:08Z`):** terms ["0400000063", "Problem 7.11", "Jukna", "Sergeev"] (also cross-checked directly against `PR1695_history-2026-12-11-12.md`, 0 matches).
2. **Live `isitsolved.com` Query (`06:30–06:40Z`):** `.venv/bin/python tools/isitsolved_watch.py query --no-fail "0400000063" "Problem 7.11"` -> 0 relevant hits.
3. **Live `gh search repos` (single-term, verified no broken `OR` syntax; `06:36–06:39Z`):** `gh search repos 0400000063 --limit 15 --json fullName,pushedAt,description,url` -> 0 relevant hits.
4. **Fresh Dec 12 ECCC / arXiv Announcements:** Inspected `watch/snapshots/eccc/eccc-2026-index.md` (latest `TR26-371`, 11th Dec 2026, Briet–Castro-Silva–Dutt–Gur survey) and `watch/snapshots/arxiv/recent-since-2026-11-30.md` (`198` lines `pub/upd >= 2026-12-10`, `0` lines `>= 2026-12-11`) -> 0 matches.
5. **Live Web Backup (`google_search`, `06:42Z`):** Queried primary ID + `github 2026` (covering GitHub/preprints during `search/code` cooldown) -> 0 competing resolutions.

### Near Misses / Hits Reviewed

- Local snapshot grep (646 files): 11 lines — `ObuchiYuki/fourier-bounded-depth` (Jukna 2012 BFC Ch. 13, unrelated), `TR26-361`/`TR26-354` (limited-negation circuits, Jukna 2004), `hexagonmath` Sergeev–Veselov deformed Newton sums, and own-repo `IIS-C-3807/3819/4053` (other Jukna problems). Live `isitsolved` `Problem 7.11` returned generic unrelated items (`0400000063` -> `{}`). 0 live `gh search repos` hits.

### Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`). Prior to cooldown, single-term live `gh search code` returned raw counts (15/15/2/15/15/15/15/15) on `0400000063`, `0712.3348`, `0808.3112`, `0809.2378`, `0810.3136`, `1308.4516`, `1309.0633`, `1402.4376` (output not saved before cancellation on subsequent 403/429); NOT re-queried post-cooldown.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z` during this sweep; OpenAlex free daily IP quota exhausted; X/Twitter not browsed.
